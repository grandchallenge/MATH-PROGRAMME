import CMDGCondensedCM4P3DerivedCM5R0ProbeIndexLocalization
import CMDGCondensedCM4P3DerivedCM5R0FiniteTorusBoundary

/-! The localized free-indexing functor and its effect on the genuine
discrete coefficient and finite integer products. -/
noncomputable section
set_option backward.isDefEq.respectTransparency false
universe u
open CategoryTheory Limits Opposite
open scoped MonoidalCategory
namespace CMDG.CondensedCM5R0.BreenDeligneProbe
open RealProductProjection RealCircleStoneanPresheaf

instance indexedFunctor_additive (P : SetPsh.{u}) : (indexedFunctor P).Additive where
  map_add := by
    intro A B f g
    apply NatTrans.ext
    funext T
    apply Sigma.hom_ext
    intro k
    change Sigma.ι (fun _ : P.obj T => A.obj T) k ≫
      Limits.Sigma.map (fun _ : P.obj T => f.app T + g.app T) =
      Sigma.ι (fun _ : P.obj T => A.obj T) k ≫
        (Limits.Sigma.map (fun _ : P.obj T => f.app T) +
         Limits.Sigma.map (fun _ : P.obj T => g.app T))
    rw [Preadditive.comp_add,Sigma.ι_map,Sigma.ι_map,Sigma.ι_map,Preadditive.add_comp]

abbrev relativeOnSheaf (P : SetPsh.{u}) : Ambient.{u} ⥤ Ambient.{u} :=
  sheafToPresheaf J Mod.{u} ⋙ relativeSheafify P

def relativeLocalizationIso (P : SetPsh.{u}) (A : Psh.{u}) :
    (relativeSheafify P).obj A ≅ (relativeOnSheaf P).obj (moduleSheafification.obj A) := by
  letI := relativeSheafify_isIso_of_W P (toSheafify J A) (J.W_toSheafify A)
  exact asIso ((relativeSheafify P).map (toSheafify J A))

def integerDirectCondensed (I : Type u) : Ambient.{u} := by
  letI : PreservesFiniteProducts (integerPsh I ⋙ CategoryTheory.forget Mod.{u}) := by
    change PreservesFiniteProducts
      (topCatToCondensedSet.obj (TopCat.of (ULift.{u+1,u} (I → ℤ)))).obj
    infer_instance
  apply Condensed.ofSheafForgetCompHaus (integerPsh I)
  change regularTopology.EqualizerCondition
    (topCatToCondensedSet.obj (TopCat.of (ULift.{u+1,u} (I → ℤ)))).obj
  exact Condensed.equalizerCondition _

def integerDirectIso (I : Type u) : integerDirectCondensed I ≅
    (realCircleCondensedSequence I).X₁ := by
  letI : HasLimitsOfSize.{u,u+1} Mod.{u} := hasLimitsOfSizeShrink.{u,u+1,u+1,u} _
  let E := Condensed.StoneanCompHaus.equivalence Mod.{u}
  exact (E.counitIso.app (integerDirectCondensed I)).symm

def relativeIntegerIso (I : Type u) (S : Profinite.{u}) :
    relativeInteger I S ≅
      (relativeOnSheaf (probeSet S)).obj (realCircleCondensedSequence I).X₁ :=
  relativeLocalizationIso (probeSet S) (integerPsh I) ≪≫
    (relativeOnSheaf (probeSet S)).mapIso
      ((sheafificationIso (integerDirectCondensed I)).symm ≪≫ integerDirectIso I)

abbrev constScalar : Psh.{u} :=
  (Functor.const CompHaus.{u}ᵒᵖ).obj (ModuleCat.of Coeff.{u} Coeff.{u})

abbrev oneSet : SetPsh.{u} :=
  (Functor.const CompHaus.{u}ᵒᵖ).obj PUnit.{u+2}

def scalarFreeIso : constScalar.{u} ≅ freeOn.obj oneSet.{u} :=
  NatIso.ofComponents (fun _ => ModuleCat.FreeMonoidal.εIso Coeff.{u}) (by
    intro T U f
    change 𝟙 _ ≫ _ = _ ≫ (Free.map (𝟙 PUnit.{u+2}))
    rw [show Free.map (𝟙 PUnit.{u+2}) = 𝟙 _ from Free.map_id _,Category.id_comp,Category.comp_id])

def productOneIso (P : SetPsh.{u}) : productSet P oneSet.{u} ≅ P :=
  NatIso.ofComponents (fun T => Equiv.toIso (Equiv.prodPUnit (P.obj T))) (by
    intro T U f
    apply ConcreteCategory.hom_ext
    intro x
    rfl)

def relativeScalarFreeIso (P : SetPsh.{u}) :
    (relativeOnSheaf P).obj discreteIntegerCoeff ≅ FFree.obj P :=
  (relativeOnSheaf P).mapIso
      ((CondensedMod.LocallyConstant.functorIsoDiscrete Coeff).app
        (ModuleCat.of Coeff Coeff)) ≪≫
    (relativeLocalizationIso P constScalar).symm ≪≫
    moduleSheafification.mapIso
      ((indexedFunctor P).mapIso scalarFreeIso ≪≫ indexedFreeIso P oneSet) ≪≫
    FFree.mapIso (productOneIso P)

#print axioms relativeIntegerIso
#print axioms relativeScalarFreeIso
end CMDG.CondensedCM5R0.BreenDeligneProbe
