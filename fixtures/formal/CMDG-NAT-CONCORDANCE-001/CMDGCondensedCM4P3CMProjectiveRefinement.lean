import CMDGCondensedCM4P3CMProjectiveReplacement
import Mathlib.CategoryTheory.Limits.Shapes.Pullback.IsPullback.Kernels
import Mathlib.Algebra.Homology.DerivedCategory.KProjective
import Mathlib.Algebra.Homology.BifunctorHomotopy

/-! Common projective refinements and preservation of weak equivalences
by signed totalization on projective models. -/
noncomputable section
set_option backward.isDefEq.respectTransparency false
set_option maxHeartbeats 150000
open CategoryTheory Limits HomologicalComplex
namespace CM

private theorem quasiIso_of_acyclic_kernel {C : Type*} [Category* C] [Abelian C]
    (S : ShortComplex (ChainComplex C ℕ)) (hS : S.ShortExact)
    (h : S.X₁.Acyclic) : QuasiIso S.g := by
  rw [quasiIso_iff]
  intro n
  rw [quasiIsoAt_iff_isIso_homologyMap]
  have hm : Mono (homologyMap S.g n) :=
    (ShortComplex.exact_iff_mono _ ((h n).isZero_homology.eq_of_src _ _)).1 (hS.homology_exact₂ n)
  have he : Epi (homologyMap S.g n) := by
    cases n with
    | zero =>
      letI := hS.epi_g
      apply epi_homologyMap_of_epi_of_not_rel
      intro k hk
      change k+1=0 at hk
      omega
    | succ n =>
      let T := hS.homology_exact₃ (n+1) n (by rfl)
      exact (ShortComplex.exact_iff_epi _ ((h n).isZero_homology.eq_of_tgt _ _)).1 T
  exact isIso_of_mono_of_epi _

theorem pullback_fst_quasiIso {C : Type*} [Category* C] [Abelian C]
    {K P Q : ChainComplex C ℕ} (f : P ⟶ K) (g : Q ⟶ K) [Epi g]
    (hg : QuasiIso g) : QuasiIso (pullback.fst f g) := by
  let S := ShortComplex.kernelSequence g
  letI : Epi S.g := inferInstanceAs (Epi g)
  have hs : S.ShortExact := ⟨ShortComplex.kernelSequence_exact g⟩
  have ha := hs.acyclic_X₁ hg
  let T := ShortComplex.kernelSequence (pullback.fst f g)
  letI : Epi T.g := inferInstanceAs (Epi (pullback.fst f g))
  have ht : T.ShortExact := ⟨ShortComplex.kernelSequence_exact _⟩
  let sq := IsPullback.of_hasPullback f g
  letI := isIso_kernel_map_of_isPullback sq
  let e : T.X₁ ≅ S.X₁ := asIso (kernel.map _ _ _ _ sq.w)
  exact quasiIso_of_acyclic_kernel T ht (fun n => (ha n).of_iso e.symm)

theorem exists_common_projective_refinement {C : Type*} [Category* C] [Abelian C]
    [EnoughProjectives C] {K P Q : ChainComplex C ℕ}
    (f : P ⟶ K) (g : Q ⟶ K) [Epi f] [Epi g] (hf : QuasiIso f) (hg : QuasiIso g) :
    ∃ (R : ChainComplex C ℕ) (a : R ⟶ P) (b : R ⟶ Q),
      (∀ n, Projective (R.X n)) ∧ Epi a ∧ Epi b ∧ QuasiIso a ∧ QuasiIso b ∧ a ≫ f = b ≫ g := by
  obtain ⟨R,r,her,hqr,hp⟩ := exists_epi_quasiIso_projective_nat (pullback f g)
  letI := her
  letI := hqr
  letI := pullback_fst_quasiIso f g hg
  have hq : QuasiIso (pullback.snd f g) := by
    letI := pullback_fst_quasiIso g f hf
    rw [← quasiIso_iff_comp_left (pullbackSymmetry f g).inv]
    rw [pullbackSymmetry_inv_comp_snd]
    infer_instance
  letI := hq
  refine ⟨R,r ≫ pullback.fst f g,r ≫ pullback.snd f g,hp,inferInstance,inferInstance,
    inferInstance,inferInstance,?_⟩
  simp only [Category.assoc,pullback.condition]

section TensorHomotopy
variable {C D : Type*} [Category* C] [Category* D] [Abelian C] [Abelian D]
variable (F : C ⥤ C ⥤ D) [F.Additive] [∀ X, (F.obj X).Additive]
local notation "c" => ComplexShape.down ℕ
variable [∀ (K Q : ChainComplex C ℕ), K.HasMapBifunctor Q F c]

theorem tensorMap_id (P Q : ChainComplex C ℕ) :
    mapBifunctorMap (𝟙 P) (𝟙 Q) F c = 𝟙 _ := by
  ext n i j h
  simp

theorem tensorMap_comp {P Q R U V W : ChainComplex C ℕ}
    (f : P ⟶ Q) (g : Q ⟶ R) (a : U ⟶ V) (b : V ⟶ W) :
    mapBifunctorMap (f ≫ g) (a ≫ b) F c =
      mapBifunctorMap f a F c ≫ mapBifunctorMap g b F c := by
  ext n i j h
  simp only [HomologicalComplex.comp_f, ι_mapBifunctorMap_assoc, ι_mapBifunctorMap,
    Functor.map_comp, NatTrans.comp_app, Category.assoc]
  rw [← NatTrans.naturality_assoc]

def tensorHomotopyEquiv {P Q U V : ChainComplex C ℕ}
    (e : HomotopyEquiv P Q) (d : HomotopyEquiv U V) :
    HomotopyEquiv (mapBifunctor P U F c) (mapBifunctor Q V F c) where
  hom := mapBifunctorMap e.hom d.hom F c
  inv := mapBifunctorMap e.inv d.inv F c
  homotopyHomInvId := by
    rw [← tensorMap_comp F, ← tensorMap_id F]
    exact (mapBifunctorMapHomotopy₁ e.homotopyHomInvId (d.hom ≫ d.inv) F c).trans
      (mapBifunctorMapHomotopy₂ (𝟙 P) d.homotopyHomInvId F c)
  homotopyInvHomId := by
    rw [← tensorMap_comp F, ← tensorMap_id F]
    exact (mapBifunctorMapHomotopy₁ e.homotopyInvHomId (d.inv ≫ d.hom) F c).trans
      (mapBifunctorMapHomotopy₂ (𝟙 Q) d.homotopyInvHomId F c)

theorem tensorMap_quasiIso_of_projective {P Q U V : ChainComplex C ℕ}
    [∀ n, Projective (P.X n)] [∀ n, Projective (Q.X n)]
    [∀ n, Projective (U.X n)] [∀ n, Projective (V.X n)]
    (f : P ⟶ Q) (g : U ⟶ V) (hf : QuasiIso f) (hg : QuasiIso g) :
    QuasiIso (mapBifunctorMap f g F c) := by
  obtain ⟨e,rfl⟩ := (ChainComplex.quasiIso_iff_of_projective f).1 hf
  obtain ⟨d,rfl⟩ := (ChainComplex.quasiIso_iff_of_projective g).1 hg
  exact (tensorHomotopyEquiv F e d).quasiIso_hom

end TensorHomotopy
#print axioms exists_common_projective_refinement
#print axioms tensorMap_quasiIso_of_projective
end CM
