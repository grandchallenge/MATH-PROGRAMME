"""WP44 compact spectral certificate for distinct real Fourier harmonics."""
from fractions import Fraction as F
from math import gcd

def geometry(N,modes,t,S,sqrt_bounds,phase):
    t,S=F(t),F(S);p=len(modes)
    if N<6 or N%2 or not p or len(set(modes))!=p or any(not isinstance(k,int) or not 1<=k<N/4 or a not in ('c','s') for k,a in modes):
        raise ValueError("invalid modes")
    if not 0<t<=1 or S<0:raise ValueError("invalid parameters")
    d=gcd(N,*(k for k,_ in modes));M=N//d;ks=[k//d for k,_ in modes];K=max(ks)
    D=sqrt_bounds(2*sum(k*k for k in ks))[1]
    special=p==2 and ks[0]!=ks[1] and max(ks)!=3*min(ks)
    Q=F(9,4) if special else F(2*p)
    # Continuous large-amplitude lower bound, minus uniform analytic alias error.
    c=F(7,44)/D if special else F(175,2376*p)/D
    small=F(61,1024) if special else F(25,288*p)
    x=F(M,K)
    den=1-phase.exp_upper(x)
    eps=phase.exp_upper(2*x/5)/den
    mean=min(small,c-eps)
    if mean<=0:return None
    v=t-t*t/9
    if t==F(1,2):
        a=F(2,5);A=3*Q/80;B2=2*p*Q/F(63**2)
        E=min(F(17,18)*N*mean,v*N/(4*p));U2=F(N,2*p)
        T02=F(N*M*M,8*K*K*p*p)
    else:
        a=2*v/3;A=v*Q/2;B2=2*p*Q/36
        E=min(v*N*mean/2,v*N/(16*p));U2=F(N,8*p)
        T02=F(N*M*M,32*K*K*p*p)
    if p*T02<U2:return None
    return dict(p=p,M=M,K=K,D=D,special=special,Q=Q,mean=mean,alias=eps,v=v,a=a,A=A,B2=B2,E=E,U2=U2,T02=T02)

def setup(N,modes,cuts,t,S,sqrt_bounds,phase,old,previous,pair):
    if len(cuts)!=len(modes) or any(not isinstance(b,int) or b<0 for b in cuts):
        raise ValueError("invalid cuts")
    g=geometry(N,modes,t,S,sqrt_bounds,phase)
    if g is None:return None
    p=len(modes);S=F(S)
    L=(g['A']**2*previous.radial_moment(p,4,g['a'],sqrt_bounds)+S*g['B2']*previous.radial_moment(p,3,g['a'],sqrt_bounds))/N**2
    atoms=4*sum(b*pair.scalar_cdf(N,k,t,S,sqrt_bounds,phase,old,previous) for (k,_),b in zip(modes,cuts) if b)
    return g,L,atoms,phase.exp_upper(2*g['E']),sum(cuts)

def width(data,q,sqrt_bounds,previous):
    g,L,atoms,tail,b=data;p=g['p']
    T02=g['T02']*q*q;T0=sqrt_bounds(T02)[0]
    if p*T02<g['U2'] or not T0:return None
    H=4*previous.half_power(T02/9,p,sqrt_bounds)*tail
    return T02,sqrt_bounds(L+H)[1],7*b/(sqrt_bounds(g['v'])[0]*T0),atoms

def box_parts(data,w,R,r,sqrt_bounds,phase,previous):
    p=data[0]['p'];T02,norm,crossing,atoms=w
    density=previous.half_power(2*R,p,sqrt_bounds)*norm
    outside=4*p*phase.exp_upper((R-r)**2/2)+24*p/(T02*r*r)
    return density,outside,crossing,atoms

def parts(N,modes,cuts,t,S,R,r,q,sqrt_bounds,phase,old,previous,pair):
    R,r,q=map(F,(R,r,q))
    if not 0<r<R or not 0<q<=1:raise ValueError("invalid comparison parameters")
    data=setup(N,modes,cuts,t,S,sqrt_bounds,phase,old,previous,pair)
    if data is None:return None
    w=width(data,q,sqrt_bounds,previous)
    return None if w is None else box_parts(data,w,R,r,sqrt_bounds,phase,previous)

def choose(N,modes,cuts,t,S,grid,sqrt_bounds,phase,old,previous,pair):
    if not grid:raise ValueError("empty grid")
    data=setup(N,modes,cuts,t,S,sqrt_bounds,phase,old,previous,pair)
    if data is None:return None
    best=None;cache={}
    for R,r,q in grid:
        R,r,q=map(F,(R,r,q))
        if not 0<r<R or not 0<q<=1:raise ValueError("invalid comparison parameters")
        if q not in cache:cache[q]=width(data,q,sqrt_bounds,previous)
        w=cache[q]
        if w is None:continue
        z=box_parts(data,w,R,r,sqrt_bounds,phase,previous)
        cost=min(F(2),sum(z)) if sum(cuts) else F(0)
        if best is None or cost<best[0]:best=(cost,R,r,q,z)
    return best
