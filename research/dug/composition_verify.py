"""Verify frozen result and replay outcome/counter fields; timing is not deterministic."""
import argparse,json,pathlib,collections
import arena_composition as m
import arena_engine as a
import composition_campaign as c
def main(p,dat,replay):
 j=json.loads(p.read_text());man=j["manifest"]
 assert j["complete"] and j["id"]==a.sha(a.enc(man)) and man["identity"]==c.identity()
 assert len(j["fixtures"])==len(j["attempts"])==30
 expected=[(s,k,mode) for s in m.SEEDS for k in m.FILES for mode in m.MODES]
 groups=collections.defaultdict(list)
 for r,t,(s,k,mode) in zip(j["fixtures"],j["attempts"],expected):
  assert r["state"]==t["state"]=="complete" and r["ordinal"]==t["ordinal"] and r["epoch"]==t["epoch"]==1 and r["result"]==t["result"]
  src=(pathlib.Path(m.__file__).parent/f"coord_{mode}.py").read_bytes()
  assert r["spec"]==dict(mode=mode,agent=a.sha(src),case=k,seed=s) and man["agents"][mode]==a.sha(src)
  z=r["result"];assert z["counts"]["invalid"]==0 and z["elapsed_seconds"]<=20 and sum(z["wire"][v] for v in ("bytes_in","bytes_out"))<=5000000
  assert len(z["trajectory"])==m.ROUNDS and all(b<=a0+1e-9 for a0,b in zip([z["initial"]]+z["trajectory"],z["trajectory"]))
  if replay:
   y=m.run(k,dat/("case"+k+".m"),s,src)
   assert {v:w for v,w in y.items() if v!="elapsed_seconds"}=={v:w for v,w in z.items() if v!="elapsed_seconds"},(k,s,mode)
  groups[k,mode].append(z)
 out={}
 for k in m.FILES:
  out[k]={}
  for mode in m.MODES:
   rows=groups[k,mode]
   out[k][mode]=dict(mean_gain=sum(z["gain"] for z in rows)/3,bytes=sum(z["wire"]["bytes_in"]+z["wire"]["bytes_out"] for z in rows),elapsed_seconds=sum(z["elapsed_seconds"] for z in rows),counts={v:sum(z["counts"][v] for z in rows) for v in rows[0]["counts"]})
  d=groups[k,"dug"];ce=groups[k,"central"]
  assert all(x["trajectory"]==y["trajectory"] for x,y in zip(d,ce))
  out[k]["dug_central_trajectory_equal"]=True
 return out
if __name__=="__main__":
 p=argparse.ArgumentParser();p.add_argument("report",type=pathlib.Path);p.add_argument("data",type=pathlib.Path);p.add_argument("--replay",action="store_true");z=p.parse_args();print(json.dumps(main(z.report,z.data,z.replay),indent=2,sort_keys=True))
