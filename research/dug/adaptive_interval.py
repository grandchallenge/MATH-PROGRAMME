import json,sys
MODE='interval'
def supersets(k):
 sub=full^k
 while True:
  yield k|sub
  if sub==0:break
  sub=(sub-1)&(full^k)
def init(q):
 global n,full,feasible,known,unc,terms,exact
 n=len(q["gain"]);full=(1<<n)-1;known=[0.]*(full+1);unc=[0.]*(full+1);exact={0:0.}
 terms=dict(q["terms"])
 for k in range(1,full+1):
  bit=k&-k;known[k]=known[k^bit]+q["gain"][bit.bit_length()-1]
 feasible=[k for k in range(full+1) if not any(sum(((k>>i)&1)<<j for j,i in enumerate(ids)) in bad for ids,bad in q["constraints"])]
 for k,b in terms.items():
  for mask in supersets(k):unc[mask]+=b
 exact={k:known[k] for k in feasible if unc[k]==0.}
def update(q):
 for k,v in q.get("terms",[]):
  b=terms.pop(k)
  for mask in supersets(k):known[mask]+=v;unc[mask]-=b
 exact.update(q.get("groups",[]))
def decide():
 if MODE=="bound":
  # Global Lipschitz telescoping covers higher order with pair products alone.
  def lo(k):return known[k]-sum(b for t,b in terms.items() if t.bit_count()==2 and k&t==t)
  return {"mask":max(feasible,key=lambda k:(lo(k),-k))}
 if MODE=="full":
  if terms:return {"terms":list(terms)}
  return {"mask":max(feasible,key=lambda k:(known[k],-k))}
 if MODE=="group":
  def lo(k):return exact.get(k,known[k]-unc[k])
  def hi(k):return exact.get(k,known[k]+unc[k])
  inc=max(feasible,key=lambda k:(lo(k),-k))
  cand=sorted((k for k in feasible if k!=inc and k not in exact and hi(k)>lo(inc)+1e-10),key=lambda k:(-hi(k),k))
  if not cand:return {"mask":inc}
  return {"groups":(([inc] if inc not in exact else [])+cand)[:4]}
 inc=max(feasible,key=lambda k:(known[k]-unc[k],-k))
 def gap(k):
  return known[k]-known[inc]+unc[k]+unc[inc]-(2*unc[k&inc] if MODE=="diff" else 0.)
 cand=[k for k in feasible if k!=inc]
 if not cand:return {"mask":inc}
 challenger=max(cand,key=gap)
 if gap(challenger)<=1e-10:return {"mask":inc}
 # All common unknown terms cancel in difference mode.
 relevant=[(t,b) for t,b in terms.items() if (((t&inc)==t)!=((t&challenger)==t) if MODE=="diff" else ((t&inc)==t or (t&challenger)==t))]
 if not relevant:raise ValueError("unresolved without terms")
 return {"terms":[t for t,b in sorted(relevant,key=lambda p:(-p[1],p[0]))[:4]]}
for line in sys.stdin:
 q=json.loads(line);t=q["type"]
 if t=="init":r={"ok":True}
 else:
  if t=="summary":init(q)
  elif t=="reply":update(q)
  else:raise ValueError(t)
  r=decide()
 print(json.dumps(r),flush=True)
