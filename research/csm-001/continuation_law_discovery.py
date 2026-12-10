"""Exact goal-independent operator-law acquisition, with priced matched replay."""
from fractions import Fraction as F
from itertools import product
from random import Random
from time import process_time
import decision_identification as physical

D=128
N=physical.N
KEYS=tuple(product(physical.ACTIONS,(-1,0,1)))

def operators():
    out={}
    for u,z in KEYS:
        a=tuple(tuple(int(D*p)*int(z==-1 or physical.K[j]==z)
                      for j,p in enumerate(row)) for row in physical.P[u])
        assert all(D*p==int(D*p) for row in physical.P[u] for p in row)
        out[u,z]=a
    return out

class Meter:
    def __init__(self):self.mul=0;self.bits=0;self.div=0
    def product(self,a,b):
        self.mul+=1
        def width(x):
            if isinstance(x,F):return abs(x.numerator).bit_length()+x.denominator.bit_length()
            return abs(x).bit_length()
        self.bits+=width(a)*width(b)
        return a*b
    def dot(self,a,b):
        return sum(self.product(x,y) for x,y in zip(a,b) if x and y)
    def mm(self,a,b):
        cols=tuple(zip(*b))
        return tuple(tuple(self.dot(row,c) for c in cols) for row in a)
    def mv(self,a,v):return tuple(self.dot(row,v) for row in a)
    def scale(self,a,b):
        self.div+=1
        return a/b

I=tuple(tuple(int(i==j) for j in range(N)) for i in range(N))
def flat(a):return tuple(x for row in a for x in row)

def discover(M,m):
    """Incremental exact elimination of flattened I,M,...; verify identity."""
    powers=[I];basis=[]
    for k in range(1,N+1):
        powers.append(m.mm(powers[-1],M))
        v=list(map(F,flat(powers[-1])))
        coeff=[F(0)]*k+[F(1)]
        if not basis:
            basis.append((0,list(map(F,flat(I))),[F(1)]))
        for p,row,rel in basis:
            if v[p]:
                q=v[p]
                v=[x-m.product(q,y) if y else x for x,y in zip(v,row)]
                for j,y in enumerate(rel):
                    if y:coeff[j]-=m.product(q,y)
        p=next((j for j,x in enumerate(v) if x),None)
        if p is None:
            assert coeff[-1]==1 and all(x.denominator==1 for x in coeff)
            c=tuple(int(x) for x in coeff[:-1])
            for x,vals in zip(flat(powers[-1]),zip(*(flat(p) for p in powers[:-1]))):
                assert x+m.dot(c,vals)==0
            return c,tuple(powers[:-1])
        q=v[p]
        basis.append((p,[m.scale(x,q) if x else F(0) for x in v],
                      [m.scale(x,q) if x else F(0) for x in coeff]))
    raise AssertionError("Cayley-Hamilton bound")

def poly_mul(a,b,c,m):
    k=len(c);v=[0]*(2*k-1)
    for i,x in enumerate(a):
        if x:
            for j,y in enumerate(b):
                if y:v[i+j]+=m.product(x,y)
    for j in range(2*k-2,k-1,-1):
        if v[j]:
            for i,x in enumerate(c):
                if x:v[j-k+i]-=m.product(v[j],x)
    return tuple(v[:k])

class Direct:
    """Shared binary powers and suffix vectors."""
    def __init__(self,ops):
        self.ops=ops;self.m=Meter();self.bin={};self.full={};self.vec={}
    def binary(self,g,k):
        if k==0:return self.ops[g]
        key=g,k
        if key not in self.bin:
            a=self.binary(g,k-1);self.bin[key]=self.m.mm(a,a)
        return self.bin[key]
    def apply(self,g,n,v):
        key=g,n,v
        if key in self.vec:return self.vec[key]
        if n<=4:
            ans=v
            for _ in range(n):ans=self.m.mv(self.ops[g],ans)
        else:
            ans=v
            for k in range(n.bit_length()):
                if n>>k&1:ans=self.m.mv(self.binary(g,k),ans)
        self.vec[key]=ans
        return ans
    def query(self,q):
        blocks,t,i=q;v=TERMINALS[t]
        for g,n in reversed(blocks):v=self.apply(g,n,v)
        return sum(v) if i==-1 else v[i]

class Complete(Direct):
    """Alternative direct cache of each full exponent matrix."""
    def apply(self,g,n,v):
        key=g,n,v
        if key not in self.vec:
            if n<=4:return super().apply(g,n,v)
            if (g,n) not in self.full:
                a=None
                for k in range(n.bit_length()):
                    if n>>k&1:
                        b=self.binary(g,k)
                        a=b if a is None else self.m.mm(a,b)
                self.full[g,n]=a
            self.vec[key]=self.m.mv(self.full[g,n],v)
        return self.vec[key]

class Law(Direct):
    def __init__(self,ops):
        super().__init__(ops)
        self.laws={g:discover(M,self.m) for g,M in ops.items()}
        self.acquire=(self.m.mul,self.m.bits,self.m.div)
        self.polys={}
    def polynomial(self,g,n):
        key=g,n
        if key in self.polys:return self.polys[key]
        c,_=self.laws[g];k=len(c)
        a=(1,)+(0,)*(k-1)
        x=(-c[0],) if k==1 else (0,1)+(0,)*(k-2)
        while n:
            if n&1:a=poly_mul(a,x,c,self.m)
            n>>=1
            if n:x=poly_mul(x,x,c,self.m)
        self.polys[key]=a
        return a
    def apply(self,g,n,v):
        key=g,n,v
        if key in self.vec:return self.vec[key]
        c,p=self.laws[g]
        if n<len(p):ans=self.m.mv(p[n],v)
        elif n<=4:ans=super().apply(g,n,v)
        else:
            if (g,n) not in self.full:
                a=self.polynomial(g,n)
                self.full[g,n]=tuple(tuple(self.m.dot(a,[p[i][j][k] for i in range(len(p))])
                                                 for k in range(N)) for j in range(N))
            ans=self.m.mv(self.full[g,n],v)
        self.vec[key]=ans
        return ans

TERMINALS=(tuple(physical.K),tuple(1-x for x in physical.K),(1,)*N)

def cohort(name,number=256):
    rng=Random(20261210+(name=="long"))
    powers=(1,2,3,4,5,6,7,8) if name=="short" else (17,31,63,127,255,511,1023,2047)
    return tuple((tuple((rng.choice(KEYS),rng.choice(powers)) for _ in range(3)),
                  rng.randrange(3),rng.choice((-1,)+tuple(range(N)))) for _ in range(number))

def experiment(name,number=256):
    ops=operators();outputs=[];results={}
    for cls in (Direct,Complete,Law):
        t=process_time();a=cls(ops);init=process_time()-t
        acquire=getattr(a,"acquire",(0,0,0));res=[];snap=[]
        for j,q in enumerate(cohort(name,number),1):
            res.append(a.query(q))
            if j in (16,64,256,number):
                snap.append((j,a.m.mul,a.m.bits,a.m.div,process_time()-t))
        outputs.append(res)
        results[cls.__name__]=(acquire,init,snap)
        if cls is Law:results["degrees"]={str(g):len(c) for g,(c,p) in a.laws.items()}
    assert outputs[0]==outputs[1]==outputs[2]
    return results

if __name__=="__main__":
    import sys
    print(sys.argv[1],experiment(sys.argv[1]),flush=True)
