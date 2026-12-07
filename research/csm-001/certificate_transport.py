"""Exact context transport of observable reward masses and policy contrasts.
Known physical operator relations; no hidden-state inputs to interval transport.
"""
from fractions import Fraction as F
from itertools import product, combinations
import decision_identification as model
A=model.ACTIONS
N=model.N
ONE=tuple(F(1) for _ in range(N))

def apply(u,v,z=None):
    return tuple(sum(model.P[u][i][j]*v[j] for j in range(N)
                     if z is None or model.K[j]==z) for i in range(N))

def sub(a,b):
    return tuple(x-y for x,y in zip(a,b))

def columns():
    out={}
    for z,u in product((0,1),A):
        v=tuple(map(F,model.K))
        for _ in range(3):v=apply(u,v)
        out[z,u]=apply(-1,v,z)
    return out

class Basis:
    """Echelon rows with exact coefficients in original supplied columns."""
    def __init__(self,vs):
        self.rows={};self.vs=[]
        for v in vs:self.add(v)
    def reduce(self,v):
        c=[F(0)]*len(self.vs)
        for k,(row,coef) in sorted(self.rows.items()):
            a=v[k]
            if a:
                v=sub(v,tuple(a*x for x in row))
                c=[x+a*y for x,y in zip(c,coef)]
        return v,tuple(c)
    def add(self,v):
        r,c=self.reduce(v)
        k=next((i for i,x in enumerate(r) if x),None)
        if k is None:return False
        self.rows={i:(row,coef+(F(0),)) for i,(row,coef) in self.rows.items()}
        self.rows[k]=(tuple(x/r[k] for x in r),tuple(-x/r[k] for x in c)+(1/r[k],))
        self.vs.append(v)
        return True
    def coordinates(self,v):
        r,c=self.reduce(v)
        if any(r):raise ValueError("unresolved predictive relationship")
        return c

def closure(vs):
    b=Basis(vs)
    j=0
    while j<len(b.vs):
        for u in A:b.add(apply(u,b.vs[j]))
        j+=1
    return b

def interval(c,bounds):
    if len(c)!=len(bounds):raise ValueError("missing relationship")
    if any(l>h for l,h in bounds):raise ValueError("invalid interval")
    return (sum(a*(l if a>=0 else h) for a,(l,h) in zip(c,bounds)),
            sum(a*(h if a>=0 else l) for a,(l,h) in zip(c,bounds)))

def expectation(p,v):
    return sum(x*y for x,y in zip(p,v))

def context(p,word):
    for u in word:
        p=tuple(sum(p[i]*model.P[u][i][j] for i in range(N)) for j in range(N))
    return p

def dual_witness(b,v):
    """Signed state mass annihilating source span but not target v."""
    r,_=b.reduce(v)
    j=next((i for i,x in enumerate(r) if x),None)
    if j is None:raise ValueError("already determined")
    # r zero on pivots; row echelon triangular, construct a null vector.
    d=[F(0)]*N;d[j]=1
    for k,(row,_) in sorted(b.rows.items(),reverse=True):
        d[k]=-sum(row[i]*d[i] for i in range(k+1,N))
    assert all(expectation(d,w)==0 for w in b.vs)
    assert expectation(d,v)!=0
    return tuple(d)

def transport_basis():
    c=columns();base=[ONE,*c.values()]
    b=Basis(base);extras=[]
    for w,v in model.rank_basis():
        if b.add(v):extras.append((w,v))
    return b,extras

def gaps(c):
    return {(z,u,v):sub(c[z,u],c[z,v]) for z in (0,1) for u,v in product(A,repeat=2) if u!=v}

def regret_bound(b,bounds,word,policy):
    c=columns();total=F(0)
    for z in (0,1):
        vals=[F(0)]
        for u in A:
            if u==policy[z]:continue
            v=sub(c[z,u],c[z,policy[z]])
            for a in reversed(word):v=apply(a,v)
            vals.append(interval(b.coordinates(v),bounds)[1])
        total+=max(vals)
    return total

def opposing_contexts():
    """Two preparations with identical source tests and opposite transported optima."""
    c=columns();b=Basis([ONE,*c.values()])
    v=apply(-1,sub(c[0,1],c[0,-1]))
    d=dual_witness(b,v)
    mass=sum(max(x,0) for x in d)
    p=tuple(max(x,0)/mass for x in d)
    q=tuple(max(-x,0)/mass for x in d)
    mid=(expectation(p,v)+expectation(q,v))/2
    for j,t in enumerate(v):
        if mid*t>=0:continue
        w=-t/(mid-t)
        pp=tuple(w*x+(1-w)*int(i==j) for i,x in enumerate(p))
        qq=tuple(w*x+(1-w)*int(i==j) for i,x in enumerate(q))
        fp=[expectation(pp,apply(-1,c[0,u])) for u in A]
        fq=[expectation(qq,apply(-1,c[0,u])) for u in A]
        if max(fp[0],fp[2])>fp[1] and max(fq[0],fq[2])>fq[1]:
            return pp,qq,fp,fq
    raise ValueError("no witness")

def contraction64():
    """Exact Dobrushin coefficient of 64 passive common-clock steps."""
    d=128
    p=[[int(d*x) for x in row] for row in model.P[0]]
    for _ in range(6):
        p=[[sum(a*b for a,b in zip(row,col)) for col in zip(*p)] for row in p]
    return F(max(sum(abs(x-y) for x,y in zip(a,b)) for a in p for b in p),2*d**64)

def transport_with_residual(b,v,bounds):
    """Bound expectation using residual range over all probability beliefs."""
    r,c=b.reduce(v)
    lo,hi=interval(c,bounds)
    return lo+min(r),hi+max(r)

def point_bounds(b,p,radius):
    return [(F(1),F(1)) if v==ONE else
            (max(F(0),expectation(p,v)-radius),min(F(1),expectation(p,v)+radius))
            for v in b.vs]

def reset_free_calibration(n=8192,blocks=5,seed=0):
    """Single synthetic physical path, passive washout then six observable probes.
    Evaluator samples 64*blocks passive steps via their exact composed kernel.
    Returned counts omit all hidden configurations; initial state is fixed.
    """
    from random import Random
    from bisect import bisect_right
    from itertools import accumulate
    if n<=0 or blocks<=0:raise ValueError("positive counts and blocks")
    def mul(a,b):
        return [[sum(x*y for x,y in zip(row,col)) for col in zip(*b)] for row in a]
    p=[[int(128*x) for x in row] for row in model.P[0]]
    w=p
    for _ in range(6):w=mul(w,w)
    wash=w
    for _ in range(1,blocks):wash=mul(wash,w)
    rows={u:[list(accumulate(int(128*x) for x in row)) for row in model.P[u]] for u in A}
    wr=[list(accumulate(row)) for row in wash]
    rng=Random(seed);state=0
    def draw(row):
        return bisect_right(row,rng.randrange(row[-1]))
    b,extras=transport_basis()
    counts=[n]+[0]*9
    for _ in range(n):
        for j,u in enumerate(A):
            state=draw(wr[state]);state=draw(rows[-1][state]);z=model.K[state]
            for _ in range(3):state=draw(rows[u][state])
            if model.K[state]:counts[1+3*z+j]+=1
        for j,(word,_) in enumerate(extras,7):
            state=draw(wr[state]);ok=True
            for u,z in word:
                state=draw(rows[u][state]);ok=ok and model.K[state]==z
            counts[j]+=int(ok)
    # log(2*9/.05)=log(360)<6; rational outward sqrt(3/n).
    from math import isqrt
    scale=2**24
    sq=F(3*scale*scale,n)
    r=F(isqrt((sq.numerator+sq.denominator-1)//sq.denominator-1)+1,scale)
    eta=F(1,4)**blocks
    bounds=[(F(1),F(1))]+[(max(F(0),F(k,n)-r-eta),min(F(1),F(k,n)+r+eta)) for k in counts[1:]]
    return counts,bounds,n*(6*64*blocks+12+sum(len(w) for w,_ in extras)),r,eta
