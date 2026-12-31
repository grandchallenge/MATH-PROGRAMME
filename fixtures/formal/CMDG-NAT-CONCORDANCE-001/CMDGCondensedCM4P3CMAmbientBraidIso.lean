import CMDGCondensedCM4P3CMAmbientTensorQuasiIso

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












/-! The actual Koszul interchange is a natural involutive isomorphism. -/
section
variable {C : Type*} [Category* C] [Preadditive C] [MonoidalCategory C]
  [SymmetricCategory C] [MonoidalPreadditive C]
variable [∀ (P Q : ChainComplex C ℕ), HasMapBifunctor P Q (curriedTensor C) c]

@[reassoc] theorem tensorChainBraid_ι_koszul (P Q : ChainComplex C ℕ)
    (i j n : ℕ) (h : i+j=n) :
    ιMapBifunctor P Q (curriedTensor C) c i j n h ≫ (tensorChainBraid P Q).f n =
      (β_ (P.X i) (Q.X j)).hom ≫
        ((-1 : ℤˣ)^(j*i) • ιMapBifunctor Q P (curriedTensor C) c j i n
          (by change j+i=n; omega)) :=
  tensorChainBraid_ι P Q i j n h

theorem tensorChainBraid_involutive (P Q : ChainComplex C ℕ) :
    tensorChainBraid P Q ≫ tensorChainBraid Q P = 𝟙 _ := by
  ext n i j h
  change i+j=n at h
  change _ ≫ (tensorChainBraid P Q).f n ≫ (tensorChainBraid Q P).f n = _ ≫ 𝟙 _
  rw [tensorChainBraid_ι_koszul_assoc, Linear.units_smul_comp,
    tensorChainBraid_ι_koszul, Linear.comp_units_smul, SymmetricCategory.symmetry_assoc,
    smul_smul, Nat.mul_comm j i, Int.units_mul_self, one_smul, Category.comp_id]

def tensorChainBraidIso (P Q : ChainComplex C ℕ) :
    mapBifunctor P Q (curriedTensor C) c ≅ mapBifunctor Q P (curriedTensor C) c where
  hom := tensorChainBraid P Q
  inv := tensorChainBraid Q P
  hom_inv_id := tensorChainBraid_involutive P Q
  inv_hom_id := tensorChainBraid_involutive Q P

theorem tensorChainBraid_natural {P Q R S : ChainComplex C ℕ}
    (f : P ⟶ R) (g : Q ⟶ S) :
    tensorChainBraid P Q ≫ mapBifunctorMap g f (curriedTensor C) c =
      mapBifunctorMap f g (curriedTensor C) c ≫ tensorChainBraid R S := by
  ext n i j h
  change i+j=n at h
  change _ ≫ (tensorChainBraid P Q).f n ≫ (mapBifunctorMap g f (curriedTensor C) c).f n =
    _ ≫ (mapBifunctorMap f g (curriedTensor C) c).f n ≫ (tensorChainBraid R S).f n
  rw [tensorChainBraid_ι_koszul_assoc, Linear.units_smul_comp,
    ι_mapBifunctorMap, ι_mapBifunctorMap_assoc, tensorChainBraid_ι_koszul]
  change (β_ (P.X i) (Q.X j)).hom ≫ ((-1 : ℤˣ)^(j*i) •
    ((g.f j ▷ P.X i) ≫ (S.X j ◁ f.f i) ≫ _)) =
    (f.f i ▷ Q.X j) ≫ (R.X i ◁ g.f j) ≫ (β_ (R.X i) (S.X j)).hom ≫ ((-1 : ℤˣ)^(j*i) • _)
  rw [Linear.comp_units_smul, Linear.comp_units_smul, Linear.comp_units_smul, Linear.comp_units_smul]
  congr 1
  rw [← tensorHom_def_assoc, ← tensorHom_def_assoc, BraidedCategory.braiding_naturality_assoc]
end

theorem ambientTensorLeft_projective_quasiIso_epi (P : ChainComplex CM.Ambient.{u} ℕ)
    (hP : ∀ n, Projective (P.X n)) {Q R : ChainComplex CM.Ambient.{u} ℕ}
    (f : Q ⟶ R) [Epi f] (hf : QuasiIso f) : QuasiIso (ambientTensorMap f (𝟙 P)) := by
  change QuasiIso (mapBifunctorMap f (𝟙 P) (curriedTensor CM.Ambient.{u}) c)
  letI : IsIso (tensorChainBraid Q P) := (tensorChainBraidIso Q P).isIso_hom
  letI : IsIso (tensorChainBraid R P) := (tensorChainBraidIso R P).isIso_hom
  letI : QuasiIso (mapBifunctorMap (𝟙 P) f (curriedTensor CM.Ambient.{u}) c) :=
    ambientTensorRight_projective_quasiIso_epi P hP f hf
  haveI : QuasiIso (mapBifunctorMap f (𝟙 P) (curriedTensor CM.Ambient.{u}) c ≫ tensorChainBraid R P) := by
    rw [← tensorChainBraid_natural f (𝟙 P)]
    infer_instance
  exact quasiIso_of_comp_right _ (tensorChainBraid R P)

#print axioms tensorChainBraid_involutive
#print axioms tensorChainBraid_natural
#print axioms ambientTensorLeft_projective_quasiIso_epi
end CM
