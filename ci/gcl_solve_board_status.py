#!/usr/bin/env python3
"""Bounded Solve-only Project #2 projection; reuse protected Solve validator.

No issue, label, reservation, return or mathematical mutation. Missing board
membership is not repaired here. No full cross-repository inventory.
"""
import argparse
import importlib.util
import json
import os
from pathlib import Path
import subprocess

REPO = "grandchallenge/MATHSOLVE"
PROJECT_ID = "PVT_kwDOB9Ao_c4Blwur"


def load_solve(root):
    path = root / "ci/gcl_worker_queue_project_status.py"
    spec = importlib.util.spec_from_file_location("solve_status", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def graphql(q, query, **variables):
    # gh api -f query sends a GraphQL POST; variables are literal typed inputs.
    args = ["api", "graphql", "-f", "query=" + query]
    for key, value in variables.items():
        args.extend(["-f", f"{key}={value}"])
    data = json.loads(q.gh(args))
    if data.get("errors"):
        raise RuntimeError("GraphQL read failed: " + str(data["errors"])[:400])
    return data["data"]


def snapshots(q, numbers):
    out = {}
    for start in range(0, len(numbers), 20):
        batch = numbers[start:start+20]
        parts = [
            f'i{n}:issue(number:{n}){{number state labels(first:100){{totalCount nodes{{name}}}} '
            'projectItems(first:100){pageInfo{hasNextPage} nodes{id project{id} '
            'fieldValueByName(name:"Status"){... on ProjectV2ItemFieldSingleSelectValue{name}}}}}'
            for n in batch]
        repo = graphql(q, 'query{repository(owner:"grandchallenge",name:"MATHSOLVE"){'+
                       ''.join(parts)+'}}')["repository"]
        for n in batch:
            x = repo.get(f"i{n}")
            if not x or x["number"] != n:
                raise ValueError(f"#{n}: missing registry issue")
            if x["labels"]["totalCount"] != len(x["labels"]["nodes"]) or x["projectItems"]["pageInfo"]["hasNextPage"]:
                raise ValueError(f"#{n}: incomplete labels or Project membership")
            out[n] = x
    return out


def candidate(q, n, snap):
    labels = {x["name"] for x in snap["labels"]["nodes"]}
    items = [x for x in snap["projectItems"]["nodes"] if x["project"]["id"] == PROJECT_ID]
    if len(items) > 1:
        raise ValueError(f"#{n}: duplicate Project #2 membership")
    if snap["state"] != "OPEN":
        if snap["state"] != "CLOSED" or "gcl-state:available" in labels:
            raise ValueError(f"#{n}: invalid terminal discovery")
        return None, "closed"
    fields = q.issue_fields(REPO,n)
    state = q.single_select_value(fields,"GCL State")
    if not items:
        if state not in {"RETURNED","CLOSED"} or "gcl-state:available" in labels:
            raise ValueError(f"#{n}: live nonterminal registry job missing Project #2")
        return None, "historical_off_board"
    item = items[0]
    status = (item["fieldValueByName"] or {}).get("name")
    # RETURNED is an existing cross-programme board option, and an empty
    # Status is presentation only. Neither is an authority to alter lifecycle.
    if status not in (None,"RETURNED","Todo","In Progress","Done"):
        raise ValueError(f"#{n}: unknown board status {status!r}")
    row = q.validated_item({
        "content":{"repository":REPO,"number":n,"url":f"https://github.com/{REPO}/issues/{n}"},
        "id":item["id"],"status":status if status in ("Todo","In Progress","Done") else "Todo",
        "labels":list(labels)},fields)
    row["from_status"] = status
    return row, None


def require_apply_context(q):
    expected = {
        "GITHUB_ACTIONS":"true",
        "GITHUB_REPOSITORY":"grandchallenge/MATH-PROGRAMME",
        "GITHUB_REF":"refs/heads/main",
        "GITHUB_WORKFLOW_REF":"grandchallenge/MATH-PROGRAMME/.github/workflows/gcl-solve-board-status.yml@refs/heads/main",
    }
    if any(os.environ.get(k)!=v for k,v in expected.items()):
        raise ValueError("apply requires protected Programme board workflow")
    installation=json.loads(q.gh(["api","installation/repositories?per_page=100"]))
    if installation.get("total_count")!=1 or {r["full_name"] for r in installation.get("repositories",[])}!={"grandchallenge/MATH-PROGRAMME"}:
        raise ValueError("Council Clerk installation scope drift")


def main():
    p=argparse.ArgumentParser()
    p.add_argument("--solve-root",type=Path,required=True)
    p.add_argument("--receipt",type=Path,required=True)
    p.add_argument("--apply",action="store_true")
    a=p.parse_args()
    q=load_solve(a.solve_root)
    head=subprocess.check_output(["git","-C",str(a.solve_root),"rev-parse","HEAD"],text=True).strip()
    def check_head():
        remote=json.loads(q.gh(["api",f"repos/{REPO}/git/ref/heads/main"]))["object"]["sha"]
        if remote != head:
            raise ValueError("protected Solve main moved; repeat from current head")
    report={"schema":"GCL-SOLVE-BOARD-STATUS/1","protected_solve_head":head,
            "verified":False,"applied":False,"rows":[],"skipped":[]}
    try:
        if a.apply:
            require_apply_context(q)
        check_head()
        binding=json.loads(q.PROJECT_BINDING.read_text())
        if binding["project"]["id"] != PROJECT_ID:
            raise ValueError("Project #2 binding mismatch")
        jobs=json.loads(q.JOBS.read_text())["jobs"]
        nums=[j["issue_number"] for j in jobs]
        if not nums or len(nums)!=len(set(nums)) or any(type(n) is not int or n<1 for n in nums):
            raise ValueError("invalid registry issue set")
        report["registry_count"]=len(nums)
        initial=snapshots(q,nums)
        for n in nums:
            row,reason=candidate(q,n,initial[n])
            if row: report["rows"].append(row)
            else: report["skipped"].append({"issue":n,"reason":reason})
        changes=[r for r in report["rows"] if r["from_status"]!=r["to_status"]]
        report["changes"]=len(changes)
        if a.apply:
            options=q.live_status_options(binding)
            field=binding["project_status_field"]["field_id"]
            for row in changes:
                n=row["issue"]
                fresh,_=candidate(q,n,snapshots(q,[n])[n])
                if fresh != row:
                    raise ValueError(f"#{n}: concurrent change before write")
                # One exact mutation, never retry uncertain or denied writes.
                q.gh(["project","item-edit","--id",row["item_id"],"--project-id",PROJECT_ID,
                      "--field-id",field,"--single-select-option-id",options[row["to_status"]]])
                verified,_=candidate(q,n,snapshots(q,[n])[n])
                if (not verified or verified["item_id"]!=row["item_id"] or
                    verified["state"]!=row["state"] or verified["from_status"]!=row["to_status"]):
                    raise ValueError(f"#{n}: exact status readback failed")
            final=snapshots(q,nums)
            rows={r["issue"]:r for r in report["rows"]}
            skips={r["issue"]:r["reason"] for r in report["skipped"]}
            for n in nums:
                latest,reason=candidate(q,n,final[n])
                if n in skips:
                    if latest is not None or reason!=skips[n]:
                        raise ValueError(f"#{n}: previously excluded lifecycle changed")
                    continue
                row=rows[n]
                if (not latest or latest["item_id"]!=row["item_id"] or
                    latest["state"]!=row["state"] or
                    latest["from_status"]!=row["to_status"]):
                    raise ValueError(f"#{n}: final authoritative board mismatch")
            report["verified_count"]=len(rows)
            check_head()
            report.update(verified=True,applied=True)
    except Exception as exc:
        report["blocker"]=f"{type(exc).__name__}: {exc}"
        raise
    finally:
        a.receipt.parent.mkdir(parents=True,exist_ok=True)
        a.receipt.write_text(json.dumps(report,indent=2,sort_keys=True)+"\n")
        print(json.dumps({k:v for k,v in report.items() if k not in ("rows","skipped")}))
if __name__=="__main__":
    main()
