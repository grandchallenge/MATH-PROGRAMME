import CMDGCondensedCM4P3CMAmbientTensorExact
import CMDGCondensedCM4P3CMTensorSymmetry

noncomputable section
set_option backward.isDefEq.respectTransparency false
set_option maxHeartbeats 200000
set_option synthInstance.maxHeartbeats 10000
open CategoryTheory Limits MonoidalCategory MonoidalClosed HomologicalComplex HomologicalComplex.mapBifunctor
open CMDG.CondensedCM5R0
open CMDG.CondensedCM5R0.BreenDeligneProbe
universe u
namespace CM
local instance : solidObjects.{u}.IsClosedUnderCokernels := solid_cokernels_unconditional
local instance : MonoidalCategory Solid.{u} := solidMonoidalCategory
local instance : SymmetricCategory Solid.{u} := solidSymmetricCategory
local instance : MonoidalClosed Solid.{u} := solidMonoidalClosed
local instance : solidify.{u}.IsLeftAdjoint := solidifyAdjunction.isLeftAdjoint
local instance : solidify.{u}.Additive :=
  rightExactFunctor_le_additiveFunctor _ _ _ (by rw [rightExactFunctor_iff]; infer_instance)

private theorem closed_monoidalPreadditive (C : Type*) [Category* C] [Abelian C]
    [MonoidalCategory C] [SymmetricCategory C] [MonoidalClosed C] :
    MonoidalPreadditive C := by
  have hL (X : C) : (tensorLeft X).Additive :=
    rightExactFunctor_le_additiveFunctor _ _ _ (by rw [rightExactFunctor_iff]; infer_instance)
  have hR (X : C) : (tensorRight X).Additive :=
    rightExactFunctor_le_additiveFunctor _ _ _ (by rw [rightExactFunctor_iff]; infer_instance)
  exact ⟨fun {X Y Z} => (tensorLeft X).map_zero Y Z,
    fun {X Y Z} => (tensorRight X).map_zero Y Z,
    fun {X Y Z} f g => (tensorLeft X).map_add,
    fun {X Y Z} f g => (tensorRight X).map_add⟩

local instance : MonoidalPreadditive CM.Ambient.{u} := closed_monoidalPreadditive _
local instance : MonoidalPreadditive Solid.{u} := closed_monoidalPreadditive _
local instance (J : Type) : HasCoproductsOfShape J Solid.{u} :=
  solid_hasColimitsOfShape (Discrete J)
local notation "c" => ComplexShape.down ℕ











/-! Ambient quasi-isomorphism transport on first-quadrant flat models. -/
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


theorem ambientTensorLeftComplex_quasiIso_epi (P : ChainComplex CM.Ambient.{u} ℕ)
    (hP : ∀ i, PreservesFiniteLimits (tensorLeft (P.X i)))
    {Q R : ChainComplex CM.Ambient.{u} ℕ} (f : Q ⟶ R) [Epi f] (hf : QuasiIso f) :
    QuasiIso (mapBifunctorMap (𝟙 P) f (curriedTensor CM.Ambient.{u}) c) := by
  let S := ShortComplex.kernelSequence f
  letI : Epi S.g := inferInstanceAs (Epi f)
  have hS : S.ShortExact := ⟨ShortComplex.kernelSequence_exact f⟩
  have ha := hS.acyclic_X₁ hf
  exact quasiIso_of_acyclic_kernel _ (ambientTensorLeftComplex_shortExact P hP S hS)
    (tensorTotal_exact_of_flat P S.X₁ hP ha)

theorem ambientTensorRight_projective_quasiIso_epi (P : ChainComplex CM.Ambient.{u} ℕ)
    (hP : ∀ n, Projective (P.X n)) {Q R : ChainComplex CM.Ambient.{u} ℕ}
    (f : Q ⟶ R) [Epi f] (hf : QuasiIso f) : QuasiIso (ambientTensorMap (𝟙 P) f) :=
  ambientTensorLeftComplex_quasiIso_epi P (fun n => by
    letI := hP n
    exact ambientProjective_flat (P.X n)) f hf

#print axioms ambientTensorLeftComplex_quasiIso_epi
#print axioms ambientTensorRight_projective_quasiIso_epi
end CM
