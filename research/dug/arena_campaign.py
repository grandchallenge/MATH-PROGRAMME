"""Arena 0.3 campaign runner. Trusted operator, single local executor per root."""
import argparse, contextlib, fcntl, json, pathlib, time
import arena_engine as a

def ident():
 return {**a.identity(),"campaign_sha256":a.sha(pathlib.Path(__file__).read_bytes())}
class Campaign:
 def __init__(self,root):
  self.l=a.Ledger(root);self.db=self.l.db
  self.db.executescript("""CREATE TABLE IF NOT EXISTS campaigns(id TEXT PRIMARY KEY, manifest TEXT NOT NULL);
  CREATE TABLE IF NOT EXISTS fixtures(campaign TEXT NOT NULL, ordinal INTEGER NOT NULL, spec TEXT NOT NULL,
  state TEXT NOT NULL DEFAULT 'ready', epoch INTEGER NOT NULL DEFAULT 0, result TEXT,
  PRIMARY KEY(campaign,ordinal));
  CREATE TABLE IF NOT EXISTS attempts(campaign TEXT NOT NULL, ordinal INTEGER NOT NULL, epoch INTEGER NOT NULL,
  state TEXT NOT NULL, result TEXT, PRIMARY KEY(campaign,ordinal,epoch));""")
 @contextlib.contextmanager
 def lock(self):
  with (self.l.root/"campaign.lock").open("a") as f:
   try:fcntl.flock(f,fcntl.LOCK_EX|fcntl.LOCK_NB)
   except BlockingIOError:raise a.ArenaError("active campaign executor")
   try:yield
   finally:fcntl.flock(f,fcntl.LOCK_UN)
 @contextlib.contextmanager
 def tx(self):
  self.db.execute("BEGIN IMMEDIATE")
  try:yield;self.db.execute("COMMIT")
  except BaseException:self.db.execute("ROLLBACK");raise
 def plan(self,manifest):
  if set(manifest)!={"game","agents","seeds","episodes","seconds","actions","bytes"}:raise a.ArenaError("manifest fields")
  g=manifest["game"];agents=manifest["agents"];seeds=manifest["seeds"]
  if g not in ("hanabi","kuhn_poker") or not 2<=len(agents)<=8 or len(set(agents))!=len(agents):raise a.ArenaError("game or agents")
  if not 1<=len(seeds)<=16 or len(set(seeds))!=len(seeds) or not all(type(s)==int and 0<=s<2**32-1000 for s in seeds):raise a.ArenaError("seeds")
  if not (type(manifest["episodes"])==int and 1<=manifest["episodes"]<=1000 and 0<manifest["seconds"]<=60 and type(manifest["actions"])==int and 0<manifest["actions"]<=100000 and type(manifest["bytes"])==int and 0<manifest["bytes"]<=100000000):raise a.ArenaError("limits")
  for agent in agents:
   if not self.db.execute("SELECT 1 FROM agents WHERE id=?",(agent,)).fetchone():raise a.ArenaError("unknown agent")
  bound={**manifest,"identity":ident(),"schedule":"ordered-distinct-round-robin-v1"}
  cid=a.sha(a.enc(bound));specs=[]
  for seed in seeds:
   for i in agents:
    for j in agents:
     if i!=j:specs.append({**{k:manifest[k] for k in ("game","episodes","seconds","actions","bytes")},"agents":[i,j],"seed":seed})
  with self.tx():
   n=self.db.execute("INSERT OR IGNORE INTO campaigns VALUES(?,?)",(cid,a.enc(bound).decode())).rowcount
   if n:
    self.db.executemany("INSERT INTO fixtures(campaign,ordinal,spec) VALUES(?,?,?)",[(cid,i,a.enc(s).decode()) for i,s in enumerate(specs)])
    self.l.event(cid,"campaign_frozen",{"manifest":bound,"fixtures":len(specs)})
  return cid
 def manifest(self,cid):
  row=self.db.execute("SELECT manifest FROM campaigns WHERE id=?",(cid,)).fetchone()
  if row is None:raise a.ArenaError("unknown campaign")
  m=json.loads(row[0])
  if a.sha(a.enc(m))!=cid:raise a.ArenaError("manifest integrity")
  return m
 def claim(self,cid):
  with self.tx():
   row=self.db.execute("SELECT ordinal,spec,epoch FROM fixtures WHERE campaign=? AND state='ready' ORDER BY ordinal LIMIT 1",(cid,)).fetchone()
   if not row:return None
   i,s,e=row;e+=1
   self.db.execute("UPDATE fixtures SET state='running',epoch=? WHERE campaign=? AND ordinal=?",(e,cid,i))
   self.db.execute("INSERT INTO attempts VALUES(?,?,?,'running',NULL)",(cid,i,e))
   self.l.event(cid,"attempt_started",{"ordinal":i,"epoch":e})
   return i,json.loads(s),e
 def finish(self,cid,i,e,state,result):
  with self.tx():
   payload=a.enc(result).decode()
   n=self.db.execute("UPDATE fixtures SET state=?,result=? WHERE campaign=? AND ordinal=? AND epoch=? AND state='running'",(state,payload,cid,i,e)).rowcount
   if n!=1:raise a.ArenaError("stale attempt")
   n=self.db.execute("UPDATE attempts SET state=?,result=? WHERE campaign=? AND ordinal=? AND epoch=? AND state='running'",(state,payload,cid,i,e)).rowcount
   if n!=1:raise a.ArenaError("attempt state mismatch")
   self.l.event(cid,"attempt_"+state,{"ordinal":i,"epoch":e,"result":result})
 def drain(self,cid,limit):
  if not 1<=limit<=100:raise a.ArenaError("batch limit")
  with self.lock():
   if self.manifest(cid)["identity"]!=ident():raise a.ArenaError("engine identity mismatch")
   if self.db.execute("SELECT 1 FROM fixtures WHERE campaign=? AND state='running'",(cid,)).fetchone():raise a.ArenaError("interrupted attempt needs review")
   out=[]
   for _ in range(limit):
    row=self.claim(cid)
    if row is None:break
    i,s,e=row
    try:
     src=[self.db.execute("SELECT source FROM agents WHERE id=?",(v,)).fetchone()[0] for v in s["agents"]]
     if [a.sha(x) for x in src]!=s["agents"]:raise a.ArenaError("source mismatch")
     z=a.play(s,src)
    except Exception as err:
     self.finish(cid,i,e,"failed",{"error":str(err)[:300]});out.append([i,"failed"]);continue
    self.finish(cid,i,e,"complete",z);out.append([i,"complete"])
   return out
 def recover(self,cid,i,e,reason):
  if not reason.strip() or len(reason)>500:raise a.ArenaError("review reason required")
  with self.lock(),self.tx():
   n=self.db.execute("UPDATE fixtures SET state='ready',result=NULL WHERE campaign=? AND ordinal=? AND epoch=? AND state='running'",(cid,i,e)).rowcount
   if n!=1:raise a.ArenaError("not current interrupted attempt")
   z={"reason":reason}
   n=self.db.execute("UPDATE attempts SET state='interrupted',result=? WHERE campaign=? AND ordinal=? AND epoch=? AND state='running'",(a.enc(z).decode(),cid,i,e)).rowcount
   if n!=1:raise a.ArenaError("attempt state mismatch")
   self.l.event(cid,"attempt_recovered",{"ordinal":i,"epoch":e,**z})
 def report(self,cid):
  # Read a single consistent SQLite snapshot of fixtures and attempts.
  with self.tx():return self._report(cid)
 def _report(self,cid):
  m=self.manifest(cid);rows=[]
  for i,s,st,e,r in self.db.execute("SELECT ordinal,spec,state,epoch,result FROM fixtures WHERE campaign=? ORDER BY ordinal",(cid,)):
   rows.append({"ordinal":i,"spec":json.loads(s),"state":st,"epoch":e,"result":json.loads(r) if r else None})
  attempts=[{"ordinal":i,"epoch":e,"state":st,"result":json.loads(r) if r else None} for i,e,st,r in self.db.execute("SELECT ordinal,epoch,state,result FROM attempts WHERE campaign=? ORDER BY ordinal,epoch",(cid,))]
  counts={k:sum(x["state"]==k for x in rows) for k in ("ready","running","failed","complete")}
  complete=counts["complete"]==len(rows)
  scores={}
  # No final ranking on partial/failed cohorts; completed outcomes visible.
  if complete:
   for agent in m["agents"]:
    vals=[v[seat] for x in rows for seat,who in enumerate(x["spec"]["agents"]) if who==agent for v in x["result"]["returns"]]
    scores[agent]={"episodes":len(vals),"mean":sum(vals)/len(vals)}
  return {"id":cid,"manifest":m,"counts":counts,"complete":complete,"scores":scores,"fixtures":rows,"attempts":attempts}
def main():
 p=argparse.ArgumentParser();p.add_argument("--root",required=True);sub=p.add_subparsers(dest="cmd",required=True)
 q=sub.add_parser("submit");q.add_argument("file")
 q=sub.add_parser("plan");q.add_argument("manifest")
 q=sub.add_parser("drain");q.add_argument("id");q.add_argument("--limit",type=int,default=1)
 q=sub.add_parser("recover");q.add_argument("id");q.add_argument("ordinal",type=int);q.add_argument("epoch",type=int);q.add_argument("--reason",required=True)
 q=sub.add_parser("report");q.add_argument("id")
 z=p.parse_args();c=Campaign(z.root)
 if z.cmd=="submit":out={"agent":c.l.submit(z.file)}
 elif z.cmd=="plan":out={"campaign":c.plan(json.loads(pathlib.Path(z.manifest).read_text()))}
 elif z.cmd=="drain":out=c.drain(z.id,z.limit)
 elif z.cmd=="recover":c.recover(z.id,z.ordinal,z.epoch,z.reason);out={"recovered":True}
 else:out=c.report(z.id)
 a.emit(out)
if __name__=="__main__":main()

