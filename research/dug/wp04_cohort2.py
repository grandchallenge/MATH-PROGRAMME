"""WP04 cohort 2: signed constraint refinement, exact versioned state log."""
import argparse,itertools,json
from pathlib import Path
import numpy as np
from wp04_cohort import FILES,data,phi,norm,setup,M3,R,TOL
SEEDS=(601,602,603);DELAYS=(0,1,3);T=60;N=4
METHODS=("singleton","signed","signed_geo","sequential","central")
def path(Ls,x0,lag,alphas,noise,method):
 x=[v.copy() for v in x0];f=sum(L@v for L,v in zip(Ls,x));f0=f.copy()
 cap=np.maximum(.15,1.15*np.abs(f)+.03);initial=phi(f)
 ver=[0]*N;queue=[];log=[];cache=[f.copy() for _ in range(N)];cursor=[0]*N
 bases=None;rows=[];n=len(f)
 # Fixed binary partition in original public line order.
 root=np.arange(n);cells={1:root}
 def children(c):
  ids=cells[c]
  if len(ids)==1:return ()
  a,b=2*c,2*c+1
  if a not in cells:cells[a],cells[b]=np.array_split(ids,2)
  return a,b
 cnt={k:0 for k in ("issued","arrived","stale_own","stale_other","superseded","accepted","groups","multi_groups","exact_tests","local_revalidations","local_tests","geometry_tests","geometry_selected","fallback_batches","signed_tests","signed_pass","signed_fail","refined_cells","constraint_messages","constraint_bytes","snapshot_bytes","full_snapshot_counterfactual","log_syncs","cached_syncs","full_syncs","metadata_bytes","local_bytes","signature_bytes","raw_bytes","commit_bytes","basis_setup_bytes","objective_violations","feasibility_violations","bound_violations")}
 def sync(i):
  # Log stores committed groups of raw block actions, not dense flow changes.
  pending=log[cursor[i]:];full=8*n+8
  cost=8+sum(8+sum(8+8*len(u) for _,u in group) for group in pending)
  cnt["full_snapshot_counterfactual"]+=full
  if cost<full:
   for group in pending:
    cache[i]=cache[i]+sum((Ls[j]@u for j,u in group))
   cnt["snapshot_bytes"]+=cost
   cnt["cached_syncs" if not pending else "log_syncs"]+=1
  else:
   cache[i]=f.copy();cnt["snapshot_bytes"]+=full;cnt["full_syncs"]+=1
  cursor[i]=len(log)
  assert np.array_equal(cache[i],f),"version log reconstruction mismatch"
 for t in range(T+int(np.max(lag))):
  # Reliable ordered per-recipient sync, including flush. Same for all policies.
  for i in range(N):sync(i)
  if t<T:
   for i,L in enumerate(Ls):
    cnt["issued"]+=1;cnt["metadata_bytes"]+=24
    grad=L.T@np.tanh(cache[i]);direction=-grad+.15*norm(grad)*noise[i][t]
    d=L@direction;step=alphas[t,i]*max(0.,-float(grad@direction))/max(float(d@d),1e-30)
    u=np.clip(x[i]+step*direction,-1,1)-x[i];d=L@u
    g=phi(cache[i])-phi(cache[i]+d)
    for _ in range(10):
     if g>1e-12:break
     u*=.5;d=L@u;g=phi(cache[i])-phi(cache[i]+d)
    if g<=1e-12:continue
    queue.append(dict(i=i,t=t,due=t+int(lag[t,i]),ver=ver[i],u=u,d=d,dn=norm(d),di=float(np.max(np.abs(d)))))
  due=[q for q in queue if q["due"]==t];queue=[q for q in queue if q["due"]!=t];cnt["arrived"]+=len(due)
  fresh={}
  for q in sorted(due,key=lambda q:(q["t"],q["i"])):
   if q["ver"]!=ver[q["i"]]:cnt["stale_own"]+=1;continue
   if q["i"] in fresh:cnt["superseded"]+=1
   fresh[q["i"]]=q
  qs=[fresh[i] for i in sorted(fresh)];cnt["stale_other"]+=sum(q["t"]<t for q in qs)
  def exact(group,charge=True):
   if charge:cnt["exact_tests"]+=1
   dd=sum((q["d"] for q in group),np.zeros_like(f))
   return phi(f)-phi(f+dd),bool(np.all(np.abs(f+dd)<=cap+TOL))
  def raw(q):
   if not q.get("sent"):cnt["raw_bytes"]+=8*len(q["u"]);q["sent"]=True
  def commit(group):
   nonlocal f
   if not group:return
   g,ok=exact(group,False);cnt["objective_violations"]+=int(g< -TOL);cnt["feasibility_violations"]+=int(not ok)
   assert g>=-TOL and ok
   for q in group:
    i=q["i"];assert q["ver"]==ver[i]
    if not q.get("sent"):cnt["commit_bytes"]+=8*len(q["u"])
    x[i]+=q["u"];ver[i]+=1;assert np.max(np.abs(x[i]))<=1+TOL
   # Same deterministic group sum on every replica (zero initializer).
   f=f+sum((q["d"] for q in group),np.zeros_like(f))
   log.append([(q["i"],q["u"].copy()) for q in group])
   cnt["accepted"]+=len(group);cnt["groups"]+=1;cnt["multi_groups"]+=int(len(group)>1)
   assert np.allclose(f,sum(L@v for L,v in zip(Ls,x)),atol=1e-9)
  groups=[list(z) for k in range(1,len(qs)+1) for z in itertools.combinations(qs,k)]
  def best_exact():
   for q in qs:raw(q)
   best=[];value=0.
   for group in groups:
    g,ok=exact(group)
    if ok and g>value+1e-12:best=group;value=g
   return best
  if method=="central":commit(best_exact())
  elif method=="sequential":
   for q in qs:
    raw(q);g,ok=exact([q])
    if ok and g>1e-12:commit([q])
  else:
   # Agents synchronized before this batch, can exactly revalidate their own
   # proposals against current shared f, without sharing the action.
   for q in qs:
    fs=cache[q["i"]];q["g"]=phi(fs)-phi(fs+q["d"])
    q["ok"]=bool(np.all(np.abs(fs+q["d"])<=cap))
    cnt["local_revalidations"]+=1
    cnt["local_bytes"]+=33 # gain, two flow norms, action norm, feasibility bit byte
   best=[];value=0.
   for q in qs:
    if q["ok"] and q["g"]>value+1e-12:best=[q];value=q["g"]
   if method=="singleton":
    commit(best)
   else:
    messages={};fn=f/cap
    # Cap extra batch feasibility/signature traffic at cost of all raw
    # candidate actions; if exhausted, exact fallback, not free disclosure.
    budget=sum(8*len(q["u"]) for q in qs);spent=0;exhausted=False
    def feasible(group):
     nonlocal spent,exhausted
     cnt["signed_tests"]+=1
     stack=[1]
     while stack:
      c=stack.pop();ids=cells[c]
      for q in group:
       key=(q["i"],c)
       if key not in messages:
        if spent+24>budget:exhausted=True;return False
        z=q["d"][ids]/cap[ids];messages[key]=(float(z.min()),float(z.max()))
        spent+=24;cnt["constraint_bytes"]+=24;cnt["constraint_messages"]+=1
      lo=float(fn[ids].min())+sum(messages[q["i"],c][0] for q in group)
      hi=float(fn[ids].max())+sum(messages[q["i"],c][1] for q in group)
      if lo>=-1 and hi<=1:continue
      # If entire interval outside constraint, impossibility is certified.
      if lo>1 or hi< -1 or len(ids)==1:cnt["signed_fail"]+=1;return False
      cnt["refined_cells"]+=1;stack.extend(children(c))
     cnt["signed_pass"]+=1
     assert exact(group,False)[1]
     return True

    def lower(group,geo):
     l=sum(q["g"] for q in group)
     if not geo:return l-sum(a["dn"]*b["dn"] for a,b in itertools.combinations(group,2))
     for a,b in itertools.combinations(group,2):
      U,s,V,tail=bases[a["i"],b["i"]];ua=U.T@a["u"];vb=V.T@b["u"]
      pred=float((ua*s)@vb)
      e=tail*norm(a["u"]-U@ua)*norm(b["u"]-V@vb)
      drift=min(1.,M3*(float(np.max(np.abs(f-f0)))+.5*(a["di"]+b["di"])))
      l-=pred+e+drift*a["dn"]*b["dn"]
     for a,b,c in itertools.combinations(group,3):
      l-=M3*min(a["di"]*b["dn"]*c["dn"],b["di"]*a["dn"]*c["dn"],c["di"]*a["dn"]*b["dn"])
     return l
    def select(geo):
     nonlocal best,value
     ranked=[]
     for group in groups:
      if len(group)<2:continue
      l=lower(group,geo);g,_=exact(group,False)
      cnt["bound_violations"]+=int(l>g+1e-8);assert l<=g+1e-8
      cnt["geometry_tests" if geo else "local_tests"]+=1
      if l>value+1e-12:ranked.append((l,group))
     for l,group in sorted(ranked,key=lambda a:-a[0]):
      if exhausted:break
      if feasible(group):best=group;value=l;return True
     return False
    select(False)
    # Geometry only when at least two positive local gains, no group selected,
    # and the batch budget permits signatures. Lazy reference setup is charged.
    if method=="signed_geo" and len(best)<2 and not exhausted and sum(q["g"]>0 for q in qs)>=2:
     cost=len(list(itertools.combinations(qs,2)))*8*(2*R+2)
     if spent+cost<=budget:
      if bases is None:
       bases=setup(Ls,f0)
       cnt["basis_setup_bytes"]+=sum((len(U)+len(V)+1)*len(s)*8+8 for U,s,V,tail in bases.values())
      spent+=cost;cnt["signature_bytes"]+=cost
      cnt["geometry_selected"]+=int(select(True))
    # If local/geometry can make progress, do not centralize only to find
    # a better subset. Fallback if all certificates fail or budget exhausted.
    if qs and (not best or exhausted):
     cnt["fallback_batches"]+=1;best=best_exact()
    commit(best)
  rows.append({"tick":t,"objective":phi(f),"max_ratio":float(np.max(np.abs(f)/cap)),"accepted":cnt["accepted"]})
 assert not queue
 cnt["incremental_bytes"]=sum(cnt[k] for k in ("metadata_bytes","local_bytes","constraint_bytes","signature_bytes","raw_bytes","commit_bytes","basis_setup_bytes"))
 cnt["total_bytes"]=cnt["incremental_bytes"]+cnt["snapshot_bytes"]
 cnt["total_full_snapshot_bytes"]=cnt["incremental_bytes"]+cnt["full_snapshot_counterfactual"]
 return dict(initial=initial,final=phi(f),normalized_improvement=(initial-phi(f))/initial,counts=cnt,trajectory=rows)
def main(directory):
 rows=[]
 for key in FILES:
  Ls=data(directory/("case"+key+".m"),key)
  for seed in SEEDS:
   rng=np.random.default_rng(seed);x0=[rng.uniform(-.6,.6,L.shape[1]) for L in Ls]
   alphas=rng.choice([.6,1.,1.6,1.95],size=(T,N))
   noise=[rng.normal(size=(T,L.shape[1])) for L in Ls];noise=[z/np.linalg.norm(z,axis=1,keepdims=True) for z in noise]
   for delay in DELAYS:
    lag=rng.integers(0,delay+1,size=(T,N))
    for method in METHODS:
     rows.append(dict(case=key,seed=seed,maxlag=delay,method=method,**path(Ls,x0,lag,alphas,noise,method)))
 summary={}
 for method in METHODS:
  a=[z for z in rows if z["method"]==method]
  summary[method]=dict(mean_normalized_improvement=float(np.mean([z["normalized_improvement"] for z in a])),worst_normalized_improvement=min(z["normalized_improvement"] for z in a),counts={k:sum(z["counts"][k] for z in a) for k in a[0]["counts"]})
 print(json.dumps(dict(scope="source-pinned network-derived nonlinear simulation; constructed delays/proposals/constraints; float64, no AC or unrestricted concurrency",seeds=SEEDS,delays=DELAYS,ticks=T,paths=len(rows),summary=summary,rows=rows),sort_keys=True,indent=2))
if __name__=="__main__":
 p=argparse.ArgumentParser();p.add_argument("directory",type=Path);main(p.parse_args().directory)

