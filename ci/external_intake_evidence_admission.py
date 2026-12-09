#!/usr/bin/env python3
from __future__ import annotations

import argparse
import json
import os
import sys
import time
import urllib.parse
from pathlib import Path
from typing import Any

try:
    from ci.ns_ci_intake_pr_controller import (
        ControllerError,
        Github,
        find_open_pr,
        fetch_text,
        list_open_intake_pr_branches,
        profile_for_dispatch,
        validate_candidate,
    )
except ModuleNotFoundError:
    from ns_ci_intake_pr_controller import (
        ControllerError,
        Github,
        find_open_pr,
        fetch_text,
        list_open_intake_pr_branches,
        profile_for_dispatch,
        validate_candidate,
    )

OWNER = "grandchallenge"
REPO = "MATHSOLVE"
EXPECTED_AUTHOR = "gcl-release-trust[bot]"
EXPECTED_REVIEWER = "gcl-council-clerk[bot]"


def branch_head_sha(gh: Github, branch: str) -> str:
    encoded = urllib.parse.quote(branch, safe="/")
    ref = gh.request("GET", f"/repos/{OWNER}/{REPO}/git/ref/heads/{encoded}")
    sha = ref.get("object", {}).get("sha") if isinstance(ref, dict) else None
    if not isinstance(sha, str):
        raise ControllerError(f"{branch}: branch head SHA unavailable")
    return sha


def validate_pr_binding(
    gh: Github,
    item: dict[str, Any],
    pr: dict[str, Any],
) -> dict[str, Any]:
    dispatch_id = item["dispatch_id"]
    branch = item["branch"]
    profile = profile_for_dispatch(dispatch_id, gh)

    if pr.get("state") != "open":
        raise ControllerError(f"{dispatch_id}: evidence PR is not open")
    if pr.get("draft") is True:
        raise ControllerError(f"{dispatch_id}: evidence PR is draft")

    user = pr.get("user")
    author = user.get("login") if isinstance(user, dict) else None
    if author != EXPECTED_AUTHOR:
        raise ControllerError(
            f"{dispatch_id}: evidence PR author mismatch: {author!r}"
        )

    base = pr.get("base")
    head = pr.get("head")
    base_ref = base.get("ref") if isinstance(base, dict) else None
    head_ref = head.get("ref") if isinstance(head, dict) else None
    head_sha = head.get("sha") if isinstance(head, dict) else None

    if base_ref != "main":
        raise ControllerError(f"{dispatch_id}: evidence PR base is not main")
    if head_ref != branch:
        raise ControllerError(
            f"{dispatch_id}: evidence PR head branch mismatch: {head_ref!r}"
        )
    live_branch_sha = branch_head_sha(gh, branch)
    if head_sha != live_branch_sha:
        raise ControllerError(
            f"{dispatch_id}: evidence PR head moved relative to branch ref"
        )

    expected_title = f"{profile.pr_title_prefix}: {dispatch_id}"
    if pr.get("title") != expected_title:
        raise ControllerError(f"{dispatch_id}: evidence PR title mismatch")

    if pr.get("mergeable") is False:
        raise ControllerError(f"{dispatch_id}: evidence PR is not mergeable")

    return {
        "pr_number": pr.get("number"),
        "pr_node_id": pr.get("node_id"),
        "head_sha": head_sha,
        "base_ref": base_ref,
        "author": author,
    }




def merge_protected(
    gh: Github,
    pr_number: int,
    expected_head_sha: str,
    dispatch_id: str,
) -> dict[str, Any]:
    if not isinstance(pr_number, int):
        raise ControllerError(f"{dispatch_id}: evidence PR number unavailable")
    result = gh.request(
        "PUT",
        f"/repos/{OWNER}/{REPO}/pulls/{pr_number}/merge",
        {
            "sha": expected_head_sha,
            "merge_method": "squash",
            "commit_title": f"Protect intake evidence: {dispatch_id} (#{pr_number})",
            "commit_message": (
                "Mechanical preservation of one validated RESULT/1 raw snapshot "
                "and receipt. No mathematical adjudication, certification, "
                "claim promotion, or campaign advancement."
            ),
        },
    )
    if not isinstance(result, dict) or result.get("merged") is not True:
        raise ControllerError(
            f"{dispatch_id}: protected merge did not complete: {result!r}"
        )
    return result


def protected_readback(gh: Github, item: dict[str, Any], binding: dict[str, Any]) -> dict[str, Any]:
    """Confirm the exact PR and both admitted blobs using the read token."""
    n = binding["pr_number"]
    pr = gh.request("GET", f"/repos/{OWNER}/{REPO}/pulls/{n}")
    if not isinstance(pr, dict) or pr.get("merged") is not True:
        raise ControllerError(f"{item['dispatch_id']}: protected merge not observed")
    if pr.get("head", {}).get("sha") != binding["head_sha"] or pr.get("base", {}).get("ref") != "main":
        raise ControllerError(f"{item['dispatch_id']}: merged PR identity drift")
    merge_sha = pr.get("merge_commit_sha")
    if not isinstance(merge_sha, str) or len(merge_sha) != 40:
        raise ControllerError(f"{item['dispatch_id']}: merge commit unavailable")
    main = gh.request("GET", f"/repos/{OWNER}/{REPO}/commits/main")
    main_sha = main.get("sha") if isinstance(main, dict) else None
    if not isinstance(main_sha, str) or len(main_sha) != 40:
        raise ControllerError("protected main identity unavailable")
    for path_key, blob_key in (("raw_path", "raw_blob_sha"), ("receipt_path", "receipt_blob_sha")):
        for revision in (merge_sha, main_sha):
            _, blob = fetch_text(gh, item[path_key], revision)
            if blob != item[blob_key]:
                raise ControllerError(f"{item['dispatch_id']}: protected evidence blob drift")
    return {"dispatch_id": item["dispatch_id"], "pr_number": n, "head_sha": binding["head_sha"],
            "merge_commit_sha": merge_sha, "protected_main_sha": main_sha,
            "raw_blob_sha": item["raw_blob_sha"], "receipt_blob_sha": item["receipt_blob_sha"],
            "state": "PROTECTED_READBACK_PASS"}


def run(apply: bool, *, previous=None, held=()) -> dict[str, Any]:
    read_token = os.environ.get("MATHSOLVE_INTAKE_PR_TOKEN", "")
    merge_token = os.environ.get("MATHSOLVE_EVIDENCE_MERGE_TOKEN", "")
    if not read_token:
        raise ControllerError("MATHSOLVE_INTAKE_PR_TOKEN is empty")
    if not merge_token:
        raise ControllerError("MATHSOLVE_EVIDENCE_MERGE_TOKEN is empty")
    gh = Github(read_token)
    merge_gh = Github(merge_token)

    report: dict[str, Any] = {
        "schema_version": "1.0.0",
        "controller": "GCL_RELEASE_TRUST_EXTERNAL_INTAKE_EVIDENCE_ADMISSION",
        "target_repository": f"{OWNER}/{REPO}",
        "apply": apply,
        "authority": {
            "validation_token": {"contents": "read", "pull_requests": "write"},
            "merge_token": {"contents": "write", "pull_requests": "write"},
            "protected_merge": True,
            "admin_bypass": False,
            "campaign_mutation": False,
            "mathematical_adjudication": False,
        },
        "candidates": [],
        "protected_merges": [],
        "pending": [],
        "errors": [],
    }

    # Preserve custody if a pending PR disappears from the open inventory.
    # Reconcile the exact previously validated head, never a replacement.
    prior = {row["branch"]: row for row in (previous or [])}
    branches = set(list_open_intake_pr_branches(gh))
    for branch in sorted(set(prior) - branches):
        row = prior[branch]
        try:
            report["protected_merges"].append(protected_readback(gh, row["item"], row["binding"]))
        except ControllerError as exc:
            report["errors"].append({"branch": branch, "error": str(exc)})
    for branch in sorted(branches):
        if branch in held:
            continue
        try:
            pr = find_open_pr(gh, branch)
            if pr is None:
                raise ControllerError(f"{branch}: open PR disappeared; reconcile its exact disposition")
            validated_head = branch_head_sha(gh, branch)
            item = validate_candidate(gh, branch)
            if item.get("state") != "OPEN_PR_EXISTS":
                raise ControllerError(
                    f"{item['dispatch_id']}: unexpected intake state "
                    f"{item.get('state')}"
                )
            live = gh.request(
                "GET", f"/repos/{OWNER}/{REPO}/pulls/{pr['number']}"
            )
            if not isinstance(live, dict):
                raise ControllerError(
                    f"{item['dispatch_id']}: evidence PR response malformed"
                )
            binding = validate_pr_binding(gh, item, live)
            if binding["head_sha"] != validated_head:
                raise ControllerError(f"{item['dispatch_id']}: branch moved during candidate validation")
            if branch in prior and (binding["head_sha"] != prior[branch]["binding"]["head_sha"]
                                    or binding["pr_number"] != prior[branch]["binding"]["pr_number"]):
                raise ControllerError(f"{item['dispatch_id']}: pending PR identity changed")
            # MP-STREAMLINED-EXECUTION-001: raw evidence preservation
            # is a bounded operational transaction, not mathematical
            # adjudication. A per-PR Clerk approval is not a precondition.
            # Actual GitHub protected checks and branch rules still apply;
            # candidate validation must remain exact-head and fail-closed.
            candidate = {
                "campaign": item["campaign"],
                "dispatch_id": item["dispatch_id"],
                "branch": branch,
                **binding,
                "state": "VALIDATED_FOR_PROTECTED_MERGE",
                "routine_independent_review": "NOT_REQUIRED",
                "specialist_mathematical_review": "NOT_CONFERRED_BY_EVIDENCE_TRANSPORT",
            }
            report["candidates"].append(candidate)
            if apply:
                # Native protection remains authoritative; do not send a merge
                # request while checks/protection are still unresolved.
                merge_state = live.get("mergeable_state")
                if merge_state not in ("clean", "unstable"):
                    report["pending"].append({**binding, "dispatch_id": item["dispatch_id"],
                                               "state": "NATIVE_PROTECTION_PENDING",
                                               "mergeable_state": merge_state,
                                               "branch": branch, "item": item, "binding": binding})
                    continue
                try:
                    merge_protected(merge_gh, int(binding["pr_number"]),
                                    str(binding["head_sha"] or ""), item["dispatch_id"])
                except ControllerError as exc:
                    # No second mutation on an ambiguous response. Read the
                    # exact effect; if absent, retain the error, not success.
                    observed = gh.request("GET", f"/repos/{OWNER}/{REPO}/pulls/{binding['pr_number']}")
                    if not isinstance(observed, dict) or observed.get("merged") is not True:
                        raise exc
                report["protected_merges"].append(protected_readback(gh, item, binding))
        except ControllerError as exc:
            report["errors"].append({"branch": branch, "error": str(exc)})

    report["authority_created"] = False
    return report


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--apply", action="store_true")
    parser.add_argument("--report", type=Path, required=True)
    parser.add_argument("--wait-seconds", type=int, default=0, choices=range(0, 301))
    args = parser.parse_args()
    deadline = time.monotonic() + args.wait_seconds
    verified = {}
    errors = {}
    passes = 0
    previous = []
    while True:
        try:
            report = run(args.apply, previous=previous, held=errors)
        except ControllerError as exc:
            report = {"schema_version": "1.1.0", "controller": "GCL_RELEASE_TRUST_EXTERNAL_INTAKE_EVIDENCE_ADMISSION",
                      "apply": args.apply, "fatal_error": str(exc), "authority_created": False,
                      "protected_merges": [], "pending": [], "errors": []}
        passes += 1
        for row in report["protected_merges"]:
            verified[row["pr_number"]] = row
        for row in report["errors"]:
            errors[row["branch"]] = row
        report["protected_merges"] = list(verified.values())
        report["errors"] = list(errors.values())
        report["passes"] = passes
        report["disposition"] = ("ERROR" if report.get("fatal_error") or errors
                                 else "PENDING_PROTECTION" if report["pending"]
                                 else "RECONCILED")
        args.report.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n", encoding="utf-8")
        previous = report["pending"]
        if (not args.apply or not previous or report.get("fatal_error")
                or time.monotonic() >= deadline):
            break
        time.sleep(min(15, max(0, deadline-time.monotonic())))
    print(json.dumps(report, sort_keys=True))
    return 0 if report["disposition"] == "RECONCILED" else 2


if __name__ == "__main__":
    raise SystemExit(main())
