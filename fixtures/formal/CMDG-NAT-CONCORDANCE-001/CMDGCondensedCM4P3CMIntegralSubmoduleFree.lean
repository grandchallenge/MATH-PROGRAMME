import Mathlib.RingTheory.PrincipalIdealDomain
import Mathlib.Algebra.EuclideanDomain.Int
import Mathlib.SetTheory.Cardinal.Order
import Mathlib.LinearAlgebra.FreeModule.Basic
import Mathlib.LinearAlgebra.Finsupp.Defs
import Mathlib.Algebra.Module.Projective

/-! Arbitrary-rank submodules of free integral modules are free.
The triangular basis uses a well-order, not a finite-rank hypothesis. -/
noncomputable section
namespace CM
section Triangular
variable {ι : Type*} [LinearOrder ι] (N : Submodule ℤ (ι →₀ ℤ))

def leadStage (i : ι) : Submodule ℤ (ι →₀ ℤ) :=
  N ⊓ ⨅ j : {j : ι // i < j}, LinearMap.ker (Finsupp.lapply j.val : (ι →₀ ℤ) →ₗ[ℤ] ℤ)

theorem mem_leadStage (i : ι) (x : ι →₀ ℤ) :
    x ∈ leadStage N i ↔ x ∈ N ∧ ∀ j, i < j → x j = 0 := by
  simp only [leadStage,Submodule.mem_inf,Submodule.mem_iInf,LinearMap.mem_ker,Finsupp.lapply_apply]
  exact and_congr_right fun _ => ⟨fun h j hj => h ⟨j,hj⟩, fun h j => h j.val j.property⟩

def leadIdeal (i : ι) : Ideal ℤ :=
  (leadStage N i).map (Finsupp.lapply i)

def leadGen (i : ι) : ℤ := Submodule.IsPrincipal.generator (leadIdeal N i)

theorem leadVec_exists (i : ι) : ∃ x ∈ leadStage N i, x i = leadGen N i := by
  have h := Submodule.IsPrincipal.generator_mem (leadIdeal N i)
  exact Submodule.mem_map.mp h

def leadVec (i : ι) : ι →₀ ℤ := Classical.choose (leadVec_exists N i)

theorem leadVec_mem (i : ι) : leadVec N i ∈ N :=
  (mem_leadStage N i _).mp (Classical.choose_spec (leadVec_exists N i)).1 |>.1

theorem leadVec_high_zero (i j : ι) (h : i < j) : leadVec N i j = 0 :=
  (mem_leadStage N i _).mp (Classical.choose_spec (leadVec_exists N i)).1 |>.2 j h

theorem leadVec_diag (i : ι) : leadVec N i i = leadGen N i :=
  (Classical.choose_spec (leadVec_exists N i)).2

abbrev LeadIndex := {i : ι // leadGen N i ≠ 0}

def leadBasisVec (i : LeadIndex N) : N := ⟨leadVec N i.val, leadVec_mem N _⟩

theorem leadBasis_independent : LinearIndependent ℤ (leadBasisVec N) := by
  classical
  rw [linearIndependent_iff']
  intro s a hs i hi
  by_contra hn
  let t := s.filter (fun j => a j ≠ 0)
  have ht : t.Nonempty := ⟨i,Finset.mem_filter.mpr ⟨hi,hn⟩⟩
  let k := t.max' ht
  have hk := Finset.mem_filter.mp (Finset.max'_mem t ht)
  have hz := congrArg (fun x : N => x.val k.val) hs
  change (Finsupp.lapply k.val : (ι →₀ ℤ) →ₗ[ℤ] ℤ) (N.subtype (∑ j ∈ s, a j • leadBasisVec N j)) = 0 at hz
  simp only [map_sum,map_smul] at hz
  have hsum : (∑ j ∈ s, a j • (Finsupp.lapply k.val : (ι →₀ ℤ) →ₗ[ℤ] ℤ) (N.subtype (leadBasisVec N j))) =
      a k • leadGen N k.val := by
    rw [Finset.sum_eq_single k]
    · change a k • leadVec N k.val k.val = _
      rw [leadVec_diag]
    · intro j hj hne
      by_cases haj : a j = 0
      · simp [haj]
      · have hjt : j ∈ t := Finset.mem_filter.mpr ⟨hj,haj⟩
        have hlt : j < k := lt_of_le_of_ne (Finset.le_max' t j hjt) hne
        change a j • leadVec N j.val k.val = 0
        rw [leadVec_high_zero N _ _ hlt,smul_zero]
    · exact fun h => (h hk.1).elim
  rw [hsum,smul_eq_mul] at hz
  exact hk.2 (Or.resolve_right (mul_eq_zero.mp hz) k.property)

theorem leadBasis_spans [WellFoundedLT ι] :
    ⊤ ≤ Submodule.span ℤ (Set.range (leadBasisVec N)) := by
  classical
  let M := Submodule.span ℤ (Set.range (leadBasisVec N))
  have H (i : ι) : ∀ x : N, x.val i ≠ 0 →
      (∀ j, i < j → x.val j = 0) → x ∈ M := by
    refine (wellFounded_lt (α := ι)).induction (C := fun i => ∀ x : N, x.val i ≠ 0 → (∀ j, i < j → x.val j = 0) → x ∈ M) i ?_
    intro i ih x hx hhigh
    have hmem : x.val ∈ leadStage N i :=
      (mem_leadStage N i _).mpr ⟨x.property,hhigh⟩
    have hval : x.val i ∈ leadIdeal N i := Submodule.mem_map.mpr ⟨_,hmem,rfl⟩
    obtain ⟨a,ha⟩ := (Submodule.IsPrincipal.mem_iff_eq_smul_generator (leadIdeal N i)).mp hval
    change x.val i = a • leadGen N i at ha
    have hgen : leadGen N i ≠ 0 := by
      intro hz
      rw [hz,smul_zero] at ha
      exact hx ha
    let v := leadBasisVec N ⟨i,hgen⟩
    have hv : v ∈ M := Submodule.subset_span ⟨_,rfl⟩
    let y : N := x - a • v
    have hyzero : ∀ j, i ≤ j → y.val j = 0 := by
      intro j hj
      change x.val j - a • leadVec N i j = 0
      rcases eq_or_lt_of_le hj with he | hlt
      · subst j
        rw [leadVec_diag,ha,sub_self]
      · rw [hhigh j hlt,leadVec_high_zero N _ _ hlt,smul_zero,sub_self]
    have hy : y ∈ M := by
      by_cases hzero : y = 0
      · rw [hzero]; exact M.zero_mem
      · have hne : y.val.support.Nonempty := by
          by_contra hn
          apply hzero
          apply Subtype.ext
          apply Finsupp.ext
          intro j
          exact Finsupp.notMem_support_iff.mp (fun hj => hn ⟨j,hj⟩)
        let j := y.val.support.max' hne
        have hjmem := Finset.max'_mem y.val.support hne
        have hjnz := Finsupp.mem_support_iff.mp hjmem
        have hji : j < i := lt_of_not_ge (fun h => hjnz (hyzero j h))
        apply ih j hji y hjnz
        intro k hk
        exact Finsupp.notMem_support_iff.mp (fun hm =>
          (not_le_of_gt hk) (Finset.le_max' y.val.support k hm))
    have hsum := M.add_mem hy (M.smul_mem a hv)
    simpa [y] using hsum
  intro x hx
  change x ∈ M
  by_cases hz : x = 0
  · rw [hz]; exact M.zero_mem
  · have hne : x.val.support.Nonempty := by
      by_contra hn
      apply hz
      apply Subtype.ext
      apply Finsupp.ext
      intro j
      exact Finsupp.notMem_support_iff.mp (fun hj => hn ⟨j,hj⟩)
    let i := x.val.support.max' hne
    apply H i x (Finsupp.mem_support_iff.mp (Finset.max'_mem _ hne))
    intro j hj
    exact Finsupp.notMem_support_iff.mp (fun hm =>
      (not_le_of_gt hj) (Finset.le_max' x.val.support j hm))

end Triangular

theorem integralFinsupp_submodule_free {ι : Type*} (N : Submodule ℤ (ι →₀ ℤ)) :
    Module.Free ℤ N := by
  obtain ⟨o,ho⟩ := exists_wellFoundedLT ι
  letI : LinearOrder ι := o
  letI : WellFoundedLT ι := ho
  exact Module.Free.of_basis (Module.Basis.mk (leadBasis_independent N) (leadBasis_spans N))

theorem integralFree_submodule_free {X : Type*} [AddCommGroup X]
    [Module.Free ℤ X] (N : Submodule ℤ X) : Module.Free ℤ N := by
  let e := (Module.Free.chooseBasis ℤ X).repr
  letI := integralFinsupp_submodule_free (N.map e.toLinearMap)
  exact Module.Free.of_equiv (e.submoduleMap N).symm

#print axioms integralFinsupp_submodule_free
#print axioms integralFree_submodule_free
end CM
