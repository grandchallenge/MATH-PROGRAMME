import CMDGCondensedCM4P3DerivedCM5R0ProductDualEpi
import Mathlib.Algebra.Category.ModuleCat.Colimits

noncomputable section
set_option backward.isDefEq.respectTransparency false
set_option maxRecDepth 1500
universe u
open CategoryTheory Limits Opposite MonoidalCategory MonoidalClosed
open Classical
namespace CMDG.CondensedCM5R0.BreenDeligneProbe

abbrev scalarFamily (I : Type u) := fun _ : I => discreteIntegerCoeff.{u}
abbrev discreteSum (I : Type u) := (CondensedMod.LocallyConstant.functor Coeff).obj
  (ModuleCat.of Coeff (I →₀ Coeff.{u}))

def discreteSumCofan (I : Type u) : Cofan (scalarFamily I) :=
  Cofan.mk (discreteSum I) (fun i =>
    (CondensedMod.LocallyConstant.functor Coeff).map
      (ModuleCat.ofHom (Finsupp.lsingle i : Coeff →ₗ[Coeff] (I →₀ Coeff.{u}))))

def smallFinsuppCofan (I : Type u) : Cofan (fun _ : I => ModuleCat.of Coeff.{u} Coeff.{u}) :=
  Cofan.mk (ModuleCat.of Coeff.{u} (I →₀ Coeff.{u}))
    (fun i => ModuleCat.ofHom (Finsupp.lsingle i : Coeff.{u} →ₗ[Coeff.{u}] (I →₀ Coeff.{u})))

def smallFinsuppCofanIsColimit (I : Type u) : IsColimit (smallFinsuppCofan I) := by
  let Z := fun _ : I => ModuleCat.of Coeff.{u} Coeff.{u}
  let e := (finsuppLEquivDirectSum Coeff.{u} Coeff.{u} I).symm.toModuleIso
  apply IsColimit.ofIsoColimit (ModuleCat.coproductCoconeIsColimit.{u+1,u,u+1} Z)
  refine Cofan.ext e (fun i => ?_)
  apply ConcreteCategory.hom_ext
  intro a
  exact finsuppLEquivDirectSum_symm_lof _ _ _ i a

def discreteSumCofanIsColimit (I : Type u) : IsColimit (discreteSumCofan I) := by
  let L := CondensedMod.LocallyConstant.functor Coeff.{u}
  letI : L.IsLeftAdjoint := (CondensedMod.LocallyConstant.adjunction Coeff).isLeftAdjoint
  exact (Cofan.isColimitMapCoconeEquiv L _ _).toFun
    (isColimitOfPreserves L (smallFinsuppCofanIsColimit I))

def discreteSumIso (I : Type u) : (∐ scalarFamily I) ≅ discreteSum I :=
  (coproductIsCoproduct (scalarFamily I)).coconePointUniqueUpToIso
    (discreteSumCofanIsColimit I)

def discreteCoordinate (I : Type u) (i : I) : discreteSum I ⟶ discreteIntegerCoeff :=
  (CondensedMod.LocallyConstant.functor Coeff).map
    (ModuleCat.ofHom (Finsupp.lapply i : (I →₀ Coeff) →ₗ[Coeff] Coeff))

theorem discreteSumIso_ι (I : Type u) (i : I) :
    Sigma.ι (scalarFamily I) i ≫ (discreteSumIso I).hom = (discreteSumCofan I).inj i :=
  (coproductIsCoproduct (scalarFamily I)).comp_coconePointUniqueUpToIso_hom
    (discreteSumCofanIsColimit I) (Discrete.mk i)

theorem discreteSumIso_coord (I : Type u) (i : I) :
    (discreteSumIso I).hom ≫ discreteCoordinate I i = Sigma.π (scalarFamily I) i := by
  apply Sigma.hom_ext
  intro j
  rw [← Category.assoc,discreteSumIso_ι]
  let L := CondensedMod.LocallyConstant.functor Coeff.{u}
  change L.map (ModuleCat.ofHom (Finsupp.lsingle j : Coeff.{u} →ₗ[Coeff.{u}] (I →₀ Coeff.{u}))) ≫
    L.map (ModuleCat.ofHom (Finsupp.lapply i : (I →₀ Coeff.{u}) →ₗ[Coeff.{u}] Coeff.{u})) = _
  rw [← L.map_comp]
  by_cases h : j = i
  · subst j
    rw [Sigma.ι_π_eq_id]
    have hh : ModuleCat.ofHom (Finsupp.lsingle i : Coeff.{u} →ₗ[Coeff.{u}] (I →₀ Coeff.{u})) ≫
      ModuleCat.ofHom (Finsupp.lapply i) = 𝟙 _ := by
      apply ConcreteCategory.hom_ext
      intro a
      exact Finsupp.single_eq_same
    rw [hh,L.map_id]
  · rw [Sigma.ι_π_of_ne _ h]
    have hh : ModuleCat.ofHom (Finsupp.lsingle j : Coeff.{u} →ₗ[Coeff.{u}] (I →₀ Coeff.{u})) ≫
      ModuleCat.ofHom (Finsupp.lapply i) = 0 := by
      apply ConcreteCategory.hom_ext
      intro a
      exact Finsupp.single_eq_of_ne (Ne.symm h)
    rw [hh,L.map_zero]

theorem discreteCoordinate_detect (I : Type u) {X : Ambient.{u}}
    (a b : X ⟶ discreteSum I)
    (h : ∀ i, a ≫ discreteCoordinate I i = b ≫ discreteCoordinate I i) : a=b := by
  apply ObjectProperty.hom_ext
  apply NatTrans.ext
  funext U
  apply ConcreteCategory.hom_ext
  intro x
  change (show LocallyConstant U.unop (I →₀ Coeff) from a.hom.app U x) =
    (show LocallyConstant U.unop (I →₀ Coeff) from b.hom.app U x)
  apply LocallyConstant.ext
  intro t
  apply Finsupp.ext
  intro i
  have hh := congrArg (fun f : X ⟶ discreteIntegerCoeff =>
    (show LocallyConstant U.unop Coeff from f.hom.app U x) t) (h i)
  exact hh

theorem scalarSigma_detect (I : Type u) {X : Ambient.{u}}
    (a b : X ⟶ ∐ scalarFamily I)
    (h : ∀ i, a ≫ Sigma.π (scalarFamily I) i = b ≫ Sigma.π (scalarFamily I) i) : a=b := by
  apply (cancel_mono (discreteSumIso I).hom).1
  apply discreteCoordinate_detect
  intro i
  simp only [Category.assoc,discreteSumIso_coord,h]

def dualSumScalarIso (I : Type u) : dualSum I ≅ (∐ scalarFamily I) :=
  Sigma.mapIso (fun _ => dualScalarIso)

theorem dualSumScalarIso_coord (I : Type u) (i : I) :
    (dualSumScalarIso I).hom ≫ Sigma.π (scalarFamily I) i =
      Sigma.π (fun _ : I => Dual discreteIntegerCoeff.{u}) i ≫ dualScalarIso.hom := by
  apply Sigma.hom_ext
  intro j
  change Sigma.ι (fun _ : I => Dual discreteIntegerCoeff.{u}) j ≫
    Limits.Sigma.map (f:=fun _ : I => Dual discreteIntegerCoeff.{u}) (g:=scalarFamily I) (fun _ => dualScalarIso.{u}.hom) ≫ Sigma.π (scalarFamily I) i =
    Sigma.ι (fun _ : I => Dual discreteIntegerCoeff.{u}) j ≫
      Sigma.π (fun _ : I => Dual discreteIntegerCoeff.{u}) i ≫ dualScalarIso.hom
  rw [Sigma.ι_map_assoc,← Category.assoc (Sigma.ι _ j)]
  by_cases h : j = i
  · subst j
    rw [Sigma.ι_π_eq_id,Category.comp_id,Sigma.ι_π_eq_id,Category.id_comp]
  · rw [Sigma.ι_π_of_ne _ h,comp_zero,Sigma.ι_π_of_ne _ h,zero_comp]

theorem dualSigma_detect (I : Type u) {X : Ambient.{u}}
    (a b : X ⟶ dualSum I)
    (h : ∀ i, a ≫ Sigma.π (fun _ : I => Dual discreteIntegerCoeff.{u}) i =
      b ≫ Sigma.π (fun _ : I => Dual discreteIntegerCoeff.{u}) i) : a=b := by
  apply (cancel_mono (dualSumScalarIso I).hom).1
  apply scalarSigma_detect
  intro i
  rw [Category.assoc,Category.assoc,dualSumScalarIso_coord,
    ← Category.assoc,← Category.assoc,h]

theorem productDualMap_mono (I : Type u) : Mono (productDualMap I) := by
  constructor
  intro X a b h
  apply dualSigma_detect
  intro i
  rw [← productDualMap_coord,← Category.assoc,← Category.assoc,h]

theorem productDualMap_isIso (I : Type u) : IsIso (productDualMap I) := by
  letI := productDualMap_epi I
  letI := productDualMap_mono I
  exact isIso_of_mono_of_epi _

#print axioms productDualMap_isIso
end CMDG.CondensedCM5R0.BreenDeligneProbe
