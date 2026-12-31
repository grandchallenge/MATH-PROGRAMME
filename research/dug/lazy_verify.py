import argparse,json,pathlib,gzip,collections
import arena_lazy as m
import arena_engine as a
import lazy_campaign as c
def main(p,data,replay):
 b=p.read_bytes();j=json.loads(gzip.decompress(b) if p.suffix==".gz" else b)
 man=j["manifest"];assert j["complete"] and j["id"]==a.sha(a.enc(man)) and man["identity"]==c.identity()
 root=pathlib.Path(m.__file__).parent;owner=(root/"factor_owner.py").read_bytes();assert a.sha(owner)==man["owner"]
 assert len(j["fixtures"])==len(j["attempts"])==30
 groups=collections.defaultdict(list)
 for r,t,(s,k,mode) in zip(j["fixtures"],j["attempts"],[(s,k,mode) for s in m.SEEDS for k in m.FILES for mode in m.MODES]):
  src=(root/f"adaptive_{mode}.py").read_bytes()
  assert r["state"]==t["state"]=="complete" and r["ordinal"]==t["ordinal"] and r["epoch"]==t["epoch"]==1 and r["result"]==t["result"]
  assert r["spec"]==dict(mode=mode,agent=a.sha(src),case=k,seed=s) and man["agents"][mode]==a.sha(src)
  z=r["result"];assert z["counts"]["invalid"]==0 and len(z["trace"])==m.ROUNDS
  assert z["audit"]==m.audit(z,mode)
  assert z["elapsed_seconds"]<=20 and sum(z[k][v] for k in ("coordinator","owner") for v in ("bytes_in","bytes_out"))<=5000000
  if replay:
   y=m.run(k,data/("case"+k+".m"),s,src,owner);y["audit"]=m.audit(y,mode)
   assert {v:w for v,w in y.items() if v!="elapsed_seconds"}=={v:w for v,w in z.items() if v!="elapsed_seconds"},(k,s,mode)
  groups[k,mode].append(z)
 def aggregate(rows):
  out={"mean_normalized_gain":sum(z["normalized_gain"] for z in rows)/len(rows),"mean_final":sum(z["final"] for z in rows)/len(rows),"seconds":sum(z["elapsed_seconds"] for z in rows),"regret":sum(z["audit"]["total_regret"] for z in rows)}
  for k in ("coordinator","owner"):out[k+"_bytes"]=sum(z[k]["bytes_in"]+z[k]["bytes_out"] for z in rows)
  out["total_bytes"]=out["coordinator_bytes"]+out["owner_bytes"]
  out["counts"]={k:(max(z["counts"][k] for z in rows) if k=="active_max" else sum(z["counts"][k] for z in rows)) for k in rows[0]["counts"]}
  return out
 out={"by_case":{k:{mode:aggregate(groups[k,mode]) for mode in m.MODES} for k in m.FILES},"aggregate":{mode:aggregate([z for k in m.FILES for z in groups[k,mode]]) for mode in m.MODES},"matched_exact_trajectories":0}
 for k in m.FILES:
  for i,ref in enumerate(groups[k,"full"]):
   for mode in ("group","interval","diff"):
    z=groups[k,mode][i];assert z["trace"]==ref["trace"] and z["final"]==ref["final"]
   out["matched_exact_trajectories"]+=1
 return out
if __name__=="__main__":
 p=argparse.ArgumentParser();p.add_argument("report",type=pathlib.Path);p.add_argument("data",type=pathlib.Path);p.add_argument("--replay",action="store_true");z=p.parse_args()
 print(json.dumps(main(z.report,z.data,z.replay),indent=2,sort_keys=True))
