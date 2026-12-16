import CMDGCondensedCM4P3CMAmbientBraidIso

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













/-! Termwise flat nonnegative complexes invert all quasi-isomorphisms
between nonnegative complexes, not only epimorphic ones. -/
local instance : EnoughProjectives CM.Ambient.{u} := ambientEnoughProjectives
local instance : HasDerivedCategory CM.Ambient.{u} := HasDerivedCategory.standard _

theorem ambientTensorLeftComplex_quasiIso (P : ChainComplex CM.Ambient.{u} ℕ)
    (hP : ∀ i, PreservesFiniteLimits (tensorLeft (P.X i)))
    {Q R : ChainComplex CM.Ambient.{u} ℕ} (f : Q ⟶ R) (hf : QuasiIso f) :
    QuasiIso (mapBifunctorMap (𝟙 P) f (curriedTensor CM.Ambient.{u}) c) := by
  obtain ⟨Q',p,ep,hp,hQ⟩ := exists_epi_quasiIso_projective_nat Q
  obtain ⟨R',q,eq,hq,hR⟩ := exists_epi_quasiIso_projective_nat R
  letI := ep
  letI := eq
  letI := hp
  letI := hq
  letI := hf
  letI := hQ
  letI := hR
  letI : IsIso (modelMap q) := projectiveModelLocalization_isIso q hq
  obtain ⟨g,hg⟩ := projectiveDerivedMap_exists Q' R' (modelMap (p ≫ f) ≫ inv (modelMap q))
  have he : modelMap (g ≫ q) = modelMap (p ≫ f) := by
    rw [modelMap_comp, show modelMap g = _ from hg]
    simp
  have hgi : QuasiIso g := by
    haveI : IsIso (modelMap (p ≫ f)) := projectiveModelLocalization_isIso _ inferInstance
    haveI : IsIso (modelMap (g ≫ q)) := by rw [he]; infer_instance
    haveI : IsIso (modelMap g ≫ modelMap q) := by rw [← modelMap_comp]; infer_instance
    haveI : IsIso (modelMap g) := IsIso.of_isIso_comp_right (modelMap g) (modelMap q)
    exact (HomotopyCategory.quotient_map_mem_quasiIso_iff g).1
      ((modelLocalization_isIso_iff ((HomotopyCategory.quotient CM.Ambient.{u} c).map g)).1
        (show IsIso (modelMap g) from inferInstance))
  obtain ⟨h⟩ := (projectiveDerivedMap_eq_iff_homotopy (g ≫ q) (p ≫ f)).1 he
  obtain ⟨e,heq⟩ := (ChainComplex.quasiIso_iff_of_projective g).1 hgi
  let F := ambientTensorLeftComplex P
  haveI : QuasiIso (F.map g) := by
    change QuasiIso (mapBifunctorMap (𝟙 P) g (curriedTensor CM.Ambient.{u}) c)
    rw [← heq]
    exact (tensorHomotopyEquiv (curriedTensor CM.Ambient.{u}) (HomotopyEquiv.refl P) e).quasiIso_hom
  letI : QuasiIso (F.map q) := ambientTensorLeftComplex_quasiIso_epi P hP q hq
  letI : QuasiIso (F.map p) := ambientTensorLeftComplex_quasiIso_epi P hP p hp
  haveI : QuasiIso (F.map (g ≫ q)) := by rw [Functor.map_comp]; infer_instance
  let H := mapBifunctorMapHomotopy₂ (𝟙 P) h (curriedTensor CM.Ambient.{u}) c
  haveI : QuasiIso (F.map (p ≫ f)) := by
    rw [quasiIso_iff]
    intro n
    rw [quasiIsoAt_iff_isIso_homologyMap]
    change IsIso (homologyMap (mapBifunctorMap (𝟙 P) (p ≫ f) (curriedTensor CM.Ambient.{u}) c) n)
    rw [← H.homologyMap_eq n]
    exact (quasiIsoAt_iff_isIso_homologyMap (F.map (g ≫ q)) n).1 inferInstance
  haveI : QuasiIso (F.map p ≫ F.map f) := by rw [← Functor.map_comp]; infer_instance
  exact quasiIso_of_comp_left (F.map p) (F.map f)

theorem ambientTensorRightComplex_quasiIso (P : ChainComplex CM.Ambient.{u} ℕ)
    (hP : ∀ i, PreservesFiniteLimits (tensorLeft (P.X i)))
    {Q R : ChainComplex CM.Ambient.{u} ℕ} (f : Q ⟶ R) (hf : QuasiIso f) :
    QuasiIso (mapBifunctorMap f (𝟙 P) (curriedTensor CM.Ambient.{u}) c) := by
  letI : IsIso (tensorChainBraid Q P) := (tensorChainBraidIso Q P).isIso_hom
  letI : IsIso (tensorChainBraid R P) := (tensorChainBraidIso R P).isIso_hom
  letI : QuasiIso (mapBifunctorMap (𝟙 P) f (curriedTensor CM.Ambient.{u}) c) :=
    ambientTensorLeftComplex_quasiIso P hP f hf
  haveI : QuasiIso (mapBifunctorMap f (𝟙 P) (curriedTensor CM.Ambient.{u}) c ≫ tensorChainBraid R P) := by
    rw [← tensorChainBraid_natural f (𝟙 P)]
    infer_instance
  exact quasiIso_of_comp_right _ (tensorChainBraid R P)

#print axioms ambientTensorLeftComplex_quasiIso
#print axioms ambientTensorRightComplex_quasiIso
end CM
