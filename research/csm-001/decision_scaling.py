"""Matched observable calibration on arrays of WP43G conservative rings.
One query chooses a cell and field, independently prepares that cell, and
returns a binary terminal success. No latent labels enter either learner.
"""
from fractions import Fraction as F
from math import isqrt
from random import Random
import decision_identification as ring

A=ring.ACTIONS
PROB={(t,u):ring.success(t,u) for t in (-1,1) for u in A}
GAP=PROB[1,-1]-PROB[-1,-1]
# Finite confidence contract: log(6/.05)=log(120)<5.
DELTA=F(1,20)
EPS=F(1,50)
N=32768
SIZES=(16,256,4096,65536)
FRACTIONS=(1,2,3,4,4,5,6,7)

def radius(n,L):
    if n<=0:return F(1)
    scale=2**24
    x=F(L*scale*scale,2*n)
    a=(x.numerator+x.denominator-1)//x.denominator
    return F(isqrt(a-1)+1,scale)

def full_log_bound(d):
    # log(120*d) <= bit_length(120*d), natural log vs base two.
    return (120*d).bit_length()

def population(d,seed):
    if d%8 or not 0<=seed<8:raise ValueError("frozen cohort")
    n=d*FRACTIONS[seed]//8
    theta=[1]*n+[-1]*(d-n)
    Random(9001+seed).shuffle(theta)
    return theta

class Oracle:
    def __init__(self,theta,seed):
        self.theta=tuple(theta);self.rng=Random(seed);self.calls=0
        self.p={k:(v.numerator,v.denominator) for k,v in PROB.items()}
    def draw(self,i,u):
        a,b=self.p[self.theta[i],u];self.calls+=1
        return int(self.rng.randrange(b)<a)

class PooledLearner:
    """Six counters; independent of the number of addressable cells."""
    def __init__(self):
        self.successes={u:0 for u in A}
        self.samples={u:0 for u in A}
    def update(self,u,y):
        if u not in A or y not in (0,1):raise ValueError("invalid outcome")
        self.successes[u]+=y;self.samples[u]+=1
    def certificate(self):
        n=min(self.samples.values())
        if not n:raise ValueError("missing arm")
        means={u:F(self.successes[u],self.samples[u]) for u in A}
        p=max(A,key=lambda u:means[u])
        r=radius(n,5)
        bound=max([F(0)]+[means[u]-means[p]+2*r for u in A if u!=p])
        return p,bound,means

def collect(d,draw,seed,n=N,balanced=False):
    """Identical budget per action. Balanced design weights cells equally.
    Return cell counts for table comparator and pooled sufficient statistics.
    """
    rng=Random(seed); rows={u:([0]*d,[0]*d) for u in A}; pooled=PooledLearner()
    for u in A:
        k,m=rows[u]
        for j in range(n):
            i=j%d if balanced else rng.randrange(d)
            y=draw(i,u);k[i]+=y;m[i]+=1;pooled.update(u,y)
    return rows,pooled

def direct(d,rows,n=N):
    """Uniform random-index experiment: aggregate Bernoulli estimates."""
    means={u:F(sum(k),n) for u,(k,m) in rows.items()}
    p=max(A,key=lambda u:means[u])
    r=radius(n,5)
    bound=max([F(0)]+[means[u]-means[p]+2*r for u in A if u!=p])
    return p,bound,means

def table(d,rows,n=N):
    """Tabular plug-in estimates and simultaneous uniform confidence radius.
    Unvisited cells use pooled means for prediction, never for certification.
    """
    pooled={u:F(sum(k),sum(m)) for u,(k,m) in rows.items()}
    estimates={u:tuple(F(a,b) if b else pooled[u] for a,b in zip(k,m))
               for u,(k,m) in rows.items()}
    means={u:sum(v,F(0))/d for u,v in estimates.items()}
    p=max(A,key=lambda u:means[u])
    # All cells need observations for this uniform certificate.
    # With random indices, condition on the index schedule, independent of outcomes.
    L=full_log_bound(d)
    min_n=min(b for k,m in rows.values() for b in m)
    r=min(F(1),radius(min_n,L))
    # A table-derived decision certificate (not the sharper pooled certificate).
    bound=max([F(0)]+[means[u]-means[p]+2*r for u in A if u!=p])
    return p,bound,r,estimates

def truth(theta):
    d=len(theta);n=theta.count(1)
    return {u:(n*PROB[1,u]+(d-n)*PROB[-1,u])/d for u in A}

def experiment(d,seed,n=N):
    theta=population(d,seed)
    o=Oracle(theta,7117+seed);rows,pooled=collect(d,o.draw,12011+seed,n)
    p,b,means=pooled.certificate()
    assert (p,b,means)==direct(d,rows,n)
    q,g,r,est=table(d,rows,n)
    v=truth(theta);best=max(v.values())
    err=max(abs(x-PROB[t,u]) for u,row in est.items() for x,t in zip(row,theta))
    return dict(d=d,seed=seed,trials=o.calls,policy=p,regret=best-v[p],
                certificate=b,table_policy=q,table_regret=best-v[q],
                table_bound=g,table_radius=r,table_error=err,
                unvisited=sum(b==0 for k,m in rows.values() for b in m),
                truth=v)

def diluted_probability(theta,u,alpha):
    """Mixture of the base preparation with the equal mirror mixture."""
    alpha=F(alpha)
    if not 0<alpha<=1:raise ValueError("dilution in (0,1]")
    mid=(PROB[1,u]+PROB[-1,u])/2
    return mid+alpha*(PROB[theta,u]-mid)

def information_cap(alpha=F(1)):
    """Per-query information upper bound in nats, even for adaptive choices."""
    midpoint=(PROB[1,-1]+PROB[-1,-1])/2
    return (F(alpha)*GAP/2)**2/(midpoint*(1-midpoint))

def full_lower_bound(d,delta=DELTA):
    """Rigorous integer lower bound for full prediction, using ln2 > 56/81."""
    t=max(F(0),((1-delta)*d-1)*F(56,81)/information_cap())
    return (t.numerator+t.denominator-1)//t.denominator

def full_storage_lower_bound(d,delta=DELTA):
    t=max(F(0),(1-delta)*d-1)
    return (t.numerator+t.denominator-1)//t.denominator

if __name__=="__main__":
    print("probabilities",PROB,"gap",GAP)
    for d in SIZES:
        rows=[experiment(d,s) for s in range(8)]
        print(d,"queries",rows[0]["trials"],"lower",full_lower_bound(d),
              "decision",sum(x["certificate"]<=EPS for x in rows),
              "optimal",sum(x["regret"]==0 for x in rows),
              "maxregret",float(max(x["regret"] for x in rows)),
              "table-opt",sum(x["table_regret"]==0 for x in rows),
              "table-cert",sum(x["table_bound"]<=EPS for x in rows),
              "full-cert",sum(x["table_radius"]<=EPS for x in rows),
              "full-actual",sum(x["table_error"]<=EPS for x in rows),
              "mean-maxerror",float(sum(x["table_error"] for x in rows)/8),
              "mean-unvisited",sum(x["unvisited"] for x in rows)/8)
