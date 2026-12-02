import CMDGCondensedCM4P3DerivedCM5R0ProbeScalarReconstruction

noncomputable section
set_option backward.isDefEq.respectTransparency false
universe u
open CategoryTheory Limits Opposite
namespace CMDG.CondensedCM5R0.BreenDeligneProbe

theorem scalarSlice_precomp {P : Profinite.{u}} {A B : Ambient.{u}}
    (h : A ⟶ B) (f : ScalarIndexedHom P B) (p : P) :
    scalarSlice ((indexedFunctor (probeSet P)).map h.hom ≫ f) p = h ≫ scalarSlice f p := by
  apply ObjectProperty.hom_ext
  apply NatTrans.ext
  funext U
  change Sigma.ι (fun _ : (probeSet P).obj U => A.obj.obj U) (constIndex P p U) ≫
    Limits.Sigma.map (fun _ => h.hom.app U) ≫ f.app U =
      h.hom.app U ≫ Sigma.ι (fun _ : (probeSet P).obj U => B.obj.obj U) (constIndex P p U) ≫ f.app U
  rw [Sigma.ι_map_assoc]

abbrev sigmaUnit (T : Profinite.{u}) := (Condensed.profiniteSolidification Coeff).app T

def scalarOrdinaryComparison (T : Profinite.{u}) :
    (underivedObject T ⟶ discreteIntegerCoeff) ≃ (freeProbe T ⟶ discreteIntegerCoeff) :=
  Equiv.ofBijective (fun g => sigmaUnit T ≫ g) (by
    exact (CategoryTheory.isIso_iff_bijective _).mp
      (CondensedMod.IsSolid.isIso_solidification_map (self := CMDG.CondensedCM4P3M.KernelPointBridge.coefficientObject_isSolid_via_pointFunctional) T))

theorem scalarIndexed_precomp_bijective (P T : Profinite.{u}) :
    Function.Bijective (fun f : ScalarIndexedHom P (underivedObject T) =>
      (indexedFunctor (probeSet P)).map (sigmaUnit T).hom ≫ f) := by
  constructor
  · intro f g h
    apply scalarSlice_injective P (underivedObject T)
    funext p
    apply (scalarOrdinaryComparison T).injective
    change sigmaUnit T ≫ scalarSlice f p = sigmaUnit T ≫ scalarSlice g p
    change (indexedFunctor (probeSet P)).map (sigmaUnit T).hom ≫ f =
      (indexedFunctor (probeSet P)).map (sigmaUnit T).hom ≫ g at h
    rw [← scalarSlice_precomp, ← scalarSlice_precomp, h]
  · intro f
    let g : LocallyConstant P (underivedObject T ⟶ discreteIntegerCoeff) :=
      ⟨fun p => (scalarOrdinaryComparison T).symm (scalarSlice f p),
        (freeScalarSlice_locallyConstant f).comp _⟩
    refine ⟨scalarAssemble g, ?_⟩
    apply scalarSlice_injective P (freeProbe T)
    funext p
    change scalarSlice ((indexedFunctor (probeSet P)).map (sigmaUnit T).hom ≫ scalarAssemble g) p =
      scalarSlice f p
    rw [scalarSlice_precomp,scalarAssemble_slice]
    exact (scalarOrdinaryComparison T).apply_symm_apply (scalarSlice f p)

def relativeScalarHomEquiv (P : Profinite.{u}) (A : Ambient.{u}) :
    ((relativeOnSheaf (probeSet P)).obj A ⟶ discreteIntegerCoeff) ≃ ScalarIndexedHom P A :=
  (sheafificationAdjunction J Mod).homEquiv _ _

theorem relativeScalar_precomp_bijective (P T : Profinite.{u}) :
    Function.Bijective (fun f : (relativeOnSheaf (probeSet P)).obj (underivedObject T) ⟶ discreteIntegerCoeff =>
      (relativeOnSheaf (probeSet P)).map (sigmaUnit T) ≫ f) := by
  let e := relativeScalarHomEquiv P (underivedObject T)
  let e' := relativeScalarHomEquiv P (freeProbe T)
  have h (f : (relativeOnSheaf (probeSet P)).obj (underivedObject T) ⟶ discreteIntegerCoeff) :
      e' ((relativeOnSheaf (probeSet P)).map (sigmaUnit T) ≫ f) =
        (indexedFunctor (probeSet P)).map (sigmaUnit T).hom ≫ e f :=
    (sheafificationAdjunction J Mod).homEquiv_naturality_left _ _
  constructor
  · intro f g hfg
    apply e.injective
    apply (scalarIndexed_precomp_bijective P T).1
    change (indexedFunctor (probeSet P)).map (sigmaUnit T).hom ≫ e f =
      (indexedFunctor (probeSet P)).map (sigmaUnit T).hom ≫ e g
    change (relativeOnSheaf (probeSet P)).map (sigmaUnit T) ≫ f =
      (relativeOnSheaf (probeSet P)).map (sigmaUnit T) ≫ g at hfg
    rw [← h,← h,hfg]
  · intro f
    obtain ⟨g,hg⟩ := (scalarIndexed_precomp_bijective P T).2 (e' f)
    refine ⟨e.symm g, e'.injective ?_⟩
    change e' ((relativeOnSheaf (probeSet P)).map (sigmaUnit T) ≫ e.symm g) = e' f
    rw [h,Equiv.apply_symm_apply]
    exact hg

#print axioms scalarIndexed_precomp_bijective
#print axioms relativeScalar_precomp_bijective
end CMDG.CondensedCM5R0.BreenDeligneProbe
