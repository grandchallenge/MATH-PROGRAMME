import CMDGCondensedCM4P3DerivedCM5R0RelativeIntegerNatural
import Mathlib.CategoryTheory.Monoidal.Closed.Braided

noncomputable section
set_option backward.isDefEq.respectTransparency false
universe u
open CategoryTheory Limits Opposite MonoidalCategory MonoidalClosed
namespace CMDG.CondensedCM5R0.BreenDeligneProbe
open Classical
open FiniteTorusBoundary IntegerProductBridge RealCircleFiniteCoordinateNaturality
open RealProductProjection

abbrev dualFunctor : Ambient.{u}ᵒᵖ ⥤ Ambient.{u} :=
  MonoidalClosed.internalHom.flip.obj discreteIntegerCoeff

instance dualFunctor_additive : (dualFunctor.{u}).Additive :=
  Functor.additive_of_preserves_binary_products _

abbrev Dual (A : Ambient.{u}) := dualFunctor.obj (op A)
abbrev dualMap {A B : Ambient.{u}} (f : A ⟶ B) : Dual B ⟶ Dual A :=
  dualFunctor.map f.op

theorem dualMap_comp {A B C : Ambient.{u}} (f : A ⟶ B) (g : B ⟶ C) :
    dualMap (f ≫ g) = dualMap g ≫ dualMap f :=
  dualFunctor.map_comp g.op f.op

def scalarUnitIso : discreteIntegerCoeff.{u} ≅ (𝟙_ Ambient.{u}) :=
  (CondensedMod.LocallyConstant.functorIsoDiscrete Coeff).app
    (ModuleCat.of Coeff Coeff) ≪≫
    (Functor.Monoidal.εIso moduleSheafification).symm

def dualScalarIso : Dual discreteIntegerCoeff.{u} ≅ discreteIntegerCoeff.{u} :=
  dualFunctor.mapIso (scalarUnitIso.symm.op) ≪≫ MonoidalClosed.unitIsoSelf discreteIntegerCoeff

theorem integerReindex_coord (I K : Type u) (σ : K → I) (j : K) :
    integerReindex I K σ ≫ (integerFan K).proj j =
      (integerFan I).proj (σ j) := by
  change E.functor.map _ ≫ E.functor.map _ ≫ E.counitIso.hom.app Zdisc =
    E.functor.map _ ≫ E.counitIso.hom.app Zdisc
  rw [← E.functor.map_comp_assoc]
  congr 2

def integerInclusion (I : Type u) (i : I) : discreteIntegerCoeff ⟶ integers I :=
  (integerFanIsLimit I).lift (Fan.mk discreteIntegerCoeff
    (fun j => if i = j then 𝟙 _ else 0))

theorem integerInclusion_coord (I : Type u) (i j : I) :
    integerInclusion I i ≫ (integerFan I).proj j =
      if i = j then 𝟙 _ else 0 :=
  (integerFanIsLimit I).fac _ (Discrete.mk j)

abbrev dualSum (I : Type u) := ∐ (fun _ : I => Dual discreteIntegerCoeff.{u})

def productDualMap (I : Type u) : dualSum I ⟶ Dual (integers I) :=
  Sigma.desc (fun i => dualMap ((integerFan I).proj i))

theorem productDualMap_coord (I : Type u) (i : I) :
    productDualMap I ≫ dualMap (integerInclusion I i) =
      Sigma.π (fun _ : I => Dual discreteIntegerCoeff.{u}) i := by
  apply Sigma.hom_ext
  intro j
  unfold productDualMap
  rw [Sigma.ι_desc_assoc, ← dualMap_comp, integerInclusion_coord]
  by_cases h : i = j
  · subst j
    rw [if_pos rfl, Sigma.ι_π_eq_id]
    exact dualFunctor.map_id _
  · rw [if_neg h,Sigma.ι_π_of_ne _ (Ne.symm h)]
    exact dualFunctor.map_zero _ _

#print axioms productDualMap_coord
end CMDG.CondensedCM5R0.BreenDeligneProbe
