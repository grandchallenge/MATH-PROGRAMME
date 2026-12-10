"""Persistent frozen composition campaign on the Arena 0.3 custody tables."""
import argparse,json,pathlib,time
import arena_engine as a
import arena_campaign as c
import arena_lazy as m
ROOT=pathlib.Path(__file__).parent
def identity():
 return {**c.ident(),"lazy_sha256":a.sha((ROOT/"arena_lazy.py").read_bytes()),"runner_sha256":a.sha(pathlib.Path(__file__).read_bytes())}
def freeze(x):
 ids={mode:x.l.submit(ROOT/f"adaptive_{mode}.py") for mode in m.MODES}
 owner=x.l.submit(ROOT/"factor_owner.py")
 manifest={"owner":owner,"kind":"lazy-v1","identity":identity(),"agents":ids,"cases":m.FILES,"seeds":list(m.SEEDS),"rounds":m.ROUNDS,"width":m.WIDTH,"seconds":20,"pipe_budget":5000000}
 cid=a.sha(a.enc(manifest))
 specs=[dict(mode=mode,agent=ids[mode],case=case,seed=seed) for seed in m.SEEDS for case in m.FILES for mode in m.MODES]
 with x.lock(),x.tx():
  n=x.db.execute("INSERT OR IGNORE INTO campaigns VALUES(?,?)",(cid,a.enc(manifest).decode())).rowcount
  if n:
   x.db.executemany("INSERT INTO fixtures(campaign,ordinal,spec) VALUES(?,?,?)",[(cid,i,a.enc(s).decode()) for i,s in enumerate(specs)])
   x.l.event(cid,"campaign_frozen",{"manifest":manifest,"fixtures":len(specs)})
 return cid
def drain(x,cid,limit,data):
 with x.lock():
  if x.manifest(cid)["identity"]!=identity():raise a.ArenaError("identity mismatch")
  if x.db.execute("SELECT 1 FROM fixtures WHERE campaign=? AND state='running'",(cid,)).fetchone():raise a.ArenaError("interrupted attempt needs review")
  out=[]
  for _ in range(limit):
   row=x.claim(cid)
   if row is None:break
   i,s,e=row
   try:
    src=x.db.execute("SELECT source FROM agents WHERE id=?",(s["agent"],)).fetchone()[0]
    if a.sha(src)!=s["agent"]:raise a.ArenaError("source mismatch")
    owner_id=x.manifest(cid)["owner"]
    owner=x.db.execute("SELECT source FROM agents WHERE id=?",(owner_id,)).fetchone()[0]
    if a.sha(owner)!=owner_id:raise a.ArenaError("owner source mismatch")
    result=m.run(s["case"],data/("case"+s["case"]+".m"),s["seed"],src,owner)
    result["audit"]=m.audit(result,s["mode"])
   except Exception as err:
    x.finish(cid,i,e,"failed",{"error":str(err)[:300]});out.append([i,"failed"]);continue
   x.finish(cid,i,e,"complete",result);out.append([i,"complete"])
  return out
def report(x,cid):
 with x.tx():
  man=x.manifest(cid)
  rows=[dict(ordinal=i,spec=json.loads(s),state=st,epoch=e,result=json.loads(r) if r else None) for i,s,st,e,r in x.db.execute("SELECT ordinal,spec,state,epoch,result FROM fixtures WHERE campaign=? ORDER BY ordinal",(cid,))]
  attempts=[dict(ordinal=i,epoch=e,state=st,result=json.loads(r) if r else None) for i,e,st,r in x.db.execute("SELECT ordinal,epoch,state,result FROM attempts WHERE campaign=? ORDER BY ordinal,epoch",(cid,))]
  complete=all(r["state"]=="complete" for r in rows)
  return dict(id=cid,manifest=man,complete=complete,fixtures=rows,attempts=attempts)
def main():
 p=argparse.ArgumentParser();p.add_argument("--root",required=True);p.add_argument("--data",type=pathlib.Path,required=True);p.add_argument("cmd",choices=["freeze","drain","report"]);p.add_argument("--id");p.add_argument("--limit",type=int,default=5);z=p.parse_args()
 x=c.Campaign(z.root)
 try:
  if z.cmd=="freeze":out={"campaign":freeze(x)}
  elif z.cmd=="drain":
   if not 1<=z.limit<=30:raise ValueError("limit")
   out=drain(x,z.id,z.limit,z.data)
  else:out=report(x,z.id)
  a.emit(out)
 finally:x.db.close()
if __name__=="__main__":main()
