"""WP37: rational finite-rate certificates for the uniform canonical ring."""
from fractions import Fraction as F
from evidence_weighted import sqrt_bounds, scalar_sensor_bound

PI_UP = F(22, 7)


def edge_covariances(n):
    if n < 6 or n % 2:
        raise ValueError("even half-filled ring, N>=6")
    p = F(n, 2*(n-1))
    return p, p*(1-p), F(n, 4*(n-1))-p*p, F(n, 2*(n-1)**2*(n-3))


def weighted_variance(n, weights):
    """Exact variance of sum w_i I_i, including signed cross-mode weights."""
    w = tuple(map(F, weights))
    if len(w) != n:
        raise ValueError("one weight per edge")
    _, c0, c1, c2 = edge_covariances(n)
    return ((c0-c2)*sum(x*x for x in w)
            +2*(c1-c2)*sum(w[i]*w[(i+1)%n] for i in range(n))
            +c2*sum(w)**2)


def validate_mode(n, mode):
    k, phase = mode
    if type(k) is not int or not 1 <= k < F(n, 4) or phase not in ("cos", "sin"):
        raise ValueError("normalized distinct real Fourier modes below N/4")


def bracket_pair(n, a, b):
    """Upper enclosure of E|Gamma_ab/(2 sqrt(A_a A_b))-chi delta_ab|."""
    validate_mode(n, a)
    validate_mode(n, b)
    j, k = a[0], b[0]
    p, c0, c1, c2 = edge_covariances(n)
    if a == b:
        mean, sq = 1, F(3, 2*n)
        overlap = F(1,n)+F(1,2*n)*(1-(4*PI_UP*j/n)**2/2)
    elif j == k:
        mean, sq = 0, F(1, 2*n)
        overlap = sq*(1-(4*PI_UP*j/n)**2/2)
    else:
        mean, sq = 0, F(1,n)
        overlap = F(1,2*n)*(2-((2*PI_UP*(j-k)/n)**2+(2*PI_UP*(j+k)/n)**2)/2)
    overlap = max(-sq, overlap)
    variance_upper = (c0-c2)*sq+2*(c1-c2)*overlap+c2*mean**2
    return sqrt_bounds(variance_upper+(p-F(1,2))**2*mean**2)[1]/2


def endpoint(n, e):
    time, k, phase = e
    t = F(time)
    if t < 0:
        raise ValueError("nonnegative deterministic time")
    validate_mode(n, (k,phase))
    return t,k,phase


def kernel_attenuation(endpoints):
    """Upper bound on exp(-sum A_j (s_j-min s)), using A_j>=16 k_j^2."""
    start = min(t for t,k,p in endpoints)
    x = sum(16*k*k*(t-start) for t,k,p in endpoints)
    return (1+x/8)**(-8)


def pair_overlap(a,b):
    j,k=a[1],b[1]
    # 16 k^2 <= A_k <= 20 k^2.
    return min(F(1), F(5*j*k,2*(j*j+k*k)))*kernel_attenuation((a,b))


def triple_jump(n, a,b,c):
    """Integrated expected sum of absolute ordered triple jump products."""
    p,_,_,_=edge_covariances(n)
    eps=(a,b,c)
    # Any one factor can be bounded by its pointwise Fourier jump.
    # The other pair uses sum |u_j u_k| <= 1 and exact stationary activity p.
    j,k,l=(e[1] for e in eps)
    J=F(66,7)/(n*sqrt_bounds(n)[0])
    return p*F(5*j*k*l,4*(j*j+k*k+l*l))*J*kernel_attenuation(eps)


def transport(n, endpoints, D2=1, D3=1, resolved=True):
    """Bound for finite-rate OU at lambda=1, no inverse-energy drift."""
    eps=tuple(endpoint(n,e) for e in endpoints)
    D2,D3=F(D2),F(D3)
    if min(D2,D3)<0:
        raise ValueError("nonnegative derivative norms")
    if not eps:
        return F(0),F(0)
    pair=sum(bracket_pair(n,a[1:],b[1:])*(pair_overlap(a,b) if resolved else 1)
             for a in eps for b in eps)*D2/2
    if resolved:
        cubic=sum(triple_jump(n,a,b,c) for a in eps for b in eps for c in eps)*D3/6
    else:
        p,*_=edge_covariances(n)
        J=F(66,7)*max(e[1] for e in eps)/(n*sqrt_bounds(n)[0])
        cubic=D3*len(eps)**3*J*p/12
    return pair,cubic


def menu_certificate(n, endpoints, cuts, t=F(1,2)):
    """Fresh single-coordinate slot per deterministic menu entry; signed L1."""
    eps=tuple(endpoint(n,e) for e in endpoints)
    cuts=tuple(cuts)
    if len(cuts)!=len(eps) or any(type(x) is not int or x<0 for x in cuts):
        raise ValueError("nonnegative threshold count per slot")
    if F(t)!=F(1,2):
        raise ValueError("this calibrated wrapper uses half reveal (H2,H3<=1)")
    eta=scalar_sensor_bound(n,sum(cuts),t)
    p,c=transport(n,eps)
    return eta,p,c,min(F(2),eta+p+c)


def pushforward(law, policy):
    """Finite exact data-processing reference, policy returns transcript."""
    out={}
    for word,p in law.items():
        p=F(p)
        if p<0:
            raise ValueError("negative probability")
        key=policy(word)
        out[key]=out.get(key,F(0))+p
    if sum(out.values())!=1:
        raise ValueError("not a probability law")
    return out


def l1(p,q):
    return sum(abs(p.get(k,0)-q.get(k,0)) for k in p.keys()|q.keys())
