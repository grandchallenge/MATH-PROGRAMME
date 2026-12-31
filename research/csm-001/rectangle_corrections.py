"""WP45 leading Gaussian-derivative rectangle correction, half reveal."""
from fractions import Fraction as F

L4=-F(43,5184)
P3=F(1,81)

def up(x,scale=10**40):
    x=F(x)
    return F((x*scale).__ceil__(),scale)

def leading_bound(N,modes,S,sqrt_bounds):
    p=len(modes);S=F(S);v=F(17,36)
    if N<6 or p<1 or S<0:raise ValueError("invalid leading correction")
    # Site-vector fourth norm sum <= C4/N, sixth <= 2p C4/N^2.
    C4=2*p*p
    if p==1:C4=F(3,2)
    elif p==2:C4=4 if modes[0][0]==modes[1][0] else 5
    quartic=abs(L4)*sqrt_bounds(24)[1]*C4/(v*v*N)
    cubic=P3*sqrt_bounds(12*S*p*C4/v**3)[1]/N
    return quartic,cubic

def prepare(N,modes,cuts,S,sqrt_bounds,phase,old,previous,pair,distinct):
    data=distinct.setup(N,modes,cuts,F(1,2),S,sqrt_bounds,phase,old,previous,pair)
    if data is None:return None
    g,_,atoms,tail,b=data;p=g['p'];Q=g['Q'];S=F(S);v=g['v'];a=g['a'];A=g['A']
    S=up(S);Q=up(Q);A=up(A)
    B=sqrt_bounds(S*g['B2'])[1]
    C=sqrt_bounds(Q)[1]/63
    # L2 in equilibrium of each residual CF term; integrate with Minkowski.
    terms=[(6,2*p*Q/F(80*N*N)),
           (8,A*A/(2*N*N)),
           (7,A*B/N**2),
           (5,sqrt_bounds(S*(2*p)**3*Q)[1]/(300*N*N)),
           (6,C*B/(2*N*sqrt_bounds(N)[0]))]
    low=up(sum(up(coef)*sqrt_bounds(previous.radial_moment(p,j,a,sqrt_bounds))[1] for j,coef in terms))
    # Tail of the leading Gaussian derivative polynomial beyond U.
    lead_tail=up(phase.exp_upper(v*g['U2']/4))*(abs(L4)*Q*sqrt_bounds(previous.radial_moment(p,4,v/2,sqrt_bounds))[1]+P3*sqrt_bounds(S*2*p*Q)[1]*sqrt_bounds(previous.radial_moment(p,3,v/2,sqrt_bounds))[1])/N
    leading=leading_bound(N,modes,S,sqrt_bounds)
    return g,low,up(lead_tail),up(phase.exp_upper(g['E'])),up(atoms),b,tuple(map(up,leading))

def width(data,q,sqrt_bounds,previous):
    g,low,lead_tail,tail,atoms,b,leading=data;p=g['p']
    T02=g['T02']*q*q;T0=sqrt_bounds(T02)[0]
    if p*T02<g['U2'] or not T0:return None
    # sqrt of 4(T0/pi)^p, with pi>3; half_power bounds outward.
    high=2*sqrt_bounds(previous.half_power(T02/9,p,sqrt_bounds))[1]*tail
    return T02,up(low+high+lead_tail),up(7*b/(sqrt_bounds(g['v'])[0]*T0)),atoms,sum(leading)

def box_parts(data,w,R,r,sqrt_bounds,phase,previous):
    p=data[0]['p'];T02,residual,crossing,atoms,leading=w
    density=previous.half_power(2*R,p,sqrt_bounds)*residual
    outside=up(4*p*phase.exp_upper((R-r)**2/2))+up(24*p/(T02*r*r))
    return leading,density,outside,crossing,atoms

def choose(N,modes,cuts,S,grid,sqrt_bounds,phase,old,previous,pair,distinct):
    if not grid:raise ValueError("empty grid")
    data=prepare(N,modes,cuts,S,sqrt_bounds,phase,old,previous,pair,distinct)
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
