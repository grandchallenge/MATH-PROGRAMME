"""WP29 exact finite-window Ising and calibrated Fourier error references."""
from fractions import Fraction as F
from math import isqrt

def box_prediction(L,aligned,fields,boundary,r=F(1,2)):
    """Square Ising row transfer, positive rational spin odds, fixed uniform exterior.
    aligned=exp(2 beta); fields[(row,col)] is exp(2 h_i).
    Returns exact fresh positive-output probability at center.
    """
    aligned,r=F(aligned),F(r)
    if L<1 or L%2!=1 or L>7 or aligned<1 or boundary not in (0,1) or not 0<r<1:
        raise ValueError("invalid square or reference width budget")
    if any(not (0<=i<L and 0<=j<L) or F(v)<=0 for (i,j),v in fields.items()):
        raise ValueError("invalid field")
    states=range(1<<L);mask=(1<<L)-1;mid=L//2
    # clear denominators per site: spin zero gets denominator; spin one numerator.
    def rowweight(i,x):
        eq=(L-1)-((x^(x>>1))&((1<<(L-1))-1)).bit_count()
        eq+=int((x&1)==boundary)+int(((x>>(L-1))&1)==boundary)
        if i==0:eq+=L-(x^(mask if boundary else 0)).bit_count()
        if i==L-1:eq+=L-(x^(mask if boundary else 0)).bit_count()
        w=aligned**eq
        for j in range(L):
            f=F(fields.get((i,j),1));w*=f.numerator if (x>>j)&1 else f.denominator
        return w
    weights=[[rowweight(i,x) for x in states] for i in range(L)]
    factors=[aligned**(L-k) for k in range(L+1)]
    def partition(pin):
        prev=[v if mid!=0 or not pin or x&1 else F(0) for x,v in enumerate(weights[0])]
        for i in range(1,L):
            prev=[w*sum(p*factors[(a^x).bit_count()] for a,p in enumerate(prev))
                  if i!=mid or not pin or (x>>mid)&1 else F(0)
                  for x,w in enumerate(weights[i])]
        return sum(prev)
    z=partition(False);p=partition(True)/z
    return (1-r)*(1+p)/3

def window_interval(L,aligned,fields,r=F(1,2)):
    return tuple(box_prediction(L,aligned,fields,b,r) for b in (0,1))

def separator_bound(aligned,odds):
    """Uniform mismatch bound; aligned^4=exp(8 beta) on square lattice."""
    aligned=F(aligned)
    if aligned<1 or not odds:raise ValueError("invalid separator")
    vals=[F(x) for x in odds]
    if min(vals)<=0:raise ValueError("invalid odds")
    return min(F(1),sum(aligned**4/min_factor for min_factor in (max(x,1/x) for x in vals)))

def sqrt_up(x,scale=10**12):
    x=F(x)
    if x<0:raise ValueError("negative square")
    k=isqrt(x.numerator*scale**2//x.denominator)
    if k*k*x.denominator<x.numerator*scale**2:k+=1
    return F(k,scale)

def scalar_constants(N,omega,c,A,energy,bracket_second,delta_a,v):
    """Scalar rational mode data, exact E and bracket second moment or upper bounds."""
    omega,c,A,energy,bracket_second,delta_a,v=map(F,(omega,c,A,energy,bracket_second,delta_a,v))
    if N<5 or A<=0 or omega<=0 or min(energy,bracket_second,delta_a,v)<0:
        raise ValueError("invalid certificate data")
    return (2*abs(c)*omega*sqrt_up(N*energy/A),
            sqrt_up(bracket_second)/(2*A),
            sqrt_up(delta_a**2/N),v)

def characteristic_bound(constants,S):
    d1,b,d,v=map(F,constants);S=F(S)
    if min(d1,b,d,v,S)<0:raise ValueError("negative bound parameter")
    return min(F(2),3*d1*S+F(7,6)*b*S*S+F(5,14)*d*(v+b)*S**3)
