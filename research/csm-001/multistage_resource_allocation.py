"""Two-stage Gaussian allocation and finite-stage orthogonal actuation reference.

Continuous Gaussian rate model; not a finite microscopic simulation.
"""
from math import exp, expm1, log, log1p, isfinite


def moments(chi, r1, r2, x, y, m):
    if not chi>0 or not 0<r1<1 or not 0<r2<1 or min(x,y,m)<0:
        raise ValueError("positive variance, decays in (0,1), nonnegative rates")
    p0=chi*(exp(-2*x)-expm1(-2*x)*exp(-2*m))
    p1=chi*(1-r1*r1)+r1*r1*p0
    pfull=chi*(1-r1*r1+r1*r1*exp(-2*x))
    v0=r2*r2*r1*r1*(chi-p0)
    v1=-r2*r2*p1*expm1(-2*y)
    d=x-.5*log(chi/p0)
    archival=x+.5*log1p(pfull/p1*expm1(2*y))
    return dict(P0=p0,P1=p1,V0=v0,V1=v1,D=max(0.,d),retained=x-d,
                acquisition=x+y,archival=archival,memory=m if x>0 else 0.)


def gramian(chi,r1,r2):
    return (chi*(1-r1*r1*r2*r2),chi*(1-r2*r2))


def actuation(chi,V,G,lam):
    if lam<0 or len(V)!=len(G) or any(g<=0 for g in G) or any(v<0 for v in V):
        raise ValueError("invalid variances, Gramians or multiplier")
    alpha=[2*g/(lam+2*g) for g in G]
    A=sum(a*a*v/(2*g) for a,v,g in zip(alpha,V,G))
    L=chi-sum((2*a-a*a)*v for a,v in zip(alpha,V))
    J=chi-sum(a*v for a,v in zip(alpha,V))
    return dict(alpha=alpha,A=A,L=L,J=J)


def feasible_x(i,b,d):
    if min(i,b,d)<0 or not all(isfinite(v) for v in (i,b,d)):
        raise ValueError("finite nonnegative budgets")
    return min(i,.5*log1p(exp(2*b)*expm1(2*d)))


def penalized(chi,r1,r2,i,b,d,lam):
    xmax=feasible_x(i,b,d)
    G=gramian(chi,r1,r2)
    a0,a1=actuation(chi,[0.,0.],G,lam)["alpha"]
    R=-r1*r1*expm1(-2*b)
    B=(a0-a1)*R
    A=a1*(1-R)*exp(-2*i)
    x=max(0.,min(xmax,.25*(log(B)-log(A)))) if B>0 else 0.
    p=moments(chi,r1,r2,x,i-x,b)
    return dict(x=x,y=i-x,lam=lam,**p,**actuation(chi,[p["V0"],p["V1"]],G,lam))


def hard_budget(chi,r1,r2,i,b,d,cap,allocation=None):
    """Optional fixed acquisition allocation for constrained comparison."""
    if cap<0 or not isfinite(cap):raise ValueError("finite nonnegative action budget")
    xmax=feasible_x(i,b,d)
    if allocation is not None and not 0<=allocation<=xmax:
        raise ValueError("infeasible fixed allocation")
    def solve(lam):
        if allocation is None:return penalized(chi,r1,r2,i,b,d,lam)
        x=allocation
        p=moments(chi,r1,r2,x,i-x,b)
        return dict(x=x,y=i-x,lam=lam,**p,
                    **actuation(chi,[p["V0"],p["V1"]],gramian(chi,r1,r2),lam))
    if cap==0 or i==0:
        p=moments(chi,r1,r2,0.,0.,b)
        return dict(x=0.,y=0.,lam=float("inf"),**p,
                    alpha=[0.,0.],A=0.,L=chi,J=chi)
    zero=solve(0.)
    if zero["A"]<=cap:return zero
    lo,hi=0.,1.
    while solve(hi)["A"]>cap:hi*=2
    for _ in range(80):
        mid=(lo+hi)/2
        if solve(mid)["A"]>cap:lo=mid
        else:hi=mid
    return solve(hi)


def interval_coefficients(g,lam):
    """Rows of coefficients v_l on the orthogonal innovations D_j."""
    if lam<0 or not g or min(g)<=0:raise ValueError("positive Gramians")
    G=[sum(g[j:]) for j in range(len(g))]
    return [[-2*g[l]/(lam+2*G[j]) if j<=l else 0
             for j in range(len(g))] for l in range(len(g))]
