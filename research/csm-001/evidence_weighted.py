"""WP36 exact rational certificate arithmetic and finite diagnostic helpers."""
from fractions import Fraction as F
from math import isqrt

def sqrt_bounds(x,scale=10**18):
    x=F(x)
    if x<0 or scale<1:raise ValueError("invalid square root")
    k=isqrt(x.numerator*scale*scale//x.denominator)
    lo=F(k,scale)
    return lo,lo if lo*lo==x else F(k+1,scale)

def score_moments(t,x):
    t=F(t)
    if not 0<t<=1 or x not in (0,1):raise ValueError("invalid channel")
    p=(t*F(2-x,3),1-t,t*F(1+x,3))
    m=sum(z*w for z,w in zip((-1,0,1),p))
    return m,sum(w*(z-m)**2 for z,w in zip((-1,0,1),p)),sum(w*abs(z-m)**3 for z,w in zip((-1,0,1),p))

def scalar_sensor_bound(N,b,t):
    if N<1 or b<0:raise ValueError("invalid sensor sizes")
    _,v,tau=score_moments(t,0)
    if b==0:return F(0)
    # 0.56 Berry-Esseen constant; sqrt(2) < 3/2.
    den=v*sqrt_bounds(v)[0]*sqrt_bounds(N)[0]
    if den==0:return F(2)
    return min(F(2),F(28,25)*F(3,2)*b*tau/den)

def general_sensor_bound(N,counts,b,t,delta):
    delta=F(delta)
    if N<1 or b<0 or delta<=0 or any(k<1 for k in counts):raise ValueError("invalid smoothing budget")
    _,v,_=score_moments(t,0)
    if b==0:return F(0)
    lo,hi=sqrt_bounds(v)
    if lo==0:return F(2)
    # sqrt(2*pi)>2; sqrt(2)<3/2.
    cv=16*(4*v/3+2*v*hi)
    return min(F(2),4*b*delta/lo+cv*sum(k**3 for k in counts)/(sqrt_bounds(N)[0]*delta**3))

def derivative_transport(d,d1,b0,J,chi,Ds=(1,1,1)):
    d1,b0,J,chi=map(F,(d1,b0,J,chi));D1,D2,D3=map(F,Ds)
    if d<0 or min(d1,b0,J,chi,D1,D2,D3)<0:raise ValueError("invalid derivative budget")
    return D1*d*d1+D2*d*d*b0/2+D3*d**3*J*(chi+b0)/6

def uniform_bracket_constants(N):
    if N<6 or N%2:raise ValueError("even half-filled ring, N>=6")
    p=F(N,2*(N-1))
    adjacent=F(N,4*(N-1))
    disjoint=F(N*(N-2),4*(N-1)*(N-3))
    b0=sqrt_bounds(F(1,2*N)+(disjoint-p*p)+(p-F(1,2))**2)[1]/2
    J=F(66,7)/(N*sqrt_bounds(N)[0])
    return p,adjacent,disjoint,b0,J

def uniform_reference(N,b=2):
    _,_,_,b0,J=uniform_bracket_constants(N)
    eta=scalar_sensor_bound(N,b,F(1,2))
    Tf=derivative_transport(2,0,b0,J,F(1,4))
    T1=derivative_transport(1,0,b0,J,F(1,4))
    return eta,Tf,T1,min(F(2),min(F(2),eta+Tf)+min(F(2),eta+T1))

def finite_word_budget(p,q,u,z):
    """Actual-law mean conditional discrepancy and signed-measure envelopes."""
    p,q,u,z=[list(map(F,a)) for a in (p,q,u,z)]
    if not len(p)==len(q)==len(u)==len(z) or sum(p)!=1 or sum(q)!=1:
        raise ValueError("invalid finite laws")
    if any(a<0 or b<0 or abs(c)>a or abs(d)>b for a,b,c,d in zip(p,q,u,z)):
        raise ValueError("invalid signed masses")
    ef=sum(abs(a-b) for a,b in zip(u,z))
    e1=sum(abs(a-b) for a,b in zip(p,q))
    err=sum(abs(c-a*d/b) if b else abs(c) for a,b,c,d in zip(p,q,u,z) if a)
    rel=sum(abs(a-b) for a,b in zip(p,q) if a)
    return err,rel,ef,e1
