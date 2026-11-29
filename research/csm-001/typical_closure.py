"""Exact WP30 certificates: phase risk, explicit gap and local inverse-energy moments."""
from fractions import Fraction as F
from itertools import product

def magnetization_lower(aligned,scale=10**20):
    A=F(aligned)
    if A<=1 or scale<1:raise ValueError("invalid magnetization input")
    x=1-(2/(A-1/A))**4
    if x<=0:raise ValueError("not ordered")
    lo,hi=0,scale+1
    while hi-lo>1:
        m=(hi+lo)//2
        if m**8*x.denominator<=scale**8*x.numerator:lo=m
        else:hi=m
    return F(lo,scale)

def phase_risk(m_box,m_lower,r,n,steps=128):
    m_box,m_lower,r=map(F,(m_box,m_lower,r))
    if not 0<m_lower<=m_box<=1 or not 0<r<1 or n<1 or steps<1:
        raise ValueError("invalid phase budget")
    x=F(n,18)*(1-r)**2*m_lower**2
    return min(F(1),n*(m_box-m_lower)/2+(1+x/steps)**(-steps))

def target_risk(m_box,m_lower,r):
    m_box,m_lower,r=map(F,(m_box,m_lower,r))
    if not 0<m_lower<=m_box<=1 or not 0<r<1:raise ValueError("invalid risk")
    return (1-r)*(m_box-m_lower)/6

def gap_lower(N,K,lam):
    lam=F(lam)
    if N<5 or not 0<K<N or lam<=0:raise ValueError("invalid sector")
    R=max(lam,1/lam);M=N*(N-1)//2
    A=1+F(N-2)/(1+R**4)-(N-3)*(R-1)
    fallback=F(1,4*N*(N-1))/((1+R**2)*R**K)
    return max(fallback,A/(4*N*M*R**6*(1+R**2)))

def path(i,j):
    if not 0<=i<j:raise ValueError("invalid pair")
    return list(range(i,j))+list(range(j-2,i-1,-1))

class IntegerRing:
    """Fixed count integer transfer with cleared denominators, no global sector."""
    def __init__(self,N,K,lam):
        lam=F(lam)
        if N<5 or not 0<K<N or lam<=0:raise ValueError("invalid ring")
        self.N,self.K=N,K;self.p,self.q=lam.numerator,lam.denominator
        self.z=self.partition({});self.cache={}
    def partition(self,fixed):
        N,K,p,q=self.N,self.K,self.p,self.q
        z=0
        for first in (0,1):
            if fixed.get(0,first)!=first:continue
            a=[0]*(K+1);b=a.copy()
            (b if first else a)[first]=1
            for i in range(1,N):
                aa=[0]*(K+1);bb=aa.copy()
                if fixed.get(i,0)==0:
                    aa=[q*(a[k]+b[k]) for k in range(K+1)]
                if fixed.get(i,1)==1:
                    for k in range(1,K+1):bb[k]=q*a[k-1]+p*b[k-1]
                a,b=aa,bb
            z+=q*a[K]+(p if first else q)*b[K]
        return z
    def prob(self,fixed):
        key=tuple(sorted(fixed.items()))
        if key not in self.cache:self.cache[key]=F(self.partition(fixed),self.z)
        return self.cache[key]

def mode_moments(N,K,lam,a,deriv):
    """FF,FW,WW using translations and unions of at most six sites."""
    a=list(map(F,a));deriv=F(deriv)
    if len(a)!=N or sum(a)!=0:raise ValueError("require centered coefficients")
    R=IntegerRing(N,K,lam);FF=FW=WW=F(0)
    for d in range(N):
        coef=sum(a[i]*a[(i+d)%N] for i in range(N))
        if not coef:continue
        U=sorted({N-1,0,1,(d-1)%N,d,(d+1)%N})
        mff=mfw=mww=F(0)
        for bits in product((0,1),repeat=len(U)):
            x=dict(zip(U,bits));p=R.prob(x)
            def pair(i):
                f=F(x[i])-F(1,2)
                w=F(int(x[(i-1)%N]+x[i]+x[(i+1)%N]>=2))-F(1,2)-deriv*f
                return f,w
            f,w=pair(0);g,v=pair(d)
            mff+=p*f*g;mfw+=p*f*v;mww+=p*w*v
        FF+=coef*mff;FW+=coef*mfw;WW+=coef*mww
    return FF,FW,WW

def inverse_upper(moments,p,q,g):
    FF,FW,WW=map(F,moments);p,q,g=map(F,(p,q,g))
    if g<=0 or FF<0 or WW<0:raise ValueError("invalid inputs")
    e=p*FF+q*FW;z=p*FW+q*WW;b=p*p*FF+2*p*q*FW+q*q*WW
    C=b/g-e;L=FW-z/g
    if C<0 or (C==0 and L):raise ValueError("inconsistent gap or moments")
    t=-L/C if C else F(0)
    U=WW/g+2*t*L+t*t*C
    if U<0:raise ValueError("inconsistent certificate")
    return t,U
