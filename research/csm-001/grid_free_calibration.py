"""WP49 finite grid-free adaptive transport (fresh scalar readings)."""
from fractions import Fraction as F
from math import factorial,comb

def derivative_l1(L,t,sqrt_bounds):
    t=F(t)
    if type(L) is not int or L<0 or not 0<t<=1:raise ValueError("invalid query contract")
    r=(2*t/3)/sqrt_bounds(t-t*t/9)[0]
    # E |He_j| <= sqrt(j!); E |He_1| = sqrt(2/pi) < sqrt(2/3).
    m=[F(1),sqrt_bounds(F(2,3))[1],sqrt_bounds(2)[1],sqrt_bounds(6)[1]]
    H=[F(1),F(0),F(0),F(0)]
    for _ in range(L):
        H=[sum(comb(p,j)*r**j*m[j]*H[p-j] for j in range(p+1)) for p in range(4)]
    return tuple(H[1:])

def budget(N,root,H,L,t,mu,energies,B,omega_lo,omega_hi,sqrt_bounds,eta):
    """Two quadratures per k; mode-indexed B is normalized bracket RMS.
    Energies upper-bound unaccelerated inverse Dirichlet norms.
    Return signed discrepancy components, continuum variance and rate included.
    """
    root,H,t,mu,eta=map(F,(root,H,t,mu,eta))
    K=len(energies);p=2*K
    if N%2 or not 1<=K<N/4 or root<=0 or H<0 or not 0<=mu<=1 or eta<0:raise ValueError("invalid physics")
    if len(B)!=p or any(len(row)!=p for row in B) or len(omega_lo)!=K or len(omega_hi)!=K:raise ValueError("invalid shape")
    if any(e<0 for e in energies) or any(b<0 for row in B for b in row) or any(not 0<lo<=hi for lo,hi in zip(omega_lo,omega_hi)):raise ValueError("invalid enclosure")
    D=2/((1+root)*(1+root*root));c=abs((1-root*root)/(2*(1+root*root)))
    chi=mu/(2*D);chi_inf=root/4
    A=[2*N*N*w*D for w in omega_hi];amin=min(2*N*N*w*D for w in omega_lo)
    d=[c*sqrt_bounds(2*w*e/(N*D))[1] for w,e in zip(omega_hi,energies)]
    # L2 of the supremum of the filtered source on the full physical interval.
    remote=sqrt_bounds(2*sum(x*x for x in d))[1]
    recent=5*sqrt_bounds(4*H*sum(a*x*x for a,x in zip(A,d)))[1]
    drift=remote+recent
    # Integrate the maximum normalized bracket across modes, before any test evaluation.
    bracket=sqrt_bounds(sum(b*b for row in B for b in row))[1]*(max(A)/amin+2*max(A)*H)
    J=sqrt_bounds(4*max(omega_hi)/N)[1]
    cubic=J*chi*(p+4*H*sum(A))
    # A_N/A_cont >= 1 - (pi k/N)^2/3; |e^-At-e^-Bt| <= relative rate error.
    rho=F(22,7)**2*K*K/(3*N*N)
    covariance=abs(chi-chi_inf)+chi_inf*rho/(1-rho)
    h1,h2,h3=derivative_l1(L,t,sqrt_bounds)
    parts=(eta,h1*drift,h2*bracket/2,h3*cubic/6,h2*covariance/2)
    return min(F(1),sum(parts)),parts,(h1,h2,h3),(drift,bracket,cubic,covariance)

def reference(N,K,H,L,Bcuts,root,m,flow,local,solve,phase,rect,freq,adaptive,e):
    """Exact pinned transfer + WP39 inverse energy; no full sector enumeration."""
    root=F(root);lam=root*root;D=2/((1+root)*(1+lam));d=1+2/(1+root)**2
    ring=m.PinnedRing(N,N//2,lam)
    mu=adaptive.mean_activity(ring,lam)
    # Activity covariance uses grouped four-site polynomials instead of repeated eight-pin enumeration.
    from itertools import product
    table={}
    for a,b,c,z in product((0,1),repeat=4):
        odds=lam**((z-a)*(b-c))
        table[a,b,c,z]=odds/(1+odds) if b!=c else F(0)
    row=local.window_covariance(ring,table,lam)
    spec=lambda k:m.spectrum_upper(row,k)
    modes=[(k,h) for k in range(1,K+1) for h in ('c','s')]
    B=[[e.sqrt_bounds(m.pair_variance(spec,j,k)/(4*D*D*N))[1] for k in modes] for j in modes]
    E,_,_=flow.flow_hierarchy(ring,root,flow.dyadic_lengths(N),range(1,K+1),mu,m,local,solve,e.sqrt_bounds)
    if any(x is None for x in E.values()):raise ValueError("terminal density closure unavailable")
    Srow=phase.spin_covariance(ring);S=freq.spin_spectrum(Srow,m.cos_bounds)
    rows=adaptive.physical_constants(N,K,S,mu,m.cos_bounds,e.sqrt_bounds)
    eta=adaptive.sensor_budget(N,K,Bcuts,rows,H,[1,2,4,8,16,32,64,128],e.sqrt_bounds,phase,rect.up,e.scalar_sensor_bound)[0]
    lo=[1-m.cos_bounds(N,k)[1] for k in range(1,K+1)]
    hi=[1-m.cos_bounds(N,k)[0] for k in range(1,K+1)]
    return budget(N,root,H,L,F(1,2),mu,[E[k] for k in range(1,K+1)],B,lo,hi,e.sqrt_bounds,eta)
