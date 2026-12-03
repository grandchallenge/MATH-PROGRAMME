import CMDGCondensedCM4P3CMSolidCoproduct
import CMDGCondensedCM4P3DerivedCM5R0CanonicalUnitUnconditional
import CMDGCondensedCM4P3DerivedCM5R0ProductExtDetection

noncomputable section
open CategoryTheory Limits
open CMDG.CondensedCM5R0
universe u
namespace CM

private noncomputable instance : HasExt.{u+2} CM.Ambient.{u} := HasExt.standard _

theorem freeSolid_probeAcyclic (S : Profinite.{u}) : ProbeAcyclic (G S) := by
  intro T
  exact ⟨freeProfinite_extPositive_genuineSolid_zero T S 0,
    genuineSolidSource_extPositive_zero_unconditional T S 0⟩

theorem freeSolid_isSolid (S : Profinite.{u}) : solidObjects (G S) :=
  CMDG.CondensedCM4.cm4Target_via_pointFunctional S

theorem product_probeAcyclic {J : Type (u+1)} (Y : J → CM.Ambient.{u})
    (h : ∀ j, ProbeAcyclic (Y j)) : ProbeAcyclic (∏ᶜ Y) := by
  intro T
  exact ⟨product_extPositive_zero Y (F T) 0 (fun j => (h j T).1),
    product_extPositive_zero Y (G T) 0 (fun j => (h j T).2)⟩

theorem solid_extension_freeSolid (T : Profinite.{u}) (S : ShortComplex CM.Ambient.{u})
    (hS : S.ShortExact) (h₁ : S.X₁ = G T) (h₃ : solidObjects S.X₃) :
    solidObjects S.X₂ := by
  apply solid_extension_of_acyclic S hS _ h₃
  · rw [h₁]; exact freeSolid_probeAcyclic T
  · rw [h₁]; exact freeSolid_isSolid T

theorem solid_mono_cokernel_freeSolid (T : Profinite.{u})
    {B : CM.Ambient.{u}} (f : G T ⟶ B) [Mono f] (hB : solidObjects B) :
    solidObjects (cokernel f) :=
  solid_mono_cokernel_of_acyclic f (freeSolid_isSolid T) hB (freeSolid_probeAcyclic T)

abbrev solidGeneratorFamily (A : CM.Ambient.{u}) (j : generatorIndex A) :=
  G (Stonean.toProfinite.obj j.1)

def extendGen (A : CM.Ambient.{u}) (hA : solidObjects A) (j : generatorIndex A) :
    solidGeneratorFamily A j ⟶ A :=
  (Equiv.ofBijective _ ((isSolid_iff_local A).mp hA _ ⟨Stonean.toProfinite.obj j.1⟩)).symm j.2

theorem extendGen_fac (A : CM.Ambient.{u}) (hA : solidObjects A) (j : generatorIndex A) :
    eta (Stonean.toProfinite.obj j.1) ≫ extendGen A hA j = j.2 :=
  (Equiv.ofBijective _ ((isSolid_iff_local A).mp hA _ ⟨Stonean.toProfinite.obj j.1⟩)).apply_symm_apply j.2

def solidGeneratorCover (A : CM.Ambient.{u}) (hA : solidObjects A) :
    (∐ solidGeneratorFamily A) ⟶ A :=
  Sigma.desc (extendGen A hA)

theorem solidGeneratorCover_epi (A : CM.Ambient.{u}) (hA : solidObjects A) :
    Epi (solidGeneratorCover A hA) := by
  let p : (∐ generatorFamily A) ⟶ ∐ solidGeneratorFamily A :=
    Sigma.desc (fun j => eta (Stonean.toProfinite.obj j.1) ≫ Sigma.ι (solidGeneratorFamily A) j)
  have hp : p ≫ solidGeneratorCover A hA = generatorCover A := by
    apply Sigma.hom_ext
    intro j
    simp [p, solidGeneratorCover, generatorCover, extendGen_fac]
  letI := generatorCover_epi A
  exact epi_of_epi_fac hp

theorem solidGeneratorSource_solid (A : CM.Ambient.{u}) :
    solidObjects (∐ solidGeneratorFamily A) :=
  solid_coproduct _ (fun j => freeSolid_isSolid (Stonean.toProfinite.obj j.1))

abbrev solidRelations (A : CM.Ambient.{u}) (hA : solidObjects A) :=
  kernel (solidGeneratorCover A hA)

theorem solidRelations_solid (A : CM.Ambient.{u}) (hA : solidObjects A) :
    solidObjects (solidRelations A hA) :=
  solidObjects.prop_kernel _ (solidGeneratorSource_solid A) hA

def solidPresentationMap (A : CM.Ambient.{u}) (hA : solidObjects A) :
    (∐ solidGeneratorFamily (solidRelations A hA)) ⟶ ∐ solidGeneratorFamily A :=
  solidGeneratorCover _ (solidRelations_solid A hA) ≫ kernel.ι (solidGeneratorCover A hA)

theorem solidPresentation_exact (A : CM.Ambient.{u}) (hA : solidObjects A) :
    (ShortComplex.mk (solidPresentationMap A hA) (solidGeneratorCover A hA)
      (by simp [solidPresentationMap])).Exact := by
  letI := solidGeneratorCover_epi _ (solidRelations_solid A hA)
  apply (ShortComplex.exact_iff_epi_kernel_lift _).mpr
  convert (solidGeneratorCover_epi _ (solidRelations_solid A hA)) using 1
  apply (cancel_mono (kernel.ι (solidGeneratorCover A hA))).1
  simp [solidPresentationMap]

/-- Two target-side dimension shifts reduce the closure theorem to degrees
one and two on generator sums and degree three on kernels of their maps. -/
def GeneratorSum (A : CM.Ambient.{u}) : Prop :=
  ∃ (J : Type (u+1)) (T : J → Profinite.{u}), Nonempty (A ≅ ∐ (fun j => G (T j)))

theorem generatorSource_isSum (A : CM.Ambient.{u}) :
    GeneratorSum (∐ solidGeneratorFamily A) :=
  ⟨generatorIndex A, fun j => Stonean.toProfinite.obj j.1, ⟨Iso.refl _⟩⟩

def ProbeExtZero (A : CM.Ambient.{u}) (n : ℕ) : Prop :=
  ∀ T : Profinite.{u}, (∀ e : Abelian.Ext (F T) A n, e = 0) ∧
    (∀ e : Abelian.Ext (G T) A n, e = 0)

theorem probeExtZero_shift (S : ShortComplex CM.Ambient.{u}) (hS : S.ShortExact)
    (n : ℕ) (hm : ProbeExtZero S.X₂ n) (hl : ProbeExtZero S.X₁ (n+1)) :
    ProbeExtZero S.X₃ n := by
  intro T
  constructor
  · intro e
    obtain ⟨b,hb⟩ := Abelian.Ext.covariant_sequence_exact₃ (F T) hS e rfl
      ((hl T).1 _)
    rw [(hm T).1 b, Abelian.Ext.zero_comp] at hb
    exact hb.symm
  · intro e
    obtain ⟨b,hb⟩ := Abelian.Ext.covariant_sequence_exact₃ (G T) hS e rfl
      ((hl T).2 _)
    rw [(hm T).2 b, Abelian.Ext.zero_comp] at hb
    exact hb.symm

theorem probeExtZero_of_iso {A B : CM.Ambient.{u}} (i : A ≅ B) (n : ℕ)
    (h : ProbeExtZero A n) : ProbeExtZero B n := by
  intro T
  constructor
  · intro e
    have hz := (h T).1 (e.comp (Abelian.Ext.mk₀ i.inv) (add_zero n))
    have he : (e.comp (Abelian.Ext.mk₀ i.inv) (add_zero n)).comp
        (Abelian.Ext.mk₀ i.hom) (add_zero n) = e := by
      rw [Abelian.Ext.comp_assoc_of_third_deg_zero, Abelian.Ext.mk₀_comp_mk₀,
        i.inv_hom_id, Abelian.Ext.comp_mk₀_id]
    rw [hz, Abelian.Ext.zero_comp] at he
    exact he.symm
  · intro e
    have hz := (h T).2 (e.comp (Abelian.Ext.mk₀ i.inv) (add_zero n))
    have he : (e.comp (Abelian.Ext.mk₀ i.inv) (add_zero n)).comp
        (Abelian.Ext.mk₀ i.hom) (add_zero n) = e := by
      rw [Abelian.Ext.comp_assoc_of_third_deg_zero, Abelian.Ext.mk₀_comp_mk₀,
        i.inv_hom_id, Abelian.Ext.comp_mk₀_id]
    rw [hz, Abelian.Ext.zero_comp] at he
    exact he.symm

theorem all_solid_acyclic_of_generator_kernel
    (hsum : ∀ A : CM.Ambient.{u}, GeneratorSum A → ProbeExtZero A 1 ∧ ProbeExtZero A 2)
    (hker : ∀ {A B : CM.Ambient.{u}} (f : A ⟶ B),
      GeneratorSum A → GeneratorSum B → ProbeExtZero (kernel f) 3)
    (A : CM.Ambient.{u}) (hA : solidObjects A) : ProbeAcyclic A := by
  let p := solidGeneratorCover A hA
  let K := solidRelations A hA
  let q := solidGeneratorCover K (solidRelations_solid A hA)
  letI : Epi p := solidGeneratorCover_epi A hA
  letI : Epi q := solidGeneratorCover_epi K (solidRelations_solid A hA)
  letI : Epi (ShortComplex.kernelSequence q).g := inferInstanceAs (Epi q)
  letI : Epi (ShortComplex.kernelSequence p).g := inferInstanceAs (Epi p)
  have hp : ProbeExtZero (∐ solidGeneratorFamily A) 1 :=
    (hsum _ (generatorSource_isSum A)).1
  have hq : ProbeExtZero (∐ solidGeneratorFamily K) 2 :=
    (hsum _ (generatorSource_isSum K)).2
  have hk : ProbeExtZero (kernel q) 3 :=
    probeExtZero_of_iso (kernelCompMono q (kernel.ι p)) 3
      (hker (q ≫ kernel.ι p) (generatorSource_isSum K) (generatorSource_isSum A))
  have hk2 : ProbeExtZero K 2 :=
    probeExtZero_shift (ShortComplex.kernelSequence q)
      (ShortComplex.ShortExact.mk (ShortComplex.kernelSequence_exact q)) 2 hq hk
  exact probeExtZero_shift (ShortComplex.kernelSequence p)
    (ShortComplex.ShortExact.mk (ShortComplex.kernelSequence_exact p)) 1 hp hk2

theorem generatorSum_freeExt_zero {A : CM.Ambient.{u}} (h : GeneratorSum A)
    (T : Profinite.{u}) (q : ℕ) (e : Abelian.Ext (F T) A (q+1)) : e=0 := by
  obtain ⟨J,U,⟨i⟩⟩ := h
  have hz := (freeAndSyzygy_extPositive_sumG_zero U q).1 T
    (e.comp (Abelian.Ext.mk₀ i.hom) (add_zero (q+1)))
  have he : (e.comp (Abelian.Ext.mk₀ i.hom) (add_zero (q+1))).comp
      (Abelian.Ext.mk₀ i.inv) (add_zero (q+1)) = e := by
    rw [Abelian.Ext.comp_assoc_of_third_deg_zero, Abelian.Ext.mk₀_comp_mk₀,
      i.hom_inv_id, Abelian.Ext.comp_mk₀_id]
  rw [hz, Abelian.Ext.zero_comp] at he
  exact he.symm

/-- Sharpened reduction: free-source Ext on generator sums is proved,
so only solid-source Ext on sums and the kernel Ext test remain. -/
theorem all_solid_acyclic_of_solidSource_and_kernel
    (hsum : ∀ A : CM.Ambient.{u}, GeneratorSum A → ∀ T : Profinite.{u},
      (∀ e : Abelian.Ext (G T) A 1, e=0) ∧ (∀ e : Abelian.Ext (G T) A 2, e=0))
    (hker : ∀ {A B : CM.Ambient.{u}} (f : A ⟶ B),
      GeneratorSum A → GeneratorSum B → ProbeExtZero (kernel f) 3)
    (A : CM.Ambient.{u}) (hA : solidObjects A) : ProbeAcyclic A := by
  apply all_solid_acyclic_of_generator_kernel _ hker A hA
  intro B hB
  exact ⟨fun T => ⟨generatorSum_freeExt_zero hB T 0, (hsum B hB T).1⟩,
    fun T => ⟨generatorSum_freeExt_zero hB T 1, (hsum B hB T).2⟩⟩

#print axioms generatorSum_freeExt_zero
#print axioms all_solid_acyclic_of_solidSource_and_kernel
#print axioms all_solid_acyclic_of_generator_kernel
#print axioms freeSolid_probeAcyclic
#print axioms solid_extension_freeSolid
#print axioms solid_mono_cokernel_freeSolid
#print axioms solidPresentation_exact
end CM
