"""WP56 finite observable-algebra closure, exact rational regression tools."""
from fractions import Fraction as F
from math import comb

def mv(P,v):
    return [sum(F(a)*b for a,b in zip(row,v)) for row in P]

def inner(pi,x,y):
    return sum(p*a*b for p,a,b in zip(pi,x,y))

def project(pi,labels,f):
    masses={};sums={}
    for p,l,v in zip(pi,labels,f):
        masses[l]=masses.get(l,F(0))+p;sums[l]=sums.get(l,F(0))+p*v
    return [sums[l]/masses[l] for l in labels]

def validate(P,pi,labels):
    n=len(pi)
    if n<1 or len(labels)!=n or len(P)!=n or sum(pi)!=1 or min(pi)<=0:
        raise ValueError("invalid state law")
    if any(len(row)!=n or sum(row)!=1 or min(row)<0 for row in P):
        raise ValueError("invalid stochastic matrix")
    if any(pi[i]*P[i][j]!=pi[j]*P[j][i] for i in range(n) for j in range(n)):
        raise ValueError("not reversible")

def defect(P,pi,labels,f):
    validate(P,pi,labels)
    f=list(map(F,f))
    if len(f)!=len(pi) or project(pi,labels,f)!=f:raise ValueError("not retained")
    tf=mv(P,f);st=project(pi,labels,tf)
    leak=inner(pi,[a-b for a,b in zip(tf,st)],[a-b for a,b in zip(tf,st)])
    gap=inner(pi,f,mv(P,tf))-inner(pi,st,st)
    return leak,gap

def reset(P,pi,labels):
    validate(P,pi,labels)
    # lifted P_conditional P P_conditional; resamples hidden fibers at each end.
    n=len(pi)
    cols=[project(pi,labels,mv(P,project(pi,labels,[F(j==k) for j in range(n)]))) for k in range(n)]
    return [list(row) for row in zip(*cols)]

def toy():
    # One eigenfunction with three values, but its entire algebra does not close.
    P=[[F(1,2),0,F(1,4),F(1,4)],[0,0,F(1,2),F(1,2)],
       [F(1,4),F(1,2),F(1,4),0],[F(1,4),F(1,2),0,F(1,4)]]
    return P,[F(1,4)]*4,[0,0,1,2]

def word_prob(P,pi,labels,word,gaps=None):
    if not word:return F(1)
    if gaps is None:gaps=[1]*(len(word)-1)
    if len(gaps)!=len(word)-1 or any(type(t) is not int or t<0 for t in gaps):
        raise ValueError("invalid gap")
    f=[F(l==word[-1]) for l in labels]
    for label,t in zip(reversed(word[:-1]),reversed(gaps)):
        for _ in range(t):f=mv(P,f)
        f=[v*(l==label) for v,l in zip(f,labels)]
    return sum(p*v for p,v in zip(pi,f))

def reset_word(P,pi,labels,word,gaps):
    # At each SELECTED gap reset once, not at each microscopic step.
    validate(P,pi,labels)
    if len(gaps)!=len(word)-1 or any(type(t) is not int or t<0 for t in gaps):raise ValueError("invalid gap")
    f=[F(l==word[-1]) for l in labels]
    for label,t in zip(reversed(word[:-1]),reversed(gaps)):
        for _ in range(t):f=mv(P,f)
        f=[v*(l==label) for v,l in zip(project(pi,labels,f),labels)]
    return sum(p*v for p,v in zip(pi,f))

def matrix_spectral_trace(atoms,z1,z2,M):
    """Trace certificate for positive operator-valued inverse-energy atoms.
    The input trace masses are nonnegative; positivity of full matrices is
    an analytical hypothesis, not inferred from their traces.
    """
    atoms=[(F(x),F(w)) for x,w in atoms];z1,z2,M=map(F,(z1,z2,M))
    if not 0<z1<z2 or M<=1 or any(x<=0 or w<0 for x,w in atoms):raise ValueError("invalid spectrum")
    mid=sum((w for x,w in atoms if 1/M<=x<=M),F(0))
    gap=sum((w*x*(z2-z1)/((x+z1)*(x+z2)) for x,w in atoms),F(0))
    norm2=sum((w*x/(x+z1)**2 for x,w in atoms),F(0))
    lo=mid*min(x*(z2-z1)/((x+z1)*(x+z2)) for x in (1/M,M))
    return mid,gap,norm2,lo

def bilayer_pair(n,A):
    """Same complete cell counts AND exact M, distinct rate to a count fiber.
    Physical occupations. Site (0,0) double, (2,2) empty; target moves one
    lower-layer particle from (0,0) to upper-only cell (0,1).
    """
    A=F(A)
    if type(n) is not int or n<4 or n%2 or A<1:raise ValueError("invalid torus")
    m=n*n;D=0;j=1;E=2*n+2
    def cfg(s):
        x=[1]*m;y=[0]*m;x[E]=0;y[D]=1;x[s]=0;y[s]=1
        return tuple(x+y)
    def retained(x):return tuple(x[i]+x[i+m]-1 for i in range(m)),2*sum(x[:m])-m
    def neighbors(i):
        r,c=divmod(i,n)
        return ((r*n+(c+1)%n),(r*n+(c-1)%n),((r+1)%n*n+c),((r-1)%n*n+c))
    edges=[(i,i//n*n+(i+1)%n) for i in range(m)]+[(i,(i+n)%m) for i in range(m)]
    edges=edges+[(i+m,j+m) for i,j in edges]+[(i,i+m) for i in range(m)]
    physical_energy_edges=edges[:4*m]
    def weight(x):return A**sum(x[i]==x[j] for i,j in physical_energy_edges)
    x,y=cfg(n),cfg(2*n)
    target=list(x);target[D+m],target[j+m]=target[j+m],target[D+m]
    target=retained(target)
    def rate(x):
        total=F(0)
        for i,j in edges:
            if x[i]==x[j]:continue
            v=list(x);v[i],v[j]=v[j],v[i]
            if retained(v)==target:total+=weight(v)/(weight(x)+weight(v))
        return total
    if retained(x)!=retained(y) or sum(x)!=m or sum(y)!=m:raise ArithmeticError("fiber mismatch")
    # Uniform lower bound on probability of each configuration, from total partition.
    pmin=1/(F(comb(2*m,m))*A**(4*m))
    return retained(x),target,rate(x),rate(y),pmin
