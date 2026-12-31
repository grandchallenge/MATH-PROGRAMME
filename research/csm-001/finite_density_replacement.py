"""Exact finite-sector diagnostics for the WP26 block replacement proof."""
from fractions import Fraction as F
from math import isqrt

def dot(a,b,p):
    return sum(x*y*w for x,y,w in zip(a,b,p))

def mv(A,x):
    return [sum(a*b for a,b in zip(row,x)) for row in A]

def solve(A,b):
    M=[list(map(F,row))+[F(v)] for row,v in zip(A,b)]
    n=len(b)
    for j in range(n):
        k=next((i for i in range(j,n) if M[i][j]),None)
        if k is None:raise ValueError("singular matrix")
        M[j],M[k]=M[k],M[j];d=M[j][j]
        M[j]=[a/d for a in M[j]]
        for i in range(n):
            if i!=j and M[i][j]:
                d=M[i][j];M[i]=[a-d*b for a,b in zip(M[i],M[j])]
    return [row[-1] for row in M]

def center(v,p):
    a=dot(v,[1]*len(v),p)
    return [x-a for x in v]

def conditional(v,labels,p):
    sums={};mass={}
    for x,k,w in zip(v,labels,p):
        sums[k]=sums.get(k,0)+w*x
        mass[k]=mass.get(k,0)+w
    return [sums[k]/mass[k] for k in labels]

def restricted_generator(G,xs,B):
    B=set(B);n=len(xs)
    A=[[F(0)]*n for _ in xs]
    for i,x in enumerate(xs):
        for j,y in enumerate(xs):
            if i!=j and G[i][j] and all(a==b or k in B for k,(a,b) in enumerate(zip(x,y))):
                A[i][j]=G[i][j];A[i][i]-=G[i][j]
    return A

def poisson(G,v,p,labels=None):
    """Solve on centered subspace of each connected fiber, fixing the kernel by projection."""
    n=len(p);labels=[0]*n if labels is None else labels
    if any(conditional(v,labels,p)):raise ValueError("noncentered source")
    mass={}
    for k,w in zip(labels,p):mass[k]=mass.get(k,0)+w
    A=[[(-G[i][j]+(p[j]/mass[labels[i]] if labels[i]==labels[j] else 0))
         for j in range(n)] for i in range(n)]
    u=solve(A,v)
    if mv(G,u)!=[-x for x in v] or any(conditional(u,labels,p)):
        raise ArithmeticError("invalid Poisson solution")
    return u,dot(v,u,p)

def block_certificate(G,xs,p,coeff,d,blocks):
    N=len(coeff);n=len(xs);d=F(d)
    if sorted(i for B in blocks for i in B)!=list(range(N)):raise ValueError("invalid partition")
    def w(x,i):
        return F(int(x[(i-1)%N]+x[i]+x[(i+1)%N]>=2))-F(1,2)-d*(x[i]-F(1,2))
    W=center([sum(a*w(x,i) for i,a in enumerate(coeff)) for x in xs],p)
    U=[F(0)]*n;energy=F(0);pieces=[]
    for B in blocks:
        B=set(B);I=[i for i in B if {(i-1)%N,i,(i+1)%N}<=B]
        V=[sum(coeff[i]*w(x,i) for i in I) for x in xs]
        labels=[tuple(x[i] for i in range(N) if i not in B) for x in xs]
        mean=conditional(V,labels,p);v=[a-b for a,b in zip(V,mean)]
        L=restricted_generator(G,xs,B);u,e=poisson(L,v,p,labels)
        U=[a+b for a,b in zip(U,v)];energy+=e
        pieces.append((V,mean,v,e))
    R=[a-b for a,b in zip(W,U)]
    _,whole=poisson(G,W,p);_,fast=poisson(G,U,p);_,slow=poisson(G,R,p)
    return dict(W=W,U=U,R=R,whole=whole,fast=fast,slow=slow,energy=energy,pieces=pieces)

def matching_lower(G,xs,p,coeff,pairs):
    """Exact conditional variance of F after revealing complement and pair counts."""
    N=len(coeff);S={i for pair in pairs for i in pair}
    if len(S)!=2*len(pairs) or any((i+1)%N in S for i in S):raise ValueError("not an independent set matching")
    f=[sum(a*b for a,b in zip(coeff,x)) for x in xs]
    labels=[(tuple(x[i] for i in range(N) if i not in S),tuple(x[i]+x[j] for i,j in pairs)) for x in xs]
    mean=conditional(f,labels,p);res=[a-b for a,b in zip(f,mean)]
    return dot(res,res,p),dot(center(f,p),center(f,p),p)

def block_scale(N):
    if N<16:raise ValueError("asymptotic scale only")
    # floor(N^(3/4)) with exact integer operations
    l=isqrt(isqrt(N**3))
    return l,F(l,N),F(1,l)
