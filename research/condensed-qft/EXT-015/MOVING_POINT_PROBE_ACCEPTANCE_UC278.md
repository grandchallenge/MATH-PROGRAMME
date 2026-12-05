# EXT-015 follow-on / UC278 — finite Gaussian detection of a moving point collision lift

**Disposition: accept** [UC276](OVERLAPPING_DELTA_PATH_SOURCE_OBSTRUCTION_UC276.md) at commit ab5b3a672ee66239fe9194abd6889e6419ad8943, blob 48f48be2779c7d61516c1a5d923f3e951d2c601b, after [distinct nonauthor UC277](AGENT_CRITICAL_REVIEW_MOVING_POINT_PROBE_UC277.md) and zero corrections to the frozen proof. This gives a quantitative test for a putative whole-history lift in the Gaussian/Wick model. The general naturality obstruction was already proved in [UC150](MOVING_CENTER_OVERLAP_OBSTRUCTION_UC150.md) and accepted in [UC152](MOVING_CENTER_OVERLAP_ACCEPTANCE_UC152.md). UC276 supplies the uniform shrinking test for literal exterior agreement, including the original rapid errors. It retains the stronger historical verdict.

## The probe detects each proposed complete stage

Consider any one candidate fixed finite complete local stage for the whole product. It determines the powers $A,B$ in UC276 and an ambient moderate bound $C\epsilon^{-P}$ for its difference from the point product in some $H^{-r}$. Set $r\ge0$. [UC234 §2](BOUNDED_GAUSSIAN_OBSERVATION_TOWER_UC234.md), exact blob d52ff527b010903fa7af2f2ee1f252629f7fd6c5, gives

$$
\|(1-\mathcal G_{\epsilon^k})T_\epsilon\|_{H^{-(r+1)}}\le C\epsilon^{k-P}.
$$

The proof probe has $H^{r+1}$ norm bounded by $C\epsilon^{-A\lceil r+1\rceil}$. Choose an integer $k>P+A\lceil r+1\rceil+1$. Raw and Gaussian-tested pairings then differ by $o(1)$ uniformly on the compact chart. If the candidate passed this one width near the collision, its observed difference would be uniformly rapid in some finite weak order. Applying it to the polynomially bounded probe yields $o(1)$ again. This gives the incompatible limits of UC276. Both tested parameter values eventually lie in any given smaller chart containing zero.

Thus every proposed single stage is detected by some finite width, even if agreement at each width is asked only locally at the collision. The width in this calculation depends on the candidate stage. There is no one-width verdict when the proposed stage may change with the width. UC234 also supplies the direct common-chart statement by intersecting the Gaussian kernels. The distinct nonauthor review accepted these transfers, with the physical regulator and all Wick multipliers fixed throughout.


| Reader evidence | Exact identity |
| --- | --- |
| Reader source cut | 37e89027bf6a45fd264078fc78fe2ed95d4ce08a |
| Forty-two-page reader PDF SHA-256 | 42a985b9ea561efd19eade5b72920ca4e4a65d538f4401785226e182fc1594a3 |

The construction preserves independent smooth-center products, separated Wick composition and the broader ambient moderate products on their accepted domains. Original unconditional support comparison and the strong programme criterion remain unmet. The next analytic test is a prescribed one-width comparison with an output stage allowed to depend on that width.
