"""Frozen WP04 cohort 3: common simulated deadline, multi-agent nonlinear objectives."""
import argparse,itertools,json,hashlib
from pathlib import Path
import numpy as np
from wp04_cohort import FILES,data,norm
SEEDS=(701,702,703);COMMITS=(.5,4.,16.);RTTS=(.25,2.);DEADLINE=100.;BW=8192.;OPS=2e6
METHODS=("singleton","fresh_serial","sequential","central","dug","dug_no_geo")
def dataset(p):
 b=p.read_bytes();assert hashlib.sha256(b).hexdigest()=="d606af411f3e5be8a317a5a8b652b425aaf0ff38ca683d5327ffff94c3695f4a"
 a=[s.split(",") for s in b.decode().splitlines()];X=np.array([z[2:] for z in a],float)
 y=np.array([1. if z[1]=="M" else -1. for z in a]);assert X.shape==(569,30)
 X=(X-X.mean(0))/X.std(0);X*=2/np.linalg.norm(X,2)
 return [X[:,i::4] for i in range(4)],y
def run(L,x0,y,seed,commit,rtt,method):
 rng=np.random.default_rng(seed+10000);x=[v.copy() for v in x0];f=sum(A@v for A,v in zip(L,x))
 n=len(f);f0=f.copy();cap=np.maximum(.15,1.15*np.abs(f)+.03) if y is None else np.maximum(.5,1.15*np.abs(f)+.03)
 lip=1. if y is None else .25;third=4/(3*np.sqrt(3)) if y is None else .25
 def loss(z):return float(np.sum(np.logaddexp(z,-z)-np.log(2))) if y is None else float(np.sum(np.logaddexp(0,-y*z)))
 def grad(z):return np.tanh(z) if y is None else -y/(1+np.exp(y*z))
 def weights(z):return 1/np.cosh(z)**2 if y is None else 1/(2+2*np.cosh(z))
 initial=loss(f);t=0.;ver=[0]*4;queue=[];bases=None;log=[];cursor=[0]*4;cache=[f.copy() for _ in L];batch=0
 # Fixed exogenous proposals and delay stream indexed by issue batch, shared across policies.
 alphas=rng.choice([.6,1.,1.6,1.95],size=(400,4));delays=rng.uniform(0,3,(400,4))
 noise=[rng.normal(size=(400,A.shape[1])) for A in L];noise=[z/np.linalg.norm(z,axis=1,keepdims=True) for z in noise]
 cnt={k:0 for k in ("bytes","rounds","ops","commits","actions","multi","issued","stale_own","stale_other","superseded","exact_tests","local_tests","geo_tests","geometry_groups","setup_bytes","snapshot_bytes","raw_bytes","signature_bytes","constraint_bytes","local_bytes","commit_bytes","syncs","violations","bound_violations","blocked_phase")}
 times={k:0. for k in ("sync","collect","proposal","local","geometry","constraint","exact","commit")};traj=[[0.,initial]]
 def spend(kind,b=0,r=0,o=0,c=0.,extra=None):
  nonlocal t
  dt=b/BW+r*rtt+o/OPS+c
  if t+dt>DEADLINE+1e-12:cnt["blocked_phase"]+=1;return False
  t+=dt;times[kind]+=dt;cnt["bytes"]+=b;cnt["rounds"]+=r;cnt["ops"]+=o
  if extra:cnt[extra]+=b
  return True
 def propose(i,j,ready):
  A=L[i];g=A.T@grad(f);z=-g+.15*norm(g)*noise[i][j];d=A@z
  step=alphas[j,i]*max(0.,-float(g@z))/max(lip*float(d@d),1e-30)
  u=np.clip(x[i]+step*z,-1,1)-x[i];d=A@u
  # deterministic backtracking, actual eval work charged as fixed 11-loss upper allowance
  for k in range(11):
   if loss(f)-loss(f+d)>1e-12:break
   u*=.5;d=A@u
  return dict(i=i,u=u,d=d,ver=ver[i],issued=batch,ready=ready,dn=norm(d),di=float(np.max(np.abs(d))))
 def exact(group):
  dd=sum((q["d"] for q in group),np.zeros_like(f))
  return loss(f)-loss(f+dd),bool(np.all(np.abs(f+dd)<=cap+1e-10))
 def apply(group,via_geo=False):
  nonlocal f
  if not group:return True
  b=sum(8*len(q["u"]) for q in group if not q.get("sent"))
  if not spend("commit",b,1,2*n*len(group),commit,"commit_bytes"):return False
  g,ok=exact(group);cnt["violations"]+=int(g< -1e-9 or not ok);assert g>=-1e-9 and ok
  for q in group:
   i=q["i"];assert q["ver"]==ver[i];x[i]+=q["u"];ver[i]+=1;assert np.max(np.abs(x[i]))<=1+1e-10
  f=f+sum((q["d"] for q in group),np.zeros_like(f));log.append([(q["i"],q["u"].copy()) for q in group])
  cnt["commits"]+=1;cnt["actions"]+=len(group);cnt["multi"]+=int(len(group)>1);cnt["geometry_groups"]+=int(via_geo)
  traj.append([t,loss(f)]);return True
 def exact_select(qs,groups):
  b=sum(8*len(q["u"]) for q in qs if not q.get("sent"))
  if not spend("exact",b,int(b>0),sum(6*n*(len(g)+1) for g in groups),extra="raw_bytes"):return None
  for q in qs:q["sent"]=True
  best=[];val=0.
  for group in groups:
   cnt["exact_tests"]+=1;g,ok=exact(group)
   if ok and g>val+1e-12:best=group;val=g
  return best
 while t<DEADLINE and batch<400:
  # All policies same per-recipient versioned state delivery; reliable, serialized.
  costs=[];updates=[]
  for i in range(4):
   pending=log[cursor[i]:];size=8+sum(8+sum(8+8*len(u) for _,u in gg) for gg in pending)
   if size<8*n+8:
    z=cache[i].copy()
    for gg in pending:z=z+sum((L[j]@u for j,u in gg),np.zeros_like(f))
    costs.append(size);updates.append(z)
   else:costs.append(8*n+8);updates.append(f.copy())
  if not spend("sync",sum(costs),1,sum(2*n*len(u) for i in range(4) for gg in log[cursor[i]:] for _,u in gg),extra="snapshot_bytes"):break
  cache=updates;cursor=[len(log)]*4;assert all(np.array_equal(z,f) for z in cache);cnt["syncs"]+=4
  if not spend("proposal",0,0,sum(16*n*A.shape[1]+22*n for A in L)):break
  # Independent issue time, delayed availability. Collection waits one simulated unit.
  for i in range(4):
   queue.append(propose(i,batch,t+delays[batch,i]));cnt["issued"]+=1
  if not spend("collect",96,0,0,1.):break
  due=[q for q in queue if q["ready"]<=t];queue=[q for q in queue if q["ready"]>t]
  fresh={}
  for q in sorted(due,key=lambda q:(q["issued"],q["i"])):
   if q["ver"]!=ver[q["i"]]:cnt["stale_own"]+=1;continue
   if q["i"] in fresh:cnt["superseded"]+=1
   fresh[q["i"]]=q
  qs=[fresh[i] for i in sorted(fresh)];cnt["stale_other"]+=sum(q["issued"]<batch for q in qs)
  batch+=1
  if not qs:continue
  groups=[list(g) for k in range(1,len(qs)+1) for g in itertools.combinations(qs,k)]
  if method=="central":
   best=exact_select(qs,groups)
   if best is None or not apply(best):break
   continue
  if method in ("sequential","fresh_serial"):
   stop=False
   for old in qs:
    q=old
    if method=="fresh_serial":
     # Exact fresh reoptimization of each available agent after preceding commits.
     # Charge current state to that agent, proposal work, and raw action.
     i=q["i"];A=L[i]
     if not spend("proposal",8*n+8,1,16*n*A.shape[1]+22*n,extra="snapshot_bytes"):stop=True;break
     q=propose(i,batch-1,t)
    best=exact_select([q],[[q]])
    if best is None or not apply(best):stop=True;break
   if stop:break
   continue
  if not spend("local",33*len(qs),1,6*n*len(qs),extra="local_bytes"):break
  best=[];val=0.
  for q in qs:
   q["g"],q["ok"]=exact([q])
   if q["ok"] and q["g"]>val+1e-12:best=[q];val=q["g"]
  if method=="singleton":
   if not apply(best):break
   continue
  def lower(group,geo):
   a=sum(q["g"] for q in group)
   if not geo:return a-lip*sum(q["dn"]*p["dn"] for q,p in itertools.combinations(group,2))
   for q,p in itertools.combinations(group,2):
    U,s,V,tail=bases[q["i"],p["i"]];u=U.T@q["u"];v=V.T@p["u"]
    e=tail*norm(q["u"]-U@u)*norm(p["u"]-V@v)
    drift=min(lip,third*(float(np.max(np.abs(f-f0)))+.5*(q["di"]+p["di"])))
    a-=float((u*s)@v)+e+drift*q["dn"]*p["dn"]
   for q,p,z in itertools.combinations(group,3):
    a-=third*min(q["di"]*p["dn"]*z["dn"],p["di"]*q["dn"]*z["dn"],z["di"]*q["dn"]*p["dn"])
   return a
  # Fixed 8 contiguous signed cells, one parallel message round, not adaptive.
  # Only ask if a gain candidate can exceed best singleton.
  multi=[g for g in groups if len(g)>1];via=False
  def rank(geo):
   ranked=[]
   for g in multi:
    a=lower(g,geo);actual,_=exact(g);cnt["bound_violations"]+=int(a>actual+1e-8);assert a<=actual+1e-8
    cnt["geo_tests" if geo else "local_tests"]+=1
    if a>val+1e-12:ranked.append((a,g))
   return sorted(ranked,key=lambda z:-z[0])
  if not spend("local",0,0,32*len(multi)):break
  ranked=rank(False)
  # Predeclared selective geometry: only when commit service exceeds 2 RTTs,
  # no locally superior multi-group and at least 2 positive unilateral gains.
  if method=="dug" and not ranked and commit>2*rtt and sum(q["g"]>0 for q in qs)>=2:
   pairs=list(itertools.combinations(qs,2));rankdim=6
   if bases is None:
    cost=sum(8*((L[i].shape[1]+L[j].shape[1]+1)*rankdim+1) for i,j in itertools.combinations(range(4),2))
    ops=sum(2*n*L[i].shape[1]*L[j].shape[1]+10*max(L[i].shape[1],L[j].shape[1])**3 for i,j in itertools.combinations(range(4),2))
    if not spend("geometry",cost,1,ops,extra="setup_bytes"):break
    bases={}
    for i,j in itertools.combinations(range(4),2):
     U,s,V=np.linalg.svd(L[i].T@(weights(f0)[:,None]*L[j]),full_matrices=False)
     bases[i,j]=(U[:,:rankdim],s[:rankdim],V[:rankdim,:].T,float(s[rankdim]))
   if not spend("geometry",len(pairs)*8*(2*rankdim+2),1,rankdim*sum(len(q["u"])+len(p["u"]) for q,p in pairs)+64*len(multi),extra="signature_bytes"):break
   ranked=rank(True);via=True
  if ranked:
   cells=np.array_split(np.arange(n),8);needed={q["i"]:q for _,g in ranked for q in g}
   if not spend("constraint",len(needed)*8*24,1,2*n*len(needed),extra="constraint_bytes"):break
   extrema={i:[(float((q["d"][c]/cap[c]).min()),float((q["d"][c]/cap[c]).max())) for c in cells] for i,q in needed.items()}
   z=f/cap
   for a,g in ranked:
    if all(float(z[c].min())+sum(extrema[q["i"]][j][0] for q in g)>=-1 and float(z[c].max())+sum(extrema[q["i"]][j][1] for q in g)<=1 for j,c in enumerate(cells)):
     assert exact(g)[1];best=g;val=a;break
  if not best:
   best=exact_select(qs,groups);via=False
   if best is None:break
  if not apply(best,via and len(best)>1):break
 return dict(gain=(initial-loss(f))/initial,initial=initial,final=loss(f),elapsed=t,counts=cnt,times=times,trajectory=traj,batches=batch)
def main(p):
 rows=[]
 datasets=[(k,data(p/("case"+k+".m"),k),None) for k in FILES];L,y=dataset(p/"wdbc.data");datasets.append(("wdbc",L,y))
 for name,L,y in datasets:
  for seed in SEEDS:
   rng=np.random.default_rng(seed);x0=[rng.uniform(-.6,.6,A.shape[1]) for A in L]
   for c in COMMITS:
    for r in RTTS:
     for m in METHODS:rows.append(dict(case=name,seed=seed,commit_service=c,rtt=r,method=m,**run(L,x0,y,seed,c,r,m)))
 summary={}
 for m in METHODS:
  a=[z for z in rows if z["method"]==m];summary[m]={"mean_gain":float(np.mean([z["gain"] for z in a])),"counts":{k:sum(z["counts"][k] for z in a) for k in a[0]["counts"]}}
 print(json.dumps(dict(deadline=DEADLINE,bw=BW,ops_rate=OPS,paths=len(rows),summary=summary,rows=rows),sort_keys=True,indent=2))
if __name__=="__main__":
 p=argparse.ArgumentParser();p.add_argument("directory",type=Path);main(p.parse_args().directory)

