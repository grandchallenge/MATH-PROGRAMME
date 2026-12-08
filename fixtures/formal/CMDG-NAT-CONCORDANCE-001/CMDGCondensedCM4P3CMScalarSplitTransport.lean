import CMDGCondensedCM4P3CMIntegralSubmoduleFree
import Mathlib.Algebra.Module.Projective
import Mathlib.Algebra.BigOperators.Finsupp.Basic
import Mathlib.CategoryTheory.Preadditive.Basic
import Mathlib.CategoryTheory.Limits.Shapes.Products
import Mathlib.CategoryTheory.Limits.Shapes.Kernels

/-! A split scalar differential preserves all row-finite integer relations.
No projectivity of the arithmetic presentation or splitting of its kernel
is required. -/
noncomputable section
universe u v w
namespace CM
section Algebra
variable {X Y Z D : Type*} [AddCommGroup X] [AddCommGroup Y]
  [AddCommGroup Z] [AddCommGroup D]

/-- The exact scalar differential admits a linear primitive when its
cocycles are projective over the integers. -/
theorem scalarPrimitive_exists (d : X →ₗ[ℤ] Y) (e : Y →ₗ[ℤ] Z)
    (h : LinearMap.range d = LinearMap.ker e)
    [Module.Projective ℤ (LinearMap.ker e)] :
    ∃ s : LinearMap.ker e →ₗ[ℤ] X,
      ∀ c : LinearMap.ker e, d (s c) = c.val := by
  let b : X →ₗ[ℤ] LinearMap.ker e := d.codRestrict _ (fun x => by
    rw [← h]
    exact ⟨x,rfl⟩)
  have hb : Function.Surjective b := by
    intro y
    have hy : y.val ∈ LinearMap.range d := h.symm ▸ y.property
    obtain ⟨x,hx⟩ := hy
    exact ⟨x,Subtype.ext hx⟩
  obtain ⟨s,hs⟩ := b.exists_rightInverse_of_surjective
    (LinearMap.range_eq_top.mpr hb)
  refine ⟨s,fun c => ?_⟩
  exact congrArg Subtype.val (DFunLike.congr_fun hs c)

/-- Exactness survives mapping out of ANY abelian group, not just a
projective one, provided the scalar differential has a linear primitive. -/
theorem scalarPrimitive_hom_exact (d : X →ₗ[ℤ] Y) (e : Y →ₗ[ℤ] Z)
    (h : LinearMap.range d = LinearMap.ker e)
    [Module.Projective ℤ (LinearMap.ker e)]
    (g : D →ₗ[ℤ] Y) (hg : e.comp g = 0) :
    ∃ f : D →ₗ[ℤ] X, d.comp f = g := by
  obtain ⟨s,hs⟩ := scalarPrimitive_exists d e h
  let k : D →ₗ[ℤ] LinearMap.ker e := g.codRestrict _ (fun x => by
    change e (g x) = 0
    exact DFunLike.congr_fun hg x)
  refine ⟨s.comp k,?_⟩
  ext x
  exact hs (k x)

/-- More directly, the same primitive preserves every finite integer
row relation, even over arbitrary coordinate sets. -/
theorem scalarPrimitive_rows_exact {I J : Type*}
    (d : X →ₗ[ℤ] Y) (e : Y →ₗ[ℤ] Z)
    (h : LinearMap.range d = LinearMap.ker e)
    [Module.Projective ℤ (LinearMap.ker e)]
    (a : J → I →₀ ℤ) (g : I → LinearMap.ker e)
    (hg : ∀ j, ∑ i ∈ (a j).support, a j i • g i = 0) :
    ∃ f : I → X,
      (∀ i, d (f i) = (g i).val) ∧
      (∀ j, ∑ i ∈ (a j).support, a j i • f i = 0) := by
  obtain ⟨s,hs⟩ := scalarPrimitive_exists d e h
  refine ⟨fun i => s (g i),fun i => hs (g i),?_⟩
  intro j
  have hh := congrArg s (hg j)
  simpa only [map_sum,map_smul,map_zero] using hh

/-- No condition on D, and no bound on the rank of Y. -/
theorem scalarFree_hom_exact [Module.Free ℤ Y]
    (d : X →ₗ[ℤ] Y) (e : Y →ₗ[ℤ] Z)
    (h : LinearMap.range d = LinearMap.ker e)
    (g : D →ₗ[ℤ] Y) (hg : e.comp g = 0) :
    ∃ f : D →ₗ[ℤ] X, d.comp f = g := by
  letI := integralFree_submodule_free (LinearMap.ker e)
  exact scalarPrimitive_hom_exact d e h g hg

theorem scalarFree_rows_exact {I J : Type*} [Module.Free ℤ Y]
    (d : X →ₗ[ℤ] Y) (e : Y →ₗ[ℤ] Z)
    (h : LinearMap.range d = LinearMap.ker e)
    (a : J → I →₀ ℤ) (g : I → LinearMap.ker e)
    (hg : ∀ j, ∑ i ∈ (a j).support, a j i • g i = 0) :
    ∃ f : I → X,
      (∀ i, d (f i) = (g i).val) ∧
      (∀ j, ∑ i ∈ (a j).support, a j i • f i = 0) := by
  letI := integralFree_submodule_free (LinearMap.ker e)
  exact scalarPrimitive_rows_exact d e h a g hg

end Algebra
#print axioms scalarPrimitive_exists
#print axioms scalarPrimitive_hom_exact
#print axioms scalarPrimitive_rows_exact
#print axioms scalarFree_hom_exact
#print axioms scalarFree_rows_exact

section Categorical
open CategoryTheory Limits
variable {C : Type u} [Category.{v} C] [Preadditive C] [HasKernels C]
variable (Z₀ : C) {I J : Type w}
variable [HasProduct (fun _ : I => Z₀)] [HasProduct (fun _ : J => Z₀)]

/-- A scalar additive extension operator lifts morphisms into actual
categorical kernels of row-finite maps between coefficient products. -/
theorem rowKernel_hom_extends
    (a : J → I →₀ ℤ)
    (f : (∏ᶜ fun _ : I => Z₀) ⟶ (∏ᶜ fun _ : J => Z₀))
    (hf : ∀ j, f ≫ Pi.π (fun _ : J => Z₀) j =
      ∑ i ∈ (a j).support, a j i • Pi.π (fun _ : I => Z₀) i)
    {P Q : C} (ι : Q ⟶ P) (s : (Q ⟶ Z₀) →+ (P ⟶ Z₀))
    (hs : ∀ g, ι ≫ s g = g) (g : Q ⟶ kernel f) :
    ∃ b : P ⟶ kernel f, ι ≫ b = g := by
  let c (i : I) := g ≫ kernel.ι f ≫ Pi.π (fun _ : I => Z₀) i
  let h : P ⟶ (∏ᶜ fun _ : I => Z₀) := Pi.lift (fun i => s (c i))
  have hc (j : J) : ∑ i ∈ (a j).support, a j i • c i = 0 := by
    have hh : (g ≫ kernel.ι f) ≫ f ≫ Pi.π (fun _ : J => Z₀) j = 0 := by
      simp [Category.assoc]
    rw [hf,Preadditive.comp_sum] at hh
    simpa only [Preadditive.comp_zsmul,Category.assoc,c] using hh
  have hh : h ≫ f = 0 := by
    apply Pi.hom_ext
    intro j
    rw [Category.assoc,hf,zero_comp,Preadditive.comp_sum]
    simp only [Preadditive.comp_zsmul,h,Pi.lift_π]
    simpa only [map_sum,map_zsmul,map_zero] using congrArg s (hc j)
  refine ⟨kernel.lift f h hh,?_⟩
  apply (cancel_mono (kernel.ι f)).1
  rw [Category.assoc,kernel.lift_ι]
  apply Pi.hom_ext
  intro i
  rw [Category.assoc]
  rw [Category.assoc g]
  change ι ≫ h ≫ Pi.π (fun _ : I => Z₀) i = c i
  rw [show h ≫ Pi.π (fun _ : I => Z₀) i = s (c i) from Pi.lift_π _ _]
  exact hs _
/-- A scalar extension map that is surjective splits when its target
embeds in a free integral module; no finite rank restriction. -/
theorem rowKernel_hom_extends_of_free
    (a : J → I →₀ ℤ)
    (f : (∏ᶜ fun _ : I => Z₀) ⟶ (∏ᶜ fun _ : J => Z₀))
    (hf : ∀ j, f ≫ Pi.π (fun _ : J => Z₀) j =
      ∑ i ∈ (a j).support, a j i • Pi.π (fun _ : I => Z₀) i)
    {P Q : C} (ι : Q ⟶ P)
    [Module.Free ℤ (Q ⟶ Z₀)]
    (hext : ∀ g : Q ⟶ Z₀, ∃ b : P ⟶ Z₀, ι ≫ b = g)
    (g : Q ⟶ kernel f) : ∃ b : P ⟶ kernel f, ι ≫ b = g := by
  let d : (P ⟶ Z₀) →ₗ[ℤ] (Q ⟶ Z₀) :=
    { toFun := fun b => ι ≫ b
      map_add' := fun x y => by rw [Preadditive.comp_add]
      map_smul' := fun z x => Preadditive.comp_zsmul _ _ _ }
  have hd : Function.Surjective d := hext
  obtain ⟨s,hs⟩ := d.exists_rightInverse_of_surjective (LinearMap.range_eq_top.mpr hd)
  exact rowKernel_hom_extends Z₀ a f hf ι s.toAddMonoidHom
    (fun g => DFunLike.congr_fun hs g) g

end Categorical

section Fans
open CategoryTheory Limits
variable {C : Type u} [Category.{v} C] [Preadditive C] [HasKernels C]
variable {Z₀ : C} {I J : Type w}
variable (p : Fan (fun _ : I => Z₀)) (r : Fan (fun _ : J => Z₀))
variable (hp : IsLimit p) (hr : IsLimit r)

include hp hr in
/-- Same theorem for explicit product cones, avoiding universe changes
or reliance on a particular chosen categorical product. -/
theorem rowFanKernel_hom_extends_of_free
    (a : J → I →₀ ℤ) (f : p.pt ⟶ r.pt)
    (hf : ∀ j, f ≫ r.proj j = ∑ i ∈ (a j).support, a j i • p.proj i)
    {P Q : C} (ι : Q ⟶ P) [Module.Free ℤ (Q ⟶ Z₀)]
    (hext : ∀ g : Q ⟶ Z₀, ∃ b : P ⟶ Z₀, ι ≫ b = g)
    (g : Q ⟶ kernel f) : ∃ b : P ⟶ kernel f, ι ≫ b = g := by
  let d : (P ⟶ Z₀) →ₗ[ℤ] (Q ⟶ Z₀) :=
    { toFun := fun b => ι ≫ b
      map_add' := fun x y => by rw [Preadditive.comp_add]
      map_smul' := fun z x => Preadditive.comp_zsmul _ _ _ }
  have hd : Function.Surjective d := hext
  obtain ⟨s,hs⟩ := d.exists_rightInverse_of_surjective (LinearMap.range_eq_top.mpr hd)
  let c (i : I) := g ≫ kernel.ι f ≫ p.proj i
  let h : P ⟶ p.pt := hp.lift (Fan.mk P (fun i => s (c i)))
  have hproj (i : I) : h ≫ p.proj i = s (c i) := hp.fac _ ⟨i⟩
  have hc (j : J) : ∑ i ∈ (a j).support, a j i • c i = 0 := by
    have hh : (g ≫ kernel.ι f) ≫ f ≫ r.proj j = 0 := by
      simp [Category.assoc]
    rw [hf,Preadditive.comp_sum] at hh
    simpa only [Preadditive.comp_zsmul,Category.assoc,c] using hh
  have hh : h ≫ f = 0 := by
    apply hr.hom_ext
    rintro ⟨j⟩
    change (h ≫ f) ≫ r.proj j = 0 ≫ r.proj j
    rw [Category.assoc,hf,zero_comp,Preadditive.comp_sum]
    simp only [Preadditive.comp_zsmul,hproj]
    simpa only [map_sum,map_smul,map_zero] using congrArg s (hc j)
  refine ⟨kernel.lift f h hh,?_⟩
  apply (cancel_mono (kernel.ι f)).1
  rw [Category.assoc,kernel.lift_ι]
  apply hp.hom_ext
  rintro ⟨i⟩
  change (ι ≫ h) ≫ p.proj i = (g ≫ kernel.ι f) ≫ p.proj i
  rw [Category.assoc,hproj,Category.assoc]
  exact DFunLike.congr_fun hs (c i)

end Fans

#print axioms rowKernel_hom_extends
#print axioms rowKernel_hom_extends_of_free
#print axioms rowFanKernel_hom_extends_of_free
end CM
