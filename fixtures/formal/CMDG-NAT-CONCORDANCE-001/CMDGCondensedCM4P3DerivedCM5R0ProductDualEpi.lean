import CMDGCondensedCM4P3DerivedCM5R0ProductDual

noncomputable section
set_option backward.isDefEq.respectTransparency false
universe u
open CategoryTheory Limits Opposite MonoidalCategory MonoidalClosed
namespace CMDG.CondensedCM5R0.BreenDeligneProbe
open FiniteTorusBoundary IntegerProductBridge RealCircleFiniteCoordinateNaturality
open RealProductProjection
open scoped BigOperators

theorem dualFiniteTotal (K : Type u) [Fintype K] :
    ∑ j : K, dualMap ((finiteBicone K).ι j) ≫ dualMap ((integerFan K).proj j) =
      𝟙 (Dual (integers K)) := by
  have ht := IsBilimit.total (finiteBilimit K)
  change ∑ j : K, (integerFan K).proj j ≫ (finiteBicone K).ι j = 𝟙 _ at ht
  simp_rw [← dualMap_comp]
  change ∑ j : K, dualFunctor.map (((integerFan K).proj j ≫ (finiteBicone K).ι j).op) = _
  rw [← dualFunctor.map_sum, ← op_sum, ht]
  exact dualFunctor.map_id _

theorem productDualMap_probe_surjective (I : Type u) (P : Profinite.{u})
    (g : FFree.obj (probeSet P) ⟶ Dual (integers I)) :
    ∃ a : FFree.obj (probeSet P) ⟶ dualSum I, a ≫ productDualMap I = g := by
  classical
  let X := FFree.obj (probeSet P)
  let a := (β_ X (integers I)).hom ≫ uncurry g
  obtain ⟨F,b,hb⟩ := tensorIntegerHom_finiteSupport I P a
  let r := integerReindex I (↥F) Subtype.val
  let c : X ⟶ Dual (integers (↥F)) := curry ((β_ (integers (↥F)) X).hom ≫ b)
  have hc : c ≫ dualMap r = g := by
    apply uncurry_injective
    change uncurry (c ≫ (MonoidalClosed.pre r).app discreteIntegerCoeff) = _
    rw [uncurry_pre_app]
    dsimp only [c]
    rw [uncurry_curry, ← Category.assoc, BraidedCategory.braiding_naturality_left,
      Category.assoc, hb]
    change (β_ (integers I) X).hom ≫ (β_ X (integers I)).hom ≫ uncurry g = _
    simp
  refine ⟨∑ j : ↥F, c ≫ dualMap ((finiteBicone (↥F)).ι j) ≫
    Sigma.ι (fun _ : I => Dual discreteIntegerCoeff.{u}) j.val,?_⟩
  rw [Preadditive.sum_comp]
  simp only [Category.assoc]
  unfold productDualMap
  simp only [Sigma.ι_desc]
  have h (j : ↥F) : dualMap ((integerFan I).proj j.val) =
      dualMap ((integerFan (↥F)).proj j) ≫ dualMap r := by
    rw [← dualMap_comp,integerReindex_coord]
  simp_rw [h,← Category.assoc]
  rw [← Preadditive.sum_comp]
  simp_rw [Category.assoc]
  rw [← Preadditive.comp_sum, dualFiniteTotal, Category.comp_id]
  exact hc

theorem productDualMap_epi (I : Type u) : Epi (productDualMap I) := by
  rw [CondensedMod.epi_iff_surjective_on_stonean]
  intro U y
  let P := Stonean.toProfinite.obj U
  let g := (freeProfiniteSectionsEquiv P _).symm y
  obtain ⟨a,ha⟩ := productDualMap_probe_surjective I P g
  refine ⟨freeProfiniteSectionsEquiv P _ a,?_⟩
  change (((Condensed.forget Coeff).map (productDualMap I)).hom.app
    (op (profiniteToCompHaus.obj P))) (freeProfiniteSectionsEquiv P _ a) = y
  rw [← freeProfiniteSectionsEquiv_naturality_target]
  change freeProfiniteSectionsEquiv P _ (a ≫ productDualMap I) = y
  rw [ha]
  exact (freeProfiniteSectionsEquiv P _).apply_symm_apply y

#print axioms productDualMap_epi
end CMDG.CondensedCM5R0.BreenDeligneProbe
