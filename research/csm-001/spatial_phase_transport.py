"""WP51 spatial phase transport: entropy packing, finite-speed and Bayesian instruments."""
from fractions import Fraction as F
from math import factorial,isqrt
from itertools import product

def ceil_log_upper(n):
    """Natural log n <= (7/10) ceil(log2 n), for positive integer n."""
    if type(n) is not int or n<1:raise ValueError("positive integer required")
    return F(7,10)*(n-1).bit_length()

def sqrt_up(x,scale=10**18):
    x=F(x)
    if x<0:raise ValueError("nonnegative square required")
    k=isqrt(x.numerator*scale**2//x.denominator)
    if k*k*x.denominator<x.numerator*scale**2:k+=1
    return F(k,scale)

def packing(n,w,collision=None):
    """Both transformed layers in each w-square; one gap cell in each direction."""
    if type(n) is not int or type(w) is not int or n<4 or n%2 or not 1<=w<n:
        raise ValueError("invalid torus/box")
    k=(n//(w+1))**2
    if collision is None:bound=ceil_log_upper(2*(n*n+1))
    else:
        c=F(collision)
        if not 0<c<=1:raise ValueError("invalid collision probability")
        v=2/c
        bound=ceil_log_upper(-(-v.numerator//v.denominator))
    return k,sqrt_up(bound/(2*k))

def initial_bound(pn,pplus,eps,pinf=None):
    """Local TV to plus boundary, or to infinite pure phase if pinf supplied.
    pplus lists positive-spin marginals at ALL retained spin sites.
    """
    pn,eps=F(pn),F(eps);ps=tuple(map(F,pplus))
    if not ps or not 0<=pn<=1 or eps<0 or any(not 0<=p<=1 for p in ps):
        raise ValueError("invalid marginal envelope")
    if pinf is None:extra=0
    else:
        pinf=F(pinf)
        if not 0<=pinf<=1 or any(p<pinf for p in ps):raise ValueError("plus boundary must dominate")
        extra=sum(p-pinf for p in ps)
    return min(F(1),(len(ps)+1)*eps+sum(max(F(0),p-pn) for p in ps)+extra)

def phase_slip(m,u,central):
    u,central=F(u),F(central)
    if type(m) is not int or m<1 or u<0 or not 0<=central<=1:raise ValueError("invalid phase data")
    return min(F(1),(1+m*u)*central)

def propagation(sites,d,T,Delta=5,J=4):
    T=F(T)
    if type(sites) is not int or sites<0 or type(d) is not int or d<1 or T<0 or Delta<1 or J<0:
        raise ValueError("invalid spatial window")
    r=(d+1)//2
    return min(F(1),sites*(Delta*(2+2*J)*T)**r/factorial(r))

def prediction_budget(delta,slip,prop):
    values=tuple(map(F,(delta,slip,prop)))
    if any(not 0<=x<=1 for x in values):raise ValueError("invalid error component")
    tv=min(F(1),sum(values))
    return tv,min(F(1),2*tv)

def phase_local_obstruction(p,t,h,Delta=5):
    p,t,h=map(F,(p,t,h))
    if not 0<p<1 or not 0<t<=1 or h<0 or Delta<1:raise ValueError("invalid site contract")
    plus=2*p/(1+p);minus=p/(2-p)
    gap=t*max(F(0),plus-minus-2*Delta*h)/3
    risk=min(t*(1+p)/3,t*(2-p)/3)*gap
    return plus,minus,gap,risk

def finite_prior(n,aligned,sites):
    """Exact one-layer count/pattern enumeration oracle, n=4 only.
    Conditional on canonical fair sign +; transformed layers exchangeable.
    Returns upper-layer pattern marginal, collision probability, p_n, central mass.
    """
    if n!=4 or type(aligned) is not int or aligned<1:raise ValueError("bounded reference n=4")
    m=n*n;sites=tuple(sites)
    if len(set(sites))!=len(sites) or any(not 0<=i<m for i in sites):raise ValueError("invalid sites")
    edges=[(i,(i//n)*n+(i+1)%n) for i in range(m)]
    edges += [(i,(i+n)%m) for i in range(m)]
    counts=[0]*(m+1);patterns={}
    for x in range(1<<m):
        k=x.bit_count();w=aligned**sum(((x>>i)^(x>>j))&1==0 for i,j in edges)
        counts[k]+=w
        pat=tuple((x>>i)&1 for i in sites)
        patterns[k,pat]=patterns.get((k,pat),0)+w
    Z=sum(counts);C=sum(v*v for v in counts)
    prob={}
    for (k,pat),v in patterns.items():
        if k<m//2:continue
        prob[pat]=prob.get(pat,F(0))+F((1 if k==m//2 else 2)*counts[k]*v,C)
    pn=F(sum(k*(1 if k==m//2 else 2)*counts[k]**2 for k in range(m//2,m+1)),m*C)
    central=F(sum(counts[k]**2 for k in range(m//2-1,m//2+2)),C)
    return prob,F(C,Z*Z),pn,central

def plus_box(w,aligned,sites):
    """Exact one-layer plus-boundary marginal for a small square."""
    if type(w) is not int or not 1<=w<=4 or type(aligned) is not int or aligned<1:
        raise ValueError("bounded box oracle")
    sites=tuple(sites);m=w*w
    if len(set(sites))!=len(sites) or any(not 0<=i<m for i in sites):raise ValueError("invalid sites")
    es=[];bd=[]
    for i in range(m):
        a,b=divmod(i,w)
        if a+1<w:es.append((i,i+w))
        if b+1<w:es.append((i,i+1))
        bd.append(int(a==0)+int(a==w-1)+int(b==0)+int(b==w-1))
    out={};Z=0
    for x in range(1<<m):
        W=aligned**(sum(((x>>i)^(x>>j))&1==0 for i,j in es)+sum(bd[i] for i in range(m) if x>>i&1))
        pat=tuple((x>>i)&1 for i in sites);out[pat]=out.get(pat,0)+W;Z+=W
    return {p:F(v,Z) for p,v in out.items()}

def tv(p,q):
    return sum(abs(p.get(k,0)-q.get(k,0)) for k in set(p)|set(q))/2

def observe(law,site,label,t):
    """Normalized Bayes update on joint (phase, local physical bits)."""
    t=F(t)
    if not 0<=t<=1 or label not in ("+","-","e") or sum(law.values())!=1 or min(law.values(),default=0)<0:
        raise ValueError("invalid local observation")
    def like(bits):
        b=bits[site]
        return 1-t if label=="e" else t*F(1+b if label=="+" else 2-b,3)
    out={key:v*like(key[1]) for key,v in law.items()}
    Z=sum(out.values())
    if Z==0:raise ValueError("zero evidence")
    return Z,{key:v/Z for key,v in out.items()}

def local_clock_kernel(w,aligned,phase,bits):
    """One uniformly chosen internal physical bond opportunity in a square bilayer.
    bits are physical occupations; transformed boundary spins fixed to phase.
    Continuous-time generator is number_of_bonds*(kernel-I), not a scheduled reset.
    """
    m=w*w;bits=tuple(bits)
    if type(w) is not int or w<1 or type(aligned) is not int or aligned<1 or phase not in (-1,1) or len(bits)!=2*m or any(b not in (0,1) for b in bits):
        raise ValueError("invalid local state")
    edges=[];bd=[]
    for i in range(m):
        a,b=divmod(i,w)
        if a+1<w:edges.append((i,i+w))
        if b+1<w:edges.append((i,i+1))
        bd.append(int(a==0)+int(a==w-1)+int(b==0)+int(b==w-1))
    physical=edges+[(i+m,j+m) for i,j in edges]+[(i,i+m) for i in range(m)]
    def mass(x):
        z=0
        for layer in (0,1):
            v=x[layer*m:(layer+1)*m];prefer=int((phase==1)==(layer==0))
            z+=sum(v[i]==v[j] for i,j in edges)+sum(bd[i] for i in range(m) if v[i]==prefer)
        return aligned**z
    v=mass(bits);out={}
    for i,j in physical:
        other=list(bits);other[i],other[j]=other[j],other[i];other=tuple(other)
        if other==bits:out[bits]=out.get(bits,F(0))+F(1,len(physical));continue
        rate=F(mass(other),v+mass(other))/len(physical)
        out[other]=out.get(other,F(0))+rate
        out[bits]=out.get(bits,F(0))+F(1,len(physical))-rate
    return out,len(physical)
