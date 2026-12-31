"""WP55: weighted spectral memory and exact canonical row transfer."""
from fractions import Fraction as F
from math import lcm,isqrt

def memory_certificate(a,atoms,z1,z2,cutoff):
    """atoms are (positive compressed rate, inverse-energy mass).
    Low rate <= 1/cutoff, finite middle, high >= cutoff.
    Exact gap and interval bounds; atom at infinity is a limiting convention,
    not included in a finite input.
    """
    a,z1,z2,M=map(F,(a,z1,z2,cutoff))
    atoms=[(F(x),F(w)) for x,w in atoms]
    if not 0<z1<z2 or M<=1 or a<0 or any(x<=0 or w<0 for x,w in atoms) or sum(w for x,w in atoms)>a:
        raise ValueError("invalid positive spectral memory")
    low=sum((w for x,w in atoms if x<1/M),F(0))
    mid=sum((w for x,w in atoms if 1/M<=x<=M),F(0))
    high=sum((w for x,w in atoms if x>M),F(0))
    gap=sum((w*x*(z2-z1)/((x+z1)*(x+z2)) for x,w in atoms),F(0))
    lower=mid*min((z2-z1)*x/((x+z1)*(x+z2)) for x in (1/M,M))
    upper=(z2-z1)*(low/(M*z1*z2)+high/M)+mid
    return gap,lower,upper,(low,mid,high)

def corrector_gap(a,atoms,z):
    a,z=F(a),F(z);atoms=[(F(x),F(w)) for x,w in atoms]
    if z<=0 or a<0 or any(x<=0 or w<0 for x,w in atoms) or sum(w for x,w in atoms)>a:
        raise ValueError("invalid corrector")
    coeff=a-sum((w*x/(x+z) for x,w in atoms),F(0))
    norm2=sum((w*x/(x+z)**2 for x,w in atoms),F(0))
    return coeff,norm2

def transfer(n,A,marker,activity=False):
    """Exact one-layer periodic count polynomial and marked second moment.
    Integer bit-packed coefficients, tensor-product vertical transfer.
    marker is an integer weight per ROW with sum zero.
    Optional exact accepted swap rate at a horizontal first-row edge.
    Return canonical cell-mode variance (unit cell norm), mean activity, collision.
    """
    if type(n) is not int or n<4 or n%2 or n>8 or type(A) is not int or A<1 or len(marker)!=n or any(type(v) is not int for v in marker) or sum(marker)!=0 or not any(marker):
        raise ValueError("invalid bounded row-transfer contract")
    m=n*n;N=1<<n;pop=[x.bit_count() for x in range(N)]
    shift=max(abs(v) for v in marker);smax=2*shift*m
    rates={d:F(A)**d/(1+F(A)**d) for d in range(-6,7,2)}
    D=lcm(*(v.denominator for v in rates.values()))
    ir={d:int(D*v) for d,v in rates.items()}
    width=m+2*m*A.bit_length()+2*smax.bit_length()+D.bit_length()+5
    mask=(1<<width)-1
    hp=[A**(n-(x^(((x<<1)&(N-1))|(x>>(n-1)))).bit_count()) for x in range(N)]
    vert=[A**(n-p) for p in range(n+1)]
    shifts=[width*p for p in pop]
    powers2=A&(A-1)==0
    ash=A.bit_length()-1
    def vertical(v):
        v=v.copy()
        for j in range(n):
            step=1<<j
            for i in range(0,N,2*step):
                for k in range(i,i+step):
                    a,b=v[k],v[k+step]
                    if powers2:v[k],v[k+step]=(a<<ash)+b,a+(b<<ash)
                    else:v[k],v[k+step]=A*a+b,a+A*b
        return v
    def close(v,first):
        return sum(x*vert[pop[first^last]] for last,x in enumerate(v))
    def coeff(v):
        out=[]
        for _ in range(m+1):out.append(v&mask);v>>=width
        if v:raise ArithmeticError("packed coefficient overflow")
        return out
    P=M1=M2=ACT=0
    for first in range(N):
        w=hp[first]<<shifts[first];y=(marker[0]+shift)*pop[first]
        p=[0]*N;u=p.copy();v=p.copy();p[first]=w;u[first]=w*y;v[first]=w*y*y
        for j in range(1,n):
            p,u,v=vertical(p),vertical(u),vertical(v)
            for row in range(N):
                y=(marker[j]+shift)*pop[row];w=p[row];g=u[row];h=v[row]
                p[row]=(hp[row]*w)<<shifts[row]
                u[row]=(hp[row]*(g+y*w))<<shifts[row]
                v[row]=(hp[row]*(h+2*y*g+y*y*w))<<shifts[row]
        P+=close(p,first);M1+=close(u,first);M2+=close(v,first)
        if activity and (first&1)!=((first>>1)&1):
            # Fix the two bits in row 1 adjacent to the horizontal edge (0,1).
            # The final row supplies its other two vertical neighbors.
            a,b=first&1,(first>>1)&1
            hor=2-2*(int(a==((first>>(n-1))&1))+int(b==((first>>2)&1)))
            for tag in range(4):
                p=[0]*N
                for row in range(tag,N,4):
                    p[row]=(hp[row]*vert[pop[row^first]]*hp[first])<<(shifts[row]+shifts[first])
                for j in range(2,n):
                    p=vertical(p)
                    p=[(hp[row]*w)<<shifts[row] for row,w in enumerate(p)]
                above=2-2*(int(a==(tag&1))+int(b==((tag>>1)&1)))
                for last,w in enumerate(p):
                    below=2-2*(int(a==(last&1))+int(b==((last>>1)&1)))
                    ACT+=w*vert[pop[last^first]]*ir[hor+above+below]
    counts,u,v=coeff(P),coeff(M1),coeff(M2)
    moments=[v[k]-2*shift*k*u[k]+(shift*k)**2*counts[k] for k in range(m+1)]
    if any(v<0 for v in moments) or sum(counts)==0:raise ArithmeticError("invalid exact moment")
    if any(u[k]!=shift*k*counts[k] for k in range(m+1)):raise ArithmeticError("translation moment identity")
    collision=sum(x*x for x in counts);norm=n*sum(x*x for x in marker)
    chi=F(2*sum(x*y for x,y in zip(counts,moments)),norm*collision)
    mu=F(sum(x*y for x,y in zip(counts,coeff(ACT))),D*collision) if activity else None
    return chi,mu,F(collision,sum(counts)**2)

def sqrt2_bounds(scale=10**18):
    x=isqrt(2*scale*scale)
    return F(x,scale),F(x+1,scale)

def eight_cosine(A):
    # u and v are odd-wave support; v=(T+T^-1)u, v variance=2 var(u).
    u=(1,0,0,0,-1,0,0,0);v=(0,1,0,-1,0,-1,0,1)
    a,mu,c=transfer(8,A,u,True)
    b,_,_=transfer(8,A,tuple(x+y for x,y in zip(u,v)),False)
    # cell norms 16 and 48; cos=u+v/sqrt(2), norm 32.
    U=16*a;UV=(48*b-3*U)/2
    lo,hi=sqrt2_bounds()
    x,y=sorted(((2*U+lo*UV)/32,(2*U+hi*UV)/32))
    return (x,y),mu,c
