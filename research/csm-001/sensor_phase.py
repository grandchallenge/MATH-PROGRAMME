"""WP40 half-reveal scalar sensor characteristic-function certificate."""
from fractions import Fraction as F
from math import gcd

def spin_covariance(ring):
    """Exact half-filled spin covariance row, sigma=2x-1."""
    N=ring.N
    if N%2 or ring.K!=N//2:raise ValueError("half filling required")
    row=[F(1)]
    for j in range(1,N//2+1):
        row.append(4*F(ring.partition({0:1,j:1}),ring.z)-1)
    return row+row[-2:0:-1]

def exp_upper(x,n=256):
    x=F(x)
    if x<0 or n<1:raise ValueError("invalid exponential")
    return (1+x/n)**(-n)

def log_upper(x):
    """Nonnegative rational upper for log(x), x>=1."""
    x=F(x)
    if x<1:raise ValueError("invalid logarithm")
    y=F(1);n=0
    while y<x:y*=2;n+=1
    return F(7,10)*n

def cdf_budget(N,k,S,sqrt_bounds):
    """Expected conditional CDF sup difference, t=1/2, one real mode.
    S bounds the operator norm of the stationary spin covariance.
    Returns individual upper terms or None if the orbit is too short.
    """
    S=F(S)
    if N<6 or N%2 or not 1<=k<N/4 or S<0:raise ValueError("invalid mode")
    M=N//gcd(N,k)
    if M<16:return None
    lo=F(5,8)/N+sqrt_bounds(S)[1]/(8*N)
    tail=F(4,3)*exp_upper(F(N,22))*log_upper(F(M,16))
    T=sqrt_bounds(2*N)[0]*M/32
    smooth=5/T
    return lo,tail,smooth

def slot_budget(N,k,S,cuts,sqrt_bounds,old_bound):
    """Expected signed-test error for a fixed scalar slot; retain old bound."""
    if cuts<0:raise ValueError("invalid cuts")
    if not cuts:return F(0)
    parts=cdf_budget(N,k,S,sqrt_bounds)
    old=old_bound(N,cuts,F(1,2))
    return old if parts is None else min(old,2*cuts*sum(parts),F(2))

def binary_law(sigma):
    if sigma not in (-1,1):raise ValueError("invalid spin")
    return {z:sum(F(1,2)*F(3+sigma*b,6) for a in (-1,1) for b in (-1,1) if (a+b)//2==z)
            for z in (-1,0,1)}

def reference(N,root,ring_type,sqrt_bounds,old_bound):
    ring=ring_type(N,N//2,F(root)**2)
    C=spin_covariance(ring);S=sum(map(abs,C))
    parts=cdf_budget(N,1,S,sqrt_bounds)
    slot=slot_budget(N,1,S,1,sqrt_bounds,old_bound)
    return S,parts,slot
