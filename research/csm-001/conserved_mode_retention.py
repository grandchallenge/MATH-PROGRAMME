"""WP53: finite-energy variance, conserved-mode Rayleigh bounds and exact 4x4 oracle."""
from fractions import Fraction as F
from collections import defaultdict
from math import isqrt

def variance_floor(n,aligned):
    """For weights with zero mean on each checkerboard class, unit cell norm."""
    A=F(aligned)
    if type(n) is not int or n<4 or n%2 or A<1:raise ValueError("invalid torus/temperature")
    m=n*n;C=A**8
    return F(m,m-1)*F(m,2*m-1)/(1+C)**2

def exp_lower(x,steps=64):
    """Certified lower exp(-x) via (1-x/steps)^steps, or zero."""
    x=F(x)
    if x<0 or type(steps) is not int or steps<1:raise ValueError("invalid exponential bound")
    return max(F(0),1-x/steps)**steps

def persistence(n,aligned,K2,tau,steps=64):
    """K2=max squared Euclidean wave number, tau=physical time/n^2.
    Return variance lower and correlation lower. Zero numerical lower from a
    coarse exponential grid does not invalidate the strictly positive theorem.
    """
    tau=F(tau)
    if type(K2) is not int or K2<1 or tau<0:raise ValueError("invalid scale")
    v=variance_floor(n,aligned)
    x=2*F(22,7)**2*K2*tau/v
    return v,exp_lower(x,steps)

def finite_oracle(aligned):
    """Exact 4x4 one-layer enumeration; no full 32-site sector enumeration.
    Weights cos(2*pi*x/4), normalized density by sqrt(8).
    Return stationary variance and Dirichlet energy of normalized cell mode.
    """
    if type(aligned) is not int or aligned<1:raise ValueError("integer aligned weight")
    n=4;m=16;A=aligned
    edges=[(i,4*(i//4)+(i+1)%4) for i in range(m)]
    edges += [(i,(i+4)%m) for i in range(m)]
    neighbors=[[] for _ in range(m)]
    for i,j in edges:neighbors[i].append(j);neighbors[j].append(i)
    b=[(1,0,-1,0)[i%4] for i in range(m)]
    counts=[0]*(m+1);moment=[0]*(m+1)
    rates=defaultdict(int)
    for x in range(1<<m):
        k=x.bit_count()
        bits=[(x>>i)&1 for i in range(m)]
        a=sum(bits[i]==bits[j] for i,j in edges)
        w=A**a;counts[k]+=w
        y=sum(b[i]*bits[i] for i in range(m));moment[k]+=w*y*y
        for i,j in edges:
            d=(b[i]-b[j])**2
            if not d or bits[i]==bits[j]:continue
            change=sum(1-2*int(bits[i]==bits[l]) for l in neighbors[i] if l!=j)
            change+=sum(1-2*int(bits[j]==bits[l]) for l in neighbors[j] if l!=i)
            rates[k,change]+=w*d
    Z=sum(c*c for c in counts)
    # Physical cell density equals upper transformed bit minus lower transformed bit.
    # Given count, independent equal one-layer laws; conditional means vanish.
    variance=F(2*sum(c*v for c,v in zip(counts,moment)),8*Z)
    # Two layers cancel the 1/2 in the Dirichlet jump formula.
    energy=sum(F(counts[k]*v,8*Z)*F(A)**da/(1+F(A)**da)
               for (k,da),v in rates.items())
    return variance,energy

def finite_retention(v,e,tau,n=4,steps=256):
    v,e,tau=map(F,(v,e,tau))
    if v<=0 or e<0 or tau<0:raise ValueError("invalid Rayleigh data")
    rho=exp_lower(n*n*tau*e/v,steps)
    return rho,rho*rho

def dimension_loss(d,r,rho,noise_variance=0):
    """Whitened linear rank-r prediction; noise lower applies to full readout."""
    rho,noise_variance=F(rho),F(noise_variance)
    if type(d) is not int or type(r) is not int or not 0<=r<=d or not 0<=rho<=1 or noise_variance<0:
        raise ValueError("invalid rank/noise")
    return (d-r)*rho*rho,d*rho*rho/(1+noise_variance)
