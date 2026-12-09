"""Observable local response learning for a connected, two-layer exclusion ring."""
from fractions import Fraction as F
from itertools import product
from random import Random
from math import isqrt

PAT=tuple(product((0,1),repeat=3))
DEN=4096
def idx(a,c,b):return 4*a+2*c+b
def sign(k,m):return -1 if (k&m).bit_count()%2 else 1

class World:
    """Hidden preparation and bond rates. One particle per initial even pair."""
    def __init__(self,d,seed):
        if d<4 or d%2:raise ValueError("even d>=4")
        self.d=d; self.m=d//2; r=Random(seed)
        self.q=[r.choice((2,4,12,14)) for _ in range(self.m)]
        def rate():
            if r.randrange(4)==0:
                v=r.choice((3,8,13));return (v,v)
            v=(r.choice((1,3,5)),r.choice((11,13,15)))
            return v if r.randrange(2) else v[::-1]
        self.e=[rate() for _ in range(self.m)]
        self.o=[rate() for _ in range(self.m)]
        self.table=self.exact()
    def exact(self):
        out=[]
        for j in range(self.m):
            h=(j+1)%self.m
            right=[];left=[]
            for a,c,b in PAT:
                # Pre-second-layer right j and left j+1 probabilities /256.
                x=(16-self.q[j])*(16-self.e[j][a])+self.q[j]*self.e[j][a]
                y=self.q[h]*(16-self.e[h][c])+(16-self.q[h])*self.e[h][c]
                p=self.o[j][b]
                right.append((16-p)*x+p*y);left.append(p*x+(16-p)*y)
            out.append((tuple(right),tuple(left)))
        return tuple(out)
    def sample(self,j,side,k,r):
        return int(r.randrange(DEN)<self.table[j][side][k])
    def run(self,a,b,r):
        """Full physical realization, exact particle conservation."""
        x=[]
        for q in self.q:
            y=int(r.randrange(16)<q);x.extend((y,1-y))
        for j,u in enumerate(a):
            if r.randrange(16)<self.e[j][u]:x[2*j],x[2*j+1]=x[2*j+1],x[2*j]
        for j,u in enumerate(b):
            h=(2*j+2)%self.d;i=2*j+1
            if r.randrange(16)<self.o[j][u]:x[i],x[h]=x[h],x[i]
        return x

def collect(m,draw,n,seed):
    """Target one local output per scalar query; full action word can be padded."""
    r=Random(seed)
    return tuple(tuple(tuple(sum(draw(j,s,k,r) for _ in range(n)) for k in range(8))
                       for s in range(2)) for j in range(m))

def walsh(row):
    return tuple(sum(v*sign(k,l) for k,v in enumerate(row)) for l in range(8))

def reconstruct(c):
    return tuple(sum(v*sign(k,l) for l,v in enumerate(c)) for k in range(8))

def compress(rows,n,allow=F(1,50)):
    """Discover retained terms from counts, not known hidden bond rates.
    All returned tables have denominator 8*n; exact residual audited.
    """
    tables=[];additive=[];sparse=[];retained=0;interactions=0;err=0
    for pair in rows:
        out=[];add=[];encoded=[]
        for row in pair:
            c=list(walsh(row)); orig=tuple(8*v for v in row)
            add.append(reconstruct([v if k.bit_count()<=1 else 0 for k,v in enumerate(c)]))
            for l in sorted(range(1,8),key=lambda l:abs(c[l])):
                v=c[l];c[l]=0
                if max(abs(x-y) for x,y in zip(reconstruct(c),orig))>allow*8*n:c[l]=v
            fit=reconstruct(c)
            err=max(err,max(abs(x-y) for x,y in zip(fit,orig)))
            retained+=sum(v!=0 for v in c)
            interactions+=sum(v!=0 and k.bit_count()>1 for k,v in enumerate(c))
            out.append(fit)
            encoded.append(tuple((l,v) for l,v in enumerate(c) if v))
        tables.append(tuple(out));additive.append(tuple(add));sparse.append(tuple(encoded))
    return tuple(tables),tuple(additive),retained,interactions,F(err,8*n),tuple(sparse)

def materialize(sparse):
    return tuple(tuple(tuple(sum(v*sign(k,l) for l,v in terms) for k in range(8))
                       for terms in pair) for pair in sparse)

def score(table,w,a,b):
    m=len(a)
    return sum(w[2*j+1]*table[j][0][idx(a[j],a[(j+1)%m],b[j])]
              +w[(2*j+2)%(2*m)]*table[j][1][idx(a[j],a[(j+1)%m],b[j])]
              for j in range(m))

def optimize(table,w):
    """Exact cycle DP. Local b_j optimized for each adjacent pair a_j,a_{j+1}."""
    m=len(table);edges=[]
    for j,pair in enumerate(table):
        e={}
        for a,c in product((0,1),repeat=2):
            e[a,c]=max((w[2*j+1]*pair[0][idx(a,c,b)]+w[(2*j+2)%(2*m)]*pair[1][idx(a,c,b)],b)
                       for b in (0,1))
        edges.append(e)
    best=None
    for start in (0,1):
        dp={start:0};back=[]
        for j in range(m-1):
            choices={c:max((v+edges[j][a,c][0],a) for a,v in dp.items()) for c in (0,1)}
            back.append({c:v[1] for c,v in choices.items()})
            dp={c:v[0] for c,v in choices.items()}
        v,last=max((v+edges[-1][a,start][0],a) for a,v in dp.items())
        a=[last]
        for layer in reversed(back):a.append(layer[a[-1]])
        a=tuple(reversed(a))
        b=tuple(edges[j][a[j],a[(j+1)%m]][1] for j in range(m))
        cand=(v,a,b)
        if best is None or cand>best:best=cand
    return best

def radius(d,n):
    # log(16*d/.05)=log(320*d), bounded by bit_length (natural log).
    # For d<=256, exp(12)>81920 (verified in tests).
    L=12 if d<=256 else (320*d).bit_length()
    S=2**24;x=F(L*S*S,2*n);q=(x.numerator+x.denominator-1)//x.denominator
    return F(isqrt(q-1)+1,S)

def contexts(d,seed):
    r=Random(seed)
    # New weight vectors after calibration, incl single-site and sign reversals.
    out=[tuple(r.choice((-1,1)) for _ in range(d)) for _ in range(24)]
    for _ in range(8):
        w=[0]*d;w[r.randrange(d)]=r.choice((-1,1));out.append(tuple(w))
    for _ in range(8):
        w=[0]*d
        for i in r.sample(range(d),min(8,d)):w[i]=r.choice((-1,1))
        out.append(tuple(w))
    return out

def trial(d,seed,n=2048):
    world=World(d,1409+seed)
    rows=collect(world.m,world.sample,n,9011+seed)
    table,add,k,h,e,sparse=compress(rows,n)
    assert materialize(sparse)==table
    table=materialize(sparse)
    full=tuple(tuple(tuple(8*v for v in row) for row in p) for p in rows)
    cert=2*(radius(d,n)+e)
    reg=[];ar=[];fr=[]
    for w in contexts(d,17041+seed):
        best,_,_=optimize(world.table,w);norm=DEN*sum(map(abs,w))
        for t,ls in ((table,reg),(add,ar),(full,fr)):
            _,a,b=optimize(t,w);ls.append(F(best-score(world.table,w,a,b),norm))
    return dict(d=d,seed=seed,queries=8*d*n,terms=k,interactions=h,
                residual=e,cert=cert,regret=reg,additive=ar,full=fr)

if __name__=="__main__":
    for d in (16,64,256):
        results=[trial(d,s) for s in range(3)]
        for v in results:
            print(d,v['seed'],v['queries'],v['terms'],v['interactions'],float(v['cert']),
                  *[(float(sum(v[k])/len(v[k])),float(max(v[k]))) for k in ('regret','additive','full')])
