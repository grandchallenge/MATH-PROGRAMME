# QFT-COND-001 — Condensed Functional Analysis and Quantum Observables

**Status:** the teaching audit covers reconstruction with varying physical covers through UC143. The research overview now includes the separately reviewed joint probe, loop, Wick composition and substitution results through UC343.

**Audience:** the REACH overview is for a mathematically curious reader. The worked background sections are for graduate readers and researchers.

**Research tracker:** [QFT-COND-001](https://github.com/grandchallenge/MATH-PROGRAMME/issues/2596).

**Foundational predecessor:** [CMDG CM4](../../docs/CMDG_CM4.md), strictly at its integer-coefficient, module-level boundary.

**Support route:** hand examples, exact finite fixtures, and source-linked mathematical proofs with reviewed scopes.

**First example.** A string sounding a pure note and a string at rest both have zero average displacement over a full cycle. Only one carries the energy of a vibration. The illustrated introduction traces what the average loses, how local products enter a measured force, and why keeping only a limiting value can change a later answer in the free scalar model. [Begin with the string](../../docs/campaigns/REACH_READER_GUIDE.md)

## REACH in plain language

**Current through UC343, 14 December 2026.** The proofs cover the declared one-dimensional Gaussian/Wick free scalar and its controlled families of singular kernels. The original comparison of support stages has a separate qualified verdict. The Gaussian covariance example farther down is an elementary benchmark that introduces the wider programme.

### Why this small problem matters

For an ideal transverse string with fixed tension and small slopes, the extra potential energy per unit length is proportional to the squared slope. At a turning point of its fundamental mode the shape is $A\sin(\pi x/L)$. At $x=L/4$ the squared slope is half its maximum, while at the crest $x=L/2$ it vanishes. This is the classical example drawn in the introduction. [Reproduce the string figure](../../docs/assets/reach/string_energy.py) · [String energy, §4.4](https://davidmorin.physics.fas.harvard.edu/sites/g/files/omnuum12331/files/2025-10/waves_transverse.pdf#page=18)

A quantum field is specified through smooth weighted averages. Local energy can involve products of fields or their derivatives at a shared position. Defining such a product requires a prescription. Christensen’s point-separation calculation gives a historical example in curved spacetime. REACH isolates a different, one-dimensional question with a free scalar. When a local calculation will be reused, what must it save about the approach to a collision? [Christensen on point separation](https://doi.org/10.1103/PhysRevD.14.2490) · [Broader quantum-field context](https://arxiv.org/abs/1401.2026) · [The question in the illustrated guide](../../docs/campaigns/REACH_READER_GUIDE.md#what-must-an-unfinished-calculation-remember)

The hand examples need only multiplication and the idea of a limit. The exact fixture compares fixed separation with a separation that shrinks at the smoothing width. It prints $1$, $0$, and $e^{-1/2}$ for coincidence, fixed separation, and separation equal to the width. The computation checks those particular cases. The analytic quantum and gluing proofs supply the general results for the declared source class. [Exact contact fixture](../../docs/assets/wolfram/reach_collision_exhibit.wl) · [The admitted source-level quantum result](EXT-015/QUANTUM_STRUCTURE_ACCEPTANCE_113.md)

### Start with a result that seems to vanish

The free scalar calculation can join two entries supported at the same point. Give an allowed pair the coefficient $\epsilon$, the positive smoothing width. Its limiting value is zero. For the pair of labels that selects the Gaussian contraction, the next operation multiplies this coefficient by $1/\epsilon$ in normalized units. At width $0.1$ the product is $0.1\times10=1$. At width $0.01$ it is $0.01\times100=1$. A genuinely zero input gives zero at both widths. Keeping only the limiting zero would lose the distinction. The fixed normalization for a unit-area Gaussian is $1/\sqrt{2\pi}$.

This is why an intermediate result needs to carry how the term changes with the smoothing width. At fixed nonzero separation, the Gaussian retreats toward the collision and the same small term vanishes after the join. The model proves how to keep this kind of information through the allowed quantum operations and how to combine local calculations over their common region. The pedagogical example is a test of reuse. A computational advantage for standard field calculations remains unestablished. [Public worked example](../../docs/campaigns/REACH_READER_GUIDE.md#start-with-one-calculation) · [Exact coincidence calculation](EXT-015/RENORMALIZED_QUANTUM_STRUCTURE_111.md#6-exact-finite-readout-defect-and-the-corrected-cochain-comparison)


### The field and the collision problem

A scalar field associates a single quantity with each position. In the quantum description, an observable tests the field against a smooth function supported in a region. This is a carefully chosen average of the field. Combining several tests creates kernels with several positions, called slots. When slots meet, a kernel can be singular along the set where their positions coincide. The renormalization problem is to subtract these singular parts in a way that still lets us differentiate and compose the resulting observables. Each quantum contraction contributes one power of $\hbar$. The separate regulator controls the approach to a collision. Total weight counts one for each field slot and two for each power of $\hbar$.

The construction keeps a subtraction record with coefficients describing how the kernel approaches the collision. The finite physical answer is a separate readout. For two slots at positions $x_1,x_2$, use their midpoint $c$ and separation $z=x_1-x_2$. The three pair-collision tests are $1$, $c$, and $x_1x_2=c^2-z^2/4$. The last test sees the second derivative in the separation direction. This explains why keeping only midpoint data would lose information even in the first collision case. [Renormalized quantum structure](EXT-015/RENORMALIZED_QUANTUM_STRUCTURE_111.md) · [Three pair moments and the normal derivative](EXT-015/COLLISION_LIQUID_WEIGHT_TWO_UC092.md)

### What the liquid description contributes

The liquid category gives a common setting for continuous parameter families, their coefficient spaces and derived composition. The model also keeps genuine smooth parameter derivatives through the specified quotient by rapidly vanishing regulator errors. In the resulting description each group of coincident slots has its own polynomial moment coordinates. A finite-weight term uses finitely many components. Completion holds the terms of all weights together, so successive weights may visit different components of an open region. [Parameter families](EXT-015/COMBINED_PARAMETER_LIQUID_REALIZATION_126.md) · [Collision coordinates at all weights](EXT-015/COLLISION_LIQUID_ALL_WEIGHTS_UC093.md) · [All opens and completed gluing](EXT-015/COLLISION_LIQUID_WEISS_UC096.md) · [Why the order of completion matters](EXT-015/JOINT_LIQUID_FILTERED_COMPLETION_UC099.md)

Separated regions combine over one common vacuum, including the empty region. The completed derived product also works for two general coefficient inputs. For example, when both inputs are the vacuum with $\hbar$ set to zero, their derived product keeps a class recording the common relation $\hbar=0$ in weight two and degree minus one. [Shared vacuum and disjoint Wick product](EXT-015/COMPLETED_FILTERED_VACUUM_PRODUCTS_UC102.md) · [Derived product for general inputs](EXT-015/AMBIENT_COMPLETED_LIQUID_TENSOR_UC105.md)

### What the affine readout forgets

On an interval, the simple field tests use an affine function $a+bx$, specified by its intercept and slope. Its square has three quadratic coefficients. The affine readout replaces the three independent pair-collision measurements by those quadratic expressions in singleton measurements. The three differences are independent relations that vanish under the readout. Comparing two copies of that readout over the richer collision algebra records each such relation in degree minus one. On a larger interval containing two previously separate intervals, the two triples map to one by addition in the common moment basis. The differences between the two copies disappear there. A product of singletons from the two intervals stays in degree zero. [Derived readout relations and interval merger](EXT-015/AFFINE_READOUT_DERIVED_RELATIONS_UC108.md)

### Worked example with two intervals

Take two disjoint intervals. Write down three pair-relation coordinates on each. The product of two distinct relation coordinates changes sign if their order is reversed, so count each unordered pair once.

| Where the two factors live | Number of products |
| --- | --- |
| Both in the first interval | 3 |
| Both in the second interval | 3 |
| One in each interval | 9 |
| Total on the union | 15 |

A cover that lists only the two intervals supplies six of these fifteen weight-four, degree-minus-two products. Each patch has only one set of coordinates, so the nine mixed products are missing. A cover that puts any two chosen points together in some patch suffices to recover all fifteen. More generally, at weight $w$ and degree $-q$ with $2q\le w$, it suffices that every set of up to $w-q$ points lie in some patch. This is the best uniform guarantee over all opens and covers. A Weiss cover has the joint containment property for every finite set, which gives completed gluing at every weight. [Proof and sharp cover example](EXT-015/AFFINE_RELATIONS_WEISS_DESCENT_UC111.md)

For a hand check, label the coordinates $L_0,L_1,L_2$ and $R_0,R_1,R_2$. List the fifteen pairs and mark the nine with both labels. Then embed the intervals in one larger interval and identify $L_i$ with $R_i$ for each index. Among the nine mixed products, the three with matching indices become a wedge of a coordinate with itself and vanish. For a runnable companion, use the existing exact Python fixtures from the repository root.

~~~text
python research/condensed-qft/EXT-015/fixtures/check_collision_liquid_moments_uc092.py
python research/condensed-qft/EXT-015/fixtures/check_collision_liquid_weiss_uc096.py
~~~

The first checks the collision moment formulas and the separated Wick control. The second checks finite component-cover and boundary calculations. The mixed-product count above is a hand calculation. The infinite-component and completed gluing statements use the mathematical proofs. The [UC113 evidence ledger](EXT-015/AFFINE_RELATIONS_WEISS_ACCEPTANCE_UC113.md) records the exact review and finite controls for the later signed calculation.

### Recovering the full collision model

The affine model alone forgets the three pair differences. Keep its actual derived overlaps, which compare copies of the affine readout over the collision algebra, and the maps between those overlaps. Combining these comparisons recovers what was lost. With the first overlap included, the reconstruction is exact through weight three. Six products of two pair differences on one interval enter at weight four. They are absent from that first stage and are recovered at the next stage. At stage $n$, every weight below $2(n+1)$ is recovered. Taking the compatible sequence of all stages reconstructs the completed collision algebra.

The six quadratic products here use two pair differences on one interval in the collision algebra. The nine mixed products above use one relation from each of two intervals in the derived overlap. [Reconstruction proof and finite stage calculation](EXT-015/AFFINE_COLLISION_RECONSTRUCTION_UC114.md)

### How the overlap maps are built

Label three copies of the affine readout first, second and third. The difference from the first copy to the third is the sum of the two adjacent differences. Identifying two adjacent copies makes their difference zero. The same rule works with any number of copies and gives the actual derived overlap maps.

On one interval, choose one of the three pair measurements for each adjacent difference. This makes nine ordered products at weight four. The three differences between the two orders are boundaries, leaving six symmetric quadratic products, including the squares. These are the six products recovered at the second stage. [Explicit overlap recipe and signed calculation](EXT-015/EXPLICIT_AFFINE_OVERLAP_DIAGRAM_UC117.md)

### When coefficients glue

The overlaps can carry coefficient objects as well as collision measurements. A coefficient object specifies what can be used as coefficients and how the observable algebra acts on them. Start with a coefficient object on each overlap and compatible identifications along every overlap map. The full system comes from a coefficient object over the collision algebra, uniquely up to equivalence. Compatible maps are recovered too.

To see why the weight cutoff helps, keep weights zero through three. Each collision difference has weight at least two, so any product of two falls outside this range. That makes the finite gluing problem solvable. Higher weights require more overlaps. Matching the results across all cutoffs recovers the complete coefficient object. [Effective coefficient descent](EXT-015/AFFINE_COEFFICIENT_DESCENT_UC120.md)


At a fixed weight cutoff, even the overlap diagram can be finite. Through weight three, any compatible system on the affine readout and its first overlap, with all their maps and compatibility data, extends uniquely up to equivalence. At weight four the second overlap is needed for a guarantee that works for every system. If a system starts at a higher weight, fewer overlap degrees can suffice for the same cutoff. [Sharp finite affine descent](EXT-015/SHARP_FINITE_AFFINE_DESCENT_UC135.md)

### Gluing across physical regions

There is a second gluing question. Suppose each physical patch has a coefficient object, and their actions agree wherever the patches meet. Two separated patches can agree on the empty region even when applying their actions in opposite orders gives different answers. For example, the left action can move a coefficient from weight zero to one, and the right action from one to two. Left then right moves the coefficient two steps, while right then left sends it to zero. A single action over the union would require those two separated observables to commute.

A Weiss cover puts every finite set of points together in some patch. It gives the joint tests needed to glue all patch actions, including the maps between coefficient objects. If we keep only weights zero through three, it suffices to put every set of up to three points together. The result applies to the collision algebra and separately to each affine overlap algebra. [Physical Weiss descent for coefficients](EXT-015/SPATIAL_COEFFICIENT_WEISS_DESCENT_UC123.md)

For this model the finite bound is sharp. Cover three disjoint intervals by the three unions of two intervals. Every pair of points fits in a patch, so the patches can check each pairwise commutation. The proof finds a weight-three relation involving all three intervals that the patches cannot enforce together. The same construction works with any number of intervals and gives compatible local coefficients with no global extension. [Sharp coefficient cover bound](EXT-015/SHARP_COEFFICIENT_COVER_BOUND_UC126.md)

### When can we restrict overlap by overlap?

If a smaller region contains one piece of each connected component of the larger region, direct restriction works for every affine coefficient system. If the smaller region drops a component or splits one into several pieces, there is a system for which direct restriction fails already at weight two.

The two failures have different causes. Dropping a component loses its three pair-collision measurements. Splitting a component means that two local sets of measurements refer to the same larger component, and their differences leave an extra relation in the derived comparison. In either case one can recover the full coefficient object first, restrict it, and form the affine overlaps on the smaller region. [Spatial restriction criterion and proof](EXT-015/AFFINE_SPATIAL_RESTRICTION_CRITERION_UC129.md)

How soon does the failure show up? For a nonzero system, find its first nonzero weight after isolating each layer of the filtration. When the components change, direct restriction fails two weights later. For example, a system that starts at weight three can be restricted overlap by overlap through weight four. At weight five the discrepancy appears, and the reconstruction procedure is needed. [First restriction obstruction for individual coefficients](EXT-015/INDIVIDUAL_AFFINE_RESTRICTION_OBSTRUCTION_UC132.md)

### How much local data is enough?

The two kinds of gluing give one procedure. Recover a coefficient action on each patch from its affine overlaps. Then glue those actions across the physical cover. The procedure also recovers maps between systems and respects composition across separated regions.

| Weights kept | Points that must fit in a common physical patch | Affine data on each patch |
| --- | --- | --- |
| Zero through three | Every set of up to three | Readout and first overlap |
| Three through five | Every set of up to two | Readout and first overlap |

Each requirement is sharp as a uniform guarantee. More affine overlaps cannot repair a physical cover that misses a necessary joint configuration. A better physical cover cannot replace a missing affine overlap. [Joint reconstruction theorem and exact bounds](EXT-015/BOUNDED_JOINT_COEFFICIENT_RECONSTRUCTION_UC138.md)

### Changing covers as more weights are kept

The physical cover can change with the weight cutoff. Suppose one stage keeps weights through three and the next keeps weights through five. To compare them, keep only weights through three on both and intersect the patches of one cover with those of the other. Then compare their affine data on these common patches. If the stages fit together in this way, the whole sequence determines one complete coefficient system, including its maps.

On a region with infinitely many intervals, one can let each stage use patches meeting only a bounded number of components. That bound grows as more weights are kept. The procedure can recover a system that uses different components at different weights. [Complete reconstruction with changing covers](EXT-015/COMPLETE_RECONSTRUCTION_VARYING_COVERS_UC141.md)

### Composing observables whose supports overlap

The scalar heat-space kernels and their finite collision derivatives now have a same-open quantum product. Each input keeps its own slot list even when its support meets the other input's support. The actual product stays in the class and preserves the original rule for negligible regulator errors. This gives grouping independence for every finite product at every weight.

For two local fourth powers of the slope, the two-contraction term has zero finite coefficient. A third contraction on the full intermediate record gives a nonzero finite second normal derivative. A three-input test also keeps a mixed normal derivative at simultaneous coincidence. General mixed distributional center coefficients are a separate closure question. [Overlapping quantum composition](EXT-015/SCALAR_OVERLAP_QUANTUM_COMPOSITION_UC147.md)

A fixed point source and a smoothly moving point source give a strict obstruction on the full mixed cochain domain. Every fixed position has an admissible value, yet the normal-regular bounds on a whole source history preclude an output across the crossing. The proof tests the output at a nearby separated point and survives every rapid correction. [Moving-center obstruction](EXT-015/MOVING_CENTER_OVERLAP_OBSTRUCTION_UC150.md)

### Following moving collisions

The new affine source class retains both motion parameters and integrated physical coordinates. A finite affine arrangement records every collision wall and simultaneous intersection. On the original whole-family rapid quotient the class is closed under repeated quantum products and contractions. Affine parameter maps act on the retained families, including at exact coincidence.

The finite readout tests the parameter and physical variables together. For a transverse point crossing the finite Gaussian is a point mass in the motion parameter, although every specialized finite value is zero. An infinitely flat smooth reparametrization gives a leading inverse square root of a logarithm, outside the current coefficient class. [Affine collision composition](EXT-015/AFFINE_COLLISION_QUANTUM_COMPOSITION_UC153.md)

### When a hidden coefficient is a distribution

A joint collision admits a finite readout for arbitrary compact hidden distributions if the intersection projects onto their hidden variables. A local affine change makes those variables passive while the scalar heat calculation runs. Products on qualifying finite histories preserve the original rapid relation and agree under the permitted regroupings.

The condition is sharp for a guarantee over arbitrary compact distributions. A missing motion direction lets a Gaussian sample a bounded density that oscillates on finer scales. The resulting log-scale oscillation defeats the original real power/logarithmic finite readout. [Mixed collision projection criterion](EXT-015/MIXED_COLLISION_TRANSVERSALITY_UC156.md)

### Stationary power-law singularities

The affine model now admits independent compact power/logarithmic center densities with integrable primitive powers and finite distributional derivatives. Resolve the stationary density walls together with the regulator collision walls. At every face that persists for positive regulator, the combined b-density has strictly positive order. This gives strong finite readout and preserves repeated quantum composition on the original rapid quotient.

For one cusp density, the first slope contraction has zero finite coefficient and the second has coefficient $1/(2\pi)$ per fixed matching. The two-density simultaneous test gives zero after three contractions and a nonzero finite coefficient after four. [Stationary power-law composition](EXT-015/STATIONARY_POWER_COLLISION_COMPOSITION_UC159.md)

### Combining controlled and arbitrary coefficients

A qualifying joint history can carry both arbitrary compact hidden distributions and stationary power-law densities. Test the projection onto the arbitrary variables, using both scalar collision walls and active primitive density walls. The shear leaves the active primitive normals fixed, so the stationary integrability margins survive while the arbitrary variables become passive. The original uniform rapid relation and legal regrouping hold.

In a coupled three-center channel the stationary cusp supplies a nonzero finite coefficient multiplying the moving distribution. The theorem covers this mixture without requiring the stronger projection onto all hidden directions. [Controlled and arbitrary collision composition](EXT-015/CONTROLLED_AND_ARBITRARY_COLLISION_COMPOSITION_UC162.md)

### Correlated power-law densities

Several primitive singular factors can now depend on the same hidden variables. On a fixed affine arrangement, the criterion at each nonempty intersection is its codimension plus the sum of the powers of every incident hyperplane. The sum must be strictly positive. The proof resolves both the primitive and regulator collision walls, retains finite distributional derivatives, and keeps the original rapid quotient and the actual Wick operations.

Three lines in a two-dimensional hidden block give a finite term after the third contraction, although the second has finite coefficient zero. The same correlated source can also interact with an arbitrary moving distribution under the existing projection test. Three powers of minus three quarters give a countercheck: each line alone is integrable, and their combined density diverges at the common intersection. [Correlated power-law composition](EXT-015/CORRELATED_POWER_COLLISION_COMPOSITION_UC165.md)

### Analytic collision maps

The controlled-density sector now allows fixed real-analytic slot maps. A common analytic modification lifts the earlier scalar stages and resolves all the regulator and edge-difference ideals in one history. The actual Gaussian and Wick factors have fixed scalar expansions on that space. The latter retain the nonlocal bulk contribution as well as its regulator-dependent correction. Positive vertical margins give strong joint readout, and the existing rapid estimates control successive operations on evaluated families.

The three-center test has distinct square-root and cube-root scales and a cusp for the last edge. The second contraction has zero finite coefficient, and the third gives a nonzero scalar. Arbitrary separate hidden distributions still require a condition making their variables passive. [Analytic collision composition](EXT-015/ANALYTIC_COLLISION_QUANTUM_COMPOSITION_UC168.md)

### Relative nonlinear collisions

A resolution whose boundary strata are smooth over the arbitrary hidden variables gives the joint power/logarithmic readout before pairing their compact distributions. Its relative coordinates allow every required derivative in the arbitrary variables with the same strict vertical integrability orders. The original rapid relation and Wick operations compose on qualifying histories. This includes the simultaneous factorization test up to analytic units and planar arrangements with changing labelled directions that remain separated from the primitive axes after identical directions have been combined.

The varying line example retains a nonzero multiple of any nonzero compact hidden distribution after four contractions. In the crossing example both projections are onto, including projection of the kernel of the first derivative at the crossing. A bounded compact coefficient gives persistent oscillation and no finite readout in the declared class. [Relative nonlinear collision composition and its boundary](EXT-015/RELATIVE_NONLINEAR_COLLISION_COMPOSITION_UC171.md)

### Relative affine arrangements in higher dimension

When positions are affine in the ordinary source coordinates with analytic dependence on the arbitrary variables, test every sublist of the combined edge and primitive equations for constant matrix rank and constant affine consistency. The resulting relative affine bundles admit clean intersection blowups with the arbitrary variables retained in all chart strata. This verifies the relative criterion in any finite ordinary dimension for the kernel-generated amplitudes. Earlier amplitude towers require the compatible lifts. The three-variable calculation gives a nonzero physical distribution after five contractions. [Relative affine arrangements](EXT-015/RELATIVE_AFFINE_ARRANGEMENTS_UC174.md)

### Curved and factored relative collisions

Resolve the clean family of ordinary hypersurfaces over the arbitrary variables, including the factors of the edge differences and the primitive walls. The edge factors become monomials times units in the resulting relative charts. Their ideals with the regulator can then be principalized in the ordinary coordinates with the arbitrary variables passive. This gives strong joint readout and actual composition on qualifying finite tuples, including repeated factors and multi-branch differences.

One four-edge channel has a finite coefficient proportional to the quadratic part of the last slot map. Its tangent arrangement is the same as that of the straight example. A second channel with two coordinate branches and one repeated factor has zero finite coefficient after one contraction and a nonzero result after two. [Curved and factored relative collisions](EXT-015/RELATIVE_CURVED_COLLISION_COMPOSITION_UC177.md)


### Logarithmically oscillating collision records

Fixed finite sets of logarithmic frequencies extend the controlled power-law primitive stages. The real powers still give the strict integrability margins. The resolved expansion keeps complex exponents in conjugate pairs, and its real output has an intrinsic constant coefficient. The coefficient is recovered by a logarithmic-scale average after subtracting the growing terms. The actual Gaussian/Wick operations preserve the same whole-family rapid relation.

Two separated slope contractions can each have zero constant coefficient and a persisting oscillation. Multiplication over the common regulator gives a strictly positive constant coefficient from the opposite-frequency pair. A slower oscillation of a bounded compact density lies outside the declared stage. [Oscillatory collision records](EXT-015/OSCILLATORY_COLLISION_RECORDS_UC180.md)



### Compact spectra through a crossing

A compact distribution in the frequency variable is allowed in the scalar pairing. Its Fourier transform grows at most polynomially in the logarithmic scale. The analytic crossing resolves the zero-frequency denominator by distributional division with a canceling point-mass ambiguity. After the order-zero coefficient, the full real-power expansion has scalar coefficients. One-sided uniqueness and moderation preserve shared-regulator scalar exterior composition and the derivative-rapid relation on the generated domain.

The same compact jump spectrum gives a decaying single-edge pairing and an iterated logarithmic divergence at the crossing. The calculation retains the entire compact spectrum. Chartwise closure and unrestricted finite readout are open. [Compact spectra at a crossing](EXT-015/COMPACT_SPECTRAL_COLLISION_RECORDS_UC183.md)



### Compact spectra at simultaneous collisions

The clean resolved Gaussian/Wick charts can integrate a compact joint frequency distribution against a coupled amplitude. At a common real regulator power, a compact simplex average carries the full range of frequencies through the integration. The construction also retains the uniformly rapid equivalence of the actual families under the legal quantum operations.

In the three-branch control, two slope contractions applied to a compact jump spectrum have leading growth proportional to the logarithmic regulator scale times its logarithm. The separate even-rank control at frequency zero has a positive finite coefficient. The result covers the qualifying kernel-generated histories with independent fixed-stage frequency and hidden distributions. [Simultaneous compact spectra](EXT-015/SIMULTANEOUS_SPECTRAL_COLLISION_COMPOSITION_UC186.md)



### A filtered boundary at spectral resonance

Normalize each spectral coefficient by its assigned logarithmic order and take its bounded Fourier class modulo functions tending to zero. These symbols multiply under convolution on the graded stages. The continuous averaged symbol is intrinsic to the whole coefficient and respects scale translation.

The actual narrow edge realizes symmetric point spectra that converge to the zero-frequency atom on a fixed distribution stage. The old finite answer nevertheless jumps there. A rescaled frequency chart keeps the continuous transition, and a separate product control detects information below a vanishing leading symbol. [Filtered spectral boundary](EXT-015/FILTERED_SPECTRAL_BOUNDARY_UC189.md)



### Slow records and the limits of averaging

A compact cutoff in frequency realizes bounded slowly oscillating logarithmic-scale amplitudes on a single first-order spectral stage. The actual Gaussian narrow edge adds a mass-one convolution and hence preserves each slow class modulo functions tending to zero. Disjoint scalar products multiply these classes.

For any prescribed escaping sequence of probability windows, choose slowly varying plateaus that give two different subsequential averages. The same actual edge realizes this obstruction. The original whole-family rapid relation is stronger than equality of the resulting bounded classes. [Slow records and averaging](EXT-015/SLOW_COLLISION_RECORDS_AND_AVERAGING_UC192.md)



### Mixed readout and shared collision scales

The closed mixed algebra generated by slow profiles and compact measure spectra has a canonical bounded linear projection to its slow profiles by fixed translation windows followed by increasing the window size. The result on one marked quadratic crossing is a cumulative average of the slow profile. An actual second transverse contraction sharing its hidden coordinate instead samples a finer scale and recovers a nonzero multiple of the slow profile.

The cosine of the square root of the logarithmic regulator scale gives zero first normalized joint output and a nonzero second output. An equal-difference control retains the cumulative average. The full regulated histories still compose with their original rapid relation. [Shared spectral contractions](EXT-015/MIXED_SPECTRAL_READOUT_AND_SHARED_CONTRACTIONS_UC195.md)



### Transverse recovery and higher tangency

The normalized actual transverse trace recovers the compact source spectrum via its full coefficient at the prescribed real regulator power. The multiplier is the product of the quartic Gaussian mass and the nonvanishing Gaussian Mellin factor. It is invertible on every fixed spectral support.

The recovered spectrum determines the prescribed coefficients of the fixed downstream normal charts. Higher tangencies give a logarithmic interval and two endpoint terms at the same real power. An even derivative test has a zero interval contribution and a nonzero finite endpoint. Arbitrary hidden chart tests use the common source stage. Actual Gaussian operations retain their original rapid congruence. [Transverse spectral recovery](EXT-015/TRANSVERSE_SPECTRAL_RECOVERY_UC198.md)



### Variable spectral coefficients and their local jets

A physical transverse test obtained by twice integrating its prescribed Gaussian weight reads the surviving slope slots without introducing mixed product-rule terms. Its calibrated joint tests recover the compact spectral coefficients of every weighted normal derivative.

A uniform Borel construction lifts the full jet array through fixed stages on profinite families. Equality of the jets gives a derivative-rapid difference for the tested doubly localized Gaussian histories. The quotient has explicit twisted changes of adapted joint coordinates. The first retained record still sees data along the ordinary branches away from the common collision. [Variable-source spectral jets](EXT-015/VARIABLE_SPECTRAL_JET_QUOTIENT_UC201.md)

The first contraction can see a source along either line away from the crossing. On the fixed spectral source stage, matching all the ordinary derivatives across both lines and the spectral derivatives at the crossing is exactly the rapid equivalence of the first record. The full approach on either line determines the spectral derivatives at the crossing. Convergence only on pieces bounded away from the crossing can lose them. [Branch and crossing comparison](EXT-015/BRANCH_AND_ORIGIN_RECORD_GLUING_UC204.md)

For the same chart, the common retained pair supports finite sequences of ordinary Wick factors and their localized derivatives. The two choices of separation give four source requirements, from the whole source when neither factor group localizes to the crossing derivatives when both do. The actual operation on summed records preserves negligible errors even when the summands cancel. It also gives the final contraction of the retained slopes. [Mixed Wick sequences](EXT-015/MIXED_WICK_WORDS_WITH_RETAINED_PAIR_UC207.md)

Two retained records in the same separation can now carry their own singular sources into a product. The negligible-error rule survives under a strict integrability margin, including for moving singularities that stay apart. At a merger the tested product can develop a cusp despite remaining integrable. No correction negligible at every regulator order can give this product the original smooth parameter bounds. [Products and the moving cusp](EXT-015/PRODUCTS_OF_SINGULAR_RETAINED_DENSITIES_UC210.md)

When moving walls come together at a common rate, the retained record can follow their shared scale through the cusp. This gives a controlled parameter domain with a value at the merger, agreement with the earlier rapid law on ordinary smooth families, and an actual next Gaussian contraction. The original ordinary derivative at the cusp is still unavailable. [Moving merger graph and Gaussian test](EXT-015/CONORMAL_RETAINED_MOVING_MERGER_UC213.md)

The moving singularities can also meet at different analytic rates. Testing each gap in its own coordinate gives uniform bounds through the merger, preserves the product rule, and distinguishes two actual Gaussian scales. This covers one external parameter and one retained separation with the stated margin at each cluster. [Different analytic wall rates](EXT-015/DIFFERENT_RATE_RETAINED_WALLS_UC216.md)

Several independent analytic motions can now share a single retained separation. The resolved charts fit together on the actual physical values, and the negligible-error quotient is independent of the resolving atlas on common sources. The same Gaussian test distinguishes two paths into a triple meeting, including one with a persistent pair collision. [Resolved motion charts](EXT-015/RESOLVED_RETAINED_PARAMETER_FAMILIES_UC219.md)

A hidden coordinate can carry information that a later Wick step needs. The total from integrating it can lose that information. A moving Gaussian probe per hidden coordinate now suffices for the stated continuation factors, whose differences depend affinely on those hidden coordinates. Partial integration preserves the record for coordinates that are still in use. [Hidden-coordinate Gaussian record](EXT-015/HIDDEN_GAUSSIAN_WICK_RECORD_UC222.md)

The same hidden Gaussian record supports the actual Wick factors when a hidden separation varies smoothly and nonlinearly. The proof includes tangencies. It also exhibits a rapidly decreasing scaled profile that sees an oscillation lost to the same-scale Gaussian. A finer Gaussian observation serves as a separate sufficient record for that broader class of profiles. [Nonlinear hidden Wick factors](EXT-015/NONLINEAR_HIDDEN_WICK_OBSERVATION_UC225.md)

Testing every physical slot with a moving Gaussian gives an associative Wick product and the square-zero quantum differential at all formal weights. The composition works with overlapping supports when the input coordinates are independent. A hostile example shows why forcing the source coordinates to coincide exactly is a different operation. [Gaussian-tested quantum algebra](EXT-015/GAUSSIAN_TESTED_QUANTUM_ALGEBRA_UC228.md)

The Gaussian-tested model also has completed Weiss descent. Compact source pieces can be localized in every finite arity. Their overlaps recover the global record through the split weight completion, and the empty region carries the retained scalar vacuum. The ordinary smooth parameter rows have the corresponding fixed-test differentiable comparison. [Completed gluing](EXT-015/COMPLETED_WEISS_GAUSSIAN_TESTED_UC231.md)

Auxiliary Gaussian observations of progressively finer widths recover the original full weak rapid law. A compatible sequence represents one actual source exactly when it has common supports, testing orders and growth exponents row by row. The unrestricted limit is larger. [Bounded observation towers](EXT-015/BOUNDED_GAUSSIAN_OBSERVATION_TOWER_UC234.md)

At each auxiliary Gaussian width, compact primitives show that the invisible differences are exact under the quantum differential. Every tested observable complex therefore has the same quantum cohomology as the original compact graph. The full tower still distinguishes more raw records than one width can distinguish. [Compact primitive comparison](EXT-015/GAUSSIAN_TESTED_QUANTUM_COHOMOLOGY_UC237.md)

For two opens of the line, the actual derived Wick product over the algebra on their intersection gives the algebra on their union. This follows from the componentwise affine moment model and the acyclic interval overlap graph. When the intersection is empty the common base is the actual vacuum with one shared quantum variable. [Multiplicative excision](EXT-015/MULTIPLICATIVE_EXCISION_GAUSSIAN_WICK_UC240.md)

On a single connected interval, the actual map from the older controlled histories to the ambient graph sends each collision block to its joint affine moments. Once the scalar coefficients are matched, the excess partition classes are the entire fibre. An explicit pair-diagonal difference is visible at every Gaussian width but is a boundary in the ambient quantum complex. [Comparison of older collision classes](EXT-015/OLDER_COLLISION_CLASSES_AMBIENT_COMPARISON_UC243.md)

At a prescribed true collision, Gaussian observations can recover the center observation of every finite normal jet coefficient. Compact tests dual to the normal Gaussian derivatives isolate the coefficients with fixed testing losses. A thin smooth layer can agree with a true pair jet modulo ambient rapid errors, so the extraction needs the prescribed collision sector. [Finite normal jet extraction](EXT-015/FINITE_NORMAL_JET_GAUSSIAN_OBSERVATION_UC246.md)

The true pair diagonal at total weight two retains all three center moment classes at each auxiliary width. Its actual Wick maps into the scalar vacuum preserve the separate observation relation. [Observed pair-diagonal comparison](EXT-015/PAIR_DIAGONAL_QUANTUM_GAUSSIAN_CLASSES_UC249.md)

A marked Wick contraction deletes its two labels from the actual retained partition. This gives the crossing of two true pairs, and the same argument gives all unary Wick operations and legal separated Wick composition on the separately observed images. [Partitionwise Wick descent](EXT-015/PARTITIONWISE_GAUSSIAN_WICK_CONTRACTION_UC252.md)

In the old joint center graph the compact primitive preserves normal regularity for each pair of distinct centers. The moment comparison therefore descends separately in every genuine Gaussian-tested collision partition and preserves the full quantum cohomology at every weight. [All collision moments](EXT-015/PARTITIONWISE_GAUSSIAN_MOMENT_COMPARISON_UC255.md)

Smooth compact joint center kernels over the actual vacuum yield an explicit cochain model closed under overlapping products after Wick transport. Its inclusion preserves the complete collision moment cohomology and the existing separated products on all physical opens. [Overlap-closed collision model](EXT-015/OVERLAP_COHOMOLOGY_SMOOTH_CENTER_CORE_UC258.md)

The overlap model satisfies the derived relative product over the true intersection algebra and the derived algebra Čech comparison of any ordinary physical cover. Every collision-block generator occurs in the component incidence calculation. This algebra gluing uses products and differs from the linear Weiss augmentation. [Full collision-moment gluing](EXT-015/COLLISION_MOMENT_MULTIPLICATIVE_DESCENT_UC261.md)













### What the older support map can see

The explicit map applies an operator to a fixed test tensor and keeps only two real measurements of the output at each positive weight, its integral and its first moment. The other slots carry fixed affine moments. At weight zero it keeps just the integral as a real multiple of the vacuum unit.

This is an exact image calculation on the connected support stages and the full line, at the coefficient singleton and parameter point. At weight two even one of the three separate-slot directions is missing, in addition to all pair-collision coordinates and the quantum scalar. A bump supported in the newly added part of a larger support stage proves the mismatch in ordinary set theory at every finite weight. [Exact observable image](EXT-015/OLDER_SUPPORT_OBSERVABLE_IMAGE_UC144.md)

### The original REACH verdict

The declared renormalized model, its quantum identities and its correctly typed gluing have proofs in the usual ZFC axioms of set theory. The original proposed equivalence between the support-stage and observable diagrams already fails at the vacuum. In the old diagram, a larger stage admits coefficient functions supported outside the smaller interval. In the model's vacuum, all stages have the same scalar algebra and identity transitions. The separate degree-two liquid question asks whether every global extension class is already represented at some bounded support stage. In ZFC the classes represented at bounded stages remain distinct in the global group. The continuum hypothesis gives a global class outside every bounded stage. The partition principle PH1 instead guarantees that every global class has a bounded-stage representative. The CH class survives in the intermediate smooth extension group and vanishes under the actual observable evaluation. The original strong criterion remains unmet. These degree-two classes belong to a different comparison from the degree-minus-one collision relations in the worked example. [Qualified closeout and foundation assumptions](EXT-015/REACH_QUALIFIED_CLOSEOUT_UC088.md) · [Exact comparison diagram](EXT-015/ORIGINAL_TYPED_INTEGRATION_VERDICT_UC085.md)

**Moving point product and Gaussian detection.** A fixed and a moving one-slot delta give a uniform shrinking-probe obstruction to realizing the whole exterior family in the original rapid quotient. This gives a quantitative proof on the narrower literal-product contract in the obstruction family of UC150. Every proposed complete output stage fails at a sufficiently fine Gaussian width, including near the parameter collision. The width may depend on the stage. [The test and exact comparison](EXT-015/MOVING_POINT_PROBE_ACCEPTANCE_UC278.md)

**Prescribed Gaussian width.** The stage-dependent detection statement strengthens to every fixed auxiliary width prescribed in advance, including the physical same-regulator test. Cluster translations preserve all relevant scalar heat weights on each local patch. The original joined-partition cone exclusion and the controlled Gaussian inverse on a frequency cutoff detect a failed original witness. [Prescribed-width acceptance](EXT-015/PRESCRIBED_GAUSSIAN_POINT_ACCEPTANCE_UC281.md)

**Moving-point Wick algebra.** Finite analytic point histories have a common actual scalar image closed under the Gaussian and Wick contractions, products on overlapping regions and the original rapid quotient. The scalar profiles retain transitions on the simultaneous parameter and regulator scales. The class includes the old scalar on its common domain. [Acceptance and exact scope](EXT-015/MOVING_POINT_WICK_VACUUM_ACCEPTANCE_UC284.md)

**Factorized whole-history algebra.** The explicit enlargement contains the entire original mixed source class, gives overlapping independent-input Wick products and preserves the original rapid equivalence and completed linear gluing. A stationary contraction forces nonpolyhomogeneous scalars. The joined-point example excludes a universal all-overlap concatenation rule for the old partitions. [Acceptance and exact scope](EXT-015/FACTORIZED_WHOLE_HISTORY_ACCEPTANCE_UC287.md)

**Inherited collision classes.** After matching the original and enlarged scalar families, the old degree-zero classes map exactly to the polynomial algebra of single-slot affine moments. A compact telescope supplies actual boundaries for the difference between any higher block moment and its matching singleton product. The ambient affine test excludes further inherited relations. [Acceptance and scope](EXT-015/INHERITED_COLLISION_CLASS_ACCEPTANCE_UC290.md)

**Reconstruction from enlarged overlaps.** The actual old smooth-center map into the enlarged Wick algebra admits a based derived overlap diagram whose totalization recovers the old collision algebra after scalar matching. The first overlap has the exterior collision relations as an objectwise split quotient. The original inherited cohomology calculation still describes each single enlarged copy. [Reviewed reconstruction and scope](EXT-015/ENLARGED_COLLISION_RECONSTRUCTION_ACCEPTANCE_UC293.md)

**Affine sources and physical gluing.** An independent displacement variable makes the compact Green correction an admissible source in the same one-dimensional model. In this wider calculus the affine measurements determine every cohomology class. The Wick product glues calculations over their actual common region. The next result identifies the scalar families of these two descriptions. [Reviewed theorem and scope](EXT-015/AFFINE_SOURCE_QUANTUM_ACCEPTANCE_UC296.md)

**The two completed source descriptions agree.** An exact convergent series of ordinary one-slot coefficients carries the joint affine history, including simultaneous collisions. It uses a completion that was already part of the factorized model. The same scalar quantities suffice in both descriptions, and the gluing result now applies to the earlier factorized model itself. [Reviewed equivalence and scope](EXT-015/COMPLETED_AFFINE_HISTORY_ACCEPTANCE_UC300.md)

**A limit on earlier parameter families.** The completed model can represent shared collisions, including the old high-spatial-frequency example. It still imposes one growth exponent for regulator derivatives of every order on a fixed stage. An earlier permitted family has regulator pulses so narrow that each extra derivative can require another inverse power. No uniformly negligible correction can put that family in the completed model. [Reviewed obstruction and scope](EXT-015/REGULATOR_FAMILY_OBSTRUCTION_ACCEPTANCE_UC303.md)

**Which results can we reuse?** We can now answer that question from the full dependence on the smoothing width, even if we have lost the steps of the calculation. Keep spatial frequencies up to the inverse width, then its square, its cube and so on. At each fixed depth of ordinary parameter differentiation, one weak measure of size and one growth power must control all rates of change with respect to the logarithm of the width across every such range. If they do, the proof constructs a valid input for the next operation. What it leaves out counts as one negligible error under the original rule. Any finite list of ranges can miss a failure. [The test and reconstruction](EXT-015/POLYNOMIAL_BAND_HISTORY_CRITERION_UC304.md)

**Zero at every setting?** Narrow the averaging window at any fixed source setting and a particular contribution eventually vanishes. Change the setting as the window narrows and the same contribution approaches 0.607. A point probe forces this difference into the scalar part of a quantum calculation. We can keep the completed model at each individual setting by requiring every parameter derivative there to belong to it. We must still keep the whole family and judge errors uniformly. This larger model admits the earlier ordinary families. In the example the scalar by itself survives the comparison by quantum boundaries, while the complete Wick product is a boundary. [The probe, the cancellation and the extension](EXT-015/JOINT_SCALAR_EXTENSION_UC307.md)

**Joining two regions.** In their overlap put a unit weight on each side of the midpoint at equal distances. Compare this with a double weight at the midpoint. The difference is the second derivative of a tent that fits in the overlap. The two linear entries therefore agree as quantum classes, even when multiplied by the moving signal. The general theorem identifies the enlarged quantum classes with the earlier completed classes after extending the scalar coefficients. It proves gluing over ordinary covers and explains how to keep the older collision information through a separate comparison that also glues. [The proof and its limits](EXT-015/JOINT_SCALAR_BASE_CHANGE_AND_GLUING_UC310.md)

**Before using the field equation.** Changing scalar coefficients suffices for the comparison up to quantum boundaries. One earlier family of ripples lies outside that construction as an intermediate entry, even with the full liquid tensor product. In this example the answer turns on which powers of the inverse smoothing width recur infinitely often. None means a negligible entry. Finitely many recurring powers allow reconstruction. Infinitely many defeat it, even though the entry becomes a boundary. [The proof and the three cases](EXT-015/JOINT_COCHAIN_SCALAR_IMAGE_OBSTRUCTION_UC313.md)

**Which detail matters?** We can keep the returning sequence of ripples and vary two things separately. How precisely must we set the source to see a ripple? How precisely must we set the smoothing width? If both require only ordinary precision, we can reconstruct the entry even though every power returns. In this experiment fine tuning of either dial to the ripple scale defeats reconstruction. The source alone can do this even when the earlier test for changes in smoothing width passes. [The two-rate criterion](EXT-015/TWO_RATE_COCHAIN_SCALAR_CRITERION_UC316.md)

**Which calculations can we rebuild from fixed probes?** Put a point probe at the centre of each of two waves with the same height there. Changing the gain gives equal readings. Sliding the probe exposes the difference between their slopes. The [Fourier theorem](EXT-015/FOURIER_RECONSTRUCTION_JOINT_COCHAINS_UC319.md) gives an exact test for using fixed spatial inputs with joint scalar coefficients in the free field. One spatial order must work across all mixed derivatives on the prescribed bands. A moving point exceeds any such bound. The fixed-input construction is closed under the quantum operations and retains the final quantum classes. The full scalar extension also admits moving completed inputs and its general image is open.

**What can we send to a colleague?** At each positive smoothing width a finite list of wave readings suffices, provided we keep the history across widths and test errors on whole lists. The [finite-list construction](EXT-015/MOVING_FINITE_FOURIER_PRESENTATION_UC322.md) works for the entire joint model, including both the moving point and the returning pulses missed by the scalar extension. One can rebuild the input, calculate a collision, and record the result again. For this recording rule the last retained index must eventually exceed every fixed power of the inverse width. This can require very large lists. Neither a fixed memory budget nor a general numerical speedup follows.

**When is a shorter list enough?** To preserve every later scalar answer under the original Gaussian and Wick rules, we can use the [moving Gaussian probe test](EXT-015/SHARP_GAUSSIAN_SCALAR_OBSERVATION_UC325.md). All probe centres and widths must be followed together. After $m$ halvings the last index must grow faster than every fixed multiple of $2^m\sqrt m$ for these masks. The choice $m2^m$ works. A shorter list may discard genuine intermediate differences, detectable with a finer probe. The stronger UC322 rule still governs full recovery.

**Can we keep just one number?** A normalized Gaussian pairing of two point probes is one at contact and negligible at each fixed positive gap. Keep the gap equal to the width and the reading stays near 0.61. No continuous final reading respecting zero and one can work across these families. The [terminal rule](EXT-015/SCALAR_READOUT_AND_UNIFORM_LIMITS_UC328.md) works when the readings and every parameter derivative converge uniformly on compact settings and coefficient plots. For a smooth density averaged against a unit-area Gaussian, halving the width cuts the second-derivative error bound to a quarter.

**When can we use the result in another collision?** [Joint probe averages](EXT-015/AVERAGED_PROBES_AND_TERMINAL_DISTRIBUTIONS_UC331.md) determine a distribution when every product of fixed smooth profiles gives a terminal reading with the required family control. Both point inputs in a collision can have zero distributional limit while the contact term stays nonzero. For reuse on one side of any cross pairing with such a convergent partner, we need exactly smooth convergence of the whole moving Gaussian response, including every ordinary and centre derivative. On that stronger domain the quantum operations and separated products pass to smooth endpoints.

**Which pieces can be joined?** The [composition theorem](EXT-015/MARKED_TERMINAL_COMPOSITION_AND_CYCLES_UC334.md) lets some positions keep singularities. Mark the positions that jointly pass the smooth response test while the others are tested as distributions. Every connection needs at least one marked end. Draw an arrow from the marked end to the other when only one is marked. Component endpoints always determine the answer to a finite labelled diagram exactly when every connection meets that requirement and the forced arrows have no directed cycle. Closing a forced cycle can produce a finite nonzero result even when every entry along it has zero endpoint.

**What can we send when a loop loses the answer?** Keep the whole response shape measured on a ruler that shrinks with the blur, along with the power describing its strength. The [loop reading theorem](EXT-015/NORMAL_PROFILE_COMPOSITION_AND_LOOP_READINGS_UC337.md) gives a composition rule for controlled profiles on one common scale. When fading just balances concentration, the leading shape suffices. In a divergent calculation, higher terms and the change of base position can affect the finite coefficient. The answer is independent of where the loop is cut.

**What if the connection still matters far from a collision?** In the [Wick composition theorem](EXT-015/COMPOSITION_WITH_UNDIFFERENTIATED_WICK_LINKS_UC340.md), keep the smoothed response at each end and the distance between the ends. Two such connections give a simple check. With separated inputs the distance term can supply the whole limiting answer. For overlapping inputs a correction from rounding the corner can instead supply the entire answer. Ordering the positions handles simultaneous collisions on the line. The theorem gives scalar readings for controlled diagrams at a common width, with an explicit limit on the precision available after each join. It does not classify all open entries.

**Can one unfinished calculation replace another?** At a fixed precision the [continuation test](EXT-015/TWO_SLOT_WICK_CONTINUATION_TEST_UC343.md) reduces every allowed completion to a finite list of patterns at each arity. Make the possible internal connections, group the remaining positions in every way and use one translated Gaussian probe per group. The two-position example agrees on all separate tests through the specified order but gives different answers when the probes travel together. The proof includes hidden vertices and simultaneous collisions. The test parameters still range over positions and offsets. It gives no finite numerical decision procedure or unconditional recovery of the original family.

The strengthened negative result covers the case $\mathfrak d=\aleph_1$, including models without CH. Every single-coordinate degree-two group and the bounded-stage source colimit vanish. The global group has real dimension $2^{\aleph_1}$. The proof constructs its large subspace from compatible arrays modulo finite corrections and proves exactly which such arrays represent zero. [Sharp conditional support result](EXT-015/R3_DOMINATING_NUMBER_PHANTOM_SIZE_UC273.md)

Use the accepted result and its evidence ledger to refresh the affected example and scope here and in the [public reader edition](https://grandchallenge.ai/MATH-PROGRAMME/campaigns/REACH_READER_GUIDE/) when a new REACH milestone is recorded.

## Earlier steps in the programme

The following entries trace the earlier tensor, completion and support results. Each describes the scope of its cited source. The current REACH account is above.

> **Completed restricted mathematics (TK-1 through TK-4):** [Analytic-condensed tensor/kernel note](ANALYTIC_TENSOR_KERNEL_001.md). It proves an all-Schwartz **scalar-Hom-level** kernel comparison, Scholze-backed Banach completed-tensor comparison for the $L^2$ massive free field, a finite-free derived liquid comparison, and explicit infrared/ordinary-solidification no-go boundaries. The object-level Schwartz question was open at this stage and was subsequently resolved in the next note.

> **Derived comparison resolved (QFT-COND-002):** [Derived Schwartz tensor theorem](DERIVED_SCHWARTZ_TENSOR_002.md) establishes the **object-level** tensor equivalence in the derived category of real $p$ -liquid vector spaces for all finite-dimensional Euclidean Schwartz test-function spaces. Higher Tor vanishes by nuclear Fréchet liquid flatness (Clausen–Scholze, Theorem 4.11 and Remark 4.12). This is an established source-backed application, **not** a new theorem about QFT. Free BV observables and descent are treated in later stages below.

> **QFT-COND-003 — compact-support localization:** [Research note and proofs](COMPACT_SUPPORT_FACTORISATION_003.md) constructs liquid compact-support test objects as filtered colimits of nuclear Fréchet support stages, gives a restricted classical and polynomial free quantum BV Weiss-descent construction, and records a rigorous failure of the naive completed **projective LF** tensor substitution. The note left the completion question for the next stages.

> **Quantum completion boundary (QW-001):** [Quantum-weight pro-completion and Weiss obstruction](QUANTUM_WEIGHT_PRO_COMPLETION_004.md) distinguishes a *tower of finite-weight free quantum BV factorization algebras* (each has Weiss descent) from its **ordinary liquid-category inverse limit** (which fails Weiss descent on an explicit disconnected open). The quantum weight is $w=r+2k$ for field degree $r$ and $\hbar$ power $k$; the BV differential preserves it. The next stages test pro-category descent and construct a completed filtered alternative.

> **PRO-001 — the pro-valued locality test:** [Pro-valued Weiss no-go](PRO_VALUED_WEISS_NO_GO_005.md) demonstrates that a **tower of quantum-weight finite-stage factorization algebras** is *not necessarily* a factorization algebra **valued in the pro-category**. A compatible family of local quantum BV moments on a genuine Weiss cover requires unbounded weight cutoffs; every global pro-morphism into a constant object has a bounded cutoff. This identifies a further completion/locality obstruction without any arbitrary singular-product or renormalization claim.

> **CF-001: completed filtered free quantum observables.** [Proof and Costello–Gwilliam comparison](COMPLETE_FILTERED_LIQUID_WEISS_006.md) constructs split complete p-liquid quantum-weight objects with completed tensor and Cech colimits, proves Weiss descent in that target and reconciles the earlier ordinary-product and pro-category no-go results. The later REACH results give a typed comparison for the controlled free scalar.

> **FC-007 — beyond the split-weight category:** [Triangular filtered dg comparison](TRIANGULAR_FILTERED_COMPARISON_007.md) proves two finite counterexamples to a full Costello–Gwilliam equivalence: filtered maps may mix weights, and filtered differentials may raise weight. The same note proves an exact finite-dimensional triangular-matrix equivalence and a finite-filtered Weiss descent propagation theorem that tolerates filtration-raising differentials. This note treats the finite-dimensional comparison. The later REACH work specifies the infinite-dimensional parameter domains it can cover.

> **LFO-010 — strict LF output and infinite-jet boundary:** [Underived smooth multilinear maps to compact-support outputs and the infinite-jet non-splitting obstruction](STRICT_LF_OUTPUT_DERIVED_BOUNDARY_010.md) provides the mixed source-support inverse-limit/target-support filtered-colimit formula, a proof that no *uniform* output compact support can be imposed, and the nonzero strict Fréchet extension for the full Borel jet map. At the time of LFO-010, the unrestricted fixed-source-stage liquid LF-output Hom comparison was **open**; this has now been resolved by LFO-013. The smooth derived question was deferred to the later integration work. [Original verification ledger](RUN_MATRIX_010.md).

> **LFO-013 — underived LFO3 is resolved:** [Strict LF liquid realization and the LFO3 surjectivity theorem](LFO3_SURJECTIVITY_THEOREM_013.md) proves the fixed-source Fréchet to strict-LF-output Hom bijection using scalar probes, Baire category and profinite-plot factorization; the liquid filtered colimit agrees with the strict LF condensed realization for the actual test-function filtration. The stagewise output support may still depend on the source stage. Higher derived Hom and the differentiable comparison require the separate arguments in the later integration work. [Verification matrix](RUN_MATRIX_013.md).

> **DRM-014 — the derived mapping boundary:** [Source-support derived mapping formula, scalar Mittag–Leffler case and explicit higher-Ext counterexample](DERIVED_MAPPING_OBSTRUCTION_014.md) show that mapping out of compact-support liquid sources is a derived inverse limit. Scalar-valued degree-zero restrictions are surjective by Hahn–Banach, but this does not establish higher Ext comparisons. An exact square-zero module counterexample shows why the successful degree-zero LFO-013 comparison cannot automatically be lifted to derived Hom, even for split monomorphic target stages. This result motivates the fixed-source higher Ext and differentiable questions in EXT-015. [Verification matrix](RUN_MATRIX_014.md).

> **EXT-015 — genuine liquid extension programme:** [SPEC and governing question](EXT-015/SPEC.md) define the compact-support stage Ext¹ comparison and the exact goal: can an extension carry genuinely global analytic information that no compact-support stage can capture? [Work packages](EXT-015/WORK_PACKAGES.md) prescribe independent quotient-stage/injectivity, projective-resolution, positive-versus-negative surjectivity, and derived integration tracks. [Extension docket](EXT-015/EXTENSION_DOCKET.md) records hostile controls. [Run matrix](EXT-015/RUN_MATRIX.md) separates plans from verified theorems. The [qualified closeout](EXT-015/REACH_QUALIFIED_CLOSEOUT_UC088.md) records the eventual bounded results, the conditional degree-two verdicts, and the unmet original strong criterion.

> **Historical EXT-015A/B handoff materials:** [A: quotient-stage factorization and Ext¹ injectivity](EXT-015/handoffs/EXT-015A.md) and [B: genuine liquid projective presentations and Borel-jet control](EXT-015/handoffs/EXT-015B.md) are independently executable research candidates with [controller readiness conditions](EXT-015/handoffs/READINESS.md) and a [machine-readable non-executable manifest](EXT-015/handoffs/HANDOFF_INDEX.json). Their exact mathematical source baseline is pinned; neither document creates a worker lease, Issue AVAILABLE state or RESULT/1 authority. Admitted handoff commit readback and actual protected dispatch are separate steps.

## 1. The object and the scientific question

For a free Euclidean scalar field, test functions $f$ do not name individual field values at a point. They name **smeared observables**, $\phi(f)$, because quantum fields are distribution-valued objects. An algebra of observables on an open spacetime region $U$ must also know how observables on disjoint smaller regions combine.

The difficulty is that this construction mixes continuous function spaces, distributions, completed tensor products, chain complexes and higher-coherent locality. The opening REACH account records how condensed mathematics supplies a common setting in the proved free-scalar scope. This background section introduces the original question and an elementary covariance calculation.

**Research question:** Can a carefully delimited analytic-condensed realization of nuclear test-function spaces make derived tensor products and local-to-global reconstruction functorial in a new way, or detect an obstruction invisible to naive algebraic completion?

A translation of the Schwartz kernel theorem into new notation is **not** a new QFT result.

## 2. Required background

| Level | Concepts |
| --- | --- |
| Required | Linear algebra, positive-definite matrices, Gaussian covariance, Schwartz functions, bilinear maps |
| Helpful | Nuclear locally convex spaces, Schwartz kernel theorem, sheaves, symmetric monoidal categories |
| Deferred | Derived condensed analytic modules, BV/BRST, Weiss descent, infinity-categorical factorization |

**Terminological warning.** Clausen–Scholze *condensed mathematics* is not *condensed-matter physics*, nor the older DeWitt *condensed index notation* used in field theory.

## 3. Core bridge: continuous kernels before condensed categories

Let $m>0$ and $E_d=\mathcal S(\mathbb R^d,\mathbb R)$. Write

$$
\widehat f(p)=\int_{\mathbb R^d}e^{-ip\cdot x}f(x)\,dx.
$$

The covariance bilinear form for the massive free Euclidean scalar is

$$
C_m(f,g)
=\int_{\mathbb R^d}
\frac{\widehat f(-p)\widehat g(p)}{|p|^2+m^2}
\frac{dp}{(2\pi)^d}.
$$

By Cauchy–Schwarz and Plancherel,

$$
|C_m(f,g)|\le \frac{1}{m^2}\,\|f\|_{L^2}\|g\|_{L^2}.
$$

For real $f$, we have $\widehat f(-p)=\overline{\widehat f(p)}$, so

$$
C_m(f,f)=
\int_{\mathbb R^d}\frac{|\widehat f(p)|^2}{|p|^2+m^2}
\frac{dp}{(2\pi)^d}\ge0.
$$

Thus the covariance is positive and jointly continuous in the Schwartz topology. These statements are elementary **known** consequences of the Fourier representation, not discoveries.

The Schwartz space is nuclear. The established completed-tensor isomorphism is

$$
\mathcal S(\mathbb R^a)\widehat\otimes_\pi
\mathcal S(\mathbb R^b)
\cong
\mathcal S(\mathbb R^{a+b}).
$$

Therefore the continuous bilinear covariance is represented by a unique tempered distribution on $\mathbb R^{2d}$. This is the known Schwartz kernel theorem in an especially simple setting. It does **not** authorize multiplying singular distributions, restricting arbitrary kernels to diagonals, or asserting renormalized operator products.

## 4. First example by hand: a two-site Gaussian field

Consider a two-dimensional real Gaussian variable $(\phi_1,\phi_2)$ with inverse covariance

$$
A=\begin{pmatrix}3&-1\\-1&3\end{pmatrix}.
$$

The eigenvalues of $A$ are $2$ and $4$, so $A$ is strictly positive and

$$
C=A^{-1}
=\frac18\begin{pmatrix}3&1\\1&3\end{pmatrix}.
$$

Consequently

$$
\mathbb E(\phi_1\phi_2)=\frac18
$$

even though sites $1$ and $2$ are distinct. Gaussian Wick's rule gives

$$
\begin{aligned}
\mathbb E(\phi_1^2\phi_2^2)
&=C_{11}C_{22}+2C_{12}^2\\
&=\frac{11}{64},\\
\mathbb E(\phi_1^2)\mathbb E(\phi_2^2)
&=\frac9{64}.
\end{aligned}
$$

**Lesson:** two separated regions can possess a perfectly valid multiplication of observables without probabilistic independence. Nonzero correlations must not be misdiagnosed as a failure of factorization-algebra locality. Euclidean factorization involves structure maps and descent, not vanishing of all separated correlations.

## 5. Edge example by hand: completion is not automatic

For infinite-dimensional Hilbert spaces such as $\ell^2$, projective and injective completed tensor products need not coincide. In the standard Hilbert-space example, these distinguish trace-class from compact-operator completions, respectively. That distinction is a meaningful analytic datum, not a choice of notation.

Similarly, an indefinite $2\times2$ form such as

$$
C_{\mathrm{bad}}=
\begin{pmatrix}1&0\\0&-1\end{pmatrix}
$$

cannot be a covariance matrix: its second basis vector has negative variance. A proposed analytic-condensed realization must preserve relevant positivity, continuity and completion data rather than merely forget them.

## 6. First reproducible fixture

Execute with a stock Python 3 interpreter:

~~~python
from fractions import Fraction as Q

# Exact inverse of [[3,-1],[-1,3]].
c11, c12, c22 = Q(3, 8), Q(1, 8), Q(3, 8)
wick22 = c11 * c22 + 2 * c12 * c12
independent = c11 * c22

assert wick22 == Q(11, 64)
assert independent == Q(9, 64)
assert wick22 - independent == Q(1, 32)

# Positivity: determinant and diagonal principal minor.
assert c11 > 0 and c11*c22 - c12*c12 > 0

# A negative variance rejects an invalid covariance.
bad_second_variance = Q(-1)
assert bad_second_variance < 0
print("finite covariance and Wick controls: PASS")
~~~

**Input:** the exact rational covariance above.  
**Output:** a PASS message after exact assertions.  
**Support class:** finite symbolic control, not formal proof of any infinite-dimensional condensed equivalence.  
**Failure fixture:** changing $c_{12}$ to zero eliminates the correlation correction, so a test that still reports $11/64$ must fail.

## 7. First local proposition and honest limitation

**Proposition (known benchmark).** For each $d\ge1$ and $m>0$, the displayed $C_m$ extends to a jointly continuous bilinear form on the real Schwartz space and is positive semidefinite.

**Proof.** The multiplier $(|p|^2+m^2)^{-1}$ is bounded by $m^{-2}$. Plancherel and Cauchy–Schwarz give the bound in Section 3, while Fourier conjugacy for real test functions gives positivity. Since Schwartz inclusion into $L^2$ is continuous, so is $C_m$. $\square$

The proposition concerns continuous bilinear maps. The [derived Schwartz comparison](DERIVED_SCHWARTZ_TENSOR_002.md) gives the object-level tensor result for the specified real liquid realization.

## 8. Typing a condensed tensor comparison

Choose explicitly a stable symmetric monoidal analytic-condensed category $\mathcal C_{\mathrm{an}}$, with an appropriately delimited realization $\Phi$ of nuclear locally convex vector spaces. Before defining a tensor comparison, freeze:

1. The site, coefficient ring and category, including which notion of solid/liquid/analytic completion is used.
2. The morphisms represented by $\Phi$: continuous linear maps, with hypotheses.
3. The symmetric monoidal tensor and its derived or completed variant, and the actual unit.
4. Exactness hypotheses and continuous/internal duality.
5. Compatibility with support, colimits and descent, where these are meaningful.

A candidate comparison has the form

$$
\Phi(E)\widehat\otimes^{\mathbb L}_{\mathcal C_{\mathrm{an}}}\Phi(F)
\longrightarrow \Phi(E\widehat\otimes_\pi F)
$$

The first task is to define that arrow and show when it is an equivalence. The tensor symbol on the left is schematic here. For Schwartz inputs the [derived Schwartz comparison](DERIVED_SCHWARTZ_TENSOR_002.md) specifies the derived real liquid tensor and proves the equivalence. Other inputs require their own hypotheses.

**Minimal test family:** $E=\mathcal S(\mathbb R^a)$, $F=\mathcal S(\mathbb R^b)$, including $a=b=0$. Then test relevant compactly supported smooth-function LF spaces, distribution duals and exact sequences individually, without silently transferring a Schwartz-space result to all locally convex spaces.

**Negative result counts.** A rigorously identified failure of the comparison, an obstruction class, or a boundary between two completion choices can be more valuable than forcing a false equivalence.

## 9. Local-to-global and higher-categorical continuation

The actual free-field BV complexes, their completed target and their disjoint structure maps are constructed for the declared free-scalar model. The Weiss theorem then compares the complex of an open region with the completed gluing of its patches. Compare the [original typed integration](EXT-015/ORIGINAL_TYPED_INTEGRATION_VERDICT_UC085.md) with the [later joint liquid descent proof](EXT-015/AFFINE_RELATIONS_WEISS_DESCENT_UC111.md) to see how the precise source and target change.

For quantum observables, check the covariance/Wick operations against the selected analytic completion. Singular coincident-point products and renormalization require independent hypotheses and are **not** solved by the Schwartz kernel theorem.

Later gauge-theory experiments may use derived BRST/BV complexes and their local-to-global obstructions. These are subsequent research targets, not present claims.

In particular, the 2026 analysis of algebraic QFT versus prefactorization algebras reduces, but does not completely settle, a general infinity-categorical equivalence problem. No claim here bypasses that boundary.

## 10. Challenge ladder and completion tests

| Stage | Task | Completion test |
| --- | --- | --- |
| Exercise | Reproduce $A^{-1}$ and Wick's four-point formula | Exact rational results above |
| Fixture | Run the Python control and its altered-covariance negative case | Positive fixture passes; negative case detected |
| Source audit | Pin exact kernel/nuclear/factorization statements in primary literature | Hypotheses and provenance recorded |
| Restricted lemma | Define $\Phi$ and its continuous-Hom comparison on Schwartz spaces | Fully typed statement or specific counterexample |
| Analytic theorem | Analyze $\Phi(E)\widehat\otimes^\mathbb L\Phi(F)$ for a finite test family | Proof with all completion and exactness assumptions |
| Physics comparison | Reproduce the two-interval collision calculation in the opening section | Count six products on the two single-interval patches and nine additional products on their union |
| Novelty gate | Derive a new invariant, obstruction or improved gluing/completion criterion | Not reducible to a cited known theorem |

## 11. Certification path and continuation graph

The teaching sequence and its support are as follows.

~~~text
finite Gaussian and Schwartz covariance benchmark [known, reproducible]
  -> derived real liquid Schwartz tensor [proved for the stated input spaces]
  -> controlled renormalized free scalar [reviewed proof for the declared class]
  -> collision moments, completed product and Weiss descent [reviewed proofs]
  -> affine readout relations and sharp cover bound [reviewed through UC113]
  -> reconstruction from derived affine overlaps [reviewed through UC116]
  -> explicit overlap maps and signed recovery of the six products [reviewed through UC119]
  -> effective descent for complete coefficient modules [reviewed through UC122]
  -> physical Weiss descent for coefficient actions and maps [reviewed through UC125]
  -> sharp finite cover bound for coefficients [reviewed through UC128]
  -> exact criterion for termwise affine coefficient restriction [reviewed through UC131]
  -> first restriction obstruction for every nonzero affine system [reviewed through UC134]
  -> sharp finite affine descent for arbitrary compatible partial systems [reviewed through UC137]
  -> joint reconstruction with sharp physical and affine bounds [reviewed through UC140]
  -> complete reconstruction from varying physical cover stages [reviewed through UC143]

original support-stage equivalence [refuted in ZFC at the vacuum]
  -> separate degree-two support comparison [conditional verdicts in UC088]
~~~

Lean/CMDG CM4 supplies a rigorous **integer module-level** predecessor. It must not be silently used as a theorem about real or complex analytic coefficients, derived condensations, solid tensor completions, or QFT observables. Any formalization beyond that boundary requires a new dependency audit and actual replay.

Repository artifacts must keep mathematical claims, literature-dependent facts, speculative targets, and experimental data separately marked. Admission uses the ordinary protected GCL route with exact-head validation, not an extra per-entry human ritual.

## 12. Bibliography and claim-support audit

| Source | Exact role | Imported claim | Current audit |
| --- | --- | --- | --- |
| Scholze, *Lectures on Condensed Mathematics* (arXiv:2605.03658, 2026) | Condensed/solid foundations | Baseline theory, not a QFT construction | Primary source identified; detailed API audit pending |
| Clausen–Scholze, *Condensed Mathematics and Complex Geometry* (arXiv:2605.11731, 2026) | Analytic-condensed context | Existing complex-analytic methods | Primary source identified; detailed audit pending |
| Costello–Gwilliam, *Factorization Algebra* (arXiv:2310.06137) | Local observables, higher structure | Definitions and known examples | Primary source identified |
| Gwilliam–Rejzner, *Relating Nets and Factorization Algebras of Observables: Free Field Theories*, CMP 373 (2020), 107–174 | Nuclear-space free-field benchmark | Existing free-field comparisons | Primary article identified |
| Benini, Carmona, Grant-Stuart, Schenkel, *On the equivalence of AQFTs and prefactorization algebras*, Lett. Math. Phys. 116 (2026), article 13 | Delimits infinity-categorical comparison | A remaining obstruction/open generality | Primary article identified |
| Barwick, *Factorization algebras in quite a lot of generality* (arXiv:2602.01292, 2026) | Broader geometric generality, novelty check | No condensed-QFT result inferred | Primary preprint identified |

**Support status.** The continuous covariance and Schwartz tensor examples are established benchmarks. The REACH section links the later bounded research results, their review records and the exact claim boundaries.
