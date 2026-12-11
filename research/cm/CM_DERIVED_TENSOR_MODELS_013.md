# CM derived tensor projective-model comparison

Status: bounded internal formal reconstruction; not independent certification.

## Results

For ambient projectives P and Q, their tensor is relative Ext-acyclic against every solid target. Solidification of a relative-acyclic object is projective in the solid category, and tensor products of solid projectives are projective.

For arbitrary nonnegative chain complexes K and Q, the actual signed tensor total complex of their degreewise solidifications is canonically isomorphic to the degreewise solidification of their ambient tensor total complex. The comparison respects both signed differentials and the coproduct inclusions, not merely graded objects.

For degreewise projective complexes the ambient total complex is degreewise relative-acyclic, and the reflected total complex is degreewise projective.

Relative Ext-acyclicity propagates to the left term of a short exact sequence whose middle and right terms are relative-acyclic. Solidification preserves acyclicity of nonnegative complexes of relative-acyclic terms. An epimorphic quasi-isomorphism between such complexes remains a quasi-isomorphism after degreewise solidification, by the acyclic kernel and the long exact homology sequence.

The principal endpoint is CM.derivedTensorReplacementComparison_quasiIso. Given nonnegative chain complexes P, Q, R of ambient projectives and an epimorphic quasi-isomorphism from R to the ambient tensor total complex of P and Q, the actual comparison from the reflected R to the solid tensor total complex of reflected P and Q is a quasi-isomorphism. Both reflected models are degreewise projective.

## Scope

This is a resolution-level comparison for bounded-below double-projective models (nonnegative indexing). The replacement map is supplied as input; its general existence is not formalized in this packet. This does not construct a bundled strong monoidal functor on derived categories or verify its naturality and coherence there. No unbounded result, finite Tor amplitude, or bounded-derived closure is claimed. Neither ambient projectivity of tensor products nor flatness of projectives is assumed.

## Evidence

Protected base: 101cc773b7be62667bfa3e1beee2527c0f725837.
Lean 4.33.0-rc1; Mathlib 79d0395a1825a6264ad5d269e35e60537518955e.

390 inherited files verified against protected base. Inherited manifest SHA256: 59654756ea54b8a2c5e4970ecda64290039e608483908eac6bad255175cc9bf7.

Sequential local replay capture d8b6eaffaa744c919325d207f9b07498: exit 0, 33.268 seconds. Four modules, 508 lines, 16 printed axiom reports, each containing only propext, Classical.choice and Quot.sound. No errors, warnings or sorryAx.

| Module suffix (CMDGCondensedCM4P3CM prefix) | SHA256 |
|---|---|
| ProjectiveTensorAcyclic.lean | e191c01037be0ff3daad71cc926e784b9d58381e141dfef92650bff4e30ec4bc |
| TensorTotalComparison.lean | dfe47d3cd0fbd51e63b7499324444400a40511fe6489feea95cd51bc9103ab16 |
| RelativeChainAcyclic.lean | af4c9f22e320c7dd61ea3eb07cea5642b4b6232836cfaa4f89389a01036d22ae |
| RelativeQuasiIso.lean | 8db6b3e70b562d080f813c54e8addf075d8212c733312fe14b10237ccd712dff |

Next: construct and verify the projective replacement and resolution-independent descent, then the derived tensorator naturality and coherence.
