"""Lossless league seed sharding, no changes to policies or match budgets."""
import argparse,hashlib,json
from pathlib import Path
SOURCE=Path(__file__).with_name("arena.py")
SHA="33bba354171c31ad07d3b5a228c5e2f1abe8e67b7379b637520b6196dfc0838f"
SEEDS=(811,812,813)
def shard(seed):
    source=SOURCE.read_bytes()
    assert hashlib.sha256(source).hexdigest()==SHA
    s=source.decode()
    assert s.count("for seed in (811,812,813):")==2
    s=s.replace("for seed in (811,812,813):",f"for seed in ({seed},):")
    ns={"__name__":"arena_shard"};exec(compile(s,str(SOURCE),"exec"),ns)
    return ns["league"]()
def merge(directory):
    shards=[json.loads((directory/f"league-{s}.json").read_text()) for s in SEEDS]
    train=[r for j in shards for r in j["train"]]
    rows=[r for game in ("hanabi","kuhn_poker") for j in shards for r in j["matches"] if r["game"]==game]
    assert sum(r["episodes"] for r in train)==480
    assert sum(r["episodes"] for r in rows if r["game"]=="hanabi")==5760
    assert sum(r["episodes"] for r in rows if r["game"]=="kuhn_poker")==6000
    summary={}
    for row in rows:
        key=row["game"]+":"+"/".join(row["agents"])
        a=summary.setdefault(key,[0,0.,0.]);a[0]+=row["episodes"];a[1]+=sum(x[0] for x in row["returns"]);a[2]+=sum(x[1] for x in row["returns"])
    return {"protocol":"DUG-ARENA-001","train":train,"matches":rows,"scoreboard":{k:{"episodes":a[0],"returns":[a[1]/a[0],a[2]/a[0]]} for k,a in sorted(summary.items())}}
if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--seed",type=int,choices=SEEDS);p.add_argument("--merge",type=Path);a=p.parse_args()
    assert (a.seed is None)!=(a.merge is None)
    print(json.dumps(shard(a.seed) if a.seed else merge(a.merge),indent=2,sort_keys=True))
