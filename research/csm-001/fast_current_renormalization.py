"""WP58: physical L-defect current witness and scale-uniform fast memory bounds."""
from fractions import Fraction as F
from math import isqrt

def motif_currents(A,mirror=False):
    """6x6 block, three upper particles, empty halo. Exact oriented x currents.
    Return column-resolved sum for the three active edge columns 1,2,3.
    Outside the block is irrelevant for these active bonds.
    """
    A=F(A)
    if A<1:raise ValueError("aligned bond weight >=1")
    bits={(2,2),(2,3),(3,3 if mirror else 2)}
    def nb(s):
        r,c=s
        return ((r+1,c),(r-1,c),(r,c+1),(r,c-1))
    out=[F(0)]*3
    for r in range(6):
        for c in range(5):
            i,j=(r,c),(r,c+1);x,y=i in bits,j in bits
            if x==y:continue
            d=sum(1-2*int((v in bits)==x) for v in nb(i) if v!=j)
            d+=sum(1-2*int((v in bits)==y) for v in nb(j) if v!=i)
            if not 1<=c<=3:raise ArithmeticError("motif leaves halo")
            out[c-1]+=F(A**d,1+A**d)*(int(x)-int(y))
    return tuple(out)

def block_constants(A,v,chi_upper,pure_phase=False):
    """Moment constants before dividing by chi. For pure_phase=True the
    stronger motif probability is asymptotic, using WP51 local convergence
    in its inherited ordered regime; no explicit onset size is claimed.
    """
    A,v,U=map(F,(A,v,chi_upper))
    if A<1024 or not 0<v<=U:raise ValueError("invalid certified physical regime")
    p=F(1,2**38)/A**8 if pure_phase else (1/(4*A**8))**36
    amax=F(20)
    c0=p/6400
    C3=F(324000)
    u=c0/2
    theta=u/(2*amax)
    mass=u*u/(4*C3*U)
    fraction=u*u/(4*C3*amax)
    return amax,c0,C3,u,theta,mass,fraction

def ceil_sqrt(x):
    x=F(x)
    if x<0:raise ValueError("negative radicand")
    k=isqrt(x.numerator//x.denominator)
    return k+(k*k*x.denominator<x.numerator)

def minimum_side(amax,c0,v):
    amax,c0,v=map(F,(amax,c0,v))
    if min(amax,c0,v)<=0:raise ValueError("positive bounds required")
    n=max(160,ceil_sqrt(2*amax*amax/(c0*v)))
    return n+n%2

def fast_mass_bound(u,C3,amax,n,z,chi=1):
    """Given moment bounds, rational lower certificate for the fast part."""
    u,C3,amax,z,chi=map(F,(u,C3,amax,z,chi))
    if min(u,C3,amax,z,chi)<=0 or type(n) is not int or n<1 or u*u>amax*C3:
        raise ValueError("inconsistent moment bounds")
    theta=u/(2*amax);mass=u*u/(4*C3*chi)
    rate=theta*n*n
    return rate,mass,mass*rate/(z+rate)

def trial_gain(u,C3,amax,n,z,chi=1):
    """g=-(u/(2C3))*R/n^2. Bound gain and norm squared (r^2<=sqrt(a*m3)).
    Use a rational upper Cauchy envelope max(amax,C3) for sqrt(amax*C3).
    """
    u,C3,amax,z=map(F,(u,C3,amax,z))
    if min(u,C3,amax,z,chi)<=0 or type(n) is not int or n<1:
        raise ValueError("invalid trial")
    t=u/(2*C3);D=max(amax,C3)
    return (2*t*u-t*t*(C3+z*D/n**2))/chi,t*t*D/(chi*n**2)

def split_moments(atoms,rate):
    """Exact regression oracle for inverse-energy weighted spectral atoms."""
    atoms=[(F(x),F(w)) for x,w in atoms];rate=F(rate)
    if rate<=0 or any(x<=0 or w<0 for x,w in atoms):raise ValueError("invalid atoms")
    return (sum(w for x,w in atoms),sum(x*w for x,w in atoms),
            sum(x*x*w for x,w in atoms),sum(w for x,w in atoms if x>=rate))
