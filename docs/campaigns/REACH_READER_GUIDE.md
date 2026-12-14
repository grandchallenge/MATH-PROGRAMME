---
description: A ringing string and a silent one can have exactly the same average position. A calculation in a quantum field shows what can go wrong when a correct zero is all you save.
---

# What survives a collision?

<p class="page-deck">Touch a ringing string and the note dies. You can hear the difference. Could someone given only the string’s average position tell which one you heard?</p>

<span id="why-physicists-care-about-coincident-positions"></span>
<span id="you-take-the-left-interval"></span>

## Where does a string store its energy?

Watch the midpoint of an ideal string sounding its lowest note. Every upward displacement has an equal downward one half a cycle later. Over a complete cycle its average displacement from rest is exactly zero. Once you mute the string and it settles, the average is zero again. Write the two averages in a notebook and cover the labels. Nothing on the page can tell you which zero came from the ringing string. Measuring the average to more decimal places would do nothing to help.

The ringing string carries energy. Where is it? Picture a taut string under constant tension, free to move up and down between fixed ends. Freeze it at the turn of its swing. Every point is momentarily still. Which of the two marked places stores more of the vibration’s energy per unit length?

[![A string arches between two fixed ends. At a quarter of the way across, the marked flank tilts upward. At the highest point, the marked crest is level. Short tangent lines show the two slopes.](../assets/reach/string-energy.png)](../assets/reach/string-energy.png)

*The solid curve is the shape of the string at the turn of its swing, with its height exaggerated to show the tilt. The dashed line is its resting position.*

The crest has travelled farthest. But lay a tiny ruler along the string there and it lies level. On the flank the ruler tilts. A sloping piece spans the same horizontal distance along a longer diagonal, and stretching a string under tension takes work. For gentle slopes the extra energy per unit length is proportional to the square of the slope. So the flank stores more at this instant. To locate the energy, we had to multiply the slope at one place by itself. [The energy calculation for a taut string, §4.4](https://davidmorin.physics.fas.harvard.edu/sites/g/files/omnuum12331/files/2025-10/waves_transverse.pdf#page=18)

## What changes for a quantum field?

The height of the string is an example of a *field*. It gives a quantity at each position. In a quantum theory the starting rules tell us about a field averaged over a region. Asking for its energy in that region can require the square of the field or of its slope. Averaging the field and squaring the answer would answer a different question. Two opposite slopes, for instance, average to zero even though each stores energy.

These products enter predictions you can check in a laboratory. In 1998 U. Mohideen and Anushree Roy brought a metal-coated sphere close to a plate and measured their Casimir attraction by how far a tiny lever bent. One way to calculate such a force is to add up the electromagnetic stress around an object. That stress depends on products of field components at the same place. [The sphere and plate experiment](https://arxiv.org/abs/physics/9805038) · [How field products enter the force calculation, §III](https://doi.org/10.1103/PhysRevA.88.022514)

How do you form a product at one place? One method starts with two positions, one for each factor. As the positions come together, part of the expression can grow without bound. Keeping the gap visible lets you identify what to subtract. Physicists call this *point separation*. [Christensen’s original paper](https://doi.org/10.1103/PhysRevD.14.2490)

## What must an unfinished calculation remember?

The force on the lever is a question for electromagnetism. In a simpler theory we can follow a single contribution through the steps of a calculation. REACH asks what that first step has to pass on. We study one field on a line, with no self-interaction, called a *free scalar field*. When two positions in its formula coincide, we call that a “collision”. We smooth the collision over a small width, then shrink the width towards zero. **If a term tends to zero, can we cross it out before the next step?**

For this model the answer depends on what comes next. A later operation at the collision can grow at exactly the rate the term shrinks. Keep the term and it makes a finite contribution. Cross it out and that contribution disappears. REACH gives precise rules for what to keep between steps.

!!! note "What the research establishes"
    Reviewed proofs show how to reuse such records for the specified quantum operations on the line and how to combine calculations on overlapping intervals. Whether this offers a computational advantage in standard field calculations remains open.

To see the difficulty for yourself, hold the first position fixed and slide the second past it. The next graph shows the weight the model gives the pair as their separation changes. [Download the illustrated reader guide (PDF)](../assets/reach-reader-guide.pdf)

## The change of slope at a corner

A **contraction** joins two entries in the calculation using a weight. One such weight in our model is $P(z)=|z|/2$, where $z$ is the signed separation. Both $z=2$ and $z=-2$ give weight 1. The positions coincide at $z=0$.

[![The graph of P of z equals the absolute value of z divided by two. The left arm has slope minus one half, the right arm has slope plus one half, and they meet at the origin.](../assets/reach/wick-kernel-corner.png)](../assets/reach/wick-kernel-corner.png)

*The horizontal axis is the separation. The graph gives the weight used in the calculation.*

<details id="try-the-slope-change">
<summary>How much does the slope change when you cross 0?</summary>
<p>On the right the slope is +½. On the left it is −½. Subtract the left slope from the right slope and you get 1.</p>
</details>

On either straight piece the slope stays constant. Every bit of its change occurs at the corner. Across any interval containing the corner, the total change is 1, however short the interval. This is what it means here to say that the second derivative is a unit point mass at 0. The next section shows how the model resolves that change over a positive width. [The model’s joining weights and their derivative identity](https://github.com/grandchallenge/MATH-PROGRAMME/blob/6d62912eae2c3f37004822513204d29864bc75d9/research/condensed-qft/EXT-015/GAUSSIAN_WICK_COLLISION_NORMAL_FORM_105.md#4-the-actual-gaussianwick-kernels-are-represented-exactly)

<span id="the-question-reach-isolates"></span>
<span id="why-does-it-matter-that-the-positions-meet"></span>
<span id="move-your-colleagues-dot"></span>

## Round the corner and measure the change

Average the graph over nearby separations with a Gaussian of width $\epsilon$. This rounds the corner. The slope now changes smoothly over a short stretch. The graph below measures how fast that slope changes. It is a bell-shaped curve with total area 1. Make the width smaller and the curve packs that same area nearer to zero. The smoothed weight is written $P_\epsilon$, and its second derivative is the Gaussian $\kappa_\epsilon$.

[![Two Gaussian profiles. As the smoothing width decreases the curve has a taller, narrower peak at zero separation.](../assets/reach/gaussian-collision.png)](../assets/reach/gaussian-collision.png)

*The Gaussian gives the change of slope per unit of separation. Its area gives the total change.*

<details id="try-a-fixed-separation">
<summary>What happens if you look at one fixed positive separation?</summary>
<p>The Gaussian there tends to zero as the width shrinks. Its total area stays one because the change of slope concentrates near zero separation.</p>
</details>

The peak height is $\kappa_\epsilon(0)=1/(\sqrt{2\pi}\,\epsilon)$. That inverse width comes from the model’s actual contraction. It can turn a term that is small before contraction into a finite contribution afterward.

<span id="start-with-one-calculation"></span>
<span id="can-you-save-the-zero"></span>
<span id="your-colleague-writes-zero"></span>

## Two inputs with the same finite answer

The model admits a pair of entries both supported at the same point, with the labels that select the Gaussian contraction. Compare two inputs for that rule. One is identically zero. In the other, the pair has coefficient $\epsilon$. If we take the finite answer at width zero at this stage, both inputs give zero.

Now contract at positive width. The second input has coefficient $\epsilon$, and the Gaussian at separation zero contributes $1/(\sqrt{2\pi}\,\epsilon)$. Their product is the same finite number at every width. In units of $1/\sqrt{2\pi}$, the comparison is:

| Before contraction | After contraction |
| --- | --- |
| 0 | 0 × 100 = 0 |
| 0.01 | 0.01 × 100 = 1 |

[![At width 0.01, replacing the small coefficient by its limiting zero gives zero after contraction. Keeping 0.01 through the contraction gives one in normalized units.](../assets/reach/keep-the-width-through-a-collision.png)](../assets/reach/keep-the-width-through-a-collision.png)

*The two inputs can share a finite answer and still give different answers under the next operation.*

This is a test of the actual model. Any rule that receives only the finite answer would receive the same input, zero, in both cases. It could not reproduce both contracted results. [The exact two-slot calculation, equation 111.16](https://github.com/grandchallenge/MATH-PROGRAMME/blob/6d62912eae2c3f37004822513204d29864bc75d9/research/condensed-qft/EXT-015/RENORMALIZED_QUANTUM_STRUCTURE_111.md#6-exact-finite-readout-defect-and-the-corrected-cochain-comparison)

<span id="let-the-separation-shrink-along-with-the-width"></span>

The same expression also checks what happens away from contact. In normalized units the product is $\exp(-z^2/(2\epsilon^2))$. At $z=0$ it is $1$. With $z$ fixed at $1$ it tends to $0$. With $z=\epsilon$ it is $e^{-1/2}$ at every width. The first and third cases end at the same separation and give different limits. [Replay the three cases in Wolfram Language](../assets/wolfram/reach_collision_exhibit.wl)

<span id="from-one-join-to-a-reusable-calculation"></span>
<span id="what-should-she-send-you"></span>

## What REACH adds

Recall the two zeros in the notebook. Averaging the string’s motion erased the distinction between a note and silence. Here a different operation erases information. Taking the width to zero too soon makes two inputs look identical, even though the next calculation gives zero for one and a full unit for the other in our chosen units. Making the width still smaller never reduces that discrepancy. Someone who receives just the intermediate zero has no way to recover the missing unit.

For a general input in the model, the record also keeps track of how the positions approach one another. REACH defines which differences between records count as negligible and proves that the allowed quantum operations respect that rule. This is what lets a partial calculation serve as input to a larger one. Liquid mathematics supplies a common setting for continuously varying records and for matching the information they share on overlapping regions. [How local quantum calculations fit together](#how-do-local-quantum-calculations-fit-together)

The change of slope at a corner is standard mathematics. The research result concerns the larger class for which the intermediate operations and gluing work together. The rules are proved on that class, and their usefulness as a faster method for standard calculations remains open.

## Where to go from here

Begin with the next section if you want to see what two position variables mean in a local calculation. Then follow [a second contraction that recovers a vanished signal](#can-a-second-contraction-recover-a-vanished-signal) or [the theorem for overlapping regions](#can-calculations-on-overlapping-regions-be-combined). The longer guide contains the exact source links and the [limits of the completed model](#does-the-completed-model-cover-every-earlier-parameter-family).

If you have the result of an earlier calculation and want to use it in another one, [how can you tell whether it contains enough information?](#which-earlier-calculations-can-we-reuse) For a case where discarding an entry would lose a contribution, try [following a moving signal](#can-a-signal-disappear-at-every-setting-and-still-matter). Then see [how two regions can share one answer](#when-can-two-regions-share-one-answer).

The [three ripple patterns](#can-we-rebuild-every-intermediate-entry) show why a shortcut that works for the final answer can miss a step you still need.
The [two adjustable dials](#was-the-smoothing-width-to-blame) let us find out which change defeats the shortcut.
The [moving probe](#can-we-keep-the-probe-still) asks how much of a calculation we can reuse when we change where we measure.
The [growing list of waves](#can-a-finite-list-follow-a-moving-probe) shows how we can pass the entire calculation on, and what that costs.
For [later scalar readings](#what-if-we-only-need-the-later-readings) we can send a much shorter list.
The [two approaching probes](#can-we-keep-just-one-number) show when a final number can lose the answer.
See [what the probes record together](#where-did-the-pair-land), then [what happens when two fading inputs meet](#two-fading-signals-meet).
The [two triangles](#can-we-close-the-loop) show when three colleagues can combine their final answers.
See [what the three should send](#what-should-the-three-send) when their final numbers lose the answer. Then try [the shortcut that removes a corner](#can-we-square-away-the-corner). Finally, [test whether you can trust a shortcut](#can-i-trust-your-shortcut).

## What happens when two slots meet?

A **slot** is one position variable in the calculation. The bars below give the possible positions for two slots on the same ruler. The top pair of bars keeps the slots apart. The bottom pair allows two choices at 0, so the separation can be 0.

[![Two drawings on the same number line. In the first, the allowed positions in the two regions do not overlap. In the second, both slots can be at zero, shown by the two aligned dots.](../assets/reach/where-local-field-readings-meet.png)](../assets/reach/where-local-field-readings-meet.png)

*The filled dots show a choice of positions. The hollow circles mark excluded endpoints.*

Move the two filled dots in the same direction by the same amount. Their midpoint changes and their separation stays fixed. Move them in opposite directions by the same amount and the separation changes while the midpoint stays fixed. The next tests distinguish these two motions.

For two positions $x_1,x_2$, let $c$ be their midpoint and $z=x_1-x_2$ their separation. The three pair-collision measurements use these tests:

$$
1,\qquad c,\qquad x_1x_2=c^2-\frac{z^2}{4}.
$$

The last test picks up a second derivative across the collision, because it contains the square of the separation. The midpoint alone would miss that contribution. In the liquid model the corresponding coordinates stay available for composition. [Pair moments and the normal derivative](https://github.com/grandchallenge/MATH-PROGRAMME/blob/6d62912eae2c3f37004822513204d29864bc75d9/research/condensed-qft/EXT-015/COLLISION_LIQUID_WEIGHT_TWO_UC092.md)

## Why use a liquid model?

Liquid mathematics gives continuous families, their coefficient spaces and their derived products a common setting. The construction keeps smooth parameter derivatives and respects the rule for discarding differences that decay rapidly as the regulator is removed. Every group of coincident slots has its own polynomial moment coordinates.

Separated regions compose over one shared vacuum algebra. The empty region supplies that same unit. Each finite-weight term can involve only finitely many components, while different weights may use different components. The completed model holds these weights together. The derived product also works for two general complete inputs. For an example, take two copies of the vacuum with the formal quantum parameter $\hbar$ set to zero. The derived product keeps an extra relation class that records this shared constraint. [All-weight collision model](https://github.com/grandchallenge/MATH-PROGRAMME/blob/6d62912eae2c3f37004822513204d29864bc75d9/research/condensed-qft/EXT-015/COLLISION_LIQUID_ALL_WEIGHTS_UC093.md) · [Completed derived product](https://github.com/grandchallenge/MATH-PROGRAMME/blob/6d62912eae2c3f37004822513204d29864bc75d9/research/condensed-qft/EXT-015/AMBIENT_COMPLETED_LIQUID_TENSOR_UC105.md)

## Why nine products go missing

On a single interval, the simpler field tests use an affine function $a+bx$, given by its intercept and slope. Its square has three coefficients. The **affine readout** replaces each independent pair-collision measurement by the corresponding quadratic expression in the one-slot measurements. Each difference is a relation that the readout sends to zero. The derived comparison records one class for each such relation, at **weight two and degree minus one**. Here total weight counts one per slot and two per power of $\hbar$.

Now take two disjoint intervals with relation coordinates $L_0,L_1,L_2$ and $R_0,R_1,R_2$. Exchanging the factors of a product of two relations reverses its sign, so each unordered pair of distinct coordinates counts once. There are three products using only left coordinates and three using only right coordinates. The nine mixed products have one coordinate from each side.

| Left factor | Right factor $R_0$ | Right factor $R_1$ | Right factor $R_2$ |
| --- | --- | --- | --- |
| $L_0$ | $L_0\wedge R_0$ | $L_0\wedge R_1$ | $L_0\wedge R_2$ |
| $L_1$ | $L_1\wedge R_0$ | $L_1\wedge R_1$ | $L_1\wedge R_2$ |
| $L_2$ | $L_2\wedge R_0$ | $L_2\wedge R_1$ | $L_2\wedge R_2$ |

The union has **15 products** in this sector, at weight four and degree minus two. A cover by the separate intervals sees the six products confined to a single patch. It misses **all nine mixed products**. [Derived relations and the interval merger](https://github.com/grandchallenge/MATH-PROGRAMME/blob/6d62912eae2c3f37004822513204d29864bc75d9/research/condensed-qft/EXT-015/AFFINE_READOUT_DERIVED_RELATIONS_UC108.md)

[![Two separate intervals carry three relations each. A three-by-three grid shows the nine ways to pair a relation from the left interval with one from the right.](../assets/reach/mixed-overlap-products.png)](../assets/reach/mixed-overlap-products.png)

*Each square pairs one relation from each interval. Looking at each interval on its own leaves all nine of these pairings out.*

<details>
<summary>Try it: what happens if both intervals sit inside one larger interval?</summary>
<p>The two triples of pair relations map to one by addition. L0 and R0 now denote the same class, and likewise for indices 1 and 2. The three products with matching indices vanish because an exterior product of a class with itself is zero.</p>
</details>

## Which covers suffice?

A cover that places any two chosen points in a common patch recovers all fifteen products in the example. The general result allows us to determine how many points a cover needs to see together. For the summand of weight $w$ and intrinsic cohomological degree $-q$, with $2q\le w$, it suffices that every set of up to $w-q$ points lies in one patch. These numbers count how many block centers a term can involve. The bound is sharp as a uniform guarantee. A **Weiss cover** has the joint containment property for every finite set, so it gives gluing at every weight, including on opens with infinitely many components. [All-open descent and the sharp example](https://github.com/grandchallenge/MATH-PROGRAMME/blob/6d62912eae2c3f37004822513204d29864bc75d9/research/condensed-qft/EXT-015/AFFINE_RELATIONS_WEISS_DESCENT_UC111.md)

## Can the simpler model recover the full record?

The affine readout forgets pair-collision information. The first derived overlap compares two copies of that readout over the collision algebra and records the missing relations. Successive overlaps compare more copies. Their maps record how those comparisons fit together.

Combining the affine readout and the first overlap recovers all weights through three. On one interval, six quadratic products of pair differences are still missing at weight four. Adding the next overlap recovers that weight. In general stage $n$ recovers all weights below $2(n+1)$, and taking all the stages recovers the completed collision algebra. The count of six here concerns products in the collision algebra on one interval. The nine above are products of relations across two intervals in the derived overlap. [Reconstruction theorem and sharp stage bound](https://github.com/grandchallenge/MATH-PROGRAMME/blob/e20204b69137add0d791addca222762503cd79e6/research/condensed-qft/EXT-015/AFFINE_COLLISION_RECONSTRUCTION_UC114.md)

## How the overlap maps are built

With three copies of the affine readout, the outer difference is the sum of the two adjacent differences. Identifying adjacent copies makes their difference zero. These rules specify the maps for any number of copies, and the proof identifies them with the actual derived overlaps.

On a single interval there are three choices of pair measurement for each adjacent difference. Their nine ordered products at weight four have three antisymmetric differences that become boundaries. That leaves six symmetric quadratic products, including squares. The calculation identifies them with the six products recovered at the second stage. The construction also respects inclusion and disjoint products on arbitrary opens. [Direct overlap model with the signed weight-four calculation](https://github.com/grandchallenge/MATH-PROGRAMME/blob/360666b615176ac7edb0c9956cbfa3c8d8b6095e/research/condensed-qft/EXT-015/EXPLICIT_AFFINE_OVERLAP_DIAGRAM_UC117.md)

## Gluing the coefficients

The overlaps can carry coefficient objects as well as collision measurements. A coefficient object specifies what can be used as coefficients and how the observable algebra acts on them. Start with a coefficient object on each overlap and compatible identifications along every overlap map. The full system comes from a coefficient object over the collision algebra, uniquely up to equivalence. Compatible maps are recovered too.

To see why the weight cutoff helps, keep weights zero through three. Each collision difference has weight at least two, so any product of two falls outside this range. That makes the finite gluing problem solvable. Higher weights require more overlaps. Matching the results across all cutoffs recovers the complete coefficient object. [Effective coefficient descent and its limits](https://github.com/grandchallenge/MATH-PROGRAMME/blob/0a510ef8c9745e903f0a653d5924212474f59087/research/condensed-qft/EXT-015/AFFINE_COEFFICIENT_DESCENT_UC120.md)


At a fixed weight cutoff, even the overlap diagram can be finite. Through weight three, any compatible system on the affine readout and its first overlap, with all their maps and compatibility data, extends uniquely up to equivalence. At weight four the second overlap is needed for a guarantee that works for every system. If a system starts at a higher weight, fewer overlap degrees can suffice for the same cutoff. [How many overlaps suffice?](https://github.com/grandchallenge/MATH-PROGRAMME/blob/69b05f5516b94a6e4fd8a92d6044fe382c0695f3/research/condensed-qft/EXT-015/SHARP_FINITE_AFFINE_DESCENT_UC135.md)

## Gluing across physical regions

There is a second gluing question. Suppose each physical patch has a coefficient object, and their actions agree wherever the patches meet. Two separated patches can agree on the empty region even when applying their actions in opposite orders gives different answers. For example, the left action can move a coefficient from weight zero to one, and the right action from one to two. Left then right moves the coefficient two steps, while right then left sends it to zero. A single action over the union would require those two separated observables to commute.

A Weiss cover puts every finite set of points together in some patch. It gives the joint tests needed to glue all patch actions, including the maps between coefficient objects. If we keep only weights zero through three, it suffices to put every set of up to three points together. The result applies to the collision algebra and separately to each affine overlap algebra. [Proof and two-interval example](https://github.com/grandchallenge/MATH-PROGRAMME/blob/04ccab8137ac24cf5f9e83117d02b9e452b82201/research/condensed-qft/EXT-015/SPATIAL_COEFFICIENT_WEISS_DESCENT_UC123.md)

For this model the finite bound is sharp. Cover three disjoint intervals by the three unions of two intervals. Every pair of points fits in a patch, so the patches can check each pairwise commutation. The proof finds a weight-three relation involving all three intervals that the patches cannot enforce together. The same construction works with any number of intervals and gives compatible local coefficients with no global extension. [Proof of the sharp bound](https://github.com/grandchallenge/MATH-PROGRAMME/blob/5f2e7386cb92f95b03339201fc134b786ea790f1/research/condensed-qft/EXT-015/SHARP_COEFFICIENT_COVER_BOUND_UC126.md)

## When can we restrict overlap by overlap?

If a smaller region contains one piece of each connected component of the larger region, direct restriction works for every affine coefficient system. If the smaller region drops a component or splits one into several pieces, there is a system for which direct restriction fails already at weight two.

The two failures have different causes. Dropping a component loses its three pair-collision measurements. Splitting a component means that two local sets of measurements refer to the same larger component, and their differences leave an extra relation in the derived comparison. In either case one can recover the full coefficient object first, restrict it, and form the affine overlaps on the smaller region. [Spatial restriction criterion and proof](https://github.com/grandchallenge/MATH-PROGRAMME/blob/372882d710e5b6020aadf4a70395960d4d987dd9/research/condensed-qft/EXT-015/AFFINE_SPATIAL_RESTRICTION_CRITERION_UC129.md)

How soon does the failure show up? For a nonzero system, find its first nonzero weight after isolating each layer of the filtration. When the components change, direct restriction fails two weights later. For example, a system that starts at weight three can be restricted overlap by overlap through weight four. At weight five the discrepancy appears, and the reconstruction procedure is needed. [Proof of the first obstruction](https://github.com/grandchallenge/MATH-PROGRAMME/blob/f092b92eef048102fbebd73c9b3c5687af81f061/research/condensed-qft/EXT-015/INDIVIDUAL_AFFINE_RESTRICTION_OBSTRUCTION_UC132.md)

## How much local data is enough?

The two kinds of gluing give one procedure. Recover a coefficient action on each patch from its affine overlaps. Then glue those actions across the physical cover. The procedure also recovers maps between systems and respects composition across separated regions.

| Weights kept | Points that must fit in a common physical patch | Affine data on each patch |
| --- | --- | --- |
| Zero through three | Every set of up to three | Readout and first overlap |
| Three through five | Every set of up to two | Readout and first overlap |

Each requirement is sharp as a uniform guarantee. More affine overlaps cannot repair a physical cover that misses a necessary joint configuration. A better physical cover cannot replace a missing affine overlap. [Joint reconstruction theorem and exact bounds](https://github.com/grandchallenge/MATH-PROGRAMME/blob/149ce6134ee15a0b9ebf7a4ec66a543a67e856ce/research/condensed-qft/EXT-015/BOUNDED_JOINT_COEFFICIENT_RECONSTRUCTION_UC138.md)

## Changing covers as more weights are kept

The physical cover can change with the weight cutoff. Suppose one stage keeps weights through three and the next keeps weights through five. To compare them, keep only weights through three on both and intersect the patches of one cover with those of the other. Then compare their affine data on these common patches. If the stages fit together in this way, the whole sequence determines one complete coefficient system, including its maps.

On a region with infinitely many intervals, one can let each stage use patches meeting only a bounded number of components. That bound grows as more weights are kept. The procedure can recover a system that uses different components at different weights. [Complete reconstruction with changing covers](https://github.com/grandchallenge/MATH-PROGRAMME/blob/4bd45771104d7d001e71bed4b31df46d7792d458/research/condensed-qft/EXT-015/COMPLETE_RECONSTRUCTION_VARYING_COVERS_UC141.md)

## What happens when supports overlap?

Two observables can refer to the same region and still have their own input slots. For the scalar kernels, including collision terms with smooth coefficients along the collision, we can keep those slots separate, form their joint record, and then apply the Wick contractions. This gives a product that works through overlap and agrees with the established product on separated regions. The rule for discarding negligible regulator errors still holds.

Take two observables that average the fourth power of the field’s slope. The term with two Wick contractions has finite coefficient zero. Using its whole record for a third contraction gives a nonzero finite coefficient, determined by a second derivative across the collision. If we pass along only the zero finite answer, the next step misses that term.

With three observables, one simultaneous collision already produces a derivative that mixes two separations. It gives the same result in both groupings. The proof works for any finite number of these scalar collision records, with uniform bounds as the supports move through one another. General distributional coefficients at the centers of collisions need a further test. [Overlapping quantum composition](https://github.com/grandchallenge/MATH-PROGRAMME/blob/03930111400f41cfb0084648c968656514910dcc/research/condensed-qft/EXT-015/SCALAR_OVERLAP_QUANTUM_COMPOSITION_UC147.md)

### What happens with moving point sources?

There was a sharp limit to the previous mixed model. Fix one point source and slide a second toward it. Each fixed pair can be represented, even when the points coincide. A single admissible family through the crossing is a stronger requirement. The proof shows that the existing source class cannot supply it while agreeing up to negligible errors with the established product at every separated pair.

The missing ingredient is a way to describe the collision in the motion parameter as well as in physical space. The scalar product above applies to smooth coefficients along collision centers. The moving-point obstruction tests genuinely singular center coefficients. [Moving-point obstruction](https://github.com/grandchallenge/MATH-PROGRAMME/blob/10b8db8443d25464cc947d1eec6d13b9578dd8f2/research/condensed-qft/EXT-015/MOVING_CENTER_OVERLAP_OBSTRUCTION_UC150.md)

### How can we follow a crossing?

The enlarged model keeps the motion as part of the collision record. It works for any finite number of centers moving by affine rules, where each position is a constant plus a linear function of the parameters. Several centers can meet at once, and some vertices can still be integrated out. Products and successive Wick contractions use the same rule for discarding negligible regulator errors.

There are two ways to ask for a finite answer. At each fixed separation, the Gaussian contraction has zero finite coefficient. Across the whole motion, its peak narrows and keeps total mass one. Its finite distribution is a point mass at the crossing. The record therefore supports a calculation that the collection of fixed-position finite answers would miss.

A very flat smooth change of parameter can produce an inverse square root of a logarithm. The present class of subtraction expansions uses powers and integer log degrees. The proof identifies where a larger class would be needed. [Affine collision composition](https://github.com/grandchallenge/MATH-PROGRAMME/blob/ba42022fd768a92b168dedc3383435c3eeb20b0a/research/condensed-qft/EXT-015/AFFINE_COLLISION_QUANTUM_COMPOSITION_UC153.md)

## Which collisions can carry a hidden distribution?

Some observables have a distribution at a hidden center where the earlier examples used a smooth scalar coefficient. The new test asks whether the motion and integration variables can solve the coincidence equations while the hidden distribution variables stay free. When they can, we can do the singular integration first and then apply the hidden distribution. The test applies to the combined history of a product, including simultaneous collisions.

The simplest example uses a Gaussian to sample a compact distribution at a moving center. Test the whole motion and the finite answer is the original distribution, expressed in the motion parameter. Pin the center and the guarantee can fail. Even a bounded density can oscillate at finer and finer scales near that point, leaving the Gaussian contraction without a finite coefficient in the current expansion class.

The projection test guarantees a finite answer for every compact distribution in the relevant neighborhood. If it fails, particular coefficients can still work when their small-scale behavior is controlled. [Mixed collision projection criterion](https://github.com/grandchallenge/MATH-PROGRAMME/blob/d75c35d7c2b4d5a4e3530c75ef2746ade03f605d/research/condensed-qft/EXT-015/MIXED_COLLISION_TRANSVERSALITY_UC156.md)

## What does the older description pass on?

The older support-based description sends an operator to the field by applying it to one fixed test. The output is a smooth function. At weight zero the field sees only its integral, as a real multiple of the vacuum unit. At every positive weight it sees exactly two real numbers, the integral and the first moment of the output. The other slots carry the fixed test. Every pair of these numbers can occur. This calculation uses real-valued tests at a single parameter value.

At weight two, the map supplies two directions among the three built from separate slots with real coefficients. It cannot supply a genuine pair-collision coordinate, such as the one that measures a second derivative across the collision. It also misses the quantum scalar direction at that weight. These losses concern how the older description maps into the theory. The collision model itself keeps the coordinates.

A larger connected interval admits new outputs on the older side at every weight. The observable model on a connected interval has the same moment coordinates after enlargement. This proves that the mismatch persists beyond the vacuum, even in ordinary set theory. [Exact observable image](https://github.com/grandchallenge/MATH-PROGRAMME/blob/9cdb45a11b601025c1f289a5ce870e1a43777067/research/condensed-qft/EXT-015/OLDER_SUPPORT_OBSERVABLE_IMAGE_UC144.md)

## Can a stationary singularity still compose?

It can when the density has a controlled power-law shape. The new proof covers independent compact power-law densities, with logarithms and finite distributional derivatives. The rule can handle several of these densities at once, even when the centers stay still and collide. Its integrability check resolves both the original density singularities and the new regulator collisions.

Take a density proportional to distance from a fixed center. One slope contraction has zero finite coefficient. A second contraction, using the whole retained record, has finite value $1/(2\pi)$ per fixed matching. A separate calculation with two hidden cusp densities gives zero after three contractions and a nonzero finite value after four.

These examples fail the projection test for a guarantee over arbitrary coefficients. Their known power-law behavior supplies the additional control needed. [Stationary power-law composition](https://github.com/grandchallenge/MATH-PROGRAMME/blob/8c43d6eb7f5c0ff58730550f9c65002a28c3334f/research/condensed-qft/EXT-015/STATIONARY_POWER_COLLISION_COMPOSITION_UC159.md)

### Can a moving distribution interact with a fixed cusp?

Yes. An arbitrary compact distribution can travel in the motion variable while a power-law cusp stays fixed. The test still includes the cusp’s singularity walls. The motion and integration variables need enough freedom to leave the arbitrary distribution variables unconstrained. The cusp’s known power-law weights then handle the stationary part of the collision.

In the coupled example, the two-contraction channel has zero finite coefficient. The next contraction gives back the entire moving distribution with coefficient −1/(2π) per fixed matching. This is one calculation involving both kinds of source, with legal groupings agreeing and the same rule for negligible regulator errors. [Controlled and arbitrary collision composition](https://github.com/grandchallenge/MATH-PROGRAMME/blob/90483b588003d8157fe70515ea247ab4f531be9e/research/condensed-qft/EXT-015/CONTROLLED_AND_ARBITRARY_COLLISION_COMPOSITION_UC162.md)

### What if the singularities share variables?

Three lines can meet in two hidden coordinates. The field still lives on a line. The hidden coordinates label where the sources place their field slots. To see whether an integral converges, compare how fast the region around an intersection shrinks with how fast **all** the singular factors there grow. Checking each line separately can miss a divergence at their meeting point.

The proof gives a rule for any finite arrangement of fixed affine lines or hyperplanes in the hidden variables. For the examples that pass, the whole collision record still composes under the same rule for negligible errors. In one worked calculation the finite answer is zero after two contractions. A third contraction gives a nonzero number. Add a moving distribution and an extra contraction, and the final answer is a nonzero multiple of that distribution. [Correlated power-law composition](https://github.com/grandchallenge/MATH-PROGRAMME/blob/accde1e6660702f1014d70a52f653feb6f7e7bb5/research/condensed-qft/EXT-015/CORRELATED_POWER_COLLISION_COMPOSITION_UC165.md)

### What if the centers approach at different speeds?

The earlier tests used positions that depend linearly on the source coordinates. The new proof allows fixed real-analytic position maps. It puts all the possible collisions in a finite calculation into a common set of coordinates and keeps each edge’s contribution there. The ordinary part of the Wick propagator survives this construction too.

In one calculation the field slots sit at zero and at positions given by a square and a cube. The two sources concentrate at different rates, and the last pair meets along a cusp in the hidden coordinates. The first two contractions have zero finite coefficient together. The third gives a nonzero answer from the retained record. This theorem covers the controlled hidden densities described above. A smooth approach that is flat to every order can require a different type of expansion. [Analytic collision composition](https://github.com/grandchallenge/MATH-PROGRAMME/blob/6fcd9186490aa08a10abe7868f8d91d29df40652/research/condensed-qft/EXT-015/ANALYTIC_COLLISION_QUANTUM_COMPOSITION_UC168.md)

[![The curve where the square of v equals the cube of w forms a cusp. Two bars show that the square-root scale in v is narrower than the cube-root scale in w.](../assets/reach/quadratic-cubic-cusp.png)](../assets/reach/quadratic-cubic-cusp.png)

*The square and cube bring the last two positions together along the cusp. The two widths show how the hidden coordinates concentrate at different rates.*

### Can the collision pattern itself change?

It can. Think of four lines in the hidden source coordinates. Three point in fixed directions while the fourth turns as the hidden variable changes. In this example it stays separated from the lines where the original density is singular. The proof resolves the configuration as a family, so the Gaussian calculation is smooth enough in that variable to pair it with an arbitrary compact distribution. In the worked example, the last contraction carries that distribution into the remaining field slot, multiplied by a smooth positive factor.

[![Three collision directions stay fixed between two panels. A fourth line turns, with its earlier direction marked by a dashed line in the second panel.](../assets/reach/turning-collision-lines.png)](../assets/reach/turning-collision-lines.png)

*The turning line stays separated from the fixed directions in this example. The dashed line marks its earlier position.*

The condition concerns how the full collision changes. In a second example, two crossing branches each project onto the hidden variable, and even the linearized equations allow it to vary. A bounded density still makes the answer oscillate as the regulator shrinks. This gives a concrete boundary for the power and logarithm subtraction rule. [Relative nonlinear collision composition](https://github.com/grandchallenge/MATH-PROGRAMME/blob/2c9d47d200586cc08e51fa0b8b69d960b86ed837/research/condensed-qft/EXT-015/RELATIVE_NONLINEAR_COLLISION_COMPOSITION_UC171.md)

### When can we check this in more hidden dimensions?

Count the independent collision equations in each group of edges, including the equations for the original density’s singularities. As the hidden distribution variable changes, the group must keep both its number of independent equations and whether those equations can be satisfied together. For positions that are affine in the ordinary source coordinates, this gives a construction in any finite number of those coordinates.

In the three-coordinate example, the first three contractions force the entire source near the collision. After four contractions the finite answer is zero. A fifth carries a nonzero multiple of the arbitrary hidden distribution into the remaining field slot. [Relative affine arrangements](https://github.com/grandchallenge/MATH-PROGRAMME/blob/dd6d3f226ca98d019f1b2fc53855a08cb7df4645/research/condensed-qft/EXT-015/RELATIVE_AFFINE_ARRANGEMENTS_UC174.md)

[![A term proportional to the regulator width remains in the record after four contractions. A factor proportional to the reciprocal width from the fifth contraction cancels that scale.](../assets/reach/retained-record.png)](../assets/reach/retained-record.png)

*The diagram shows the scale factors. In the worked calculation, the finite result is a nonzero multiple of the hidden distribution.*

### Can the finite answer detect curvature?

Two collision curves can have the same tangent at the meeting point. In the worked calculation below, the fourth contraction gives zero for the straight edge and a nonzero multiple of the hidden distribution for the curved edge. The calculation uses the retained record of how the sources approach the collision.

[![A straight line and a curved line touch with the same tangent. The straight edge has zero finite coefficient and the curved edge has a nonzero coefficient.](../assets/reach/curvature-tangent.png)](../assets/reach/curvature-tangent.png)

*The dashed line and the solid curve have the same tangent at the marked point. Their finite answers differ after the fourth contraction.*

The proof covers clean families of curved collision surfaces and edges that vanish along several smooth branches. In a second example, one branch vanishes to second order. The first contraction has zero finite coefficient, and the second gives a nonzero result. The estimates hold uniformly before pairing with the arbitrary hidden distribution, so the same rule for negligible regulator errors applies. [Curved and factored collisions](https://github.com/grandchallenge/MATH-PROGRAMME/blob/2c2bb0320fc6cbedad369798857537806c670810/research/condensed-qft/EXT-015/RELATIVE_CURVED_COLLISION_COMPOSITION_UC177.md)


### Can two zero answers give a nonzero result?

As the regulator shrinks, a controlled singular density can make the answer oscillate at a fixed rate in the logarithm of the regulator width. The answer keeps swinging above and below zero. Its average over a long stretch of that logarithmic scale still defines a finite coefficient.

[![A single oscillation is centered on zero. Multiplying two copies at the same regulator width gives a nonnegative oscillation with a positive mean, marked by a dashed line.](../assets/reach/oscillation-product.png)](../assets/reach/oscillation-product.png)

*Traveling to the right means shrinking the regulator. Each of two separated regions contributes the wave on the left. Combining their records at the same width produces the wave on the right.*

If you read off zero in each region first, you lose the positive contribution. The Gaussian/Wick rules keep the waves until the calculation is combined. This proof covers fixed logarithmic frequencies. An explicit slower oscillation lies outside the class. [Oscillating collision records](https://github.com/grandchallenge/MATH-PROGRAMME/blob/bb899a6598ad24dce13ae8b5a5a1fa8f037a53db/research/condensed-qft/EXT-015/OSCILLATORY_COLLISION_RECORDS_UC180.md)



### What if oscillation rates crowd together?

A source can contain a whole range of oscillation rates. In a worked example, the regulated answer tends to zero for a single collision line. Change the geometry to two lines that cross, and the same source produces a slow divergence. The contributions from different distances to the crossing accumulate even though each becomes small.

[![On the left, one collision line is vertical and the signal tends to zero. On the right, two diagonal collision lines cross and the signal grows slowly.](../assets/reach/spectral-crossing.png)](../assets/reach/spectral-crossing.png)

*The axes label the hidden source coordinates. The dots mark different distances from the meeting point that contribute in the crossing calculation.*

The calculation keeps the full range of rates in one record. The proof covers this crossing, a single straight collision, and products of their scalar records when the regions are separated. A rule for reading a finite answer from every such record remains open. [The continuous range of rates](https://github.com/grandchallenge/MATH-PROGRAMME/blob/cb4cce720e5c02d51818c938024bc76194103ba8/research/condensed-qft/EXT-015/COMPACT_SPECTRAL_COLLISION_RECORDS_UC183.md)



### What happens when three collision planes meet?

Two field positions can come together whenever any one of three hidden coordinates is zero. Those three collision planes meet at a common point. The construction integrates over their scales together, keeping the oscillations even when several rates coincide.

[![Three coordinate planes meet at the origin. The graph compares the leading growth after two contractions with linear growth on the logarithmic regulator scale.](../assets/reach/three-collision-planes.png)](../assets/reach/three-collision-planes.png)

*Each plane makes the same edge length zero. The curve on the right shows the leading growth for the source with a range of oscillation rates. Moving right means making the regulator narrower.*

In the example, two contractions produce a new kind of slow divergence. The proof covers the stated clean families of simultaneous collisions, and preserves the rule for negligible errors when their records are combined. Reading a single finite number while the oscillation rates vary is a separate question. [Simultaneous collision records](https://github.com/grandchallenge/MATH-PROGRAMME/blob/9ed8c83b27cb730fe1a78b7387e5c6194140c927/research/condensed-qft/EXT-015/SIMULTANEOUS_SPECTRAL_COLLISION_COMPOSITION_UC186.md)



### Can the finite answer change abruptly?

Let the rate of oscillation vary smoothly through zero. In the Gaussian edge calculation, every fixed nonzero rate has finite answer zero. At exactly zero the answer is one. The jump comes from the rule that extracts a number after the regulator shrinks.

[![The finite answer is zero at every nonzero rate and one at zero. A second panel shows a smooth wave when the rate is measured relative to the shrinking scale.](../assets/reach/variable-spectral-resonance.png)](../assets/reach/variable-spectral-resonance.png)

*On the right, we zoom in on rates that approach zero as the regulator shrinks. The retained record gives a smooth wave across that smaller range.*

The proof constructs boundary records at each chosen order and shows how they multiply. A contribution invisible in the leading record can still produce a finite answer after multiplication, so the calculation continues to use the whole record. [Boundary records and the finite-answer jump](https://github.com/grandchallenge/MATH-PROGRAMME/blob/45f0e6d812edc39d413a4b876ea1c9d9829d3ec5/research/condensed-qft/EXT-015/FILTERED_SPECTRAL_BOUNDARY_UC189.md)



### Can a bounded record defeat an average?

A regulated value can stay between zero and one while changing very slowly. Given a proposed sequence of averaging windows, the Gaussian edge can produce a record that spends almost all of selected windows near zero and almost all of other windows near one. The averages then fail to settle.

[![A bounded curve stays near zero in the first highlighted window, near one in the second, and near zero in the third.](../assets/reach/slow-averaging-windows.png)](../assets/reach/slow-averaging-windows.png)

*The shaded regions mark selected averaging windows. The construction chooses the stretches near zero and one to suit the proposed windows.*

This example uses one fixed bound on the frequency support and one fixed derivative order. The slowly varying records compose across separated regions. Their boundedness alone cannot supply a finite number by a fixed averaging rule. [Slow records and averaging](https://github.com/grandchallenge/MATH-PROGRAMME/blob/296b6d3a25bca7a914f97641a1c92b365955307c/research/condensed-qft/EXT-015/SLOW_COLLISION_RECORDS_AND_AVERAGING_UC192.md)



### Can a second contraction recover a vanished signal?

Two contractions can use the same hidden source coordinate while resolving it at different scales. In the worked example, the leading result after the first contraction is zero in every joint test. The second contraction probes a finer scale and a nonzero profile survives.

[![The first contraction averages over a range of separations. The second probes a finer scale beyond that range.](../assets/reach/shared-contraction-scales.png)](../assets/reach/shared-contraction-scales.png)

*The diagram shows the scales that contribute to the leading answer at each step. The full record keeps the smaller separations available for the second contraction.*

The proof gives a canonical way to average faster oscillations while retaining slower variation on a specified class. It also shows why the first leading answer alone cannot determine the result of the second operation. [Shared collision scales](https://github.com/grandchallenge/MATH-PROGRAMME/blob/52a2015de78a9b91d52caf7228475d13d449f9c2/research/condensed-qft/EXT-015/MIXED_SPECTRAL_READOUT_AND_SHARED_CONTRACTIONS_UC195.md)



### What if the second collision closes more gently?

Change the second edge so its separation vanishes to a higher power of the same hidden coordinate. A transverse edge samples the smallest separations in this example. A quadratic tangency samples a larger scale. Higher tangencies collect contributions from a range, plus terms at both ends.

[![The transverse edge and quadratic tangency each probe one scale. A higher tangency probes a range and both endpoints.](../assets/reach/tangency-scale-tests.png)](../assets/reach/tangency-scale-tests.png)

*The dots mark contributions at single scales. The band marks the range that also contributes for higher tangencies.*

For this fixed source geometry, one calibrated transverse measurement recovers the whole range of oscillation rates in the source record. That information predicts the later tangency tests. In a derivative example the contribution from the range vanishes, and a term at an endpoint survives. [The transverse measurement and tangency tests](https://github.com/grandchallenge/MATH-PROGRAMME/blob/6f47d610b13325aafb9300a9d8c1369f27a50a88/research/condensed-qft/EXT-015/TRANSVERSE_SPECTRAL_RECOVERY_UC198.md)



### What if the source changes as the slots approach?

The source can vary across the collision as well as oscillate with the regulator. Calibrated tests of the transverse contraction recover all its derivatives at the meeting point. The tests act on the retained field slots and account for the derivatives carried by those slots.

[![Three pairs of curves illustrate differences in value, slope and curvature at the collision point.](../assets/reach/source-derivatives-at-collision.png)](../assets/reach/source-derivatives-at-collision.png)

*Equal values can hide different slopes. Equal values and slopes can hide different bends. The calculation keeps the corresponding data at every derivative order.*

For the tested two-edge histories, sources with matching derivatives give differences that vanish faster than every power of the regulator. The first contraction alone can still see a source along a branch away from the meeting point. [Variable sources at the crossing](https://github.com/grandchallenge/MATH-PROGRAMME/blob/b30463a76fc28e66d31bd4ed595487be40ac97f7/research/condensed-qft/EXT-015/VARIABLE_SPECTRAL_JET_QUOTIENT_UC201.md)


### What does the first contraction keep?

There are two ways for the first pair of field positions to meet in this example. Each draws a line in the diagram. A source concentrated on just one line can change the first contraction, even when it is zero along the other line and near their meeting point.

[![Two collision lines meet at a point. A dot on one line marks a source that affects that branch alone.](../assets/reach/collision-branches.png)](../assets/reach/collision-branches.png)

*The axes show the parameter and the separation of the still-retained pair. The colored lines mark where the first pair meets. At their crossing, the remaining pair meets as well.*

For the specified Gaussian contraction, the full sequence of derivatives across each line, together with their controlled behavior at the crossing, determines the whole first record. The approach along either line determines the data at the crossing. Ordinary agreement at fixed distances away can still miss those data. [Proof for the first retained record](https://github.com/grandchallenge/MATH-PROGRAMME/blob/6c71c693691b6b5fd0f02fab73eaeef9be13eb5c/research/condensed-qft/EXT-015/BRANCH_AND_ORIGIN_RECORD_GLUING_UC204.md)

### What if several Wick factors share these separations?

In this example each Wick factor uses one of two separations. Some factors stay nonzero away from a collision. Others concentrate there as the regulator shrinks. The kind of information the calculation keeps depends on which separations have a concentrating factor.

[![Four diagrams show the whole source, two crossing lines, one wall and the meeting point.](../assets/reach/mixed-wick-regions.png)](../assets/reach/mixed-wick-regions.png)

*Each panel shows where the source information is needed. Along a line or at a point, the calculation keeps derivatives describing how the source approaches it.*

Any finite sequence of the prescribed factors can use the same retained pair. If two records differ by an error that vanishes faster than every power of the regulator, adding another factor preserves that agreement. This includes errors that become negligible through cancellation between terms. The same rule carries through the final contraction of the retained pair. [Proof for the mixed Wick sequences](https://github.com/grandchallenge/MATH-PROGRAMME/blob/c729aadf4169ed7e09e7fc72e817df5022d6fef6/research/condensed-qft/EXT-015/MIXED_WICK_WORDS_WITH_RETAINED_PAIR_UC207.md)

### Can two singular records be multiplied?

Yes for the tested shared coordinate when the combined singularity is mild enough to integrate. The proof allows both records to carry singular source information. Changing either record by a negligible error leaves the product unchanged at the same level of accuracy. This holds for moving singularities that stay apart.

[![Two paths meet as the parameter varies. The tested product forms a cusp at the meeting point.](../assets/reach/moving-source-cusp.png)](../assets/reach/moving-source-cusp.png)

*In the example each singularity moves smoothly on its own. Their product remains integrable at the meeting point. The graph on the right sketches the sharp point in the product after testing.*

When two moving singularities meet, integrability can survive while smooth dependence on the motion fails. The cusp cannot be removed by a correction that vanishes faster than every regulator power and leaves the original derivative bounds intact. That makes the behavior of the motion itself part of the collision problem. [Proof of the product rule and the moving example](https://github.com/grandchallenge/MATH-PROGRAMME/blob/7bc4193179db39d90042873b661e8d8ad9898131/research/condensed-qft/EXT-015/PRODUCTS_OF_SINGULAR_RETAINED_DENSITIES_UC210.md)

### Can the next contraction use a record with a cusp?

For the case where the moving singularities close at one common rate, there is a way to keep the cusp and still do the next Wick contraction. The calculation tracks how the motion and the retained separation shrink together. It has a well-defined value at the meeting point.

[![Two collision lines remain aligned as the motion and separation shrink together toward their meeting point.](../assets/reach/following-the-merger.png)](../assets/reach/following-the-merger.png)

*The nested squares show two scales of the same collision. The arrow follows a single approach as both coordinates shrink.*

This change in what we measure leaves the original rule for negligible errors intact on the smooth cases it already covered. The Gaussian test can also detect how the motion compares with the regulator. The ordinary derivative at the cusp remains undefined. [Proof for the common-rate merger](https://github.com/grandchallenge/MATH-PROGRAMME/blob/9ead5f6f16901566c3779dfad33fc3bc4084248f/research/condensed-qft/EXT-015/CONORMAL_RETAINED_MOVING_MERGER_UC213.md)

### What if the singularities approach at different rates?

Take three singular positions that meet at the same point. One is fixed. Another approaches with the motion parameter. The third approaches with its square, so it gets much closer to the fixed point. A regulator tuned to one gap sees a different pattern from a regulator tuned to the other.

[![Two regulator windows show the fixed point and two moving points. In the narrower view the farther point lies outside the window.](../assets/reach/different-wall-rates.png)](../assets/reach/different-wall-rates.png)

*In the wider view the close pair begins to look like one point. In the narrower view it is resolved, and the farther point lies outside the view.*

The proof uses a coordinate for each gap. All the pieces agree on the value at the merger, so the calculation can keep the different approach rates while still multiplying records and taking the final Wick contraction. This result covers finitely many analytic motions in one parameter and one retained separation, with integrable products at each group of meeting points. [Proof and the two Gaussian scales](https://github.com/grandchallenge/MATH-PROGRAMME/blob/a8b174d3aa627d6c7270db3fc6e57ad37ba5d186/research/condensed-qft/EXT-015/DIFFERENT_RATE_RETAINED_WALLS_UC216.md)

### What if there are two independent directions of motion?

In the example the singular positions are zero and the two motion parameters. The gray lines mark where a pair meets. Along one path two positions stay together. Along another they stay apart until all three meet.

[![The motion plane shows three pair-collision lines and two paths toward the triple meeting point.](../assets/reach/two-parameter-paths.png)](../assets/reach/two-parameter-paths.png)

*These axes describe the two motions. The field still lives on a line.*

The construction describes the gaps in charts that stay valid near all these meetings. The actual quantum calculation and the rule for negligible errors agree across the charts. Along the two paths, the same Gaussian test sees different profiles. The result covers finitely many analytic motions with one retained physical separation and integrable combined powers. [Proof and the two motion paths](https://github.com/grandchallenge/MATH-PROGRAMME/blob/26d8654b73e64ef259f9eddee0c2f93c4ab9b6a1/research/condensed-qft/EXT-015/RESOLVED_RETAINED_PARAMETER_FAMILIES_UC219.md)

### What should we keep before integrating a hidden coordinate?

Two sources can have the same total along a hidden coordinate and still respond differently to a Wick factor. In the diagram the probe overlaps one source much more than the other. Moving the probe tells us how the different locations contribute.

[![A broad Gaussian probe overlaps the first of two equal-area source curves more strongly than the second.](../assets/reach/hidden-gaussian-probe.png)](../assets/reach/hidden-gaussian-probe.png)

*The colored source curves have equal area. Integrating them immediately gives the same total.*

For the tested Wick factors, the full family of probe readings is enough to continue the calculation. It keeps the information these later operations can use, and the regularized source may still contain details the probes never detect. When a coordinate is no longer needed, it can be integrated out on that record. [Proof for the hidden-coordinate record](https://github.com/grandchallenge/MATH-PROGRAMME/blob/96864d527f2e380d6048b8b70bd7846dac97825d/research/condensed-qft/EXT-015/HIDDEN_GAUSSIAN_WICK_RECORD_UC222.md)

### What if the separation bends as the hidden coordinate moves?

The same Gaussian record suffices for the actual Wick factors when the hidden separation is any fixed smooth function. This includes a curved contact where the separation touches zero without crossing it.

[![One separation crosses zero and another curves back at zero. Both pass through the Gaussian's central band.](../assets/reach/hidden-wick-curved-contact.png)](../assets/reach/hidden-wick-curved-contact.png)

*The blue and green curves show the separation as the hidden coordinate varies. The tinted band marks the range where the Gaussian is concentrated.*

A more general test profile can detect fast oscillations that the same Gaussian observation loses. A Gaussian probe with a finer width keeps enough information for the stated rapidly decreasing profiles. That construction uses a different probe scale. [Proof and the two probe scales](https://github.com/grandchallenge/MATH-PROGRAMME/blob/38cec24f31d2cd626c6990318485be6258805ffc/research/condensed-qft/EXT-015/NONLINEAR_HIDDEN_WICK_OBSERVATION_UC225.md)

### Can whole observables compose when their supports overlap?

Yes on the record obtained by probing every physical field slot with a moving Gaussian. The construction joins the two inputs with independent source coordinates and applies the model's Wick contractions. Grouping several inputs in different ways gives the same result. The quantum differential obeys its usual identities on this record.

[![Two panels compare Gaussian coupling of nearby pairs with forcing two positions to coincide exactly.](../assets/reach/wick-coupling-and-sharing.png)](../assets/reach/wick-coupling-and-sharing.png)

*Each panel has one axis for each input position. The diagonal represents equal positions.*

The distinction matters. With the actual Wick coupling, an error that is negligible in one input stays negligible in the product. In an example that directly forces both inputs to have the same source coordinate, an error can turn into a surviving contribution. The common Gaussian record keeps information about the approach to a collision even when a fixed test of the limit loses it. [Proof and the shared-coordinate example](https://github.com/grandchallenge/MATH-PROGRAMME/blob/87693f4a3306c065b163668b32285947828207e4/research/condensed-qft/EXT-015/GAUSSIAN_TESTED_QUANTUM_ALGEBRA_UC228.md)

### Can local Gaussian-tested calculations be glued?

Yes. Use a cover in which every finite set of field positions lies together in some member. The local calculation then sees every tuple of positions, including tuples spread across disconnected parts of the region.

[![Two marked positions lie in disconnected intervals. A single cover member contains both of them.](../assets/reach/weiss-cover-tuple.png)](../assets/reach/weiss-cover-tuple.png)

*The two gold marks form one tuple. The green cover member contains both.*

Smooth cutoffs break each compact source into pieces that fit inside the cover. The overlaps keep track of how to recombine the pieces. This gives the same quantum record across all formal weights. The empty region still has the scalar vacuum, which enters the gluing calculation. [Proof for the completed gluing comparison](https://github.com/grandchallenge/MATH-PROGRAMME/blob/2898eb421d47a2156dde444439f7c4024af615f2/research/condensed-qft/EXT-015/COMPLETED_WEISS_GAUSSIAN_TESTED_UC231.md)

### Can finer probes recover the original rule for negligible errors?

Yes. A single moving Gaussian can miss rapid changes in the source. Taking auxiliary probes at progressively narrower widths detects exactly the distinctions made by the original weak error rule. The Wick factors keep their original regulator.

[![Two Gaussian probes of different widths test the same rapidly oscillating source.](../assets/reach/gaussian-widths.png)](../assets/reach/gaussian-widths.png)

*The broad probe averages many oscillations. Finer probes resolve more of their variation.*

The readings must satisfy a shared bound to come from one source. There is an example where every reading agrees with the next at the scales they share, yet the growth needed across all the readings is too large for any one controlled source. The theorem shows how to assemble a genuine source when the common bounds hold. [Proof and the growing-mode control](https://github.com/grandchallenge/MATH-PROGRAMME/blob/847dbd90f83b706b0f0241527f2ed28632f9e4bb/research/condensed-qft/EXT-015/BOUNDED_GAUSSIAN_OBSERVATION_TOWER_UC234.md)

### Can a Gaussian probe change the quantum answer?

A probe can erase a difference between raw source records. On these compact sources, every difference it erases can be produced by applying the quantum differential to another source. Quantum cohomology already treats such differences as equivalent, so the answer is independent of the probe width.

[![Three point contributions with weights plus one, minus two and plus one give a triangular curve after integrating twice. Both ends of the curve are zero.](../assets/reach/compact-primitive.png)](../assets/reach/compact-primitive.png)

*The three contributions have zero total mass and zero first moment. The curve's slope jumps by the same three amounts.*

Integrating twice in one physical coordinate can leave a constant or a slope outside the source. The two moment tests detect those tails. When both tests vanish in each interval, the integrated source stays compact. That construction works in every field slot and passes through the Wick map. [Proof of the quantum comparison](https://github.com/grandchallenge/MATH-PROGRAMME/blob/255f92ea1febf1e2b96969a326efae5067c98c45/research/condensed-qft/EXT-015/GAUSSIAN_TESTED_QUANTUM_COHOMOLOGY_UC237.md)

### Can calculations on overlapping regions be combined?

Yes, for the compact Gaussian/Wick model on the line. Combine the algebras of the two regions over the algebra of their intersection. This identifies the two copies of what can be calculated on the overlap and recovers the algebra of the union, at every weight.

[![Two blue intervals both overlap one green interval. The incidence graph is a path through the green interval.](../assets/reach/two-open-excision.png)](../assets/reach/two-open-excision.png)

*The blue intervals belong to one region. The green interval belongs to the other. Each gold connection represents one overlap.*

The proof uses the two affine moments per interval. On the line the pattern of overlaps has no cycles, so matching the moments across the overlap gives the moments of the union. The calculation includes the higher consistency check needed for a derived tensor product. For an empty intersection the shared algebra is the vacuum. [Proof of the two-region product](https://github.com/grandchallenge/MATH-PROGRAMME/blob/eeff7652b485849585ec55456ade3e0c49d60fe5/research/condensed-qft/EXT-015/MULTIPLICATIVE_EXCISION_GAUSSIAN_WICK_UC240.md)

### Can the larger calculation still tell which slots collided?

The records can distinguish a collision from independent slots at every probe width. There is nevertheless a pair of records with the same affine moments that become equivalent under the quantum differential on the larger source class. The earlier controlled class keeps their difference as a separate collision class.

[![One plot shows support on the diagonal where the two field positions agree. The other shows a square of possible independent positions.](../assets/reach/collision-classes-and-moments.png)](../assets/reach/collision-classes-and-moments.png)

*This is a diagram of the supports. Both axes give physical positions.*

The comparison accounts for the difference at every weight on one interval. At weight two the earlier graph has three additional classes coming from the pair collision. To keep those classes in a tested model, the next question is whether we can read the actual collision part separately and still apply the Wick rules. [Proof of the collision-class comparison](https://github.com/grandchallenge/MATH-PROGRAMME/blob/40ef3bc8490e496e049ec7d0337e8a97864684bd/research/condensed-qft/EXT-015/OLDER_COLLISION_CLASSES_AMBIENT_COMPARISON_UC243.md)

### Can we read the fine detail of a known collision separately?

Yes. When the source belongs to a specified collision, its finitely many derivatives across the collision produce distinct Gaussian profiles. Tests across the collision can isolate each profile. What remains is an ordinary Gaussian reading along the collision line.

[![A test crosses a known collision line. Three distinct profiles show a Gaussian and its first two derivatives.](../assets/reach/collision-normal-tests.png)](../assets/reach/collision-normal-tests.png)

*The profiles illustrate how the first three contributions can be read separately. The proof works for any fixed finite number of derivatives.*

The extraction preserves the original rule for errors at this probe width. The need to specify the collision is real. A sufficiently thin smooth layer can represent the same ambient class as an exact collision. [Proof of the extraction and the thin-layer example](https://github.com/grandchallenge/MATH-PROGRAMME/blob/62684201e635f46eeb2720d4e491f496ed194fe7/research/condensed-qft/EXT-015/FINITE_NORMAL_JET_GAUSSIAN_OBSERVATION_UC246.md)

### Do the three pair-collision classes survive the quantum rules?

Yes, in the separately observed two-slot diagonal sector. Three moments along the collision line distinguish its classes. At every auxiliary probe width all three survive, and the direct Wick contraction still lands in the same scalar vacuum.

[![Three graphs show the constant, linear and quadratic tests used along a pair collision.](../assets/reach/pair-collision-moments.png)](../assets/reach/pair-collision-moments.png)

*These tests measure the total, first moment and second moment along the collision line.*

The calculation uses the actual Gaussian and propagator from the free field. It checks the source with one true pair and the vacuum it contracts into. [Proof for the three pair-collision classes](https://github.com/grandchallenge/MATH-PROGRAMME/blob/1dc43ba40fae9afedcf67d12ae438759149c229d/research/condensed-qft/EXT-015/PAIR_DIAGONAL_QUANTUM_GAUSSIAN_CLASSES_UC249.md)

### What happens when a contraction crosses two collisions?

Start with two genuine pairs of slots. A Wick contraction that uses one slot from each pair leaves two independent slots. A contraction inside one pair leaves the other pair intact. The distinction persists even when the remaining slots lie close to each other.

[![A four-slot diagram compares a contraction across two collision pairs with a contraction inside the first pair.](../assets/reach/crossing-wick-contraction.png)](../assets/reach/crossing-wick-contraction.png)

*Gold marks the two slots the contraction removes. The colored connections show which surviving slots still belong to a true pair.*

The proof works for every finite collision partition. The operation restricts the actual partition to its surviving slots and respects the rule for negligible Gaussian errors on that output. Thus the separate collision records retain the quantum differential and the Wick product for separated regions. [Proof of the crossing and general deletion rule](https://github.com/grandchallenge/MATH-PROGRAMME/blob/22caa284d3bf4e3e66c99980b3b04e596d407f41/research/condensed-qft/EXT-015/PARTITIONWISE_GAUSSIAN_WICK_CONTRACTION_UC252.md)

### Does separate testing keep every collision class?

Yes, on a connected interval with controlled smooth parameter families. Test each genuine collision grouping separately. The resulting quantum calculation keeps all the old moment classes.

[![Five drawings show the possible groupings of four slots. Their moment counts are five, eight, six, nine and five.](../assets/reach/four-slot-collision-moments.png)](../assets/reach/four-slot-collision-moments.png)

*Four field slots give 33 independent moment classes over the retained scalar. The five groupings shown here supply all of them.*

The proof integrates along each group's center. It checks that this integration cannot create a new collision between two distinct centers. The check lets us use those integrals directly on the observed source. [Proof of the all-weight collision comparison](https://github.com/grandchallenge/MATH-PROGRAMME/blob/48f06b5c971200106961481e741585fbbac80791/research/condensed-qft/EXT-015/PARTITIONWISE_GAUSSIAN_MOMENT_COMPARISON_UC255.md)

### Can we compose overlapping calculations and keep all the collision classes?

Yes. There is a concrete class of quantum records closed under the Wick product even when their physical supports overlap. Every collision class of the larger controlled model has a representative in it. The center of each true collision can vary independently of the centers in the other input.

[![Two compact center profiles overlap on a physical line. Their possible pairs of center positions form a two-dimensional region with a marked coincidence line.](../assets/reach/overlap-independent-collision-centers.png)](../assets/reach/overlap-independent-collision-centers.png)

*The coincidence line marks equal positions. The two independent center coordinates remain available to the Wick calculation.*

The model uses smooth compact profiles on the centers and keeps the singularity in the derivatives across each collision. It computes all the original collision classes. The older, stricter demand for a product acting on every raw moving-source representative is obstructed. [Proof for the overlap-closed model](https://github.com/grandchallenge/MATH-PROGRAMME/blob/d3310beddbfc4d1eb84f229d9597e12be5ea3c2e/research/condensed-qft/EXT-015/OVERLAP_COHOMOLOGY_SMOOTH_CENTER_CORE_UC258.md)

### Can an ordinary cover assemble the collision-preserving algebra?

Yes. Take the quantum calculations available on each local region and identify what they share on overlaps. The derived algebra of the cover recovers the algebra of the whole line region, with every collision class intact.

[![Two overlapping cover members each see one collision pair. The combined algebra retains both pairs.](../assets/reach/ordinary-cover-multiplicative-gluing.png)](../assets/reach/ordinary-cover-multiplicative-gluing.png)

*Neither cover member contains both pairs. The combined algebra forms their product from one pair in each member.*

This is a calculation with products. The separate linear Weiss proof uses a cover that puts every finite tuple of field positions in one member. The proof of the algebra calculation uses the simple pattern of intersecting intervals on the line. [Proof of multiplicative gluing](https://github.com/grandchallenge/MATH-PROGRAMME/blob/a75b1ee87fc988efa880bb925d821f9c80a95b9a/research/condensed-qft/EXT-015/COLLISION_MOMENT_MULTIPLICATIVE_DESCENT_UC261.md)

### Can a narrower probe expose a failed lift?

Hold one point source at zero and slide a second past it. Each input is allowed. Their product at a single setting also makes sense. The harder question is whether one allowed formula can describe the whole motion while respecting the rule for negligible errors.

[![A narrow test window centred at zero separation sees the two sources when they coincide. At a nearby setting the point representing their separation lies outside the same window.](../assets/reach/moving-point-collision.png)](../assets/reach/moving-point-collision.png)

*The window is chosen after the proposed formula gives its bounds. It distinguishes the exact collision from an arbitrarily close separation.*

Every proposed formula has a bound on how fast its collision term can change. We can move the second source too little for that term to change appreciably, then use a test narrow enough to tell the two settings apart. The whole product changes by one unit under that test. A sufficiently fine Gaussian probe detects the discrepancy for each proposed formula. How fine it needs to be can depend on the formula. [Proof with shrinking probes](https://github.com/grandchallenge/MATH-PROGRAMME/blob/ab5b3a672ee66239fe9194abd6889e6419ad8943/research/condensed-qft/EXT-015/OVERLAPPING_DELTA_PATH_SOURCE_OBSTRUCTION_UC276.md)

### What if the Gaussian width is chosen in advance?

Choose any of the Gaussian test widths used in this model, including the original width. The moving point product still has no formula in the original source class that works through the collision. The proof allows a different proposed formula for every width.

[![Two separated groups of vertices each include a retained point and nearby hidden points. Translating a group moves all of its points together and leaves its internal distances unchanged.](../assets/reach/gaussian-probe-cluster-translations.png)](../assets/reach/gaussian-probe-cluster-translations.png)

*Moving a group as a unit keeps its internal separations fixed. The calculation can use this even when a proposed formula includes hidden vertices.*

At a small nonzero separation, collect the nearby vertices into groups. Moving one group together leaves its internal collisions undisturbed. That gives enough control to build a test that stays within the chosen Gaussian resolution. It still sees the moving point product and exposes the mismatch with the proposed formula. The broader Gaussian-tested model does represent the product. This result locates the gap between that model and the original collision-preserving source rules. [Proof for a prescribed Gaussian width](https://github.com/grandchallenge/MATH-PROGRAMME/blob/e49fb9acae97cd12f29889d3e472b46df2149a25/research/condensed-qft/EXT-015/PRESCRIBED_GAUSSIAN_WIDTH_POINT_PRODUCT_UC279.md)

### What remains after the two points are contracted?

After contracting the two points, no field slots remain. The answer is a scalar function of their separation and of the regulator. One rule leaves a Gaussian peak. The other leaves a rounded corner that sharpens to an absolute-value cusp as the regulator goes away.

[![The Gaussian peak narrows as the regulator shrinks, and the regularized Wick curve approaches a V-shaped cusp.](../assets/reach/moving-point-wick-scalars.png)](../assets/reach/moving-point-wick-scalars.png)

*The Gaussian height is normalized here to show its shrinking width. The Wick curve is shown without that normalization.*

The old scalar family cannot reproduce either transition through the crossing. We enlarged it to keep the profiles and proved that finite lists of analytic moving points now compose, even on overlapping regions. Further contractions obey the quantum rules and preserve the same negligible-error test. When several pairs move at different rates, the scalar records keep the corresponding joint limits. [Proof of the moving-point construction](https://github.com/grandchallenge/MATH-PROGRAMME/blob/aaeb2d461bfedbb368ec5a95c1e52c19f408d277/research/condensed-qft/EXT-015/MOVING_POINT_WICK_VACUUM_AND_COMPOSITION_UC282.md)

### Can the original mixed sources compose in one enlarged model?

Yes. Keep each independent singular input on its own list of field slots, even when their positions overlap. Combine the lists before applying the regulated Wick rules. The enlarged model accepts every original mixed source, preserves its rule for negligible errors, and lets the resulting calculations glue locally.

[![A spread-out input and a point-supported input overlap on the line. The joint calculation keeps their two coordinates, with a band indicating the Wick test near coincidence.](../assets/reach/factorized-whole-history-composition.png)](../assets/reach/factorized-whole-history-composition.png)

*The inputs remain independent until the actual contraction tests how close their positions are.*

The extension needs a larger scalar family even for stationary inputs. In the proof, a spread-out source places mass arbitrarily close to a fixed point. The contracted result changes more slowly with the regulator than the old power-and-log expansion can describe. The new class keeps the whole scalar. There is also a precise limit on the old collision labels. Two point sources at the same location give exactly the same distribution as one joined point history. A label rule that always calls their product separate would assign different answers to the same calculation. [Proof of the enlarged whole-history algebra](https://github.com/grandchallenge/MATH-PROGRAMME/blob/b2a0b11e02da83c9d2cf32e9cbad52e3df6c2ba8/research/condensed-qft/EXT-015/FACTORIZED_WHOLE_HISTORY_QUANTUM_ALGEBRA_UC285.md)

### Which old collision distinctions survive the enlarged calculus?

The enlarged calculus keeps the actual joined-point kernel. It also allows corrections that identify that kernel with a product of two smooth inputs having the same mass and first moment. The proof writes down a compact correction and verifies that the free-field differential gives exactly the difference.

[![A pair of points at the same position is compared with two smooth inputs of the same mass and center. The two calculations give the same class after the allowed boundary correction.](../assets/reach/collision-classes-affine-boundary.png)](../assets/reach/collision-classes-affine-boundary.png)

*The physical kernels still differ. The enlarged calculus makes their difference an exact correction.*

Across all the original weights, the surviving independent classes are precisely the polynomial combinations of the single-slot affine measurements. The old distinctions between a higher collision block and the matching product of single-slot measurements become exact corrections. This calculates what happens to the inherited classes. Determining every class of the enlarged calculus is a further comparison. [Proof of the inherited collision comparison](https://github.com/grandchallenge/MATH-PROGRAMME/blob/809c24029b572824a2819e6f0fb75f6860a020b7/research/condensed-qft/EXT-015/INHERITED_COLLISION_CLASS_IMAGE_UC288.md)

### How can the comparison recover collision information?

In one copy of the enlarged calculus, an old collision difference can be removed by an exact correction. Compare two copies over the old collision model and that difference becomes an independent relation. All three pair differences on an interval appear this way in the first derived overlap.

[![The first panel shows an old collision difference becoming an exact correction in one copy. The second shows two copies compared over the old model, where the difference appears as an independent relation.](../assets/reach/derived-overlap-collision-reconstruction.png)](../assets/reach/derived-overlap-collision-reconstruction.png)

*The comparison keeps track of a relation that disappears when each copy is considered by itself.*

Comparing more copies recovers more weights. Every fixed weight of the old collision algebra is recovered after finitely many steps, once the scalar families are matched. The full diagram recovers the whole old algebra. The map from the old model is part of these data. [Proof of collision reconstruction from enlarged overlaps](https://github.com/grandchallenge/MATH-PROGRAMME/blob/d7386e3b79e59469bdea63bfe92e7d65fe62d35e/research/condensed-qft/EXT-015/COLLISION_RECONSTRUCTION_FROM_ENLARGED_OVERLAPS_UC291.md)

### How do local quantum calculations fit together?

Two measurements of a source on an interval are enough to describe its class in the wider calculus. They are its total mass and its first moment, which weights the source by position. Subtract two fixed compact sources with matching measurements. The remainder has both measurements zero. Taking two antiderivatives then gives a correction that vanishes outside a compact interval.

[![On the left, a source at position x is combined with a compact displacement variable t. On the right, the output at x plus t gives the correction, which vanishes outside the marked interval.](../assets/reach/affine-green-source-composition.png)](../assets/reach/affine-green-source-composition.png)

*The added variable lets the calculus build the correction using sources it already knows how to combine.*

This gives a way to compose calculations over any two open regions using the quantum algebra of their overlap. The construction also covers separated regions, where the overlap contributes the common algebra of scalar quantities. The older collision data can still be recovered by comparing copies over the old model after matching the scalars. The next result shows why these two descriptions use the same scalar quantities. [Proof of the affine-source theorem](https://github.com/grandchallenge/MATH-PROGRAMME/blob/1b0f56386704e1d91cc7e964852066d8d95b0e64/research/condensed-qft/EXT-015/AFFINE_SOURCE_QUANTUM_ALGEBRA_AND_GLUE_UC294.md)


### Did the older calculus already have enough sources?

Yes, once the series allowed by the older calculus are included. A single affine calculation can tie several variables together. In the older description, an infinite series of products of one-variable waves represents those same ties. The series converges in the model’s completed spaces, where the kernels are tested against smooth functions.

[![Three panels show a broad diagonal band from a short wave sum, a narrower band from a longer sum, and the exact diagonal distribution in the completed series.](../assets/reach/completed-series-collision.png)](../assets/reach/completed-series-collision.png)

*The diagonal illustrates a collision shared by two slots. At completion, its pairing with every smooth test is exact.*

The two descriptions give the same regulated kernels before any small errors are discarded. They therefore give the same scalar quantities when all slots are contracted. The rule for fitting local calculations together applies directly to the earlier factorized model. The conclusion covers its specified source families. [Proof of the equivalence of completed sources](https://github.com/grandchallenge/MATH-PROGRAMME/blob/0de99dc96f3d738b30af4b7a007459d25a65d898/research/condensed-qft/EXT-015/COMPLETED_FACTORIZED_AFFINE_HISTORY_EQUIVALENCE_UC298.md)


### Does the completed model cover every earlier parameter family?

A single source stage puts a uniform limit on how fast a calculation can change when we vary the regulator by a fraction of its current size. At any fixed derivative order there is a bound. The same power of the regulator works at every order.

[![Two pulse shapes are drawn around the same regulator value r. The broad pulse has width on the order of r. The narrow one has width on the order of r squared.](../assets/reach/regulator-family-pulse.png)](../assets/reach/regulator-family-pulse.png)

*Repeated derivatives distinguish the two widths. A narrower pulse can cost another inverse power at each order.*

The earlier rules allow a family with pulses of width on the order of the regulator squared. At ever smaller regulator values its higher derivatives exceed the limit from any fixed source stage. The proof rules out recovery even if we change the representation and discard uniformly negligible errors. The result leaves the quantum composition rule in force on the completed source families. [Proof of the parameter-family obstruction](https://github.com/grandchallenge/MATH-PROGRAMME/blob/cde9557bb2ec640229a2e9dbda3f45b3f7e28a43/research/condensed-qft/EXT-015/REGULATOR_DERIVATIVE_FAMILY_OBSTRUCTION_UC301.md)


### Which earlier calculations can we reuse?

Suppose a calculation has been saved, but the steps that produced it have been lost. Can we tell from the saved result whether the next quantum operation can use it? A single final number gave us too little information at the start of this guide. Here we have more. We can see how the whole result changes as the smoothing width shrinks.

There are two things to vary. The smoothing width belongs to the calculation. The finest spatial detail we inspect is a separate choice. Think of a wave with 4,096 ripples per unit length. At a smoothing width of one eighth, a first inspection keeps waves with up to 8 ripples per unit length. A second goes up to 64, a third to 512. All three miss our wave. Halve the width. Which inspection now catches it?

| Width | Frequency limits |
| --- | --- |
| 1/4 | 4, then 16, then 64 |
| 1/8 | 8, then 64, then 512 |
| 1/16 | 16, then 256, then **4,096** |

The third inspection now catches it. In each row the three limits are the inverse width, its square and its cube. Continuing the pattern gives a test for every positive integer power.

At each resolution, ask how quickly the result changes when we vary the smoothing width by a fraction of itself. Then ask how quickly that rate changes, and continue. For a fixed number of derivatives in the outside parameters, we must be able to use one way of measuring the size of the result and **one power of the inverse width** to bound all those rates at all resolutions. The multiplying constants may differ. The narrow pulses above eventually break every proposed bound.

Take a coefficient that oscillates like the sine of the logarithm of the width. Halve the width and you advance a fixed distance along the wave. Its successive rates of change with respect to the logarithm cycle through sines and cosines with either sign. All stay between −1 and 1. **It passes, even though it never settles to a final number.**

The surprise is that passing this test is enough. The proof builds a new input for the quantum rules. As the width shrinks it retains more and more spatial detail, so that everything left out together counts as a single negligible error under the original rule. The next allowed operation gives the same answer whichever valid reconstruction we use.

This is a mathematical criterion for the completed model. Any finite list of resolutions can miss a failure. What if the test fails and we still need to use the result? [The construction and its limits](https://github.com/grandchallenge/MATH-PROGRAMME/blob/aae539b8ac615c936f62b2867e3aaf620e129166/research/condensed-qft/EXT-015/POLYNOMIAL_BAND_HISTORY_CRITERION_UC304.md)

### Can a signal disappear at every setting and still matter?

A colleague sends you a calculation with an entry crossed out. She has a good reason. She held the source setting fixed and averaged the field over a smaller and smaller window around the origin. Eventually the entry gave exactly zero. She tried a different setting. Zero again. She even proved it for **every** fixed setting.

But you need to change the setting as you narrow the window. Does her argument still work? In our example the field contribution has fine ripples near the origin. At each of a sequence of settings the ripples switch on for a very short range of widths. A Gaussian average gives most weight to the middle of the window. When its width matches the scale of the ripple, the positive part at the centre wins. The average is close to **0.607**.

<table class="reach-probe" style="width:100%;table-layout:fixed;text-align:center;font-size:0.88em;font-variant-numeric:tabular-nums;border-spacing:0.15em">
  <thead>
    <tr><th scope="col">Width</th><th scope="col">Setting A</th><th scope="col">Setting B</th><th scope="col">Setting C</th></tr>
  </thead>
  <tbody>
    <tr><th scope="row">First</th><td style="background:#126359;color:white"><strong>0.607</strong></td><td>0</td><td>0</td></tr>
    <tr><th scope="row">Finer</th><td>0</td><td style="background:#126359;color:white"><strong>0.607</strong></td><td>0</td></tr>
    <tr><th scope="row">Finer still</th><td>0</td><td>0</td><td style="background:#126359;color:white"><strong>0.607</strong></td></tr>
  </tbody>
</table>

Read **down one column**. Once the window is narrow enough, the signal stays off. Now **follow the diagonal**. The pattern continues to arbitrarily fine widths, with a new setting each time. The highlighted readings approach the same nonzero value. The table shows three late steps rounded to three decimals. The proof constructs the entire sequence.

The number comes from the field calculation. A cosine with value 1 at the origin, averaged against a Gaussian whose standard deviation equals the inverse angular frequency, gives $e^{-1/2}$. Cutting off the ripple far from the origin changes less and less as the window narrows. This is the same Gaussian that appeared when we rounded the corner at the start of the guide. It supplies the weight of an actual quantum contraction. The same number appears in the Wick calculation if the other input takes the second derivative at the origin.

This settles a practical choice about what to save. We can keep the existing rules at each fixed setting. To compose the earlier families we must enlarge the collection of **scalar answers that vary with the setting and the width together**. The construction checks that each setting and its rates of change are individually allowed. It keeps the whole family for the next operation, discarding an error only if it is negligible across nearby settings together.

The number is a contribution to a calculation in the model. In the full Wick product a second term cancels its effect when we pass to cohomology, where answers that differ by a quantum boundary count as equivalent. Taking the scalar term alone would miss that cancellation. [The point probe and the larger family model](https://github.com/grandchallenge/MATH-PROGRAMME/blob/8573965be0d5f9d7e253defbc26748871be7c108/research/condensed-qft/EXT-015/JOINT_SCALAR_EXTENSION_UC307.md)

### When can two regions share one answer?

You and a colleague are calculating the same contribution in the strip where your regions overlap. The contribution is linear in the field. You put one unit of weight at each of two positions, half a unit to either side of the origin. Your colleague puts both units at the origin. Should the combined calculation treat these as two different entries?

A curved test profile can tell the weights apart. The profile $x^2$, for example, gives $1/4 + 1/4 = 1/2$ for your weights and zero for your colleague’s. Yet both entries have total weight 2 and the same balance about the origin. Multiply each weight by its position and add. Both sums are zero.

[![Two intervals share the shaded strip. Inside it a tent rises from minus one half to a peak at zero and falls to plus one half. The slope changes are plus one, minus two and plus one.](../assets/reach/joint-overlap-primitive.png)](../assets/reach/joint-overlap-primitive.png)

*The two bars mark the regions. The tent lies in their overlap. Read its slope from left to right and compare the changes with the difference between the two entries.*

The slope starts at zero, rises to 1, drops to −1 and returns to zero. The changes are **+1, −2, +1**. Those are exactly your two units with your colleague’s double unit subtracted. The second derivative of the tent records those changes at the three corners. In this one-slot calculation the field equation counts such a second derivative as a boundary. So the entries give the **same quantum class**. The entire reason for identifying them fits inside the overlap.

Now multiply each entry by the moving signal from the previous example. The same tent, multiplied by the same signal, still explains their difference. But the total weight has become twice that signal. If you had replaced it by zero at every fixed setting, you would have lost a contribution before joining the regions.

The proof extends this calculation to every allowed number of slots. Each connected interval supplies two basic quantities, total weight and the position-weighted sum. Their products and sums describe the quantum classes, with coefficients that can vary jointly with the setting and the smoothing width. The local calculations combine over their shared regions, even if the line is split into infinitely many intervals.

There is a cost to using only that answer. It can forget whether several entries originally met at the same point. To recover the older collision information we keep the comparison with the earlier model. The proof shows that those comparisons also fit together across regions. [The gluing proof and the collision comparison](https://github.com/grandchallenge/MATH-PROGRAMME/blob/85e46d40c597e70e8c802bff67b28896a87cb943/research/condensed-qft/EXT-015/JOINT_SCALAR_BASE_CHANGE_AND_GLUING_UC310.md)

### Can we rebuild every intermediate entry?

The tent gave us an answer after we used the field equation. But suppose a colleague needs your entry **before** that step. Can you make it from the completed model just by supplying the new scalar coefficients? That would let us reuse the same building blocks throughout a calculation.

Try following the ripples in the point-probe example as the window narrows. At each step a ripple switches on briefly. We can choose both its spacing and how briefly it lasts. In this experiment we tie them together. A finer ripple gets a shorter turn. The number in each box tells us how to set its angular frequency. If the width at a step is one tenth, a 1 means 10, a 2 means 100, and a 3 means 1,000. The width changes at the next step.

[![Three lists of powers as the width shrinks. The first alternates one and two. The second increases by one each step. The third begins one, two, one, three, one, two, one, four.](../assets/reach/recurring-spatial-powers.png)](../assets/reach/recurring-spatial-powers.png)

*Read each row from left to right. A repeated number means that the same rule for choosing the frequency has returned. The actual frequency has changed.*

Which row makes the hardest entry to rebuild? It is tempting to pick the middle one. But the answer turns on **which numbers keep coming back**.

- **Alternating.** Only 1 and 2 recur. The signal survives. The completed model with the new coefficients can rebuild it by combining an infinite collection of ripples using the liquid tensor product.
- **Climbing.** No number recurs. The waves become so fine that their positive and negative parts cancel to every required accuracy under the original uniform error rule. In this example the whole entry counts as a negligible error.
- **Returning.** Every number recurs. The 1s occupy the odd steps. Put 2s on every other remaining step, then 3s on every other step still empty, and continue. This entry survives, but even the full liquid tensor product with the new coefficients cannot rebuild it.

Why does the last row defeat the construction? The completed building blocks have a fixed limit on how many spatial derivatives of a test they need, however many times we differentiate in the smoothing width. Changing scalar coefficients can change the size of the answer, but leaves that spatial limit in place. Here each change in the width brings out a higher power of the ripple frequency. A sufficiently high recurring power defeats any proposed limit. Because it **recurs**, a test tuned to that power can expose the failure at arbitrarily small widths.

The larger family model already accepts this entry. And after we use the field equation, the entry counts as a boundary. This is why the gluing result in the preceding example remains true, and why it is worth asking what can be built before that final step. [The obstruction and the three cases](https://github.com/grandchallenge/MATH-PROGRAMME/blob/b2f2e0779cefa9c208ab3b593cdbc852607f1b36/research/condensed-qft/EXT-015/JOINT_COCHAIN_SCALAR_IMAGE_OBSTRUCTION_UC313.md)

### Was the smoothing width to blame?

In the last experiment we made the ripples finer and also made them switch off sooner as the window narrowed. We changed two things together. Which one caused the problem?

Imagine a display with two dials. One sets the source that produces the ripple. The other sets the width of the averaging window. To see a ripple you must tune **both** into a small range. We can now choose separately how precise each adjustment has to be.

Keep the returning sequence of powers. The same rules for choosing finer and finer ripples keep coming back. At each step let the smoothing width be a small number $r$. On each dial we can require ordinary precision, on the scale of $r$, or much finer precision, on the scale of $r^h$ for a ripple with power $h$. For the width dial this is a *fraction* of its current width. For the source dial it is a distance from zero in our chosen units.

For example, take a width of one tenth and a power of three. The two scales are one tenth and one thousandth. Switching a dial to fine precision makes the range a hundred times narrower. The table gives the result when we follow each rule through the whole returning sequence.

<table class="reach-two-rates" style="width:100%;table-layout:fixed;text-align:center;font-size:0.9em;border-spacing:0.2em">
  <thead>
    <tr><th scope="col">Source dial</th><th scope="col">Width dial</th><th scope="col">Can we rebuild it?</th></tr>
  </thead>
  <tbody>
    <tr><td>Ordinary</td><td>Ordinary</td><td style="background:#126359;color:white"><strong>Yes</strong></td></tr>
    <tr><td>Ordinary</td><td>Fine</td><td style="background:#f9e8d7;color:#723414"><strong>No</strong></td></tr>
    <tr><td>Fine</td><td>Ordinary</td><td style="background:#f9e8d7;color:#723414"><strong>No</strong></td></tr>
  </tbody>
</table>

Imagine handing the calculation over to a colleague who has the completed building blocks and the new scalar coefficients. Can they reproduce the entry? **Look at the last row.** The entry passes the preceding test for the spatial detail needed when we change the smoothing width. Yet the entry still cannot be rebuilt that way.

How can we pick out a pulse? Try three readings at equally spaced widths. Subtract each reading from the next, then repeat the subtraction.

<table class="reach-pulse-differences" style="width:100%;table-layout:fixed;text-align:center;font-size:0.85em;border-spacing:0.2em">
  <thead>
    <tr><th scope="col">Example</th><th scope="col">Readings</th><th scope="col">Changes</th><th scope="col">Change again</th></tr>
  </thead>
  <tbody>
    <tr style="background:#f0f5f9;color:#162f42"><td>Steady rise</td><td>9, 10, 11</td><td>1, 1</td><td><strong>0</strong></td></tr>
    <tr style="background:#ecf5f3;color:#123f37"><td>Pulse at start</td><td>10, 10, 11</td><td>0, 1</td><td><strong>1</strong></td></tr>
  </tbody>
</table>

The steady rise disappears. The extra unit in the first reading survives. The proof uses more readings to suppress a curved background, too. It uses the scalar coefficients and their successive rates of change at source setting zero to bound what those coefficients can add. With sufficiently fine source tuning, the surviving pulse is too large for that bound.

In this family, making either dial demand the full precision of the ripple scale can defeat reconstruction. The larger joint model keeps all three cases and still combines them across regions. [The two-rate criterion and its limits](https://github.com/grandchallenge/MATH-PROGRAMME/blob/f36cd63dfbfbdd0974a74a435a6ad2f0a3e04ead/research/condensed-qft/EXT-015/TWO_RATE_COCHAIN_SCALAR_CRITERION_UC316.md)

### Can we keep the probe still?

Suppose you and a colleague divide up a calculation. You work out what happens when two probes meet. Your colleague wants to reuse your work for a thousand different settings. Could you agree on a library of fixed probes and let your colleague change only the numbers multiplying them?

Think back to the ringing string. Before trying a complicated vibration, test a probe on two simple waves. The orange dots mark the same position. Read the height at each dot, then imagine sliding the probe a tiny distance to the right.

[![Two waves over the same distance. Both have height one at the centre. The tangent to the four-cycle wave there is four times as steep as the tangent to the one-cycle wave.](../assets/reach/fourier-moving-probe.png)](../assets/reach/fourier-moving-probe.png)

*The orange lines show how quickly the reading changes with position. Both panels use the same scales.*

Turn up the gain on the stationary probe by one percent. Both readings go from 1 to 1.01. Now leave the gain alone and slide the probe instead. At the starting point, the second reading changes **four times as fast**. Measure how fast that rate changes and the factor grows to sixteen. At the next step it is sixty-four.

For these waves, each extra question about motion brings in another factor of the frequency. We chose the waves $\cos(nx)+\sin(nx)$, with $n=1$ and $n=4$, so you can check the numbers at $x=0$. In the proof these are smooth tests of a point source. We can put a cutoff around the measurement without changing any of the readings near the centre.

**Why does this matter for a library of probes?** One could list a separate probe for every position. Our question is harder. Can we give a single mathematical recipe for the whole family, including how it changes as we adjust the settings, and still use it inside the next calculation?

We proved an exact test for this in our free field. Break the spatial dependence into waves, as in Fourier analysis. Allow the smoothing window to shrink and test increasingly fine waves. One fixed allowance for growth with frequency must cover **all** the rates of change we might ask for. The allowance for growth as the window shrinks can vary with the question. The proof specifies the ranges of frequencies to test and shows that every permitted negligible error leaves the verdict unchanged.

When the test passes, a single controlled sum rebuilds the entry from stationary spatial patterns and varying coefficients. You can combine such entries, including through the model’s collision rules, and the result passes again. The construction keeps everything needed for the final quantum classes in this model.

The moving point fails this test. Each further derivative eventually demands a higher power than any fixed allowance. The larger model handles that motion by letting the spatial input itself move. We still need a general test for what can be rebuilt with that freedom. [The Fourier reconstruction theorem](https://github.com/grandchallenge/MATH-PROGRAMME/blob/015a8ac9031c52c45a244d50af5c9d4802139acd/research/condensed-qft/EXT-015/FOURIER_RECONSTRUCTION_JOINT_COCHAINS_UC319.md)

### Can a finite list follow a moving probe?

Imagine that you have to send the calculation to a colleague. A moving probe has defeated our plan to keep one common bound on the spatial detail needed at every rate of change. What if the two of you agree on a different rule? At each smoothing width you send a finite list of wave readings. As you narrow the window, you make room for more waves.

How fast must that list grow? Start with one spatial coordinate. Number the waves in a Fourier series by their number of cycles across the box, adding one so that the constant wave gets index 1. Keep the sine and cosine readings. For the illustration, put the centre of a signal at an index equal to the **cube** of the inverse width.

[![The ordinary list stops at the square of the inverse width. A signal near the cube stays above it. A growing power catches the signal at step three and leaves room beyond it at step four.](../assets/reach/growing-wave-list.png)](../assets/reach/growing-wave-list.png)

*Read across each row. The figures are indices. They give the last wave allowed on each list and the location of the example signal. Green means that the list reaches at least the centre of the signal.*

At a width of one sixteenth, the square rule stops at 256. Our signal is near 4,096. If the rule always squares, it will keep falling further behind. Choosing the fourth power would catch this signal. Someone could then give you one near the fifth power.

**Let the power grow.** Start at a width of one half. Every time the width halves, increase the power by one. At step four this rule reaches 65,536. Eventually it overtakes every fixed power. We proved that this growth property is exactly what our way of recording the waves requires for all the inputs in the joint model. Slower schedules than the one in the picture can also have this property.

Here is the part that matters for a collision. You can rebuild the input from the list, carry out one of our Gaussian or Wick operations and make a fresh list of the result. Your colleague can repeat the process. Through any finite calculation the result agrees with keeping the whole input, up to the same errors we were already allowed to discard.

There is a trap. Pick one wave number and wait. A signal moving to finer scales can leave that wave behind forever. Repeat the argument separately for every number and you might erase the signal completely. The test for discarding an error must cover **all the readings together** as the list changes.

This also explains why an ordinary short list can be risky. Recall the ringing string. Even a wave with zero average has a square with a positive average. Discard that wave before multiplying, and you can lose a contribution to the simplest reading of all. The proof controls the discarded part before each of the operations allowed in the model.

This works for the whole joint free-field model, including the moving point and the returning ripples that defeated the earlier shortcut. It is an information guarantee. The list can grow very large, and the rule requires knowing how the readings vary with the width. One snapshot cannot supply that history. [The finite-list theorem and its limits](https://github.com/grandchallenge/MATH-PROGRAMME/blob/b5ec62a585608c929fd202f55cc9df366ead5319/research/condensed-qft/EXT-015/MOVING_FINITE_FOURIER_PRESENTATION_UC322.md)

### What if we only need the later readings?

Imagine opening your colleague’s file and finding thirty-three million wave indices for just one coordinate. Before asking for a bigger computer, you might ask what you plan to do with the file.

Suppose you want to carry on with the same field calculation. You might add another probe, calculate a collision, then move the probe and repeat. At the end you want a *scalar*, a number that may still depend on the settings and the averaging width. Is there any way a wave you leave out today could affect such a number tomorrow?

**There is a way to find out.** Bring a movable point probe up to each remaining field slot. Use the model’s Gaussian pairing and keep the readings as all the probes move. If two entries differ in these readings, you already have a calculation that tells them apart. If they agree, the rules we proved for combining entries guarantee that they will agree after any finite sequence of the allowed operations. Agreement uses the same rule for negligible errors as before.

Think of the two waves we used to test the sliding probe. One reading at the centre gave us the same height twice. Following the probe revealed a difference. Here we follow every probe together and keep track of the averaging width too.

That observation lets us shorten the list. Here are two possible ways to choose its last index, starting with step one at width one half.

[![At width one eighth the last indices are 512 and 24. At one sixteenth they are 65,536 and 64. At one thirty-second they are 33,554,432 and 160.](../assets/reach/future-scalar-readings.png)](../assets/reach/future-scalar-readings.png)

*The middle column uses the preceding rule for recovering the entire entry. The right column preserves all later scalar readings with the original Gaussian and Wick rules. Both columns show examples of growth rules over a whole history. Individual rows give no error guarantee at that one width.*

After five halvings the inverse width is 32. The middle column raises 32 to the fifth power. The right column multiplies 32 by five. The numbers are indices for one coordinate. They say nothing by themselves about the time needed for a calculation.

Why can the right column be so much shorter? Picture the averaging window covering many crests and troughs. Their contributions nearly cancel. A Gaussian suppresses fine waves so strongly that we can prove a precise cutoff rule. Take the inverse width and multiply it by the square root of the number of halvings. **The last index must eventually outgrow every fixed multiple of that quantity.** Multiplying by the number of halvings itself does the job.

A fixed multiple can fail. We constructed a signal that leaves only negligible traces on such a list, yet one Gaussian pairing at the centre still sees it. The surviving reading gets smaller as the window narrows. It fades slowly enough that the original error rule requires us to keep it.

The shorter list is appropriate only if the later calculations use the original averaging rule. Give your colleague a finer probe than the rules allow and an omitted difference may show up. If they need the intermediate field itself, send the fuller record. [The scalar observation theorem](https://github.com/grandchallenge/MATH-PROGRAMME/blob/6abdb535f3ee7558a62dad552b17efe0bee8e62c/research/condensed-qft/EXT-015/SHARP_GAUSSIAN_SCALAR_OBSERVATION_UC325.md)

### Can we keep just one number?

Your colleague has sent the shorter list. You can reproduce every reading. She asks how close two probes must be for the signal to reach about 60 per cent of its peak.

In the field calculation, a bell-shaped curve tells us how strongly two point probes register together. Set its peak to one. Slide one probe away from the other and the signal fades. Narrow the bell and try again.

[![Three curves start at one when the probes touch. At a gap of half a unit, widths of one, a half and a quarter give readings of 0.88, 0.61 and 0.14.](../assets/reach/shrinking-window.png)](../assets/reach/shrinking-window.png)

*Follow the dashed line down. The probes stay half a unit apart while the bell narrows. Now follow each curve to the left, where the probes touch.*

Try to save space by keeping only the final reading at each gap. Hold any positive gap fixed and narrow the bell indefinitely. The signal tends to zero. Let the tips touch and the signal stays at one. Every setting gives you a perfectly good final number. Where in your table will you find 60 per cent?

**Move both controls together.** Start with the middle dot. Halve the gap and the width together. The reading stays near 0.61, however many times you repeat this. Your colleague has her answer. Bring the probes to within one width of each other. The table lost exactly the distance she needed.

Could some cleverer rule give us a continuous final answer? At each fixed positive gap the signal fades so fast that our rule for negligible errors treats it as zero. At contact it is exactly one. Any rule that respects those two values and works the same way before and after fixing the gap must jump. We proved that this problem occurs even if you try just a sequence of settings approaching contact.

**When is it safe to stop?** One sufficient test is that the readings and all their rates of change with the settings settle uniformly. For any accuracy you request and any particular rate of change, one small enough width must work across the whole range you are studying and at every finer width.

Here is a case where it works. Spread one probe smoothly over a small region. This time use the bell to take an average, so its total area is one. The reading approaches the density of that spread at the other probe. A bound on how sharply the density bends gives an error bound. Halving the width cuts that bound to a quarter.

Take that last step when the calculation is finished. A later collision can still amplify a small term you discarded. [The scalar readout theorem](https://github.com/grandchallenge/MATH-PROGRAMME/blob/0aa1880e102e9c36fb4870af41ae2ebbe1191ba2/research/condensed-qft/EXT-015/SCALAR_READOUT_AND_UNIFORM_LIMITS_UC328.md)

### Where did the pair land?

Two probes scan a line. For each probe, half the signal comes from the left and half from the right. How often do the two probes register on the same side?

You might guess half the time. Here are two records that agree with everything you have been told.

[![Two grids of joint readings. In the first the left-left and right-right squares have half the weight each. In the second all the weight is in the left-right and right-left squares.](../assets/reach/averaging-probe-pairs.png)](../assets/reach/averaging-probe-pairs.png)

*Read the upper left square of each grid. It tells you how much of the signal has both probes on the left. Add either row or column and you get one half in both records.*

In the first record the probes always agree. In the second they never do. A colleague who saved only the totals for each probe has lost the answer.

**What should we save instead?** In our field calculation each probe has a sensitivity profile. You can make a probe sensitive on the left and taper its sensitivity smoothly to zero on the right. Give both probes such a profile. Record the answer for the pair. Then vary the two profiles independently.

Imagine being able to do that with every choice of profiles. Could you work out the answer for a detector that responds strongly whenever the two positions are close together, wherever they happen to be?

**Yes.** If every such joint reading settles as the blur shrinks, so does the reading for any smooth detector of the pair with a finite range. As before, we require uniform control of the readings and their rates of change as the settings vary. This works for any fixed number of probes.

The collection of answers is what mathematicians call a *distribution*. It can describe a signal concentrated at a single point or along the line where two positions coincide. The proof gives a way to check for that distribution using every combination of profiles. A finite collection of readings alone cannot do the job.

So we know what the averages will say. Can we use that answer in the next collision? [The joint averaging theorem](https://github.com/grandchallenge/MATH-PROGRAMME/blob/2b44819f4898b136cc4b5d4bb34495dee6b6ce40/research/condensed-qft/EXT-015/AVERAGED_PROBES_AND_TERMINAL_DISTRIBUTIONS_UC331.md)

### Two fading signals meet

Place two point inputs at the same spot. Each time you narrow the blur to a quarter of its width, halve the strength of each input. Every fixed smooth average of either input fades to zero.

Now let the two inputs meet. The averaging bell keeps the same area as it narrows. Make it four times narrower and the peak rises fourfold. At contact the calculation uses exactly that peak.

[![At widths one quarter, one sixteenth and one sixty-fourth the two strengths are respectively one half, one quarter and one eighth each. Multiplying the two strengths by the contact factor of four, sixteen or sixty-four always gives one.](../assets/reach/two-fading-inputs.png)](../assets/reach/two-fading-inputs.png)

*We measure the contact factor and the result in units of the peak at width one. In the first row, two halves give a quarter. The contact factor of four brings us back to one.*

Every row gives one. If we had replaced each input by its final zero before bringing them together, we would have predicted zero. That is a real change in the answer to the field calculation.

**A test for safe reuse.** Suppose you need to pass your result to a colleague who can pair it with any input that passed the averaging test above. You have no advance knowledge of where her input might be concentrated.

Move a point probe across each position in your input. As the blur shrinks, follow the whole response, its slopes, its curvature and all higher rates of change. Do they settle uniformly across each closed range inside the allowed settings?

If so, your colleague can use the smooth final response when pairing the two inputs. If the test fails, the moving probes themselves supply a partner that exposes the failure. A particular pair may still work.

When every input passes the stronger test, the quantum rules themselves work on the smooth final answers. We checked that doing the calculation first and taking the final answers last then gives the same result as carrying out those rules directly on the final answers. This includes combining calculations from separated regions of the line. [The test for safe reuse](https://github.com/grandchallenge/MATH-PROGRAMME/blob/2b44819f4898b136cc4b5d4bb34495dee6b6ce40/research/condensed-qft/EXT-015/AVERAGED_PROBES_AND_TERMINAL_DISTRIBUTIONS_UC331.md)

### Can we close the loop?

Three colleagues each send you the final answer to one piece of a field calculation. All three pieces have to be joined. Can you finish the calculation without asking for their original records?

The last test required smooth behaviour in every position of one input. Here we can be more selective. One position might be safe to use while the others still carry sharp concentrations. Think of a point that follows a moving probe. Its position changes smoothly even though the signal is concentrated at a single spot.

**Mark the positions that pass the moving probe test.** Test them together, keeping the other positions available for smooth averages. A mark means that the response and its rates of change settle uniformly as the marked probes move. We still keep the joint readings in all the other positions.

Each connection in the calculation needs at least one marked end for a general guarantee. When only one end has a mark, draw an arrow from that end towards the other. It tells you which piece supplies the smooth response. If both ends have marks, either direction is available.

[![Two triangles joining A, B and C. The first has arrows from A to B, B to C and A to C. In the second, the last arrow is reversed so that A leads to B, B to C and C back to A.](../assets/reach/chain-or-loop.png)](../assets/reach/chain-or-loop.png)

*Each circle represents one piece. Each connection here has exactly one marked end. On the right the connection between A and C has its mark at C instead of A.*

On the left, begin with A. Add B. The combined result keeps the information needed to meet C at two places. Attach C to both at once. The final answers your colleagues sent are sufficient.

On the right, every piece needs a response from another piece before you can start. Could a cleverer ordering solve the problem?

**There is information missing.** In one example each piece passes along a signal concentrated where its two positions agree. As the blur narrows, the three signals fade. Their product falls in proportion to the width. When the third connection brings the signal back to its starting point, the concentration at contact contributes a factor that grows as the inverse width. The joined answer stays nonzero.

If your colleagues had all sent identically zero inputs, the final record for each individual piece would look exactly the same. Joining the pieces would now give zero. No reordering can tell those cases apart from the final records alone.

We proved a rule for any finite diagram of the specified pairings in our free scalar model. **The final answers always suffice exactly when every connection has a marked end and the forced arrows never lead back to their starting point.** This includes diagrams with loops like the triangle on the left. A particular calculation can still work when the guarantee fails, for example if terms cancel. In that case keep the width records until you have checked the calculation. [The composition theorem](https://github.com/grandchallenge/MATH-PROGRAMME/blob/9288e28032bf3f59d0343daeeb6a4efbc6f33c9e/research/condensed-qft/EXT-015/MARKED_TERMINAL_COMPOSITION_AND_CYCLES_UC334.md)

### What should the three send?

Return to the three colleagues with the loop. Each sent you a zero. Before they throw away their working notes, ask each of them for a curve.

Start at one position on the line. The first piece may pass the signal a little to the right, the next a little to the left. To get back to your starting point, the three shifts must add up to zero. A shift of two units to the right, then three to the left, then one to the right would do it. So would countless other combinations.

**How do we see such small shifts?** Use the shrinking blur width as the unit on the ruler. A move that spans one width still measures one on that ruler, however narrow the blur gets. Record how much each signal fades and the shape that remains after allowing for the fading. Keep track of where on the line the signal started, too.

Give each colleague a bell-shaped response with a standard deviation of one blur width. Then repeat the calculation with all three bells about 41 per cent wider. Use the same total weight in each example. The three individual final answers are still zero in both cases.

[![Combined bell curves for two loops. At zero net shift the narrower curve has height 0.230 and the wider curve 0.163. The two curves have equal total area.](../assets/reach/loop-displacements.png)](../assets/reach/loop-displacements.png)

*For each total shift, add the contributions of all the ways of making it. This operation is called convolution. To close the loop, follow the dashed line at zero shift.*

**The same three zeros can give 0.230 or 0.163.** The wider curve spreads the same weight over a larger range of shifts. Less weight is concentrated near the starting point. The curves distinguish the two answers.

For readers who want to check the numbers, the squared standard deviations of these bells add. The first set gives three times one, the second gives three times two. A bell with total area one and variance three has height about 0.230 at its centre. With variance six the height falls to about 0.163.

We proved that the colleagues can combine two pieces first, pass the resulting curve to the third colleague and then close the loop. Changing the starting point around the loop gives the same answer. Within this class, any difference in the recorded shape can be detected by a suitably chosen partner.

**How far does this work?** Here the fading just balances the concentration at contact. The rule also handles branching diagrams in our free scalar model when the pieces have controlled shapes on a common shrinking scale. When concentration wins, we may also need to record how the shape changes as the width shrinks. We found an example where a small change of position supplies the entire finite answer. The general case of several different collision scales remains open. [The loop reading theorem](https://github.com/grandchallenge/MATH-PROGRAMME/blob/2bf514d83be220eb3a3de2ed59e879583e213b37/research/condensed-qft/EXT-015/NORMAL_PROFILE_COMPOSITION_AND_LOOP_READINGS_UC337.md)

### Can we square away the corner?

Return to [the V-shaped graph](#the-change-of-slope-at-a-corner) at the start. Suppose two parts of a calculation are connected twice, at the same separation. Each connection carries half the distance. So we square that weight. The corner disappears. We have a smooth parabola.

That looks like a welcome shortcut. Why spend any more time on collisions if the answer has no sharp corner left?

The catch is the order of the instructions. Our field calculation asks us to round each V with the same small blur **before** multiplying. At zero separation the sharp V has height zero. The rounded V samples both sides of the corner, where the heights are positive. Squaring it still leaves something positive. Slide the second point away from the first and the difference soon becomes hard to see.

[![The excess of the squared rounded weight over the parabola is largest at zero separation. With the blur width halved the peak is one quarter as high and the curve half as wide.](../assets/reach/wick-extra-area.png)](../assets/reach/wick-extra-area.png)

*Subtract the parabola from the squared rounded curve. The area under each remaining bump measures the extra contribution across all separations. The orange bump has one eighth of the full teal area. Both curves continue beyond the frame.*

**Would you cross out that shrinking area?** Halve the width and the bump is half as wide and a quarter as tall. Its area falls by a factor of eight. If another factor in the calculation grows eightfold at each halving, the two changes balance exactly.

Try this at each end of the pair. Sample three equally spaced patches with the same shape. Add the two outer readings and subtract twice the middle one. On a parabola this gives a constant wherever you start. Take the numbers 1, 4 and 9. The result is 1 + 9 − 8 = 2. Move along to 4, 9 and 16. You get 4 + 16 − 18 = 2 again. Now repeat the test at the other end of the pair. The constant disappears. The shortcut gives zero.

Keep the rounding instead. With the eightfold growth at each halving and the weights normalized as in our example, the answer approaches **0.376**. The tiny bump supplies the entire answer. In a different example the two regions stay apart. There the ordinary parabola supplies the whole limiting answer.

The two examples tell us what colleagues need to exchange. Keep the positions of the pieces, so the distance between them is still available. Pass on the response curves measured in blur widths as well. In our one-dimensional model we can order the positions and check every combination of small and large gaps. This lets us assemble these calculations in different orders, even when several gaps shrink together. The rule requires controlled responses at one common scale and enough terms for the final reading. [The proof for Wick connections](https://github.com/grandchallenge/MATH-PROGRAMME/blob/87ffd3b09d6e6a3234033d95562d4cebe868e531/research/condensed-qft/EXT-015/COMPOSITION_WITH_UNDIFFERENTIATED_WICK_LINKS_UC340.md)

### Can I trust your shortcut?

You find a simpler way to do part of my calculation. We get the same answer on every example we try. Can I safely replace my version with yours, even in a calculation neither of us has thought of yet?

Imagine two dials numbered 1 to 5. A lamp lights whenever the numbers agree. First try every pair of settings once. Then link the dials so they turn together and go round once more. Each dial still spends a fifth of its time at each number. How much of the time does the lamp stay on?

[![The rows and columns show two settings from 1 to 5. Five of the 25 independent pairs agree. When the dials turn together, all five possible pairs agree.](../assets/reach/paired-probes.png)](../assets/reach/paired-probes.png)

*Each circle is a possible pair. Filled circles light the lamp. The individual dials behave the same way in both experiments. What changes is how they move together.*

Now give each dial a hundred settings. Independent choices agree just once in a hundred. The linked dials agree every time. Adding more settings makes the difference easier to miss if you only try the first experiment.

**What does this have to do with a quantum field?** Replace the dials by two positions on the line. The two versions of a calculation can differ appreciably only when the positions are within a few blur widths of one another. As the blur shrinks, two independent samples from fixed regions rarely come that close. A joint probe can follow the two positions together, keeping their separation on the scale of the blur.

We constructed two pieces in our model that spread a connection over slightly different distances. Every separate probe gives the same result through the first four terms we check, counting from the prescribed starting power of the blur width. A joint probe sees a difference in the fourth term. With the same scaling of that probe, the limiting answers are **0.977 and 1.197** in our units. The five-setting picture explains where to look. The numbers come from integrating the field’s actual joining weights.

**How many kinds of test do we need?** With three positions we can try them separately, move any two together while the third moves independently, or move all three together. That makes five ways of grouping them. We also have to check any allowed connections made inside the unfinished piece itself.

We proved a rule for any finite number of positions in this controlled model on a line. After each possible set of internal connections, try every grouping of the remaining positions. Use one simple probe for each group and vary where the group sits and how far apart its members are, in units of the common blur width. If the tests agree to the chosen order as the blur shrinks, every allowed way of finishing the calculation agrees to that order too.

The list of patterns is finite. The range of positions and offsets still matters. A few numerical samples can expose an unsafe substitution. They cannot by themselves prove that a substitution is safe. [The test for reusing a calculation](https://github.com/grandchallenge/MATH-PROGRAMME/blob/5fc8a5769c0ff442b6dc5b2005cbec146fe8b969/research/condensed-qft/EXT-015/TWO_SLOT_WICK_CONTINUATION_TEST_UC343.md)

### How can every column agree while the whole comparison fails?

The original liquid support test asks whether a global answer can be represented inside one bounded support stage. It organizes the data into columns. Each column can be corrected on its own. The global comparison requires a correction that changes only finitely many columns at each stage.

[![Two views of the support test. One entry in their shared rows moves from column 2 to column 3, so the change uses two columns. The later view adds two rows.](../assets/reach/liquid-support-coordinate-views.png)](../assets/reach/liquid-support-coordinate-views.png)

*A finite illustration of the restriction rule. The two views differ in columns 2 and 3 on their shared rows.*

In the illustration the shared rows differ in just two columns. The proof arranges this kind of finite difference across an uncountable chain of stages. A single global correction would have to place nonzero entries in uncountably many rows. The requirement of finite column changes at each stage forces such a correction to account for only countably many rows.

This failure follows whenever a family of size $\aleph_1$ can eventually dominate every function on the natural numbers. That is a weaker assumption than the continuum hypothesis. Under it, the global space of failures has real dimension $2^{\aleph_1}$, even though each column gives zero. The partition principle PH1 gives the opposite verdict under its own assumptions. The same classes remain distinct even after passing to the intermediate smooth description and allowing bounded-stage corrections there. Evaluating them on actual observables sends them all to zero. The free-field quantum and gluing theorems use ordinary ZFC throughout. [Proof of the sharp conditional result](https://github.com/grandchallenge/MATH-PROGRAMME/blob/6b1dda3b25124a3355b053eb0380635926d26999/research/condensed-qft/EXT-015/R3_DOMINATING_NUMBER_PHANTOM_SIZE_UC273.md)

## Where the original programme stands

The original strong completion criterion remains unmet. The results below identify what has been proved and where the comparison fails.

| Question | Supported result |
| --- | --- |
| Can the specified free-field singularities be handled consistently? | The subtraction records support the quantum identities and disjoint-region composition for the declared class. |
| Can liquid mathematics keep track of what happens at collisions? | The moment model retains the collision coordinates. The relations forgotten by the affine readout and their products have completed Weiss gluing. |
| Do the original liquid support stages match the observable stages? | Their proposed equivalence fails in ZFC. The difference is already visible at the vacuum. |

In the old diagram the larger support stages admit functions supported outside the smaller ones. Every stage of the actual vacuum has the same scalar algebra, with identity transitions. A stage-by-stage equivalence would have to take a strict inclusion to an isomorphism.

A separate degree-two question asks whether every global liquid extension class comes from a bounded support stage. In ZFC the classes from bounded stages stay distinct. The continuum hypothesis gives a global class outside all bounded stages, while the partition principle PH1 gives bounded-stage representatives under its hypotheses. The class under the continuum hypothesis survives in the intermediate smooth extension group and vanishes under evaluation on actual observables. [Qualified programme verdict and exact foundation assumptions](https://github.com/grandchallenge/MATH-PROGRAMME/blob/6d62912eae2c3f37004822513204d29864bc75d9/research/condensed-qft/EXT-015/REACH_QUALIFIED_CLOSEOUT_UC088.md)

## Proofs and further reading

- [The renormalized quantum rules](https://github.com/grandchallenge/MATH-PROGRAMME/blob/6d62912eae2c3f37004822513204d29864bc75d9/research/condensed-qft/EXT-015/RENORMALIZED_QUANTUM_STRUCTURE_111.md)
- [Evidence and review for the gluing theorem](https://github.com/grandchallenge/MATH-PROGRAMME/blob/6d62912eae2c3f37004822513204d29864bc75d9/research/condensed-qft/EXT-015/AFFINE_RELATIONS_WEISS_ACCEPTANCE_UC113.md)
- [Maintained research guide](https://github.com/grandchallenge/MATH-PROGRAMME/blob/main/research/condensed-qft/ACCESSIBLE_RESEARCH_GUIDE.md)
- [An introduction to condensed mathematics](../CONDENSED_MATHEMATICS_FOR_THE_PERPLEXED.md)
