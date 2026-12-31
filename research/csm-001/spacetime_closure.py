"""WP32 finite space-time and block-local inverse-energy reference."""
from fractions import Fraction as F
from itertools import product
from math import factorial, log, isqrt

def causal_bound(M, degree, interactions, distance, T):
    T=F(T)
    if M<0 or degree<0 or interactions<0 or distance<1 or T<0:
        raise ValueError("invalid causal budget")
    m=(distance+1)//2
    return min(F(1),M*(degree*(2+2*interactions)*T)**m/factorial(m))

def entropy_budget(beta,b,degree,T,t,H):
    beta,T,t=map(F,(beta,T,t))
    if min(beta,b,degree,T)<0 or not 0<t<=1 or H<1:
        raise ValueError("invalid entropy budget")
    return min(F(1),18*beta*b*(1+degree*T)/(t*H))

def line_model(n,K,A,boundary):
    """Exact finite canonical Ising line, uniform marked-edge update."""
    A=F(A)
    if n<2 or not 0<K<n or A<1 or len(boundary)!=2 or any(i not in (0,1) for i in boundary):
        raise ValueError("invalid line")
    xs=[x for x in product((0,1),repeat=n) if sum(x)==K];ix={x:i for i,x in enumerate(xs)}
    w=[A**(sum(x[i]==x[i+1] for i in range(n-1))+int(x[0]==boundary[0])+int(x[-1]==boundary[1])) for x in xs]
    p=[v/sum(w) for v in w];P=[[F(0)]*len(xs) for _ in xs]
    for i,x in enumerate(xs):
        for j in range(n-1):
            y=list(x);y[j],y[j+1]=y[j+1],y[j];k=ix[tuple(y)]
            a=w[k]/(w[i]+w[k]) if i!=k else F(0)
            P[i][k]+=a/F(n-1);P[i][i]+=(1-a)/F(n-1)
    return xs,p,P

def obs_stats(xs,P,Q,A,B,sites,t):
    """Exact rational hidden filtering and squared risks; entropy logs are floating."""
    t=F(t)
    if not 0<t<=1:raise ValueError("invalid reveal")
    hist=[(P,Q)];risks=[];ent=[]
    def step(p,M):
        return [sum(a*b[j] for a,b in zip(p,M)) for j in range(len(xs))]
    for site in sites:
        out=[];risk=F(0);e=0.
        for p,q in hist:
            pp,qq=sum(p),sum(q)
            if not pp:continue
            if not qq:raise ValueError("singular reference")
            hp=sum(a*x[site] for a,x in zip(p,xs))/pp
            hq=sum(a*x[site] for a,x in zip(q,xs))/qq
            risk+=pp*(hp-hq)**2
            for y in (-1,0,1):
                l=[1-t if y==0 else t*F(1+int(x[site]==int(y==1)),3) for x in xs]
                u=[a*b for a,b in zip(p,l)];v=[a*b for a,b in zip(q,l)]
                pu,qv=sum(u),sum(v)
                if pu:
                    e+=float(pu)*log(float((pu/pp)/(qv/qq)))
                    out.append((step(u,A),step(v,B)))
        risks.append(risk);ent.append(e);hist=out
    return risks,ent

def sqrt_up(x,scale=10**12):
    x=F(x)
    if x<0:raise ValueError("negative energy")
    k=isqrt(x.numerator*scale**2//x.denominator)
    if k*k*x.denominator<x.numerator*scale**2:k+=1
    return F(k,scale)

def residual_upper(fast,slow,g):
    fast,slow,g=map(F,(fast,slow,g))
    if min(fast,slow)<0 or g<=0:raise ValueError("invalid block bound")
    return (sqrt_up(fast)+sqrt_up(slow/g))**2

def block_tables(lam,d,solve):
    """Three-site conditional Poisson, four exterior pairs; five-bit tables."""
    lam,d=map(F,(lam,d))
    if lam<=0:raise ValueError("invalid interaction")
    S=(-2,-1,0,1,2);qtable={};etable={}
    for left,right in product((0,1),repeat=2):
        for count in range(4):
            xs=[x for x in product((0,1),repeat=3) if sum(x)==count]
            ix={x:i for i,x in enumerate(xs)}
            w=[lam**(left*x[0]+x[0]*x[1]+x[1]*x[2]+x[2]*right) for x in xs]
            p=[a/sum(w) for a in w]
            z=[F(int(count>=2))-F(1,2)-d*(F(x[1])-F(1,2)) for x in xs]
            q=sum(a*b for a,b in zip(p,z));u=[a-q for a in z]
            G=[[F(0)]*len(xs) for _ in xs]
            for i,x in enumerate(xs):
                for j in (0,1):
                    y=list(x);y[j],y[j+1]=y[j+1],y[j];k=ix[tuple(y)]
                    if k!=i:
                        a=w[k]/(w[i]+w[k]);G[i][k]+=a;G[i][i]-=a
            v=solve([[-G[i][j]+p[j] for j in range(len(xs))] for i in range(len(xs))],u)
            assert sum(a*b for a,b in zip(p,v))==0
            assert all(-sum(a*b for a,b in zip(row,v))==b for row,b in zip(G,u))
            e=sum(a*b*c for a,b,c in zip(p,u,v))
            for x in xs:
                bits=(left,*x,right);qtable[bits]=q;etable[bits]=e
    return (S,qtable),(S,etable)

def block_certificate(ring,a,lam,d,g,solve,moments):
    """Translation-reduced exact block moments, no microscopic sector."""
    N=ring.N;a=list(map(F,a))
    if N<5 or len(a)!=N or sum(a):raise ValueError("centered ring mode required")
    q,e=block_tables(lam,d,solve)
    S,V=e
    avg=sum(v*ring.prob(dict(zip((i%N for i in S),bits))) for bits,v in V.items())
    fast=2*sum(x*x for x in a)*avg
    slow=moments(ring,a,[q])[0][0]
    return fast,slow,residual_upper(fast,slow,g)
