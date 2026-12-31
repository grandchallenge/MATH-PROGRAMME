"""Read-only shadow on actual same-declared-base GCL PR candidates; no Git writes except private temp index."""
import argparse,collections,hashlib,itertools,json,os,pathlib,subprocess,tempfile,time
def enc(o):return json.dumps(o,sort_keys=True,separators=(",",":")).encode()
def sha(b):return hashlib.sha256(b).hexdigest()
class Git:
 def __init__(self,repo):
  self.repo=repo;self.calls=0;self.out=0;self.ns=0;self.index_bytes=0
 def run(self,*args,index=None,check=True):
  env={**os.environ,"GIT_OPTIONAL_LOCKS":"0","GIT_NO_LAZY_FETCH":"1","GIT_TERMINAL_PROMPT":"0"}
  if index is not None:env["GIT_INDEX_FILE"]=str(index)
  t=time.perf_counter_ns();p=subprocess.run(["git","-C",str(self.repo),"-c","fetch.ifMissing=false","-c","core.fsmonitor=false","-c","core.splitIndex=false",*args],env=env,capture_output=True,timeout=10);self.ns+=time.perf_counter_ns()-t;self.calls+=1;self.out+=len(p.stdout)+len(p.stderr)
  if check and p.returncode:raise RuntimeError((args,p.returncode,p.stderr[:200]))
  return p
 def metrics(self):return dict(git_calls=self.calls,output_bytes=self.out,git_seconds=self.ns/1e9,index_bytes=self.index_bytes)
 def raw(self,b,h):
  p=self.run("diff-tree","-r","--no-commit-id","--no-renames","--raw","-z",b,h).stdout.split(b"\0");assert p[-1]==b"";p=p[:-1];assert len(p)%2==0
  d={}
  for m,k in zip(p[::2],p[1::2]):
   old,new,o,n,status=m.decode().split()
   assert old.startswith(":") and status[0] in "AMDT"
   d[k.decode("utf8")]=(old[1:],new,o,n,status)
  return d
 def paths(self,b,h):
  z=self.run("diff-tree","-r","--no-commit-id","--no-renames","--name-only","-z",b,h).stdout.split(b"\0");assert z[-1]==b""
  return set(k.decode("utf8") for k in z[:-1])
 def native(self,b,h1,h2):
  with tempfile.TemporaryDirectory(prefix="dug-read-tree-") as root:
   ix=pathlib.Path(root)/"index"
   p=self.run("read-tree","-i","-m",b,h1,h2,index=ix,check=False)
   if p.returncode:raise RuntimeError(("read-tree",p.returncode,p.stderr[:200]))
   self.index_bytes+=ix.stat().st_size
   z=self.run("ls-files","-u","-z",index=ix).stdout.split(b"\0")
   return sorted(set(k.split(b"\t",1)[1].decode("utf8") for k in z if k))
def prefix_collision(a,b):
 # Only distinct leaf paths with an ancestor/descendant relation.
 return any("/".join(p.split("/")[:i]) in b for p in a for i in range(1,len(p.split("/")))) or any("/".join(p.split("/")[:i]) in a for p in b for i in range(1,len(p.split("/"))))
def decide(a,b):
 if prefix_collision(set(a),set(b)):return None
 return sorted(k for k in a.keys()&b.keys() if a[k][1:2]+a[k][3:4]!=b[k][1:2]+b[k][3:4])
def freeze(repo,p):
 g=Git(repo);obs=json.loads(p.read_bytes());groups=collections.defaultdict(list);excluded=[]
 for r in obs:groups[r["baseRefOid"]].append(r)
 fixtures=[]
 for base,rs in sorted(groups.items()):
  if len(rs)<2:continue
  eligible=[]
  for r in sorted(rs,key=lambda r:r["number"]):
   h=r["headRefOid"]
   try:ok=g.run("merge-base","--is-ancestor",base,h,check=False).returncode==0
   except subprocess.TimeoutExpired:ok=False
   if ok:eligible.append(r)
   else:excluded.append(r["number"])
  for x,y in itertools.combinations(eligible,2):fixtures.append(dict(base=base,a=x["number"],b=y["number"],ha=x["headRefOid"],hb=y["headRefOid"]))
 return dict(kind="GCL-PR-TREE-SHADOW-001",observation_sha256=sha(p.read_bytes()),source_sha256=sha(pathlib.Path(__file__).read_bytes()),fixtures=fixtures,excluded_nonancestor_or_unavailable=excluded,observation_rows=len(obs))
def execute(repo,man):
 assert man["source_sha256"]==sha(pathlib.Path(__file__).read_bytes())
 arms={};results={}
 for mode in ("native","cold","eager","lazy"):
  g=Git(repo);paths={};raw={};rows=[];queries=0;fallback=0;t=time.perf_counter_ns()
  for r in man["fixtures"]:
   base,ha,hb=r["base"],r["ha"],r["hb"];keys=[(base,h) for h in (ha,hb)]
   if mode=="native":z=g.native(base,ha,hb)
   else:
    if mode=="lazy":
     for k in keys:
      if k not in paths:paths[k]=g.paths(*k)
     p,q=[paths[k] for k in keys]
     if not p&q and not prefix_collision(p,q):
      rows.append([]);continue
    if mode=="cold":d,e=[g.raw(*k) for k in keys];queries+=2
    else:
     for k in keys:
      if k not in raw:raw[k]=g.raw(*k);queries+=1
     d,e=[raw[k] for k in keys]
    z=decide(d,e)
    if z is None:z=g.native(base,ha,hb);fallback+=1
   rows.append(z)
  arms[mode]={**g.metrics(),"elapsed_seconds":(time.perf_counter_ns()-t)/1e9,"raw_acquisitions":queries,"path_cache_entries":len(paths),"native_fallbacks":fallback}
  results[mode]=rows
 assert all(v==results["native"] for v in results.values()),[(r,dict((k,v[i]) for k,v in results.items())) for i,r in enumerate(man["fixtures"]) if len({str(v[i]) for v in results.values()})>1]
 return dict(manifest=man,arms=arms,results=[{**r,"unmerged_paths":z} for r,z in zip(man["fixtures"],results["native"])])
if __name__=="__main__":
 p=argparse.ArgumentParser();p.add_argument("--repo",required=True,type=pathlib.Path);p.add_argument("command",choices=["freeze","run"]);p.add_argument("input",type=pathlib.Path);z=p.parse_args()
 print(json.dumps(freeze(z.repo,z.input) if z.command=="freeze" else execute(z.repo,json.loads(z.input.read_bytes())),indent=2,sort_keys=True))
