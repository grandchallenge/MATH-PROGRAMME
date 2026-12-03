"""WP39 gap-free finite inverse energy from conditional flow and density closure."""
from fractions import Fraction as F
from itertools import product

def conditional_moments(ring,lam,d,L):
    """Exact q_L^2 mean and conditional table indexed by exterior bits/count.
    Polynomial count convolutions; L=N-1 permits the same exterior site twice.
    """
    N,K=ring.N,ring.K;lam,d=F(lam),F(d)
    if N%2 or K!=N//2 or L<3 or L%2==0 or L>=N or lam<=0:
        raise ValueError("invalid centered interval")
    h=L//2;p,q=lam.numerator,lam.denominator
    out={};moment=F(0);mass=F(0);scale=2*d.denominator
    for a,b in product((0,1),repeat=2):
        numerator=[0]*(L+2)
        for x,y,z in product((0,1),repeat=3):
            w=F(int(x+y+z>=2))-F(1,2)-d*(F(y)-F(1,2))
            if not w:continue
            edge=int(w*scale)*(p if x*y else q)*(p if y*z else q)
            U=ring.paths[a][h][x];V=ring.paths[z][h][b]
            for i,u in enumerate(U):
                if not u:continue
                for j,v in enumerate(V):
                    if v:numerator[i+j+y+z]+=edge*u*v
        Z=ring.paths[a][L+1][b]
        G=ring.paths[b][N-L-1][a]
        for k in range(L+1):
            n=k+b;den=Z[n]
            if not den:continue
            val=F(numerator[n],scale*den);out[a,b,k]=val
            if 0<=K-n<len(G):
                prob=F(den*G[K-n],ring.z);mass+=prob;moment+=prob*val*val
    if mass!=1:raise ArithmeticError("fiber masses do not sum to one")
    return moment,out

def interval_gap(L,lam,cos_bounds):
    """Uniform exclusion comparison; no unknown global spectral gap."""
    lam=F(lam)
    if L<2 or lam<=0:raise ValueError("invalid interval")
    R=max(lam,1/lam)
    return 2*(1-cos_bounds(2*L,1)[1])/((1+R)*R**(L//2+2))

def close_density(normU,a,N,k,root,mu,cos_bounds,sqrt_bounds):
    """W=U+aF and GF=-2 omega(D F+c W); exact density absorption."""
    a,root,mu,normU=map(F,(a,root,mu,normU))
    if N<6 or N%2 or not 1<=k<N/4 or root<=0 or min(normU,mu)<0:
        raise ValueError("invalid closure")
    lam=root*root;D=2/((1+root)*(1+lam));c=(1-lam)/(2*(1+lam))
    den=abs(1+a*c/D)
    if not den:return None
    omega_lo=1-cos_bounds(N,k)[1]
    if omega_lo<=0:return None
    # ||GF||_-1=sqrt(mu N omega); division by 2 omega D.
    return ((normU+abs(a)*sqrt_bounds(mu*N/omega_lo)[1]/(2*D))/den)**2

def flow_hierarchy(ring,root,lengths,frequencies,mu,reference,local,solve,sqrt_bounds):
    """Close at N-1 using exact small Poisson solves and larger fiber gaps."""
    N=ring.N;root=F(root);lam=root*root;d=1+2/(1+root)**2
    if not lengths or lengths[0]!=3 or lengths[-1]!=N-1 or any(a>=b for a,b in zip(lengths,lengths[1:])):
        raise ValueError("strict nested hierarchy ending at N-1 required")
    if any(not 1<=k<N/4 for k in frequencies):raise ValueError("invalid mode")
    var=None;prev=None;norm=F(0);rows=[]
    for L in lengths:
        new,table=conditional_moments(ring,lam,d,L)
        if L<=5:
            q,e=local.block_level(lam,d,L,prev,solve)
            energy=local.window_mean(ring,e,lam)
            for x,v in q.items():
                if v!=table[x[0],x[-1],sum(x[1:-1])]:raise ArithmeticError("conditional transfer mismatch")
            prev=L,q
        else:
            if var is None or var<new:raise ArithmeticError("tower variance violated")
            energy=(var-new)/interval_gap(L,lam,reference.cos_bounds)
        norm+=sqrt_bounds(N*(L-1)*energy)[1]
        rows.append((L,new,energy,norm))
        var=new
    # Opposite exterior bit b=1 forces count K-1. Complement symmetry.
    q1=table[1,1,N//2-1];q0=table[0,0,N//2]
    if q1!=-q0:raise ArithmeticError("complement symmetry violated")
    alpha=2*q1
    out={k:close_density(norm,alpha*(-1)**k,N,k,root,mu,reference.cos_bounds,sqrt_bounds) for k in frequencies}
    return out,rows,alpha

def dyadic_lengths(N):
    if N<8 or N%2:raise ValueError("even ring >=8 required")
    out=[3,5]
    while 2*out[-1]-1<N-1:out.append(2*out[-1]-1)
    if out[-1]!=N-1:out.append(N-1)
    return out

def refined_gap(L,lam,cos_bounds):
    """Alias documenting the local gap route."""
    return interval_gap(L,lam,cos_bounds)
