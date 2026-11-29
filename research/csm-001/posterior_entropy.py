"""WP31 matched-observation entropy checks and local enriched inverse certificate."""
from fractions import Fraction as F
from itertools import product,combinations
from math import log

def observation_marginal(xs,prior,S):
    """Binary reading marginals, plus probability 1/3+x/3."""
    S=tuple(S);out={}
    for z in product((0,1),repeat=len(S)):
        weights=[]
        for x,p in zip(xs,prior):
            w=p
            for i,b in zip(S,z):w*=F(1+int(b==x[i]),3)
            weights.append(w)
        out[z]=(sum(weights),weights)
    return out

def delta(xs,P,Q,S,i):
    a=observation_marginal(xs,P,S);b=observation_marginal(xs,Q,S)
    d=F(0)
    for z,(p,w) in a.items():
        q,v=b[z];pi=sum(x[i]*u for x,u in zip(xs,w))/p
        qi=sum(x[i]*u for x,u in zip(xs,v))/q
        if pi<qi:raise ValueError("posterior order violated")
        d+=p*(pi-qi)
    return d

def entropy(xs,P,Q,S):
    a=observation_marginal(xs,P,S);b=observation_marginal(xs,Q,S)
    return sum(float(p)*log(float(p/b[z][0])) for z,(p,_) in a.items())

def mask_stats(xs,P,Q,t):
    """Small finite oracle for D(t), derivative by chain rule, ordered gaps."""
    t=F(t);n=len(xs[0]);D=deriv=0.;ds=[]
    cache={}
    def E(S):
        S=tuple(sorted(S))
        if S not in cache:cache[S]=entropy(xs,P,Q,S)
        return cache[S]
    for k in range(n+1):
        for S in combinations(range(n),k):
            D+=float(t**k*(1-t)**(n-k))*E(S)
    for i in range(n):
        others=[j for j in range(n) if j!=i];d=F(0)
        for k in range(n):
            for S in combinations(others,k):
                w=t**k*(1-t)**(n-1-k)
                d+=w*delta(xs,P,Q,S,i)
                deriv+=float(w)*(E(S+(i,))-E(S))
        ds.append(d)
    return D,deriv,ds

def local_tables(lam,deriv):
    """Relative-coordinate cylinder tables for F, W, and generator of Z."""
    lam,deriv=F(lam),F(deriv)
    def tab(S,fn):
        S=tuple(S)
        return S,{v:fn(dict(zip(S,v))) for v in product((0,1),repeat=len(S))}
    def psi(x):return F(int(x[-1]+x[0]+x[1]>=2))
    def bond(x,i):
        if x[i]==x[i+1]:return F(0)
        y=x.copy();y[i],y[i+1]=y[i+1],y[i]
        odds=lam**((x[i+2]-x[i-1])*(x[i]-x[i+1]))
        return odds/(1+odds)*(psi(y)-psi(x))
    f=tab([0],lambda x:F(x[0])-F(1,2))
    w=tab([-1,0,1],lambda x:psi(x)-F(1,2)-deriv*(F(x[0])-F(1,2)))
    l=tab(range(-3,2),lambda x:bond(x,-2))
    r=tab(range(-1,4),lambda x:bond(x,1))
    return f,w,l,r

def moments(ring,a,tables):
    """Exact translation-reduced Gram of weighted cylinder sums; no sector enumeration."""
    N=ring.N;a=list(map(F,a))
    if len(a)!=N or sum(a):raise ValueError("centered mode required")
    coeff=[sum(a[i]*a[(i+d)%N] for i in range(N)) for d in range(N)]
    n=len(tables);out=[[F(0)]*n for _ in range(n)]
    for i,(S,V) in enumerate(tables):
        for j in range(i,n):
            T,W=tables[j];total=F(0)
            for d,c in enumerate(coeff):
                if not c:continue
                U=sorted({s%N for s in S}|{(s+d)%N for s in T})
                uidx={v:k for k,v in enumerate(U)}
                si=tuple(uidx[s%N] for s in S);ti=tuple(uidx[(s+d)%N] for s in T)
                val=F(0)
                for bits in product((0,1),repeat=len(U)):
                    f=V[tuple(bits[k] for k in si)];g=W[tuple(bits[k] for k in ti)]
                    if f and g:val+=f*g*ring.prob(dict(zip(U,bits)))
                total+=c*val
            out[i][j]=out[j][i]=total
    return out

def enriched_upper(M,p,q,deriv,g,solve):
    """Trial span F,W. M is Gram of F,W,GZ_left,GZ_right."""
    p,q,deriv,g=map(F,(p,q,deriv,g))
    if g<=0:raise ValueError("invalid gap")
    def inn(a,b):return sum(a[i]*M[i][j]*b[j] for i in range(4) for j in range(4))
    f=[1,0,0,0];w=[0,1,0,0]
    Gf=[-p,-q,0,0];Gw=[deriv*p,deriv*q,1,1]
    v=[f,w];Gv=[Gf,Gw]
    C=[[inn(x,y)/g+inn(u,y) for y in Gv] for u,x in zip(v,Gv)]
    L=[inn(w,u)+inn(w,x)/g for u,x in zip(v,Gv)]
    if C[0][1]!=C[1][0] or min(C[0][0],C[1][1])<0:raise ValueError("invalid forms")
    base=M[1][1]/g
    if C[0][0]*C[1][1]-C[0][1]**2>0:
        coeff=solve(C,[-z for z in L])
    else:
        i=max(range(2),key=lambda j:C[j][j])
        coeff=[F(0),F(0)]
        if C[i][i]>0:coeff[i]=-L[i]/C[i][i]
        if any(sum(C[i][j]*coeff[j] for j in range(2))+L[i] for i in range(2)):
            raise ValueError("inconsistent singular forms")
    U=base+sum(L[i]*coeff[i] for i in range(2))
    if U<0:raise ValueError("negative upper bound")
    return coeff,U
