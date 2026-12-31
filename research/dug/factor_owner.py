"""Trusted local factor service; no whole-system state received."""
import itertools,json,math,sys
def lc(x):
 return abs(x)+math.log1p(math.exp(-2*abs(x)))-math.log(2)
def setup(q):
 global gains,terms,views,cache,calls,n
 n=q["n"];gains=[-(r*d+.5*d*d) for r,d in q["unary"]]
 views=q["factors"];cache={};calls=0;terms={}
 for fi,(ids,ds,z,w) in enumerate(views):
  for i in range(len(ids)):gains[ids[i]]+=value(fi,1<<i)
  for size in (2,3):
   for combo in itertools.combinations(range(len(ids)),size):
    mask=sum(1<<i for i in combo);key=sum(1<<ids[i] for i in combo)
    bound=w*math.prod(abs(ds[i]) for i in combo)*(1 if size==2 else 4/(3*math.sqrt(3)))
    terms.setdefault(key,[]).append((fi,mask,bound))
 return {"gain":gains,"terms":[[k,sum(b for _,_,b in v)] for k,v in sorted(terms.items())],"evals":calls}
def value(fi,mask):
 global calls
 if not mask:return 0.
 k=(fi,mask)
 if k not in cache:
  ids,ds,z,w=views[fi];cache[k]=w*(lc(z)-lc(z+sum(d for i,d in enumerate(ds) if mask>>i&1)));calls+=1
 return cache[k]
def term(k):
 v=0.
 for fi,mask,b in terms[k]:
  q=mask;s=0.
  while q:
   s+=(-1 if (mask.bit_count()-q.bit_count())%2 else 1)*value(fi,q);q=(q-1)&mask
  assert abs(s)<=b+1e-10
  v+=s
 return v
def group(mask):
 v=sum(g for i,g in enumerate(gains) if mask>>i&1)
 for fi,(ids,ds,z,w) in enumerate(views):
  q=sum(1<<i for i,j in enumerate(ids) if mask>>j&1)
  if q.bit_count()>1:v+=value(fi,q)-sum(value(fi,1<<i) for i in range(len(ids)) if q>>i&1)
 return v
for line in sys.stdin:
 q=json.loads(line);t=q["type"]
 if t=="init":r={"ok":True}
 elif t=="setup":r=setup(q)
 elif t=="terms":
  old=calls;r={"terms":[[k,term(k)] for k in q["keys"]],"evals":calls-old}
 elif t=="groups":
  old=calls;r={"groups":[[k,group(k)] for k in q["masks"]],"evals":calls-old}
 else:raise ValueError(t)
 print(json.dumps(r),flush=True)
