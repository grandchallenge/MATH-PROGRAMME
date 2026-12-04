"""Partition full audits without changing logical replay coverage."""
from collections import Counter
import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
# Scientific estate replay is explicitly requested, never clock-triggered.
AUDIT_EVENTS = {"workflow_dispatch"}
AUDIT_MODES = {"manual_full"}
OZ_RUNTIME_INPUTS = {
    "requirements/oz_source_revision_delta.txt",
    ".python-version", "pyproject.toml", "sitecustomize.py", "usercustomize.py",
}

def oz_direct_inputs(paths):
    """Inputs owned by the dedicated OZ test lane, not generic CI changes."""
    return any(path.startswith(("tests/test_oz", "governance/odd_zeta/"))
               or path in OZ_RUNTIME_INPUTS for path in paths)

def oz_campaign_inputs(paths):
    return any(path.startswith("campaigns/odd_zeta/") for path in paths)

LATE_STAGE = re.compile(r"^OZ-RT-BZ-T3-0[1-9][0-9](?:-[A-Z])?(?=-)")
LATE_SCRIPT = re.compile(r"^campaigns/odd_zeta/OZ_RT_BZ_T3_0[1-9][0-9](?:_[A-Z])?/")
OZ_COMMAND = ["python3", "ci/policy_oz_replay.py", "--mode", "routed", "--report-json", "oz-test-timing.json"]
CAMPAIGN_COMMAND = ["python3", "ci/validate_campaign_replays.py"]

def assert_partition(whole, groups):
    if (not whole or len(set(whole)) != len(whole) or not groups
            or any(not group for group in groups.values())
            or Counter(whole) != Counter(item for group in groups.values() for item in group)):
        raise RuntimeError("audit partition must cover each governed item exactly once")

def oz_partitions(modules):
    whole = list(modules)
    groups = {f"heavy-{i//3:02d}": whole[i:i+3] for i in range(0, len(whole), 3)}
    assert_partition(whole, groups)
    return groups

def campaign_partitions(registry):
    whole = [row["id"] for row in registry["entries"]]
    prefix, stages, prior = [], {}, None
    for row in registry["entries"]:
        label, script = row["id"], row["command"][1]
        stage = LATE_STAGE.match(label)
        if not stage:
            if stages:
                raise RuntimeError("audit registry nonlate entry after late stage; explicit ordering required")
            prefix.append(label)
            continue
        if not LATE_SCRIPT.match(script):
            raise RuntimeError(f"audit late-stage script identity drift: {label}")
        key = stage.group()
        if key != prior and key in stages:
            raise RuntimeError(f"audit noncontiguous dependent stage: {key}")
        stages.setdefault(key, []).append(row)
        prior = key
    # Keep the write-capable prefix sequential; later source-locked
    # producer/verifier pairs stay together under their existing budgets.
    groups, batch, cost = {"early": prefix}, [], 0
    for key, rows in stages.items():
        budget = sum(row["timeout_seconds"] for row in rows)
        if budget > 1200:
            raise RuntimeError(f"audit stage exceeds partition envelope: {key}")
        if batch and cost + budget > 1200:
            groups[f"late-{len(groups)-1:02d}"] = batch
            batch, cost = [], 0
        batch.extend(row["id"] for row in rows)
        cost += budget
    if batch:
        groups[f"late-{len(groups)-1:02d}"] = batch
    assert_partition(whole, groups)
    return groups

def audit_aliases(data, root=ROOT):
    from policy_oz_replay import HEAVY_MODULES, HEAVY_MODULE_TIMEOUT_OVERRIDES
    shards = data["shards"]
    if shards["oz"] != [OZ_COMMAND] or shards["campaigns"].count(CAMPAIGN_COMMAND) != 1:
        raise RuntimeError("audit partition source command identity drift")
    oz_groups = oz_partitions(HEAVY_MODULES)
    if any(sum(HEAVY_MODULE_TIMEOUT_OVERRIDES.get(m, 420) for m in g) > 1560 for g in oz_groups.values()):
        raise RuntimeError("OZ audit partition exceeds bounded replay envelope")
    registry = json.loads((root / "ci/campaign_replay_registry.json").read_text())
    return {
        "audit-oz-fast": ("oz", "fast"),
        **{f"audit-oz-{key}": ("oz", key) for key in oz_groups},
        "audit-campaigns-rest": ("campaigns", "rest"),
        **{f"audit-campaigns-{key}": ("campaigns", key) for key in campaign_partitions(registry)},
    }

def execution_shards(logical, mode, data, root=ROOT):
    if mode not in AUDIT_MODES:
        return list(logical)
    if set(logical) != set(data["shards"]) or len(logical) != len(data["shards"]):
        raise RuntimeError("full audit logical shard coverage drift")
    aliases = audit_aliases(data, root)
    return [name for shard in logical for name in (
        [key for key, val in aliases.items() if val[0] == shard]
        if shard in {"oz", "campaigns"} else [shard]
    )]

def command_partition(data, physical, event, root=ROOT):
    if physical.startswith("audit-"):
        if event not in AUDIT_EVENTS:
            raise RuntimeError("audit partition forbidden for ordinary transition")
        aliases = audit_aliases(data, root)
        if physical not in aliases:
            raise RuntimeError("unknown audit partition")
        logical, partition = aliases[physical]
        commands = list(enumerate(data["shards"][logical], 1))
        if logical == "campaigns":
            commands = [(i, cmd) for i, cmd in commands
                        if (cmd != CAMPAIGN_COMMAND) == (partition == "rest")]
        return logical, partition, commands
    if event == "schedule" and physical == "oz":
        raise RuntimeError("scheduled scientific OZ execution forbidden")
    if event in AUDIT_EVENTS and physical in {"oz", "campaigns"}:
        raise RuntimeError("full audit requires the partitioned execution matrix")
    commands = data.get("shards", {}).get(physical)
    if not isinstance(commands, list) or not commands:
        raise RuntimeError(f"unknown or empty policy shard: {physical}")
    return physical, None, list(enumerate(commands, 1))
