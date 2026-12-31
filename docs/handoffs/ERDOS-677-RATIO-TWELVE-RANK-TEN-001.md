# Erdős #677: ratio-12 Jacobian rank at least ten and the affine Chabauty boundary

**Status:** PROVED_ON_PAPER_UNADJUDICATED (candidate computational rank lower bound with exact author-side replay; no independent specialist adjudication, novelty assertion, ratio closure, or resolution of #677).

Date: 2026-12-11. Continuation of [ratio-12 Padé barrier](ERDOS-677-RATIO-TWELVE-PADE-BARRIER-001.md), merged PR #4284 at a8c3f354d69d1b84b78fbc4f77d384f8c5dbe6de, blob 9191c87c7d09607588b8c13b4a97fd0c6c6ec1fd. Target [Erdős #677](https://www.erdosproblems.com/677), length seven, redundancy ratio 12. Apply the [SPS method](../research/structural_proof_seeking.md): test the rank capacity of a different enrichment before investing in a rank upper bound or full descent. The [Julsgaard preprint](https://aixiv.online/abs/2612.03214), Proposition 10.1 and Proposition 10.7, reports genus six, geometric simplicity, full 2-adic symplectic similitude image, and rank at least six for this quotient. The rank-six arithmetic is reused, not claimed as new. The larger rank lower bound is the substantive advance here. The PDF page image for Proposition 10.1 was inspected; images of the subsequent pages were unavailable from the source viewer, and their text was inspected instead. Full independent verification of the external arithmetic algorithms and Galois-image certificates remains outstanding.

## 1. Exact target and enrichment

Put $F(t)=t(t^2-1)(t^2-4)(t^2-9)$. The collision target is $F(Y)=12F(X)$ with integer centers $Y\geq X+7$, $X\geq4$, and the specified redundancy classes. Let $C$ denote the smooth projective septic and $D=C/\langle\iota\rangle$ the quotient by $\iota(X,Y)=(-X,-Y)$. Its genus is six and the trigonal equation in $t=Y/X,u=X^2$ is

$$
\begin{aligned}
0={}&(t^7-12)u^3-14(t^5-12)u^2\\
&+49(t^3-12)u-36(t-12).
\end{aligned}
$$

A collision yields an integral point of the natural affine quotient (use the invariant coordinates $X^2,XY,Y^2$, not a claim that $t$ is integral). Rather than seek all rational points on the compact curve, consider affine Chabauty on the curve with its seven geometric cusps removed. By irreducibility of $t^7-12$, the cusps constitute one closed point of degree seven; there is one real cusp and three pairs of complex cusps. Even in the most favorable integral setting with no inverted primes, the sufficient rank condition of [Leonhardt and Lüdtke, Affine Chabauty I](https://arxiv.org/abs/2511.15949), Theorem A, is

$$
r<g+\#|D_{\infty}|+n_2(D_{\infty})-1=9.
$$

Here $r$ is the Mordell–Weil rank of $J=\mathrm{Jac}(D)$. This is a testable capacity condition. The actual number of inverted or cuspidal primes can only weaken it. We test the rank directly, not simply infer it from the dimension of one formal group.

## 2. Ten independent rational divisor classes

**Theorem (computational, author-side).** The ratio-12 quotient has $\mathrm{rank} J(\mathbb Q)\geq10$. The certificate uses the following ten grid points on $C$, mapped to $D$, and takes their differences with the base point $(1,0)$ on the quotient:

$$
(2,0),(1,1),(1,2),(1,3),(2,1),
$$

$$
(2,2),(2,3),(3,1),(3,2),(3,3).
$$

Write $P_i$ for their classes. All computations below are exact. The reused Riemann–Roch section-space and local-jet arithmetic is from Thomas Julsgaard's MIT-licensed repository, pinned at [a81ae3e2cba9c05200dad6be2e576f235a57fd03](https://github.com/T-Julsgaard/Erdos677/tree/a81ae3e2cba9c05200dad6be2e576f235a57fd03). Two imported source identities in the directory src/verification/length_seven_curves are:

- verify_677_length_seven_ratio_five_rank.py: Git blob 520737712eea1e7abf547be48e47615609bbe888.
- verify_677_length_seven_ratio_five_trace.py: Git blob 0be7ea5803a3868aedd219eb2c75f72289585804.

The clean replay recomputes good reduction and the Jacobian order from certified finite-field trace counts at each used prime, as implemented by the pinned source:

| Prime | Jacobian order |
| --- | ---: |
| 17 | 88811768 |
| 43 | 10013806480 |
| 103 | 1485049218154 |
| 139 | 9968217033841 |
| 199 | 57963780941918 |

In particular the orders at 17 and 139 are coprime, so rational torsion is trivial (torsion injects into good reduction over the corresponding odd prime-adic fields). Alternatively this is already reported by Proposition 10.1(d).

Multiplication by the order at 17 followed by formal-group reduction modulo 17 squared gives a homomorphism from the rational Jacobian to a six-dimensional vector space over the field of 17 elements. The source implementation obtains its coordinates by evaluating local sections and pairing first-order divisor deformations with six regular differentials. Its six-by-ten matrix on the ten points is embedded as M in the verifier. It has rank six. A basis of its four-dimensional kernel, with row vectors, is

$$
K=\begin{pmatrix}
3&14&7&10&6&11&1&0&0&0\\
14&4&4&12&2&9&0&1&0&0\\
0&14&1&11&15&11&0&0&1&0\\
9&0&12&0&3&3&0&0&0&1
\end{pmatrix}.
$$

For each other good prime q in the table, multiplication by the Jacobian order divided by 17 defines a homomorphism from its reduction group to its 17-torsion. At 43, 103 and 139 the order has exactly one factor 17, so the image is a cyclic group of order at most 17. The first row of K has nonzero image at each of these primes; use it as the generator of the cyclic image. The verified images of the four rows of K in these generators give the matrix

$$
L=\begin{pmatrix}
1&16&16&15\\
1&12&13&10\\
1&4&4&7
\end{pmatrix}.
$$

This matrix has rank three. Its remaining kernel is generated by $(7,14,8,1)$. Multiplying that row by K gives the coefficient vector

$$
c=(5,11,6,3,6,5,7,14,8,1).
$$

At prime 199 the group order has valuation two at 17. Multiplication by its order divided by 17 still gives a homomorphism into its 17-torsion, regardless of its invariant factors. The verifier checks that the combination specified by c has nonzero image, and that its image is killed by 17. Thus the last remaining kernel direction is detected.

To conclude independence, suppose the ten classes are linearly dependent over the rationals in the Mordell–Weil group tensored with the rationals. Clear denominators and divide the integer coefficient vector by its gcd. Torsion-freeness gives an actual zero relation with primitive coefficients. Reducing this vector modulo 17 yields a nonzero vector. The formal map forces it into the span of the rows of K; the three finite maps force its coordinates there into the one-dimensional kernel of L; the map at 199 excludes its nonzero generator. This is a contradiction. The ten classes are independent. No inference of a rank upper bound is made.

## 3. Consequences for proof selection

The new lower bound violates the affine linear Chabauty sufficient inequality even with no inverted primes. It also rules out the simplest depth-two affine rank criterion on D if the reported full 2-adic image is used. Indeed an endomorphism over the algebraic closure is defined over a finite extension, and so commutes with an open subgroup of the full Galois image on the rational 2-adic Tate module. Such a subgroup has scalar centralizer. Faithfulness of the Tate-module action shows the geometric rational endomorphism algebra is the rationals. By the Rosati identification the geometric Neron–Severi rank is then one, generated rationally by the polarization. Hence the quantity rho_f in [Leonhardt, Lüdtke and Müller, Linear and quadratic Chabauty for affine hyperbolic curves](https://arxiv.org/abs/2301.11193), Theorem A and Remark 1.4, is one. The page images of printed pages 2 and 5 were inspected.

For genus six, three complex cusp pairs, one closed cusp, and no inverted primes, the respective rank conditions in that remark are

$$
\alpha'_1=9-r,\qquad \alpha'_2=10-r.
$$

Both are nonpositive at rank at least ten. The explicit point-count criteria beta-prime and delta-prime there also fail: they are bounded above by minus 34 and minus 4 respectively (the latter uses nonnegativity of h_BK). This uses the external reported Galois-image theorem, not a new Galois verification. The alternative gamma-prime finiteness criterion involving h_BK has not been eliminated; higher-depth variants are not excluded. Nor is the abelian-logarithm approach ruled out in principle. It still needs a certified rank upper bound, finite-index generators, and effective height and period estimates, now with a rank of at least ten. The full septic also has rank at least 19 if the reported independent Prym rank of at least nine is used. Its simple affine linear condition is then impossible as well.

The actual collision target is unchanged, and ratio 12 remains unresolved. This is a method-capacity result: the rank-ten proof prevents investing in an affine Chabauty strategy whose sufficient rank inequality is impossible. It does not assert that all affine or nonabelian Chabauty techniques are incapable of resolving the problem. No further rank lower-bound search is warranted solely to strengthen an already decisive route exclusion. A successful continuation must use arithmetic structure forced by a collision, or supply a different effective theorem or construction. No new research framework or certification is requested.

## 4. Reproducibility

The source was cloned at the pinned commit above, and the two imported Git blobs checked. python-flint 0.9.0 was installed only in a new isolated virtual environment under the research directory. The initial broad prime scan and exhaustive cyclic discrete-log comparisons hit execution time limits; these were recovered by restricting to the kernel relations, using direct group comparisons, and dividing the replay into five independent stages. The fresh stages do not use any cached projection. All five passed on CHAD. The row at 167 from the preliminary run is redundant and intentionally omitted from the minimal certificate. Author-side execution only; no independent specialist attestation.

For replay, use the pinned source directory as PYTHONPATH and the embedded verify.py with the arguments formal, finite 43, finite 103, finite 139, and last, separately. The exact source and concatenated output follow.

verify.py SHA-256: 5bd420c3ee4e0bb8d9c01a29f4e5617906599f994d9ca2ce48ae0f3d28533835.

replay.txt SHA-256: 5d09d5332db79cf95b20ef2a9942d68bb21f43a37ba862446bd384c5ba9cdc6d.

```python
"""Ratio-12 rank lower bound, author-side certificate.
Run with PYTHONPATH pointing to the pinned external length_seven_curves directory.
Each stage is independent; run formal, finite 43, finite 103, finite 139,
and last. No cached projections are used.
"""
from fractions import Fraction
from concurrent.futures import ProcessPoolExecutor
from flint import nmod_mat
from verify_677_length_seven_ratio_five_rank import Jacobian,rows
from verify_677_length_seven_ratio_five_trace import good_model,jacobian_order,point_counts
import sys
R=Fraction(12);P=17
POINTS=[(2,0),(1,1),(1,2),(1,3),(2,1),(2,2),(2,3),(3,1),(3,2),(3,3)]
N={17:88811768,43:10013806480,103:1485049218154,139:9968217033841,199:57963780941918}
M=[[0,5,6,0,15,11,0,14,3,3],[14,11,13,11,16,7,8,8,7,6],[3,15,12,3,8,14,9,12,15,1],[6,3,6,2,10,14,4,16,0,6],[2,9,8,2,5,8,14,2,4,0],[12,11,1,11,14,15,5,16,12,14]]
K=[[3,14,7,10,6,11,1,0,0,0],[14,4,4,12,2,9,0,1,0,0],[0,14,1,11,15,11,0,0,1,0],[9,0,12,0,3,3,0,0,0,1]]
L={43:[1,16,16,15],103:[1,12,13,10],139:[1,4,4,7]}
C=[5,11,6,3,6,5,7,14,8,1]
def order(p):
    assert good_model(p,R)
    assert jacobian_order(p,point_counts(p,R))==N[p]
def formal(point):
    j=Jacobian(P,lift=True,ratio=R)
    return j.tangent(j.times(N[P],j.divisor(point)))
def project(args):
    p,cs=args
    j=Jacobian(p,ratio=R);v=j.zero()
    for c,pt in zip(cs,POINTS):
        if c:
            z=j.times(min(c,P-c),j.divisor(pt))
            v=j.add(v,j.neg(z) if c>P//2 else z)
    w=j.times(N[p]//P,v)
    assert j.is_zero(j.times(P,w))
    return w
def algebra():
    m=nmod_mat(M,P);k=nmod_mat(K,P);l=nmod_mat(list(L.values()),P)
    assert m.rank()==6 and k.rank()==4
    assert m*k.transpose()==nmod_mat(6,4,P)
    assert l.rank()==3
    t=nmod_mat([[7,14,8,1]],P)
    assert l*t.transpose()==nmod_mat(3,1,P)
    assert rows(t*k)==[C]
if __name__=="__main__":
    algebra()
    mode=sys.argv[1]
    if mode=="formal":
        order(P)
        with ProcessPoolExecutor(max_workers=6) as ex:
            mat=rows(nmod_mat(list(ex.map(formal,POINTS)),P).transpose())
        assert mat==M
        print("PASS formal rank 6:",mat)
    elif mode=="finite":
        p=int(sys.argv[2]);order(p)
        assert N[p]%P==0 and N[p]%(P*P)!=0
        with ProcessPoolExecutor(max_workers=4) as ex:
            vs=list(ex.map(project,[(p,k) for k in K]))
        j=Jacobian(p,ratio=R);base=vs[0]
        assert not j.is_zero(base)
        for v,c in zip(vs,L[p]):
            w=j.times(c,base)
            assert j.is_zero(j.flip(v,j.neg(w)))
        print("PASS finite kernel row",p,L[p])
    elif mode=="last":
        p=199;order(p)
        assert N[p]%(P*P)==0
        v=project((p,C));j=Jacobian(p,ratio=R)
        assert not j.is_zero(v)
        print("PASS final kernel nonzero at",p)
    else:raise ValueError(mode)
```

Observed output:

```text
PASS formal rank 6: [[0, 5, 6, 0, 15, 11, 0, 14, 3, 3], [14, 11, 13, 11, 16, 7, 8, 8, 7, 6], [3, 15, 12, 3, 8, 14, 9, 12, 15, 1], [6, 3, 6, 2, 10, 14, 4, 16, 0, 6], [2, 9, 8, 2, 5, 8, 14, 2, 4, 0], [12, 11, 1, 11, 14, 15, 5, 16, 12, 14]]
PASS finite kernel row 43 [1, 16, 16, 15]
PASS finite kernel row 103 [1, 12, 13, 10]
PASS finite kernel row 139 [1, 4, 4, 7]
PASS final kernel nonzero at 199
```
