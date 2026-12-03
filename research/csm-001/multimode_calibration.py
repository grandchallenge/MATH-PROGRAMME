"""WP37 exact canonical activity/source spectra and finite-rate certificates."""
from fractions import Fraction as F
from math import lcm
from itertools import product
from functools import lru_cache

class PinnedRing:
    """Integer path polynomials, count coefficient extracted on pinned arcs."""
    def __init__(self,N,K,lam):
        lam=F(lam)
        if N<6 or not 0<K<N or lam<=0:raise ValueError("invalid ring")
        self.N,self.K=N,K
        self.paths=[]
        p,q=lam.numerator,lam.denominator
        for start in (0,1):
            a=[int(start==0)];b=[int(start==1)]
            rows=[(a,b)]
            for n in range(1,N+1):
                aa=[q*(x+y) for x,y in zip(a,b)]+[0]
                bb=[0]+[q*x+p*y for x,y in zip(a,b)]
                a,b=aa,bb
                rows.append((a,b))
            self.paths.append(rows)
        self.z=sum(self.paths[i][N][i][K] for i in (0,1))
    def partition(self,pins):
        if not pins:return self.z
        N,K=self.N,self.K
        if any(not 0<=i<N or b not in (0,1) for i,b in pins.items()):
            raise ValueError("invalid pins")
        keys=sorted(pins);factors=[];weight=1
        for i,j in zip(keys,keys[1:]+[keys[0]+N]):
            a,b=pins[i],pins[j%N];n=j-i
            poly=self.paths[a][n][b]
            if n==1:
                K-=b;weight*=poly[b]
            else:factors.append(poly)
        if K<0:return 0
        if not factors:return weight if K==0 else 0
        if len(factors)==1:return weight*factors[0][K] if K<len(factors[0]) else 0
        if len(factors)==2:
            a,b=factors
            return weight*sum(a[i]*b[K-i] for i in range(max(0,K-len(b)+1),min(K,len(a)-1)+1))
        poly=[1]
        for a in factors:
            poly=[sum(poly[i]*a[j-i] for i in range(max(0,j-len(a)+1),min(j,len(poly)-1)+1))
                  for j in range(min(K,len(poly)+len(a)-2)+1)]
        return weight*poly[K] if K<len(poly) else 0

def local_covariances(N,lam,deriv):
    """Exact mean activity, circulant covariance rows of W and activity.
    At most eight pins, two long gaps. O(N^2) arithmetic at fixed support.
    """
    lam,deriv=F(lam),F(deriv)
    if N%2:raise ValueError("half filling requires even N")
    R=PinnedRing(N,N//2,lam)
    bits=list(product((0,1),repeat=4))
    def values(x):
        a,b,c,d=x
        w=F(int(a+b+c>=2))-F(1,2)-deriv*(F(b)-F(1,2))
        odds=lam**((d-a)*(b-c))
        rate=odds/(1+odds) if b!=c else F(0)
        return w,rate
    tab={x:values(x) for x in bits}
    dw=lcm(*(z[0].denominator for z in tab.values()))
    db=lcm(*(z[1].denominator for z in tab.values()))
    tab={x:(int(w*dw),int(b*db)) for x,(w,b) in tab.items()}
    mw=mb=0
    for x,(w,b) in tab.items():
        z=R.partition(dict(enumerate(x)));mw+=z*w;mb+=z*b
    if mw:raise ArithmeticError("half-fill source mean not zero")
    mean=F(mb,R.z*db)
    cw=[];cb=[]
    for d in range(N//2+1):
        S=tuple(sorted(set(range(4))|{(j+d)%N for j in range(4)}))
        index={s:i for i,s in enumerate(S)}
        i0=[index[i] for i in range(4)];i1=[index[(i+d)%N] for i in range(4)]
        ww=bb=0
        for x in product((0,1),repeat=len(S)):
            w,b=tab[tuple(x[i] for i in i0)];u,c=tab[tuple(x[i] for i in i1)]
            if not (w*u or b*c):continue
            z=R.partition(dict(zip(S,x)))
            ww+=z*w*u;bb+=z*b*c
        cw.append(F(ww,R.z*dw*dw))
        cb.append(F(bb,R.z*db*db)-mean*mean)
    return mean,cw+cw[-2:0:-1],cb+cb[-2:0:-1]

def atan_bounds(q,n):
    s=sum(F((-1)**j,(2*j+1)*q**(2*j+1)) for j in range(n))
    r=F((-1)**n,(2*n+1)*q**(2*n+1))
    return min(s,s+r),max(s,s+r)

@lru_cache(maxsize=1)
def pi_bounds():
    l,h=atan_bounds(5,30);a,b=atan_bounds(239,10)
    return 16*l-4*b,16*h-4*a

@lru_cache(maxsize=None)
def cos_bounds(N,k,scale=10**16):
    if N<1 or scale<1:raise ValueError("invalid cosine")
    k=min(k%N,(-k)%N)
    if not k:return F(1),F(1)
    if 2*k==N:return F(-1),F(-1)
    pl,ph=pi_bounds();x=2*k*pl/N;dx=2*k*(ph-pl)/N
    term=s=F(1)
    for j in range(1,22):
        term*= -x*x/((2*j-1)*2*j);s+=term
    rem=abs(term*x*x/(43*44))+dx
    # Taylor alternating tail decreasing at these orders; cosine is 1-Lipschitz.
    lo,hi=s-rem,s+rem
    return max(F(-1),F((lo*scale).__floor__(),scale)),min(F(1),F((hi*scale).__ceil__(),scale))

def spectrum_upper(c,k):
    N=len(c);u=F(0)
    for d,z in enumerate(c):
        l,h=cos_bounds(N,k*d)
        u+=z*(h if z>=0 else l)
    return max(F(0),u)

def pair_variance(spectrum,j,k):
    """Normalized activity bracket variance times 4 D^2 N.
    j,k=(positive frequency,'c'/'s'); phase shifts do not affect mass.
    """
    f,a=j;g,b=k
    if f==g:
        return spectrum(0)+spectrum(2*f)/2 if a==b else spectrum(2*f)/2
    return (spectrum(abs(f-g))+spectrum(f+g))/2

def calibrate(N,root,modes,gap,sqrt_bounds):
    """Mode-specific rational upper enclosures; mean-matched finite OU."""
    root,gap=F(root),F(gap)
    if root<=0 or gap<=0 or not modes or any(not 1<=k<N/4 or a not in ('c','s') for k,a in modes):
        raise ValueError("invalid calibration")
    if len(set(modes))!=len(modes):raise ValueError("duplicate modes")
    lam=root*root;d=1+2/(1+root)**2;D=2/((1+root)*(1+lam));c=(1-lam)/(2*(1+lam))
    mean,cw,cb=local_covariances(N,lam,d)
    chi=mean/(2*D)
    @lru_cache(maxsize=None)
    def spec(k):return spectrum_upper(cb,k)
    drift=[];jump=[]
    for k,_ in modes:
        omega=1-cos_bounds(N,k)[0]
        W=spectrum_upper(cw,k)
        drift.append(abs(c)*sqrt_bounds(2*omega*W/(D*gap))[1])
        jump.append(sqrt_bounds(4*omega/N)[1])
    bracket=[[sqrt_bounds(pair_variance(spec,j,k)/(4*D*D*N))[1] for k in modes] for j in modes]
    return chi,drift,bracket,jump

def endpoint_budget(cal,indices,Ds=(1,1,1)):
    chi,d,B,J=cal;D1,D2,D3=map(F,Ds)
    if min(D1,D2,D3)<0 or any(not 0<=i<len(d) for i in indices):
        raise ValueError("invalid endpoint budget")
    # sum of minimum jump sizes over ordered triples, computed without cubic enumeration
    js=sorted(J[i] for i in indices);n=len(js)
    cubes=sum(j*((n-i)**3-(n-i-1)**3) for i,j in enumerate(js))
    return D1*sum(d[i] for i in indices)+D2*sum(B[i][j] for i in indices for j in indices)/2+D3*chi*cubes/6

def weighted_endpoint_budget(cal,indices,measured,t,sqrt_bounds,Bs=(1,1,1,1)):
    """Derivative-specific bound for f(target) times any signed word test.
    measured is a set of representation-coordinate indices, not mode indices.
    """
    from collections import Counter
    from math import factorial
    chi,d,B,J=cal;t=F(t);Bs=tuple(map(F,Bs));n=len(indices);measured=set(measured)
    if not 0<t<=1 or len(Bs)!=4 or min(Bs)<0 or any(not 0<=i<n for i in measured):
        raise ValueError("invalid derivative contract")
    if any(not 0<=i<len(d) for i in indices):raise ValueError("invalid mode")
    a=2*t/3;v=t-t*t/9
    ratio=a/sqrt_bounds(v)[0]
    def D(coords):
        counts=Counter(i for i in coords if i in measured);r=sum(counts.values())
        norm=1
        for m in counts.values():norm*=factorial(m)
        return Bs[len(coords)-r]*ratio**r*sqrt_bounds(norm)[1]
    p1=sum(D((i,))*d[indices[i]] for i in range(n))
    p2=sum(D((i,j))*B[indices[i]][indices[j]] for i,j in product(range(n),repeat=2))/2
    p3=chi*sum(D((i,j,k))*min(J[indices[i]],J[indices[j]],J[indices[k]])
               for i,j,k in product(range(n),repeat=3))/6
    return p1,p2,p3
