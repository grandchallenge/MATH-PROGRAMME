#!/usr/bin/env python3
"""Wake adapter for the existing intake controller, using the operator's gh session.
No App credentials, new scheduler, evidence write, approval or merge authority.
"""
from __future__ import annotations
import argparse, fcntl, hashlib, json, os, re, subprocess, time
from pathlib import Path
from typing import Any
try:
    from ci.ns_ci_intake_pr_controller import (Github, ControllerError, list_intake_branches,
        validate_candidate, find_open_pr, OWNER, REPO)
except ModuleNotFoundError:
    from ns_ci_intake_pr_controller import (Github, ControllerError, list_intake_branches,
        validate_candidate, find_open_pr, OWNER, REPO)

PROGRAMME = "grandchallenge/MATH-PROGRAMME"
WORKFLOW = "ns-ci-intake-pr-controller.yml"
RUNS = f"/repos/{PROGRAMME}/actions/workflows/{WORKFLOW}/runs?per_page=20&branch=main"

class OperatorRead(Github):
    def __init__(self):
        super().__init__("")
    def request(self, method, path, payload=None):
        if method != "GET" or payload is not None:
            raise ControllerError("wake adapter API is read-only")
        p = subprocess.run(["gh","api",path], capture_output=True, text=True, timeout=40)
        if p.returncode:
            # Expose only the status class, not arbitrary response content.
            m=re.search(r"HTTP (\d{3})",p.stderr)
            raise ControllerError(f"GET {path} failed: HTTP {m[1]}" if m else f"GET {path} failed")
        return json.loads(p.stdout)

def observe(gh):
    actionable=[]; pending=[]; errors=[]
    for branch in list_intake_branches(gh):
        try:
            item=validate_candidate(gh,branch)
            if item["state"]=="ALREADY_PROTECTED":
                continue
            ref=gh.request("GET",f"/repos/{OWNER}/{REPO}/git/ref/heads/{branch}")["object"]["sha"]
            if not re.fullmatch(r"[0-9a-f]{40}",ref):
                raise ControllerError("invalid intake head")
            row=dict(branch=branch,dispatch_id=item["dispatch_id"],head=ref,
                     comment_id=item["github_comment_id"],state=item["state"])
            if item["state"]=="PR_REQUIRED":
                actionable.append(row)
            elif item["state"]=="OPEN_PR_EXISTS":
                pr=find_open_pr(gh,branch)
                if not pr or pr.get("head",{}).get("sha")!=ref:
                    raise ControllerError("PR identity drift")
                live=gh.request("GET",f"/repos/{OWNER}/{REPO}/pulls/{pr['number']}")
                if (live.get("head",{}).get("sha")!=ref or live.get("state")!="open"
                    or live.get("base",{}).get("ref")!="main"
                    or live.get("user",{}).get("login")!="gcl-release-trust[bot]"):
                    raise ControllerError("PR authority or identity drift")
                row.update(pr=pr["number"],mergeable_state=live.get("mergeable_state"))
                (actionable if row["mergeable_state"] in ("clean","unstable") else pending).append(row)
            else:
                raise ControllerError("unexpected candidate state")
        except ControllerError as e:
            errors.append({"branch":branch,"error":str(e)})
    return {"actionable":actionable,"pending":pending,"errors":errors}

def runs(gh):
    obj=gh.request("GET",RUNS)
    if not isinstance(obj,dict) or not isinstance(obj.get("workflow_runs"),list):
        raise ControllerError("workflow inventory malformed")
    return obj["workflow_runs"]

def fingerprint(items):
    return hashlib.sha256(json.dumps(items,sort_keys=True,separators=(",",":")).encode()).hexdigest()

def save(path,state):
    tmp=path.with_suffix(".tmp")
    with tmp.open("w") as f:
        json.dump(state,f,sort_keys=True);f.write("\n");f.flush();os.fsync(f.fileno())
    os.replace(tmp,path)
    fd=os.open(path.parent,os.O_RDONLY|os.O_DIRECTORY)
    try:os.fsync(fd)
    finally:os.close(fd)

def exact_run(row, actor):
    return (row.get("event")=="workflow_dispatch" and row.get("head_branch")=="main"
            and row.get("path")==".github/workflows/"+WORKFLOW
            and row.get("actor",{}).get("login")==actor)

def wake(gh,path,apply=False):
    result=observe(gh)
    rs=runs(gh)
    old=json.loads(path.read_text()) if apply and path.exists() else {}
    if old.get("phase")=="DISPATCHING":
        observed=[r for r in rs if r["id"] not in old["prior_run_ids"] and
                  exact_run(r,old["actor"]) and r["created_at"]>=old["requested_utc"]]
        if len(observed)!=1:
            return dict(result,status="WAKE_EFFECT_UNRESOLVED",journal=old)
        old.update(phase="OBSERVED",run_id=observed[0]["id"]);save(path,old)
    active=[r["id"] for r in rs if r["status"]!="completed"]
    if active:
        return dict(result,status="CONTROLLER_ACTIVE",run_ids=active)
    if not result["actionable"]:
        return dict(result,status="ATTENTION_REQUIRED" if result["errors"] else
                    "NATIVE_PROTECTION_PENDING" if result["pending"] else "NO_ACTIONABLE_BACKLOG")
    key=fingerprint(result["actionable"])
    if not apply:
        return dict(result,status="WOULD_WAKE",fingerprint=key)
    if old.get("fingerprint")==key:
        return dict(result,status="UNCHANGED_BACKLOG_AFTER_WAKE",journal=old)
    actor=gh.request("GET","/user").get("login")
    if not isinstance(actor,str) or not actor:
        raise ControllerError("wake actor unavailable")
    from datetime import datetime,timezone
    journal={"phase":"DISPATCHING","fingerprint":key,"actor":actor,"prior_run_ids":[r["id"] for r in rs],
             "requested_utc":datetime.now(timezone.utc).isoformat(timespec="seconds").replace("+00:00","Z")}
    save(path,journal)
    try:
        p=subprocess.run(["gh","workflow","run",WORKFLOW,"-R",PROGRAMME,"--ref","main"],
                         capture_output=True,text=True,timeout=40)
        m=re.search(r"/actions/runs/(\d+)",p.stdout)
        if p.returncode==0 and m:
            run_id=int(m[1])
            live=gh.request("GET",f"/repos/{PROGRAMME}/actions/runs/{run_id}")
            if exact_run(live,actor):
                journal.update(phase="OBSERVED",run_id=run_id);save(path,journal)
                return dict(result,status="CONTROLLER_WAKE_OBSERVED",run_id=run_id)
    except (subprocess.SubprocessError,ControllerError):
        pass
    return dict(result,status="WAKE_EFFECT_UNRESOLVED",journal=journal)

def main():
    p=argparse.ArgumentParser();p.add_argument("--journal",type=Path,required=True);p.add_argument("--apply",action="store_true");a=p.parse_args()
    if a.apply:
        a.journal.parent.mkdir(mode=0o700,parents=True,exist_ok=True)
        with a.journal.with_suffix(".lock").open("a") as lock:
            fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
            r=wake(OperatorRead(),a.journal,True)
    else:
        r=wake(OperatorRead(),a.journal)
    print(json.dumps(r,sort_keys=True))
    return 2 if r["errors"] or r["status"] in {"WAKE_EFFECT_UNRESOLVED","UNCHANGED_BACKLOG_AFTER_WAKE"} else 0

if __name__=="__main__":
    raise SystemExit(main())
