# ERDOS-677-RATIO-TWELVE-JOINT-DIAGONAL-001

Status: author-side mathematical candidate; not adjudicated or certified. Ratio 12 remains open. Continuation of PR #4300; source baseline 37d27ad1c678680dfd4ea33829e36a3f666b2ad7.

## Joint integer separation

Suppose X >= 4, Y-X >= 7, F(Y)=12F(X), F(t)=t(t^2-1)(t^2-4)(t^2-9), and the two seven-term LCMs coincide at M. Assign each maximal prime power in M to one attaining entry in each block, breaking ties arbitrarily. Let P_ij be the products of assigned powers, indexed by -3 <= i,j <= 3. The packets are pairwise coprime and their product is M. Write X+i=a_i prod_j P_ij and Y+j=b_j prod_i P_ij. Each cofactor divides 60: any unassigned prime power of an entry divides a nonzero difference of indices in its block.

Set D=Y-X, S=Y+X. For -6 <= d <= 6, let T_d^- and T_d^+ be the products of packets on j-i=d and i+j=d respectively. Then Q_d^-=(D+d)/T_d^- and Q_d^+=(S+d)/T_d^+ are positive integers; each family has product equal to the product of its thirteen consecutive margins divided by M.

Let A_i=F'(-i); the values are 720,-120,48,-36,48,-120,720. Define B_d^- as the lcm of |d-(j-i)| over off-diagonal cells and |A_j-12A_i| over cells on j-i=d. Define B_d^+ analogously with i+j and |-A_j-12A_i|. All quantities are nonzero. Then gcd(Q_d^-,M) divides B_d^- and gcd(Q_d^+,M) divides B_d^+.

Proof: for p^a exactly dividing M with owner (i,j), the off-diagonal bound follows from subtracting offsets. On the minus diagonal, D+d divides H(X)=F(X-d)-12F(X). At -i the polynomial H vanishes and H'(-i)=A_j-12A_i. Put c=v_p(H'(-i)). If a>c, expansion at -i gives v_p(H(X))=a+c, hence v_p(Q_d^-)<=c. If a<=c the gcd exponent is already <=c. For plus use H(X)=F(-X-d)-12F(X).

Within a family the gcd of distinct Qs divides the difference of offsets. Across families, put G(t)=prod_{i=-3}^3(t+2i), K_de=G(-d-e)-12G(d-e). The gcd of Q_d^- and Q_e^+ divides |K_de| if nonzero, by reducing 2X and 2Y modulo the gcd. K_de vanishes exactly at the 49 grid intersections: opposite parity gives odd K; same parity gives integral x=(d-e)/2,y=-(d+e)/2 with |x|+|y|<=6, so outside the grid exactly one F value vanishes. At a grid intersection a common prime power p^h forces each relevant entry divisible by p^{max(0,h-v_p(2))}, hence the cross gcd divides 2 gcd(B_d^-,B_e^+).

Consequently all 26 Qs and M are pairwise coprime up to explicit fixed factors. Largest B has 37 bits; largest nonzero K has 29 bits.

## Central and virtual packets

The redundancy residues mod 60 give 52 pairs: d(X),d(Y)=(12,144) or (60,720), where d(t)=F(t)/LCM(t-3,...,t+3). In particular 4 divides X, Y=3 mod 6, and 3 does not divide X. Neither D nor S has a factor 2 or 3.

For p>=7 dividing D or S with p|M, the root is unique and simple and its owner lies on the relevant central diagonal. Divided differences in F(Y)-F(X)=11F(X) and F(Y)-F(-X)=13F(X) give the residual exponents v_p(11),v_p(13). For p not dividing M ordinary divisibility gives the same bounds. At p=5 in the redundancy-12 case the root is simple. In the redundancy-60 case the derivative is divisible by 5, so a central margin of valuation u has polynomial difference valuation >=u+1, while the product equation gives a+1 for maximal exponent a. Thus u<=a. A central owner absorbs the entire power; a noncentral owner has offset a nonzero multiple of 5 of absolute value <=6, forcing u<=1. X=+/-2 mod 5 in this case, so D and S cannot both be divisible by 5. Hence Q_0^- divides 55, Q_0^+ divides 65, and 5 cannot divide both.

The shifted polynomial H factors into a product of 7-|d| grid roots and a residual R_d of degree |d|. The grid product divides F(X)=d(X)M. Therefore Q_d divides d(X) B_d R_d(X). For d=+/-1 the residual factors are -(11X+40d) and -(13X-32d). These Qs are equivalent up to fixed divisibility constants to gcd(11X+40d,11Y+51d) and gcd(13X-32d,13Y+45d). Indeed the corresponding linear forms differ or sum by 11(D+d) or 13(S+d); conversely their gcds with M are bounded by evaluating the X form at the seven grid roots, none zero. These four virtual rational points on the curve are (-40d/11,-51d/11) and (32d/13,-45d/13).

## Magnitude and limitation

As X grows on a hypothetical collision, Y/X tends to alpha=12^(1/7). Each product of thirteen shifted margins is comparable to X^13, and M is comparable to X^7. Thus lcm(M, all Qs) is comparable to X^19: the product is comparable to X^19 and its ratio to the lcm is bounded by the product of pairwise gcds.

Conditional on the published packet exponent estimate (Proposition 10.2, not independently replayed here), P_ij=X^(1/7+o(1)) and Q_d^+/-=X^(|d|/7+o(1)) for d nonzero. The four virtual packets have exponent 1/7. With all 49 packets and 24 noncentral Qs growing and pairwise gcd bounded, eventually at least 73 distinct prime owners are necessary.

There is no contradiction from real multiplicative margins alone. Let r_i and c_j be logarithms of prescribed row and column products, with common sum L. Set z_ij=(r_i+c_j)/7-L/49. The centered main and anti-diagonal indicator matrices have zero row and column sums, and central diagonal sums (6,0) and (0,6) respectively. Adding suitable multiples imposes both central products exactly, while z_ij=(log X)/7+O(1). Exponentiating gives a positive real realization of all row/column and central margins, with the requisite packet/residual growth. This construction does not give integral or coprime packets.

The strict cut support condition obtained in the same investigation does not improve the published eventual full-support result or existing cutoff. No ratio is eliminated here. Required breakthrough: a genuine simultaneous integer realization obstruction, not just local solvability, bounded overlap, or real magnitude inequalities.

## Evidence boundary

Local exact Python replay: 52 residue pairs; 26 tangent bounds; 169 cross intersections (49 grid); four residual identities and rational points; 53,444 finite local prime-power fixtures; generated varying-ratio disjoint product-equation controls (41,574 tangent, 191,880 non-grid cross, 78,351 grid cross checks). These are not observed collisions or independent verification. Verifier SHA256 8eb46fa2da3dd42cf53a59fe7365cf38a10ed83f5a974eff41e84f243ef37fca; replay SHA256 d3e521046a09803f8fb24bf6a263c763d01b21b1c55a77aa66a2c05c554d3f76. Verifier and replay were produced locally; these hashes identify them, not a repository-retained artifact.

DENSE-JOINT-INTEGER-REALIZATION-OBSTRUCTION-OPEN. This handoff requests research review only; no certification, claim promotion, or protected merge.
