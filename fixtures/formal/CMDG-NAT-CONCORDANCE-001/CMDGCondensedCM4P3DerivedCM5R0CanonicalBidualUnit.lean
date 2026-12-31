import CMDGCondensedCM4P3DerivedCM5R0ProductDualMono

/-! The ordinary bidual unit is the transpose of the actual evaluation,
and is an isomorphism on genuine integer products. -/
noncomputable section
set_option backward.isDefEq.respectTransparency false
universe u
open CategoryTheory Limits Opposite MonoidalCategory MonoidalClosed
namespace CMDG.CondensedCM5R0.BreenDeligneProbe
open FiniteTorusBoundary IntegerProductBridge SolidIntegerProduct

def bidualUnit (A : Ambient.{u}) : A ⟶ Dual (Dual A) :=
  curry ((β_ (Dual A) A).hom ≫ (ihom.ev A).app discreteIntegerCoeff)

theorem bidualUnit_natural {A B : Ambient.{u}} (f : A ⟶ B) :
    bidualUnit A ≫ dualMap (dualMap f) = f ≫ bidualUnit B := by
  apply uncurry_injective
  change uncurry (bidualUnit A ≫ (MonoidalClosed.pre (dualMap f)).app discreteIntegerCoeff) =
    uncurry (f ≫ bidualUnit B)
  rw [uncurry_pre_app,uncurry_natural_left]
  unfold bidualUnit
  rw [uncurry_curry,uncurry_curry,← Category.assoc,← Category.assoc]
  rw [BraidedCategory.braiding_naturality_left,BraidedCategory.braiding_naturality_right,
    Category.assoc,Category.assoc]
  change (β_ (Dual B) A).hom ≫ A ◁ (MonoidalClosed.pre f).app discreteIntegerCoeff ≫
    (ihom.ev A).app discreteIntegerCoeff =
    (β_ (Dual B) A).hom ≫ f ▷ Dual B ≫ (ihom.ev B).app discreteIntegerCoeff
  rw [id_tensor_pre_app_comp_ev]
  rfl

theorem tensorLeft_equivalence_of_unitIso (A : Ambient.{u}) (e : A ≅ (𝟙_ Ambient.{u})) :
    (tensorLeft A).IsEquivalence :=
  Functor.isEquivalence_of_iso (((tensoringLeft Ambient).mapIso e) ≪≫ leftUnitorNatIso Ambient).symm

theorem bidualUnit_scalar_isIso : IsIso (bidualUnit discreteIntegerCoeff.{u}) := by
  letI := tensorLeft_equivalence_of_unitIso _ scalarUnitIso.{u}
  letI := tensorLeft_equivalence_of_unitIso _ (dualScalarIso.{u} ≪≫ scalarUnitIso.{u})
  haveI : IsIso (ihom.ev discreteIntegerCoeff.{u}) := inferInstanceAs
    (IsIso (ihom.adjunction discreteIntegerCoeff.{u}).counit)
  haveI : IsIso (ihom.coev (Dual discreteIntegerCoeff.{u})) := inferInstanceAs
    (IsIso (ihom.adjunction (Dual discreteIntegerCoeff.{u})).unit)
  unfold bidualUnit
  rw [curry_eq]
  infer_instance

def productDualIso (I : Type u) : dualSum I ≅ Dual (integers I) :=
  @asIso _ _ _ _ (productDualMap I) (productDualMap_isIso I)

def dualSumFan (I : Type u) : Fan (fun _ : I => Dual (Dual discreteIntegerCoeff.{u})) :=
  Fan.mk (Dual (dualSum I))
    (fun i => dualMap (Sigma.ι (fun _ : I => Dual discreteIntegerCoeff.{u}) i))

def dualSumFanIsLimit (I : Type u) : IsLimit (dualSumFan I) := by
  let F := dualFunctor.{u}
  let c := Cofan.mk (dualSum I) (Sigma.ι (fun _ : I => Dual discreteIntegerCoeff.{u}))
  exact (Fan.isLimitMapConeEquiv F _ c.op).toFun
    (isLimitOfPreserves F (Cofan.IsColimit.op (coproductIsCoproduct _)))

theorem bidualProduct_coord (I : Type u) (i : I) :
    (bidualUnit (integers I) ≫ dualMap (productDualMap I)) ≫ (dualSumFan I).proj i =
      (integerFan I).proj i ≫ bidualUnit discreteIntegerCoeff := by
  change (bidualUnit (integers I) ≫ dualMap (productDualMap I)) ≫
      dualMap (Sigma.ι (fun _ : I => Dual discreteIntegerCoeff.{u}) i) = _
  rw [Category.assoc,← dualMap_comp]
  unfold productDualMap
  rw [Sigma.ι_desc]
  exact bidualUnit_natural ((integerFan I).proj i)

theorem bidualUnit_integer_isIso (I : Type u) : IsIso (bidualUnit (integers I)) := by
  letI := bidualUnit_scalar_isIso.{u}
  let e := asIso (bidualUnit discreteIntegerCoeff.{u})
  let c := Fan.mk (integers I) (fun i => (integerFan I).proj i ≫ e.hom)
  let h : IsLimit c := changeFanLimit _ (integerFanIsLimit I) (fun _ => e)
  let iso := h.conePointUniqueUpToIso (dualSumFanIsLimit I)
  have he : bidualUnit (integers I) ≫ dualMap (productDualMap I) = iso.hom := by
    apply (dualSumFanIsLimit I).hom_ext
    intro j
    change (bidualUnit (integers I) ≫ dualMap (productDualMap I)) ≫ (dualSumFan I).proj j.as = iso.hom ≫ (dualSumFan I).proj j.as
    rw [bidualProduct_coord]
    exact (h.conePointUniqueUpToIso_hom_comp (dualSumFanIsLimit I) j).symm
  letI := productDualMap_isIso I
  haveI : IsIso (dualMap (productDualMap I)) := inferInstanceAs
    (IsIso (dualFunctor.map (productDualMap I).op))
  haveI : IsIso (bidualUnit (integers I) ≫ dualMap (productDualMap I)) := he ▸ inferInstance
  exact IsIso.of_isIso_comp_right _ (dualMap (productDualMap I))

theorem bidualUnit_solid_isIso (T : Profinite.{u}) : IsIso (bidualUnit (underivedObject T)) := by
  let i := solidIntegerIso T
  letI := bidualUnit_integer_isIso (Index T)
  haveI : IsIso (bidualUnit (underivedObject T) ≫ dualMap (dualMap i.hom)) := by
    rw [bidualUnit_natural]
    infer_instance
  exact IsIso.of_isIso_comp_right _ (dualMap (dualMap i.hom))

#print axioms bidualUnit_scalar_isIso
#print axioms bidualUnit_integer_isIso
#print axioms bidualUnit_solid_isIso
end CMDG.CondensedCM5R0.BreenDeligneProbe
