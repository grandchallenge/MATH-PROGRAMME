"""WP54 exact current-memory moment certificates on the canonical 4x4 bilayer."""
from fractions import Fraction as F
from math import lcm
from collections import defaultdict

def moment_contract(a,b,c):
    a,b,c=map(F,(a,b,c))
    if a<=0 or b<a*a or a*c<b*b:raise ValueError("inconsistent positive spectral moments")
    r=b-a*a
    if not r and c!=a**3:raise ValueError("zero residual requires point spectrum")
    q=(c-2*a*b+a**3)/r if r else F(0)
    return a,r,q

def resolvent(a,b,c,z):
    a,r,q=moment_contract(a,b,c);z=F(z)
    if z<=0:raise ValueError("positive resolvent parameter")
    if not r:return (1/(z+a),)*2,(F(0),F(0))
    lo=r/(z+q);hi=r/(z+r/a)
    return (1/(z+a-lo),1/(z+a-hi)),(lo,hi)

def exp_bounds(x,steps=256):
    x=F(x)
    if x<0 or type(steps) is not int or steps<1:raise ValueError("invalid exp enclosure")
    return max(F(0),1-x/steps)**steps,(1+x/steps)**(-steps)

def correlation(a,b,c,t,steps=256):
    a,r,q=moment_contract(a,b,c);t=F(t)
    if t<0:raise ValueError("nonnegative time")
    B=F(b)/a;p=a/B
    lo,_=exp_bounds(a*t,steps);_,hi=exp_bounds(B*t,steps)
    # First positive memory iterate; Jensen over the time simplex.
    corr,_=exp_bounds((2*a+q)*t/3,steps)
    # Hermite interpolation upper (0,B,B).
    return lo+r*t*t*corr/2,1-p+p*hi

def oracle(A):
    """Exact finite spectral moments of H=-G, normalized by variance.
    Compute one-layer H Y (rungs leave Y1-Y2 unchanged), then its energy
    under the FULL two-layer generator via grouped rung-flip moments.
    """
    if type(A) is not int or A<1:raise ValueError("integer aligned weight required")
    m=16;size=1<<m
    edges=[(i,4*(i//4)+(i+1)%4) for i in range(m)]+[(i,(i+4)%m) for i in range(m)]
    nb=[[] for i in range(m)]
    for i,j in edges:nb[i].append(j);nb[j].append(i)
    b=[(1,0,-1,0)[i%4] for i in range(m)]
    rates={d:F(A)**d/(1+F(A)**d) for d in range(-8,9,2)}
    D=lcm(*(p.denominator for p in rates.values()))
    rr={d:int(D*p) for d,p in rates.items()}
    counts=[0]*17;weights=[0]*size;g=[0]*size;y=[0]*size
    def bit(x,i):return (x>>i)&1
    def flip(x,i):return sum(1-2*int(bit(x,i)==bit(x,j)) for j in nb[i])
    # On active pair common bond stays unlike, whereas two single flips each
    # counted +1: subtract 2, not add.
    def delta(x,i,j):return flip(x,i)+flip(x,j)-2
    for x in range(size):
        k=x.bit_count();w=A**sum(bit(x,i)==bit(x,j) for i,j in edges)
        weights[x]=w;counts[k]+=w
        y[x]=sum(b[i]*bit(x,i) for i in range(m))
        g[x]=sum(rr[delta(x,i,j)]*(b[i]-b[j])*(bit(x,i)-bit(x,j))
            for i,j in edges if b[i]!=b[j] and bit(x,i)!=bit(x,j))
    Z=sum(w*w for w in counts)
    v=F(2*sum(counts[x.bit_count()]*weights[x]*y[x]**2 for x in range(size)),8*Z)
    e=F(2*sum(counts[x.bit_count()]*weights[x]*y[x]*g[x] for x in range(size)),8*Z*D)
    m2=F(2*sum(counts[x.bit_count()]*weights[x]*g[x]**2 for x in range(size)),8*Z*D**2)
    # Energy of H F: two intralayer terms cancel factor 1/2.
    intra=0;groups=defaultdict(lambda:[0,0,0])
    for x,w in enumerate(weights):
        k=x.bit_count()
        intra+=counts[k]*w*sum(rr[delta(x,i,j)]*(g[x^(1<<i)^(1<<j)]-g[x])**2
                           for i,j in edges if bit(x,i)!=bit(x,j))
        for i in range(m):
            dx=g[x^(1<<i)]-g[x];row=groups[i,k,bit(x,i),flip(x,i)]
            row[0]+=w;row[1]+=w*dx;row[2]+=w*dx*dx
    rung=0
    for i in range(m):
        for k in range(17):
            for bitval in (0,1):
                for d in range(-4,5,2):
                    w,u,v2=groups[i,k,bitval,d]
                    if not w:continue
                    for h in range(-4,5,2):
                        W,U,V=groups[i,k,bitval,h]
                        rung+=rr[d+h]*(v2*W+w*V-2*u*U)
    m3=F(2*intra+rung,16*Z*D**3)
    return v,e,m2,m3,F(intra,8*Z*D**3),F(rung,16*Z*D**3)
