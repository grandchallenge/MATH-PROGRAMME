import CMDGCondensedCM4P3DerivedCM5R0InternalDerivedVanishing

noncomputable section
set_option backward.isDefEq.respectTransparency false
universe u
open CategoryTheory Limits MonoidalCategory MonoidalClosed Opposite
namespace CMDG.CondensedCM5R0.BreenDeligneProbe
open RealProductProjection

def freeTensorProductIso (P Q : SetPsh.{u}) :
    FFree.obj P ⊗ FFree.obj Q ≅ FFree.obj (productSet P Q) :=
  (relativeTensorIso P (FFree.obj Q)).symm ≪≫
  (relativeLocalizationIso P (freeOn.obj Q)).symm ≪≫
  moduleSheafification.mapIso (indexedFreeIso P Q)

def probeProductEquiv (P T : Profinite.{u}) (U : CompHaus.{u}ᵒᵖ) :
    (productSet (probeSet P) (probeSet T)).obj U ≃
      (probeSet (Profinite.of (P × T))).obj U where
  toFun z := ⟨CompHausLike.ofHom _
    (⟨fun x => (z.1.down.hom.hom x,z.2.down.hom.hom x),
       z.1.down.hom.hom.continuous.prodMk z.2.down.hom.hom.continuous⟩ :
       C(U.unop,P × T))⟩
  invFun z := (⟨CompHausLike.ofHom _
    (⟨fun x => (z.down.hom.hom x).1,continuous_fst.comp z.down.hom.hom.continuous⟩ :
      C(U.unop,P))⟩,⟨CompHausLike.ofHom _
    (⟨fun x => (z.down.hom.hom x).2,continuous_snd.comp z.down.hom.hom.continuous⟩ :
      C(U.unop,T))⟩)
  left_inv := by
    intro z
    apply Prod.ext <;> apply ULift.ext <;> apply ConcreteCategory.hom_ext <;> intro x <;> rfl
  right_inv := by
    intro z
    apply ULift.ext
    apply ConcreteCategory.hom_ext
    intro x
    rfl

def probeProductIso (P T : Profinite.{u}) :
    productSet (probeSet P) (probeSet T) ≅ probeSet (Profinite.of (P × T)) :=
  NatIso.ofComponents (fun U => Equiv.toIso (probeProductEquiv P T U)) (by
    intro U V f
    apply ConcreteCategory.hom_ext
    intro z
    apply ULift.ext
    apply ConcreteCategory.hom_ext
    intro x
    rfl)

def freeProbeProductIso (P T : Profinite.{u}) :
    freeProbe P ⊗ freeProbe T ≅ freeProbe (Profinite.of (P × T)) :=
  freeTensorProductIso (probeSet P) (probeSet T) ≪≫
    FFree.mapIso (probeProductIso P T)

theorem freeProbeAcyclic (T S : Profinite.{u}) :
    ProbeAcyclic (freeProbe T) (underivedObject S) := by
  intro U q e
  let P := Stonean.toProfinite.obj U
  let i := freeProbeProductIso T P
  have hz := freeProfinite_extPositive_genuineSolid_zero (Profinite.of (T × P)) S q
    ((Abelian.Ext.mk₀ i.inv).comp e (zero_add (q+1)))
  have h := congrArg (fun a => (Abelian.Ext.mk₀ i.hom).comp a (zero_add (q+1))) hz
  rw [Abelian.Ext.mk₀_comp_mk₀_assoc,Iso.hom_inv_id,Abelian.Ext.mk₀_id_comp,Abelian.Ext.comp_zero] at h
  exact h

theorem freeInternalDerived_isZero (T S : Profinite.{u}) (n : ℕ) :
    IsZero ((internalDerived (freeProbe T) (n+1)).obj (underivedObject S)) :=
  internalDerived_isZero_of_probeAcyclic (injectiveResolution (underivedObject S))
    (freeProbe T) (freeProbeAcyclic T S) n

#print axioms freeProbeProductIso
#print axioms freeInternalDerived_isZero
end CMDG.CondensedCM5R0.BreenDeligneProbe
