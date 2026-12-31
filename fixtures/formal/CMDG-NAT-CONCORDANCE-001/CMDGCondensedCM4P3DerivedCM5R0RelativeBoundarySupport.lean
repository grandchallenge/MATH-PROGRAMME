import CMDGCondensedCM4P3DerivedCM5R0ProbeRelativeUnconditional

/-! The real-circle connecting map respects finite-coordinate restriction
with the arbitrary profinite probe held fixed. -/
noncomputable section
set_option backward.isDefEq.respectTransparency false
universe u
open CategoryTheory Limits Opposite
namespace CMDG.CondensedCM5R0.BreenDeligneProbe
open RealProductProjection RealCircleStoneanPresheaf RealCircleFiniteCoordinateNaturality
open AcyclicResolution

def integerRestrict (I : Type u) (F : Finset I) : integerPsh I ⟶ integerPsh (↥F) where
  app T := ModuleCat.ofHom
    { toFun := fun (g : C(T.unop,ULift.{u+1,u} (I → ℤ))) =>
        (⟨fun t => ⟨fun i => (g t).down i.val⟩,
          continuous_uliftUp.comp (continuous_pi fun i =>
            (continuous_apply i.val).comp (continuous_uliftDown.comp g.continuous))⟩ :
          C(T.unop,ULift.{u+1,u} (↥F → ℤ)))
      map_add' := by intros; rfl
      map_smul' := by intros; rfl }
  naturality := by intros; rfl

def realRestrict (I : Type u) (F : Finset I) : realPsh I ⟶ realPsh (↥F) where
  app T := ModuleCat.ofHom
    { toFun := fun (g : C(T.unop,ULift.{u+1,u} (I → ℝ))) =>
        (⟨fun t => ⟨fun i => (g t).down i.val⟩,
          continuous_uliftUp.comp (continuous_pi fun i =>
            (continuous_apply i.val).comp (continuous_uliftDown.comp g.continuous))⟩ :
          C(T.unop,ULift.{u+1,u} (↥F → ℝ)))
      map_add' := by intros; rfl
      map_smul' := by intros; rfl }
  naturality := by intros; rfl

def pshRealCircleRestrict (I : Type u) (F : Finset I) :
    pshRealCircleSeq I ⟶ pshRealCircleSeq (↥F) where
  τ₁ := integerRestrict I F
  τ₂ := realRestrict I F
  τ₃ := circleRestrict I F
  comm₁₂ := by
    apply NatTrans.ext
    funext T
    apply ConcreteCategory.hom_ext
    intro a
    rfl
  comm₂₃ := by
    apply NatTrans.ext
    funext T
    apply ConcreteCategory.hom_ext
    intro a
    rfl

def relativeSeqRestrict (I : Type u) (S : Profinite.{u}) (F : Finset I) :
    relativeRealCircleSeq I S ⟶ relativeRealCircleSeq (↥F) S :=
  ((relativeSheafify (probeSet S)).mapShortComplex).map
    (pshRealCircleRestrict I F)

abbrev relativeIntegerRestrict (I : Type u) (S : Profinite.{u}) (F : Finset I) :
    relativeInteger I S ⟶ relativeInteger (↥F) S :=
  (relativeSeqRestrict I S F).τ₁

theorem relativeBoundary_natural (I : Type u) (S : Profinite.{u}) (F : Finset I)
    (q : ℕ) (e : Abelian.Ext (relativeInteger (↥F) S) discreteIntegerCoeff q) :
    pb discreteIntegerCoeff (relativeCircleRestrict I S F) (q+1)
        (relativeConnecting (↥F) S q e) =
      relativeConnecting I S q
        (pb discreteIntegerCoeff (relativeIntegerRestrict I S F) q e) := by
  have h := ShortComplex.ShortExact.extClass_naturality
    (relativeRealCircle_shortExact I S) (relativeRealCircle_shortExact (↥F) S)
    (relativeSeqRestrict I S F)
  change (relativeRealCircle_shortExact I S).extClass.comp
      (Abelian.Ext.mk₀ (relativeIntegerRestrict I S F)) (add_zero 1) =
    (Abelian.Ext.mk₀ (relativeCircleRestrict I S F)).comp
      (relativeRealCircle_shortExact (↥F) S).extClass (zero_add 1) at h
  change (Abelian.Ext.mk₀ (relativeCircleRestrict I S F)).comp
      ((relativeRealCircle_shortExact (↥F) S).extClass.comp e (by omega : 1+q=q+1))
        (zero_add (q+1)) =
    (relativeRealCircle_shortExact I S).extClass.comp
      ((Abelian.Ext.mk₀ (relativeIntegerRestrict I S F)).comp e (zero_add q))
        (by omega : 1+q=q+1)
  calc
    _ = ((Abelian.Ext.mk₀ (relativeCircleRestrict I S F)).comp
        (relativeRealCircle_shortExact (↥F) S).extClass (zero_add 1)).comp e (by omega) :=
      (Abelian.Ext.comp_assoc _ _ _ (zero_add 1) (by omega : 1+q=q+1)
        (by omega : 0+1+q=q+1)).symm
    _ = _ := by rw [← h,Abelian.Ext.comp_assoc_of_second_deg_zero]

theorem relativeIntegerHom_finiteSupport (I : Type u) (S : Profinite.{u})
    (s : S) (g : relativeInteger I S ⟶ discreteIntegerCoeff) :
    ∃ F : Finset I, ∃ b : relativeInteger (↥F) S ⟶ discreteIntegerCoeff,
      relativeIntegerRestrict I S F ≫ b = g := by
  let e := relativeConnecting I S 0 (Abelian.Ext.mk₀ g)
  obtain ⟨F,c,hc⟩ := relativeCircle_ext_finiteSupport I S s actualUniversalBD 1 e
  obtain ⟨a,ha⟩ := (relativeBoundaryEquiv_unconditional (↥F) S 0).surjective c
  refine ⟨F,Abelian.Ext.addEquiv₀ a,?_⟩
  apply Abelian.Ext.addEquiv₀.symm.injective
  change Abelian.Ext.mk₀ (relativeIntegerRestrict I S F ≫ Abelian.Ext.addEquiv₀ a) =
    Abelian.Ext.mk₀ g
  rw [← Abelian.Ext.mk₀_comp_mk₀,Abelian.Ext.mk₀_addEquiv₀_apply]
  apply (relativeBoundaryEquiv_unconditional I S 0).injective
  change relativeConnecting I S 0
    (pb discreteIntegerCoeff (relativeIntegerRestrict I S F) 0 a) = e
  rw [← relativeBoundary_natural,show relativeConnecting (↥F) S 0 a = c from ha]
  exact hc

theorem relativeIntegerHom_finiteSupport_all (I : Type u) (S : Profinite.{u})
    (g : relativeInteger I S ⟶ discreteIntegerCoeff) :
    ∃ F : Finset I, ∃ b : relativeInteger (↥F) S ⟶ discreteIntegerCoeff,
      relativeIntegerRestrict I S F ≫ b = g := by
  cases isEmpty_or_nonempty S with
  | inl h =>
    letI := h
    exact ⟨∅,0,(relativeInteger_empty_isZero I S).eq_of_src _ _⟩
  | inr h =>
    exact relativeIntegerHom_finiteSupport I S (Classical.choice h) g

#print axioms relativeBoundary_natural
#print axioms relativeIntegerHom_finiteSupport_all
end CMDG.CondensedCM5R0.BreenDeligneProbe
