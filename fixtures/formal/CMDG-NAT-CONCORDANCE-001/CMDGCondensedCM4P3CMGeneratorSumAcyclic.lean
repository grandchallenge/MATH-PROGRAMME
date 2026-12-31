import CMDGCondensedCM4P3CMRealSumExt

/-! The actual generator-sum Ext obligation is discharged in all
positive degrees. Ambient abelian closure is conditional ONLY on the
remaining kernel-of-generator-map calculation. -/
noncomputable section
set_option backward.isDefEq.respectTransparency false
open CategoryTheory Limits
open CMDG.CondensedCM5R0
universe u
namespace CM
private noncomputable instance : HasExt.{u+2} CM.Ambient.{u} := HasExt.standard _

theorem generatorSum_solidExt_zero {A : CM.Ambient.{u}} (h : GeneratorSum A)
    (T : Profinite.{u}) (q : ℕ) (e : Abelian.Ext (G T) A (q+1)) : e=0 := by
  obtain ⟨J,U,⟨i⟩⟩ := h
  have hz := solidSource_sum_extPositive_zero U T q (pushExt i.hom (q+1) e)
  have he := congrArg (pushExt i.inv (q+1)) hz
  rw [map_zero,pushExt_comp,Iso.hom_inv_id] at he
  change e.comp (Abelian.Ext.mk₀ (𝟙 _)) (add_zero (q+1)) = 0 at he
  rw [Abelian.Ext.comp_mk₀_id] at he
  exact he

theorem generatorSum_probeExt_zero {A : CM.Ambient.{u}} (h : GeneratorSum A)
    (q : ℕ) : ProbeExtZero A (q+1) := by
  intro T
  exact ⟨generatorSum_freeExt_zero h T q, generatorSum_solidExt_zero h T q⟩

theorem all_solid_acyclic_of_kernelExtThree
    (hker : ∀ {A B : CM.Ambient.{u}} (f : A ⟶ B),
      GeneratorSum A → GeneratorSum B → ProbeExtZero (kernel f) 3)
    (A : CM.Ambient.{u}) (hA : solidObjects A) : ProbeAcyclic A :=
  all_solid_acyclic_of_generator_kernel
    (fun _A hA => ⟨generatorSum_probeExt_zero hA 0,generatorSum_probeExt_zero hA 1⟩)
    hker A hA

theorem solid_cokernels_of_kernelExtThree
    (hker : ∀ {A B : CM.Ambient.{u}} (f : A ⟶ B),
      GeneratorSum A → GeneratorSum B → ProbeExtZero (kernel f) 3) :
    solidObjects.{u}.IsClosedUnderCokernels :=
  solidObjects_cokernels_of_all_acyclic (all_solid_acyclic_of_kernelExtThree hker)

theorem solid_extensions_of_kernelExtThree
    (hker : ∀ {A B : CM.Ambient.{u}} (f : A ⟶ B),
      GeneratorSum A → GeneratorSum B → ProbeExtZero (kernel f) 3) :
    solidObjects.{u}.IsClosedUnderExtensions :=
  solidObjects_extensions_of_all_acyclic (all_solid_acyclic_of_kernelExtThree hker)

abbrev solid_abelian_of_kernelExtThree
    (hker : ∀ {A B : CM.Ambient.{u}} (f : A ⟶ B),
      GeneratorSum A → GeneratorSum B → ProbeExtZero (kernel f) 3) :
    Abelian solidObjects.{u}.FullSubcategory :=
  solid_abelian_of_all_acyclic (all_solid_acyclic_of_kernelExtThree hker)

attribute [local instance] Classical.decEq
variable {J : Type (u+1)} (U : J → Profinite.{u})

/-- Any map from an actual free-solid profinite object into a generator
sum has finite summand support. Compactness is used on its FREE source,
then locality of the target provides uniqueness of extension. -/
theorem solidSource_hom_targetFinite (T : Profinite.{u}) (f : G T ⟶ sumObj U) :
    ∃ s : Finset (Discrete J), f ≫ sumTrunc U s = f := by
  obtain ⟨s,hs⟩ := freeCover_hom_finite U T (𝟙 (F T)) (eta T ≫ f)
  refine ⟨s,?_⟩
  have hsolid : solidObjects (sumObj U) :=
    solid_coproduct _ (fun j => freeSolid_isSolid (U j))
  apply ((isSolid_iff_local _).mp hsolid _ ⟨T⟩).1
  change eta T ≫ (f ≫ sumTrunc U s) = eta T ≫ f
  rw [← Category.assoc,hs]

#print axioms generatorSum_probeExt_zero
#print axioms all_solid_acyclic_of_kernelExtThree
#print axioms solid_abelian_of_kernelExtThree
#print axioms solidSource_hom_targetFinite
end CM
