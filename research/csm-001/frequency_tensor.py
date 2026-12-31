"""WP47 frequency-aware strip damping and enclosed zero-cut bin correction."""
from fractions import Fraction as F
from functools import lru_cache
from math import gcd

def strip_geometry(N,modes,g,beta,sqrt_bounds,phase,up):
    """beta=0 retains the WP44 geometry; beta<10/21 uses a half strip."""
    beta=F(beta)
    if beta==0:return dict(g)
    if not 0<beta<F(10,21):raise ValueError("invalid strip scale")
    d=gcd(N,*(k for k,_ in modes));D2=2*sum((k//d)**2 for k,_ in modes)
    p=g['p'];M=g['M'];K=g['K'];D=sqrt_bounds(D2)[1];x=F(M,K)
    eps=up(phase.exp_upper((F(1,2)-F(21,20)*beta)*x))/(1-up(phase.exp_upper(x/2)))
    c=F(7,44)/D if g['special'] else F(175,2376*p)/D
    small=F(61,1024) if g['special'] else F(25,288*p)
    mean=min(small,c-eps)
    if mean<=0:return None
    T02=4*N*beta*beta*M*M/(p*D2)
    if p*T02<g['U2']:return None
    return dict(g,E=min(F(17,18)*N*mean,g['v']*N/(4*p)),T02=T02,mean=mean,alias=eps)

def spin_spectrum(row,cos_bounds):
    """Reuse exact cosine enclosures across all residues and spectral indices."""
    N=len(row)
    if N<2 or sum(row)!=0:raise ValueError("canonical spin covariance row required")
    @lru_cache(None)
    def cosine(k):return cos_bounds(N,k)
    @lru_cache(None)
    def spec(k):
        k=k%N
        if k==0:return F(0)
        z=F(0)
        for i,c in enumerate(row):
            l,h=cosine(min(k*i%N,(-k*i)%N))
            z+=c*(h if c>=0 else l)
        return max(F(0),z)
    return spec

def pair_spectral(N,spec,sqrt_bounds):
    """Exact harmonic coefficients of cubic tensors for first/second cosine.
    spec(k) must upper-bound the nonnegative spin covariance spectrum.
    Half-filling kills the constant harmonic exactly.
    """
    if N<=12 or N%2:raise ValueError("invalid pair size")
    S=[F(0)]+[F(spec(k)) for k in range(1,7)]
    if min(S)<0:raise ValueError("negative spectral enclosure")
    def var(weights):return 4*sum(F(c*c,16)*S[k] for k,c in weights)/N**2
    vv=[var([(1,3),(3,1)]),var([(2,2),(4,1)]),
        var([(1,2),(3,1),(5,1)]),var([(2,3),(6,1)])]
    return vv,[sqrt_bounds(S[k])[1]/6 for k in (1,2)]

def bin_leading(N,spec,T02,sqrt_bounds,threshold,rect):
    """Enclose expected absolute signed masses of the smoothed zero-cut pair."""
    vv,mu=pair_spectral(N,spec,sqrt_bounds)
    s=[sqrt_bounds(z)[1] for z in vv];v=threshold.V
    j=threshold.J1/sqrt_bounds(T02)[0];m=1/sqrt_bounds(6*v)[0]
    z1,z2=(x+j for x in mu)
    quartic=abs(rect.L4)/N*(9*m*(z1+z2)/(v*v)+24*m*m*z1*z2/(v*v))
    cubic=rect.P3*(2*m*(s[0]+s[3])/v+12*m*m*(s[1]*z1+s[2]*z2)/v)
    # Weighted Gaussian L2 controls both global L1 and the outside tail.
    qglobal=abs(rect.L4)*sqrt_bounds(252)[1]/(v*v*N)
    cglobal=rect.P3*sqrt_bounds(6*(vv[0]+3*vv[1]+3*vv[2]+vv[3])/v**3)[1]
    return rect.up(quartic+cubic),rect.up(qglobal+cglobal)

def choose(N,modes,thresholds,S,spec,grid,betas,sqrt_bounds,phase,old,previous,pair,distinct,rect,threshold):
    """Return certificate with previous geometry included as beta=0.
    Optional spectral enclosure used only for first/second cosine zero cuts.
    """
    if len(thresholds)!=len(modes) or not grid or not betas:raise ValueError("invalid grid")
    thresholds=[tuple(map(F,cs)) for cs in thresholds];cuts=list(map(len,thresholds))
    if any(any(a>b for a,b in zip(cs,cs[1:])) for cs in thresholds):raise ValueError("unordered cuts")
    base=rect.prepare(N,modes,cuts,S,sqrt_bounds,phase,old,previous,pair,distinct)
    if base is None:return None
    const=[threshold.scalar_mass_constants(N,k,S,sqrt_bounds,phase,rect.up) for k,_ in modes]
    Ds=[pair.scalar_cdf(N,k,F(1,2),S,sqrt_bounds,phase,old,previous) for k,_ in modes]
    oldlead=rect.up(sum(threshold.tensor_leading(N,modes,S,sqrt_bounds,rect)))
    use_bin=spec is not None and modes==[(1,'c'),(2,'c')] and thresholds==[(F(0),),(F(0),)]
    best=None
    for beta in betas:
        geo=strip_geometry(N,modes,base[0],beta,sqrt_bounds,phase,rect.up)
        if geo is None:continue
        data=(geo,base[1],base[2],rect.up(phase.exp_upper(geo['E'])),*base[4:])
        cache={}
        for R,r,q in grid:
            R,r,q=map(F,(R,r,q))
            if not 0<r<R or not 0<q<=1:raise ValueError("invalid grid")
            if q not in cache:
                w=rect.width(data,q,sqrt_bounds,previous)
                cross=None if w is None else sum(threshold.cut_cost(c,w[0],S,z,D,sqrt_bounds,phase,rect.up)
                    for cs,z,D in zip(thresholds,const,Ds) for c in cs)
                lead=None if w is None or not use_bin else bin_leading(N,spec,w[0],sqrt_bounds,threshold,rect)
                cache[q]=(w,cross,lead)
            w,cross,lead=cache[q]
            if w is None:continue
            _,density,outside,_,_=rect.box_parts(data,w,R,r,sqrt_bounds,phase,previous)
            # The outside leading mass must be charged when integrating bins globally.
            bound=oldlead
            if lead is not None:
                local,global_=lead
                bound=min(bound,global_,local+global_*sqrt_bounds(min(F(1),outside/2))[1])
            z=(rect.up(bound),density,outside,cross)
            cost=min(F(2),sum(z)) if sum(cuts) else F(0)
            if best is None or cost<best[0]:best=(cost,R,r,q,F(beta),z,geo,w[0],lead)
    return best
