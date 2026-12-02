"""Finite reference arithmetic for WP34; not a thermodynamic limit replay."""
from fractions import Fraction as F
from math import comb, factorial, sqrt, pi, log, ceil, erf

def kernel_cdf(x,delta):
    """CDF of sum of five uniforms on [-delta/5,delta/5], exactly."""
    x,delta=F(x),F(delta)
    if delta<=0:raise ValueError("positive smoothing width required")
    if x<=-delta:return F(0)
    if x>=delta:return F(1)
    z=(x+delta)*5/(2*delta)
    return sum((-1)**j*comb(5,j)*max(F(0),z-j)**5 for j in range(6))/factorial(5)

def bracket(x,l,r,delta):
    x,l,r,delta=map(F,(x,l,r,delta))
    if r<l or delta<=0:raise ValueError("invalid bin")
    def conv(a,b):return kernel_cdf(b-x,delta)-kernel_cdf(a-x,delta) if b>a else F(0)
    return conv(l+delta,r-delta),conv(l-delta,r+delta)

def noise_variance(t):
    t=F(t)
    if not 0<t<=1:raise ValueError("invalid reveal")
    return t-t*t/9

def sensor_bound(N,m,t,delta=None):
    if N<1 or m<1:raise ValueError("positive sizes required")
    v=float(noise_variance(t))
    d=sqrt(m)*N**(-1/8) if delta is None else float(delta)
    if d<=0:raise ValueError("positive smoothing width required")
    return min(1.,8*m*d/sqrt(2*pi*v)+1000*m**3/(sqrt(N)*d**3))

def transport_budget(N,K,m,t,L):
    if N<5 or not 1<=K<N/4 or m<1 or L<=0:raise ValueError("invalid contract")
    t=float(F(t));v=float(noise_variance(t));a=2*t/3
    A=max(1.,2*L/sqrt(2*pi*v))
    D=max(1.,(a/sqrt(v))*sqrt(2/pi),a*a/v,(a/sqrt(v))**3*2*sqrt(2/pi))
    R=K*(m+1)/sqrt(N)+(m+1)**2*(1/sqrt(N)+K*K/N**2)+K*(m+1)**3/N**1.5
    return A,D,R,D*A**m*R

def ratio_bound(error,evidence_floor):
    error,evidence_floor=F(error),F(evidence_floor)
    if not 0<evidence_floor<=1 or error<0:raise ValueError("invalid bounds")
    if error>=evidence_floor:return None # positivity not certified
    return min(F(2),2*error/evidence_floor)

def example_evidence_lower(N):
    if N<2:raise ValueError("invalid N")
    m=int(log(N)/32)
    return m,F(1,2)**m

def gaussian_bin_likelihood(y,l,r,t):
    if r<l:raise ValueError("invalid bin")
    a=2*float(t)/3;v=float(noise_variance(t))
    return (erf((r-a*y)/sqrt(2*v))-erf((l-a*y)/sqrt(2*v)))/2
