"""WP41 scalar alias cutoff and simultaneous-mode Gaussian jitter certificates."""
from fractions import Fraction as F
from math import gcd

def half_power(x,p,sqrt_bounds):
    x=F(x)
    if x<0 or p<0:raise ValueError("invalid power")
    return x**(p//2)*(sqrt_bounds(x)[1] if p%2 else 1)

def scalar_parts(N,k,t,S,sqrt_bounds,exp_upper,log_upper):
    t,S=F(t),F(S)
    if N<6 or N%2 or not 1<=k<N/4 or not 0<t<=1 or S<0:raise ValueError("invalid mode")
    M=N//gcd(N,k)
    if M<32:return None
    v=t-t*t/9
    if t==F(1,2):
        lo=(5+sqrt_bounds(S)[1])/(8*N)
        tail=F(4,3)*exp_upper(F(N,22))*log_upper(F(2*M,3))
        T=sqrt_bounds(2*N)[0]*M/3
        return lo,tail,5/T
    a=v/3
    lo=v/(3*a*a*N)+sqrt_bounds(S)[1]/(9*a*sqrt_bounds(a)[0]*N)
    tail=F(4,3)*exp_upper(v*N/40)*log_upper(F(2*M,3))
    T=sqrt_bounds(F(N,2))[0]*M/3
    return lo,tail,4/(sqrt_bounds(v)[0]*T)

def scalar_cdf(N,k,t,S,sqrt_bounds,phase,old):
    old_cdf=old(N,1,t)/2
    parts=scalar_parts(N,k,t,S,sqrt_bounds,phase.exp_upper,phase.log_upper)
    out=min(F(1),old_cdf)
    if parts is not None:out=min(out,sum(parts))
    if F(t)==F(1,2):
        p=phase.cdf_budget(N,k,S,sqrt_bounds)
        if p is not None:out=min(out,sum(p))
    return out

def radial_moment(p,j,a,sqrt_bounds):
    """(2pi)^-p integral of |u|^(2j) exp(-a |u|^2)."""
    out=half_power(1/(12*a),p,sqrt_bounds)
    for l in range(j):out*=F(p+2*l,2)/a
    return out

def joint_parts(N,modes,cuts,t,S,delta,R,sqrt_bounds,phase,old):
    """Expected signed law bound for one shared microscopic reading occasion.
    delta = Gaussian jitter SD, R = centered density comparison box radius.
    """
    t,S,delta,R=map(F,(t,S,delta,R));p=len(modes)
    if N<6 or N%2 or p<1 or len(cuts)!=p or len(set(modes))!=p or any(not 1<=k<N/4 or a not in ('c','s') for k,a in modes):
        raise ValueError("invalid mode list")
    if not 0<t<=1 or min(S,delta,R)<0 or not delta or not R or any(b<0 for b in cuts):
        raise ValueError("invalid parameters")
    v=t-t*t/9
    if t==F(1,2):
        a=F(2,5);A=F(3*p,40);B=F(2*p,63);U2=F(N,2*p)
    else:
        a=2*v/3;A=v*p;B=F(p,3);U2=F(N,8*p)
    low=2*(A*A*radial_moment(p,4,a,sqrt_bounds)+S*B*B*radial_moment(p,3,a,sqrt_bounds))/N**2
    tail=4*half_power(1/(6*delta*delta),p,sqrt_bounds)*phase.exp_upper(delta*delta*U2/2)
    density=half_power(2*R,p,sqrt_bounds)*sqrt_bounds(low+tail)[1]
    outside=4*p*phase.exp_upper(R*R/(2*(1+delta*delta)))
    boundary=2*sum(cuts)*delta/sqrt_bounds(v)[0]
    atom=4*sum(b*scalar_cdf(N,k,t,S,sqrt_bounds,phase,old) for (k,_),b in zip(modes,cuts))
    return density,outside,boundary,atom

def joint_bound(N,modes,cuts,t,S,delta,R,sqrt_bounds,phase,old,old_joint):
    parts=joint_parts(N,modes,cuts,t,S,delta,R,sqrt_bounds,phase,old)
    return min(F(2),sum(parts),old_joint(N,[len(modes)],sum(cuts),t,delta)) if sum(cuts) else F(0)

def choose_joint(N,modes,cuts,t,S,grid,sqrt_bounds,phase,old,old_joint):
    if not grid:raise ValueError("empty grid")
    best=None
    for delta,R in grid:
        parts=joint_parts(N,modes,cuts,t,S,delta,R,sqrt_bounds,phase,old)
        cost=min(F(2),sum(parts),old_joint(N,[len(modes)],sum(cuts),t,delta)) if sum(cuts) else F(0)
        if best is None or cost<best[0]:best=(cost,delta,R,parts)
    return best
