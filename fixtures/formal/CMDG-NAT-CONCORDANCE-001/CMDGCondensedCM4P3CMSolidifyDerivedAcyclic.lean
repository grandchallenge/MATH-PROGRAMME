import CMDGCondensedCM4P3CMSolidMonoidal
import Mathlib.CategoryTheory.Abelian.LeftDerived

/-! Relative Ext acyclicity forces positive derived solidification to vanish.
The splitting used below occurs after reflection, not in the ambient category. -/
noncomputable section
set_option backward.isDefEq.respectTransparency false
set_option maxHeartbeats 200000
open CategoryTheory Limits
open CMDG.CondensedCM5R0
universe u
namespace CM
local instance : solidObjects.{u}.IsClosedUnderCokernels := solid_cokernels_unconditional
local instance : EnoughProjectives CM.Ambient.{u} := ambientEnoughProjectives
local instance : EnoughProjectives Solid.{u} := solid_enoughProjectives
local instance : solidify.{u}.IsLeftAdjoint := solidifyAdjunction.isLeftAdjoint
local instance : solidObjects.{u}.ι.PreservesEpimorphisms := solidInclusion_preservesEpi
local instance : solidify.{u}.Additive :=
  rightExactFunctor_le_additiveFunctor _ _ _ (by
    rw [rightExactFunctor_iff]
    infer_instance)
private noncomputable instance : HasExt.{u+2} CM.Ambient.{u} := HasExt.standard _

theorem solidify_preserves_projective (P : CM.Ambient.{u}) [Projective P] :
    Projective (solidify.obj P) := solidifyAdjunction.map_projective P inferInstance

def SolidifyRelativeAcyclic (A : CM.Ambient.{u}) : Prop :=
  ∀ (B : Solid.{u}) (q : ℕ) (e : Abelian.Ext A B.obj (q+1)), e = 0

theorem solidify_map_shortExact_of_relativeExtOne (S : ShortComplex CM.Ambient.{u})
    (hS : S.ShortExact)
    (h : ∀ (B : Solid.{u}) (e : Abelian.Ext S.X₃ B.obj 1), e = 0) :
    (S.map solidify).ShortExact := by
  let B := solidify.obj S.X₁
  obtain ⟨e,he⟩ := Abelian.Ext.contravariant_sequence_exact₁ hS B.obj
    (Abelian.Ext.mk₀ (solidifyUnit S.X₁)) (show 1+0=1 by rfl) (h B _)
  let g := Abelian.Ext.homEquiv₀ e
  have hg : S.f ≫ g = solidifyUnit S.X₁ := by
    apply Abelian.Ext.homEquiv₀.symm.injective
    change Abelian.Ext.mk₀ _ = Abelian.Ext.mk₀ _
    rw [← Abelian.Ext.mk₀_comp_mk₀, Abelian.Ext.mk₀_homEquiv₀_apply]
    exact he
  let r := (solidifyAdjunction.homEquiv S.X₂ B).symm g
  have hr : solidify.map S.f ≫ r = 𝟙 B := by
    apply (solidifyAdjunction.homEquiv S.X₁ B).injective
    rw [Adjunction.homEquiv_naturality_left]
    rw [show (solidifyAdjunction.homEquiv S.X₂ B) r = g from Equiv.apply_symm_apply _ _]
    rw [hg, Adjunction.homEquiv_unit]
    exact (Category.comp_id _).symm
  letI : Mono (𝟙 B) := ⟨by intros; simpa using ‹_›⟩
  letI : Mono (S.map solidify).f := mono_of_mono_fac hr
  have hc := (S.map solidify).exact_and_epi_g_iff_g_is_cokernel.mpr
    ⟨CokernelCofork.mapIsColimit _ hS.gIsCokernel solidify⟩
  letI : Epi (S.map solidify).g := hc.2
  exact ⟨hc.1⟩

open AcyclicResolution in
def projectiveAsResolution (A : CM.Ambient.{u}) (P : ProjectiveResolution A) :
    Resolution.{u} where
  target := A
  term := P.complex.X
  aug := P.π.f 0
  d := fun n => P.complex.d (n+1) n
  aug_zero := P.complex_d_comp_π_f_zero
  sq_zero := fun n => P.complex.d_comp_d (n+2) (n+1) n
  aug_epi := epi_of_isColimit_cofork P.isColimitCokernelCofork
  aug_exact := ShortComplex.exact_of_g_is_cokernel _ P.isColimitCokernelCofork
  exact := P.exact_succ

open AcyclicResolution in
theorem solidify_relative_tower (R : Resolution.{u}) (h : SolidifyRelativeAcyclic R.target)
    (hp : ∀ n, Projective (R.term n)) : ∀ n, SolidifyRelativeAcyclic (tower R n) := by
  intro n
  induction n with
  | zero => exact h
  | succ n ih =>
    intro B q e
    letI := hp n
    obtain ⟨x,hx⟩ := Abelian.Ext.contravariant_sequence_exact₁
      (seq_shortExact R n) B.obj e (show 1+(q+1)=(q+1)+1 by omega) (ih B (q+1) _)
    rw [Abelian.Ext.eq_zero_of_projective x, Abelian.Ext.comp_zero] at hx
    exact hx.symm

open AcyclicResolution in
theorem solidify_relativeDerived_zero (A : CM.Ambient.{u}) (h : SolidifyRelativeAcyclic A)
    (n : ℕ) : IsZero ((solidify.leftDerived (n+1)).obj A) := by
  let P := projectiveResolution A
  let R := projectiveAsResolution A P
  have ht := solidify_relative_tower R h P.projective
  have hs (k : ℕ) : ((seq R k).map solidify).ShortExact :=
    solidify_map_shortExact_of_relativeExtOne _ (seq_shortExact R k) (fun B => ht k B 0)
  let K := (solidify.mapHomologicalComplex (ComplexShape.down ℕ)).obj P.complex
  apply IsZero.of_iso _ (P.isoLeftDerivedObj solidify (n+1))
  change IsZero (K.homology (n+1))
  rw [← HomologicalComplex.exactAt_iff_isZero_homology]
  apply (HomologicalComplex.exactAt_iff' K (n+2) (n+1) n (by
    simp only [ComplexShape.prev]
    split
    · rename_i h
      exact h.choose_spec.symm
    · rename_i h
      exact False.elim (h ⟨n+2,rfl⟩)) (by simp)).2
  let S := (seq R (n+1)).map solidify
  let a := solidify.map (cover R (n+1))
  let b := solidify.map (inclusion R n)
  letI : Epi a := (hs (n+2)).epi_g
  letI : Mono b := (hs n).mono_f
  have ha : a ≫ S.f = K.d (n+2) (n+1) := by
    change solidify.map (cover R (n+1)) ≫ solidify.map (inclusion R (n+1)) = _
    rw [← Functor.map_comp, cover_inclusion]
    rfl
  have hb : S.g ≫ b = K.d (n+1) n := by
    change solidify.map (cover R n) ≫ solidify.map (inclusion R n) = _
    rw [← Functor.map_comp, cover_inclusion]
    rfl
  let U := ShortComplex.mk (a ≫ S.f) S.g (by simp [Category.assoc, S.zero])
  let φ : U ⟶ S := ShortComplex.Hom.mk a (𝟙 _) (𝟙 _) (by simp [U]) (by simp [U])
  have hU : U.Exact := (ShortComplex.exact_iff_of_epi_of_isIso_of_mono φ).2 (hs (n+1)).exact
  let V := ShortComplex.mk U.f (S.g ≫ b) (by rw [← Category.assoc, U.zero, zero_comp])
  let ψ : U ⟶ V := ShortComplex.Hom.mk (𝟙 _) (𝟙 _) b (by simp [V]) (by simp [U,V])
  have hV : V.Exact := (ShortComplex.exact_iff_of_epi_of_isIso_of_mono ψ).1 hU
  change (ShortComplex.mk (K.d (n+2) (n+1)) (K.d (n+1) n) _).Exact
  let W := ShortComplex.mk (K.d (n+2) (n+1)) (K.d (n+1) n) (K.d_comp_d _ _ _)
  let χ : V ⟶ W := ShortComplex.Hom.mk (𝟙 _) (𝟙 _) (𝟙 _) (by simpa [V,U,W] using ha.symm) (by simpa [V,W] using hb.symm)
  exact (ShortComplex.exact_iff_of_epi_of_isIso_of_mono χ).1 hV

theorem free_solidify_derived_zero (T : Profinite.{u}) (n : ℕ) :
    IsZero ((solidify.leftDerived (n+1)).obj (F T)) :=
  solidify_relativeDerived_zero _ (fun B q => (all_solid_probeExtPositive B.obj B.property q T).1) n

theorem solidFree_solidify_derived_zero (T : Profinite.{u}) (n : ℕ) :
    IsZero ((solidify.leftDerived (n+1)).obj (G T)) :=
  solidify_relativeDerived_zero _ (fun B q => (all_solid_probeExtPositive B.obj B.property q T).2) n

theorem solidProjective_solidify_derived_zero (P : Solid.{u}) (hP : Projective P) (n : ℕ) :
    IsZero ((solidify.leftDerived (n+1)).obj P.obj) :=
  solidify_relativeDerived_zero _ (fun B => solidProjective_relativeExtZero P B hP) n

#print axioms solidify_preserves_projective
#print axioms solidify_map_shortExact_of_relativeExtOne
#print axioms solidify_relativeDerived_zero
#print axioms free_solidify_derived_zero
#print axioms solidFree_solidify_derived_zero
#print axioms solidProjective_solidify_derived_zero
end CM
