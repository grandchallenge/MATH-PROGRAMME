"""Exact no-reset decision-valued sensing on the WP43G finite ring.
Known model synthesis; executable policy uses only observed bits and past actions.
"""
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
import decision_identification as model

A=model.ACTIONS
N=model.N
K=model.K
D=128
P={u:tuple(tuple(int(D*p) for p in row) for row in model.P[u]) for u in A}

def initial(weights=(1,1)):
    """Integer mixture of the two equal-normalizer preparations."""
    a,b=weights
    if min(a,b)<0 or a+b==0:raise ValueError("positive preparation mass")
    return tuple(int(a*721*x+b*721*y) for x,y in zip(model.prior(-1),model.prior(1)))

def advance(q,u):
    return tuple(sum(q[i]*P[u][i][j] for i in range(N)) for j in range(N))

def branch(q,z):
    return tuple(x if k==z else 0 for x,k in zip(q,K))

def solve(horizon,price=F(0),budget=None,mode="optional",weights=(1,1)):
    """Fixed terminal horizon; read after action, except terminal reward is free.
    Hard pathwise reading cap, expected additive price. Return exact tree.
    A no-read decision retains the full observed history (no memory cap).
    """
    price=F(price)
    if horizon<1 or price<0 or mode not in ("optional","never","always"):
        raise ValueError("invalid contract")
    if budget is None:budget=horizon-1
    if budget<0:raise ValueError("nonnegative read cap")
    q0=initial(weights)
    @lru_cache(None)
    def rec(q,h,b):
        if not sum(q):return (F(0),0,0,None)
        if h==0:return (F(sum(x*k for x,k in zip(q,K))),sum(x*k for x,k in zip(q,K)),0,None)
        best=None
        for u in A:
            p=advance(q,u)
            if mode!="always" or h==1 or not b:
                j,s,r,tree=rec(p,h-1,b)
                best=max_candidate(best,(j,s,r,(u,False,tree)))
            if h>1 and b and mode!="never":
                rows=[rec(branch(p,z),h-1,b-1) for z in (0,1)]
                cost=sum(p)*D**(h-1)
                s=sum(row[1] for row in rows)
                r=cost+sum(row[2] for row in rows)
                j=sum(row[0] for row in rows)-price*cost
                best=max_candidate(best,(j,s,r,(u,True,rows[0][3],rows[1][3])))
        return best
    j,s,r,tree=rec(q0,horizon,budget)
    scale=sum(q0)*D**horizon
    return dict(value=j/scale,success=F(s,scale),reads=F(r,scale),tree=tree,
                nodes=rec.cache_info().currsize)

def max_candidate(old,new):
    # Deterministic tie-breaking: lower reads, then earlier enumeration.
    return new if old is None or (new[0],-new[2])>(old[0],-old[2]) else old

def evaluate(tree,q,horizon):
    """Independent propagation of prescribed history-only policy."""
    if not sum(q):return 0,0
    if horizon==0:return sum(x*k for x,k in zip(q,K)),0
    u,read,*children=tree
    p=advance(q,u)
    if read:
        rows=[evaluate(children[z],branch(p,z),horizon-1) for z in (0,1)]
        return sum(x[0] for x in rows),sum(p)*D**(horizon-1)+sum(x[1] for x in rows)
    return evaluate(children[0],p,horizon-1)

def initial_error_floor():
    """Equal-prior preparation classification Bayes error even with X0 exposed."""
    return sum(min(x,y) for x,y in zip(model.prior(-1),model.prior(1)))/2

def xor_value(sensors):
    """Independent bits; choose their parity, success reward one."""
    groups={}
    for x in product((0,1),repeat=2):
        key=tuple(x[i] for i in sensors)
        g=groups.setdefault(key,[0,0]);g[x[0]^x[1]]+=1
    return F(sum(max(g) for g in groups.values()),4)
