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



# Stage 2: retain native last-pusher separation, without changing production.
CANARY_RULESET = 29636593
STAGE2_BASE = "4cca6d01e1c33c4038b694aec92bd2ff261b4639"


def qualify_last_push(client, *, apply=False):
    prefix = "/repos/" + REPO
    main_path = f"{prefix}/rulesets/{MAIN_RULESET}"
    tag_path = f"{prefix}/rulesets/{TAG_RULESET}"
    isolated_path = f"{prefix}/rulesets/{CANARY_RULESET}"
    main = client.request("GET", main_path)
    tags = client.request("GET", tag_path)
    predecessor = proposed_canary(main)
    if (tags.get("id") != TAG_RULESET or tags.get("target") != "tag"
            or tags.get("enforcement") != "active"):
        raise ValueError("immutable tag protection identity drift")
    branch = client.request("GET", prefix + "/git/ref/heads/" + CANARY_BRANCH)
    if (branch.get("ref") != "refs/heads/" + CANARY_BRANCH
            or branch.get("object", {}).get("sha") != STAGE2_BASE):
        raise ValueError("stage 2 isolated branch identity drift")
    inventory = client.request("GET", prefix + "/rulesets?per_page=100")
    if (not isinstance(inventory, list) or len(inventory) != 3
            or {row.get("id") for row in inventory} != {MAIN_RULESET, TAG_RULESET, CANARY_RULESET}):
        raise ValueError("ruleset inventory drift")
    target = copy.deepcopy(predecessor)
    pr_rule(target)["require_last_push_approval"] = True
    before = client.request("GET", isolated_path)
    if before.get("id") != CANARY_RULESET:
        raise ValueError("isolated ruleset identity drift")
    if projection(before) not in (projection(predecessor), projection(target)):
        raise ValueError("isolated ruleset outside exact stage 2 scope")
    changed = apply and projection(before) == projection(predecessor)
    if changed:
        # The sole write strengthens the isolated rule; no production PUT.
        client.request("PUT", isolated_path, target)
    after = client.request("GET", isolated_path)
    if after.get("id") != CANARY_RULESET or projection(after) != projection(target if apply else before):
        raise ValueError("stage 2 isolated rule readback mismatch")
    if projection(client.request("GET", main_path)) != projection(main):
        raise ValueError("production main protection drift")
    if projection(client.request("GET", tag_path)) != projection(tags):
        raise ValueError("production tag protection drift")
    return {
        "record_type": "MC_REVIEW_GATE_LAST_PUSH_QUALIFICATION/1",
        "branch": CANARY_BRANCH, "base_sha": STAGE2_BASE,
        "canary_ruleset_id": CANARY_RULESET, "changed": changed,
        "last_push_approval": pr_rule(after)["require_last_push_approval"],
        "isolated_rule_digest": digest(projection(after)),
        "production_main_digest": digest(projection(main)),
        "production_tags_digest": digest(projection(tags)),
        "production_review_gate_unchanged": True,
        "zero_approval_routine_merge_verified": False,
        "reserved_independence_verified": False,
        "production_migration_authorized_to_apply": False,
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--mode", choices=("validate", "verify", "apply"), required=True)
    parser.add_argument("--stage", choices=("initial", "last-push"), default="initial")
    parser.add_argument("--evidence", type=Path, default=Path("mathcert-review-gate-qualification.json"))
    args = parser.parse_args()
    if args.mode == "validate":
        print("PASS: isolated qualification only; no production migration operation")
        return
    if os.environ.get("GITHUB_REF") != "refs/heads/main" or os.environ.get("GITHUB_REPOSITORY") != "grandchallenge/MATH-PROGRAMME":
        raise SystemExit("qualification must run from protected Programme main")
    from release_trust_admin import GitHubClient
    client = GitHubClient(os.environ.get("GCL_REPOSITORY_ADMIN_TOKEN", ""), "2022-11-28")
    operation = qualify_last_push if args.stage == "last-push" else qualification
    receipt = operation(client, apply=args.mode == "apply")
    args.evidence.write_text(json.dumps(receipt, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(receipt, sort_keys=True))


if __name__ == "__main__":
    main()
