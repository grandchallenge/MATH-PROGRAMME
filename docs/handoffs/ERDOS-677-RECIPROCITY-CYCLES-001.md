# Erdős #677: reciprocity-cycle barrier and exact rational inverse

**Status:** PROVED_ON_PAPER_UNADJUDICATED (candidate mathematical deductions and exact author-side replay; no independent specialist adjudication, novelty claim, new ratio exclusion, or solution of #677).

Date: 2026-12-09. Continuation of [three-destination transport](ERDOS-677-THREE-DESTINATION-TRANSPORT-001.md), merged PR #4248, protected merge 2b0e72487a0e95cb1fb1c1d995cd076f7cb681e9 and blob 51884c7b63a8f1693719739aee379b2fc3e60c17. Target: [Erdős #677](https://www.erdosproblems.com/677), length seven. The new preprint of Thomas Julsgaard, [Erdős's least common multiple problem for block lengths five and six](https://aixiv.online/abs/2612.03214), v1 dated 2026-12-09, reports proofs for lengths five and six and a much stronger length-seven frontier. Section 10, Proposition 10.2 reports all 49 large-prime packets nontrivial beyond an explicit threshold and asymptotic exponents 1/7 for each. Theorem 10.4 reports exclusion of earlier starts up to $2^{134217728}$. Corollary 10.5 and Theorem 10.6 give an effective irrationality-measure target below 14/5 and a scalar rational-function contact barrier. Printed pages 24 and 25 were inspected as page images. External certificates have not been independently replayed here; these are attributed reported results, not GCL certification. They supersede the weaker length-seven sparse-support obstruction in our preceding handoff, so we test a different collective constraint rather than repeat it.

## 1. Exact row, column, and diagonal factorizations

Let $x=n+1$, $y=m+1$ be the first entries, $y\geq x+7$, and set $X=x+3$, $Y=y+3$. Put $F(z)=z(z^2-1)(z^2-4)(z^2-9)$, and let $D(x)$ be the ratio of the product of the seven entries starting at $x$ to their LCM. Equal LCM implies $aF(Y)=bF(X)$, where $b/a=D(y)/D(x)>1$ is reduced. There are 22 possible ratios, from the exact period-60 table with 12 defect values.

Let $S$ be the primes dividing $30(b-a)(b+a)$. For any positive integer $L$ write $L=c_LU_L$ where $c_L$ is its part supported on $S$. For each prime outside $S$ in the common LCM, assign its maximal power to the unique pair of entries containing it, and let $W_{ij}$ be the product assigned to cell $(i,j)$, with $0\leq i,j\leq6$. The packets are pairwise coprime and coprime to $S$. Thus the stripped parts of $x+i$ and $y+j$ are the products of packets in their row and column.

There are two more exact equations:

$$
U_{Y-X}=\prod_{i=0}^6 W_{ii},\qquad U_{Y+X}=\prod_{i=0}^6 W_{i,6-i}.
$$

For a prime $p$ outside $S$ dividing $Y-X$, reduction of $a(F(Y)-F(X))=(b-a)F(X)$ gives $F(X)=0$ modulo $p$. Its root modulo $p$ is simple, because $p>6$. The divided difference of $F$ is congruent to its nonzero derivative modulo $p$, so the exact valuation of $Y-X$ equals that of $F(X)$; the corresponding prime power is assigned to a diagonal packet. Conversely every such packet divides $Y-X$. For $Y+X$, use oddness of $F$ and $a(F(Y)+F(X))=(b+a)F(X)$, obtaining the other diagonal. No assertion of originality of these factorizations is made.

## 2. Complete quadratic-character relaxation for the sixteen lines

Let $G$ range over the seven rows, seven columns, and two diagonals of the grid, and let $L_G$ be the corresponding linear form from Section 1. For a cell $v=(i,j)$ outside $G$, the value of $L_G$ modulo $W_v$ equals a nonzero signed integer $\delta_{vG}$ of absolute value at most six: it is $r-i$ for row $r$, $s-j$ for column $s$, $i-j$ for the main diagonal, or $6-i-j$ for the opposite diagonal. Thus every collision implies

$$
\prod_{w\in G}\left(\frac{W_w}{W_v}\right)=\left(\frac{\delta_{vG}c_{L_G}}{W_v}\right).
$$

The denominators are positive odd integers, coprime to all numerator constants; the inverse of the symbol of $c_{L_G}$ equals itself. Introduce one bit for each character of $W_v$ with numerator minus one or a prime of $S$. Denote the minus-one bit by $\epsilon_v$. Line-product identities imply that the XOR of character signatures on each $G$ equals the signature of $U_{L_G}$. For ordered cells $v<w$, introduce a bit $z_{vw}$ for the symbol with numerator $W_w$ and denominator $W_v$. In the reverse order, quadratic reciprocity changes the bit by $\epsilon_v\epsilon_w$. Each displayed equation therefore gives a linear equation in the pair bits with a right side linear in the signatures plus a quadratic expression in the minus-one bits.

For the fourteen-line system there are 588 equations in 1176 pair bits, rank 510 and dependency dimension 78. For clarity, the fourteen-line kernel can also be derived without computation. A dependency assigns coefficients $C_{ir;j}$ to the row equations and $D_{js;i}$ to the column equations, symmetric in the indicated pair of row or column indices by the same-column and same-row pair tests. For distinct row and column indices the remaining condition is $C_{ir;j}+C_{ir;s}=D_{js;i}+D_{js;r}$ over the two-element field. Choosing row and column zero as references gives a general solution: the base values at the reference row or column, plus differences of a cell potential $T_{ij}$ with reference row and column zero. The dimension is $2\binom72+6^2=78$. The base dependencies are ordinary reciprocity for pairs of row or column products. For a single-cell mixed potential, the sign correction reduces to $\epsilon(U_{\rm row})\epsilon(U_{\rm col})+\epsilon_v$, since the two intersecting products share just the cell packet. This makes the mixed dependencies linear in the signatures after fixing the row and column margins.

For the sixteen-line system, exact binary elimination gives 672 equations, rank 581 and 91 dependencies. The line incidence matrix has rank 15, so the homogeneous margin constraints on the minus-one bits have nullity 34. For each of the 91 dependencies, the replay constructs its quadratic reciprocity correction and checks that its polar bilinear form vanishes on every pair of basis vectors of this nullspace. Hence the correction is affine linear on each fixed-margin affine space. It can be expressed by evaluation at a particular solution and at its translates by the nullspace basis. This turns all compatibility conditions into a single binary linear system on the character signatures; the verifier also solves the full pair-symbol system and rechecks its equations. The ranks and checks are finite exact arithmetic, not estimates.

## 3. Non-exclusion result for all residue pairs

For every ordered pair of residue classes modulo 60 with increasing defect, we construct at least one compatible local profile. This is not an enumeration of all local profiles. For every prime $p$ in the relevant set $S$, let $u$ be the largest exponent with $p^u\leq6$, taking zero if none, and let $w=3$ for 2 and 1 otherwise. Choose a root chart $x=-i+p^{u+w}z$ with $i$ matching the prescribed residue modulo $p^u$; likewise choose the chart for $y$. The product divided by $p^{u+w+v_p(D)}$ reduces to a nonzero linear function of $z$ modulo $p$. Hensel digit lifting permits its unit value to be set equal to the unit part of $D$, so the corresponding LCM has exact maximal valuation $u+w$ and prescribed unit 1 modulo increasing powers. The lifts are refined until the valuations and needed units of all sixteen linear forms are fixed. This terminates for the two diagonal forms: exact local equality of the normalized products with distinct defect ratio rules out local equality $X=Y$ or $X=-Y$ when the products are nonzero. CRT then gives positive disjoint representatives realizing the chosen finite local data. They are not integer product-equation solutions. For the fourteen-line check only primes 2, 3, 5 and simpler direct charts are needed.

For every one of the 1605 increasing-defect residue pairs, the fourteen-line and sixteen-line character systems were soluble. All 22 ratios survive each test. The additional two diagonals therefore do not make this quadratic-character relaxation an exclusion certificate. Every signature pattern for a packet is obtainable by a prime in an admissible residue class: choose its residue modulo 8 and independent Legendre symbols at the odd primes of $S$. Given abstract pairwise symbol bits compatible with reciprocity, choose the 49 primes successively by CRT and Dirichlet's theorem, prescribing their symbols with all previously chosen primes. The reverse symbols follow by reciprocity. Hence actual pairwise distinct primes realize these abstract character patterns, even though they need not satisfy any of the exact integer line products. This is the precise limit of the negative result. It excludes no ratio or interval length and does not establish that higher residue symbols or magnitude-sensitive constraints are useless.

## 4. Exact inverse for the best scalar approximation

Julsgaard's Lemma 10.3 uses the reduced fraction $p/q=(Y^2-4)/(X^2-4)$, approximating $(b/a)^{2/7}$ with fourth-order contact. Here is a separate elementary inverse, useful if a candidate fraction is supplied. It avoids searching over the unknown common factor or factoring large integers; no all-height exclusion is claimed.

Put $z=X^2-4\geq12$ and $v=p/q>1$. Then

$$
F(X)^2=z^7 W(z),\qquad W(z)=(1+4/z)(1+3/z)^2(1-5/z)^2.
$$

The product equation gives $(b/a)^2=v^7 W(vz)/W(z)$. On $z>5$ the logarithmic derivative

$$
\phi(z)=zW'(z)/W(z)=10/(z-5)-4/(z+4)-6/(z+3)
$$

is positive and strictly decreasing. Its derivative is the sum of three terms:

$$
\begin{aligned}
\phi'(z)={}&-10/(z-5)^2\\
&+4/(z+4)^2\\
&+6/(z+3)^2<0.
\end{aligned}
$$

The two positive terms together are strictly smaller than $10/(z-5)^2$. Thus $W$ increases to 1 and $W(vz)/W(z)$ strictly decreases for any fixed $v>1$. Consequently a fixed fraction and fixed ratio yield at most one positive pair of centers with $X\geq4$ and $Y>X$.

For an effective inverse, write $X^2-4=gq$, $Y^2-4=gp$ where $g$ is a positive integer. Set $\Delta=b^2q^7-a^2p^7$. Necessarily $\Delta>0$. Expanding $W$ gives

$$
\begin{aligned}
1-W(z)={}&42/z^2+44/z^3\\
&-465/z^4-900/z^5\\
&<46/z^2.
\end{aligned}
$$

Also, $W(z)>2/3$ for $z\geq12$. Hence

$$
0<(b/a)^2-v^7<69(b/a)^2/z^2,\qquad g^2\Delta<69b^2q^5.
$$

This provides an explicit integer upper bound for $g$. On the interval $\lceil12/q\rceil\leq g\leq\lfloor\sqrt{69b^2q^5/\Delta}\rfloor$ the sign of the polynomial

$$
a^2p^2(gp+4)(gp+3)^2(gp-5)^2-b^2q^2(gq+4)(gq+3)^2(gq-5)^2
$$

changes from positive to negative across at most one root, by the monotonicity above. Binary search with exact integer comparisons tests the root, and exact square tests on $gq+4,gp+4$ recover the only possible centers. Disjointness and the true LCM equality are then checked directly. This is a per-fraction inverse, not a bound on the possible fractions. All 500 generated product-equation controls and seven genuine overlapping equal-LCM controls were recovered. The small regression tested 51062 fractions over all 22 ratios with denominators at most 50. Its six product-equation hits overlap, and this regression does not extend the external all-height search frontier.

## 5. Disposition

The new preprint makes a larger search and weaker packet-support estimates unproductive. The character tests eliminate one specific global compatibility route as a sufficient obstruction, not any collision branch. The inverse gives an exact reconstruction mechanism for candidate approximants. Neither produces an effective height bound at length seven. The remaining decisive requirement is an effective obstruction to the magnitude-sensitive simultaneous integer product equations, or an effective restricted irrationality measure for the special fractions that arise from them. An unrestricted effective measure below 14/5 would suffice by the cited preprint; no such measure has been established here. No new work package, status promotion, or mathematical certification is requested. No novelty assertion is made before specialist source review.

## 6. Exact author-side replay

The following three sources and their local observed outputs are embedded for reproducibility. The complete local archive SHA-256 is 95845a212cc260c52290182a15ed3c2fe2cae7faeb83f7782bc5862958050aaf. It was transferred to CHAD with its hash verified, all six source/output hashes verified, and all three scripts executed there with byte-identical outputs (CHAD execution receipt 79647531aa17b1a3efb773bf5437712c877ac498bb6941a48c118f378824f825). This is separate author-side replay, not independent mathematical attestation. A preliminary enumeration of billions of local profile combinations timed out and was replaced by constructive Hensel-CRT profiles, since one compatible profile per residue pair suffices for the stated non-exclusion result.

```text
6c7b4b402126c042f045daa96ebabd25355df523d8a8d1fb1db07867f4b7d2cc  verify.py
1cbc21e9d349ef8b3d6929f230948aa49fc944cf3d73bf0d15adf8ff11b68a0c  replay.txt
31c7c9756907e3dc8cd93ce3b02306667677d26c5b1c84f9931f412eab8b3cd7  diagonal.py
93aca3aec0f446f247d87c23dbfa0189036beeb32a1d76b142d9aa4f1e9762d9  diagonal-replay.txt
a697395a1c776f57804a57944c932a44cc22bb49a696f975496fb9fa86c465dc  invert.py
6a58374c3aa1703e2802d28b2727a57e8e0d772ac2cfabbdb8eb84e7c10fe7e6  invert-replay.txt
```

### verify.py

```python
"""Exact quadratic-character transport relaxation for k=7.
No actual LCM collision, no solution to integer row/column products claimed.
Only Python standard library. Starts X are first entries (n+1).
"""
from itertools import combinations, product
from fractions import Fraction
from collections import Counter
from math import gcd, lcm, prod

K=7
PR=(2,3,5)
V=[(i,j) for i in range(K) for j in range(K)]
PAIRS=list(combinations(range(K*K),2))
PAIR_INDEX={p:i for i,p in enumerate(PAIRS)}

def valuation(z,p):
    assert z!=0
    e=0
    while z%p==0: z//=p; e+=1
    return e,z

def defect(X):
    xs=range(X,X+K)
    return prod(xs)//lcm(*xs)

def signmask(z):
    """Exponent vector of a signed {2,3,5}-smooth integer, mod two."""
    s=int(z<0); z=abs(z)
    for h,p in enumerate(PR,1):
        e,z=valuation(z,p); s|=(e%2)<<h
    assert z==1
    return s

def sig(z):
    """Bits for (-1/z),(2/z),(3/z),(5/z); z positive and coprime to 30."""
    assert z>0 and gcd(z,30)==1
    return (int(z%4==3) | (int(z%8 in (3,5))<<1)
            | ((int(z%3==2)^int(z%4==3))<<2) | (int(z%5 in (2,3))<<3))

def dot(a,b): return (a&b).bit_count()%2

def jacobi(a,n):
    assert n>0 and n%2==1
    a%=n; out=1
    while a:
        while a%2==0:
            a//=2
            if n%8 in (3,5):out=-out
        a,n=n,a
        if a%4==n%4==3:out=-out
        a%=n
    return out if n==1 else 0

def crt(rs,ms):
    x=0;M=1
    for r,m in zip(rs,ms):
        x+=M*((r-x)*pow(M,-1,m)%m);M*=m
    return x%M,M

def make_local_X(r):
    """For each defect residue r of X modulo 60, choose local M unit=1.
    Same maximal valuations E=(5,2,2) for all classes. Exact finite CRT.
    """
    D=defect(r if r else 60); residues=[];moduli=[]
    for p,u,w in ((2,2,3),(3,1,1),(5,1,1)):
        E=u+w;mod=p**w
        i=next(i for i in range(K) if (r+i)%p**u==0)
        ad=prod(j-i for j in range(K) if j!=i)
        va,ua=valuation(ad,p);vd,ud=valuation(D,p)
        assert va==vd
        z=(ud*pow(ua,-1,mod))%mod
        assert gcd(z,p)==1
        residues.append(-i+p**E*z);moduli.append(p**(E+w))
    X,M=crt(residues,moduli)
    if X==0:X+=M
    assert X%60==r and defect(X)==D
    return X,M

def strip(X):
    S=[];U=[]
    for x in range(X,X+K):
        u=x
        for p in PR:_,u=valuation(u,p)
        S.append(x//u);U.append(u)
    return S,U

def add_eq(basis,mask,rhs):
    while mask:
        h=mask.bit_length()-1
        if h not in basis:basis[h]=(mask,rhs);return True
        a,b=basis[h];mask^=a;rhs^=b
    return rhs==0

def solution(basis):
    z=0
    for h,(mask,rhs) in sorted(basis.items()):
        if dot(mask,z)!=rhs:z|=1<<h
    assert all(dot(mask,z)==rhs for mask,rhs in basis.values())
    return z

def signature_solution(S,U,T,W):
    """Assign a signature to every W_ij from margins and mixed cycles."""
    us=list(map(sig,U));vs=list(map(sig,W));S=list(map(signmask,S));T=list(map(signmask,T))
    basis={};idx=lambda i,j:4*(K*i+j)
    equations=[]
    for i in range(K):
        for h in range(4):equations.append((sum(1<<(idx(i,j)+h) for j in range(K)),(us[i]>>h)&1))
    for j in range(K):
        for h in range(4):equations.append((sum(1<<(idx(i,j)+h) for i in range(K)),(vs[j]>>h)&1))
    for i,j in V:
        a=1  # epsilon(W_ij) on right, moved to left
        for r in range(K):
            if r!=i:a^=signmask(r-i)^S[r]
        for s in range(K):
            if s!=j:a^=signmask(s-j)^T[s]
        mask=a<<idx(i,j)
        for r in range(K):
            if r!=i:mask^=(signmask(i-r)^S[i])<<idx(r,j)
        for s in range(K):
            if s!=j:mask^=(signmask(j-s)^T[j])<<idx(i,s)
        equations.append((mask,(us[i]&1)*(vs[j]&1)))
    for mask,rhs in equations:
        if not add_eq(basis,mask,rhs):return None,len(basis)
    z=solution(basis)
    assert all(dot(mask,z)==rhs for mask,rhs in equations)
    return [(z>>(4*h))&15 for h in range(K*K)],len(basis)

# For each ordered pair of cells, let symbol bit (W_b/W_a) be base bit
# for a<b and base XOR epsilon(a)epsilon(b) for a>b.
def make_full_system():
    equations=[]
    for a,(i,j) in enumerate(V):
        for side in (0,1):
            for r in range(K):
                if r==V[a][side]:continue
                cells=[b for b,p in enumerate(V) if p[side]==r]
                mask=sum(1<<PAIR_INDEX[tuple(sorted((a,b)))] for b in cells)
                equations.append((a,side,r,cells,mask))
    return equations

FULL=make_full_system()

def full_solution(S,T,sigs):
    basis={};rows=[]
    for a,side,r,cells,mask in FULL:
        rhs=dot(signmask((r-V[a][side])*(S if side==0 else T)[r]),sigs[a])
        rhs^=sum((sigs[a]&1)*(sigs[b]&1) for b in cells if a>b)%2
        rows.append((mask,rhs))
        if not add_eq(basis,mask,rhs):return None,len(basis)
    z=solution(basis)
    assert all(dot(mask,z)==rhs for mask,rhs in rows)
    return z,len(basis)

def main():
    # all character patterns are attained by units modulo 120.
    assert {sig(x) for x in range(1,120) if gcd(x,120)==1}==set(range(16))
    # Check sign-character arithmetic directly against the Jacobi algorithm.
    for x in range(1,120):
        if gcd(x,120)!=1:continue
        for j,a in enumerate((-1,2,3,5)):assert (jacobi(a,x)==-1)==bool(sig(x)&(1<<j))
    profiles={r:make_local_X(r) for r in range(60)}
    mod=profiles[0][1];assert all(M==mod for _,M in profiles.values())
    ratios=Counter();rank_counts=Counter();full_ranks=Counter();cases=0
    for r,s in product(range(60),repeat=2):
        X=profiles[r][0];Y=profiles[s][0]
        R=Fraction(defect(Y),defect(X))
        if R<=1:continue
        Y+=mod*(1+max(0,(X+K-Y)//mod));assert Y>=X+K
        MX=lcm(*range(X,X+K));MY=lcm(*range(Y,Y+K))
        for p,E,w in ((2,5,3),(3,2,1),(5,2,1)):
            ex,ux=valuation(MX,p);ey,uy=valuation(MY,p)
            assert ex==ey==E and ux%(p**w)==uy%(p**w)==1
        S,U=strip(X);T,W=strip(Y)
        # Check row/column Jacobi equations in actual separate consecutive windows.
        for i,j in combinations(range(K),2):
            assert gcd(U[i],U[j])==gcd(W[i],W[j])==1
            assert jacobi(U[j],U[i])==jacobi((j-i)*S[j],U[i])
            assert jacobi(W[j],W[i])==jacobi((j-i)*T[j],W[i])
        sigs,rank=signature_solution(S,U,T,W);assert sigs is not None
        z,frank=full_solution(S,T,sigs);assert z is not None and frank==510
        rank_counts[rank]+=1;full_ranks[frank]+=1;ratios[R]+=1;cases+=1
    assert cases==1605 and len(ratios)==22
    print('CRT modulus',mod,'local profiles',len(profiles))
    print('PASS',cases,'ordered residue pairs,',len(ratios),'ratios')
    print('signature equation ranks',dict(sorted(rank_counts.items())))
    print('full Jacobi equations',len(FULL),'pair variables',len(PAIRS),'rank',dict(full_ranks))
    for R,count in sorted(ratios.items()):print('ratio',R,'compatible residue pairs',count)
    print('All pairs have a simultaneous reciprocity-sign assignment. No actual LCM collision asserted.')
if __name__=='__main__':main()
```

Observed output:

```text
CRT modulus 864000 local profiles 60
PASS 1605 ordered residue pairs, 22 ratios
signature equation ranks {87: 130, 88: 1475}
full Jacobi equations 588 pair variables 1176 rank {510: 1605}
ratio 6/5 compatible residue pairs 36
ratio 5/4 compatible residue pairs 60
ratio 4/3 compatible residue pairs 52
ratio 3/2 compatible residue pairs 78
ratio 5/3 compatible residue pairs 72
ratio 2 compatible residue pairs 195
ratio 12/5 compatible residue pairs 24
ratio 5/2 compatible residue pairs 90
ratio 3 compatible residue pairs 156
ratio 10/3 compatible residue pairs 36
ratio 15/4 compatible residue pairs 24
ratio 4 compatible residue pairs 130
ratio 5 compatible residue pairs 180
ratio 6 compatible residue pairs 78
ratio 20/3 compatible residue pairs 24
ratio 15/2 compatible residue pairs 36
ratio 10 compatible residue pairs 90
ratio 12 compatible residue pairs 52
ratio 15 compatible residue pairs 72
ratio 20 compatible residue pairs 60
ratio 30 compatible residue pairs 36
ratio 60 compatible residue pairs 24
All pairs have a simultaneous reciprocity-sign assignment. No actual LCM collision asserted.
```

### diagonal.py

```python
"""Test extended row-column-and-two-diagonal quadratic character relaxation.
A compatible abstract Jacobi assignment is not an actual transport matrix.
"""
from itertools import product, combinations
from collections import Counter
from fractions import Fraction
from math import gcd,prod,lcm
from verify import K,V,PAIRS,PAIR_INDEX,valuation,defect,crt,jacobi,add_eq,solution,dot

G=[set(a for a,(i,j) in enumerate(V) if i==r) for r in range(K)]
G += [set(a for a,(i,j) in enumerate(V) if j==r) for r in range(K)]
G += [set(a for a,(i,j) in enumerate(V) if i==j),set(a for a,(i,j) in enumerate(V) if i+j==6)]
GM=[sum(1<<a for a in g) for g in G]
E=[];B={};DEPS=[]
for a in range(49):
    for g,S in enumerate(G):
        if a in S:continue
        mask=sum(1<<PAIR_INDEX[tuple(sorted((a,b)))] for b in S)
        E.append((a,g,mask));dep=1<<(len(E)-1)
        while mask:
            h=mask.bit_length()-1
            if h not in B:B[h]=(mask,dep);break
            m,d=B[h];mask^=m;dep^=d
        if not mask:DEPS.append(dep)
assert (len(E),len(B),len(DEPS))==(672,581,91)

def bits(n):
    while n:
        h=(n&-n).bit_length()-1;yield h;n&=n-1

# Nullspace of 16 line margins (15 independent).
mb={}
for m in GM:assert add_eq(mb,m,0)
free=sorted(set(range(49))-set(mb));NV=[]
for f in free:
    z=1<<f
    for h,(m,r) in sorted(mb.items()):
        if dot(m,z):z|=1<<h
    assert all(dot(m,z)==0 for m in GM);NV.append(z)
assert len(NV)==34

# Q_dep is the homogeneous quadratic reciprocity correction.
# Its polarization vanishes on the nullspace of the margins: exact finite test.
DATA=[]
for dep in DEPS:
    adj=[0]*49;upper=[0]*49
    for l in bits(dep):
        a,g,_=E[l]
        for b in G[g]:
            if b<a:upper[a]^=1<<b;adj[a]^=1<<b;adj[b]^=1<<a
    def Q(z):return sum(dot(upper[a],z) for a in bits(z))%2
    def polar(z):
        q=0
        for a in bits(z):q^=adj[a]
        return q
    ws=[polar(v) for v in NV]
    assert all(dot(w,v)==0 for w in ws for v in NV)
    DATA.append((tuple(bits(dep)),upper,ws,[Q(v) for v in NV]))

def primes(n):
    z=abs(n);p=2;out=[]
    while p*p<=z:
        if z%p==0:
            out.append(p)
            while z%p==0:z//=p
        p+=1
    if z>1:out.append(z)
    return out

def make_local_XY(r,s,ps):
    D0,D1=defect(r or 60),defect(s or 60)
    residues=[[],[]];mods=[]
    for p in ps:
        u=0
        while p**(u+1)<=6:u+=1
        w=3 if p==2 else 1;ex=u+w
        # For extra primes take different, nonopposite roots, avoid high D,S.
        i0=next(i for i in range(7) if (r+i)%p**u==0)
        i1=next(i for i in range(7) if (s+i)%p**u==0) if u else 1
        if not u:i0=0
        def lift(i,D,h):
            d,du=valuation(D,p)
            A=prod(j-i for j in range(7) if j!=i)
            da,au=valuation(A,p);assert da==d
            z=du*pow(au,-1,p)%p;assert z
            for t in range(1,h):
                mod=p**(t+1);step=p**t
                opts=[z+c*step for c in range(p)
                      if (prod(-i+p**ex*(z+c*step)+j for j in range(7))//p**(ex+d)-du)%mod==0]
                assert len(opts)==1;z=opts[0]
            X=-i+p**ex*z
            assert X>0 and (prod(X+j for j in range(7))//p**(ex+d)-du)%p**h==0
            return X
        h=w+2
        while True:
            x,y=lift(i0,D0,h),lift(i1,D1,h)
            forms=list(range(x,x+7))+list(range(y,y+7))+[y-x,x+y+6]
            if all(z!=0 and valuation(z,p)[0]+w<=ex+h for z in forms):break
            h+=2;assert h<30
        residues[0].append(x);residues[1].append(y);mods.append(p**(ex+h))
    X,M=crt(residues[0],mods);Y,N=crt(residues[1],mods);assert M==N
    X=X or M;Y+=M*(1+max(0,(X+7-Y)//M));assert Y>=X+7
    assert X%60==r and Y%60==s
    MX=lcm(*range(X,X+7));MY=lcm(*range(Y,Y+7))
    for p in ps:
        ex,ux=valuation(MX,p);ey,uy=valuation(MY,p);w=3 if p==2 else 1
        assert ex==ey and ux%p**w==uy%p**w==1
    return X,Y

def strip(z,ps):
    u=z
    for p in ps:_,u=valuation(u,p)
    return z//u,u

def smask(z,ps):
    s=int(z<0);z=abs(z)
    for h,p in enumerate(ps,1):
        e,z=valuation(z,p);s|=(e%2)<<h
    assert z==1
    return s

def signature(z,ps):
    assert z>0 and gcd(z,prod(ps))==1
    return sum((jacobi(a,z)==-1)<<i for i,a in enumerate((-1,*ps)))

def constant(a,g):
    i,j=V[a]
    if g<7:return g-i
    if g<14:return g-7-j
    if g==14:return i-j
    return 6-i-j

def solve_extended(X,Y,ps):
    L=list(range(X,X+7))+list(range(Y,Y+7))+[Y-X,X+Y+6]
    S,U=zip(*(strip(z,ps) for z in L))
    sigs=[signature(z,ps) for z in U];d=len(ps)+1
    # epsilon particular solution, free coordinates zero
    b0={}
    for m,s in zip(GM,sigs):
        if not add_eq(b0,m,s&1):return None,'margin_eps'
    e0=solution(b0)
    basis={}
    for m,s in zip(GM,sigs):
        for t in range(d):
            if not add_eq(basis,sum(1<<(d*a+t) for a in bits(m)),(s>>t)&1):return None,'margin'
    c=[smask(constant(a,g)*S[g],ps)<<(d*a) for a,g,_ in E]
    for dep,upper,ws,qvs in DATA:
        mask=0
        for l in dep:mask^=c[l]
        rhs=sum(dot(upper[a],e0) for a in bits(e0))%2
        for f,w,q in zip(free,ws,qvs):
            if q^dot(w,e0):mask^=1<<(d*f)
        if not add_eq(basis,mask,rhs):return None,'cycles'
    z=solution(basis);W=[(z>>(d*a))&((1<<d)-1) for a in range(49)]
    basis2={}
    for a,g,mask in E:
        rhs=dot(smask(constant(a,g)*S[g],ps),W[a])
        rhs^=sum((W[a]&1)*(W[b]&1) for b in G[g] if b<a)%2
        assert add_eq(basis2,mask,rhs)
    assert len(basis2)==581;solution(basis2)
    return W,len(basis)

def main():
    ds=[defect(r or 60) for r in range(60)];ratios=Counter();fails=[];rank=Counter()
    print('extended',len(G),'groups',len(E),'equations',len(B),'rank',len(DEPS),'dependencies',len(NV),'free epsilon coordinates',flush=True)
    for r,s in product(range(60),repeat=2):
        R=Fraction(ds[s],ds[r])
        if R<=1:continue
        ps=sorted(set([2,3,5]+primes(R.numerator-R.denominator)+primes(R.numerator+R.denominator)))
        X,Y=make_local_XY(r,s,ps)
        z,result=solve_extended(X,Y,ps)
        if z is None:fails.append((r,s,str(R),result));continue
        ratios[R]+=1;rank[result]+=1
    print('compatible',sum(ratios.values()),'ratios',len(ratios),'failures',len(fails),flush=True)
    print('ranks',dict(sorted(rank.items())),flush=True)
    print('first failures',fails[:20],flush=True)
    for R,n in sorted(ratios.items()):print(R,n,flush=True)
if __name__=='__main__':main()
```

Observed output:

```text
extended 16 groups 672 equations 581 rank 91 dependencies 34 free epsilon coordinates
compatible 1605 ratios 22 failures 0
ranks {94: 871, 109: 418, 124: 316}
first failures []
6/5 36
5/4 60
4/3 52
3/2 78
5/3 72
2 195
12/5 24
5/2 90
3 156
10/3 36
15/4 24
4 130
5 180
6 78
20/3 24
15/2 36
10 90
12 52
15 72
20 60
30 36
60 24
```

### invert.py

```python
"""Exact reconstruction from a candidate rational approximation to beta.
No external height bound is proved; this is a per-fraction inverse.
"""
from fractions import Fraction
from math import gcd,isqrt,lcm,prod
from itertools import combinations
from collections import defaultdict
import random

def F(x):return x*(x*x-1)*(x*x-4)*(x*x-9)

def reconstruct(R,p,q):
    assert isinstance(R,Fraction) and R>1 and p>q>0 and gcd(p,q)==1
    a,b=R.denominator,R.numerator
    delta=b*b*q**7-a*a*p**7
    if delta<=0:return None
    hi=isqrt((69*b*b*q**5)//delta)
    lo=max(1,(12+q-1)//q)
    def f(g):
        v,w=g*p,g*q
        return a*a*p*p*(v+4)*(v+3)**2*(v-5)**2-b*b*q*q*(w+4)*(w+3)**2*(w-5)**2
    while lo<=hi:
        mid=(lo+hi)//2;z=f(mid)
        if z>0:lo=mid+1
        elif z<0:hi=mid-1
        else:
            X=isqrt(mid*q+4);Y=isqrt(mid*p+4)
            if X*X!=mid*q+4 or Y*Y!=mid*p+4:return None
            assert Fraction(F(Y),F(X))==R
            assert gcd(X*X-4,Y*Y-4)==mid
            return X,Y
    return None

def main():
    rng=random.Random(67720261209);count=0
    # Exact positive controls: product equations, not LCM claims.
    for i in range(500):
        X=rng.randrange(4,10**5);Y=rng.randrange(X+1,3*X+1)
        R=Fraction(F(Y),F(X));r=Fraction(Y*Y-4,X*X-4)
        assert reconstruct(R,r.numerator,r.denominator)==(X,Y);count+=1
    print('PASS',count,'generated product-equation inversion controls')
    L=defaultdict(list)
    for n in range(20000):L[lcm(*range(n+1,n+8))].append(n)
    pairs=[(n,m) for v in L.values() for n,m in combinations(v,2)]
    for n,m in pairs:
        X,Y=n+4,m+4;R=Fraction(F(Y),F(X));r=Fraction(Y*Y-4,X*X-4)
        assert reconstruct(R,r.numerator,r.denominator)==(X,Y)
        assert m-n<7
    print('PASS',len(pairs),'genuine equal-LCM overlap controls',pairs)
    # Brute-force grid of small pairs compared to inversion at actual ratios.
    Rset={Fraction(prod(range(s+1,s+8))//lcm(*range(s+1,s+8)),prod(range(r+1,r+8))//lcm(*range(r+1,r+8))) for r,s in __import__('itertools').product(range(60),repeat=2)}
    Rset=sorted(r for r in Rset if r>1)
    assert len(Rset)==22
    checks=0;hits=[]
    # Test every reduced fraction with q<=50 and 1<p/q<4; this is only a small regression.
    for R in Rset:
        for q in range(1,51):
            for p in range(q+1,4*q):
                if gcd(p,q)!=1:continue
                out=reconstruct(R,p,q);checks+=1
                if out:hits.append((str(R),p,q,out))
    print('PASS',checks,'small rational inverse checks; hits',hits)
    print('No height-bound claim from these tests.')
if __name__=='__main__':main()
```

Observed output:

```text
PASS 500 generated product-equation inversion controls
PASS 7 genuine equal-LCM overlap controls [(2, 3), (4, 5), (6, 7), (13, 14), (20, 21), (27, 28), (34, 35)]
PASS 51062 small rational inverse checks; hits [('2', 39, 32, (10, 11)), ('10/3', 45, 32, (6, 7)), ('10/3', 55, 39, (11, 13)), ('15/4', 35, 24, (10, 12)), ('20/3', 55, 32, (10, 13)), ('15', 15, 7, (5, 7))]
No height-bound claim from these tests.
```
