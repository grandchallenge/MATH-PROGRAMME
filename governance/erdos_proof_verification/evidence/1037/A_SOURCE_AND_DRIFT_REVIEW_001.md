# Erdős 1037: bounded source reconciliation

**Original.** Er93 p347 publisher scan unavailable; modern precise quantifier interpreted as each positive eps,C eventually all graphs with each degree at most twice and > (1/2+eps)n distinct. Historical stronger 2/3+eps reported, distinct.

**Current.** Current catalogue DISPROVED, exact 3n/4 claim in text; FC384a0d0e... main negation and stronger exact variant all sufficiently large n have sorry bodies.

**New source.** Actual Cambie/Chan/Hunter forum Sep2025 and curator Jan2026 quantifiers. Four-copy construction with sorted identical base degrees d_i and cross i+j<=2m: lower set D={d_i+2m-i}, upper m+D, each size2m, interval overlap at most m+spread. Union >=3m-spread, hence asymptotic 3/4-o(1) for random base, homogeneous size O(log n). Explicit K5 minus two adjacent edges has base [4,4,3,3,2], yields 14 distinct of20, not exact 15; not counterexample to stronger existential result, only nonautomatic construction claim. External plby/lean-proofs pinned 8822f7ddef30fadbd92e1c6ab4ed897af356af5e v4.29.1 Theorem_Main_Fixed_m and Main explicit degree-occurrence cap, guarantee 3m-4sqrt(m log m)-1 and eps<1/4 multiples of4. Final not_erdos_1037 omits multiplicity assumption, but earlier witness supplies it. No kernel replay.

**Scope controls.** 33867 labelled base graphs m1..6; 780 fail exact 3m for this construction, all satisfy spread bound. Explicit negative control m5 and asymptotic proof source mapping.

**Disposition.** Preserve SOURCE_INTEGRITY exception 7265392629; no source acceptance, GCL certification or publication.
