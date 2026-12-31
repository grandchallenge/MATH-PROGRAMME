import CMDGCondensedCM4P3DerivedCM5R0ProbeTensorNatural

/-! Tensoring with a free condensed module is exact, using Stonean
evaluation and the already verified relative transport. -/
noncomputable section
set_option backward.isDefEq.respectTransparency false
universe u
open CategoryTheory Limits MonoidalCategory Opposite
namespace CMDG.CondensedCM5R0.BreenDeligneProbe
open RealProductProjection

abbrev stoneanEval (U : Stonean.{u}) : Ambient.{u} ⥤ Mod.{u} :=
  sheafToPresheaf J Mod ⋙ (evaluation _ _).obj (op U.compHaus)

theorem stoneanEval_shortExact (U : Stonean.{u})
    (Q : ShortComplex Ambient.{u}) (h : Q.ShortExact) :
    (Q.map (stoneanEval U)).ShortExact := by
  let F := stoneanEval U
  haveI : Mono Q.f := h.mono_f
  haveI : Epi Q.g := h.epi_g
  haveI : Epi (F.map Q.g) := by
    apply (ModuleCat.epi_iff_surjective _).2
    exact (CondensedMod.epi_iff_surjective_on_stonean Coeff Q.g).1 inferInstance U
  have hm : Mono (F.map Q.f) := inferInstance
  have he : Epi (F.map Q.g) := inferInstance
  exact ShortComplex.ShortExact.mk'
    (h.exact.map_of_mono_of_preservesKernel F inferInstance inferInstance)
    hm he

theorem relativeOnSheaf_shortExact (P : SetPsh.{u}) (Q : ShortComplex Ambient.{u})
    (h : Q.ShortExact) : (Q.map (relativeOnSheaf P)).ShortExact := by
  change (Q.map (sheafToPresheaf J Mod ⋙ relativeSheafify P)).ShortExact
  rw [ShortComplex.map_comp]
  apply relativeSheafify_shortExact_of_stonean
  intro U
  rw [← ShortComplex.map_comp]
  exact stoneanEval_shortExact U.unop Q h

theorem tensorFree_shortExact (P : SetPsh.{u}) (Q : ShortComplex Ambient.{u})
    (h : Q.ShortExact) : (Q.map (tensorLeft (FFree.obj P))).ShortExact :=
  ShortComplex.shortExact_of_iso (Q.mapNatIso (relativeTensorNatIso P))
    (relativeOnSheaf_shortExact P Q h)

instance tensorFree_additive (P : SetPsh.{u}) : (tensorLeft (FFree.obj P)).Additive :=
  Functor.additive_of_iso (relativeTensorNatIso P)

theorem tensorFree_preservesFiniteLimits (P : SetPsh.{u}) :
    PreservesFiniteLimits (tensorLeft (FFree.obj P)) := by
  apply (Functor.preservesFiniteLimits_iff_forall_exact_map_and_mono _).2
  intro Q h
  have h' := tensorFree_shortExact P Q h
  exact ⟨h'.exact,h'.mono_f⟩

#print axioms tensorFree_shortExact
#print axioms tensorFree_preservesFiniteLimits
end CMDG.CondensedCM5R0.BreenDeligneProbe
