"""No-reset recurrent acquisition with exact context transport bounds.

Known physical mixing/symmetry contracts, unknown observable reward masses.
Only standard library; block sampling is exact marginalization of waiting.
"""
from fractions import Fraction as F
from itertools import product, accumulate
from functools import lru_cache
from bisect import bisect_right
from random import Random
from math import isqrt
import purposeful_exploration as r
import decision_identification as model

A=r.A
Z=(0,1)
N=r.N
D=r.D
P=r.P
K=r.K

def multiply(a,b):
    return tuple(tuple(sum(x*y for x,y in zip(row,col)) for col in zip(*b)) for row in a)

@lru_cache(None)
def power(w):
    if not isinstance(w,int) or w<0:raise ValueError("nonnegative integer wait")
    if w==0:return tuple(tuple(int(i==j) for j in range(N)) for i in range(N))
    if w==1:return P[0]
    a=power(w//2)
    b=multiply(a,a)
    return multiply(b,P[0]) if w%2 else b

@lru_cache(None)
def mixing(w):
    d=D**w
    return max(F(sum(abs(N*x-d) for x in row),2*N*d) for row in power(w))

def exact_tests(prefix=-1):
    q=(1,)*N
    p=r.advance(q,prefix)
    out={}
    for z,u in product(Z,A):
        x=r.branch(p,z)
        for _ in range(3):x=r.advance(x,u)
        out[z,u]=F(sum(a*k for a,k in zip(x,K)),N*D**4)
    return out

def cumulative(p):
    return tuple(tuple(accumulate(row)) for row in p)

class Stream:
    """One persistent latent state; learner receives only success categories."""
    def __init__(self,seed,w):
        self.rng=Random(seed)
        self.state=self.rng.randrange(N)
        self.wait=cumulative(power(w))
        self.move={u:cumulative(P[u]) for u in A}
        self.w=w
        self.trials=0
    def transition(self,rows):
        row=rows[self.state]
        self.state=bisect_right(row,self.rng.randrange(row[-1]))
    def draw(self,u,n):
        k=[0,0]
        for _ in range(n):
            self.transition(self.wait)
            self.transition(self.move[-1])
            z=K[self.state]
            for _ in range(3):self.transition(self.move[u])
            if K[self.state]:k[z]+=1
            self.trials+=1
        return tuple(k)

def radius(n):
    # log(12/.05)=log(240)<6, using finite exponential series.
    scale=2**24
    x=F(3*scale*scale,n)
    a=(x.numerator+x.denominator-1)//x.denominator
    return F(isqrt(a-1)+1,scale)

def certify(counts,n,bias):
    """Fixed deterministic sample count per arm, simultaneous 95% coverage."""
    if set(counts)!=set(A) or n<=0 or not 0<=bias<=1:raise ValueError("invalid contract")
    if any(len(v)!=2 or min(v)<0 or sum(v)>n for v in counts.values()):
        raise ValueError("invalid counts")
    width=radius(n)+bias
    # All candidate policies share the first intervention. Each branch independent.
    bounds={(z,u):(max(F(0),F(counts[u][z],n)-width),
                   min(F(1),F(counts[u][z],n)+width)) for z,u in product(Z,A)}
    policy=tuple(max(A,key=lambda u:bounds[z,u][0]) for z in Z)
    gap=sum(max([F(0)]+[bounds[z,v][1]-bounds[z,u][0] for v in A if v!=u])
            for z,u in enumerate(policy))
    return policy,gap

def transport(policy,gap,shift=F(0),reflect=False):
    if shift<0 or shift>1 or gap<0:raise ValueError("invalid transport")
    return tuple(-u if reflect else u for u in policy),min(F(1),gap+2*shift)

def regret(q,p):
    return sum(max(q[z,u] for u in A)-q[z,p[z]] for z in Z)

def trial(seed,w=256,n=8192):
    stream=Stream(seed,w)
    counts={u:stream.draw(u,n) for u in A}
    p,g=certify(counts,n,mixing(w))
    pp,gg=transport(p,g,reflect=True)
    return dict(counts=counts,policy=p,gap=g,mirror=pp,mirror_gap=gg,
                regret=regret(exact_tests(),p),mirror_regret=regret(exact_tests(1),pp),
                attempts=stream.trials*(w+4))
