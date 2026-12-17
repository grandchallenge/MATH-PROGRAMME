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


def local_collision_current(A,bits):
    """Exact 8-bit oriented horizontal current, quadratic part, remainder.

    Ordering: left endpoint, right endpoint, three other neighbors of
    left, three other neighbors of right. Independent before/after
    alignment count supplies the actual heat-bath probability.
    """
    A=F(A)
    if A<1 or len(bits)!=8 or any(v not in (0,1) for v in bits):
        raise ValueError("invalid local collision contract")
    x,y=bits[:2];a,b=sum(bits[2:5]),sum(bits[5:])
    before=sum(v==x for v in bits[2:5])+sum(v==y for v in bits[5:])
    after=sum(v==y for v in bits[2:5])+sum(v==x for v in bits[5:])
    d=after-before
    J=(x-y)*A**d/(1+A**d)
    alpha=(A**2-1)/(2*(A**2+1))
    P=(x+y)*(b-a)
    psi=J-F(x-y,2)-alpha*P
    mask=min(sum(bits),8-sum(bits))
    return J,P,psi,mask


def binary_row_identity(n,occupied):
    """Independent evaluation of both quadratic row polynomials."""
    if n<5:raise ValueError("stencil aliases on small torus")
    def t(r,c):return int((r%n,c%n) in occupied)
    p=[];v=[]
    for c in range(n):
        p.append(sum((t(r,c)+t(r,c+1))*
                     (t(r,c+2)+t(r+1,c+1)+t(r-1,c+1)
                      -t(r,c-1)-t(r+1,c)-t(r-1,c))
                     for r in range(n)))
        v.append(sum(t(r,c-1)*t(r,c+1)+t(r,c-1)*t(r,c)
                     +t(r,c)*t(r,c+1)
                     +t(r,c)*(t(r+1,c)+t(r-1,c))
                     for r in range(n)))
    return p,[v[(c+1)%n]-v[c] for c in range(n)]


def direct_collision_energy_oracle(A,threshold):
    """Exact finite physical mask, full compressed inverse and energy bound.

    Frozen 2x2 bilayer, two particles, asymmetrical fixed halo.
    Positive microscopic generator (no diffusive rescaling needed).
    All inverses use the original full generator, not a masked process.
    """
    if threshold not in (2,3):raise ValueError("invalid collision threshold")
    def halo(r,c,l):return int((r+c+l)%3==0)
    sites,states,pi,rates=finite_conditional_block(A,2,2,halo)
    N=len(states);index={s:i for i,s in enumerate(sites)}
    def bit(x,r,c,l):
        return (x>>index[(r,c,l)])&1 if (r,c,l) in index else halo(r,c,l)
    def mask(x,y):
        changed=[sites[i] for i in range(len(sites)) if (x^y)>>i&1]
        (r,c,l),(r2,c2,l2)=changed
        if r!=r2 or l!=l2:return False
        a,b=sorted((c,c2))
        stencil=[(r,a),(r,b),(r,a-1),(r+1,a),(r-1,a),
                 (r,b+1),(r+1,b),(r-1,b)]
        k=sum(bit(x,rr,cc,l) for rr,cc in stencil)
        return min(k,8-k)>=threshold
    masked={(x,y):c for (x,y),c in rates.items() if mask(x,y)}
    if any((y,x) not in masked for x,y in masked):
        raise ArithmeticError("mask is not reversible")
    idx={x:i for i,x in enumerate(states)};p=[pi[x] for x in states]
    def inner(u,v):return sum(a*b*w for a,b,w in zip(u,v,p))
    def H(u,edges):
        out=[F(0)]*N
        for (x,y),c in edges.items():out[idx[x]]+=c*(u[idx[x]]-u[idx[y]])
        return out
    one=[F(1)]*N
    Z=[F(sum(((x>>i)&1)*(1-2*c) for i,(_,c,_) in enumerate(sites))) for x in states]
    mean=inner(one,Z);Z=[v-mean for v in Z];chi=inner(Z,Z)
    def P(u):
        a,b=inner(one,u),inner(Z,u)/chi
        return [a+b*v for v in Z]
    def Q(u):return [a-b for a,b in zip(u,P(u))]
    source=Q(H(Z,masked));energy=inner(Z,H(Z,masked))
    # Add identity on the two removed directions to make a full invertible
    # matrix, which agrees with the compressed operator on Q.
    cols=[]
    for i in range(N):
        u=[F(j==i) for j in range(N)]
        cols.append([a+b for a,b in zip(Q(H(Q(u),rates)),P(u))])
    mat=[list(row)+[v] for row,v in zip(zip(*cols),source)]
    for i in range(N):
        pivot=next(j for j in range(i,N) if mat[j][i])
        mat[i],mat[pivot]=mat[pivot],mat[i]
        v=mat[i][i];mat[i]=[u/v for u in mat[i]]
        for j in range(N):
            if j!=i:
                v=mat[j][i];mat[j]=[a-v*b for a,b in zip(mat[j],mat[i])]
    inverse=inner(source,[row[-1] for row in mat])
    return len(masked),energy/chi,inverse/chi


def canonical_transfer_upper(A):
    """Exact upward rational envelope for WP57's explicit transfer ratio."""
    from math import factorial
    A=F(A)
    if A<1024:raise ValueError("ordered regime required")
    q=F(19,20)
    C2=324*(4*q*(1+q)/(1-q)**3+4*q/(1-q)**2+1/(1-q))
    # r^6 = sum S(6,k) (r)_k, and sum (r)_k / 2^r = 2 k!
    Cbad=6*sum(s*factorial(k) for k,s in enumerate((0,1,31,90,65,15,1)))
    V=4*C2+Cbad
    return 4*(4*ceil_sqrt(2*V)+6)*(1+A**4)/A**2


def phase_excursion_bound(A,n,b,transfer=None):
    """Rational upper bound for canonical probability of a forbidden set.

    transfer is a supplied valid upper bound on max_j p_j / sum_j p_j^2;
    default uses the exact upward envelope from WP57.
    Replace exp(-n^2/(32b)) by 2^(-floor(n^2/(32b))).
    """
    A=F(A)
    transfer=canonical_transfer_upper(A) if transfer is None else F(transfer)
    if A<1024 or type(n) is not int or n%2 or type(b) is not int or not 4<=b<n/4 or transfer<1:
        raise ValueError("invalid contour-cutoff contract")
    x=16/A
    u=2*n*n*x**(b+1)/(1-x)+F(1,2**(n*n//(32*b)))
    return min(F(1),2*transfer*u)


def phase_path_oracle(A,steps=8,zeta=1):
    """Exact path and resolvent comparisons in a frozen physical bilayer.

    Two particles in a 2x2 block, symmetric empty halo. Good configurations
    have both particles in the same physical layer; a single physical
    exchange cannot cross the two good components. This is an algebra
    fixture for reflection and phase decomposition, not a contour gas.
    """
    zeta=F(zeta)
    if type(steps) is not int or steps<0 or zeta<=0:
        raise ValueError("invalid path oracle contract")
    sites,states,pi,rates=finite_conditional_block(A,2,2,lambda r,c,l:0)
    N=len(states);idx={x:i for i,x in enumerate(states)}
    upper=sum(1<<i for i,(_,_,l) in enumerate(sites) if l==0)
    count=lambda x:(x&upper).bit_count()
    good={x for x in states if count(x) in (0,2)}
    plus={x for x in states if count(x)==2}
    bad=set(states)-good
    masked={(x,y):c for (x,y),c in rates.items() if x in good and y in good}
    if any((x in plus)!=(y in plus) for x,y in masked):
        raise ArithmeticError("direct good phase crossing")
    if any(pi[x]*c!=pi[y]*masked[y,x] for (x,y),c in masked.items()):
        raise ArithmeticError("reflected detailed balance failed")
    p=sum(pi[x] for x in bad)
    Z=[F(sum(((x>>i)&1)*(1-2*c) for i,(_,c,_) in enumerate(sites))) for x in states]
    def inner(u,v):return sum(pi[x]*u[i]*v[i] for i,x in enumerate(states))
    one=[F(1)]*N
    mean=inner(one,Z);Z=[v-mean for v in Z];chi=inner(Z,Z)
    M2=max(v*v for v in Z)/chi
    q=sum(pi[x]*Z[idx[x]]**2 for x in bad)/chi
    def H(u,edges):
        out=[F(0)]*N
        for (x,y),c in edges.items():
            out[idx[x]]+=c*(u[idx[x]]-u[idx[y]])
        return out
    rate=max(sum(c for (u,v),c in rates.items() if u==x) for x in states)
    if rate<=0:raise ArithmeticError("zero uniformization rate")
    def P(u,edges):return [a-b/rate for a,b in zip(u,H(u,edges))]
    survival=[F(x in good) for x in states]
    full,reflected=list(Z),list(Z)
    for _ in range(steps):
        survival=[v if x in good else F(0) for x,v in zip(states,P(survival,rates))]
        full=P(full,rates);reflected=P(reflected,masked)
    hit=1-inner(one,survival)
    delta=[u-v for u,v in zip(full,reflected)]
    action=inner(delta,delta)/chi
    if not 0<=hit<=min(1,(steps+1)*p):
        raise ArithmeticError("stationary entry bound failed")
    if action>4*M2*hit:
        raise ArithmeticError("coupled action bound failed")
    def solve(edges):
        cols=[]
        for i in range(N):
            u=[F(j==i) for j in range(N)]
            cols.append([a+zeta*b for a,b in zip(H(u,edges),u)])
        mat=[list(row)+[v] for row,v in zip(zip(*cols),Z)]
        for i in range(N):
            pivot=next(j for j in range(i,N) if mat[j][i])
            mat[i],mat[pivot]=mat[pivot],mat[i]
            d=mat[i][i];mat[i]=[u/d for u in mat[i]]
            for j in range(N):
                if j!=i:
                    d=mat[j][i];mat[j]=[u-d*v for u,v in zip(mat[j],mat[i])]
        return [row[-1] for row in mat]
    u,v=solve(rates),solve(masked)
    full_lap,ref_lap=inner(Z,u)/chi,inner(Z,v)/chi
    plus_chi=sum(pi[x]*Z[idx[x]]**2 for x in plus)
    plus_lap=sum(pi[x]*Z[idx[x]]*v[idx[x]] for x in plus)/plus_chi
    if ref_lap!=(1-q)*plus_lap+q/zeta:
        raise ArithmeticError("exact phase-mixture resolvent failed")
    if not abs(full_lap-ref_lap)<=2*M2*p*(1/zeta+rate/zeta**2):
        raise ArithmeticError("integrated path bound failed")
    return p,hit,action,q,full_lap,ref_lap,plus_lap


def replica_chain_weight_upper():
    """Rational envelope for the rooted tilted fill-chain branching sum."""
    from fractions import Fraction
    x=Fraction(1,8)
    first=Fraction(8**4,192)*(3*x)**8
    ratio=Fraction(9,8)**4*3*x
    return 10*(x**4+8*x**6+first/(1-ratio))


def neutral_replica_oracle(A,holes=()):
    """Exact conditional neutral Ising replica identity on a 2x3 rectangle.

    Holes are charged cells; the graph is induced on neutral sites. The
    chosen even test is not an actual large-volume transport resolvent.
    Singletons are designated small for this finite algebra fixture.
    """
    from fractions import Fraction
    from itertools import product
    A=Fraction(A)
    sites=[(r,c) for r in range(2) for c in range(3) if (r,c) not in holes]
    N=len(sites)
    if N<2 or A<1:raise ValueError("invalid fixture")
    edges=[(i,j) for i in range(N) for j in range(i+1,N)
           if sum(abs(a-b) for a,b in zip(sites[i],sites[j]))==1]
    states=list(product((-1,1),repeat=N))
    weights={h:A**sum(h[i]*h[j] for i,j in edges) for h in states}
    total=sum(weights.values());mu={h:w/total for h,w in weights.items()}
    def f(h):
        return sum((i+j+1)*h[i]*h[j] for i in range(N) for j in range(i+1,N))
    values={h:Fraction(f(h)) for h in states}
    mean=sum(mu[h]*values[h] for h in states)
    variance=sum(mu[h]*(values[h]-mean)**2 for h in states)
    # Orbit key: agreement signs, and relative signs in each component.
    def components(h,k):
        rem={i for i in range(N) if h[i]!=k[i]};cs=[]
        while rem:
            C={min(rem)};rem-=C
            while True:
                grow={j for i in C for j in rem if (min(i,j),max(i,j)) in edges}
                if not grow:break
                C|=grow;rem-=grow
            cs.append(tuple(sorted(C)))
        return cs
    groups={}
    for h in states:
        for k in states:
            cs=components(h,k)
            agreement=tuple((i,h[i]) for i in range(N) if h[i]==k[i])
            key=(agreement,tuple((C,tuple(h[i]*h[C[0]] for i in C)) for C in cs))
            labels=tuple(h[C[0]] for C in cs)
            groups.setdefault(key,{})[labels]=(mu[h]*mu[k],values[h],values[k])
    small=Fraction(0);large=Fraction(0);bad=Fraction(0)
    orbit_variance=Fraction(0);aligned_mass=Fraction(0)
    singleton_variance=Fraction(0)
    for (agreement,shapes),rows in groups.items():
        r=len(shapes);p=next(iter(rows.values()))[0]
        if len(rows)!=2**r or any(v[0]!=p for v in rows.values()):
            raise ArithmeticError("replica orbit not uniform")
        prob=p*len(rows)
        odd=Fraction(0);local=Fraction(0);nonlocal_=Fraction(0)
        for mask in range(1,2**r):
            coeff=sum(val[1]*__import__('math').prod(s for j,s in enumerate(label)
                      if mask>>j&1) for label,val in rows.items())/len(rows)
            if mask.bit_count()%2:
                odd+=coeff**2
                if any(mask>>j&1 and len(shape[0])==1 for j,shape in enumerate(shapes)):
                    local+=coeff**2
                else:nonlocal_+=coeff**2
            singleton_variance+=prob*coeff**2*sum(
                bool(mask>>j&1) and len(shape[0])==1 for j,shape in enumerate(shapes))
        direct=sum((v[1]-v[2])**2 for v in rows.values())/(2*len(rows))
        if direct!=2*odd:raise ArithmeticError("Walsh complement identity failed")
        orbit_variance+=prob*direct
        E=any(2*sum(s==sign for _,s in agreement)>N for sign in (-1,1))
        if E:
            aligned_mass+=2*prob
            small+=4*prob*local;large+=4*prob*nonlocal_
    if orbit_variance!=variance:raise ArithmeticError("replica variance identity failed")
    # Independently enumerate aligned pairs, including ties.
    for h in states:
        for k in states:
            kk=tuple(-v for v in k) if sum(h)*sum(k)<0 else k
            if values[k]!=values[kk]:raise ArithmeticError("test not layer-even")
            E=any(2*sum(a==b==sign for a,b in zip(h,kk))>N for sign in (-1,1))
            if not E:bad+=mu[h]*mu[k]*(values[h]-values[kk])**2/2
    if small+large+bad!=variance:raise ArithmeticError("aligned split failed")
    physical_variance=Fraction(0);energy=Fraction(0)
    for h in states:
        for i in range(N):
            k=h[:i]+(-h[i],)+h[i+1:]
            rate=weights[k]/(weights[h]+weights[k])
            # For a two-point heat bath the conditional variance equals
            # the physical Dirichlet form of this actual rung update.
            energy+=mu[h]*rate*(values[h]-values[k])**2/2
        for i in range(N):
            k=h[:i]+(-h[i],)+h[i+1:]
            if h[i]==1:
                mass=mu[h]+mu[k]
                physical_variance+=mu[h]*mu[k]/mass*(values[h]-values[k])**2
    if physical_variance!=energy or singleton_variance>2*physical_variance:
        raise ArithmeticError("component resampling descent failed")
    return variance,small,large,bad,aligned_mass,singleton_variance,energy


def exact_grid_cutwidth(sites):
    """Exact subset-DP cutwidth and realizing ordering on a small grid."""
    sites=tuple(sorted(sites));m=len(sites)
    if m>14:raise ValueError("finite exact fixture only")
    edges=[(i,j) for i in range(m) for j in range(i+1,m)
           if sum(abs(a-b) for a,b in zip(sites[i],sites[j]))==1]
    dp=[0]*(1<<m);last=[-1]*(1<<m)
    for mask in range(1,1<<m):
        cross=sum(bool(mask>>i&1)!=bool(mask>>j&1) for i,j in edges)
        dp[mask],last[mask]=min((max(dp[mask^(1<<i)],cross),i)
                                for i in range(m) if mask>>i&1)
    mask=(1<<m)-1;order=[]
    while mask:
        i=last[mask];order.append(sites[i]);mask^=1<<i
    return dp[-1],tuple(reversed(order))


def union_cutwidth_oracle():
    """Exhaustive overlap comparison on all pairs of subsets of 2x3."""
    from fractions import Fraction as F
    sites=[(r,c) for r in range(2) for c in range(3)]
    sets=[{sites[i] for i in range(6) if mask>>i&1} for mask in range(64)]
    def nb(x):r,c=x;return ((r-1,c),(r+1,c),(r,c-1),(r,c+1))
    def perimeter(S):return sum(y not in S for x in S for y in nb(x))
    cw=[exact_grid_cutwidth(S)[0] for S in sets]
    per=[perimeter(S) for S in sets]
    count=0
    for i,X in enumerate(sets):
        for j,Y in enumerate(sets):
            U=X|Y
            e1=sum(y in Y-X for x in X for y in nb(x))
            e2=sum(y in X-Y for x in Y for y in nb(x))
            extra=sum(y not in U for x in X&Y for y in nb(x))
            assert per[i]+per[j]-per[i|j]==e1+e2+extra
            P=max(per[i],per[j]);e=min(e1,e2)
            assert cw[i|j]<=min(F(P,4)+1+e,F(P,2)+1-F(e,2))
            assert cw[i|j]<=F(5*P,12)+1
            count+=1
    return count


def neutral_component_path_oracle(A,holes=(),width=2,size=6):
    """Exact Gibbs-weight path comparison in conditional neutral replicas.

    Enumerates physical rung rates, every replica disagreement component,
    deterministic geometry-only cutwidth order and prefix injectivity.
    All signs are finite Gibbs bits on the actual induced graph.
    """
    from itertools import product
    from fractions import Fraction as F
    A=F(A)
    sites=tuple((r,c) for r in range(2) for c in range(3) if (r,c) not in holes)
    N=len(sites);idx={x:i for i,x in enumerate(sites)}
    edges=[(i,j) for i in range(N) for j in range(i+1,N)
           if sum(abs(a-b) for a,b in zip(sites[i],sites[j]))==1]
    states=list(product((-1,1),repeat=N))
    weights={h:A**sum(h[i]*h[j] for i,j in edges) for h in states}
    total=sum(weights.values());mu={h:p/total for h,p in weights.items()}
    def f(h):return sum((i+j+1)*h[i]*h[j] for i in range(N) for j in range(i+1,N))
    def flip(h,I):return tuple(-x if i in I else x for i,x in enumerate(h))
    def components(D):
        rem=set(D);result=[]
        while rem:
            C={min(rem)};rem-=C
            while True:
                g={j for i in C for j in rem if (min(i,j),max(i,j)) in edges}
                if not g:break
                C|=g;rem-=g
            result.append(tuple(sorted(C)))
        return result
    order_cache={};seen=set();lhs=F(0);path_energy=F(0);steps=0
    for h in states:
        for k in states:
            D=tuple(i for i in range(N) if h[i]!=k[i])
            for C in components(D):
                if C not in order_cache:
                    cw,order=exact_grid_cutwidth([sites[i] for i in C])
                    order_cache[C]=cw,tuple(idx[x] for x in order)
                cw,order=order_cache[C]
                if cw>width or len(C)>size:continue
                lhs+=mu[h]*mu[k]*(f(h)-f(flip(h,C)))**2
                prefix=set()
                for i in order:
                    u,v=flip(h,prefix),flip(k,prefix)
                    assert tuple(j for j in range(N) if u[j]!=v[j])==D
                    assert mu[h]*mu[k]<=A**(4*cw)*mu[u]*mu[v]
                    key=(i,u,v)
                    assert key not in seen
                    seen.add(key);steps+=1
                    path_energy+=mu[u]*mu[v]*(f(u)-f(flip(u,{i})))**2
                    prefix.add(i)
    raw=F(0);physical=F(0)
    for h in states:
        for i in range(N):
            k=flip(h,{i});d=(f(h)-f(k))**2
            raw+=mu[h]*d
            physical+=mu[h]*weights[k]/(weights[h]+weights[k])*d/2
    assert path_energy<=raw
    assert lhs<=size*A**(4*width)*path_energy
    assert raw<=2*(1+A**8)*physical
    return steps,lhs,path_energy,physical


def collective_charge_oracle(A, cutoff):
    """Exact 2x2 physical block: support/sign factorization and path descent.

    The frozen exterior is neutral, with h=1. This is a finite fixture
    for the identities and comparisons, not a thermodynamic experiment.
    """
    from collections import defaultdict
    from itertools import combinations

    if type(cutoff) is not int or cutoff < 1:
        raise ValueError("positive component cutoff required")
    sites, states, pi, rates = finite_conditional_block(
        A, 2, 4, lambda r,c,l: int(l == 0))
    edges = [(i,j) for i,j in combinations(range(4),2)
             if sum(abs(a-b) for a,b in zip(divmod(i,2),divmod(j,2))) == 1]

    def components(S):
        rem = set(S)
        result = []
        while rem:
            C = {min(rem)}
            rem -= C
            while True:
                grow = {j for i in C for j in rem
                        if (min(i,j),max(i,j)) in edges}
                if not grow:
                    break
                C |= grow
                rem -= grow
            result.append(tuple(sorted(C)))
        return tuple(result)

    def fields(x):
        u = [(x >> (2*i)) & 1 for i in range(4)]
        v = [(x >> (2*i+1)) & 1 for i in range(4)]
        return tuple(a+b-1 for a,b in zip(u,v)), tuple(a-b for a,b in zip(u,v))

    q, h, S, Cs, B, H = {}, {}, {}, {}, {}, {}
    pS, pq, ph = defaultdict(F), defaultdict(F), defaultdict(F)
    qsets = defaultdict(set)
    for x in states:
        q[x],h[x] = fields(x)
        assert sum(q[x]) == 0
        S[x] = tuple(i for i in range(4) if q[x][i])
        Cs[x] = components(S[x])
        B[x] = (S[x],tuple(sum(q[x][i] for i in C) for C in Cs[x]),
                tuple(tuple(q[x][i] for i in C) for C in Cs[x]
                      if len(C) > cutoff))
        H[x] = (B[x], h[x])
        pS[S[x]] += pi[x]
        pq[(S[x],q[x])] += pi[x]
        ph[(S[x],h[x])] += pi[x]
        qsets[S[x]].add(q[x])
    for x in states:
        assert pi[x]*pS[S[x]] == pq[(S[x],q[x])]*ph[(S[x],h[x])]

    # All f values and conditional means are exact rationals.
    f = {x:F(sum((i+1)*q[x][i] for i in range(4))
             +sum((i+j+1)*(q[x][i]*q[x][j]+q[x][i]*h[x][j])
                  for i,j in combinations(range(4),2))) for x in states}
    def project(values, keys):
        mass, weighted = defaultdict(F), defaultdict(F)
        for x in states:
            mass[keys[x]] += pi[x]
            weighted[keys[x]] += pi[x]*values[x]
        return {x:weighted[keys[x]]/mass[keys[x]] for x in states}
    fH, fB, fq = project(f,H), project(f,B), project(f,q)
    assert project(fH,q) == fB == project(fq,H)
    var = sum(pi[x]*(f[x]-fH[x])**2 for x in states)
    joint = sum(pi[x]*(f[x]-fB[x])**2 for x in states)
    neutral = sum(pi[x]*(f[x]-fq[x])**2 for x in states)
    assert joint <= neutral+var

    J = F(0)
    seen = set()
    for x in states:
        for i,j in edges:
            if q[x][i]*q[x][j] != -1:
                continue
            C = next(C for C in Cs[x] if i in C)
            assert j in C
            if len(C) > cutoff:
                continue
            mid = x ^ (1 << (2*i)) ^ (1 << (2*j))
            end = mid ^ (1 << (2*i+1)) ^ (1 << (2*j+1))
            assert (x,mid) in rates and (mid,end) in rates
            assert rates[x,mid] >= F(1,1+A**6)
            assert rates[mid,end] >= F(1,1+A**6)
            assert pi[x] <= A**6*pi[mid]
            assert q[mid][i] == q[mid][j] == 0
            assert q[end][i] == q[x][j] and q[end][j] == q[x][i]
            assert H[end] == H[x]
            assert (i,j,mid) not in seen
            seen.add((i,j,mid))
            J += pi[x]*(f[x]-f[end])**2
    physical = sum(pi[x]*c*(f[x]-f[y])**2
                   for (x,y),c in rates.items())/2
    assert J <= 4*A**6*(1+A**6)*physical
    assert var <= 2*cutoff**4*A**(4*cutoff)*J

    # Each canonical pair orbit is the feasible weighted balance slice,
    # not the full cube of component labels. Check all subsets.
    valid, forbidden, locked = 0, 0, 0
    for support, signs in qsets.items():
        for u in signs:
            for v in signs:
                D = tuple(i for i in support if u[i] != v[i])
                ds = components(D)
                imbalances = tuple(sum(u[i] for i in C) for C in ds)
                assert sum(imbalances) == 0
                for mask in range(1 << len(ds)):
                    flips = {i for j,C in enumerate(ds) if mask >> j & 1 for i in C}
                    a = tuple(v[i] if i in flips else u[i] for i in range(4))
                    b = tuple(u[i] if i in flips else v[i] for i in range(4))
                    balance = sum((-1 if mask >> j & 1 else 1)*p
                                  for j,p in enumerate(imbalances))
                    assert sum(a) == balance and sum(b) == -balance
                    if balance == 0:
                        assert a in signs and b in signs
                        assert pq[(support,u)]*pq[(support,v)] == pq[(support,a)]*pq[(support,b)]
                        valid += 1
                    else:
                        assert a not in signs and b not in signs
                        forbidden += 1
                if len(ds) == 2 and all(len(C) == 1 for C in ds):
                    assert abs(imbalances[0]) == abs(imbalances[1]) == 1
                    locked += 1
    return len(states),len(seen),var,J,physical,valid,forbidden,locked


def binary_relay(word):
    """Geometry-fixed, oriented 1-to-0 endpoint relay.

    Return (p,r,j,before,after) for every actual adjacent exchange.
    """
    word=tuple(word)
    if len(word)<2 or any(x not in (0,1) for x in word) or word[0]!=1 or word[-1]!=0:
        raise ValueError("oriented opposite binary endpoints required")
    x=list(word);p=0;steps=[]
    for r in range(1,len(word)):
        if word[r]:continue
        for j in range(r-1,p-1,-1):
            before=tuple(x)
            assert (x[j],x[j+1])==(1,0)
            x[j],x[j+1]=x[j+1],x[j]
            steps.append((p,r,j,before,tuple(x)))
        p=r
    return steps


def binary_relay_oracle(max_length=10):
    """Exhaustive reconstruction, distortion, and run-dependent congestion."""
    from itertools import product
    count=0;maximum=0
    for length in range(1,max_length+1):
        seen=set()
        for middle in product((0,1),repeat=length-1):
            word=(1,)+middle+(0,)
            steps=binary_relay(word)
            assert len(steps)==length
            assert sorted(step[2] for step in steps)==list(range(length))
            assert steps[-1][-1]==(0,)+middle+(1,)
            run=max(r-p for p,r,_,_,_ in steps)
            for p,r,j,before,after in steps:
                diff=({0,p} if p else set()) ^ ({r,j+1} if r!=j+1 else set())
                assert tuple(x ^ (i in diff) for i,x in enumerate(before))==word
                assert r-p<=run and p<=j<r
                key=(p,r,j,before)
                assert key not in seen
                seen.add(key)
                maximum=max(maximum,sum(a!=b for a,b in zip(word,before)),
                            sum(a!=b for a,b in zip(word,after)))
            count+=1
    return count,maximum


def distant_charge_relay_oracle(A,cells=(0,1,3)):
    """Exact finite physical path comparison on opposite corners of 2x2.

    Two layers, fixed halo, actual conservative heat-bath rates.
    """
    sites,states,pi,rates=finite_conditional_block(A,2,4,lambda r,c,l:(r+c+l)%2)
    if len(cells)<2 or len(set(cells))!=len(cells) or any(i not in range(4) for i in cells) or any(sum(abs(a-b) for a,b in zip(divmod(i,2),divmod(j,2)))!=1 for i,j in zip(cells,cells[1:])):
        raise ValueError("simple physical cell path required")
    def flip_edge(x,i,j,layer):
        return x ^ (1<<(2*i+layer)) ^ (1<<(2*j+layer))
    def word(x,path,layer):
        return tuple((x>>(2*i+layer))&1 for i in path)
    def f(x):
        return F(sum((i+1)*((x>>i)&1) for i in range(8))**2)
    lhs=F(0);checked=0;seen=set();maxbits=0
    l=len(cells)-1
    for initial in states:
        a,b=cells[0],cells[-1]
        qa=sum((initial>>(2*a+k))&1 for k in (0,1))-1
        qb=sum((initial>>(2*b+k))&1 for k in (0,1))-1
        if qa*qb!=-1:continue
        path=cells if qa==1 else cells[::-1]
        x=initial
        for layer in (0,1):
            steps=binary_relay(word(initial,path,layer))
            for p,r,j,before,after in steps:
                assert word(x,path,layer)==before
                key=(layer,path,p,r,j,x)
                assert key not in seen
                seen.add(key)
                y=flip_edge(x,path[j],path[j+1],layer)
                assert (x,y) in rates and rates[x,y]>=F(1,1+A**6)
                assert pi[initial]<=A**24*pi[x]
                assert word(y,path,layer)==after
                maxbits=max(maxbits,(initial^x).bit_count(),(initial^y).bit_count())
                x=y;checked+=1
        expected=initial ^ (3<<(2*a)) ^ (3<<(2*b))
        assert x==expected
        lhs+=pi[initial]*(f(x)-f(initial))**2
    bonds={frozenset((2*i+s,2*j+s)) for i,j in zip(cells,cells[1:]) for s in (0,1)}
    rhs=F(0)
    for (x,y),rate in rates.items():
        changed=frozenset(i for i in range(8) if (x^y)>>i&1)
        if changed in bonds:rhs+=pi[x]*rate*(f(x)-f(y))**2
    assert lhs<=4*l*(l+1)**2*A**24*(1+A**6)*rhs
    return checked,maxbits,lhs,rhs


def binary_slice_oracle(max_sites=8):
    """Check the elementary slice comparison on basis and mixed functions."""
    from itertools import combinations
    count=0
    for m in range(1,max_sites+1):
        for k in range(m+1):
            states=[sum(1<<i for i in c) for c in combinations(range(m),k)]
            for f in (lambda x:F(x),lambda x:F((x*x+3*x)%17)):
                mean=sum(f(x) for x in states)/len(states)
                var=sum((f(x)-mean)**2 for x in states)/len(states)
                energy=F(0)
                for x in states:
                    for i,j in combinations(range(m),2):
                        if ((x>>i)^(x>>j))&1:
                            y=x^(1<<i)^(1<<j)
                            energy+=(f(x)-f(y))**2
                assert var<=energy/(m*len(states))
                count+=1
    return count


def weighted_slice_coupling_oracle(weights):
    """Exact adjacent-state coupling and gap certificate for all slices."""
    from itertools import combinations
    from collections import defaultdict
    weights=tuple(F(w) for w in weights)
    N=len(weights)
    if N<2 or min(weights)<=0:raise ValueError("positive weights required")
    pairs=list(combinations(range(N),2))
    r=min(weights)/(min(weights)+max(weights))
    checks=0;gap=None
    def exchange(x,i,j):
        return x^((1<<i)|(1<<j)) if ((x>>i)^(x>>j))&1 else x
    def prob(x,i,j):
        if x>>i&1 and not x>>j&1:return weights[j]/(weights[i]+weights[j])
        if x>>j&1 and not x>>i&1:return weights[i]/(weights[i]+weights[j])
        return F(0)
    for k in range(1,N):
        states=[sum(1<<i for i in c) for c in combinations(range(N),k)]
        for x in states:
            for a,b in pairs:
                y=exchange(x,a,b)
                if x==y:continue
                def perm(i):return b if i==a else a if i==b else i
                mx,my=defaultdict(F),defaultdict(F)
                coalesce=F(0)
                for i,j in pairs:
                    u,v=exchange(x,i,j),exchange(y,perm(i),perm(j))
                    p,q=prob(x,i,j),prob(y,perm(i),perm(j))
                    if (i,j)==(a,b):
                        outcomes=[(x,x,1-p),(y,y,p)]
                    else:
                        both=min(p,q)
                        outcomes=[(u,v,both),(u,y,p-both),
                                  (x,v,q-both),(x,y,1-max(p,q))]
                    for s,t,mass in outcomes:
                        if not mass:continue
                        assert mass>0 and (s^t).bit_count()<=2
                        mx[s]+=mass;my[t]+=mass
                        if s==t:coalesce+=mass
                for start,marg in ((x,mx),(y,my)):
                    expected=defaultdict(F)
                    for i,j in pairs:
                        p=prob(start,i,j)
                        expected[exchange(start,i,j)]+=p
                        expected[start]+=1-p
                    assert marg==expected
                assert coalesce>=1+(N-2)*r>=N*r
                gap=coalesce if gap is None else min(gap,coalesce)
                checks+=1
    return checks,gap


def checkerboard_reservoir_oracle(A):
    """Exact frozen 2x2 bilayer, all free-bit transpositions and split flux."""
    from collections import defaultdict
    from itertools import combinations
    sites,states,pi,rates=finite_conditional_block(A,2,4,lambda r,c,l:(r+c+l)%2)
    free=(0,1,6,7)  # both physical bits on opposite corners
    frozen_mask=sum(1<<i for i in (2,3,4,5))
    groups=defaultdict(list)
    def f(x):return F(sum((i+1)*((x>>i)&1) for i in range(8))**2)
    def swap(x,i,j):
        return x^((1<<i)|(1<<j)) if ((x>>i)^(x>>j))&1 else x
    for x in states:groups[x&frozen_mask].append(x)
    steps=0;maxbits=0;support_changes=0;seen=set()
    def support(x):
        return tuple(((x>>(2*i))&1)+((x>>(2*i+1))&1)!=1 for i in range(4))
    for i,j in combinations(free,2):
        for initial in states:
            end=swap(initial,i,j)
            if initial==end:continue
            a,layer=divmod(i,2);b,other=divmod(j,2)
            x=initial
            def physical_swap(u,v,tag):
                nonlocal x,steps,maxbits
                y=swap(x,u,v)
                if x==y:return
                assert (x,y) in rates and rates[x,y]>=F(1,1+A**8)
                assert pi[initial]<=A**24*pi[x]
                key=(i,j,tag,x)
                assert key not in seen
                seen.add(key)
                maxbits=max(maxbits,(initial^x).bit_count(),(initial^y).bit_count())
                x=y;steps+=1
            if a==b:
                physical_swap(i,j,"rung")
            else:
                if layer!=other:physical_swap(2*b,2*b+1,"prefix")
                path=(a,1,b)
                if not (x>>(2*a+layer))&1:path=path[::-1]
                word=tuple((x>>(2*v+layer))&1 for v in path)
                base=x
                for p,r,t,before,after in binary_relay(word):
                    assert tuple((x>>(2*v+layer))&1 for v in path)==before
                    diff=({0,p} if p else set())^({r,t+1} if r!=t+1 else set())
                    restored=x
                    for d in diff:restored^=1<<(2*path[d]+layer)
                    assert restored==base
                    assert (swap(restored,2*b,2*b+1) if layer!=other else restored)==initial
                    physical_swap(2*path[t]+layer,2*path[t+1]+layer,(path,p,r,t))
                if layer!=other:physical_swap(2*b,2*b+1,"suffix")
            assert x==end
            support_changes+=support(initial)!=support(end)
    split_edges=0;nonconstant=0
    for frozen,group in groups.items():
        w=[]
        for i in free:
            rr,cc,l=sites[i];n1=0
            for r,c in ((rr-1,cc),(rr+1,cc),(rr,cc-1),(rr,cc+1)):
                if 0<=r<2 and 0<=c<2:
                    n1+=(frozen>>(2*(2*r+c)+l))&1
                else:n1+=(r+c+l)%2
            w.append(F(A)**(2*n1-4))
        mass=sum(pi[x] for x in group);mu={x:pi[x]/mass for x in group}
        def wt(x):
            out=F(1)
            for i,v in zip(free,w):
                if x>>i&1:out*=v
            return out
        norm=sum(wt(x) for x in group)
        assert all(mu[x]==wt(x)/norm for x in group)
        k=(group[0]&sum(1<<i for i in free)).bit_count()
        mean=sum(mu[x]*f(x) for x in group)
        var=sum(mu[x]*(f(x)-mean)**2 for x in group)
        raw=F(0);flux=defaultdict(F);split=defaultdict(F);coeff=defaultdict(F)
        for x in group:
            j=(x&3).bit_count()
            split[j]+=mu[x];coeff[j]+=wt(x)
            for p,q in combinations(range(4),2):
                y=swap(x,free[p],free[q])
                if y==x:continue
                raw+=mu[x]*(f(x)-f(y))**2
                prob=w[q]/(w[p]+w[q]) if x>>free[p]&1 else w[p]/(w[p]+w[q])
                jp=(y&3).bit_count()
                if j!=jp:flux[j,jp]+=mu[x]*prob
        assert var<=raw*F(1+A**8,8)
        if var:nonconstant+=1
        for j in sorted(split):
            if j+1 not in split:continue
            assert flux[j,j+1]==flux[j+1,j]>0
            u=flux[j,j+1]/split[j];d=flux[j+1,j]/split[j+1]
            assert u/d==coeff[j+1]/coeff[j]
            assert u>=F((k-j)*(2-j),1+A**8)
            assert d>=F((j+1)*(2-(k-j-1)),1+A**8)
            split_edges+=1
    return len(groups),nonconstant,steps,maxbits,support_changes,split_edges


def physical_force_flow_oracle(A):
    """Exact finite physical force and conditional Poisson-flow descent.

    The 70-state frozen bilayer is an algebraic fixture, not a macroscopic
    transport measurement. The density is left unnormalized so all
    calculations, including the flow energy, remain rational.
    """
    from collections import defaultdict
    from itertools import combinations
    sites,states,pi,rates=finite_conditional_block(A,2,4,lambda r,c,l:(r+c+l)%2)
    free=(0,1,6,7)
    frozen_mask=sum(1<<i for i in (2,3,4,5))
    groups=defaultdict(list)
    def swap(x,i,j):
        return x^((1<<i)|(1<<j)) if ((x>>i)^(x>>j))&1 else x
    def density(x):
        return F(sum((1 if c==0 else -1)*((x>>i)&1)
                     for i,(r,c,l) in enumerate(sites)))
    def solve(matrix, rhs):
        n=len(rhs);a=[list(row)+[v] for row,v in zip(matrix,rhs)]
        for i in range(n):
            pivot=next(j for j in range(i,n) if a[j][i])
            a[i],a[pivot]=a[pivot],a[i]
            d=a[i][i];a[i]=[v/d for v in a[i]]
            for j in range(n):
                if i==j or not a[j][i]:continue
                d=a[j][i];a[j]=[v-d*w for v,w in zip(a[j],a[i])]
        return [row[-1] for row in a]
    for x in states:groups[x&frozen_mask].append(x)
    U={};phi={};flow=defaultdict(F);grad_checks=0
    max_gradient=F(0);maxbits=0;steps=0
    for group in groups.values():
        mass=sum(pi[x] for x in group)
        mu={x:pi[x]/mass for x in group}
        mean=sum(mu[x]*density(x) for x in group)
        U.update({x:density(x)-mean for x in group})
        if len(group)==1:
            phi[group[0]]=F(0);continue
        idx={x:i for i,x in enumerate(group)}
        m=len(group);matrix=[[F(0) for _ in group] for _ in group]
        comp={}
        for x in group:
            for i,j in combinations(free,2):
                y=swap(x,i,j)
                if x==y:continue
                p=pi[y]/(pi[x]+pi[y]);comp[x,i,j]=p
                matrix[idx[x]][idx[x]]+=p
                matrix[idx[x]][idx[y]]-=p
        rhs=[U[x] for x in group]
        matrix[-1]=[mu[x] for x in group];rhs[-1]=F(0)
        values=solve(matrix,rhs)
        phi.update(zip(group,values))
        assert sum(mu[x]*phi[x] for x in group)==0
        for x in group:
            assert U[x]==sum(p*(phi[x]-phi[swap(x,i,j)])
                             for (u,i,j),p in comp.items() if u==x)
        # The adjacent difference of the unnormalized density is <= 2.
        bound=F(2*(1+A**8),len(free))
        for (initial,i,j),p in comp.items():
            end=swap(initial,i,j)
            grad=phi[end]-phi[initial]
            assert abs(grad)<=bound
            max_gradient=max(max_gradient,abs(grad));grad_checks+=1
            coefficient=pi[initial]*p*grad/2
            a,layer=divmod(i,2);b,other=divmod(j,2);x=initial
            def step(u,v):
                nonlocal x,steps,maxbits
                y=swap(x,u,v)
                if x==y:return
                assert (x,y) in rates
                flow[x,y]+=coefficient
                maxbits=max(maxbits,(initial^x).bit_count(),(initial^y).bit_count())
                assert pi[initial]<=A**24*pi[x]
                x=y;steps+=1
            if a==b:
                step(i,j)
            else:
                if layer!=other:step(2*b,2*b+1)
                path=(a,1,b)
                if not (x>>(2*a+layer))&1:path=path[::-1]
                word=tuple((x>>(2*v+layer))&1 for v in path)
                for _,_,t,before,after in binary_relay(word):
                    assert tuple((x>>(2*v+layer))&1 for v in path)==before
                    step(2*path[t]+layer,2*path[t+1]+layer)
                    assert tuple((x>>(2*v+layer))&1 for v in path)==after
                if layer!=other:step(2*b,2*b+1)
            assert x==end
    div=defaultdict(F)
    for (x,y),value in flow.items():
        div[x]-=value;div[y]+=value
    assert all(div[x]==pi[x]*U[x] for x in states)
    var=sum(pi[x]*U[x]**2 for x in states)
    assert var>0 and sum(pi[x]*U[x]*density(x) for x in states)==var
    C2=2*sum(v*v/(pi[x]*rates[x,y]) for (x,y),v in flow.items())
    # The full, unnormalized density variational response at z=1.
    # Replay the lower bound by solving the exact physical resolvent.
    # Use only modest A for the dense rational solve.
    if A<=2:
        idx={x:i for i,x in enumerate(states)}
        m=len(states);matrix=[[F(i==j) for j in range(m)] for i in range(m)]
        mean=sum(pi[x]*density(x) for x in states)
        Z={x:density(x)-mean for x in states}
        chi=sum(pi[x]*Z[x]**2 for x in states)
        for (x,y),p in rates.items():
            matrix[idx[x]][idx[x]]+=p
            matrix[idx[x]][idx[y]]-=p
        f=solve(matrix,[Z[x] for x in states])
        chat=sum(pi[x]*Z[x]*f[idx[x]] for x in states)/chi
        D=1/chat-1
        sigma=var/chi
        assert D>=sigma**2/(C2/chi+sigma)>0
    # Independently check exact actual-current tilt identity on every
    # physical bond, using nonuniform rational fugacities.
    fug=[F(i+2,i+1) for i in range(8)]
    tilts={}
    for x in states:
        t=F(1)
        for i in range(8):
            if x>>i&1:t*=fug[i]
        tilts[x]=pi[x]*t
    total=sum(tilts.values())
    tilted={x:w/total for x,w in tilts.items()}
    currents,activities=defaultdict(F),defaultdict(F)
    for (x,y),p in rates.items():
        a,b=tuple(i for i in range(8) if (x^y)>>i&1)
        currents[a,b]+=tilted[x]*p*(1 if x>>a&1 else -1)
        activities[a,b]+=tilted[x]*p
    for (a,b),v in currents.items():
        assert v==activities[a,b]*(fug[a]-fug[b])/(fug[a]+fug[b])
    return grad_checks,steps,len(flow),maxbits,len(currents),var,C2


def finite_type_moving_particle_oracle(weights):
    """Exact recursive type certificate on all binary slices of a short line.

    Checks the permutations, Gibbs ratios and weighted telescoping lengths
    used by the induction, not just a numerical value of its large bound.
    """
    from itertools import combinations
    weights=tuple(map(F,weights))
    if len(weights)<2 or min(weights)<=0:
        raise ValueError("positive weights on a line of length >=2 required")
    R=max(weights)/min(weights)
    checks=0;intervals=0
    def swap(x,a,b):
        return x^((1<<a)|(1<<b)) if ((x>>a)^(x>>b))&1 else x
    def verify(w):
        nonlocal checks,intervals
        N=len(w)-1
        if N==1:return
        chosen=w[1]
        subseq=[0]+[i for i in range(1,N) if w[i]==chosen]+[N]
        edges=list(zip(subseq,subseq[1:]))
        seq=edges+edges[-2::-1]
        assert sum(b-a for a,b in seq)<=2*N
        assert all(sum(a<=j<b for a,b in seq)<=2 for j in range(N))
        types=len(set(w[1:-1]))
        for a,b in edges:
            assert len(set(w[a+1:b]))<types
            verify(w[a:b+1]);intervals+=1
        for k in range(N+2):
            states=[sum(1<<i for i in c) for c in combinations(range(N+1),k)]
            def wt(x):
                out=F(1)
                for i,v in enumerate(w):
                    if x>>i&1:out*=v
                return out
            mu={x:wt(x) for x in states}
            images=list(states)
            for a,b in seq:
                assert len(set(images))==len(states)
                for x,y in zip(states,images):
                    assert mu[x]<=R**2*mu[y] and mu[y]<=R**2*mu[x]
                    checks+=1
                images=[swap(x,a,b) for x in images]
            assert images==[swap(x,0,N) for x in states]
            # Verify the resulting quadratic inequality for two independent
            # deterministic nonconstant test functions, in exact arithmetic.
            for test in (lambda x:F(x),lambda x:F((x*x+3*x)%19)):
                lhs=sum(mu[x]*(test(swap(x,0,N))-test(x))**2 for x in states)
                rhs=sum(mu[x]*(test(swap(x,j,j+1))-test(x))**2
                        for x in states for j in range(N))
                assert lhs<=(4*R**2)**types*N*rhs
    verify(weights)
    return checks,intervals


def joint_physical_exchange_oracle(A):
    """All-color/all-layer endpoint swaps on the 70-state physical fixture.

    Checks the conjugation identity, count bridge, path-weight comparisons,
    and exact reversible all-pair comparison energy. No phase gap asserted.
    """
    from itertools import combinations
    from collections import defaultdict
    sites,states,pi,rates=finite_conditional_block(A,2,4,lambda r,c,l:(r+c+l)%2)
    def swap(x,i,j):
        return x^((1<<i)|(1<<j)) if ((x>>i)^(x>>j))&1 else x
    def color(i):
        r,c,l=sites[i];return (r+c)%2
    def count0(x):
        return sum(x>>i&1 for i in range(8) if color(i)==0)
    def f(x):
        return F((x*x+3*x)%29)
    bridge=0;checks=0;crosslayer=0;energy=F(0)
    graph=defaultdict(set);same=defaultdict(set)
    for i,j in combinations(range(8),2):
        a,s=divmod(i,2);b,t=divmod(j,2)
        ar,ac=divmod(a,2);br,bc=divmod(b,2)
        # Deterministic horizontal-then-vertical cell path.
        cells=[a]
        if ac!=bc:cells.append(2*ar+bc)
        if ar!=br:cells.append(b)
        assert cells[-1]==b
        if a==b:seq=[(i,j)]
        else:
            path_edges=[(2*u+s,2*v+s) for u,v in zip(cells,cells[1:])]
            seq=path_edges+path_edges[-2::-1]
            if s!=t:seq=[(2*b,2*b+1)]+seq+[(2*b,2*b+1)]
        assert len(seq)<=5
        loads=defaultdict(F)
        lhs=F(0)
        for x in states:
            y=swap(x,i,j)
            if x==y:continue
            graph[x].add(y)
            if color(i)==color(j):
                same[x].add(y)
                assert count0(x)==count0(y)
            else:
                assert abs(count0(x)-count0(y))==1
                bridge+=1
            if s!=t:crosslayer+=1
            rate=pi[y]/(pi[x]+pi[y])
            assert pi[x]*rate==pi[y]*pi[x]/(pi[y]+pi[x])
            energy+=pi[x]*rate*(f(x)-f(y))**2/16
            lhs+=pi[x]*(f(x)-f(y))**2
            u=x
            for p,q in seq:
                v=swap(u,p,q)
                if u!=v:
                    assert (u,v) in rates
                    assert pi[x]<=A**16*pi[u]
                    loads[u,v]+=pi[x]*len(seq)
                    checks+=1
                u=v
            assert u==y
        rhs=F(0)
        for (u,v),weight in loads.items():
            assert weight<=len(seq)**2*A**16*(1+A**8)*pi[u]*rates[u,v]
            rhs+=weight*(f(u)-f(v))**2
        assert lhs<=rhs
    def reach(adj,start):
        seen={start};stack=[start]
        while stack:
            for y in adj[stack.pop()]:
                if y not in seen:seen.add(y);stack.append(y)
        return seen
    assert len(reach(graph,states[0]))==len(states)
    for x in states:
        assert reach(same,x)=={y for y in states if count0(x)==count0(y)}
    assert bridge>0 and energy>0
    return len(states),checks,bridge,crosslayer,energy


def corrected_current_closed_form_oracle(A):
    """Exact finite physical checks for the current-field argument.

    A frozen 2x2 bilayer with two particles, not a thermodynamic
    approximation. Normalize inner products by the rational density variance
    rather than introduce irrational square roots into the exact solve.
    """
    sites,states,pi,rates=finite_conditional_block(
        A,2,2,lambda r,c,l:int(r<0 and l==0))
    N=len(states);idx={x:i for i,x in enumerate(states)}
    p=[pi[x] for x in states]
    def add(u,v):return [a+b for a,b in zip(u,v)]
    def scale(t,u):return [t*a for a in u]
    def sub(u,v):return add(u,scale(-1,v))
    def dot(u,v):return sum(a*b*w for a,b,w in zip(u,v,p))
    def center(u):return [a-sum(b*w for b,w in zip(u,p)) for a in u]
    def L(u):
        out=[F(0)]*N
        for (x,y),c in rates.items():
            i,j=idx[x],idx[y];out[i]+=4*c*(u[i]-u[j])
        return out
    def solve(M,b):
        a=[list(row)+[v] for row,v in zip(M,b)]
        for i in range(N):
            j=next(j for j in range(i,N) if a[j][i])
            a[i],a[j]=a[j],a[i];d=a[i][i]
            a[i]=[v/d for v in a[i]]
            for j in range(N):
                if j==i or not a[j][i]:continue
                t=a[j][i];a[j]=[v-t*w for v,w in zip(a[j],a[i])]
        return [r[-1] for r in a]
    density=center([F(sum((1 if c==0 else -1)*((x>>i)&1)
                          for i,(r,c,l) in enumerate(sites))) for x in states])
    chi=dot(density,density);assert chi>0
    def ip(u,v):return dot(u,v)/chi
    def energy(u,v):return ip(u,L(v))
    def project(u):
        u=center(u);return sub(u,scale(ip(density,u),density))
    # The projected physical current is a concrete current-sum lift. Its
    # coefficient is nonzero whenever the finite density is not an eigenmode.
    raw_h=project(L(density))
    raw_E=energy(raw_h,raw_h)
    if raw_E:
        assert energy(density,raw_h)==ip(raw_h,raw_h)>0
        h=scale(-energy(density,raw_h)/raw_E,raw_h)
    else:
        assert all(a==0 for a in raw_h)
        h=[F(0)]*N
    corrected=add(density,h);J=energy(corrected,corrected)
    assert energy(corrected,raw_h)==0
    # Nonzero auxiliary potential for the product rule even at A=1.
    probe=project([F(((x>>0)&1)*((x>>3)&1)-((x>>4)&1)*((x>>7)&1))
                   for x in states])
    assert energy(probe,probe)>0
    def normalized_optimizer(z):
        matrix=[[F(i==j)*z for j in range(N)] for i in range(N)]
        for (x,y),c in rates.items():
            i,j=idx[x],idx[y];matrix[i][i]+=4*c;matrix[i][j]-=4*c
        v=solve(matrix,density);chat=ip(density,v)
        return scale(1/chat,v),1/chat-z
    # Rational high-probe lift: same affine variational calibration as
    # the forward trial, tested on the actual finite physical generator.
    w=F(32);W,Dw=normalized_optimizer(w);gw=sub(W,density)
    Ew=energy(W,W);massw=ip(gw,gw);a=energy(density,density)
    assert ip(density,gw)==0
    assert Ew+w*massw==Dw<=a
    assert massw<=a/(4*w)
    if raw_E:
        assert massw>0
    response=[];fields=[density,h,probe]
    for z in (F(1,2),F(2)):
        v,D=normalized_optimizer(z);chat=1/(D+z)
        g=sub(v,density);D=1/chat-z;m=ip(g,g);Lv=L(v)
        assert ip(density,v)==1 and ip(density,g)==0
        assert add(Lv,scale(z,v))==scale(D+z,density)
        assert energy(v,v)==D-z*m and energy(density,v)==D
        assert energy(h,v)==-z*ip(h,v)
        # Exact prelimit Cauchy-Schwarz, including the finite mass error
        # which vanishes only for the growing-volume small-norm local lift.
        assert (D+energy(h,v))**2<=J*(D-z*m)
        assert energy(corrected,corrected)+z*ip(h,h)-D==energy(sub(h,g),sub(h,g))+z*ip(sub(h,g),sub(h,g))
        # Fast-relaxed lift versus finite-probe optimizer; retain the
        # finite norm term rather than silently invoking a limit.
        diff=sub(W,v)
        assert Ew+z*massw-D==energy(diff,diff)+z*ip(diff,diff)
        assert energy(W,v)==D-z*ip(gw,g)
        assert energy(W,v)**2<=Ew*(D-z*m)
        assert Ew>=D-z*massw
        # Slowly modulated gradient identity and cancellation error.
        H=[F(1,2)+F((x.bit_count()+x)%5,10) for x in states]
        lift=h if raw_E else probe
        hH=[u*t for u,t in zip(lift,H)]
        field=F(0);leibniz=F(0);errnorm=F(0)
        for (x,y),c in rates.items():
            i,j=idx[x],idx[y];w=2*pi[x]*c/chi
            dh=lift[j]-lift[i];dH=H[j]-H[i];dv=v[j]-v[i]
            assert hH[j]-hH[i]==H[i]*dh+lift[j]*dH
            field+=w*H[i]*dh*dv
            leibniz+=w*lift[j]*dH*dv
            errnorm+=w*(lift[j]*dH)**2
        assert field+leibniz==ip(hH,Lv)
        assert errnorm>0 and leibniz**2<=errnorm*energy(v,v)
        fields.extend((v,g,hH))
        response.append((D,m,J,abs(energy(h,v)),energy(v,v)))
    assert response[1][0]>=response[0][0]
    # Closedness on all elementary commuting and braid exchange loops:
    # inactive swaps are identity moves, and active swaps use true rates.
    from itertools import combinations
    bonds=[]
    for i,j in combinations(range(len(sites)),2):
        if sum(abs(a-b) for a,b in zip(sites[i],sites[j]))==1:bonds.append((i,j))
    loops=0
    def swap(x,i,j):
        return x^((1<<i)|(1<<j)) if ((x>>i)^(x>>j))&1 else x
    for a,b in combinations(bonds,2):
        seq=(a,b)* (2 if not set(a)&set(b) else 3)
        for x in states:
            u=x;total=[F(0)]*len(fields)
            for i,j in seq:
                v=swap(u,i,j)
                if v!=u:assert (u,v) in rates
                for a,field in enumerate(fields):
                    total[a]+=field[idx[v]]-field[idx[u]]
                u=v
            assert u==x and all(a==0 for a in total)
            loops+=1
    return N,loops,response


def canonical_local_fourier_oracle(A):
    """Exact count-conditioned two-layer convolution on a 2x2 square.

    Four real Fourier characters, including the exceptional zero mode.
    This verifies conditional Fourier algebra, not the asymptotic moments.
    """
    from itertools import product
    if type(A) is not int or A<1:
        raise ValueError("positive integer aligned weight required")
    sites=tuple(product(range(2),repeat=2))
    chars=sites
    edges=((0,1),(0,2),(1,3),(2,3))
    states=list(product((0,1),repeat=4))
    weight={x:F(A**sum(x[i]==x[j] for i,j in edges)) for x in states}
    total=sum(weight.values())
    groups={j:[x for x in states if sum(x)==j] for j in range(5)}
    count_weight={j:sum(weight[x] for x in group) for j,group in groups.items()}
    p={j:w/total for j,w in count_weight.items()}
    collision=sum(w*w for w in p.values())
    def trans(x,t):
        return tuple(x[2*((r+t[0])%2)+(c+t[1])%2] for r,c in sites)
    def a(x):return F(x[0]+2*x[0]*x[1])
    def b(x):return F(2*x[0]-x[0]*x[2]+x[3])
    def char(k,t):return (-1)**sum(u*v for u,v in zip(k,t))
    def plus(k,p):return tuple((u+v)%2 for u,v in zip(k,p))
    def T(vals,k):return sum(char(k,t)*v for t,v in zip(sites,vals))/2
    checks=0;second={k:F(0) for k in chars[1:]}
    fourth_a={k:sum(weight[x]/total*T([a(trans(x,t)) for t in sites],k)**4
                    for x in states) for k in chars[1:]}
    fourth_b={k:sum(weight[x]/total*T([b(trans(x,t)) for t in sites],k)**4
                    for x in states) for k in chars[1:]}
    average_square_a={k:F(0) for k in chars[1:]}
    average_square_b={k:F(0) for k in chars[1:]}
    for j,group in groups.items():
        nu={x:weight[x]/count_weight[j] for x in group}
        ma=sum(nu[x]*a(x) for x in group);mb=sum(nu[x]*b(x) for x in group)
        av={x:[a(trans(x,t))-ma for t in sites] for x in group}
        bv={x:[b(trans(x,t))-mb for t in sites] for x in group}
        sa={k:sum(nu[x]*T(av[x],k)**2 for x in group) for k in chars}
        sb={k:sum(nu[x]*T(bv[x],k)**2 for x in group) for k in chars}
        for k in chars:
            direct=sum(nu[x]*nu[y]*T([u*v for u,v in zip(av[x],bv[y])],k)**2
                       for x in group for y in group)
            convolution=sum(sa[t]*sb[plus(k,t)] for t in chars)/4
            assert direct==convolution
            checks+=1
            if k!=(0,0):
                # Three mutually orthogonal terms of the product expansion.
                full=sum(nu[x]*nu[y]*T([a(trans(x,t))*b(trans(y,t))
                                        for t in sites],k)**2
                         for x in group for y in group)
                assert full==direct+ma**2*sb[k]+mb**2*sa[k]
                second[k]+=p[j]**2/collision*full
                average_square_a[k]+=p[j]*sa[k]**2
                average_square_b[k]+=p[j]*sb[k]**2
    for k in chars[1:]:
        assert average_square_a[k]<=fourth_a[k]
        assert average_square_b[k]<=fourth_b[k]
        direct=sum(weight[x]*weight[y]/total**2/collision*
                   T([a(trans(x,t))*b(trans(y,t)) for t in sites],k)**2
                   for x in states for y in states if sum(x)==sum(y))
        assert direct==second[k] and direct>0
    return checks,tuple(second.values())


def microscopic_memory_split_oracle(n,finite_mass=F(1,8)):
    """Rational four-scale spectral fixture, not a material simulation.

    Its fixed positive microscopic mass is 1/4, its additional intermediate
    renormalization is 1/8, and its finite-rate mass is configurable.
    """
    if type(n) is not int or n<2 or not 0<=finite_mass<=F(1,4):
        raise ValueError("invalid spectral fixture")
    n=F(n);a=F(1)
    rates=(1/n**2,F(1),n,n**2)
    mass=(F(1,16),F(finite_mass),F(1,8),F(1,4))
    assert sum(mass)<=a
    kappa=a-mass[-1];gamma=mass[-2]
    def D(z):
        return a-sum(w*l/(l+z) for l,w in zip(rates,mass))
    def limit(z):
        return kappa-gamma-mass[1]/(1+z)
    # The exact gap separates the four nonnegative contributions.
    z1,z2=F(1),F(2)
    gap=D(z2)-D(z1)
    assert gap==sum(w*l*(z2-z1)/((l+z1)*(l+z2))
                    for l,w in zip(rates,mass))
    assert abs(D(z1)-limit(z1))<=mass[0]/n**2+mass[2]/n+mass[3]/n**2
    # Only the fixed finite positive diffusive rate survives in the gap.
    assert limit(z2)-limit(z1)==mass[1]/6
    assert kappa-gamma<kappa
    # The microscopic cutoff separates the n^2 rate from the others.
    cutoff=(n+n**2)/2
    mic_mass=sum(w for l,w in zip(rates,mass) if l>=cutoff)
    assert mic_mass==a-kappa
    return gap,limit(z2)-limit(z1),kappa,gamma


def fast_plateau_rational_oracle(n,finite_mass=F(1,8)):
    """Exact rational five-rate Schur fixture, not a physical measurement.

    A high-probe variational filter is used for exact rational checking.
    The paper's forward exponential filter has a separate analytical proof.
    Two finite rates allow strict as well as saturated endpoint bounds.
    """
    if type(n) is not int or n<4 or isqrt(n)**2!=n or not 0<=finite_mass<=F(1,4):
        raise ValueError("square n>=4 and finite mass in [0,1/4] required")
    n=F(n);a=F(1);w=F(isqrt(int(n)))
    rates=(1/n**2,F(1),F(3),n,n**2)
    mass=(F(1,16),F(finite_mass)/2,F(finite_mass)/2,F(1,8),F(1,4))
    assert sum(mass)<=a
    def D(z):
        return a-sum(m*l/(l+z) for l,m in zip(rates,mass))
    def derivative(z):
        return sum(m*l/(l+z)**2 for l,m in zip(rates,mass))
    p=tuple(l/(l+w) for l in rates)
    norm2=sum(m*t*t/l for l,m,t in zip(rates,mass,p))
    E=a-sum(m*(2*t-t*t) for m,t in zip(mass,p))
    cross=a-sum(m*t for m,t in zip(mass,p))
    rho=tuple(m*(1-t)**2 for m,t in zip(mass,p))
    assert E+w*norm2==D(w)==cross
    assert norm2==derivative(w)<=a/(4*w)
    K=a-mass[-2]-mass[-1]
    d0=K-finite_mass
    checks=[]
    for z in (F(1,2),F(1),F(2),F(5)):
        residual=sum(m*l/(l+z)*((w-z)/(l+w))**2
                     for l,m in zip(rates,mass))
        assert residual==E+z*norm2-D(z)>=0
        assert residual==(w-z)**2*sum(m*l/((l+z)*(l+w)**2)
                                     for l,m in zip(rates,mass))
        # Endpoint inequality in the limiting finite-rate measure only.
        I=sum(m*l/(l+z) for l,m in zip(rates[1:3],mass[1:3]))
        d=K-I
        slope=sum(m*l/(l+z)**2 for l,m in zip(rates[1:3],mass[1:3]))
        assert 0<=z*slope<=d*(1-d/K)
        if finite_mass:
            assert z*slope < (K-d)*(d-d0)/(K-d0)
            assert residual>=0 and K-d>0
        else:
            assert K==d==d0 and slope==0
        # The finite-probe limit ignores both escaping rate scales.
        assert abs(D(z)-d)<=mass[0]/(n*n*z)+mass[3]*z/n+mass[4]*z/n**2
        # Calibrated rational residual at finite n can be compared with
        # the true memory deficit, without conflating finite-size errors.
        err=abs(E-K)+z*norm2+abs(D(z)-d)
        assert abs(residual-(K-d))<=err
        checks.append((residual,K-d,err))
    # Both high rate windows are suppressed; the finite ones are retained.
    assert rho[3]+rho[4]<=mass[3]/n+mass[4]/n**3
    assert sum(mass[1:3])-sum(rho[1:3])<=6*finite_mass/w
    return K,E,norm2,rho,tuple(checks)


def block_count_projection_oracle(N,p):
    """Independent Bernoulli pairs; exact count-regression algebra, not physical mixing."""
    from math import comb
    p=F(p)
    if N<2 or N%2 or not 0<p<1:
        raise ValueError("positive even number of sites and nondegenerate p required")
    mean=F(N,2)*p*p
    weights=[comb(N,j)*p**j*(1-p)**(N-j) for j in range(N+1)]
    raw=[F(j*(j-1),2*(N-1))-mean for j in range(N+1)]
    centered=[v-p*(j-N*p) for j,v in enumerate(raw)]
    assert sum(weights)==1
    assert sum(w*v for w,v in zip(weights,centered))==0
    assert sum(w*v*(j-N*p) for j,(w,v) in enumerate(zip(weights,centered)))==0
    rawvar=sum(w*v*v for w,v in zip(weights,raw))/N
    corrected=sum(w*v*v for w,v in zip(weights,centered))/N
    return rawvar,corrected


def calibrated_density_force_oracle(A):
    """Exact factorized comparison drift on a frozen 2x2 physical bilayer.

    The count-conditioned fixture checks detailed balance and energy algebra.
    A separate unconditional Gibbs enumeration checks the innovation identity.
    Neither is a measurement of the thermodynamic response.
    """
    from itertools import combinations
    from collections import defaultdict
    boundary=lambda r,c,l:(r+c+l)%2
    sites,states,pi,rates=finite_conditional_block(A,2,4,boundary)
    index={s:i for i,s in enumerate(sites)}
    def bit(x,i):return (x>>i)&1
    def neighbor_sites(i):
        r,c,l=sites[i]
        return ((r-1,c,l),(r+1,c,l),(r,c-1,l),(r,c+1,l))
    def prob(x,i):
        k=sum(bit(x,index[s]) if s in index else boundary(*s)
              for s in neighbor_sites(i))
        odds=F(A)**(2*k-4)
        return odds/(1+odds)
    colors=tuple(tuple(i for i,(r,c,l) in enumerate(sites)
                       if (r+c)%2==color) for color in (0,1))
    w=tuple(F(1 if c==0 else -1) for r,c,l in sites)
    density={x:sum(w[i]*bit(x,i) for i in range(8)) for x in states}
    mean=sum(pi[x]*density[x] for x in states)
    Z={x:density[x]-mean for x in states}
    var=sum(pi[x]*Z[x]**2 for x in states)
    assert var>0
    compare={};drift={};checks=0
    for x in states:
        p=[prob(x,i) for i in range(8)]
        h=[(1-p[i])*bit(x,i) for i in range(8)]
        j=[p[i]*(1-bit(x,i)) for i in range(8)]
        direct=F(0);factored=F(0)
        for color in colors:
            N=len(color)
            factored+=(sum(j[i] for i in color)*sum(w[i]*h[i] for i in color)
                       -sum(h[i] for i in color)*sum(w[i]*j[i] for i in color))/N
            for a,b in combinations(color,2):
                if bit(x,a)==bit(x,b):continue
                y=x^(1<<a)^(1<<b)
                assert prob(y,a)==p[a] and prob(y,b)==p[b]
                c=(h[a]*j[b]+h[b]*j[a])/N
                compare[x,y]=c
                direct+=c*(Z[x]-Z[y])
                checks+=1
        assert direct==factored
        drift[x]=direct
    for (x,y),c in compare.items():
        assert pi[x]*c==pi[y]*compare[y,x]
    assert sum(pi[x]*drift[x] for x in states)==0
    def form(edges,f,g):
        return sum(pi[x]*c*(f[x]-f[y])*(g[x]-g[y])
                   for (x,y),c in edges.items())/2
    aM=form(compare,Z,Z)
    assert aM==sum(pi[x]*Z[x]*drift[x] for x in states)>0
    exit_rates=defaultdict(F)
    for (x,y),c in compare.items():exit_rates[x]+=c
    C=max(F(1),2*max(exit_rates.values())*finite_block_path_certificate(states,pi,rates))
    # This finite, deliberately loose C follows from the exact physical
    # path variance bound and E_M <= 2 max_exit(M) Var.
    probes=[Z,{x:F((x*x+3*x)%29) for x in states},
              {x:F(bit(x,0)*bit(x,5)) for x in states}]
    for f in probes:
        eM=form(compare,f,f);eL=form(rates,f,f)
        cross=sum(pi[x]*drift[x]*f[x] for x in states)
        assert eM<=C*eL
        assert cross==form(compare,Z,f)
        assert cross**2<=aM*eM
        assert eL-cross**2/(C*aM)>=0
    # DLR innovation must be checked in an unconditional Gibbs law, not
    # incorrectly conditioned on a fixed count.
    all_states=range(256)
    bonds=[(i,index[s]) for i in range(8) for s in neighbor_sites(i)
           if s in index and i<index[s]]
    halo=[(i,boundary(*s)) for i in range(8) for s in neighbor_sites(i)
          if s not in index]
    weights={x:A**(sum(bit(x,i)==bit(x,j) for i,j in bonds)
                   +sum(bit(x,i)==q for i,q in halo)) for x in all_states}
    total=sum(weights.values())
    mu={x:F(v,total) for x,v in weights.items()}
    innovation_checks=0
    for i in range(8):
        V={x:bit(x,i)-prob(x,i) for x in all_states}
        b=sum(mu[x]*prob(x,i)*(1-prob(x,i)) for x in all_states)
        assert b>0 and sum(mu[x]*V[x] for x in all_states)==0
        for j in range(8):
            assert sum(mu[x]*V[x]*bit(x,j) for x in all_states)==(b if i==j else 0)
            innovation_checks+=1
    return len(states),checks,innovation_checks,aM,C


def winding_row_flow_oracle(A):
    """Exact periodic eight-site Gibbs row with frozen vertical neighbors.

    The fixed-count finite fixture tests winding and physical routing, not
    the two-dimensional infinite-volume Gram matrix or sharpness.
    """
    from collections import defaultdict
    from itertools import combinations
    n=8
    def bit(x,i):return (x>>(i%n))&1
    # One fixed occupied and one empty vertical neighbor per site.
    # Intralayer odds remain A**(2*k-4) with k=1+two row neighbors.
    def aligned(x):
        return n+sum(bit(x,i)==bit(x,i+1) for i in range(n))
    def odds(x,i):
        return F(A)**(2*(1+bit(x,i-1)+bit(x,i+1))-4)
    def swap(x,i,j):
        i%=n;j%=n
        return x^((1<<i)|(1<<j)) if bit(x,i)!=bit(x,j) else x
    states=[sum(1<<i for i in inds) for inds in combinations(range(n),n//2)]
    mass={x:A**aligned(x) for x in states}
    total=sum(mass.values())
    pi={x:F(v,total) for x,v in mass.items()}
    def path(a,b,typ):
        # unwrapped forward row interval, even endpoints
        if b-a==2:return [(a,a+1),(a+1,b),(a,a+1)]
        inner=list(range(a+2,b,2))
        t=min(typ(i) for i in inner)
        anchors=[a]+[i for i in inner if typ(i)==t]+[b]
        spans=list(zip(anchors,anchors[1:]))
        return [edge for u,v in spans+spans[-2::-1] for edge in path(u,v,typ)]
    def run(w):
        flow=defaultdict(F);source=defaultdict(F);winding=F(0);checks=0
        for x in states:
            for color in (0,1):
                groups=defaultdict(list)
                for i in range(color,n,2):groups[odds(x,i)].append(i)
                for group in groups.values():
                    if len(group)<2:continue
                    for a,b in zip(group,group[1:]+[group[0]+n]):
                        y=swap(x,a,b)
                        assert pi[y]==pi[x]
                        delta=bit(x,a)-bit(x,b)
                        source[x]+=w[a]*delta
                        if not delta:continue
                        coef=-pi[x]*w[a]*delta/2
                        u=x;disp=0
                        for i,j in path(a,b,lambda i:odds(x,i)):
                            assert j-i==1
                            v=swap(u,i,j)
                            if u!=v:
                                flow[u,v]+=coef
                                disp+=bit(u,i)-bit(u,j)
                                checks+=1
                            u=v
                        assert u==y and disp==delta*(b-a)
                        winding+=coef*disp
        div=defaultdict(F)
        for (x,y),val in flow.items():
            div[x]-=val;div[y]+=val
        assert all(div[x]==pi[x]*source[x] for x in states)
        # Evaluate actual antisymmetrized field energy, without an inverse.
        energy=F(0)
        for x,y in set(flow)|{(y,x) for x,y in flow}:
            conductance=pi[x]*F(mass[y],mass[x]+mass[y])
            assert conductance==pi[y]*F(mass[x],mass[x]+mass[y])
            net=flow[x,y]-flow[y,x]
            energy+=net*net/(2*conductance)
        return source,winding,energy,checks
    src0,wind0,E0,c0=run((F(1),)*n)
    assert all(v==0 for v in src0.values())
    assert wind0<0 and E0>0 and c0>0
    src,wind,E,c=run(tuple(map(F,(1,1,0,-1,-1,-1,0,1))))
    assert sum(pi[x]*src[x] for x in states)==0
    assert any(src.values()) and E>0 and c>0
    return len(states),c0+c,wind0,E0,E


def winding_detour_oracle(A):
    """Exact alternative physical routes on the frozen 2x2 bilayer.

    All routes have the same modulated endpoint source. Their differences
    have exactly zero divergence, including on the nonzero modulation.
    """
    from collections import defaultdict
    sites,states,pi,rates=finite_conditional_block(A,2,4,lambda r,c,l:(r+c+l)%2)
    idx={s:i for i,s in enumerate(sites)}
    def bit(x,i):return x>>i&1
    def swap(x,i,j):return x^(1<<i)^(1<<j) if bit(x,i)!=bit(x,j) else x
    a,b=idx[(0,0,0)],idx[(0,1,0)]
    c,d=idx[(1,0,0)],idx[(1,1,0)]
    u,v=idx[(0,0,1)],idx[(0,1,1)]
    routes=[[(a,b)],[(a,c),(c,d),(d,b),(c,d),(a,c)],
            [(a,u),(u,v),(v,b),(u,v),(a,u)]]
    target=defaultdict(F);flows=[]
    for x in states:
        y=swap(x,a,b)
        if y!=x:
            val=pi[x]*rates[x,y]*(bit(x,a)-bit(x,b))/2
            target[x]-=val;target[y]+=val
    for route in routes:
        flow=defaultdict(F)
        for x in states:
            y=swap(x,a,b);z=x
            val=pi[x]*rates[x,y]*(bit(x,a)-bit(x,b))/2 if y!=x else F(0)
            for i,j in route:
                t=swap(z,i,j)
                if z!=t:
                    assert (z,t) in rates
                    flow[z,t]+=val
                z=t
            assert z==y
        div=defaultdict(F)
        for (x,y),val in flow.items():div[x]-=val;div[y]+=val
        assert dict((x,div[x]) for x in states)==dict((x,target[x]) for x in states)
        flows.append(flow)
    edges=set().union(*(set(f)|{(y,x) for x,y in f} for f in flows))
    def pair(f,g):
        return sum((f[x,y]-f[y,x])*(g[x,y]-g[y,x])/
                   (2*pi[x]*rates[x,y]) for x,y in edges)
    G=[[pair(f,g) for g in flows] for f in flows]
    assert G[0][0]>0
    # Orthogonal projection onto two divergence-free route differences:
    # do this sequentially to avoid any nonsingularity assumption.
    residual=defaultdict(F,flows[0])
    costs=[pair(residual,residual)]
    for f in flows[1:]:
        diff=defaultdict(F,{e:f[e]-flows[0][e] for e in edges})
        denom=pair(diff,diff)
        if denom:
            coef=pair(residual,diff)/denom
            residual=defaultdict(F,{e:residual[e]-coef*diff[e] for e in edges})
        costs.append(pair(residual,residual))
        assert costs[-1]<=costs[-2]
    div=defaultdict(F)
    for (x,y),val in residual.items():div[x]-=val;div[y]+=val
    assert all(div[x]==target[x] for x in states)
    return len(states),tuple(costs)


def stationary_orbit_decomposition(poly):
    """Exact finite Boolean polynomial spatial-divergence decomposition.

    Keys are square-free tuples of (axial, transverse, physical layer).
    The zero-orbit condition is necessary for a stationary current source;
    this algebra does not assert that every such polynomial is a current.
    """
    from collections import defaultdict
    def shift(m,v):
        return tuple(sorted((x+v[0],y+v[1],l) for x,y,l in m))
    groups=defaultdict(list)
    for m,t in poly.items():
        if not t:continue
        if not m:raise ValueError("nonzero constant")
        v=min(x for x,y,l in m),min(y for x,y,l in m)
        groups[shift(m,(-v[0],-v[1]))].append((v,t))
    V,W=defaultdict(F),defaultdict(F)
    for m,entries in groups.items():
        if sum(t for v,t in entries):
            raise ValueError("nonzero translation orbit sum")
        for (x,y),t in entries:
            for j in range(min(0,x),max(0,x)):
                V[shift(m,(j,0))]+=t if x>0 else -t
            for j in range(min(0,y),max(0,y)):
                W[shift(m,(x,j))]+=t if y>0 else -t
    out=defaultdict(F)
    for potential,e in ((V,(1,0)),(W,(0,1))):
        for m,t in potential.items():
            out[shift(m,e)]+=t
            out[m]-=t
    assert {m:t for m,t in out.items() if t}=={m:t for m,t in poly.items() if t}
    return tuple({m:t for m,t in p.items() if t} for p in (V,W))


def stationary_orbit_modulation_oracle():
    """Mixed-layer finite polynomial algebra; not a physical Gibbs theorem."""
    from collections import defaultdict
    from itertools import combinations
    import random
    def shift(m,v):
        return tuple(sorted((x+v[0],y+v[1],l) for x,y,l in m))
    def sym(poly):
        # Odd under simultaneous complement, even under layer interchange.
        out=defaultdict(F)
        for m,t in poly.items():
            for flipped in (0,1):
                m1=tuple(sorted((x,y,l^flipped) for x,y,l in m))
                out[m1]+=F(t,4)
                for k in range(len(m1)+1):
                    for s in combinations(m1,k):
                        out[s]-=F(t*(-1)**k,4)
        return {m:t for m,t in out.items() if t}
    a=defaultdict(F)
    shapes=(((0,0,0),(0,1,1),(1,0,0)),((0,0,0),(0,0,1)),
            ((0,0,1),))
    for j,m in enumerate(shapes,1):
        a[shift(m,(-2,1))]+=j
        a[shift(m,(1,-2))]-=2*j
        a[shift(m,(3,2))]+=j
    a=sym(a)
    V,W=stationary_orbit_decomposition(a)
    V,W=sym(V),sym(W)
    assert a and V and any(len(m)>1 and len({l for x,y,l in m})==2 for m in V)
    n=8
    rng=random.Random(58023)
    def local(poly,X,x,y):
        return sum(t for m,t in poly.items() if all(
            X[((x+i)%n,(y+j)%n,l)] for i,j,l in m))
    def fourier(poly,X):
        # Axial character i^x, exact real/imaginary rational components.
        phases=((1,0),(0,1),(-1,0),(0,-1))
        re=im=F(0)
        for x in range(n):
            u,v=phases[x%4]
            for y in range(n):
                w=local(poly,X,x,y);re+=u*w;im+=v*w
        return re,im
    nonzero=0
    for _ in range(16):
        X={(x,y,l):rng.randrange(2) for x in range(n) for y in range(n) for l in (0,1)}
        complement={s:1-v for s,v in X.items()}
        swapped={(x,y,l):X[x,y,l^1] for x,y,l in X}
        for x in range(n):
            for y in range(n):
                assert local(a,X,x,y)==(local(V,X,x+1,y)-local(V,X,x,y)
                    +local(W,X,x,y+1)-local(W,X,x,y))
                for p in (V,W):
                    assert local(p,X,x,y)==-local(p,complement,x,y)
                    assert local(p,X,x,y)==local(p,swapped,x,y)
        ar,ai=fourier(a,X);vr,vi=fourier(V,X)
        assert (-ar,-ai)==(vr-vi,vr+vi)
        nonzero+=bool(ar or ai)
    assert nonzero>0
    return nonzero


def regional_count_transfer_oracle(A):
    """Exact 2x2 frozen-halo Gibbs product, conditioned on physical half count.

    Two free outside sites in one checkerboard class provide an exact
    Poisson-binomial reservoir. Checks the conditioning algebra, not the
    volume-uniform asymptotic bound.
    """
    from collections import defaultdict
    from itertools import product
    sites=tuple((r,c,l) for r in range(2) for c in range(2) for l in (0,1))
    ix={s:i for i,s in enumerate(sites)}
    bonds=[];halo=[]
    for i,(r,c,l) in enumerate(sites):
        for s in ((r+1,c,l),(r-1,c,l),(r,c+1,l),(r,c-1,l)):
            if s in ix:
                if i<ix[s]:bonds.append((i,ix[s]))
            else:halo.append((i,(sum(s)%2)))
    def bit(x,i):return x>>i&1
    mass={x:F(A)**(sum(bit(x,i)==bit(x,j) for i,j in bonds)
            +sum(bit(x,i)==v for i,v in halo)) for x in range(256)}
    Z=sum(mass.values())
    reservoir=tuple(ix[s] for s in sites if s[2]==0 and (s[0]+s[1])%2==1)
    mask=sum(1<<i for i in reservoir)
    region=sum(1<<ix[s] for s in sites if (s[0]+s[1])%2==0)
    groups=defaultdict(list);local=defaultdict(F);match=defaultdict(F)
    for x,w in mass.items():
        groups[x&~mask].append(x)
        local[x&region]+=w/Z
        if x.bit_count()==4:match[x&region]+=w/Z
    max_point=F(0);max_match=F(0)
    for frozen,g in groups.items():
        assert len(g)==4
        norm=sum(mass[x] for x in g)
        ps=[sum(mass[x] for x in g if bit(x,i))/norm for i in reservoir]
        counts=defaultdict(F)
        for x in g:
            q=F(1)
            for i,p in zip(reservoir,ps):q*=p if bit(x,i) else 1-p
            assert q==mass[x]/norm
            counts[(x&mask).bit_count()]+=q
        max_point=max(max_point,max(counts.values()))
        prob=sum(mass[x] for x in g if x.bit_count()==4)/norm
        assert prob==counts[4-frozen.bit_count()]
        max_match=max(max_match,prob)
    c=sum(match.values());assert c>0 and max_match<=max_point<=1
    ratio=max(match[x]/(c*p) for x,p in local.items())
    assert 1<=ratio<=max_match/c
    return len(groups),len(local),c,ratio,max_match/c


def bilayer_block_count_projection_oracle(N,p):
    """Exact two-count regression for an antisymmetric mixed-layer cylinder.

    Independent Bernoulli pairs test the conditional-count algebra, not
    interacting Gibbs mixing or its thermodynamic limit.
    """
    from math import comb
    p=F(p)
    if N<2 or N%2 or not 0<p<1:
        raise ValueError("positive even block size and nondegenerate p required")
    w=[comb(N,j)*p**j*(1-p)**(N-j) for j in range(N+1)]
    raw=F(0);corrected=F(0);mean=F(0);cross1=F(0);cross2=F(0)
    for j in range(N+1):
        for l in range(N+1):
            weight=w[j]*w[l]
            # Sum over disjoint pairs: t_i t_j(v_i+v_j)-v_i v_j(t_i+t_j).
            v=F(j*l*(j-l),N*(N-1))
            q=v-p*p*(j-l)
            mean+=weight*v
            cross1+=weight*q*(j-N*p)
            cross2+=weight*q*(l-N*p)
            raw+=weight*v*v/N
            corrected+=weight*q*q/N
    assert mean==cross1==cross2==0
    expected=4*p**3*(1-p)**2*(N*p-p+1)/(N*(N-1))
    assert corrected==expected
    assert raw-corrected==2*p**5*(1-p)
    return raw,corrected


def collective_winding_row_oracle(A):
    """Exact half-count two-layer periodic row with frozen vertical halo.

    Simultaneous equal-type cell exchanges are descended into actual
    elementary horizontal swaps. Both linear and genuinely mixed-layer
    conditional innovations are checked. This is a finite routing fixture,
    not an infinite-volume Gram estimate.
    """
    from collections import defaultdict
    from itertools import combinations
    n=6
    def bit(x,c,l):return x>>(2*(c%n)+l)&1
    def aligned(x):
        return 2*n+sum(bit(x,c,l)==bit(x,c+1,l) for c in range(n) for l in (0,1))
    def prob(x,c,l):
        odds=F(A)**(2*(bit(x,c-1,l)+bit(x,c+1,l))-2)
        return odds/(1+odds)
    def typ(x,c):return (prob(x,c,0),prob(x,c,1))
    def swap(x,a,b,l):
        a%=n;b%=n
        return x^((1<<(2*a+l))|(1<<(2*b+l))) if bit(x,a,l)!=bit(x,b,l) else x
    def state_swap(x,a,b):
        return swap(swap(x,a,b,0),a,b,1)
    states=[sum(1<<i for i in ids) for ids in combinations(range(2*n),n)]
    mass={x:A**aligned(x) for x in states}
    total=sum(mass.values());pi={x:F(v,total) for x,v in mass.items()}
    def value(x,c,mode):
        p,q=typ(x,c)
        u=bit(x,c,0)-p;v=bit(x,c,1)-q
        return u+v if mode==0 else (p+q-1)*u*v
    def path(a,b,T):
        if b-a==2:
            return [(u,v,l) for l in (0,1) for u,v in ((a,a+1),(a+1,b),(a,a+1))]
        inner=list(range(a+2,b,2))
        t=min(T(i) for i in inner)
        anchors=[a]+[i for i in inner if T(i)==t]+[b]
        spans=list(zip(anchors,anchors[1:]))
        return [edge for u,v in spans+spans[-2::-1] for edge in path(u,v,T)]
    def run(w,mode):
        flow=defaultdict(F);source=defaultdict(F);wind=F(0);checks=0
        for x in states:
            for color in (0,1):
                groups=defaultdict(list)
                for c in range(color,n,2):groups[typ(x,c)].append(c)
                for group in groups.values():
                    if len(group)<2:continue
                    for a,b in zip(group,group[1:]+[group[0]+n]):
                        y=state_swap(x,a,b)
                        assert pi[y]==pi[x]
                        diff=value(x,a,mode)-value(x,b,mode)
                        assert value(y,a,mode)-value(y,b,mode)==-diff
                        source[x]+=w[a]*diff
                        if not diff:continue
                        coef=-pi[x]*w[a]*diff/2
                        u=x;disp=0
                        for i,j,l in path(a,b,lambda c:typ(x,c)):
                            assert j-i==1
                            v=swap(u,i,j,l)
                            if v!=u:
                                flow[u,v]+=coef
                                disp+=bit(u,i,l)-bit(u,j,l)
                                checks+=1
                            u=v
                        assert u==y
                        assert disp==(b-a)*sum(bit(x,a,l)-bit(x,b,l) for l in (0,1))
                        wind+=coef*disp
        div=defaultdict(F)
        for (x,y),val in flow.items():
            div[x]-=val;div[y]+=val
        assert all(div[x]==pi[x]*source[x] for x in states)
        assert sum(pi[x]*source[x] for x in states)==0
        return flow,source,wind,checks
    def pair(f,g):
        edges=set(f)|set(g)|{(y,x) for x,y in set(f)|set(g)}
        return sum((f[x,y]-f[y,x])*(g[x,y]-g[y,x])/
                   (2*pi[x]*F(mass[y],mass[x]+mass[y])) for x,y in edges)
    one=(F(1),)*n;mod=tuple(map(F,(2,1,-1,-2,-1,1)))
    f0,s0,b0,c0=run(one,0)
    f1,s1,b1,c1=run(one,1)
    _,sm0,_,cm0=run(mod,0)
    _,sm1,_,cm1=run(mod,1)
    assert all(v==0 for v in s0.values()) and all(v==0 for v in s1.values())
    assert any(sm0.values()) and b0<0 and c0>0 and cm0>0
    if A>1:
        assert c1>0 and cm1>0 and any(sm1.values())
    # Optimize at the same EXACT finite winding displacement, not the
    # thermodynamic calibration: project along a zero-winding direction.
    residual=defaultdict(F,{e:f1[e]-b1/b0*f0[e] for e in set(f0)|set(f1)})
    base=pair(f0,f0);denom=pair(residual,residual);cross=pair(f0,residual)
    coef=cross/denom if denom else F(0)
    cost=base-cross*coef
    assert 0<cost<=base
    opt=defaultdict(F,{e:f0[e]-coef*residual[e] for e in set(f0)|set(f1)})
    assert pair(opt,opt)==cost
    if denom:
        assert pair(opt,residual)==0
    div=defaultdict(F)
    actual_wind=F(0)
    for (x,y),v in opt.items():
        div[x]-=v;div[y]+=v
        matches=[(c,l) for c in range(n) for l in (0,1)
                 if swap(x,c,c+1,l)==y and x!=y]
        assert len(matches)==1
        c,l=matches[0]
        actual_wind+=v*(bit(x,c,l)-bit(x,c+1,l))
    assert all(v==0 for v in div.values())
    assert actual_wind==b0
    # In the unconditional local product law the mixed innovation has
    # exactly zero charge covariance for every realizable probability pair.
    probs=[F(A)**d/(1+F(A)**d) for d in (-2,0,2)]
    for p in probs:
        for q in probs:
            mu=[(p if x else 1-p)*(q if y else 1-q) for x,y in ((0,0),(0,1),(1,0),(1,1))]
            v=[(p+q-1)*(x-p)*(y-q) for x,y in ((0,0),(0,1),(1,0),(1,1))]
            assert sum(m*z for m,z in zip(mu,v))==0
            assert sum(m*z*(x+y) for m,z,(x,y) in zip(mu,v,((0,0),(0,1),(1,0),(1,1))))==0
    return len(states),c0+c1+cm0+cm1,base,cost
