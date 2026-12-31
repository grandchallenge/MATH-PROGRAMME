"""WP42 same-frequency sine/cosine shared sensor: compact Fourier smoothing."""
from fractions import Fraction as F
from math import gcd

def contract(N,k,t,S):
    t,S=F(t),F(S)
    if N<6 or N%2 or not 1<=k<N/4 or not 0<t<=1 or S<0:
        raise ValueError("invalid stationary quadrature contract")
    return N//gcd(N,k),t,S,t-t*t/9

def constants(N,k,t,S):
    M,t,S,v=contract(N,k,t,S)
    if M<32:return None
    if t==F(1,2):
        # a is the squared-CF damping constant, A2,B2 squared envelope coefficients.
        return F(2,5),F(9,160)**2,F(5,2*63**2),F(N,13),F(N*M*M,9)
    return 2*v/3,(3*v/4)**2,F(5,72),v*N/24,F(N*M*M,36)

def scalar_parts(N,k,t,S,sqrt_bounds,phase):
    M,t,S,v=contract(N,k,t,S)
    c=constants(N,k,t,S)
    if c is None:return None
    _,_,_,E,T02=c
    T=sqrt_bounds(2*T02)[0]
    if t==F(1,2):
        lo=(F(15,32)+F(4,45)*sqrt_bounds(S)[1])/N
        smooth=5/T
    else:
        a=v/3
        lo=(v/(4*a*a)+F(4,45)*sqrt_bounds(S)[1]/(a*sqrt_bounds(a)[0]))/N
        smooth=4/(sqrt_bounds(v)[0]*T)
    tail=F(4,3)*phase.exp_upper(E)*phase.log_upper(F(2*M,3))
    return lo,tail,smooth

def scalar_cdf(N,k,t,S,sqrt_bounds,phase,old,previous):
    prev=previous.scalar_cdf(N,k,t,S,sqrt_bounds,phase,old)
    parts=scalar_parts(N,k,t,S,sqrt_bounds,phase)
    return prev if parts is None else min(prev,sum(parts))

def kernel_parts(N,k,cuts,t,S,R,r,sqrt_bounds,phase,old,previous):
    M,t,S,v=contract(N,k,t,S);R,r=F(R),F(r)
    if len(cuts)!=2 or any(not isinstance(b,int) or b<0 for b in cuts) or not 0<r<R:
        raise ValueError("invalid cuts or comparison cube")
    c=constants(N,k,t,S)
    if c is None:return None
    a,A2,B2,E,T02=c
    T0=sqrt_bounds(T02)[0]
    # Exact log-magnitude/phase orthogonality avoids factor two in low integral.
    L=(A2*previous.radial_moment(2,4,a,sqrt_bounds)+S*B2*previous.radial_moment(2,3,a,sqrt_bounds))/N**2
    H=F(4,9)*T02*phase.exp_upper(2*E)
    density=2*R*sqrt_bounds(L+H)[1]
    outside=8*phase.exp_upper((R-r)**2/2)+48/(T02*r*r)
    crossing=7*sum(cuts)/(sqrt_bounds(v)[0]*T0)
    D=scalar_cdf(N,k,t,S,sqrt_bounds,phase,old,previous)
    atoms=4*sum(cuts)*D
    return density,outside,crossing,atoms

def choose_kernel(N,k,cuts,t,S,grid,sqrt_bounds,phase,old,previous):
    if not grid:raise ValueError("empty grid")
    best=None
    for R,r in grid:
        parts=kernel_parts(N,k,cuts,t,S,R,r,sqrt_bounds,phase,old,previous)
        if parts is None:return None
        cost=min(F(2),sum(parts)) if sum(cuts) else F(0)
        if best is None or cost<best[0]:best=(cost,F(R),F(r),parts)
    return best

def joint_bound(N,k,cuts,t,S,grid,jitter_grid,sqrt_bounds,phase,old,old_joint,previous):
    kresult=choose_kernel(N,k,cuts,t,S,grid,sqrt_bounds,phase,old,previous)
    jresult=previous.choose_joint(N,[(k,'c'),(k,'s')],cuts,t,S,jitter_grid,sqrt_bounds,phase,old,old_joint)
    return min(jresult[0],kresult[0]) if kresult is not None else jresult[0]
