# EXT-015 follow-on / UC139 — critical review of joint coefficient reconstruction

**Disposition.** ACCEPT the frozen [UC138 proof](BOUNDED_JOINT_COEFFICIENT_RECONSTRUCTION_UC138.md) at commit `149ce6134ee15a0b9ebf7a4ec66a543a67e856ce`, proof blob `e94b3324e559a216260135482e442145a98bba3f`. The retained reference is `research/ext015-bounded-joint-reconstruction-primary-20261129`. The distinct nonauthor reviewer `diagonal_jets_critical_review` matched all eight inputs and accepted unchanged.

| Inference | Critical finding |
| --- | --- |
| Actual weight-band actions | Translation and the tail construction are inverse. The cutoff identity and coherence of the tensor action identify the corresponding module monads, including units and multiplication. Translation is used as a module functor. |
| Transport and reconstruction | The local right adjoints recover modules from arbitrary compatible finite affine data. Transport gives the correct variance and composition coherences. The associative patch colimit and shared vacuum then recover both actions and their maps. |
| Naturality | Restricting a cover and taking a smaller cutoff commute with the derived reconstruction. Extension compatibility uses the relative bar. |
| Separated products | Products of patches give enough coverage at the output weight band. Relative-bar associativity gives the termwise product comparison, and the common vacuum is the empty-region unit. |
| Sharpness | Affine failure holds on a one-patch cover. Physical failure remains after translation of the proper-subunion witness and survives even with full affine data. The bounds concern uniform guarantees. |

This is a distinct same-system mathematical review of the frozen proof, its eight inputs and the stated controls.
