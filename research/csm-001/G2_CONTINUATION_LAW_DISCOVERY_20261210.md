# CSM-G2-WP43N: acquiring exact reusable laws before target tasks

Bounded tranche following admitted WP43M #4226 and public #4227. This tests discovery, transfer and acquisition economics on established mathematical objects, not a new agent architecture. Minimal polynomials and cached powering are classical methods. No novelty, independent certification or general intelligence claim.

## Contract and frozen evaluation

The protected WP43G six-site half-filled ring has 20 microscopic configurations, three intervention fields and a binary magnitude observation K. Let P_u be its rational common-clock transition matrix, with denominator 128. Use nine integer operators M_(u,z)=128 P_u D_z, where D_z is the diagonal indicator of observation z=0 or 1; z=-1 denotes the identity (no observation). These are the existing physical kernels, not new synthetic random matrices. A query is a three-block word of powers of these operators, followed by one of the terminal tests K, 1-K or the constant one. It requests the exact numerator from a specified point configuration or uniform preparation (divide by 128 to the total clock count, and additionally by 20 for the uniform sum).

Both algorithms receive the same operators and query interface. The acquisition routine receives only the operators, not the query cohort, terminal test, exponent distribution, or future starting preparation. Its permitted hypothesis class is monic annihilating polynomial identities, supplied by the investigator. This is exact algebraic discovery in a known family, not autonomous discovery of the hypothesis class from physical observations.

Before evaluating either cohort, freeze the protocol in continuation_law_discovery_protocol.json, SHA-256 49cd4af46ee941d54b7617dee979297688d46dfdd2510ca5ab1df2f2c061aece, local capture a6115ccddb9d4aab9c340be2e1e5be8e. It specifies 256 queries each for short exponents 1..8 and long exponents 17,31,63,127,255,511,1023,2047, seed 20261210 (long uses seed+1), with prefix readbacks at 16 and 64. The deterministic cohort generator fixes all choices; code and protocol were designed by the same executor, not independently blinded. Gate: exact equality and at least 20 percent total scalar multiplication savings on BOTH cohorts at 256 queries against the stronger conventional comparator. Do not revise this gate after seeing outcomes.

## Reusable law

For any integer operator M, seek the first linear dependence among the flattened matrices I,M,...,M^k by exact rational elimination. The first dependence is monic,

$$
M^k+\sum_{j=0}^{k-1}c_j M^j=0.
$$

The degree is at most 20 here by Cayley-Hamilton; the monic minimal polynomial has integer coefficients since it divides the monic integer characteristic polynomial over the rationals (Gauss lemma). Check every entry of the identity using the retained powers. Then for every nonnegative integer n, reduction in the quotient ring gives

$$
x^n\equiv\sum_{j=0}^{k-1}a_j(n)x^j\pmod{x^k+\sum_{j<k}c_jx^j}
\quad\Longrightarrow\quad
M^n=\sum_{j=0}^{k-1}a_j(n)M^j.
$$

Evaluation at M is a ring homomorphism; the law therefore holds for every later surrounding operator word, starting distribution and terminal vector. The algorithm discovers the exact coefficients and minimal degree without target tasks as input. The degree matrix for field -1,0,+1 and observation silent,0,1 is respectively (20,9,7), (13,5,7), (20,9,7). All identities are for the exact integer operators with the declared normalization, not approximate or modular identities.

## Matched execution and accounting

Direct comparator caches binary matrix powers and suffix vector results; for exponent <=4 it applies sparse original steps. Complete comparator additionally caches complete exponent matrices. Law comparator acquires all nine minimal polynomials and low powers, then uses cached polynomial reductions and complete matrices for larger powers and already acquired low powers for small ones. All methods use exact Python integers and rational arithmetic where required, the same zero-skipping dot product and suffix cache. The metric is nonzero scalar multiplications executed by the instrumented arithmetic, including rational elimination, full-entry identity verification and all power/matrix caches. Rational divisions are reported separately; addition, comparisons, hash lookups and allocation are not counted as multiplications. CPU process time includes acquisition and cache construction, but timings are illustrative single runs with metering overhead, not a hardware benchmark. The bit-width-product proxy is a separate rough work measure, not an exact bit-complexity count. Neither retained memory nor full physical preparation cost is measured.

| Cohort | Queries | Binary cached | Complete cached | Law incl acquisition |
| --- | ---: | ---: | ---: | ---: |
| Short | 16 | 43494 | 66274 | 267733 |
| Short | 64 | 76958 | 116670 | 288414 |
| Short | 256 | 160154 | 189666 | 350734 |
| Long | 16 | 268202 | 819618 | 391255 |
| Long | 64 | 455654 | 1556652 | 560929 |
| Long | 256 | 948490 | 1629152 | 633359 |

Law acquisition alone costs 256960 multiplications and 14852 rational divisions per cohort. Each cohort starts cold; there is no free transfer of caches across arms or cohorts. All 512 exact integer outputs agree across all three arms. Short histories incur 119 percent more multiplications than the best conventional arm. Long histories incur 33.2 percent fewer at 256 queries, but not at 16 or 64. Long-cohort bit-width-product proxy is 1.783041441926e12 versus binary 3.476787494903e12; short is 1.629248732e9 versus 8.7448316e7. CPU seconds at 256 queries (binary, complete, law): short (.204,.255,1.104); long (3.531,4.843,2.561), original captures 0ee8c1fdff934ca68b0c55c83c2f7e9a and a3e9d6cd71cd4833ae5a4a470e4a950f. Report the fixed gate as NOT PASSED.

## Scientific disposition

The reusable identities are exact and transfer, but economic value is not intrinsic to the identity. A positive upfront acquisition cost can be repaid only if realized downstream savings exceed it. The same laws are a liability for one workload and an asset for another. Short tasks provide a counterexample to unconditional economic advantage, not to the possibility of profitable reusable knowledge. A conventional minimal-polynomial algorithm is precisely the method used here; no claim that GCL invented it or beats every optimized implementation. The baseline does not exploit simultaneous block reduction, specialized polynomial algorithms or workload-specific cache switching. This is not an agent proof-search or cross-programme transfer experiment.

The next scientifically justified question is whether a task-independent or distributionally robust acquisition policy can decide when to invest in a law versus continue direct computation, with online evidence of reuse and an explicit worst-case or expected amortization contract. There is no general guarantee against arbitrary stopping when acquisition incurs a positive cost. Do not commission a knowledge architecture or enlarge the experiment solely on the long-cohort positive result. Preserve the negative result and the gate.
