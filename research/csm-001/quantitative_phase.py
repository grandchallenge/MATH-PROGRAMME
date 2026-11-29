"""Finite algebraic controls for WP28; not an infinite-volume oracle."""
from fractions import Fraction as F
from itertools import product
from math import isqrt, log

def fourier_moments(mu):
    """Finite Fourier measure with rational masses; l1 frequency moments."""
    if not mu:raise ValueError("empty measure")
    return tuple(sum(abs(w)*sum(abs(a) for a in u)**p for u,w in mu.items()) for p in range(4))

def convolution(mu,nu):
    out={}
    for u,w in mu.items():
        for v,z in nu.items():
            if len(u)!=len(v):raise ValueError("frequency dimensions")
            k=tuple(a+b for a,b in zip(u,v))
            out[k]=out.get(k,0)+w*z
    return out

def budget(N,K,H,evidence=1):
    """Polynomial envelope without unknown C_lambda B; rational upward rounding."""
    N,K,H=map(int,(N,K,H));evidence=F(evidence)
    if N<8 or not 1<=K<N/4 or H<0 or not 0<evidence<=1:
        raise ValueError("invalid budget")
    q=isqrt(isqrt(N));s=isqrt(N);m=H+1
    return (F(K*m,q)+m*m*(F(1,s)+F(K*K,N*N))+F(K*m**3,N*s))/evidence

def relative_entropy(p,q):
    if len(p)!=len(q) or sum(p)!=1 or sum(q)!=1 or min(p)<0 or min(q)<=0:
        raise ValueError("invalid distributions")
    return sum(float(a)*log(float(a/b)) for a,b in zip(p,q) if a)

def collision_marginal(p,counts):
    p=list(map(F,p));mass={}
    if len(p)!=len(counts) or min(p)<=0 or sum(p)!=1:raise ValueError("invalid marginal")
    for w,k in zip(p,counts):mass[k]=mass.get(k,0)+w
    z=sum(w*w for w in mass.values())
    return z,[w*mass[k]/z for w,k in zip(p,counts)]

def tilt(p,xs,fields):
    """Positive rational factors for spin +1; finite field tilt."""
    weights=[w*prod_fields(x,fields) for w,x in zip(p,xs)]
    z=sum(weights)
    if z<=0:raise ValueError("invalid weight")
    return [w/z for w in weights]

def prod_fields(x,fields):
    out=F(1)
    for i,f in fields.items():
        f=F(f)
        if f<=0:raise ValueError("nonpositive field")
        out*=f**x[i]
    return out

def observed_plus(p,xs,r,site=0):
    r=F(r)
    if not 0<r<1:raise ValueError("invalid erasure")
    return (1-r)*sum(w*(F(1,3)+F(x[site],3)) for w,x in zip(p,xs))
