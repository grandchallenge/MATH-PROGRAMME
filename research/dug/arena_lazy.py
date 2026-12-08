"""Arena 005: lazy factor service, correlated decision certificates, versioned drift."""
import argparse,json,math,pathlib,time
import numpy as np
import arena_engine as a
from arena_composition import FILES,load,loss,lc
MODES=("bound","full","group","interval","diff");SEEDS=(1101,1102,1103);WIDTH=12;ROUNDS=16
def run(key,path,seed,source,owner_source):
 adj,edges,fac=load(path,key);n=len(adj);rng=np.random.default_rng(seed)
 x=rng.uniform(-.45,.45,n);target=rng.uniform(-.9,.9,n);initial=loss(x,target,fac)
 cap={(i,j):max(.25,1.1*abs(x[i]-x[j])+.05) for i,j in edges}
 by=[[] for _ in x]
 for f in fac:
  for i in f[0]:by[i].append(f)
 schedule=[];cluster=[]
 for t in range(ROUNDS):
  if t%2==0:
   cluster=[int(rng.integers(n))]
   while len(cluster)<WIDTH:
    cand=sorted(set().union(*(adj[i] for i in cluster))-set(cluster))
    cluster.append(int(rng.choice(cand)) if cand else next(i for i in range(n) if i not in cluster))
  # Recurrent cluster and delayed proposals; target versions change on fixed 4 nodes.
  changed=sorted(rng.choice(cluster,4,replace=False).tolist()) if t else []
  shifts=rng.choice([-.2,.2],len(changed)).tolist()
  schedule.append((cluster.copy(),rng.choice([.8,1.4,1.95],WIDTH),rng.integers(0,3,WIDTH),changed,shifts))
 ver=np.zeros(n,int);pending=[];trace=[];cum=0.;stats=dict(issued=0,stale=0,overflow=0,commits=0,actions=0,multi=0,terms=0,groups=0,query_rounds=0,owner_setup_evals=0,owner_query_evals=0,invalid=0,changed=0,active_max=0,available_terms=0)
 start=time.monotonic();deadline=start+20;w=None;o=None
 try:
  w=a.Worker(source,deadline,seed);o=a.Worker(owner_source,deadline,seed+1)
  for t,(nodes,steps,delays,changed,shifts) in enumerate(schedule):
   for i,s in zip(changed,shifts):target[i]=np.clip(target[i]+s,-.9,.9);ver[i]+=1;stats["changed"]+=1
   for i,step,lag in zip(nodes,steps,delays):
    grad=x[i]-target[i];smooth=1.
    for f in by[i]:
     ids,co,weight=f;c=co[ids.index(i)];z=sum(x[j]*v for j,v in zip(ids,co));grad+=weight*c*math.tanh(z);smooth+=weight*c*c
    d=float(np.clip(x[i]-step*grad/smooth,-1,1)-x[i]);pending.append((t+int(lag),t,i,int(ver[i]),d));stats["issued"]+=1
   due=[v for v in pending if v[0]<=t];pending=[v for v in pending if v[0]>t];props={}
   for _,issued,i,v,d in sorted(due,key=lambda z:z[1]):
    if v!=ver[i]:stats["stale"]+=1;continue
    if abs(d)>1e-12:props[i]=d
   if len(props)>WIDTH:stats["overflow"]+=len(props)-WIDTH;props=dict(sorted(props.items())[:WIDTH])
   before=loss(x,target,fac);nodes=sorted(props);idx={i:j for j,i in enumerate(nodes)};stats["active_max"]=max(stats["active_max"],len(nodes))
   unary=[[float(x[i]-target[i]),props[i]] for i in nodes]
   views=[]
   for ids,co,weight in fac:
    active=[(idx[i],c*props[i]) for i,c in zip(ids,co) if i in idx]
    if active:views.append([[i for i,d in active],[d for i,d in active],sum(float(x[i])*c for i,c in zip(ids,co)),weight])
   constraints=[]
   for (i,j),c in cap.items():
    if i not in idx and j not in idx:continue
    ids=[idx[k] for k in (i,j) if k in idx];bad=[]
    for mask in range(1<<len(ids)):
     val=x[i]-x[j]
     if i in idx:val+=props[i]*bool(mask&(1<<ids.index(idx[i])))
     if j in idx:val-=props[j]*bool(mask&(1<<ids.index(idx[j])))
     if abs(val)>c+1e-10:bad.append(mask)
    if bad:constraints.append([ids,bad])
   msg=dict(type="setup",n=len(nodes),unary=unary,factors=views)
   z=o.ask(msg);stats["owner_setup_evals"]+=z["evals"];stats["available_terms"]+=len(z["terms"])
   summary=dict(type="summary",gain=z["gain"],terms=z["terms"],constraints=constraints)
   r=w.ask(summary);seen=set();groups=set()
   while "mask" not in r:
    if set(r)=={"terms"}:
     ks=r["terms"];avail=set(k for k,b in z["terms"])
     if not ks or len(set(ks))!=len(ks) or not set(ks)<=avail-seen:raise a.ArenaError("invalid term request")
     seen.update(ks);stats["terms"]+=len(ks);q=o.ask({"type":"terms","keys":ks})
    elif set(r)=={"groups"}:
     ks=r["groups"]
     if not ks or len(set(ks))!=len(ks) or any(type(k)!=int or not 0<k<1<<len(nodes) or k in groups for k in ks):raise a.ArenaError("invalid group request")
     if any(any(sum(((k>>i)&1)<<j for j,i in enumerate(ids)) in bad for ids,bad in constraints) for k in ks):raise a.ArenaError("infeasible group request")
     groups.update(ks);stats["groups"]+=len(ks);q=o.ask({"type":"groups","masks":ks})
    else:raise a.ArenaError("invalid request")
    stats["query_rounds"]+=1;stats["owner_query_evals"]+=q.pop("evals")
    r=w.ask({"type":"reply",**q})
   mask=r["mask"]
   if set(r)!={"mask"} or type(mask)!=int or not 0<=mask<1<<len(nodes):raise a.ArenaError("invalid mask")
   new=x.copy()
   for j,i in enumerate(nodes):
    if mask>>j&1:new[i]+=props[i];ver[i]+=1
   after=loss(new,target,fac);gain=before-after
   ok=gain>=-1e-9 and np.max(np.abs(new))<=1+1e-10 and all(abs(new[i]-new[j])<=c+1e-10 for (i,j),c in cap.items())
   if not ok:stats["invalid"]+=1;raise a.ArenaError("invalid commit")
   x=new;cum+=gain;stats["commits"]+=int(mask!=0);stats["actions"]+=mask.bit_count();stats["multi"]+=int(mask.bit_count()>1)
   trace.append(dict(round=t,mask=mask,gain=gain,before=before,after=after,setup=msg,constraints=constraints))
   if sum(v.read+v.written for v in (w,o))>5_000_000 or time.monotonic()>deadline:raise a.ArenaError("resource budget")
  elapsed=time.monotonic()-start
  return dict(case=key,seed=seed,nodes=n,initial=initial,final=loss(x,target,fac),cumulative_gain=cum,normalized_gain=cum/initial,counts=stats,coordinator=w.stats(),owner=o.stats(),elapsed_seconds=elapsed,trace=trace,pending_end=len(pending))
 finally:
  if w is not None:w.close()
  if o is not None:o.close()
def audit(r,mode):
 # Independent vectorized exhaustive check, outside measured fixture time.
 max_regret=0.;total_regret=0.
 for t in r["trace"]:
  q=t["setup"];n=q["n"];ms=np.arange(1<<n,dtype=np.int64);bits=((ms[:,None]>>np.arange(n))&1).astype(float)
  gains=bits@np.array([-(v*d+.5*d*d) for v,d in q["unary"]])
  for ids,ds,z,w in q["factors"]:
   zz=z+bits[:,ids]@np.array(ds)
   gains+=w*(lc(z)-(np.logaddexp(zz,-zz)-np.log(2)))
  allowed=np.ones(len(ms),bool)
  for ids,bad in t["constraints"]:
   patterns=(bits[:,ids]@np.array([1<<i for i in range(len(ids))])).astype(int);allowed&=~np.isin(patterns,bad)
  k=t["mask"];assert allowed[k] and abs(gains[k]-t["gain"])<1e-8
  regret=max(0.,float(gains[allowed].max()-gains[k]));max_regret=max(max_regret,regret);total_regret+=regret
  if mode!="bound":assert regret<1e-8,(mode,t["round"],regret)
 return dict(max_regret=max_regret,total_regret=total_regret)

