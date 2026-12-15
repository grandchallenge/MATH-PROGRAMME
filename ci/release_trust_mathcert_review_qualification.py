#!/usr/bin/env python3
"""Qualify provider-native scoped review on an isolated, non-authoritative branch.

No operation in this module modifies a production ruleset, issues a review,
or confers mathematical authority. Production migration requires separate
protected implementation and live hostile qualification.
"""
from __future__ import annotations

import argparse
import copy
import hashlib
import json
import os
import sys
from pathlib import Path

REPO = "grandchallenge/MATHCERT"
MAIN_RULESET = 17137628
TAG_RULESET = 19964111
BASE_SHA = "c3542e55ca66f36e5600b5fbaac2b33e8fda68c3"
CANARY_BRANCH = "gcl/review-gate-qualification-001"
CANARY_NAME = "MATHCERT isolated review-gate qualification 001"
MAINTAINERS = 18741361
# One root-anchored, non-authoritative text path only. No executable exemption.
PATTERNS = ["*", "!/MAINTENANCE-NOTES.md"]
CHECKS = ["certify", "policy / policy", "security / action-policy", "routing-enforcement"]
WRITABLE = ("name", "target", "enforcement", "bypass_actors", "conditions", "rules")


def digest(obj):
    return hashlib.sha256(json.dumps(obj, sort_keys=True, separators=(",", ":")).encode()).hexdigest()


def projection(raw):
    out = {k: copy.deepcopy(raw[k]) for k in WRITABLE}
    out["rules"].sort(key=lambda r: r["type"])
    return out


def pr_rule(raw):
    rows = [r for r in raw["rules"] if r["type"] == "pull_request"]
    if len(rows) != 1:
        raise ValueError("expected exactly one pull request rule")
    return rows[0]["parameters"]


def validate_source(raw):
    expected = {
        "name": "Cert profile - main", "target": "branch",
        "enforcement": "active", "bypass_actors": [],
        "conditions": {"ref_name": {"include": ["~DEFAULT_BRANCH"], "exclude": []}},
        "rules": [
            {"type": "deletion"}, {"type": "non_fast_forward"},
            {"type": "pull_request", "parameters": {
                "allowed_merge_methods": ["merge", "squash"],
                "dismiss_stale_reviews_on_push": True,
                "dismissal_restriction": {"allowed_actors": [], "enabled": False},
                "require_code_owner_review": False,
                "require_extra_approval_for_unattributed_changes": True,
                "require_last_push_approval": True,
                "required_approving_review_count": 1,
                "required_review_thread_resolution": True,
                "required_reviewers": [],
            }},
            {"type": "required_status_checks", "parameters": {
                "do_not_enforce_on_create": False,
                "required_status_checks": [{"context": c} for c in CHECKS],
                "strict_required_status_checks_policy": False,
            }},
        ],
    }
    if raw.get("id") != MAIN_RULESET or projection(raw) != projection(expected):
        raise ValueError("live MATHCERT main protection differs from exact predecessor")
    return expected


def proposed_canary(raw):
    expected = validate_source(raw)
    candidate = copy.deepcopy(expected)
    candidate["name"] = CANARY_NAME
    candidate["conditions"] = {"ref_name": {"include": ["refs/heads/" + CANARY_BRANCH], "exclude": []}}
    params = pr_rule(candidate)
    params.update({
        "required_approving_review_count": 0,
        "require_last_push_approval": False,
        "required_reviewers": [{"reviewer": {"id": MAINTAINERS, "type": "Team"},
                                "minimum_approvals": 1, "file_patterns": list(PATTERNS)}],
    })
    # Full existing required checks remain on the isolated branch. They are
    # not disabled to force a canary merge. The native reviewer distinction
    # is observable independently of check completion.
    return candidate


def qualification(client, *, apply=False):
    prefix = "/repos/" + REPO
    main = client.request("GET", f"{prefix}/rulesets/{MAIN_RULESET}")
    tags = client.request("GET", f"{prefix}/rulesets/{TAG_RULESET}")
    candidate = proposed_canary(main)
    if tags.get("id") != TAG_RULESET or tags.get("target") != "tag" or tags.get("enforcement") != "active":
        raise ValueError("immutable tag rule identity drift")
    branch = client.request("GET", prefix + "/git/ref/heads/" + CANARY_BRANCH)
    if branch.get("ref") != "refs/heads/" + CANARY_BRANCH or branch.get("object", {}).get("sha") != BASE_SHA:
        raise ValueError("qualification branch not at frozen predecessor")
    listing = client.request("GET", prefix + "/rulesets?per_page=100")
    if not isinstance(listing, list) or len(listing) >= 100:
        raise ValueError("incomplete ruleset inventory")
    existing = [r for r in listing if r.get("name") == CANARY_NAME]
    if len(existing) > 1:
        raise ValueError("duplicate canary rulesets")
    expected_ids = {MAIN_RULESET, TAG_RULESET}
    if existing:
        expected_ids.add(existing[0]["id"])
    if {r.get("id") for r in listing} != expected_ids:
        raise ValueError("unexpected repository or inherited rulesets")
    created = False
    if existing:
        rid = existing[0]["id"]
    elif apply:
        row = client.request("POST", prefix + "/rulesets", candidate)
        rid = row.get("id")
        if not isinstance(rid, int) or rid in (MAIN_RULESET, TAG_RULESET):
            raise ValueError("invalid isolated ruleset identity")
        created = True
    else:
        rid = None
    if rid is not None:
        actual = client.request("GET", f"{prefix}/rulesets/{rid}")
        if projection(actual) != projection(candidate):
            raise ValueError("isolated ruleset readback mismatch")
    if projection(client.request("GET", f"{prefix}/rulesets/{MAIN_RULESET}")) != projection(main):
        raise ValueError("production branch protection drift")
    if projection(client.request("GET", f"{prefix}/rulesets/{TAG_RULESET}")) != projection(tags):
        raise ValueError("production tag protection drift")
    return {
        "record_type": "MC_REVIEW_GATE_QUALIFICATION/1",
        "branch": CANARY_BRANCH, "base_sha": BASE_SHA,
        "canary_ruleset_id": rid, "canary_created": created,
        "production_main_digest": digest(projection(main)),
        "production_tags_digest": digest(projection(tags)),
        "candidate_digest": digest(projection(candidate)),
        "production_review_gate_unchanged": True,
        "provider_path_semantics_verified": False,
        "reserved_independence_verified": False,
        "production_migration_authorized_to_apply": False,
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--mode", choices=("validate", "verify", "apply"), required=True)
    parser.add_argument("--evidence", type=Path, default=Path("mathcert-review-gate-qualification.json"))
    args = parser.parse_args()
    if args.mode == "validate":
        print("PASS: isolated qualification only; no production migration operation")
        return
    if os.environ.get("GITHUB_REF") != "refs/heads/main" or os.environ.get("GITHUB_REPOSITORY") != "grandchallenge/MATH-PROGRAMME":
        raise SystemExit("qualification must run from protected Programme main")
    from release_trust_admin import GitHubClient
    client = GitHubClient(os.environ.get("GCL_REPOSITORY_ADMIN_TOKEN", ""), "2022-11-28")
    receipt = qualification(client, apply=args.mode == "apply")
    args.evidence.write_text(json.dumps(receipt, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(receipt, sort_keys=True))


if __name__ == "__main__":
    main()
