import CMDGCondensedCM4P3CMCompactKernelSupport

/-! Genuine circle-product sources have the finite-rectangle kernel
support property in every degree. The Breen-Deligne resolution is
used only for exactness and finite compact-free terms. -/
noncomputable section
set_option backward.isDefEq.respectTransparency false
set_option maxHeartbeats 1500000
open CategoryTheory Limits ZeroObject
open CMDG.CondensedCM5R0
open CMDG.CondensedCM5R0.BreenDeligneFP
open CMDG.CondensedCM5R0.BreenDeligneFPClosure
open CMDG.CondensedCM5R0.BreenDeligneProbe
open CMDG.CondensedCM5R0.AcyclicResolution
open CMDG.CondensedCM5R0.RealCircleStoneanPresheaf
universe u
namespace CM
attribute [local instance] Classical.decEq Abelian.hasFiniteBiproducts
private noncomputable instance : HasExt.{u+2} CM.Ambient.{u} := HasExt.standard _
variable {J L : Type (u+1)} (U : J → Profinite.{u}) (V : L → Profinite.{u})

def finCoproductSuccIso {k : ℕ} (X : Fin (k+1) → CM.Ambient.{u}) :
    (X 0 ⊞ (∐ fun i : Fin k => X i.succ)) ≅ (∐ X) where
  hom := biprod.desc (Sigma.ι X 0) (Sigma.desc fun i : Fin k => Sigma.ι X i.succ)
  inv := Sigma.desc (Fin.cases (motive := fun i => X i ⟶ _)
    biprod.inl (fun i : Fin k => Sigma.ι (fun j : Fin k => X j.succ) i ≫ biprod.inr))
  hom_inv_id := by
    apply biprod.hom_ext'
    · simp only [← Category.assoc,biprod.inl_desc,Sigma.ι_desc,Fin.cases_zero,Category.comp_id]
    · rw [← Category.assoc,biprod.inr_desc,Category.comp_id]
      apply Sigma.hom_ext
      intro j
      simp only [← Category.assoc,Sigma.ι_desc,Fin.cases_succ]
  inv_hom_id := by
    apply Sigma.hom_ext
    intro j
    cases j using Fin.cases with
    | zero => simp only [← Category.assoc,Sigma.ι_desc,Fin.cases_zero,biprod.inl_desc,Category.comp_id]
    | succ i =>
      simp only [← Category.assoc,Sigma.ι_desc,Fin.cases_succ,Category.comp_id]
      rw [Category.assoc,biprod.inr_desc,Sigma.ι_desc]

theorem finCoproduct_fp (q : ℕ) {k : ℕ} (X : Fin k → CM.Ambient.{u})
    (h : ∀ j, FP (supportProjectives U) q (X j)) :
    FP (supportProjectives U) q (∐ X) := by
  induction k with
  | zero =>
    have hz : IsZero (∐ X) := (IsZero.iff_id_eq_zero _).mpr (by
      apply Sigma.hom_ext
      intro j
      exact Fin.elim0 j)
    exact fp_iso (supportProjectives U) hz.isoZero.symm
      (fp_of_finite (supportProjectives U) q (supportProjectives U).zero)
  | succ k ih =>
    exact fp_iso (supportProjectives U) (finCoproductSuccIso X)
      ((fp_sum_iff (supportProjectives U) q _ _).mpr
        ⟨h 0,ih (fun j : Fin k => X j.succ) (fun j => h j.succ)⟩)

theorem resolution_fp (R : Resolution.{u})
    (h : ∀ n q, FP (supportProjectives U) q (R.term n)) (q : ℕ) :
    ∀ n, FP (supportProjectives U) q (tower R n) := by
  induction q with
  | zero =>
    intro n
    letI := towerCover_epi R n
    exact fp0_epi (supportProjectives U) (towerCover R n) (h n 0)
  | succ q ih =>
    intro n
    exact fp_cokernel (supportProjectives U) q (seq R n)
      (seq_shortExact R n) (ih (n+1)) (h n (q+1))

theorem circleTerm_fp (I : Type u) (S : Profinite.{u}) (B : UniversalBD.{u})
    (n q : ℕ) : FP (supportProjectives U) q ((circleResolution I S B).term n) := by
  apply fp_iso (supportProjectives U) (circleTermIso I S (B.arity n))
  exact finCoproduct_fp U q _ (fun j => compactFree_fp U _ q)

theorem circleProduct_fp (I : Type u) (q : ℕ) :
    FP (supportProjectives U) q (circleProductCondensed I) := by
  apply fp_iso (supportProjectives U) (pointCircleIso I)
  exact resolution_fp U (circleResolution I pointProbe actualUniversalBD)
    (circleTerm_fp U I pointProbe actualUniversalBD) q 0

theorem circleProduct_kernelExtSupport (f : sumObj U ⟶ sumObj V)
    (I : Type u) (q : ℕ) :
    KernelExtSupport U V f (circleProductCondensed I) q :=
  fp_kernelExtSupport U V f q (circleProduct_fp U I q)

#print axioms circleProduct_fp
#print axioms circleProduct_kernelExtSupport
end CM
