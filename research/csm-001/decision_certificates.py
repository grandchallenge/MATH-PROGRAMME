"""Observable subprobability certificates, finite checkpoints, exact ring oracle.
Independent reset calibration; deployment is a four-attempt no-reset policy.
"""
from fractions import Fraction as F
from math import isqrt, factorial
from random import Random
from itertools import product
import purposeful_exploration as ring
A=ring.A
Z=(0,1)

def exact_tests():
    q=ring.initial()
    p=ring.advance(q,-1)
    den=sum(q)*ring.D**4
    out={}
    for z,u in product(Z,A):
        x=ring.branch(p,z)
        for _ in range(3):x=ring.advance(x,u)
        out[z,u]=F(sum(a*k for a,k in zip(x,ring.K)),den)
    return out

def value(q,policy):
    return sum(q[z,policy[z]] for z in Z)

def exact_regret(q,policy):
    return sum(max(q[z,u] for u in A)-q[z,policy[z]] for z in Z)

class Oracle:
    """Generative oracle. Learner only receives category 0, 1 or failure 2."""
    def __init__(self,seed):
        self.rng={u:Random(1009*seed+31*(u+2)) for u in A}
        q=exact_tests()
        self.rows={}
        for u in A:
            p,r=q[0,u],q[1,u]
            from math import lcm
            d=lcm(p.denominator,r.denominator)
            self.rows[u]=(int(d*p),int(d*(p+r)),d)
    def draw(self,u,n):
        a,b,d=self.rows[u];r=self.rng[u];k=l=0
        for _ in range(n):
            x=r.randrange(d)
            if x<a:k+=1
            elif x<b:l+=1
        return k,l

def intervals(k,n,J,delta):
    if not n:return F(0),F(1)
    ratio=F(12*J)/F(delta)
    # Rational upper bound on log(ratio): exp(8) exceeds its Taylor partial sum.
    upper=8 if ratio<=sum(F(8**j,factorial(j)) for j in range(16)) else ((ratio.numerator+ratio.denominator-1)//ratio.denominator).bit_length()
    scale=2**24
    square=F(upper*scale*scale,2*n)
    ceil_square=(square.numerator+square.denominator-1)//square.denominator
    w=F(isqrt(ceil_square-1)+1,scale)
    return max(F(0),F(k,n)-w),min(F(1),F(k,n)+w)

def certificate(bounds,active):
    """Best lower-bound witness; max competing upper minus its lower."""
    u=max(sorted(active),key=lambda a:bounds[a][0])
    gap=max([F(0)]+[bounds[v][1]-bounds[u][0] for v in active if v!=u])
    return u,gap

def synthesize(draw,checkpoints=tuple(512*2**i for i in range(9)),
               tolerances=(F(12,1000),F(18,1000)),delta=F(1,20),retire=True):
    """Only draw callback, no physical state, model probabilities or hidden labels.
    All arm counts at deterministic checkpoints, simultaneous Hoeffding coverage.
    Frozen branch results and strict dominance witnesses are preserved in audit.
    """
    if not checkpoints or sorted(set(checkpoints))!=list(checkpoints) or checkpoints[0]<=0:
        raise ValueError("increasing positive checkpoints")
    if not 0<delta<1 or len(tolerances)!=2 or min(tolerances)<0:raise ValueError("contract")
    n={u:0 for u in A};k={(z,u):0 for z,u in product(Z,A)}
    active={z:set(A) for z in Z};frozen={};audit=[];proof=[]
    for target in checkpoints:
        arms=set(A) if not retire else set().union(*(active[z] for z in Z if z not in frozen))
        if not arms:break
        for u in sorted(arms):
            if target==n[u]:continue
            a,b=draw(u,target-n[u]);k[0,u]+=a;k[1,u]+=b;n[u]=target
        for z in Z:
            if z in frozen:continue
            bounds={u:intervals(k[z,u],n[u],len(checkpoints),delta) for u in active[z]}
            witness=max(sorted(active[z]),key=lambda u:bounds[u][0])
            if retire:
                for u in sorted(active[z]-{witness}):
                    if bounds[u][1]<bounds[witness][0]:
                        audit.append((z,u,witness,n[u],n[witness],bounds[u],bounds[witness]))
                        proof.append(('retire',z,u,witness,((u,k[z,u],n[u]),(witness,k[z,witness],n[witness]))))
                        active[z].remove(u)
            u,gap=certificate(bounds,active[z])
            if gap<=tolerances[z]:
                frozen[z]=(u,gap,target)
                proof.append(('freeze',z,u,gap,tuple((v,k[z,v],n[v]) for v in sorted(active[z]))))
        if len(frozen)==2:break
    choices={};gaps={}
    for z in Z:
        if z in frozen:choices[z],gaps[z],_=frozen[z]
        else:
            bounds={u:intervals(k[z,u],n[u],len(checkpoints),delta) for u in active[z]}
            choices[z],gaps[z]=certificate(bounds,active[z])
    return dict(policy=tuple(choices[z] for z in Z),gaps=tuple(gaps[z] for z in Z),
                certified=len(frozen)==2,counts=n,audit=audit,frozen=frozen,proof=proof)

def run(seed,retire=True,**kwargs):
    oracle=Oracle(seed)
    ans=synthesize(oracle.draw,retire=retire,**kwargs)
    ans["true_regret"]=exact_regret(exact_tests(),ans["policy"])
    return ans


def verify(proof,checkpoints=tuple(512*2**i for i in range(9)),
           tolerances=(F(12,1000),F(18,1000)),delta=F(1,20)):
    """Arithmetic replay, assuming genuine counts from declared experiment.
    Reject unsupported retirements, incomplete branch covers and bad gaps.
    Does not authenticate experimental provenance.
    """
    active={z:set(A) for z in Z};done={};seen={}
    for kind,z,u,v,rows in proof:
        if z not in Z or z in done or u not in active[z]:raise ValueError("invalid branch")
        bounds={}
        for arm,k,n in rows:
            if arm in bounds or arm not in active[z] or n not in checkpoints or not 0<=k<=n:
                raise ValueError("invalid evidence")
            if (z,arm,n) in seen and seen[z,arm,n]!=k:raise ValueError("inconsistent count")
            seen[z,arm,n]=k
            bounds[arm]=intervals(k,n,len(checkpoints),delta)
        if kind=="retire":
            if u==v or set(bounds)!={u,v} or bounds[u][1]>=bounds[v][0]:
                raise ValueError("unsupported dominance")
            active[z].remove(u)
        elif kind=="freeze":
            if set(bounds)!=active[z]:raise ValueError("missing competitor")
            gap=max([F(0)]+[bounds[a][1]-bounds[u][0] for a in active[z] if a!=u])
            if gap!=v or gap>tolerances[z]:raise ValueError("invalid gap")
            done[z]=(u,gap)
        else:raise ValueError("unknown operation")
    if set(done)!=set(Z):raise ValueError("incomplete certificate")
    return tuple(done[z][0] for z in Z),sum(done[z][1] for z in Z)
