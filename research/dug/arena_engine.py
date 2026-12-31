"""DUG-ARENA/2 trusted operator-submitted Python workers. Local execution only."""
import argparse, hashlib, json, os, pathlib, sqlite3, subprocess, selectors, time, tempfile, signal
import resource
import importlib.metadata
import numpy as np
import pyspiel

def enc(o):return json.dumps(o,sort_keys=True,separators=(",",":"),allow_nan=False).encode()
def sha(b):return hashlib.sha256(b).hexdigest()
def identity():return {"engine_sha256":sha(pathlib.Path(__file__).read_bytes()),"open_spiel":importlib.metadata.version("open_spiel"),"numpy":np.__version__}
def emit(o):print(enc(o).decode())
MAX_FRAME=65536
class ArenaError(Exception):pass
class Worker:
 def __init__(self,source,deadline,seed):
  self.deadline=deadline; self.read=0;self.written=0;self.calls=0;self.buf=b""
  self.tmp=tempfile.TemporaryDirectory(prefix="dug-seat-")
  p=pathlib.Path(self.tmp.name)/"agent.py";p.write_bytes(source)
  args=["bwrap","--unshare-all","--die-with-parent","--new-session","--clearenv","--ro-bind","/usr","/usr","--ro-bind","/lib","/lib","--ro-bind","/lib64","/lib64","--proc","/proc","--dev","/dev","--tmpfs","/tmp","--ro-bind",str(p),"/agent.py","--chdir","/tmp","--setenv","PATH","/usr/bin","/usr/bin/python3","-I","-u","/agent.py"]
  # Trusted submissions only. Resource limits are defense in depth,
  # not a hostile-code sandbox certification.
  def limits():
   resource.setrlimit(resource.RLIMIT_CPU,(5,5))
   resource.setrlimit(resource.RLIMIT_AS,(256*1024**2,256*1024**2))
   resource.setrlimit(resource.RLIMIT_FSIZE,(0,0))
   resource.setrlimit(resource.RLIMIT_CORE,(0,0))
  self.p=subprocess.Popen(args,preexec_fn=limits,stdin=subprocess.PIPE,stdout=subprocess.PIPE,stderr=subprocess.DEVNULL,start_new_session=True)
  os.set_blocking(self.p.stdin.fileno(),False);os.set_blocking(self.p.stdout.fileno(),False)
  self.sel=selectors.DefaultSelector()
  try:
   if self.ask({"type":"init","seed":seed})!={"ok":True}:raise ArenaError("init refused")
  except BaseException:self.close();raise
 def ask(self,obj):
  b=enc(obj)+b"\n";self.calls+=1
  if len(b)>MAX_FRAME:raise ArenaError("request frame limit")
  end=min(self.deadline,time.monotonic()+2)
  def wait(fd,event):
   if time.monotonic()>=end:raise ArenaError("worker timeout")
   self.sel.register(fd,event)
   try:
    if not self.sel.select(max(0,end-time.monotonic())):raise ArenaError("worker timeout")
   finally:self.sel.unregister(fd)
  while b:
   wait(self.p.stdin,selectors.EVENT_WRITE)
   n=os.write(self.p.stdin.fileno(),b);self.written+=n;b=b[n:]
  while b"\n" not in self.buf:
   wait(self.p.stdout,selectors.EVENT_READ)
   v=os.read(self.p.stdout.fileno(),4096)
   if not v:raise ArenaError("worker exited")
   self.read+=len(v);self.buf+=v
   if len(self.buf)>MAX_FRAME:raise ArenaError("response frame limit")
  line,self.buf=self.buf.split(b"\n",1)
  if len(line)>MAX_FRAME or self.buf:raise ArenaError("unexpected extra output")
  try:r=json.loads(line)
  except ValueError:raise ArenaError("invalid JSON response")
  if not isinstance(r,dict):raise ArenaError("response must be object")
  return r
 def close(self):
  try:os.killpg(self.p.pid,signal.SIGKILL)
  except ProcessLookupError:pass
  self.p.wait(timeout=3);self.sel.close();self.p.stdin.close();self.p.stdout.close();self.tmp.cleanup()
 def stats(self):return {"calls":self.calls,"bytes_in":self.written,"bytes_out":self.read}

class Ledger:
 def __init__(self,root):
  self.root=pathlib.Path(root);self.root.mkdir(parents=True,exist_ok=True,mode=0o700)
  self.db=sqlite3.connect(self.root/"arena.sqlite",timeout=10,isolation_level=None)
  self.db.execute("PRAGMA journal_mode=WAL")
  self.db.executescript("""CREATE TABLE IF NOT EXISTS agents (id TEXT PRIMARY KEY, source BLOB NOT NULL);
  CREATE TABLE IF NOT EXISTS matches (id TEXT PRIMARY KEY, spec TEXT NOT NULL, status TEXT NOT NULL, result TEXT);
  CREATE TABLE IF NOT EXISTS events (seq INTEGER PRIMARY KEY, match_id TEXT, kind TEXT NOT NULL, payload TEXT NOT NULL);""")
 def event(self,id,kind,payload):self.db.execute("INSERT INTO events(match_id,kind,payload) VALUES(?,?,?)",(id,kind,enc(payload).decode()))
 def submit(self,p):
  b=pathlib.Path(p).read_bytes()
  if len(b)>MAX_FRAME:raise ArenaError("agent source too large")
  id=sha(b);self.db.execute("BEGIN IMMEDIATE")
  try:
   self.db.execute("INSERT OR IGNORE INTO agents VALUES(?,?)",(id,b));self.event(None,"agent_registered",{"sha256":id});self.db.execute("COMMIT")
  except BaseException:self.db.execute("ROLLBACK");raise
  return id
 def enqueue(self,spec):
  for a in spec["agents"]:
   if self.db.execute("SELECT 1 FROM agents WHERE id=?",(a,)).fetchone() is None:raise ArenaError("unknown agent")
  id=sha(enc(spec));self.db.execute("BEGIN IMMEDIATE")
  try:
   n=self.db.execute("INSERT OR IGNORE INTO matches VALUES(?,?,'ready',NULL)",(id,enc(spec).decode())).rowcount
   if n:self.event(id,"ready",spec)
   self.db.execute("COMMIT")
  except BaseException:self.db.execute("ROLLBACK");raise
  return id
 def transition(self,id,old,new,result=None):
  self.db.execute("BEGIN IMMEDIATE")
  try:
   n=self.db.execute("UPDATE matches SET status=?,result=? WHERE id=? AND status=?",(new,None if result is None else enc(result).decode(),id,old)).rowcount
   if n!=1:raise ArenaError("state conflict")
   self.event(id,new,result or {});self.db.execute("COMMIT")
  except BaseException:self.db.execute("ROLLBACK");raise
 def run(self,id):
  row=self.db.execute("SELECT spec,status,result FROM matches WHERE id=?",(id,)).fetchone()
  if row is None:raise ArenaError("unknown match")
  spec=json.loads(row[0])
  if any(spec.get(k)!=v for k,v in identity().items()):raise ArenaError("engine identity mismatch")
  if row[1]=="complete":return json.loads(row[2])
  self.transition(id,"ready","running")
  try:
   src=[self.db.execute("SELECT source FROM agents WHERE id=?",(a,)).fetchone()[0] for a in spec["agents"]]
   assert [sha(x) for x in src]==spec["agents"]
   result=play(spec,src);self.transition(id,"running","complete",result);return result
  except BaseException as e:
   self.transition(id,"running","failed",{"error":str(e)[:300]});raise
 def status(self):
  return [{"id":i,"spec":json.loads(s),"status":st,"result":json.loads(r) if r else None} for i,s,st,r in self.db.execute("SELECT id,spec,status,result FROM matches ORDER BY id")]
 def scoreboard(self):
  return [{"match_id":m["id"],"game":m["spec"]["game"],"agents":m["spec"]["agents"],"seed":m["spec"]["seed"],"episodes":m["spec"]["episodes"],"mean_returns":m["result"]["mean_returns"],"actions":m["result"]["actions"],"workers":m["result"]["workers"],"elapsed_seconds":m["result"]["elapsed_seconds"]} for m in self.status() if m["status"]=="complete"]
 def export(self):
  return [{"seq":n,"match_id":i,"event":k,"payload":json.loads(p)} for n,i,k,p in self.db.execute("SELECT seq,match_id,kind,payload FROM events ORDER BY seq")]

def play(spec,sources):
 game=pyspiel.load_game(spec["game"]);deadline=time.monotonic()+spec["seconds"];start=time.monotonic()
 w=[];returns=[];actions=0;trace=[]
 try:
  for i,source in enumerate(sources):w.append(Worker(source,deadline,spec["seed"]+1000001+i))
  for k in range(spec["episodes"]):
   rng=np.random.default_rng(spec["seed"]+k);s=game.new_initial_state()
   for p in w:
    if p.ask({"type":"begin","episode":k})!={"ok":True}:raise ArenaError("begin refused")
   while not s.is_terminal():
    if time.monotonic()>deadline:raise ArenaError("deadline")
    if s.is_chance_node():
     a,p=zip(*s.chance_outcomes());action=int(rng.choice(a,p=p))
    else:
     i=s.current_player();legal=s.legal_actions()
     if actions>=spec["actions"]:raise ArenaError("action budget")
     msg={"type":"act","observation":s.observation_string(i),"info":s.information_state_string(i) if game.get_type().provides_information_state_string else "",
          "legal":legal,"strings":[s.action_to_string(i,a) for a in legal]}
     r=w[i].ask(msg)
     action=r.get("action")
     if type(action)!=int or action not in legal:raise ArenaError("illegal action")
     actions+=1
    s.apply_action(action)
    trace.append([k,action])
    if sum(p.read+p.written for p in w)>spec["bytes"]:raise ArenaError("wire budget")
   reward=s.returns()
   for i,p in enumerate(w):
    if p.ask({"type":"end","reward":reward[i]})!={"ok":True}:raise ArenaError("end refused")
   if time.monotonic()>deadline:raise ArenaError("deadline")
   returns.append(reward)
   if sum(p.read+p.written for p in w)>spec["bytes"]:raise ArenaError("wire budget")
  return {"returns":returns,"mean_returns":np.mean(returns,axis=0).tolist(),"actions":actions,"trace_sha256":sha(enc(trace)),
    "workers":[p.stats() for p in w],"elapsed_seconds":time.monotonic()-start}
 finally:
  for p in w:p.close()
def main():
 p=argparse.ArgumentParser();p.add_argument("--root",required=True);sub=p.add_subparsers(dest="cmd",required=True)
 q=sub.add_parser("submit");q.add_argument("file")
 q=sub.add_parser("enqueue");q.add_argument("--game",choices=["hanabi","kuhn_poker"],required=True);q.add_argument("--agents",nargs=2,required=True);q.add_argument("--seed",type=int,required=True);q.add_argument("--episodes",type=int,default=10);q.add_argument("--seconds",type=float,default=20);q.add_argument("--actions",type=int,default=2000);q.add_argument("--bytes",type=int,default=2000000)
 q=sub.add_parser("run");q.add_argument("id")
 sub.add_parser("status");sub.add_parser("export");sub.add_parser("scoreboard")
 a=p.parse_args();l=Ledger(a.root)
 if a.cmd=="submit":emit({"agent":l.submit(a.file)})
 elif a.cmd=="enqueue":
  if not (0<=a.seed<2**32 and 1<=a.episodes<=1000 and 0<a.seconds<=60 and 0<a.actions<=100000 and 0<a.bytes<=100000000):raise ArenaError("budget outside allowed local limits")
  spec={k:getattr(a,k) for k in ("game","agents","seed","episodes","seconds","actions","bytes")}
  spec.update(identity())
  emit({"match":l.enqueue(spec)})
 elif a.cmd=="run":emit(l.run(a.id))
 elif a.cmd=="status":emit(l.status())
 elif a.cmd=="scoreboard":emit(l.scoreboard())
 else:emit(l.export())
if __name__=="__main__":main()
