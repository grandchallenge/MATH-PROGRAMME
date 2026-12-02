"""Exact finite checks for scale-resolved inverse energy and noisy readouts."""
from fractions import Fraction as F
from math import isqrt

def sqrt_up(x,scale=10**12):
    x=F(x)
    if x<0:raise ValueError("negative energy")
    k=isqrt(x.numerator*scale**2//x.denominator)
    if k*k*x.denominator<x.numerator*scale**2:k+=1
    return F(k,scale)

def scale_lengths(N):
    if N<6 or N%2:raise ValueError("even ring of length at least six")
    out=[3]
    while 2*out[-1]+1<=N//2:out.append(2*out[-1]+1)
    return out

def block(N,i,l):
    if l==N:return set(range(N))
    if l<3 or l>N or l%2==0:raise ValueError("invalid block")
    return {(i+j)%N for j in range(-(l//2),l//2+1)}

def labels(xs,B):
    return [tuple(x[i] for i in range(len(x)) if i not in B) for x in xs]

def hierarchy(xs,G,pi,coeff,deriv,lengths,oracle):
    """Small full-sector oracle; block energies computed at one center by symmetry.

    Assumes homogeneous ring and invariant pi; lengths are strictly nested,
    ending with full ring. Returns exact telescoping sums and upper bounds.
    """
    N=len(coeff)
    if lengths[-1]!=N or lengths[0]!=3 or any(a>=b for a,b in zip(lengths,lengths[1:])):
        raise ValueError("invalid hierarchy")
    def w(x,i):
        return F(int(x[(i-1)%N]+x[i]+x[(i+1)%N]>=2))-F(1,2)-deriv*(x[i]-F(1,2))
    v=[[w(x,i) for x in xs] for i in range(N)]
    initial=[sum(a*z for a,z in zip(coeff,vals)) for vals in zip(*v)]
    levels=[];bounds=[];total=F(0)
    for l in lengths:
        nxt=[oracle.conditional(v[i],labels(xs,block(N,i,l)),pi) for i in range(N)]
        diff=[[a-b for a,b in zip(u,z)] for u,z in zip(v,nxt)]
        agg=[sum(a*z for a,z in zip(coeff,vals)) for vals in zip(*diff)]
        B=block(N,0,l);local=oracle.restricted_generator(G,xs,B)
        _,energy=oracle.poisson(local,diff[0],pi,labels(xs,B))
        _,actual=oracle.poisson(G,agg,pi)
        overlap=l-1 if l<N else N
        bound=overlap*sum(a*a for a in coeff)*energy
        if actual>bound:raise ArithmeticError("overlap certificate failed")
        bounds.append(bound);levels.append(agg);total+=sqrt_up(bound)
        v=nxt
    if any(z for row in v for z in row):raise ArithmeticError("noncentered source")
    if initial!=[sum(z) for z in zip(*levels)]:raise ArithmeticError("telescoping failed")
    return bounds,total*total,initial

def readout_moments(x,t):
    t=F(t)
    if x not in (0,1) or not 0<t<=1:raise ValueError("invalid reading")
    p={-1:t*F(2-x,3),0:1-t,1:t*F(1+x,3)}
    mean=sum(z*w for z,w in p.items())
    return mean,sum(w*(z-mean)**2 for z,w in p.items()),sum(w*abs(z-mean)**3 for z,w in p.items())

def noise_cf_bound(weights,t,N):
    """Bound for a scalar noise combination at one occasion.

    weights are unnormalized coefficients; use exact upper sqrt via N.
    Gaussian-factor comparison: third moment <= 8, fourth correction <= v^2/8.
    """
    t=F(t);weights=list(map(F,weights))
    if len(weights)!=N or N<1 or not 0<t<=1:raise ValueError("invalid weights")
    v=t-t*t/9
    # 1/sqrt N <= sqrt_up(1/N)
    return min(F(2),F(4,3)*sum(abs(w)**3 for w in weights)*sqrt_up(F(1,N))/N
               +v*v*sum(w**4 for w in weights)/(8*N*N))
