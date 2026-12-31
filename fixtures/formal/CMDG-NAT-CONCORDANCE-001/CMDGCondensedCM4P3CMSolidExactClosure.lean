import CMDGCondensedCM4P3CMSolidLocal
import Mathlib.Algebra.Homology.DerivedCategory.Ext.ExactSequences
import Mathlib.CategoryTheory.Abelian.Subcategory
import Mathlib.CategoryTheory.ObjectProperty.Extensions

/-! Exact-sequence criterion for ambient solid closure.
The Ext hypothesis is explicit; no arbitrary-solid acyclicity is assumed. -/
noncomputable section
open CategoryTheory Limits ZeroObject
universe u v w t
namespace CM
section Abstract
variable {C : Type u} [Category.{v} C] [Abelian C] [HasExt.{w} C]

theorem hom_lift_of_extOne_zero (S : ShortComplex C) (hS : S.ShortExact)
    (P : C) (h : ∀ e : Abelian.Ext P S.X₁ 1, e = 0) (g : P ⟶ S.X₃) :
    ∃ b : P ⟶ S.X₂, b ≫ S.g = g := by
  obtain ⟨b, hb⟩ := Abelian.Ext.covariant_sequence_exact₃ P hS
    (Abelian.Ext.mk₀ g) (show 0 + 1 = 1 by rfl) (h _)
  refine ⟨Abelian.Ext.homEquiv₀ b, ?_⟩
  apply Abelian.Ext.homEquiv₀.symm.injective
  change Abelian.Ext.mk₀ _ = Abelian.Ext.mk₀ _
  rw [← Abelian.Ext.mk₀_comp_mk₀, Abelian.Ext.mk₀_homEquiv₀_apply]
  exact hb

omit [HasExt C] in
private theorem local_middle {P Q : C} (f : P ⟶ Q)
    (S : ShortComplex C) (hS : S.ShortExact)
    (h₁ : Function.Bijective (fun g : Q ⟶ S.X₁ => f ≫ g))
    (h₃ : Function.Bijective (fun g : Q ⟶ S.X₃ => f ≫ g))
    (hl : ∀ g : Q ⟶ S.X₃, ∃ b : Q ⟶ S.X₂, b ≫ S.g = g) :
    Function.Bijective (fun g : Q ⟶ S.X₂ => f ≫ g) := by
  letI := hS.mono_f
  constructor
  · intro a b hab
    change f ≫ a = f ≫ b at hab
    have h : (a-b) ≫ S.g = 0 := by
      rw [Preadditive.sub_comp, sub_eq_zero]
      apply h₃.1
      simpa only [Category.assoc] using congrArg (fun x => x ≫ S.g) hab
    let d := hS.exact.lift (a-b) h
    have hd : d ≫ S.f = a-b := hS.exact.lift_f _ _
    have he : f ≫ d = 0 := by
      apply (cancel_mono S.f).1
      rw [Category.assoc, hd, Preadditive.comp_sub, hab, sub_self, zero_comp]
    have hz : d = 0 := h₁.1 (by simpa using he)
    rw [hz, zero_comp] at hd
    exact sub_eq_zero.mp hd.symm
  · intro a
    obtain ⟨c, hc⟩ := h₃.2 (a ≫ S.g)
    change f ≫ c = a ≫ S.g at hc
    obtain ⟨b, hb⟩ := hl c
    have h : (a - f ≫ b) ≫ S.g = 0 := by
      rw [Preadditive.sub_comp, Category.assoc, hb, hc, sub_self]
    let d := hS.exact.lift (a - f ≫ b) h
    obtain ⟨e, he⟩ := h₁.2 d
    change f ≫ e = d at he
    refine ⟨b + e ≫ S.f, ?_⟩
    change f ≫ (b + e ≫ S.f) = a
    rw [Preadditive.comp_add, ← Category.assoc, he, hS.exact.lift_f]
    abel

omit [HasExt C] in
private theorem local_quotient {P Q : C} (f : P ⟶ Q)
    (S : ShortComplex C) (hS : S.ShortExact)
    (h₁ : Function.Bijective (fun g : Q ⟶ S.X₁ => f ≫ g))
    (h₂ : Function.Bijective (fun g : Q ⟶ S.X₂ => f ≫ g))
    (hlP : ∀ g : P ⟶ S.X₃, ∃ b : P ⟶ S.X₂, b ≫ S.g = g)
    (hlQ : ∀ g : Q ⟶ S.X₃, ∃ b : Q ⟶ S.X₂, b ≫ S.g = g) :
    Function.Bijective (fun g : Q ⟶ S.X₃ => f ≫ g) := by
  letI := hS.mono_f
  constructor
  · intro a b hab
    change f ≫ a = f ≫ b at hab
    obtain ⟨c,hc⟩ := hlQ a
    obtain ⟨d,hd⟩ := hlQ b
    have h : (f ≫ (c-d)) ≫ S.g = 0 := by
      rw [Preadditive.comp_sub, Preadditive.sub_comp, Category.assoc, Category.assoc,
        hc, hd, hab, sub_self]
    let e := hS.exact.lift (f ≫ (c-d)) h
    obtain ⟨k,hk⟩ := h₁.2 e
    change f ≫ k = e at hk
    have hh : c-d = k ≫ S.f := h₂.1 (by
      change f ≫ (c-d) = f ≫ k ≫ S.f
      rw [← Category.assoc,hk,hS.exact.lift_f])
    have hz : a-b = 0 := by
      rw [← hc, ← hd, ← Preadditive.sub_comp, hh, Category.assoc, S.zero, comp_zero]
    exact sub_eq_zero.mp hz
  · intro a
    obtain ⟨b,hb⟩ := hlP a
    obtain ⟨c,hc⟩ := h₂.2 b
    change f ≫ c = b at hc
    refine ⟨c ≫ S.g, ?_⟩
    change f ≫ (c ≫ S.g) = a
    rw [← Category.assoc,hc,hb]
end Abstract

private noncomputable instance : HasExt.{u+2} Ambient.{u} := HasExt.standard _

abbrev F (T : Profinite.{u}) := (Condensed.profiniteFree ZLift).obj T
abbrev G (T : Profinite.{u}) := (Condensed.profiniteSolid ZLift).obj T
abbrev eta (T : Profinite.{u}) := (Condensed.profiniteSolidification ZLift).app T

def ProbeAcyclic (A : Ambient.{u}) : Prop :=
  ∀ T : Profinite.{u}, (∀ e : Abelian.Ext (F T) A 1, e = 0) ∧
    (∀ e : Abelian.Ext (G T) A 1, e = 0)

theorem solid_extension_of_acyclic (S : ShortComplex Ambient.{u})
    (hS : S.ShortExact) (h₁ : solidObjects S.X₁) (h₃ : solidObjects S.X₃)
    (ha : ProbeAcyclic S.X₁) : solidObjects S.X₂ := by
  apply (isSolid_iff_local S.X₂).mpr
  intro X Y f hf
  cases hf with
  | mk T =>
    exact local_middle (eta T) S hS
      ((isSolid_iff_local S.X₁).mp h₁ _ ⟨T⟩)
      ((isSolid_iff_local S.X₃).mp h₃ _ ⟨T⟩)
      (hom_lift_of_extOne_zero S hS (G T) (ha T).2)

theorem solid_quotient_of_acyclic (S : ShortComplex Ambient.{u})
    (hS : S.ShortExact) (h₁ : solidObjects S.X₁) (h₂ : solidObjects S.X₂)
    (ha : ProbeAcyclic S.X₁) : solidObjects S.X₃ := by
  apply (isSolid_iff_local S.X₃).mpr
  intro X Y f hf
  cases hf with
  | mk T =>
    exact local_quotient (eta T) S hS
      ((isSolid_iff_local S.X₁).mp h₁ _ ⟨T⟩)
      ((isSolid_iff_local S.X₂).mp h₂ _ ⟨T⟩)
      (hom_lift_of_extOne_zero S hS (F T) (ha T).1)
      (hom_lift_of_extOne_zero S hS (G T) (ha T).2)

instance solidObjects_closedUnderIso : solidObjects.{u}.IsClosedUnderIsomorphisms := by
  rw [solidObjects_eq_local]
  infer_instance

instance solidObjects_containsZero : solidObjects.{u}.ContainsZero where
  exists_zero := ⟨0, isZero_zero _, by
    apply (isSolid_iff_local _).mpr
    intro X Y f hf
    constructor
    · intro a b _
      exact (isZero_zero Ambient).eq_of_tgt a b
    · intro g
      exact ⟨0, (isZero_zero Ambient).eq_of_tgt _ _⟩⟩

instance solidObjects_finiteProducts : solidObjects.{u}.IsClosedUnderFiniteProducts where
  isClosedUnderLimitsOfShape J _ := by infer_instance

instance solidObjects_kernels : solidObjects.{u}.IsClosedUnderKernels where
  kernels_le := by
    rintro X ⟨f,k,hk,hf⟩
    exact solidObjects.prop_of_isLimit hk (fun j => by
      cases j
      · exact hf.1
      · exact hf.2)

theorem solid_mono_cokernel_of_acyclic {A B : Ambient.{u}} (f : A ⟶ B) [Mono f]
    (hA : solidObjects A) (hB : solidObjects B) (ha : ProbeAcyclic A) :
    solidObjects (cokernel f) := by
  letI : Mono (ShortComplex.cokernelSequence f).f := inferInstanceAs (Mono f)
  exact solid_quotient_of_acyclic (ShortComplex.cokernelSequence f)
    (ShortComplex.ShortExact.mk (ShortComplex.cokernelSequence_exact f)) hA hB ha

theorem solid_cokernel_of_all_acyclic
    (h : ∀ A : Ambient.{u}, solidObjects A → ProbeAcyclic A)
    {A B : Ambient.{u}} (f : A ⟶ B) (hA : solidObjects A) (hB : solidObjects B) :
    solidObjects (cokernel f) := by
  let g := Limits.factorThruImage f
  have hk : solidObjects (kernel g) := by
    exact solidObjects.prop_of_iso (kernelFactorThruImage f).symm
      (solidObjects.prop_kernel f hA hB)
  letI : Epi (ShortComplex.kernelSequence g).g := inferInstanceAs (Epi (Limits.factorThruImage f))
  have hi : solidObjects (Limits.image f) := by
    apply solid_quotient_of_acyclic (ShortComplex.kernelSequence g)
      (ShortComplex.ShortExact.mk (ShortComplex.kernelSequence_exact g)) hk hA
    exact h _ hk
  have hq := solid_mono_cokernel_of_acyclic (Limits.image.ι f) hi hB (h _ hi)
  exact solidObjects.prop_of_iso
    ((cokernelImageι f)) hq

theorem solidObjects_cokernels_of_all_acyclic
    (h : ∀ A : Ambient.{u}, solidObjects A → ProbeAcyclic A) :
    solidObjects.{u}.IsClosedUnderCokernels where
  cokernels_le := by
    rintro X ⟨f,k,hk,hf⟩
    exact solidObjects.prop_of_iso
      (IsColimit.coconePointUniqueUpToIso (cokernelIsCokernel f) hk)
      (solid_cokernel_of_all_acyclic h f hf.1 hf.2)

theorem solidObjects_extensions_of_all_acyclic
    (h : ∀ A : Ambient.{u}, solidObjects A → ProbeAcyclic A) :
    solidObjects.{u}.IsClosedUnderExtensions where
  prop_X₂_of_shortExact hS h₁ h₃ := solid_extension_of_acyclic _ hS h₁ h₃ (h _ h₁)

abbrev solid_abelian_of_all_acyclic
    (h : ∀ A : Ambient.{u}, solidObjects A → ProbeAcyclic A) :
    Abelian solidObjects.{u}.FullSubcategory := by
  letI := solidObjects_cokernels_of_all_acyclic h
  infer_instance

#print axioms solid_cokernel_of_all_acyclic
#print axioms solidObjects_extensions_of_all_acyclic
#print axioms solid_abelian_of_all_acyclic
#print axioms solid_extension_of_acyclic
#print axioms solid_quotient_of_acyclic
end CM
