#!/usr/bin/env python3
"""Protected scoped reviewer and explicit, nonauthoritative abstention classifier.

Only source-proved narrow transformations or independently protected specialist
receipts can issue App approval. Bounded public presentation and selected
research-return material may produce an exact-head NOT_APPLICABLE *without*
posting a review. All other unknown material fails closed; GitHub review rules and merge queue remain active.
"""
from __future__ import annotations

import base64
import hashlib
import json
import os
import posixpath
import re
import sys
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path
from typing import Any

from agent_material_profiles import (
    MaterialAdmissionError, classify_text, load_registry,
)
from specialist_receipt_adapter import (
    ReceiptError, protected_specialist_receipt,
)
from specialist_domains import domain_for_paths, load_domains, protected_path

REPOSITORY = "grandchallenge/MATH-PROGRAMME"
APP_REVIEWER = "gcl-release-trust[bot]"
REMOVE_EXACTLY = (
    "## The GCL continuity fabric\n"
    "\n"
    "![GCL Agent Continuity fabric showing the relationship between the canonical governance layer, specialised repositories, and protected admission.](assets/gcl-agent-continuity-fabric.png)\n"
    "\n"
    "This public orientation diagram shows how the canonical policy and bounded-operation layers relate to the specialised MATHFORGE, MATHSOLVE, and MATHCERT repositories. The artwork is explanatory, not operative: repository-local policy, protected records, validators, and exact-head evidence remain authoritative. It does not grant authority, certify mathematics, or imply authority inheritance across repositories.\n"
    "\n"
)
REQUIRED_HEAD_CONTEXTS = frozenset({
    "validate-json", "formal-validation / formal-validation",
    "policy / policy", "security / action-policy", "routing-enforcement",
})


class RoutineReviewError(RuntimeError):
    pass


def github_http_failure(exc: urllib.error.HTTPError) -> str:
    """Classify provider evidence without logging raw response data or retrying."""
    headers = exc.headers or {}
    fields = {}
    for key in ("X-RateLimit-Remaining", "X-RateLimit-Reset", "Retry-After"):
        value = headers.get(key, "")
        if re.fullmatch(r"[0-9]{1,16}", value):
            fields[key.lower()] = value
    request_id = headers.get("X-GitHub-Request-Id", "")
    if re.fullmatch(r"[0-9A-Fa-f:]{1,100}", request_id):
        fields["x-github-request-id"] = request_id
    permissions = headers.get("X-Accepted-GitHub-Permissions", "")
    if len(permissions) <= 256 and re.fullmatch(
        r"[a-z_]+=(?:read|write|admin)(?:[,;] *[a-z_]+=(?:read|write|admin))*",
        permissions,
    ):
        fields["x-accepted-github-permissions"] = permissions

    message = ""
    if exc.code in (403, 429):
        try:
            body = json.loads(exc.read(8192))
            if isinstance(body, dict) and isinstance(body.get("message"), str):
                message = body["message"].lower()
        except (OSError, ValueError, TypeError):
            pass
    if exc.code == 401:
        category = "authentication_failed"
    elif exc.code in (403, 429):
        denied = ("resource not accessible by integration" in message
                  or "resource not accessible by personal access token" in message)
        limited = ("secondary rate limit" in message
                   or "api rate limit exceeded" in message
                   or fields.get("x-ratelimit-remaining") == "0"
                   or "retry-after" in fields or exc.code == 429)
        if denied and limited:
            category = "conflicting_provider_evidence"
        elif "secondary rate limit" in message:
            category = "secondary_rate_limit"
        elif fields.get("x-ratelimit-remaining") == "0":
            category = "primary_rate_limit"
        elif denied:
            category = "insufficient_permissions"
        elif "api rate limit exceeded" in message:
            category = "rate_limit_unspecified"
        elif exc.code == 429 or "retry-after" in fields:
            category = "throttling_unspecified"
        else:
            category = "forbidden_unclassified"
    else:
        category = "http_error"
    return json.dumps({"category": category, **fields}, sort_keys=True)


def api(method: str, path: str, *, token: str, payload: dict | None = None) -> Any:
    if not token:
        raise RoutineReviewError("missing authorized token")
    data = None if payload is None else json.dumps(payload).encode("utf-8")
    request = urllib.request.Request(
        "https://api.github.com" + path,
        data=data,
        method=method,
        headers={
            "Accept": "application/vnd.github+json",
            "Authorization": "Bearer " + token,
            "X-GitHub-Api-Version": "2022-11-28",
            "User-Agent": "gcl-routine-review-001",
            "Content-Type": "application/json",
        },
    )
    try:
        with urllib.request.urlopen(request, timeout=25) as response:
            return json.load(response)
    except urllib.error.HTTPError as exc:
        raise RoutineReviewError(
            f"GitHub {method} {path.split('?')[0]} returned HTTP {exc.code}; "
            f"{github_http_failure(exc)}"
        ) from exc


def removed_patch_text(patch: str) -> str:
    """Recover just deleted lines from a GitHub unified patch, excluding file headers."""
    lines = patch.splitlines(keepends=True)
    return "".join(line[1:] for line in lines if line.startswith("-") and not line.startswith("---"))


def eligible_image_removal(pr: dict, files: list[dict], pinned_head: str) -> None:
    if pr.get("state") != "open" or pr.get("draft"):
        raise RoutineReviewError("PR not open and ready")
    head = pr.get("head") or {}
    if head.get("sha") != pinned_head or not (len(pinned_head) == 40):
        raise RoutineReviewError("PR head changed from exact candidate")
    if (head.get("repo") or {}).get("full_name") != REPOSITORY:
        raise RoutineReviewError("candidate outside authorized repository")
    if (pr.get("base") or {}).get("ref") != "main":
        raise RoutineReviewError("PR does not target protected main")
    if (pr.get("user") or {}).get("login") == APP_REVIEWER:
        raise RoutineReviewError("reviewer App cannot approve its own change")
    if pr.get("changed_files") != 1 or len(files) != 1:
        raise RoutineReviewError("exactly one tracked documentation file required")
    f = files[0]
    if (f.get("filename"), f.get("status"), f.get("additions"), f.get("deletions")) != (
        "docs/index.md", "modified", 0, 6
    ):
        raise RoutineReviewError("file scope, addition, or deletion count drift")
    patch = f.get("patch") or ""
    if any(line.startswith("+") and not line.startswith("+++") for line in patch.splitlines()):
        raise RoutineReviewError("unexpected added line")
    if removed_patch_text(patch) != REMOVE_EXACTLY:
        raise RoutineReviewError("deletion content not precisely the admitted image section")


def required_contexts_green(check_runs: list[dict], statuses: list[dict]) -> None:
    succeeded: set[str] = set()
    failed: set[str] = set()
    for run in check_runs:
        name = str(run.get("name") or "")
        if name in REQUIRED_HEAD_CONTEXTS:
            if run.get("status") == "completed" and run.get("conclusion") == "success":
                succeeded.add(name)
            else:
                failed.add(name)
    for status in statuses:
        name = str(status.get("context") or "")
        if name in REQUIRED_HEAD_CONTEXTS:
            if status.get("state") == "success":
                succeeded.add(name)
            else:
                failed.add(name)
    missing = REQUIRED_HEAD_CONTEXTS - succeeded
    if failed or missing:
        raise RoutineReviewError(
            "required exact-head admission evidence incomplete: "
            + repr({"failed_or_pending": sorted(failed), "missing": sorted(missing)})
        )


def candidate_number(event: dict, event_name: str) -> tuple[int, str] | None:
    if event_name == "workflow_dispatch":
        value = (event.get("inputs") or {}).get("pr_number")
        if value is None or not str(value).isdigit():
            return None
        return int(value), ""
    if event_name == "pull_request_target":
        if event.get("action") not in ("ready_for_review", "synchronize", "reopened"):
            return None
        pr = event.get("pull_request") or {}
        number = event.get("number")
        sha = (pr.get("head") or {}).get("sha")
        if (type(number) is not int or number <= 0 or
                not isinstance(sha, str) or
                not re.fullmatch(r"[a-f0-9]{40}", sha) or
                (pr.get("head") or {}).get("repo", {}).get("full_name") != REPOSITORY or
                (pr.get("base") or {}).get("ref") != "main" or
                pr.get("draft")):
            return None
        return number, sha
    if event_name == "workflow_run":
        run = event.get("workflow_run") or {}
        if run.get("event") != "pull_request" or run.get("conclusion") != "success":
            return None
        if (run.get("repository") or {}).get("full_name") != REPOSITORY:
            return None
        prs = run.get("pull_requests") or []
        if len(prs) != 1:
            return None
        linked = prs[0]
        number = linked.get("number")
        # A pull_request workflow often runs on a synthetic merge commit.
        # Trust the PR-linked exact head instead; a missing link fails closed.
        linked_head = (linked.get("head") or {}).get("sha")
        sha = linked_head or run.get("head_sha")
        if (type(number) is not int or number <= 0 or
                not isinstance(sha, str) or
                not re.fullmatch(r"[a-f0-9]{40}", sha)):
            return None
        return number, sha
    return None



def fetch_exact_file(prefix: str, path: str, revision: str,
                     token: str) -> tuple[bytes, str]:
    """Read a Git blob via a pinned commit, not an untrusted PR patch."""
    if not re.fullmatch(r"[a-f0-9]{40}", revision):
        raise RoutineReviewError("unbound commit identity")
    quoted = urllib.parse.quote(path, safe="/")
    value = api(
        "GET", f"{prefix}/contents/{quoted}?ref={revision}", token=token,
    )
    if value.get("type") != "file" or value.get("encoding") != "base64":
        raise RoutineReviewError("GitHub contents response is not a file")
    blob_sha = value.get("sha")
    if not isinstance(blob_sha, str) or not re.fullmatch(r"[a-f0-9]{40}", blob_sha):
        raise RoutineReviewError("GitHub file has no blob identity")
    try:
        payload = base64.b64decode(value["content"], validate=False)
    except (ValueError, KeyError) as exc:
        raise RoutineReviewError("malformed base64 GitHub contents") from exc
    if value.get("size") != len(payload):
        raise RoutineReviewError("declared file size differs from file bytes")
    return payload, blob_sha


def delegated_classification(pr: dict, files: list[dict], head: str,
                             *, token: str, prefix: str) -> dict:
    """Conservative alternative to legacy exact image-section review."""
    if pr.get("state") != "open" or pr.get("draft"):
        raise RoutineReviewError("PR is not ready")
    if (pr.get("head") or {}).get("sha") != head or not re.fullmatch(r"[a-f0-9]{40}", head):
        raise RoutineReviewError("head SHA drift")
    if (pr.get("head") or {}).get("repo", {}).get("full_name") != REPOSITORY:
        raise RoutineReviewError("not an internal Programme candidate")
    base = pr.get("base") or {}
    if base.get("ref") != "main" or not re.fullmatch(r"[a-f0-9]{40}", str(base.get("sha") or "")):
        raise RoutineReviewError("unbound protected base identity")
    if (pr.get("user") or {}).get("login") in (None, "", APP_REVIEWER, "gcl-release-trust"):
        raise RoutineReviewError("review token cannot approve its author")
    if pr.get("changed_files") != 1 or len(files) != 1:
        raise RoutineReviewError("unknown or multifile material closure")
    entry = files[0]
    if entry.get("status") != "modified" or entry.get("previous_filename"):
        raise RoutineReviewError("renames and new/deleted files excluded")
    path = entry.get("filename")
    if not isinstance(path, str):
        raise RoutineReviewError("malformed path")
    before, _ = fetch_exact_file(prefix, path, base["sha"], token)
    after, blob = fetch_exact_file(prefix, path, head, token)
    if blob != entry.get("sha"):
        raise RoutineReviewError("changed-file blob does not match exact head")
    return classify_text(path, before, after, load_registry())



def bounded_research_not_applicable(pr: dict, files: list[dict], head: str) -> bool:
    """Recognize research-only candidates that this App MUST NOT approve.

    An expected negative delegated-review eligibility verdict is not a
    failed mathematical proof or failed independent-review validation.
    Strictly scoped to Erdős #41 research prose and its regression tests.
    No reviewer token is used; branch protection and separate specialist
    review remain authoritative. Mixed/protected materials still fail.
    """
    verify_specialist_envelope(pr, files, head)
    seen: set[str] = set()
    has_proof_note = False
    for entry in files:
        path = entry.get("filename")
        if (not isinstance(path, str) or path in seen or
                path.startswith("/") or ".." in path.split("/") or
                chr(0) in path or protected_path(path) or
                entry.get("status") not in ("added", "modified") or
                entry.get("previous_filename")):
            return False
        seen.add(path)
        if path.startswith("research/erdos-41-density/") and path.endswith(".md"):
            has_proof_note = True
        elif path.startswith("tests/test_erdos41_") and path.endswith(".py"):
            pass
        else:
            return False
    return has_proof_note



# Existing narrow executable test-companion contract. Retained only for
# previously admitted companion combinations, not as the presentation router.
TEST_COMPANION_DOC_PATH = re.compile(
    r"^docs/(archives|domains|pnp_above)/[A-Za-z0-9][A-Za-z0-9_-]*\.md$"
)
TEST_COMPANION_MAX_FILES = 20


# Public-facing homepage/status refreshes are also editorial work. This
# deliberately enumerates the public entry points and their presentation-only
# companions. It does not classify arbitrary docs, tests, executable JS,
# workflow configuration, governance, proof material or routing changes.
PUBLIC_EDITORIAL_ENTRY_POINTS = frozenset({
    "docs/index.md",
    "docs/CURRENT_WORK.md",
    "docs/SHOWCASE.md",
    "docs/MILLENNIUM_PRIZE_STATUS.md",
    "docs/MATHEMATICAL_DEVELOPMENTS.md",
})
PUBLIC_EDITORIAL_COMPANIONS = {
    "docs/stylesheets/home.css": frozenset({"docs/index.md"}),
    "tests/test_erdos_homepage_status.py": frozenset({"docs/index.md"}),
    "tests/test_public_explanatory_pages.py": frozenset({
        "docs/CURRENT_WORK.md", "docs/SHOWCASE.md",
    }),
    "tests/test_millennium_public_status.py": frozenset({
        "docs/MILLENNIUM_PRIZE_STATUS.md",
    }),
}


def bounded_public_editorial_not_applicable(
    pr: dict, files: list[dict], head: str,
) -> bool:
    """Classify an editorial closure for abstention ONLY, not approval."""
    verify_specialist_envelope(pr, files, head)
    if not 1 <= len(files) <= TEST_COMPANION_MAX_FILES:
        return False
    paths: set[str] = set()
    for entry in files:
        path = entry.get("filename")
        if (not isinstance(path, str) or path in paths or protected_path(path)
                or entry.get("status") not in ("added", "modified")
                or entry.get("previous_filename")
                or not isinstance(entry.get("sha"), str)
                or not re.fullmatch(r"[a-f0-9]{40}", entry["sha"])):
            return False
        if path in PUBLIC_EDITORIAL_COMPANIONS:
            if entry["status"] != "modified":
                return False
        elif (path not in PUBLIC_EDITORIAL_ENTRY_POINTS
                and TEST_COMPANION_DOC_PATH.fullmatch(path) is None):
            return False
        paths.add(path)
    if not paths.intersection(PUBLIC_EDITORIAL_ENTRY_POINTS):
        return False
    return all(
        path not in paths or bool(required.intersection(paths))
        for path, required in PUBLIC_EDITORIAL_COMPANIONS.items()
    )


# Public presentation is a material class, not a list of individual articles.
# The reviewer does NOT determine editorial authorization, truth, or safety.
# Its only negative decision is that the App has no approval to issue here.
# Namespace ownership and the protected reader catalogue delimit this class;
# unknown executable, evidence, governance and specialist material is excluded.
READER_NAMESPACES = frozenset({
    "campaigns", "domains", "pnp_above", "erdos", "oai26",
    "documentaries", "dispatches", "research",
})
READER_INDEXES = ("research", "results", "publications")
NONREADER_INDEXES = ("governance", "methods")
READER_PATH_SEGMENT = re.compile(r"[A-Za-z0-9][A-Za-z0-9_.-]*")
READER_MEDIA = frozenset({".svg", ".png", ".jpg", ".jpeg", ".webp", ".gif"})
# Reserve operative document roles even when stored beside reader chapters.
# Such files may be public, but their effect is not inferred from location.
OPERATIVE_DOCUMENT_ROLE = re.compile(
    r"(?:^|[_-])(?:charter|policy|standard|contract|register|registry|mandate|"
    r"manifest|schema|checklist|receipt|authority|handoff|admission)(?:[_-]|$)",
    re.IGNORECASE,
)
ROOT_LINK = re.compile(r"\]\(\.\./([A-Za-z0-9][A-Za-z0-9_.-]*\.md)(?:#[^)]*)?\)")


def protected_reader_roots() -> tuple[set[str], set[str]]:
    """Read the protected navigation/catalogues, never the candidate policy."""
    root = Path(__file__).resolve().parents[1]
    def indexed(sections):
        return {
            "docs/" + name
            for section in sections
            for name in ROOT_LINK.findall(
                (root / "docs" / "archives" / (section + ".md")).read_text(encoding="utf-8")
            )
            if name != "REFERENCE_LIBRARY.md"
        }
    excluded = indexed(NONREADER_INDEXES) | {
        "docs/PROGRAMME_CHARTER.md", "docs/CLAIM_BOUNDARY_DOCTRINE.md",
        "docs/STATUS_TAXONOMY.md",
    }
    # The repository's curated nav has plain Markdown leaf paths. No YAML
    # dependency or execution of candidate material in the privileged job.
    nav = (root / "mkdocs.yml").read_text(encoding="utf-8").split("\nnav:\n", 1)[1]
    nav = nav.split("\ntheme:", 1)[0]
    leaves = re.findall(r"^\s*- [^:\n]+: ([A-Za-z0-9][A-Za-z0-9_.-]*\.md)\s*$", nav, re.M)
    roots = indexed(READER_INDEXES) | {"docs/" + name for name in leaves}
    roots |= PUBLIC_EDITORIAL_ENTRY_POINTS
    return roots - excluded, excluded


def public_presentation_path(path: str, roots: set[str], excluded: set[str]) -> bool:
    parts = path.split("/")
    if (len(parts) < 2 or parts[0] != "docs"
            or any(not READER_PATH_SEGMENT.fullmatch(part) for part in parts)
            or protected_path(path) or path in excluded):
        return False
    suffix = Path(parts[-1]).suffix.lower()
    if suffix == ".md" and OPERATIVE_DOCUMENT_ROLE.search(Path(parts[-1]).stem):
        return False
    if len(parts) == 2:
        return path in roots and suffix == ".md"
    if any(part.casefold() in {"sources", "governance", "operations", "handoffs",
                               "certificates", "evidence", "schemas", "fixtures"}
           for part in parts[2:-1]):
        return False
    if parts[1] == "assets":
        return suffix in READER_MEDIA
    if parts[1] == "stylesheets":
        return suffix == ".css"
    if parts[1] == "archives":
        return len(parts) == 3 and parts[2] in {
            section + ".md" for section in READER_INDEXES
        }
    return parts[1] in READER_NAMESPACES and suffix == ".md"


def bounded_public_presentation_not_applicable(pr: dict, files: list[dict],
                                               head: str, *,
                                               token: str = "", prefix: str = "") -> bool:
    """Class-wide abstention; never a positive approval or source review.

    Bind the complete metadata inventory to an exact open PR. A rename must
    remain inside the presentation class at BOTH endpoints. Existing mapped
    specialist domains, protected paths and arbitrary test/code changes are
    never swallowed by this negative route.
    """
    verify_specialist_envelope(pr, files, head)
    roots, excluded = protected_reader_roots()
    registry = load_domains()
    has_tests = any(
        isinstance(row, dict) and isinstance(row.get("filename"), str)
        and row["filename"].startswith("tests/") for row in files
    )
    if has_tests and not bounded_public_editorial_not_applicable(pr, files, head):
        return False
    # New root-level reader pages must be registered through a reader index.
    # Read the changed index at the exact candidate commit and match its blob;
    # this establishes document discoverability ONLY, not authority.
    new_roots = {
        row["filename"] for row in files if isinstance(row, dict)
        and isinstance(row.get("filename"), str)
        and re.fullmatch(r"docs/[A-Za-z0-9][A-Za-z0-9_.-]*\.md", row["filename"])
        and row.get("status") in ("added", "renamed")
    } - roots - excluded
    if new_roots and token and prefix:
        for row in files:
            if (not isinstance(row, dict)
                    or row.get("filename") not in {
                        "docs/archives/" + index + ".md" for index in READER_INDEXES
                    }
                    or row.get("status") != "modified"):
                continue
            raw, blob = fetch_exact_file(prefix, row["filename"], head, token)
            if blob != row.get("sha"):
                raise RoutineReviewError("reader index blob does not match exact head")
            roots |= new_roots & {
                "docs/" + name for name in ROOT_LINK.findall(raw.decode("utf-8"))
            }
    seen: set[str] = set()
    for row in files:
        if not isinstance(row, dict):
            return False
        path, status = row.get("filename"), row.get("status")
        old = row.get("previous_filename")
        if (not isinstance(path, str) or path in seen
                or status not in ("added", "modified", "removed", "renamed")
                or not isinstance(row.get("sha"), str)
                or not re.fullmatch(r"[a-f0-9]{40}", row["sha"])
                or (status == "renamed") != isinstance(old, str)
                or (status != "renamed" and old is not None)):
            return False
        for name in (path, old) if status == "renamed" else (path,):
            # An explicit specialist provenance route must not be bypassed by
            # combining its files with otherwise ordinary presentation files.
            if (name in seen or name in {RH_GUIDE, RH_AUDIT} or name in RH_PLATES
                    or domain_for_paths([name], registry) is not None):
                return False
            bound_test = (has_tests and name.startswith("tests/")
                          and name in PUBLIC_EDITORIAL_COMPANIONS)
            if not bound_test and not public_presentation_path(name, roots, excluded):
                return False
            seen.add(name)
    return True


# Methodology articles may have reference-only companions in otherwise
# excluded operative surfaces. Prove those edits at the byte level; never
# classify arbitrary changes to the Charter or methods index as presentation.
METHOD_INDEX = "docs/archives/methods.md"
METHOD_CHARTER = "docs/PROGRAMME_CHARTER.md"
METHOD_ARTICLE = re.compile(r"docs/research/[a-z0-9][a-z0-9_-]*[.]md")
METHOD_LABEL = re.compile(r"[\w ()–—-]{1,100}", re.UNICODE)


def _single_added_block(before: bytes, after: bytes) -> str | None:
    """Return a single line-aligned insertion, with all old bytes preserved."""
    if b"\r" in before or b"\r" in after:
        return None
    old, new = before.splitlines(keepends=True), after.splitlines(keepends=True)
    count = len(new) - len(old)
    if count <= 0:
        return None
    start = 0
    while start < len(old) and old[start] == new[start]:
        start += 1
    if old[start:] != new[start + count:]:
        return None
    return b"".join(new[start:start + count]).decode("utf-8").strip("\n")


def bounded_methodology_reference_not_applicable(
    pr: dict, files: list[dict], head: str, *, token: str, prefix: str,
) -> bool:
    """Recognize one new method note with link-only companion edits.

    This is negative applicability, not authority over method content or
    a Charter amendment. All existing operative text must remain unchanged.
    Neither the candidate title nor its assertions are evidence of truth.
    """
    verify_specialist_envelope(pr, files, head)
    if not 2 <= len(files) <= 10:
        return False
    roots, excluded = protected_reader_roots()
    registry = load_domains()
    rows = {}
    for row in files:
        if not isinstance(row, dict):
            return False
        path = row.get("filename")
        if (not isinstance(path, str) or path in rows
                or row.get("previous_filename") is not None
                or row.get("status") not in ("added", "modified")
                or not re.fullmatch(r"[a-f0-9]{40}", str(row.get("sha") or ""))
                or protected_path(path) or path in {RH_GUIDE, RH_AUDIT}
                or path in RH_PLATES or domain_for_paths([path], registry) is not None):
            return False
        rows[path] = row
    articles = [path for path, row in rows.items()
                if METHOD_ARTICLE.fullmatch(path) and row["status"] == "added"]
    if len(articles) != 1 or METHOD_INDEX not in rows:
        return False
    article = articles[0]
    if not public_presentation_path(article, roots, excluded):
        return False
    name = article.removeprefix("docs/")
    raw, blob = fetch_exact_file(prefix, article, head, token)
    if blob != rows[article]["sha"]:
        raise RoutineReviewError("method article blob does not match exact head")
    if not raw or len(raw) > 100_000:
        return False
    first = raw.decode("utf-8").splitlines()[0]
    if not first.startswith("# ") or not METHOD_LABEL.fullmatch(first[2:]):
        return False
    label = first[2:]
    for path, row in rows.items():
        if path == article:
            continue
        if row["status"] != "modified":
            return False
        if path not in (METHOD_INDEX, METHOD_CHARTER) and (
                not path.endswith(".md") or
                not public_presentation_path(path, roots, excluded)):
            return False
        before, _ = fetch_exact_file(prefix, path, pr["base"]["sha"], token)
        after, blob = fetch_exact_file(prefix, path, head, token)
        if blob != row["sha"]:
            raise RoutineReviewError("method companion blob does not match exact head")
        block = _single_added_block(before, after)
        if block is None:
            return False
        if path == METHOD_INDEX:
            link = "- [" + label + "](../" + name + ")"
            # One catalogue link, optional plain-language description.
            if block != link and not re.fullmatch(
                    re.escape(link) + r" — [\w (),.–—-]{1,160}", block):
                return False
        elif path == METHOD_CHARTER:
            # A named reference section, not an edit to the Articles.
            # Permit only the fixed non-operative designation sentence.
            link = "[" + label + "](" + name + ")"
            pattern = (r"## Method of inquiry\n\n" + re.escape(link) +
                       r" names the existing GCL research methodology"
                       r"(?:, including the [\w ()–—-]{1,100} principle)?"
                       r"\. It serves these articles without adding an approval or certification mechanism\.")
            anchor = b"## Operational compact"
            if (not re.fullmatch(pattern, block) or before.count(anchor) != 1
                    or b"## Method of inquiry" in before
                    or after != before.replace(anchor, block.encode("utf-8") + b"\n\n" + anchor, 1)):
                return False
        else:
            # Reader companions must be one added paragraph pointing to the
            # same article, not a rewrite of existing explanatory claims.
            target = posixpath.relpath(article, posixpath.dirname(path))
            if ("\n" in block or len(block) > 600
                    or not re.fullmatch(r"[\w (),. :;–—-]*" +
                                        re.escape("[" + label + "](" + target + ")") +
                                        r"[\w (),. :;–—-]*", block)):
                return False
    return True


# A non-approving route for bounded research handoffs plus their mandatory
# reference-index link. This deliberately does NOT extend the App's routine
# material-approval profiles or protected specialist-domain admission registry.
RESEARCH_HANDOFF_RE = re.compile(
    r"^docs/handoffs/ERDOS-[0-9]{3,4}-[A-Z0-9-]+\.md$"
)
RESEARCH_INDEX_PATH = "docs/archives/research.md"


def bounded_research_handoff_not_applicable(
    pr: dict, files: list[dict], head: str, *, token: str, prefix: str,
) -> bool:
    """Recognize only one unadjudicated Erdős handoff + one matching index link.

    True authorizes a negative routing receipt, NEVER review or admission.
    All content is read by exact commit and Git blob rather than PR prose.
    """
    verify_specialist_envelope(pr, files, head)
    if len(files) != 2:
        return False
    handoffs = [
        row for row in files
        if isinstance(row.get("filename"), str)
        and RESEARCH_HANDOFF_RE.fullmatch(row["filename"])
    ]
    indexes = [
        row for row in files
        if row.get("filename") == RESEARCH_INDEX_PATH
    ]
    if len(handoffs) != 1 or len(indexes) != 1:
        return False
    handoff, index = handoffs[0], indexes[0]
    for row, status in ((handoff, "added"), (index, "modified")):
        path = row["filename"]
        if (protected_path(path) or row.get("status") != status
                or row.get("previous_filename")
                or not isinstance(row.get("sha"), str)
                or not re.fullmatch(r"[0-9a-f]{40}", row["sha"])):
            return False
    if (handoff.get("additions", 0) < 1
            or handoff.get("deletions") != 0
            or index.get("additions") != 1
            or index.get("deletions") != 0):
        return False
    patch = index.get("patch")
    if not isinstance(patch, str):
        return False
    added = [
        line[1:] for line in patch.splitlines()
        if line.startswith("+") and not line.startswith("+++")
    ]
    deleted = [
        line for line in patch.splitlines()
        if line.startswith("-") and not line.startswith("---")
    ]
    # Exactly one navigational link to the same new handoff; no rewritten
    # index content, arbitrary link, or additional path can pass this route.
    target = "](../handoffs/" + handoff["filename"].rsplit("/", 1)[1] + ")"
    if (deleted or len(added) != 1 or not added[0].startswith("- [")
            or not added[0].endswith(target)):
        return False
    raw, actual_blob = fetch_exact_file(
        prefix, handoff["filename"], head, token,
    )
    if actual_blob != handoff["sha"]:
        raise RoutineReviewError("research handoff Git blob changed at exact head")
    # Only explicitly UNADJUDICATED research is eligible. This marker is a
    # scope restriction, not evidence that any mathematical assertion is true.
    if (len(raw) > 100_000 or not raw.startswith(b"# Erd")
            or b"**Status:** PROVED_ON_PAPER_UNADJUDICATED" not in raw[:1000]):
        return False
    return True


# Bounded CM proof candidates may contain a research note and public exposition.
# This is negative applicability only, not a mathematical approval class.
CM_FORMAL_SOURCE = re.compile(
    r"fixtures/formal/CMDG-NAT-CONCORDANCE-001/CMDGCondensedCM4P3CM[A-Za-z0-9]+[.]lean"
)
CM_RESEARCH_NOTE = re.compile(r"research/cm/CM_[A-Z0-9_]+_[0-9]{3}[.]md")
CM_READER_PAGE = "docs/CONDENSED_MATHEMATICS_FOR_THE_PERPLEXED.md"


def bounded_cm_research_not_applicable(pr: dict, files: list[dict], head: str) -> bool:
    """Recognize new CM proof modules with their research narrative.

    Never certify content, recognize a specialist receipt, authorize admission,
    or change required checks. Unknown or protected companions fail closed.
    """
    verify_specialist_envelope(pr, files, head)
    seen: set[str] = set()
    modules = notes = 0
    for row in files:
        if not isinstance(row, dict):
            return False
        path = row.get("filename")
        if (not isinstance(path, str) or path in seen or protected_path(path)
                or row.get("previous_filename") is not None
                or not re.fullmatch(r"[0-9a-f]{40}", str(row.get("sha") or ""))):
            return False
        if CM_FORMAL_SOURCE.fullmatch(path) and row.get("status") == "added":
            modules += 1
        elif (CM_RESEARCH_NOTE.fullmatch(path) and row.get("status") == "added"
              and not OPERATIVE_DOCUMENT_ROLE.search(Path(path).stem)):
            notes += 1
        elif path == CM_READER_PAGE and row.get("status") == "modified":
            pass
        else:
            return False
        seen.add(path)
    return modules > 0 and notes == 1


# Negative applicability only: never an approval or certification profile.
PV_ROOT = "governance/erdos_proof_verification/"
PV_COHORT = re.compile(PV_ROOT + r"coverage/cohorts/[0-9]{4}-[0-9]{4}[.]json")
PV_B_EVIDENCE = re.compile(PV_ROOT + r"evidence/([0-9]{4})/B_[A-Z0-9_]+[.](?:json|md)")
PV_VALIDATORS = frozenset(("ci/validate_erdos_pv_full_coverage.py", "ci/test_erdos_pv_full_coverage.py"))


def bounded_erdos_b_not_applicable(pr: dict, files: list[dict], head: str,
                                  *, token: str, prefix: str) -> dict | None:
    """Recognize a selected Phase B return, not its mathematical validity.

    Require a single bounded ledger transition, new evidence, and exact
    companions. Never import candidate code or alter specialist authority.
    """
    verify_specialist_envelope(pr, files, head)
    if not all(isinstance(row, dict) for row in files):
        return None
    paths = [row.get("filename") for row in files]
    if not all(isinstance(path, str) for path in paths):
        return None
    cohorts = [path for path in paths if PV_COHORT.fullmatch(path)]
    evidence = {path for path in paths if PV_B_EVIDENCE.fullmatch(path)}
    if len(cohorts) != 1 or not evidence or len(set(paths)) != len(paths):
        return None
    ids = {PV_B_EVIDENCE.fullmatch(path)[1] for path in evidence}
    if len(ids) != 1:
        return None
    pid = ids.pop()
    if not 1 <= int(pid) <= 1221:
        return None
    return_path = PV_ROOT + f"evidence/{pid}/B_RETURN_BINDING_001.json"
    if return_path not in evidence:
        return None
    cohort = cohorts[0]
    support = set(paths) - evidence - {cohort}
    validators = support & PV_VALIDATORS
    if validators and validators != PV_VALIDATORS:
        return None
    support -= validators
    component = None
    companions = set()
    if support:
        components = [path for path in support if re.fullmatch(
            rf"governance/policy_components/erdos{pid}_[a-z0-9_]+[.]json", path)]
        if len(components) != 1:
            return None
        component = components[0]
        stem = Path(component).stem
        companions = {f"experiments/erdos_proof_verification/{stem}.py", f"tests/test_{stem}.py"}
        if support != companions | {component}:
            return None
    for row in files:
        path = row["filename"]
        expected_status = "modified" if path == cohort or path in validators else "added"
        if (protected_path(path) or row.get("previous_filename") is not None
                or row.get("status") != expected_status
                or not re.fullmatch(r"[0-9a-f]{40}", str(row.get("sha") or ""))):
            return None
    def checked_blob(path, revision, expected=None):
        raw, blob = fetch_exact_file(prefix, path, revision, token)
        actual = hashlib.sha1(b"blob " + str(len(raw)).encode() + b"\0" + raw).hexdigest()
        if actual != blob or (expected is not None and blob != expected):
            raise RoutineReviewError("Erdos bounded evidence blob mismatch")
        return raw
    base = pr["base"]["sha"]
    by_path = {row["filename"]: row["sha"] for row in files}
    before = json.loads(checked_blob(cohort, base))
    after = json.loads(checked_blob(cohort, head, by_path[cohort]))
    if not isinstance(before, dict) or not isinstance(after, dict):
        return None
    omit = lambda d, key: {k:v for k,v in d.items() if k != key}
    if omit(before, "items") != omit(after, "items"):
        return None
    old_rows, new_rows = before.get("items"), after.get("items")
    if not isinstance(old_rows, list) or not isinstance(new_rows, list) or len(old_rows) != len(new_rows):
        return None
    changed = [(a,b) for a,b in zip(old_rows,new_rows) if a != b]
    if len(changed) != 1:
        return None
    old, new = changed[0]
    if not isinstance(old, dict) or not isinstance(new, dict):
        return None
    if (old.get("problem_id") != int(pid) or new.get("problem_id") != int(pid)
            or old.get("triage_decision") != "SELECTED_WITH_MANIFEST"
            or old.get("scope") != "SOURCE_PROOF_OR_BOUNDED_RESULT"
            or old.get("mathcert_status") != "NOT_SUBMITTED" or old.get("certification_ref") is not None
            or old.get("closure_status") != "IN_PROGRESS"
            or omit(old, "stage_work_items") != omit(new, "stage_work_items")):
        return None
    prev, nxt = old.get("stage_work_items"), new.get("stage_work_items")
    if (not isinstance(prev, dict) or not isinstance(nxt, dict) or set(prev) != set("ABCD") or set(nxt) != set(prev)
            or not all(isinstance(x,dict) for x in (*prev.values(),*nxt.values()))
            or any(prev[k] != nxt[k] for k in "ACD")
            or any(prev[k].get("work_status") != "UNEXECUTED" for k in "CD")):
        return None
    if prev["A"].get("work_status") != "PROTECTED_ADMITTED" or not re.fullmatch(
            r"grandchallenge/MATH-PROGRAMME@[0-9a-f]{40}", str(prev["A"].get("protected_admission_ref") or "")):
        return None
    a,b = prev["B"], nxt["B"]
    allowed = {"work_status", "review_status", "evidence_refs", "source_lock_receipt", "semantic_equivalence_receipt", "adversarial_review_receipt", "blocker"}
    if (set(a) != set(b) or any(a[k] != b[k] for k in a if k not in allowed)
            or a.get("task_id") != f"ERDOS-PV-{pid}-B" or a.get("work_status") != "UNEXECUTED"
            or b.get("work_status") != "VERIFIED_BOUNDED" or b.get("review_status") != "ROLE_SCOPED_CRITICAL_PASS"
            or any(b.get(k) is not None for k in ("formal_replay_receipt", "axiom_report_receipt", "protected_admission_ref"))
            or b.get("source_lock_receipt") != PV_ROOT + f"triage/{pid}.json"
            or not isinstance(b.get("blocker"), str) or not b["blocker"]):
        return None
    refs = b.get("evidence_refs")
    if (not isinstance(refs, list) or not all(isinstance(x,str) for x in refs)
            or len(refs) != len(set(refs)) or set(refs) != evidence | companions
            or b.get("semantic_equivalence_receipt") not in evidence
            or b.get("adversarial_review_receipt") not in evidence):
        return None
    for path in sorted(set(paths) - {cohort}):
        raw = checked_blob(path, head, by_path[path])
        if path == return_path:
            r = json.loads(raw)
            if (not isinstance(r,dict) or r.get("record_type") != "ERDOS_PV_B_CLAIM_AND_WORKER_RETURN/1"
                    or r.get("assignment_id") != a["task_id"]
                    or r.get("source_issue_body_sha256") != old.get("source_issue_body_sha256")
                    or r.get("candidate_not_protected") is not True):
                return None
        if path == component:
            c = json.loads(raw)
            if (not isinstance(c,dict) or c.get("component_id") != Path(component).stem or c.get("schema_version") != "1.0.0"
                    or c.get("shards") != ["contracts", "repository-regression"]
                    or c.get("depends_on") != [] or c.get("paths") != {"exact": sorted(companions), "prefixes": [], "test_prefixes": []}):
                return None
    return {"assignment_id": a["task_id"], "candidate_base": base,
            "candidate_head": head, "file_blobs": by_path}


def report_erdos_b_not_applicable(record: dict) -> None:
    receipt = {"record_type": "GCL_ERDOS_BOUNDED_RETURN_REVIEW_APPLICABILITY/1", **record,
               "disposition": "NOT_APPLICABLE_NO_APPROVAL", "specialist_review": "NOT_PERFORMED",
               "review_posted": False, "app_approval": False, "semantic_review_validated": False,
               "mathematical_certification": False, "claim_promotion": False,
               "admission_granted": False, "protected_checks_waived": False}
    message = ("Bounded Erdős Phase B evidence return: automated approval is not applicable. "
               "No specialist review was performed. Existing protected checks and claim-promotion requirements remain binding.")
    print("::notice title=Bounded campaign reviewer abstained::" + message)
    print(json.dumps(receipt, sort_keys=True))
    if os.environ.get("GITHUB_STEP_SUMMARY"):
        with open(os.environ["GITHUB_STEP_SUMMARY"], "a", encoding="utf-8") as out:
            out.write("### " + message + "\n\n" + json.dumps(receipt, indent=2, sort_keys=True) + "\n")


def report_cm_research_not_applicable(head: str, files: list[dict]) -> None:
    record = {
        "record_type": "GCL_CM_RESEARCH_SPECIALIST_ROUTING/1",
        "candidate_head": head,
        "file_count": len(files),
        "formal_lane": "cmdg-cm4-p3",
        "disposition": "NOT_APPLICABLE_NO_APPROVAL",
        "specialist_domain": "MATHEMATICAL",
        "specialist_review": "PENDING_BEFORE_CLAIM_PROMOTION",
        "review_posted": False,
        "app_approval": False,
        "semantic_review_validated": False,
        "mathematical_certification": False,
        "claim_promotion": False,
        "admission_granted": False,
        "protected_checks_waived": False,
    }
    message = (
        "CM research source and narrative: App abstains; no automated "
        "approval or certification. Specialist review before claim promotion "
        "and existing protected checks and merge queue remain binding."
    )
    print("::notice title=CM research specialist routing::" + message)
    print(json.dumps(record, sort_keys=True))
    summary = os.environ.get("GITHUB_STEP_SUMMARY")
    if summary:
        with open(summary, "a", encoding="utf-8") as out:
            out.write("### CM research — delegated review not applicable\n\n"
                      + message + "\n\n" + json.dumps(record, indent=2, sort_keys=True)
                      + "\n")


def report_research_handoff_not_applicable(head: str, files: list[dict]) -> None:
    """Refer mathematical claims for specialist review; post NO approval."""
    record = {
        "record_type": "GCL_RESEARCH_HANDOFF_SPECIALIST_ROUTING/1",
        "candidate_head": head,
        "source_file": next(
            row["filename"] for row in files
            if RESEARCH_HANDOFF_RE.fullmatch(row["filename"])
        ),
        "index_file": RESEARCH_INDEX_PATH,
        "disposition": "NOT_APPLICABLE_NO_APPROVAL",
        "specialist_domain": "MATHEMATICAL",
        "specialist_review": "PENDING_BEFORE_CLAIM_PROMOTION",
        "source_semantic_review": "NOT_PERFORMED",
        "review_posted": False,
        "editorial_admission": "SUBJECT_TO_EXISTING_PROTECTED_CHECKS",
        "mathematical_certification": False,
        "claim_promotion": False,
        "protected_checks_waived": False,
    }
    message = (
        "RESEARCH_HANDOFF_SPECIALIST_ROUTE: matched exact-head unadjudicated "
        "research note with its one-line index reference. App abstains: "
        "no automated GitHub approval, mathematical certification, or source-"
        "semantic adjudication. Specialist review is required before claim "
        "promotion; protected branch checks and merge queue remain binding."
    )
    print("::notice title=Unadjudicated research handoff::" + message)
    print(json.dumps(record, sort_keys=True))
    summary = os.environ.get("GITHUB_STEP_SUMMARY")
    if summary:
        with open(summary, "a", encoding="utf-8") as out:
            out.write(
                "### Research handoff — specialist claim review pending\n\n"
                + message + "\n\n"
                + "This is a non-approval routing receipt; it does not "
                "waive any protected check or authorize publication.\n\n"
                + json.dumps(record, indent=2, sort_keys=True) + "\n"
            )


def report_documentary_review_not_applicable(
    head: str, files: list[dict], *,
    scope: str = "mixed_public_documentary_markdown_only",
) -> None:
    """Record a non-authoritative abstention, never a GitHub review or pass."""
    record = {
        "record_type": "GCL_DELEGATED_REVIEW_APPLICABILITY/1",
        "candidate_head": head,
        "file_count": len(files),
        "disposition": "NOT_APPLICABLE_NO_APPROVAL",
        "review_posted": False,
        "mathematical_certification": False,
        "claim_promotion": False,
        "protected_checks_waived": False,
        "scope": scope,
        "editorial_authority_granted": False,
        "app_approval": False,
        "semantic_review_validated": False,
        "admission_granted": False,
    }
    message = (
        "NOT_APPLICABLE_NO_APPROVAL: exact-head bounded documentary material "
        "is outside this narrow automated reviewer's approval authority. "
        "No GitHub review, certification, protected-check waiver, or claim "
        "promotion was issued. Existing protected policy and any substantive "
        "review remain authoritative."
    )
    print("::notice title=Delegated review abstained::" + message)
    print(json.dumps(record, sort_keys=True))
    summary = os.environ.get("GITHUB_STEP_SUMMARY")
    if summary:
        with open(summary, "a", encoding="utf-8") as out:
            out.write(
                "### Delegated review applicability: NOT_APPLICABLE_NO_APPROVAL\n\n"
                + message + "\n\n"
                + "This is not an approval check, specialist receipt, "
                "or evidence of mathematical validity.\n\n"
                + "```json\n" + json.dumps(record, indent=2, sort_keys=True)
                + "\n```\n"
            )

# RH-A26's two public explanatory pages and their four existing plate assets
# are not an automated mathematical approval class. Recognize only this bounded
# closure and report actual exact-head documentary review provenance.
RH_GUIDE = "docs/domains/rh_a26_why_the_proof_works.md"
RH_AUDIT = "docs/domains/rh_a26_audit_explained.md"
RH_PLATES = frozenset(f"docs/assets/rh-a26-bridge-{x}.svg" for x in "abcd")


def bounded_rh_documentary_review(pr: dict, files: list[dict], head: str) -> bool:
    verify_specialist_envelope(pr, files, head)
    if not 1 <= len(files) <= 6:
        return False
    paths = set()
    for row in files:
        path = row.get("filename")
        if (not isinstance(path, str) or path in paths or protected_path(path)
                or row.get("previous_filename")
                or not re.fullmatch(r"[0-9a-f]{40}", str(row.get("sha") or ""))):
            return False
        if path in (RH_GUIDE, RH_AUDIT):
            if row.get("status") != "modified":
                return False
        elif path in RH_PLATES:
            if row.get("status") not in ("added", "modified"):
                return False
        else:
            return False
        paths.add(path)
    return bool(paths & {RH_GUIDE, RH_AUDIT}) and (
        not paths & RH_PLATES or RH_GUIDE in paths)


def recorded_rh_documentary_review(number: int, head: str, *, token: str,
                                   prefix: str) -> dict:
    # This is a receipt of a logical review, not a semantic validator.
    # Same-system role separation is permitted; no App approval is possible.
    reviews = api("GET", f"{prefix}/pulls/{number}/reviews?per_page=100", token=token)
    if not isinstance(reviews, list) or len(reviews) >= 100:
        raise RoutineReviewError("RH documentary review inventory incomplete")
    for row in reviews:
        if not isinstance(row, dict):
            raise RoutineReviewError("invalid RH documentary review record")
    # A current-head changes-requested review must not be reported as cleared.
    if any(r.get("commit_id") == head and r.get("state") == "CHANGES_REQUESTED"
           for r in reviews):
        raise RoutineReviewError("RH documentary findings require disposition")
    for row in reversed(reviews):
        login = str((row.get("user") or {}).get("login") or "")
        body = str(row.get("body") or "")
        if (row.get("commit_id") == head and row.get("state") in ("COMMENTED", "APPROVED")
                and login and login.casefold() not in (APP_REVIEWER.casefold(), "gcl-release-trust")
                and isinstance(row.get("id"), int) and head in body
                and "logical_pass_id:" in body and "reviewer_system_id:" in body
                and "non_authoring_read_only" in body and "criteria:" in body.lower()
                and "finding:" in body.lower() and "unresolved:" in body.lower()):
            return {"review_id": row["id"], "reviewer_login": login,
                    "review_state": row["state"]}
    raise RoutineReviewError("RH documentary exact-head logical review not recorded")


def exact_head_nonauthor_review(
    pr: dict, number: int, head: str, *, token: str, prefix: str,
) -> str:
    """Require real GitHub non-author APPROVED provenance before abstaining.

    This proves only GitHub source-review custody, NEVER mathematical
    certification or delegated App authority. A dismissed, stale-head,
    author, or unreviewed PR must remain blocked.
    """
    reviews = api("GET", f"{prefix}/pulls/{number}/reviews?per_page=100",
                  token=token)
    if not isinstance(reviews, list) or len(reviews) >= 100:
        raise RoutineReviewError("research review inventory incomplete")
    author = ((pr.get("user") or {}).get("login") or "").casefold()
    if not author:
        raise RoutineReviewError("unattributable research candidate author")
    by_reviewer: dict[str, dict] = {}
    for row in reviews:
        if not isinstance(row, dict):
            raise RoutineReviewError("invalid GitHub review entry")
        login = ((row.get("user") or {}).get("login") or "").casefold()
        if not login:
            raise RoutineReviewError("unattributed GitHub review entry")
        previous = by_reviewer.get(login)
        if previous is None or (
            (row.get("submitted_at") or "", row.get("id") or 0)
            > (previous.get("submitted_at") or "", previous.get("id") or 0)
        ):
            by_reviewer[login] = row
    for login, review in by_reviewer.items():
        if (login != author and login != APP_REVIEWER.casefold()
                and review.get("state") == "APPROVED"
                and review.get("commit_id") == head):
            return login
    raise RoutineReviewError(
        "research-only candidate lacks current-head non-author APPROVED review"
    )


def report_delegated_review_not_applicable(
    head: str, files: list[dict], reviewer: str,
) -> None:
    """Report non-approval explicitly; a green job is NOT an App review."""
    message = (
        "NOT_APPLICABLE: mathematical research/test material is not "
        "eligible for automatic delegated App review. "
        "No approval or mathematical certification was issued; "
        "protected main checks and independent review remain separate."
    )
    print("::notice title=Delegated review not applicable::" + message)
    print(message)
    summary = os.environ.get("GITHUB_STEP_SUMMARY")
    if summary:
        with open(summary, "a", encoding="utf-8") as out:
            out.write(
                "### Delegated-review applicability: NOT_APPLICABLE\n\n"
                "This candidate contains bounded Erdős #41 research and tests. "
                "**No automated approval or mathematical certification was "
                "issued.** Its exact head is `" + head + "` and it changes "
                + str(len(files)) + " files. A distinct authenticated "
                "GitHub non-author APPROVED review exists at this exact head "
                "(reviewer: " + reviewer + "). This is source-review provenance "
                "only, **not mathematical certification**. Protected branch "
                "rules and required CI are unchanged.\n"
            )


def specialist_domain_for_file_manifest(files: list[dict]) -> str:
    """Use protected four-domain routing, retaining mainline operational exceptions."""
    if not files or len(files) > 100:
        raise RoutineReviewError("no exact candidate file inventory")
    paths = [row.get("filename") for row in files if isinstance(row, dict)]
    if len(paths) != len(files):
        raise RoutineReviewError("invalid candidate file inventory")
    domain = domain_for_paths(paths)
    if domain is None:
        raise RoutineReviewError("candidate specialist class unresolved or mixed")
    return domain


def verify_specialist_envelope(pr: dict, files: list[dict], head: str) -> None:
    if pr.get("state") != "open" or pr.get("draft"):
        raise RoutineReviewError("candidate is not ready")
    if not re.fullmatch(r"[0-9a-f]{40}", head):
        raise RoutineReviewError("invalid candidate SHA")
    if (pr.get("head") or {}).get("sha") != head:
        raise RoutineReviewError("head mismatch")
    if (pr.get("head") or {}).get("repo", {}).get("full_name") != REPOSITORY:
        raise RoutineReviewError("external candidate is ineligible")
    if (pr.get("base") or {}).get("ref") != "main":
        raise RoutineReviewError("candidate base is not protected main")
    if not re.fullmatch(r"[0-9a-f]{40}", str((pr.get("base") or {}).get("sha") or "")):
        raise RoutineReviewError("missing protected base identity")
    if (pr.get("user") or {}).get("login") in ("", None, APP_REVIEWER, "gcl-release-trust"):
        raise RoutineReviewError("App self-authorship excluded")
    if pr.get("changed_files") != len(files) or not (1 <= len(files) <= 100):
        raise RoutineReviewError("changed-file inventory incomplete")


def exact_specialist_disposition(pr: dict, files: list[dict], head: str,
                                 *, read_token: str) -> dict:
    """Consume only already protected domain reviews, not PR comments."""
    verify_specialist_envelope(pr, files, head)
    domain = specialist_domain_for_file_manifest(files)
    print(
        f"Specialist route: {domain}. Outside the automatic routine approval "
        "profiles; protected domain evidence is required for an App approval. "
        "This optional reviewer does not determine whether a reserved authority "
        "transition is sought or replace ordinary protected merge requirements.",
        flush=True,
    )
    source_token = os.environ.get("SPECIALIST_READ_TOKEN", "")
    if not source_token or not read_token:
        raise RoutineReviewError("specialist source credential unavailable")
    return protected_specialist_receipt(
        head=head, files=files, domain=domain,
        api_get=lambda path: api("GET", path, token=source_token),
        candidate_author=pr["user"]["login"],
    )


def review_body(head: str, decision: dict) -> str:
    """Exact-head mechanical permission with explicit noncertifying provenance."""
    mode = decision.get("disposition")
    if mode not in ("ROUTINE_BOUNDED", "PROTECTED_DOMAIN_EVIDENCE_RECOGNIZED"):
        raise RoutineReviewError("unauthorized reviewer disposition")
    if mode == "ROUTINE_BOUNDED":
        scope = (
            "Verifier and Adversary are non-authoring read-only *logical* "
            "audit passes of this protected controller, not separately "
            "independent theorem specialists."
        )
    else:
        scope = (
            "This controller recognized a prior separately protected "
            "domain-owned exact-material specialist receipt. The role review, "
            "its epistemic merit, and the original claim scope are owned "
            "by the source repository; the App does not generate them."
        )
    return (
        "GCL-DELEGATED-MATERIAL-ADMISSION-001 / "
        + mode + " / GitHub mechanical approval only.\n"
        + f"Exact PR head: {head}\n"
        + scope + "\n"
        + "No new mathematical certification, source-semantic adjudication, "
        "constitutional/security authority, or external-claim promotion "
        "is created. GH-OS native merge queue remains authoritative.\n"
        + "Bound evidence (JSON):\n```json\n"
        + json.dumps(decision, sort_keys=True, indent=2)
        + "\n```"
    )



# A one-shot, exact-content operational review. This is deliberately not a
# generic MATHCERT review capability, nor evidence of certification independence.
MC_REPO = "grandchallenge/MATHCERT"
MC_PR = 376
MC_HEAD = "1ad2ca4e4cbdf8d32c748d11f7c5751dafedce26"
MC_BASE = "84f0b27d00a2d1c8d032db469c8229d2611d9a7a"
MC_PATH = "governance/certification_platform_lane.json"
MC_OLD_BLOB = "320fa20c79edb3fa5aa2464fa8de5a1b567727c0"
MC_NEW_BLOB = "a6116cdc3f39977f62eb7eca0cdef648b92dd3c4"
MC_REGISTRATION_PATHS = [
    "ci/math_markdown_gate.py",
    "ci/math_markdown_transition.py",
    "tests/test_math_markdown_gate.py",
    "governance/ci_components/math_typography.json",
]
MC_CHECKS = frozenset({"certify", "policy / policy",
                       "security / action-policy", "routing-enforcement"})


def mc_registration_envelope(pr: dict, files: list[dict]) -> None:
    if (pr.get("number") != MC_PR or pr.get("state") != "open"
            or pr.get("draft") is not False or pr.get("changed_files") != 1
            or len(files) != 1 or pr.get("user", {}).get("login") != "fyremael"
            or pr.get("head", {}).get("sha") != MC_HEAD
            or pr.get("head", {}).get("repo", {}).get("full_name") != MC_REPO
            or pr.get("head", {}).get("ref") !=
                "platform/certification/math-typography-registration-20261209"
            or pr.get("base", {}).get("sha") != MC_BASE
            or pr.get("base", {}).get("repo", {}).get("full_name") != MC_REPO
            or pr.get("base", {}).get("ref") != "main"):
        raise RoutineReviewError("MATHCERT exact registration subject drift")
    row = files[0]
    if (row.get("filename"), row.get("status"), row.get("sha"),
            row.get("additions"), row.get("deletions")) != (
            MC_PATH, "modified", MC_NEW_BLOB, 4, 0) or row.get("previous_filename"):
        raise RoutineReviewError("MATHCERT registration material drift")


def mc_registration_delta(before: bytes, after: bytes) -> None:
    # Pin the exact bytes as well as testing the semantic delta. No candidate
    # Python, workflow, policy or executable is loaded or executed here.
    def blob(raw: bytes) -> str:
        return hashlib.sha1(f"blob {len(raw)}\0".encode() + raw).hexdigest()
    if blob(before) != MC_OLD_BLOB or blob(after) != MC_NEW_BLOB:
        raise RoutineReviewError("MATHCERT registration byte identity drift")
    old, new = json.loads(before), json.loads(after)
    paths = old["shared_platform_paths"]
    if any(x in paths for x in MC_REGISTRATION_PATHS):
        raise RoutineReviewError("registration already present in predecessor")
    expected = dict(old)
    insertion = paths.index("ci/check_ledgers.py") + 1
    expected["shared_platform_paths"] = (
        paths[:insertion] + MC_REGISTRATION_PATHS + paths[insertion:]
    )
    if new != expected:
        raise RoutineReviewError("MATHCERT registration changes non-registration fields")


def mc_registration_checks(checks: dict, statuses: dict) -> None:
    rows = checks.get("check_runs", [])
    if checks.get("total_count") != len(rows) or len(rows) >= 100:
        raise RoutineReviewError("MATHCERT check inventory incomplete")
    seen = set()
    for row in rows:
        name = row.get("name")
        if name not in MC_CHECKS:
            continue
        if (row.get("head_sha") != MC_HEAD
                or row.get("app", {}).get("slug") != "github-actions"
                or row.get("status") != "completed"
                or row.get("conclusion") != "success"):
            raise RoutineReviewError("MATHCERT exact check is not green: " + str(name))
        seen.add(name)
    if seen != MC_CHECKS:
        raise RoutineReviewError("MATHCERT required check inventory incomplete")
    if any(row.get("context") in MC_CHECKS and row.get("state") != "success"
           for row in statuses.get("statuses", [])):
        raise RoutineReviewError("MATHCERT conflicting required status")


def mc_public_check_evidence() -> tuple[dict, dict]:
    """Read only the two public GitHub evidence objects for the frozen PR head.

    The reviewing App has contents/pull-request permissions, not checks or
    statuses permissions. Public HTTPS GETs require neither extra grants nor
    a substitute write identity. No caller-supplied URL or token is accepted.
    """
    prefix = f"https://api.github.com/repos/{MC_REPO}/commits/{MC_HEAD}"
    result = []
    for suffix in ("/check-runs?per_page=100", "/status?per_page=100"):
        url = prefix + suffix
        request = urllib.request.Request(url, method="GET", headers={
            "Accept": "application/vnd.github+json",
            "X-GitHub-Api-Version": "2022-11-28",
            "User-Agent": "gcl-routine-review-001",
        })
        try:
            with urllib.request.urlopen(request, timeout=25) as response:
                if response.geturl() != url:
                    raise RoutineReviewError("MATHCERT public evidence endpoint redirected")
                data = json.load(response)
        except urllib.error.HTTPError as exc:
            raise RoutineReviewError(
                f"MATHCERT public evidence GET failed: HTTP {exc.code}"
            ) from exc
        if not isinstance(data, dict):
            raise RoutineReviewError("MATHCERT malformed public evidence object")
        result.append(data)
    checks, statuses = result
    rows = statuses.get("statuses")
    if (statuses.get("sha") != MC_HEAD or not isinstance(rows, list)
            or statuses.get("total_count") != len(rows) or len(rows) >= 100):
        raise RoutineReviewError("MATHCERT public status inventory incomplete or stale")
    return checks, statuses



def mc_installation_scope_diagnostic(token: str, installation: str, slug: str) -> int:
    """Diagnose effective token scope without touching PR #376 or writing."""
    if installation != "149809343" or slug != "gcl-release-trust":
        raise RoutineReviewError("unexpected Release Trust installation identity")
    # GitHub's installation-only endpoint reports the token's actual accessible
    # repositories. Do not log the credential or raw API response.
    result = api("GET", "/installation/repositories?per_page=100", token=token)
    if not isinstance(result, dict):
        raise RoutineReviewError("malformed installation inventory")
    rows = result.get("repositories")
    if (not isinstance(rows, list) or result.get("total_count") != len(rows)
            or len(rows) >= 100 or any(not isinstance(row, dict) for row in rows)):
        raise RoutineReviewError("incomplete installation repository inventory")
    names = [row.get("full_name") for row in rows]
    print(json.dumps({"record_type": "MC_RELEASE_TRUST_TOKEN_SCOPE/1",
                      "installation_id": installation, "app_slug": slug,
                      "repository_count": len(names), "mathcert_accessible": MC_REPO in names,
                      "exact_repository_scope": names == [MC_REPO],
                      "pr_access_tested": False, "review_posted": False}, sort_keys=True))
    if names != [MC_REPO]:
        raise RoutineReviewError("MATHCERT token repository scope mismatch")
    return 0


def mc_registration_review(token: str) -> int:
    prefix = f"/repos/{MC_REPO}"
    pr_url = f"{prefix}/pulls/{MC_PR}"
    files_url = pr_url + "/files?per_page=100"
    pr = api("GET", pr_url, token=token)
    files = api("GET", files_url, token=token)
    mc_registration_envelope(pr, files)
    before, old_blob = fetch_exact_file(prefix, MC_PATH, MC_BASE, token)
    after, new_blob = fetch_exact_file(prefix, MC_PATH, MC_HEAD, token)
    if (old_blob, new_blob) != (MC_OLD_BLOB, MC_NEW_BLOB):
        raise RoutineReviewError("MATHCERT returned blob mismatch")
    mc_registration_delta(before, after)
    mc_registration_checks(*mc_public_check_evidence())
    reviews = api("GET", pr_url + "/reviews?per_page=100", token=token)
    if len(reviews) >= 100:
        raise RoutineReviewError("MATHCERT review inventory incomplete")
    prior = [r for r in reviews if r.get("user", {}).get("login") == APP_REVIEWER
             and r.get("commit_id") == MC_HEAD and r.get("state") == "APPROVED"]
    if prior:
        print("Existing exact-head mechanical operational review; no duplicate")
        return 0
    mc_registration_envelope(api("GET", pr_url, token=token),
                             api("GET", files_url, token=token))
    response = api("POST", pr_url + "/reviews", token=token, payload={
        "event": "APPROVE", "commit_id": MC_HEAD,
        "body": (
            "GCL bounded mechanical operational disposition: exact one-file "
            "typography platform path registration, four additions only. "
            "Protected predecessor and candidate blobs and all four required "
            "exact-head checks verified. No executable change, certification, "
            "scientific independence, claim promotion, ruleset modification "
            "or bypass. This review is a native operational approval only."
        ),
    })
    if (response.get("state") != "APPROVED" or response.get("commit_id") != MC_HEAD
            or response.get("user", {}).get("login") != APP_REVIEWER):
        raise RoutineReviewError("MATHCERT native review readback mismatch")
    print(json.dumps({"record_type": "MC_ROUTINE_REGISTRATION_REVIEW/1",
                      "pr": MC_PR, "head": MC_HEAD, "review_id": response.get("id"),
                      "certification": False, "independence_claimed": False,
                      "ruleset_modified": False}, sort_keys=True))
    return 0

def main() -> int:
    with open(os.environ["GITHUB_EVENT_PATH"], encoding="utf-8") as file:
        event = json.load(file)
    if (event.get("inputs") or {}).get("mathcert_registration") == "true":
        if (os.environ.get("GITHUB_EVENT_NAME") != "workflow_dispatch"
                or os.environ.get("GITHUB_REF") != "refs/heads/main"
                or os.environ.get("GITHUB_REPOSITORY") != REPOSITORY
                or str((event.get("inputs") or {}).get("pr_number")) != str(MC_PR)):
            raise RoutineReviewError("MATHCERT registration dispatch outside exact scope")
        if (event.get("inputs") or {}).get("mathcert_diagnose") == "true":
            return mc_installation_scope_diagnostic(
                os.environ.get("REVIEW_APP_TOKEN", ""),
                os.environ.get("MC_INSTALLATION_ID", ""),
                os.environ.get("MC_APP_SLUG", ""),
            )
        return mc_registration_review(os.environ.get("REVIEW_APP_TOKEN", ""))
    resolved = candidate_number(event, os.environ.get("GITHUB_EVENT_NAME", ""))
    if resolved is None:
        print("No single eligible pull request bound to trusted workflow event; no action")
        return 0
    number, event_sha = resolved
    read_token = os.environ.get("GITHUB_TOKEN", "")
    review_token = os.environ.get("REVIEW_APP_TOKEN", "")
    prefix = f"/repos/{REPOSITORY}"
    pr = api("GET", f"{prefix}/pulls/{number}", token=read_token)
    head = str((pr.get("head") or {}).get("sha") or "")
    if event_sha and head != event_sha:
        raise RoutineReviewError("event SHA not current PR head")
    files = api("GET", f"{prefix}/pulls/{number}/files?per_page=100", token=read_token)
    # The protected registry supplies the sole authority for generic routine
    # profiles. Candidate PR text and branch content are never loaded as policy.
    # A material specialist route is permitted only with *preexisting*
    # domain-protected evidence bound to the complete candidate material.
    # The fallback cannot turn any unclassified edit into routine authority.
    try:
        evidence = delegated_classification(
            pr, files, head, token=read_token, prefix=prefix,
        )
        disposition = "ROUTINE_BOUNDED"
    except (MaterialAdmissionError, RoutineReviewError):
        # Research-only content has no protected automated approval class.
        # An expected abstention is a truthful NOT_APPLICABLE job result,
        # rather than a misleading test failure; it never posts a review.
        # Only explicitly recognized bounded mixed closures may abstain.
        # Unknown, malformed, or protected-path edits still fail closed or
        # require an independently protected specialist receipt.
        if bounded_research_not_applicable(pr, files, head):
            reviewer = exact_head_nonauthor_review(
                pr, number, head, token=read_token, prefix=prefix,
            )
            report_delegated_review_not_applicable(head, files, reviewer)
            return 0
        if bounded_rh_documentary_review(pr, files, head):
            review = recorded_rh_documentary_review(number, head, token=read_token, prefix=prefix)
            current = api("GET", f"{prefix}/pulls/{number}", token=read_token)
            if (current.get("state") != "open" or current.get("draft")
                    or (current.get("head") or {}).get("sha") != head
                    or (current.get("base") or {}).get("sha") != (pr.get("base") or {}).get("sha")
                    or current.get("changed_files") != len(files)):
                raise RoutineReviewError("RH documentary candidate changed during review readback")
            print(json.dumps({"record_type": "GCL_RH_DOCUMENTARY_REVIEW_READBACK/1",
                              "candidate_head": head, **review,
                              "review_posted": False, "app_approval": False,
                              "semantic_review_validated": False,
                              "mathematical_certification": False,
                              "protected_checks_waived": False}, sort_keys=True))
            return 0
        editorial_scope = None
        if bounded_public_presentation_not_applicable(
                pr, files, head, token=read_token, prefix=prefix):
            editorial_scope = (
                "public_editorial_entry_points_and_bound_companions"
                if any(row["filename"].startswith("tests/") for row in files)
                else "public_documentation_presentation_surface"
            )
        if editorial_scope is None and bounded_methodology_reference_not_applicable(
                pr, files, head, token=read_token, prefix=prefix):
            editorial_scope = "methodology_note_with_byte_checked_reference_companions"
        if editorial_scope is not None:
            # This route is a no-approval diagnostic, not a replacement
            # source-semantic or mathematical reviewer. Recheck exact head,
            # base, and file count before reporting the observed manifest.
            current = api("GET", f"{prefix}/pulls/{number}", token=read_token)
            if (current.get("state") != "open" or current.get("draft")
                    or (current.get("head") or {}).get("sha") != head
                    or (current.get("base") or {}).get("sha")
                        != (pr.get("base") or {}).get("sha")
                    or current.get("changed_files") != len(files)):
                raise RoutineReviewError("documentary candidate changed during abstention")
            verify_specialist_envelope(current, files, head)
            report_documentary_review_not_applicable(head, files, scope=editorial_scope)
            return 0
        if bounded_research_handoff_not_applicable(
            pr, files, head, token=read_token, prefix=prefix,
        ):
            # Recheck source identity before returning a non-approval receipt.
            current = api("GET", f"{prefix}/pulls/{number}", token=read_token)
            if (current.get("state") != "open" or current.get("draft")
                    or (current.get("head") or {}).get("sha") != head
                    or (current.get("base") or {}).get("sha")
                        != (pr.get("base") or {}).get("sha")
                    or current.get("changed_files") != len(files)):
                raise RoutineReviewError(
                    "research handoff changed during specialist routing"
                )
            report_research_handoff_not_applicable(head, files)
            return 0
        if bounded_cm_research_not_applicable(pr, files, head):
            # Read metadata and pinned blobs only; never execute candidate code.
            for row in files:
                _, blob = fetch_exact_file(prefix, row["filename"], head, read_token)
                if blob != row["sha"]:
                    raise RoutineReviewError("CM research blob does not match exact head")
            current = api("GET", f"{prefix}/pulls/{number}", token=read_token)
            if (current.get("base", {}).get("sha") != pr.get("base", {}).get("sha")
                    or not bounded_cm_research_not_applicable(current, files, head)):
                raise RoutineReviewError("CM research candidate changed during abstention")
            report_cm_research_not_applicable(head, files)
            return 0
        bounded_return = bounded_erdos_b_not_applicable(
            pr, files, head, token=read_token, prefix=prefix,
        )
        if bounded_return is not None:
            current = api("GET", f"{prefix}/pulls/{number}", token=read_token)
            verify_specialist_envelope(current, files, head)
            if current["base"]["sha"] != bounded_return["candidate_base"]:
                raise RoutineReviewError("Erdos bounded candidate changed during abstention")
            report_erdos_b_not_applicable(bounded_return)
            return 0
        evidence = exact_specialist_disposition(
            pr, files, head, read_token=read_token,
        )
        disposition = "PROTECTED_DOMAIN_EVIDENCE_RECOGNIZED"
    checks = api("GET", f"{prefix}/commits/{head}/check-runs?per_page=100", token=read_token)
    statuses = api("GET", f"{prefix}/commits/{head}/status", token=read_token)
    if checks.get("total_count", 0) > 100:
        raise RoutineReviewError("check run pagination unknown")
    required_contexts_green(checks.get("check_runs", []), statuses.get("statuses", []))
    reviews = api("GET", f"{prefix}/pulls/{number}/reviews?per_page=100", token=read_token)
    if len(reviews) >= 100:
        raise RoutineReviewError("review pagination unknown")
    if any(
        (r.get("user") or {}).get("login") == APP_REVIEWER
        and r.get("state") == "APPROVED" and r.get("commit_id") == head
        for r in reviews
    ):
        print("Already reviewed at exact head; idempotent no-op")
        return 0
    fresh = api("GET", f"{prefix}/pulls/{number}", token=read_token)
    if ((fresh.get("head") or {}).get("sha") != head or
            (fresh.get("base") or {}).get("sha") != (pr.get("base") or {}).get("sha") or
            fresh.get("state") != "open"):
        raise RoutineReviewError("PR mutated during admission preflight")
    response = api("POST", f"{prefix}/pulls/{number}/reviews", token=review_token, payload={
        "event": "APPROVE",
        "commit_id": head,
        "body": review_body(head, {"disposition": disposition, "material_evidence": evidence}),
    })
    if response.get("state") != "APPROVED":
        raise RoutineReviewError("GitHub did not record an approved App review")
    print(f"Agent-driven bounded routine review recorded on PR #{number} at {head}")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (RoutineReviewError, ReceiptError, MaterialAdmissionError, OSError, KeyError, ValueError) as error:
        print("Fail closed: " + str(error), file=sys.stderr)
        sys.exit(1)
