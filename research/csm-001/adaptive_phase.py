"""WP48 adaptive scalar half-reveal sensor: pathwise cubic harmonic budget."""
from fractions import Fraction as F
from itertools import product
from math import gcd

def mean_activity(ring,lam):
    lam=F(lam)
    if lam<=0:raise ValueError("positive interaction")
    z=F(0)
    for a,b,c,d in product((0,1),repeat=4):
        if b==c:continue
        odds=lam**((d-a)*(b-c))
        z+=F(ring.partition(dict(enumerate((a,b,c,d)))),ring.z)*odds/(1+odds)
    return z

def physical_constants(N,K,spec,mu,cos_bounds,sqrt_bounds):
    mu=F(mu)
    if N%2 or not 1<=K<=N//32 or not 0<=mu<=1:
        raise ValueError("half-filled long-orbit, fixed bandwidth contract")
    rows=[]
    for k in range(1,K+1):
        sk,s3=F(spec(k)),F(spec(3*k))
        if min(sk,s3)<0:raise ValueError("nonnegative spectrum")
        w=1-cos_bounds(N,k)[0];w3=1-cos_bounds(N,3*k)[0]
        G=8*N*N*(9*w+w3)
        J=4*(3*sqrt_bounds(w)[1]+sqrt_bounds(w3)[1])/sqrt_bounds(N)[0]
        rows.append((9*sk+s3,G,mu*G,J))
    return rows

def phase_max(N,rows,H,grids,sqrt_bounds,phase,up):
    """E sup_{s<=H,k,c/s}|3 Z_k +/- Z_3k|, no menu count."""
    H=F(H);K=len(rows)
    if H<0 or not K or not grids or any(x<0 for row in rows for x in row):
        raise ValueError("invalid path budget")
    S=2*sum(row[0] for row in rows);meanG=2*sum(row[2] for row in rows)
    G=max(row[1] for row in rows);J=max(row[3] for row in rows)
    cap=sqrt_bounds(10*N)[1]
    initial=sqrt_bounds(S)[1]
    best=(min(cap,initial+F(5,2)*sqrt_bounds(H*meanG)[1]),0)
    for n in grids:
        if type(n) is not int or n<1:raise ValueError("positive grid count")
        ell=1+phase.log_upper(8*K*n)
        bound=sqrt_bounds((n+1)*S)[1]+3*sqrt_bounds(G*H*ell/n)[1]+3*J*ell
        if bound<best[0]:best=(bound,n)
    return up(best[0]),best[1],up(cap)

def scalar_parts(N,k,A,sqrt_bounds,phase,up):
    """Upper on E max of conditional CDF bounds with common phase envelope A."""
    A=F(A);M=N//gcd(N,k)
    if N%2 or not 1<=k<N/4 or M<32 or A<0:raise ValueError("invalid mode/orbit")
    T=sqrt_bounds(2*N)[0]*M/3
    # Esseen low-frequency integrals at a=1/5, with pi>3.
    return tuple(map(up,(F(15,32*N),F(7,324*N)*A,
        F(1,5)/(N*sqrt_bounds(N)[0]),
        F(4,3)*phase.exp_upper(F(N,13))*phase.log_upper(F(2*M,3)),5/T)))

def sensor_budget(N,K,B,rows,H,grids,sqrt_bounds,phase,up,old):
    if len(rows)!=K or type(B) is not int or B<0:raise ValueError("invalid cuts/bandwidth")
    A,n,cap=phase_max(N,rows,H,grids,sqrt_bounds,phase,up)
    parts=[scalar_parts(N,k,A,sqrt_bounds,phase,up) for k in range(1,K+1)]
    per=2*max(map(sum,parts))
    uniform=2*max(sum(scalar_parts(N,k,cap,sqrt_bounds,phase,up)) for k in range(1,K+1))
    return min(F(2),B*per,old(N,B,F(1,2))),A,n,per,min(F(2),B*uniform),parts

def reference(N,K,B,H,root,grids,m,phase,e,rect,frequency):
    ring=m.PinnedRing(N,N//2,F(root)**2)
    row=phase.spin_covariance(ring)
    spec=frequency.spin_spectrum(row,m.cos_bounds)
    mu=mean_activity(ring,F(root)**2)
    rows=physical_constants(N,K,spec,mu,m.cos_bounds,e.sqrt_bounds)
    return sensor_budget(N,K,B,rows,H,grids,e.sqrt_bounds,phase,rect.up,e.scalar_sensor_bound),mu,rows

def score_moments(L,pmax,r2):
    """Second-moment envelope for ordered Gaussian likelihood derivative tensors."""
    from math import comb, factorial
    r2=F(r2)
    if type(L) is not int or L<0 or type(pmax) is not int or pmax<0 or r2<0:
        raise ValueError("invalid score envelope")
    A=[F(1)]+[F(0)]*pmax
    for _ in range(L):
        A=[sum(comb(p,j)**2*factorial(j)*r2**j*A[p-j] for j in range(p+1))
           for p in range(pmax+1)]
    return tuple(A)

def score_bounds(L,t,sqrt_bounds):
    """Dimension/menu-independent Frobenius derivative bounds of bounded tests."""
    from math import factorial
    t=F(t)
    if type(L) is not int or L<0 or not 0<t<=1:raise ValueError("invalid likelihood contract")
    r2=(2*t/3)**2/(t-t*t/9)
    return tuple(sqrt_bounds(factorial(p)*(L*r2)**p)[1] for p in (1,2,3))

def integrated_power_budget(ell,half_reveal=True):
    """WP48 grid exponents, direct likelihood derivatives; log factor separate."""
    ell=F(ell)
    if not 0<=ell<F(1,4):raise ValueError("proved depth regime is 0<=ell<1/4")
    a=(1-ell)/3
    return a,{
        "sensor": (1 if half_reveal else F(1,2))-ell,
        "rounding": (a-ell)/2,
        "jump_modulus": F(3,2)-ell/2,
        "drift": (1-a-ell)/2,
        "bracket": F(1,2)-a-ell,
        "cubic": F(3,2)*(1-a-ell),
        "continuum": 2-a-ell,
    }
