"""WP27 finite rational reference checks for activity, brackets and conditioning."""
from fractions import Fraction as F
from itertools import product

def activity(a,x,y,b,lam):
    lam=F(lam)
    if lam<=0 or any(v not in (0,1) for v in (a,x,y,b)):raise ValueError("invalid local state")
    if x==y:return F(0)
    odds=lam**((b-a)*(x-y))
    return odds/(1+odds)

def parameters(s):
    s=F(s)
    if s<=0:raise ValueError("invalid interaction root")
    return 2/((1+s)*(1+s*s)),s/4,s/((1+s)*(1+s*s))

def equilibrium_activity(s):
    """Independent enumeration of four-bit stationary Markov cylinder."""
    s=F(s)
    if s<=0:raise ValueError("invalid interaction root")
    u=1/(1+s);v=s/(1+s)
    result=F(0);z=F(0)
    for bits in product((0,1),repeat=4):
        p=F(1,2)
        for a,b in zip(bits,bits[1:]):p*=v if a==b else u
        z+=p;result+=p*activity(*bits,s*s)
    assert z==1
    return result

def local_bracket(x,a,b,lam):
    """Time N^2 and fluctuation scaling N^-1/2."""
    N=len(x)
    if N<5 or len(a)!=N or len(b)!=N:raise ValueError("invalid dimensions")
    return N*sum((a[(i+1)%N]-a[i])*(b[(i+1)%N]-b[i])*
          activity(x[(i-1)%N],x[i],x[(i+1)%N],x[(i+2)%N],lam) for i in range(N))

def ring_activity(ring,lam):
    """Exact mean of a bond by the existing pinned-bit transfer recurrence."""
    return sum(ring.prob(dict(zip(range(4),x)))*activity(*x,lam)
               for x in product((0,1),repeat=4))

def gaussian_filter(chi,observations):
    """Scalar stationary OU sampled with supplied exact decay factors.
    Each observation is (decay from prior slice, observed value, noise variance).
    """
    chi=F(chi)
    if chi<=0:raise ValueError("positive stationary variance required")
    mean=F(0);var=chi
    out=[]
    for a,y,r in observations:
        a,y,r=map(F,(a,y,r))
        if not 0<a<=1 or r<=0:raise ValueError("invalid observation")
        mean=a*mean;var=a*a*var+chi*(1-a*a)
        gain=var/(var+r)
        mean+=gain*(y-mean);var*=1-gain
        out.append((mean,var))
    return out

def component_patterns(r):
    """Two stationary components: iid fair versus randomly shifted checkerboard."""
    r=F(r)
    if not 0<r<1:raise ValueError("invalid erasure probability")
    p=(1-r)/2
    return (p,(1-r)**2/4),(p,2*(1-r)**2/9)

def component_conditional(p_joint,p_history):
    p_joint,p_history=map(F,(p_joint,p_history))
    if not 0<=p_joint<=p_history<=1 or p_history==0:raise ValueError("invalid component probabilities")
    return p_joint/p_history
