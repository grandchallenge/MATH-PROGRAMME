"""Sparse nonlinear composition challenge, pinned PGLib topology, not power flow."""
import argparse,itertools,json,math,pathlib,re,time
import numpy as np
import arena_engine as a
FILES={"118_ieee":"b1af0833849040c04babc3700631cff0d9afa66b79c5d3e13ae79bdf516cec78","300_ieee":"7ecf056d5942135765200ad7ae8791c28f0d35fb1dc888ba2c32dfc950f3c2f5"}
SEEDS=(1001,1002,1003);ROUNDS=16;WIDTH=8
MODES=("serial","graph","bound","dug","central")
def load(p,key):
 b=p.read_bytes()
 if a.sha(b)!=FILES[key]:raise ValueError("data identity")
 def rows(name):
  z=re.search(r"mpc\."+name+r"\s*=\s*\[(.*?)\];",b.decode(),re.S).group(1)
  return [[float(v) for v in l.split("%")[0].strip().rstrip(";").split()] for l in z.splitlines() if l.split("%")[0].strip()]
 bus=rows("bus");br=rows("branch");idx={int(x[0]):i for i,x in enumerate(bus)}
 edges=sorted(set(tuple(sorted((idx[int(x[0])],idx[int(x[1])]))) for x in br if x[10]==1 and x[0]!=x[1]))
 adj=[set() for _ in bus]
 for i,j in edges:adj[i].add(j);adj[j].add(i)
 factors=[((i,j),(1.,-1.),.8) for i,j in edges]
 # One deterministic wedge per center with two neighbors, genuine third order.
 for i,neigh in enumerate(adj):
  if len(neigh)>=2:
   j,k=sorted(neigh)[:2];factors.append(((j,i,k),(.5,-1.,.5),.6))
 return adj,edges,factors
def lc(z):return float(np.logaddexp(z,-z)-np.log(2))
def fval(x,fac):
 ids,c,w=fac;return w*lc(sum(x[i]*v for i,v in zip(ids,c)))
def loss(x,target,factors):
 return .5*float(np.sum((x-target)**2))+sum(fval(x,f) for f in factors)
def run(key,path,seed,source):
 adj,edges,fac=load(path,key);n=len(adj);rng=np.random.default_rng(seed)
 x=rng.uniform(-.45,.45,n);target=rng.uniform(-.9,.9,n);initial=loss(x,target,fac)
 cap={(i,j):max(.25,1.1*abs(x[i]-x[j])+.05) for i,j in edges}
 by=[[] for _ in x]
 for f in fac:
  for i in f[0]:by[i].append(f)
 # Exogenous cluster, step and delivery schedule fixed independently of policy.
 schedule=[]
 for t in range(ROUNDS):
  q=[int(rng.integers(n))]
  while len(q)<WIDTH:
   cand=sorted(set().union(*(adj[i] for i in q))-set(q))
   q.append(int(rng.choice(cand)) if cand else next(i for i in range(n) if i not in q))
  schedule.append((q,rng.choice([.8,1.4,1.95],WIDTH),rng.integers(0,2,WIDTH)))
 ver=np.zeros(n,int);pending=[];counts=dict(issued=0,stale=0,overflow=0,commits=0,actions=0,multi=0,pair_queries=0,full_queries=0,summary_messages=0,exact_checks=0,invalid=0,nonzero_triples=0)
 trajectory=[];start=time.monotonic();w=a.Worker(source,start+20,seed)
 def summary(props):
  # Current local gain from incident factors only, not global objective.
  nodes=sorted(props);ds=[props[i] for i in nodes];index={i:k for k,i in enumerate(nodes)}
  unary=[];pairs={};triples={};b3={};constraints=[]
  for i,d in zip(nodes,ds):unary.append(float(-((x[i]-target[i])*d+.5*d*d)))
  for f in fac:
   ids,c,weight=f;active=[(index[i],c0*props[i]) for i,c0 in zip(ids,c) if i in index]
   if not active:continue
   z=sum(x[i]*v for i,v in zip(ids,c));base=lc(z)
   def gain(t):return weight*(base-lc(z+sum(v for _,v in t)))
   one=[gain([p]) for p in active]
   for p,g in zip(active,one):unary[p[0]]+=g
   pq={}
   for j,k in itertools.combinations(range(len(active)),2):
    ij=tuple(sorted((active[j][0],active[k][0])));v=gain([active[j],active[k]])-one[j]-one[k]
    r=pairs.setdefault(ij,[0.,0.]);r[0]+=weight*abs(active[j][1]*active[k][1]);r[1]+=v;pq[j,k]=v
   if len(active)==3:
    ij=tuple(sorted(p[0] for p in active))
    v=gain(active)-sum(one)-sum(pq.values());triples[ij]=triples.get(ij,0.)+v
    b3[ij]=b3.get(ij,0.)+4/(3*math.sqrt(3))*weight*math.prod(abs(p[1]) for p in active)
  # Per-edge feasibility owner publishes exact allowed binary patterns.
  for (i,j),c in cap.items():
   if i not in index and j not in index:continue
   ids=[index[k] for k in (i,j) if k in index];bad=[]
   for mask in range(1<<len(ids)):
    val=x[i]-x[j]
    if i in index:val+=props[i]*bool(mask&(1<<ids.index(index[i])))
    if j in index:val-=props[j]*bool(mask&(1<<ids.index(index[j])))
    if abs(val)>c+1e-10:bad.append(mask)
   if bad:constraints.append([ids,bad])
  for k,v in pairs.items():assert abs(v[1])<=v[0]+1e-10
  for k,v in triples.items():assert abs(v)<=b3[k]+1e-10
  counts["nonzero_triples"]+=sum(abs(v)>1e-10 for v in triples.values())
  pub={"type":"summary","nodes":nodes,"gain":unary,"pair_bounds":[[*k,v[0]] for k,v in sorted(pairs.items())],
       "triple_bounds":[[*k,v] for k,v in sorted(b3.items())],"constraints":constraints}
  return pub,[[*k,v[1]] for k,v in sorted(pairs.items())],[[*k,v] for k,v in sorted(triples.items())]
 def decide(props):
  pub,pair,triple=summary(props);counts["summary_messages"]+=1
  r=w.ask(pub)
  if r=={"query":"pair"}:
   counts["pair_queries"]+=1;r=w.ask({"type":"pair","pair":pair})
  elif r=={"query":"full"}:
   counts["full_queries"]+=1;r=w.ask({"type":"full","pair":pair,"triple":triple})
  mask=r.get("mask");serial=r.get("serial",False)
  if type(mask)!=int or not 0<=mask<1<<len(props) or type(serial)!=bool:raise a.ArenaError("invalid selection")
  if serial and mask.bit_count()>1:raise a.ArenaError("invalid serial selection")
  return [i for k,i in enumerate(pub["nodes"]) if mask&(1<<k)],serial
 try:
  for t,(nodes,steps,delays) in enumerate(schedule):
   for i,step,lag in zip(nodes,steps,delays):
    grad=x[i]-target[i];smooth=1.
    for f in by[i]:
     ids,co,weight=f;c=co[ids.index(i)];z=sum(x[j]*v for j,v in zip(ids,co));grad+=weight*c*math.tanh(z);smooth+=weight*c*c
    d=float(np.clip(x[i]-step*grad/smooth,-1,1)-x[i])
    pending.append((t+int(lag),t,i,int(ver[i]),d));counts["issued"]+=1
   due=[v for v in pending if v[0]<=t];pending=[v for v in pending if v[0]>t];props={}
   for _,issued,i,v,d in sorted(due,key=lambda z:z[1]):
    if v!=ver[i]:counts["stale"]+=1;continue
    if abs(d)>1e-12:props[i]=d
   if len(props)>WIDTH:counts["overflow"]+=len(props)-WIDTH;props=dict(sorted(props.items())[:WIDTH])
   while props:
    group,serial=decide(props)
    if not group:break
    before=loss(x,target,fac);new=x.copy()
    for i in group:new[i]+=props[i]
    after=loss(new,target,fac);counts["exact_checks"]+=1
    ok=after<=before+1e-9 and np.max(np.abs(new))<=1+1e-10 and all(abs(new[i]-new[j])<=c+1e-10 for (i,j),c in cap.items())
    if not ok:counts["invalid"]+=1;raise a.ArenaError("invalid commit")
    x=new;counts["commits"]+=1;counts["actions"]+=len(group);counts["multi"]+=int(len(group)>1)
    for i in group:ver[i]+=1;del props[i]
    if not serial:break
   trajectory.append(loss(x,target,fac))
   if w.read+w.written>5_000_000 or time.monotonic()>start+20:raise a.ArenaError("resource budget")
  return dict(case=key,seed=seed,nodes=n,edges=len(edges),factors=len(fac),initial=initial,final=trajectory[-1],
   gain=(initial-trajectory[-1])/initial,trajectory=trajectory,counts=counts,wire=w.stats(),elapsed_seconds=time.monotonic()-start,pending_end=len(pending))
 finally:w.close()
def main(p,mode,seed):
 source=pathlib.Path(__file__).with_name("coord_"+mode+".py").read_bytes()
 out=[run(k,p/("case"+k+".m"),seed,source) for k in FILES]
 return dict(mode=mode,source_sha256=a.sha(source),results=out)
if __name__=="__main__":
 p=argparse.ArgumentParser();p.add_argument("directory",type=pathlib.Path);p.add_argument("--mode",choices=MODES,required=True);p.add_argument("--seed",type=int,choices=SEEDS,required=True);z=p.parse_args();a.emit(main(z.directory,z.mode,z.seed))

