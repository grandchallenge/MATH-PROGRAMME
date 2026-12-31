"""Verify the frozen league report and extract the prespecified focal scores."""
import gzip, hashlib, json, math, sys
from collections import defaultdict
from pathlib import Path

path = Path(sys.argv[1])
raw = gzip.decompress(path.read_bytes()) if path.suffix == ".gz" else path.read_bytes()
j = json.loads(raw)
assert j["protocol"] == "DUG-ARENA-001"
names = ["mirror", "euclid", "safe", "balanced", "bold", "random"]
partners = ["safe", "balanced", "bold", "random"]
h = [x for x in j["matches"] if x["game"] == "hanabi"]
k = [x for x in j["matches"] if x["game"] == "kuhn_poker"]
assert len(h) == 144 and len(k) == 15 and len(j["train"]) == 6
for row in j["matches"] + j["train"]:
    assert row["episodes"] == len(row["returns"])
    for ret in row["returns"]:
        assert len(ret) == 2 and all(math.isfinite(v) for v in ret)
        if row["game"] == "hanabi":
            assert ret[0] == ret[1] and 0 <= ret[0] <= 25
        else:
            assert ret[0] == -ret[1] and abs(ret[0]) in (1, 2)
    for i in range(2):
        assert math.isclose(row["mean_returns"][i], sum(r[i] for r in row["returns"]) / row["episodes"], abs_tol=1e-12)
    for p in row["final_mixtures"]:
        assert all(v >= 0 for v in p) and math.isclose(sum(p), 1, abs_tol=1e-12)
acc, block = defaultdict(list), defaultdict(list)
for b, seed in enumerate((811,812,813)):
    for idx, row in enumerate(h[48*b:48*(b+1)]):
        name, partner, seat = names[idx//8], partners[idx%8//2], idx%2
        assert row["seed"] == 9000000+seed*1000 and row["episodes"] == 40 and not row["learning"]
        assert row["agents"][seat] == name and row["agents"][1-seat] == partner
        acc[name,partner].extend(r[seat] for r in row["returns"])
        block[name,b].extend(r[seat] for r in row["returns"])
    for i, name in enumerate(names[:2]):
        row=j["train"][2*b+i]
        assert row["agents"]==[name,name] and row["seed"]==seed*10000 and row["episodes"]==80 and row["learning"]
    for row,pair in zip(k[5*b:5*(b+1)], (("cfr","random"),("random","cfr"),("cfr","kuhn_rule"),("kuhn_rule","cfr"),("cfr","cfr"))):
        assert row["agents"]==list(pair) and row["seed"]==10000000+seed*1000 and row["episodes"]==400
m=lambda a:sum(a)/len(a)
score={}
for row in j["matches"]:
    key=row["game"]+":"+"/".join(row["agents"])
    a=score.setdefault(key, [0,0.,0.])
    a[0]+=row["episodes"]
    for i in range(2): a[i+1]+=sum(r[i] for r in row["returns"])
assert j["scoreboard"]=={key:{"episodes":a[0],"returns":[a[1]/a[0],a[2]/a[0]]} for key,a in score.items()}
out={"protocol":j["protocol"],"report_sha256":hashlib.sha256(raw).hexdigest(),
     "training_episodes":sum(r["episodes"] for r in j["train"]),
     "evaluation_episodes":sum(r["episodes"] for r in j["matches"]),
     "evaluation_actions":sum(r["actions"] for r in j["matches"]),
     "hanabi_focal":{name:{"mean":m([v for p in partners for v in acc[name,p]]),
       "partner_means":{p:m(acc[name,p]) for p in partners},
       "seed_means":[m(block[name,b]) for b in range(3)],"episodes":sum(len(acc[name,p]) for p in partners)} for name in names},
     "kuhn_ordered":{key:v for key,v in j["scoreboard"].items() if key.startswith("kuhn_poker:")}}
print(json.dumps(out,indent=2,sort_keys=True))
