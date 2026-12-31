"""Exact decision-specific context transport; uses admitted WP43J-B ring."""
from fractions import Fraction as F
from itertools import product
from functools import lru_cache
import certificate_recurrent_acquisition as c
from controlled_feedback_transport import coordinate, STATES

A,Z,N,D,P,K=c.A,c.Z,c.N,c.D,c.P,c.K
POL=tuple(product(A,repeat=2))
Y=tuple(map(coordinate,STATES))

def mv(M,v):
    return tuple(sum(a*b for a,b in zip(row,v)) for row in M)

def diff(v,w):
    return tuple(a-b for a,b in zip(v,w))

@lru_cache(None)
def columns():
    out={}
    for u in A:
        v=K
        for _ in range(3):v=mv(P[u],v)
        for z in Z:out[z,u]=mv(P[-1],tuple(a*int(k==z) for a,k in zip(v,K)))
    return out

@lru_cache(None)
def values():
    q=columns()
    return {p:tuple(a+b for a,b in zip(q[0,p[0]],q[1,p[1]])) for p in POL}

def mean(v):
    return F(sum(v),N*D**4)

@lru_cache(None)
def drifts(w):
    M=c.power(w); den=D**(w+4)
    return {p:tuple(F(x,den)-mean(v) for x in mv(M,v)) for p,v in values().items()}

@lru_cache(None)
def pairwise(w):
    d=drifts(w)
    return max(max(d[q][i] for q in POL)-min(d[q][i] for q in POL) for i in range(N))

def anchored(w,p):
    d=drifts(w)
    return max(max(diff(d[q],d[p])) for q in POL)

def oracle_regret(w,p):
    d=drifts(w)
    return max(mean(values()[q])-mean(values()[p])+max(diff(d[q],d[p])) for q in POL)

def source(seed,w=256,n=8192):
    s=c.Stream(seed,w)
    counts={u:s.draw(u,n) for u in A}
    return from_counts(counts,n,w)

def from_counts(counts,n,w,local=False):
    """Reference bounds from identical observable counts. Optional test-specific bias."""
    r=c.radius(n); beta=c.mixing(w)
    L={};U={}
    for k,v in columns().items():
        z,u=k; m=F(counts[u][z],n)
        if local:
            drift=tuple(F(x,D**(w+4))-mean(v) for x in mv(c.power(w),v))
            lo,hi=min(drift),max(drift)
        else:lo,hi=-beta,beta
        L[k]=max(F(0),m-r-hi);U[k]=min(F(1),m+r-lo)
    p=tuple(max(A,key=lambda u:L[z,u]) for z in Z)
    upper={q:sum(U[z,q[z]]-L[z,p[z]] for z in Z if q[z]!=p[z]) for q in POL}
    return p,upper

def bounds(w,p,upper):
    e=max(upper.values()); d=drifts(w)
    return dict(global_TV=e+2*c.mixing(w),pairwise_contrast=e+pairwise(w),
                anchored_contrast=e+anchored(w,p),
                competitor_specific=max(upper[q]+max(diff(d[q],d[p])) for q in POL))

def thresholds(p,upper,tol=F(1,25),cap=256):
    out={}
    for w in range(cap+1):
        for k,v in bounds(w,p,upper).items():
            if k not in out and v<=tol:out[k]=w
        if len(out)==4:break
    return out

def spectral_witness():
    """Exact slow-mode overlap and PSD check on the centered subspace."""
    assert mv(P[0],Y)==tuple(124*y for y in Y)
    Q=[[124*int(i==j)-P[0][i][j] for j in range(N)] for i in range(N)]
    B=[[F(Q[i][j]-Q[i][-1]-Q[-1][j]+Q[-1][-1]) for j in range(N-1)] for i in range(N-1)]
    # Congruence elimination; zero pivots must have zero remaining row.
    for i in range(N-1):
        p=B[i][i]
        if p<0:return False,0
        if p==0:
            if any(B[i][j] for j in range(i+1,N-1)):return False,0
            continue
        for j in range(i+1,N-1):
            for k in range(i+1,N-1):B[j][k]-=B[j][i]*B[i][k]/p
    v=diff(values()[(-1,0)],values()[(1,0)])
    return True,F(sum(y*x for y,x in zip(Y,v)),D**4)

if __name__=="__main__":
    for w in (32,64,80,96,112,128,160,256):
        print(w,float(2*c.mixing(w)),float(pairwise(w)),float(anchored(w,(1,0))),float(oracle_regret(w,(1,0))))
    print("spectral",spectral_witness())
    for seed in range(8):
        p,u=source(seed)
        print(seed,p,float(max(u.values())),thresholds(p,u))
    for w in (64,128,160,192,256):
        counts=[0,0]; maxima=[F(0),F(0)]
        for seed in range(8):
            s=c.Stream(seed,w); obs={a:s.draw(a,8192) for a in A}
            for j,local in enumerate((False,True)):
                p,u=from_counts(obs,8192,w,local)
                bound=bounds(w,p,u)["competitor_specific" if local else "global_TV"]
                counts[j]+=bound<=F(1,25);maxima[j]=max(maxima[j],bound)
        print("acquisition",w,counts,[float(x) for x in maxima],24576*(w+4))
