"""WP46 direct interval mass and cut-dependent crossing bounds at half reveal."""
from fractions import Fraction as F
from math import gcd, exp, erf, sqrt, pi
from itertools import product

V=F(17,36)
J1=F(14,5) # 12 log(2)/pi < 2.8

def scalar_mass_constants(N,k,S,sqrt_bounds,phase,up):
    S=F(S)
    if N<6 or N%2 or not 1<=k<N/4 or S<0:raise ValueError("invalid scalar contract")
    M=N//gcd(N,k)
    if M<32:return None
    tl,tu=sqrt_bounds(2*N);tl*=F(M,3);tu*=F(M,3)
    if not tl:return None
    a=F(1,5)
    # Expected integral of absolute CF discrepancy / (2pi), through T.
    d=(F(9,160)*3/(8*sqrt_bounds(3)[0]*a*a*sqrt_bounds(a)[0])
       +sqrt_bounds(F(5,2)*S)[1]/(63*6*a*a))/N
    d+=F(2,3)*tu*up(phase.exp_upper(F(N,13)))
    return up(d),F(44,7)/tl

def gaussian_cross(c,T02,S,sqrt_bounds,phase,up):
    """Expected Gaussian crossing mass, using cut location and shift variance."""
    c=abs(F(c));S=F(S);T02=F(T02)
    T0=sqrt_bounds(T02)[0]
    if T0<=0:raise ValueError("invalid width")
    m=1/sqrt_bounds(6*V)[0];j=J1/T0
    best=m*j
    if c:
        for frac in (F(1,8),F(1,4),F(1,3)):
            h=c*frac
            for part in (F(1,4),F(1,3),F(1,2)):
                g=c*part
                rho=up(phase.exp_upper((c-h-g)**2/(2*V)))+min(F(1),S/(36*g*g))
                z=m*(j*min(F(1),rho)+12/(h*T02))
                best=min(best,z)
    return up(best)

def cut_cost(c,T02,S,const,D,sqrt_bounds,phase,up):
    T0=sqrt_bounds(T02)[0]
    old=7/(sqrt_bounds(V)[0]*T0)+4*D
    if const is None:return up(old)
    d,excess=const;m=1/sqrt_bounds(6*V)[0]
    new=4*gaussian_cross(c,T02,S,sqrt_bounds,phase,up)+2*d*J1/T0+2*(m+d)*excess
    return up(min(old,new))

def tensor_leading(N,modes,S,sqrt_bounds,rect):
    """Sharper Frobenius fourth tensor for a non-3:1 distinct pair."""
    quartic,cubic=rect.leading_bound(N,modes,S,sqrt_bounds)
    if len(modes)==2 and modes[0][0]!=modes[1][0] and max(k for k,_ in modes)!=3*min(k for k,_ in modes):
        quartic=abs(rect.L4)*sqrt_bounds(24*F(21,2))[1]/(V*V*N)
    return quartic,cubic

def choose(N,modes,thresholds,S,grid,sqrt_bounds,phase,old,previous,pair,distinct,rect):
    if len(thresholds)!=len(modes) or not grid:raise ValueError("invalid thresholds/grid")
    thresholds=[tuple(map(F,cuts)) for cuts in thresholds];cuts=list(map(len,thresholds))
    if any(any(a>b for a,b in zip(cs,cs[1:])) for cs in thresholds):raise ValueError("unordered thresholds")
    data=rect.prepare(N,modes,cuts,S,sqrt_bounds,phase,old,previous,pair,distinct)
    if data is None:return None
    const=[scalar_mass_constants(N,k,S,sqrt_bounds,phase,rect.up) for k,_ in modes]
    Ds=[pair.scalar_cdf(N,k,F(1,2),S,sqrt_bounds,phase,old,previous) for k,_ in modes]
    leading=rect.up(sum(tensor_leading(N,modes,S,sqrt_bounds,rect)))
    best=None;cache={}
    for R,r,q in grid:
        R,r,q=map(F,(R,r,q))
        if not 0<r<R or not 0<q<=1:raise ValueError("invalid grid")
        if q not in cache:
            w=rect.width(data,q,sqrt_bounds,previous)
            cross=None if w is None else sum(cut_cost(c,w[0],S,z,D,sqrt_bounds,phase,rect.up)
                       for cs,z,D in zip(thresholds,const,Ds) for c in cs)
            cache[q]=(w,cross)
        w,cross=cache[q]
        if w is None:continue
        _,density,outside,_,_=rect.box_parts(data,w,R,r,sqrt_bounds,phase,previous)
        z=(leading,density,outside,cross)
        cost=min(F(2),sum(z)) if sum(cuts) else F(0)
        if best is None or cost<best[0]:best=(cost,R,r,q,z)
    return best

def binary_boundary_correction(weights,spins,cuts,means):
    """Floating diagnostic of leading signed mass per binary word at supplied shifts.
    Not an enclosure and not used in choose().
    """
    p=len(cuts);v=float(V)
    if len(means)!=p or len(weights)!=len(spins) or any(len(b)!=p for b in weights) or any(s not in (-1,1) for s in spins):
        raise ValueError("invalid boundary data")
    def deriv(x,n):
        phi=exp(-x*x/(2*v))/sqrt(2*pi*v)
        return phi*[1,-x/v,x*x/v**2-1/v,-x**3/v**3+3*x/v**2][n]
    out={}
    for word in product((0,1),repeat=p):
        factors=[]
        for c,mu,w in zip(cuts,means,word):
            x=c-mu;cdf=(1+erf(x/sqrt(2*v)))/2
            factors.append([cdf if not w else 1-cdf]+[(1 if not w else -1)*deriv(x,n-1) for n in range(1,5)])
        mass=0.
        for order,coef in ((3,1/81),(4,-43/5184)):
            for indices in product(range(p),repeat=order):
                alpha=[indices.count(j) for j in range(p)]
                tensor=0.
                for b,s in zip(weights,spins):
                    z=1.
                    for j in indices:z*=b[j]
                    tensor+=z*(s if order==3 else 1)
                z=coef*tensor
                for j,n in enumerate(alpha):z*=factors[j][n]
                mass+=z
        out[word]=mass
    return out
