import json,sys
MODE = 'central'
def choose(m,pair=None,triple=None):
 n=len(m["nodes"]);best=0;val=0.
 for mask in range(1,1<<n):
  if MODE=="serial" and mask.bit_count()!=1:continue
  if any(sum(((mask>>i)&1)<<j for j,i in enumerate(ids)) in bad for ids,bad in m["constraints"]):continue
  selected=lambda i:bool(mask&(1<<i))
  if MODE=="graph" and any(selected(i) and selected(j) for i,j,_ in m["pair_bounds"]):continue
  v=sum(g for i,g in enumerate(m["gain"]) if selected(i))
  if MODE=="bound":
   v-=sum(b for i,j,b in m["pair_bounds"] if selected(i) and selected(j))
  elif MODE in ("dug","central"):
   v+=sum(b for i,j,b in pair if selected(i) and selected(j))
   if MODE=="dug":v-=sum(b for i,j,k,b in m["triple_bounds"] if selected(i) and selected(j) and selected(k))
   else:v+=sum(b for i,j,k,b in triple if selected(i) and selected(j) and selected(k))
  if v>val+1e-12:best=mask;val=v
 return {"mask":best,"serial":MODE=="serial"}
m=None
for line in sys.stdin:
 q=json.loads(line);t=q["type"]
 if t=="init":out={"ok":True}
 elif t=="summary":
  m=q
  if MODE=="central" and m["pair_bounds"]:out={"query":"full"}
  elif MODE=="dug" and m["pair_bounds"]:out={"query":"pair"}
  else:out=choose(m,[],[])
 elif t in ("pair","full"):out=choose(m,q["pair"],q.get("triple",[]))
 else:raise ValueError(t)
 print(json.dumps(out),flush=True)
