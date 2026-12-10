"""WP58: physical L-defect current witness and scale-uniform fast memory bounds."""
from fractions import Fraction as F
from math import isqrt

def motif_currents(A,mirror=False):
    """6x6 block, three upper particles, empty halo. Exact oriented x currents.
    Return column-resolved sum for the three active edge columns 1,2,3.
    Outside the block is irrelevant for these active bonds.
    """
    A=F(A)
    if A<1:raise ValueError("aligned bond weight >=1")
    bits={(2,2),(2,3),(3,3 if mirror else 2)}
    def nb(s):
        r,c=s
        return ((r+1,c),(r-1,c),(r,c+1),(r,c-1))
    out=[F(0)]*3
    for r in range(6):
        for c in range(5):
            i,j=(r,c),(r,c+1);x,y=i in bits,j in bits
            if x==y:continue
            d=sum(1-2*int((v in bits)==x) for v in nb(i) if v!=j)
            d+=sum(1-2*int((v in bits)==y) for v in nb(j) if v!=i)
            if not 1<=c<=3:raise ArithmeticError("motif leaves halo")
            out[c-1]+=F(A**d,1+A**d)*(int(x)-int(y))
    return tuple(out)

def block_constants(A,v,chi_upper,pure_phase=False):
    """Moment constants before dividing by chi. For pure_phase=True the
    stronger motif probability is asymptotic, using WP51 local convergence
    in its inherited ordered regime; no explicit onset size is claimed.
    """
    A,v,U=map(F,(A,v,chi_upper))
    if A<1024 or not 0<v<=U:raise ValueError("invalid certified physical regime")
    p=F(1,2**38)/A**8 if pure_phase else (1/(4*A**8))**36
    amax=F(20)
    c0=p/6400
    C3=F(324000)
    u=c0/2
    theta=u/(2*amax)
    mass=u*u/(4*C3*U)
    fraction=u*u/(4*C3*amax)
    return amax,c0,C3,u,theta,mass,fraction

def ceil_sqrt(x):
    x=F(x)
    if x<0:raise ValueError("negative radicand")
    k=isqrt(x.numerator//x.denominator)
    return k+(k*k*x.denominator<x.numerator)

def minimum_side(amax,c0,v):
    amax,c0,v=map(F,(amax,c0,v))
    if min(amax,c0,v)<=0:raise ValueError("positive bounds required")
    n=max(160,ceil_sqrt(2*amax*amax/(c0*v)))
    return n+n%2

def fast_mass_bound(u,C3,amax,n,z,chi=1):
    """Given moment bounds, rational lower certificate for the fast part."""
    u,C3,amax,z,chi=map(F,(u,C3,amax,z,chi))
    if min(u,C3,amax,z,chi)<=0 or type(n) is not int or n<1 or u*u>amax*C3:
        raise ValueError("inconsistent moment bounds")
    theta=u/(2*amax);mass=u*u/(4*C3*chi)
    rate=theta*n*n
    return rate,mass,mass*rate/(z+rate)

def trial_gain(u,C3,amax,n,z,chi=1):
    """g=-(u/(2C3))*R/n^2. Bound gain and norm squared (r^2<=sqrt(a*m3)).
    Use a rational upper Cauchy envelope max(amax,C3) for sqrt(amax*C3).
    """
    u,C3,amax,z=map(F,(u,C3,amax,z))
    if min(u,C3,amax,z,chi)<=0 or type(n) is not int or n<1:
        raise ValueError("invalid trial")
    t=u/(2*C3);D=max(amax,C3)
    return (2*t*u-t*t*(C3+z*D/n**2))/chi,t*t*D/(chi*n**2)

def split_moments(atoms,rate):
    """Exact regression oracle for inverse-energy weighted spectral atoms."""
    atoms=[(F(x),F(w)) for x,w in atoms];rate=F(rate)
    if rate<=0 or any(x<=0 or w<0 for x,w in atoms):raise ValueError("invalid atoms")
    return (sum(w for x,w in atoms),sum(x*w for x,w in atoms),
            sum(x*x*w for x,w in atoms),sum(w for x,w in atoms if x>=rate))


# WP58 fixed-support physical cell problem.
def local_swap_polynomial(shape, edge):
    """Integer monomial coefficients of D_0 on a translated occupation shape.

    Sites are (row, column, layer); translations preserve the layer label.
    No torus or equilibrium approximation is used in this local identity.
    """
    i,j=edge
    shifts={(v[0]-s[0],v[1]-s[1]) for v in edge for s in shape if v[2]==s[2]}
    out={}
    for dr,dc in shifts:
        p=tuple(sorted((r+dr,c+dc,l) for r,c,l in shape))
        q=tuple(sorted(j if s==i else i if s==j else s for s in p))
        if p==q:continue
        out[q]=out.get(q,0)+1
        out[p]=out.get(p,0)-1
    return {p:a for p,a in out.items() if a}


def local_derivative_rank(shapes, edges):
    """Exact rank of the joint swap-derivative map on a finite monomial list."""
    cols=[{(i,p):a for i,e in enumerate(edges)
           for p,a in local_swap_polynomial(s,e).items()} for s in shapes]
    pivots={}
    for col in cols:
        v={k:F(a) for k,a in col.items()}
        while v:
            k=min(v);a=v[k]
            if k not in pivots:
                pivots[k]={p:b/a for p,b in v.items()}
                break
            for p,b in pivots[k].items():
                v[p]=v.get(p,F(0))-a*b
                if not v[p]:del v[p]
    return len(pivots)


def chirality_cell_oracle(A):
    """Exact zero-wavevector one-stencil cell fit on the canonical 4x4 bilayer.

    The local corrector is the sum over layers of a reflection-odd L-triad
    chirality; the horizontal force is eta_j-eta_i, zero on other bonds.
    Factorized transformed layers and grouped rung moments avoid enumerating
    the full half-filled 32-bit sector. This is a finite cell objective,
    not the exact nonzero-wavevector projected resolvent.
    """
    from collections import defaultdict
    from math import lcm
    if type(A) is not int or A<1:raise ValueError("integer aligned weight required")
    m=16;size=1<<m
    def bit(x,i):return (x>>i)&1
    def at(r,c):return 4*(r%4)+(c%4)
    edges=[(i,at(i//4,i%4+1)) for i in range(m)]+[(i,(i+4)%m) for i in range(m)]
    nb=[[] for _ in range(m)]
    for i,j in edges:nb[i].append(j);nb[j].append(i)
    def flip(x,i):return sum(1-2*int(bit(x,i)==bit(x,j)) for j in nb[i])
    masks=[]
    for r in range(4):
        for c in range(4):
            a,b=at(r,c),at(r,c+1)
            for d in (-1,1):
                masks.append(((1<<a)|(1<<b)|(1<<at(r+d,c)),
                              (1<<a)|(1<<b)|(1<<at(r+d,c+1))))
    phi=[sum(int(x&p==p)-int(x&q==q) for p,q in masks) for x in range(size)]
    if any(phi[x]!=-phi[(size-1)^x] for x in range(size)):
        raise ArithmeticError("chirality must be particle-hole odd")
    weights=[A**sum(bit(x,i)==bit(x,j) for i,j in edges) for x in range(size)]
    counts=[0]*(m+1)
    for x,w in enumerate(weights):counts[x.bit_count()]+=w
    Z=sum(w*w for w in counts)
    rates={d:F(A)**d/(1+F(A)**d) for d in range(-8,9,2)}
    D=lcm(*(p.denominator for p in rates.values()))
    rr={d:int(D*p) for d,p in rates.items()}
    bare=cross=intra=0
    groups=defaultdict(lambda:[0,0,0])
    for x,w in enumerate(weights):
        k=x.bit_count();cw=counts[k]*w
        d0=flip(x,0);b0=bit(x,0)
        for j in (1,4):
            if b0==bit(x,j):continue
            rate=rr[d0+flip(x,j)-2]
            delta=phi[x^(1<<0)^(1<<j)]-phi[x]
            h=bit(x,j)-b0 if j==1 else 0
            bare+=cw*rate*h*h
            cross+=cw*rate*h*delta
            intra+=cw*rate*delta*delta
        delta=phi[x^1]-phi[x]
        row=groups[k,b0,d0]
        row[0]+=w;row[1]+=w*delta;row[2]+=w*delta*delta
    rung=0
    for (k,b,d),(w,u,v) in groups.items():
        for h in range(-4,5,2):
            W,U,V=groups.get((k,b,h),(0,0,0))
            rung+=rr[d+h]*(v*W+w*V-2*u*U)
    j0,c,mi,mr=F(bare,Z*D),F(cross,Z*D),F(intra,Z*D),F(rung,2*Z*D)
    M=mi+mr
    if M<=0:raise ArithmeticError("degenerate chirality")
    return j0,c,mi,mr,-c/M,j0-c*c/M


def canonical_collective_oracle(A):
    """Exact 4x4 canonical characteristic and cubic jump-form checks.

    Y is the integer first axial cosine sum of one transformed layer;
    F=Y1-Y2. H is the full microscopic bilayer positive generator.
    Rungs have zero jump on F, so their contribution to this specific
    Dirichlet pairing vanishes (not their contribution to current evolution).
    """
    from math import lcm
    if type(A) is not int or A<1:raise ValueError("integer aligned weight required")
    m=16
    b=[(1,0,-1,0)[i%4] for i in range(m)]
    edges=[(i,4*(i//4)+(i+1)%4) for i in range(m)]
    edges += [(i,(i+4)%m) for i in range(m)]
    nb=[[] for _ in range(m)]
    for i,j in edges:
        nb[i].append(j);nb[j].append(i)
    rates={d:F(A)**d/(1+F(A)**d) for d in range(-8,9,2)}
    D=lcm(*(p.denominator for p in rates.values()))
    rr={d:int(D*p) for d,p in rates.items()}
    # count, Y^2, Y^4, Y*HY, Y^3*HY, 2Gamma, 2Gamma*Y^2,
    # even and odd Y counts; HY and 2Gamma scaled by D.
    rows=[[0]*9 for _ in range(m+1)]
    def bit(x,i):return (x>>i)&1
    for x in range(1<<m):
        bits=[bit(x,i) for i in range(m)]
        w=A**sum(bits[i]==bits[j] for i,j in edges)
        y=sum(v*h for v,h in zip(b,bits))
        flips=[sum(1-2*int(bits[i]==bits[j]) for j in nb[i]) for i in range(m)]
        hy=activity=0
        for i,j in edges[:m]:
            if bits[i]==bits[j]:continue
            rate=rr[flips[i]+flips[j]-2]
            hy+=rate*(b[i]-b[j])*(bits[i]-bits[j])
            activity+=rate
        row=rows[x.bit_count()]
        vals=(1,y*y,y**4,y*hy,y**3*hy,activity,activity*y*y)
        for i,v in enumerate(vals):row[i]+=w*v
        row[7+(y%2)]+=w
    Z=sum(w*w for w,*_ in rows)
    second=F(sum(2*w*y2 for w,y2,*_ in rows),Z)
    fourth=F(sum(2*w*y4+6*y2*y2 for w,y2,y4,*_ in rows),Z)
    energy=F(sum(2*w*c1 for w,y2,y4,c1,*_ in rows),Z*D)
    cubic=F(sum(2*w*c3+6*c1*y2 for w,y2,y4,c1,c3,*_ in rows),Z*D)
    gamma_y2=F(sum(w*gy2+g*y2 for w,y2,y4,c1,c3,g,gy2,*_ in rows),Z*D)
    fourth_jump=F(sum(2*w*g for w,y2,y4,c1,c3,g,*_ in rows),Z*D)
    # Squared conditional characteristic at theta=pi (Y integer),
    # versus direct count-equal parity pairing.
    char_sq=F(sum((ev-od)**2 for *_,ev,od in rows),Z)
    char_pairs=F(sum(ev*ev+od*od-2*ev*od for *_,ev,od in rows),Z)
    return (second,fourth,energy,cubic,gamma_y2,fourth_jump,
            char_sq,char_pairs,cubic-energy*fourth/second)


# WP58 conditional block equilibration and physical interface flux.
def block_comparison_constant(A,b):
    """Uniform conditional microscopic Poincare constant of Section 11."""
    if type(b) is not int or b<1 or type(A) is not int or A<1:
        raise ValueError("integer aligned weight and positive block side")
    V=2*b*b
    return 4*V**4*(1+A**8)*A**(4*V)


def finite_conditional_block(A,b,count,boundary):
    """Exact square bilayer block with frozen one-cell halo.

    boundary(r,c,l) is a bit on an exterior intralayer nearest neighbor.
    Returns states, probabilities and reversible internal swap rates.
    Small-block validation only; exponential enumeration.
    """
    from itertools import combinations
    if type(A) is not int or A<1 or type(b) is not int or not 1<=b<=2:
        raise ValueError("small exact block only")
    sites=[(r,c,l) for r in range(b) for c in range(b) for l in (0,1)]
    V=len(sites)
    if type(count) is not int or not 0<=count<=V:
        raise ValueError("invalid physical count")
    index={s:i for i,s in enumerate(sites)}
    bonds=[];halo=[]
    for i,(r,c,l) in enumerate(sites):
        for s in ((r+1,c,l),(r-1,c,l),(r,c+1,l),(r,c-1,l)):
            if s in index:
                if i<index[s]:bonds.append((i,index[s]))
            else:
                bit=boundary(*s)
                if bit not in (0,1):raise ValueError("boundary must be binary")
                halo.append((i,bit))
    swaps=bonds+[(index[(r,c,0)],index[(r,c,1)])
                 for r in range(b) for c in range(b)]
    states=[sum(1<<i for i in s) for s in combinations(range(V),count)]
    def bit(x,i):return (x>>i)&1
    def aligned(x):
        return sum(bit(x,i)==bit(x,j) for i,j in bonds)+sum(bit(x,i)==h for i,h in halo)
    weights={x:A**aligned(x) for x in states};total=sum(weights.values())
    pi={x:F(w,total) for x,w in weights.items()}
    rates={}
    for x in states:
        for i,j in swaps:
            if bit(x,i)==bit(x,j):continue
            y=x^(1<<i)^(1<<j)
            rates[x,y]=F(weights[y],weights[x]+weights[y])
    return sites,states,pi,rates


def finite_block_path_certificate(states,pi,rates):
    """Exact canonical path congestion; upper bound on inverse spectral gap."""
    from collections import deque
    adj={x:[] for x in states}
    for (x,y),c in rates.items():
        if c>0:adj[x].append(y)
        if pi[x]*c!=pi[y]*rates[y,x]:
            raise ArithmeticError("detailed balance failed")
    load={}
    for i,x in enumerate(states):
        pred={x:None};dist={x:0};queue=deque([x])
        while queue:
            u=queue.popleft()
            for v in adj[u]:
                if v not in pred:
                    pred[v]=u;dist[v]=dist[u]+1;queue.append(v)
        if len(pred)!=len(states):raise ArithmeticError("disconnected block")
        for y in states[i+1:]:
            w=pi[x]*pi[y]*dist[y]
            v=y
            while v!=x:
                u=pred[v];edge=tuple(sorted((u,v)))
                load[edge]=load.get(edge,F(0))+w
                v=u
    return max((w/(pi[x]*rates[x,y]) for (x,y),w in load.items()),default=F(0))


def coarse_interface_oracle(states,pi,rates,coarse,W):
    """Exact flux on an arbitrary partition of a finite reversible block.

    The microscopic drift is calculated independently of the coarse flux;
    the projected residual uses the microscopic equilibrium measure.
    """
    mass={};direct={};flux={}
    for x in states:
        s=coarse(x)
        mass[s]=mass.get(s,F(0))+pi[x]
    for (x,y),c in rates.items():
        s,t=coarse(x),coarse(y)
        v=pi[x]*c*(W(y)-W(x))
        direct[s]=direct.get(s,F(0))-v
        if s!=t:flux[s,t]=flux.get((s,t),F(0))+v
    drift={s:direct.get(s,F(0))/p for s,p in mass.items()}
    divergence={s:-sum(v for (u,_),v in flux.items() if u==s)/p
                for s,p in mass.items()}
    return mass,drift,divergence,flux


def coarse_lift_oracle(A):
    """Exact finite physical Gram/source identities and variational lower bound.

    A 2x2 frozen-boundary bilayer, one particle, rational lazy physical
    transition powers in place of exponentials. The identities use only
    self-adjointness and commutation, shared by the physical semigroup.
    This is an algebraic check, not a simulation of the asymptotic regime.
    """
    sites,states,pi,rates=finite_conditional_block(
        A,2,1,lambda r,c,l:int(r<0 and c==0 and l==0))
    N=len(states);p=[pi[x] for x in states]
    index={x:i for i,x in enumerate(states)}
    zeta=F(1,2);eps=F(1,16)
    def add(u,v):return [a+b for a,b in zip(u,v)]
    def mul(a,u):return [a*b for b in u]
    def inner(u,v):return sum(a*b*w for a,b,w in zip(u,v,p))
    def H(u):
        out=[F(0)]*N
        for (x,y),c in rates.items():
            i,j=index[x],index[y]
            out[i]+=c*(u[i]-u[j])
        return out
    def S(u,t):
        for _ in range(t):u=add(u,mul(F(-1,8),H(u)))
        return u
    one=[F(1)]*N
    left=sum(1<<i for i,(_,c,_) in enumerate(sites) if c==0)
    Z=[F(2*(x&left).bit_count()-1) for x in states]
    Z=add(Z,mul(-inner(one,Z),one))
    chi=inner(Z,Z)
    def P(u):return add(mul(inner(one,u),one),mul(inner(Z,u)/chi,Z))
    def Q(u):return add(u,mul(-1,P(u)))
    def M(u):return add(H(u),mul(zeta,u))
    # Coarse information: left column total and right column physical bits.
    right=((1<<len(sites))-1)^left
    labels=[((x&left).bit_count(),x&right) for x in states]
    ids=sorted(set(labels))
    indicators=[[F(label==s) for label in labels] for s in ids]
    def K(u):
        out=[F(0)]*N
        for h in indicators:out=add(out,mul(inner(h,u)/inner(h,h),h))
        return out
    def J(h):return Q(S(h,1))
    SZ=S(Z,3);c=inner(Z,SZ)/chi
    g=Q(SZ);W=add(Z,g);d=inner(Z,H(W))/chi
    r=add(Q(H(W)),mul(zeta,g))
    direct_source=K(S(r,1))
    # Exact analog of the D'(t) formula with -H S^t in place of derivative.
    kernel_source=K(add(add(H(S(Z,4)),mul(1-c,H(S(Z,1)))),
                        add(mul(-d,S(Z,1)),mul(zeta,add(S(Z,4),mul(-c,S(Z,1)))))))
    def gram_direct(h,k):return inner(J(h),M(J(k)))+eps*inner(h,k)
    def gram_kernel(h,k):
        u,v=S(h,1),S(k,1)
        pu,pv=P(u),P(v)
        return (inner(h,M(S(k,2)))-inner(pu,M(v))-inner(u,M(pv))
                +inner(pu,M(pv))+eps*inner(h,k))
    G=[[gram_direct(h,k) for k in indicators] for h in indicators]
    Gk=[[gram_kernel(h,k) for k in indicators] for h in indicators]
    if G!=Gk:raise ArithmeticError("coarse Gram identity failed")
    def solve(A,b):
        a=[list(row)+[v] for row,v in zip(A,b)]
        n=len(a)
        for i in range(n):
            pivot=next(j for j in range(i,n) if a[j][i])
            a[i],a[pivot]=a[pivot],a[i]
            v=a[i][i];a[i]=[u/v for u in a[i]]
            for j in range(n):
                if j!=i:
                    v=a[j][i]
                    a[j]=[x-v*y for x,y in zip(a[j],a[i])]
        return [row[-1] for row in a]
    s=[inner(r,J(h)) for h in indicators]
    if s!=[inner(direct_source,h) for h in indicators]:
        raise ArithmeticError("source pairing failed")
    coarse=sum(a*b for a,b in zip(s,solve(G,s)))
    # Full compressed inverse, extended positively on the retained subspace.
    columns=[]
    for i in range(N):
        u=[F(j==i) for j in range(N)]
        columns.append(add(Q(H(Q(u))),mul(zeta,u)))
    matrix=[list(row) for row in zip(*columns)]
    full=inner(r,solve(matrix,r))
    return full,coarse,direct_source,kernel_source


def dilute_transport_bounds(A,n,z1=1,z2=5):
    """Exact rational bounds from the WP58 dilute-sector theorem.

    Returns observable-tail upper bound, diffusive exit bound, and
    response-gap upper bound. No extrapolation outside the proven domain.
    """
    A,z1,z2=map(F,(A,z1,z2))
    if A<1024 or type(n) is not int or n<8 or n%2 or not 0<z1<z2:
        raise ValueError("invalid dilute transport contract")
    m=n*n
    def bad(t):
        x=F(t)/A
        s4=m*x**4
        sp=2*m*x**6+F(4*m,3)*(3*x)**8/(1-3*x)
        if s4+sp>=1:
            raise ValueError("dilute contour bound not applicable")
        return 2*(sp+s4*s4/2)/(1-s4-sp)
    q=2*A**8*bad(1)*bad(2)/m**2
    if q>=1:
        raise ValueError("observable tail bound is vacuous")
    k=m*(m*A**-8+8*A**-4)
    gap=(k+q*(z2+20))/(1-q)+20*q*(z1+20)/z1
    return q,k,gap


def one_pair_physical_oracle(A,n):
    """Direct exact heat-bath rates for every relative one-pair position.

    Translation fixes one defect at the origin. Calculate actual rung
    creation exits and isolated intralayer swap rates from alignment changes.
    The Fourier jump identity is checked separately using shift polynomials.
    """
    A=F(A)
    if A<1 or type(n) is not int or n<8 or n%2:
        raise ValueError("invalid one-pair contract")
    sites=[(i,j) for i in range(n) for j in range(n)]
    origin=(0,0)
    def nb(p):
        i,j=p
        return (((i+1)%n,j),((i-1)%n,j),(i,(j+1)%n),(i,(j-1)%n))
    def rate(d):return A**d/(1+A**d)
    def flip_delta(site,defect):
        return sum(1-2*int((v==defect)==(site==defect)) for v in nb(site))
    def swap_delta(site,target):
        # Single minority at site; target majority. Exclude shared bond.
        return (sum(1-2*int(v==site) for v in nb(site) if v!=target)
                +sum(1-2*int(v!=site) for v in nb(target) if v!=site))
    maximum=F(0);count=0
    for other in sites:
        exits=F(0)
        for site in sites:
            x=site==origin;y=site==other
            if x!=y:continue # physical rung inactive
            r=rate(flip_delta(site,origin)+flip_delta(site,other))
            if x:
                # Annihilation only if positions coincide; F is identically zero.
                if origin!=other:raise ArithmeticError("invalid annihilation")
            else:exits+=r
        maximum=max(maximum,n*n*exits)
        # Polynomial coefficient vector of H F in the horizontal Fourier
        # character, with exponent modulo n. F = X^other_col - 1.
        from collections import defaultdict
        lhs=defaultdict(F);rhs=defaultdict(F)
        for site,sign in ((origin,-1),(other,1)):
            for target in nb(site):
                r=rate(swap_delta(site,target))
                if r!=F(1,2):raise ArithmeticError("isolated move not symmetric")
                lhs[site[1]]+=sign*r
                lhs[target[1]]-=sign*r
            for shift,w in ((0,F(1)),(1,F(-1,2)),(-1,F(-1,2))):
                rhs[(site[1]+shift)%n]+=sign*w
        if dict((k,v) for k,v in lhs.items() if v)!=dict((k,v) for k,v in rhs.items() if v):
            raise ArithmeticError("one-pair Fourier eigenvalue identity failed")
        count+=1
    return count,maximum
