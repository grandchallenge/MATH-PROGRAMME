import CMDGCondensedCM4P3CMTensorUnit
import Mathlib.Algebra.Homology.BifunctorFlip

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






/-! The Koszul interchange on total complexes, constructed by bicomplex flip. -/
local instance chainKoszulSymmetry : TotalComplexShapeSymmetry c c c where
  symm i j := Nat.add_comm j i
  σ i j := (-1 : ℤˣ) ^ (i*j)
  σ_ε₁ := by
    rintro _ i rfl j
    change (-1 : ℤˣ) ^ ((i+1)*j) * 1 = (-1)^j * (-1)^(i*j)
    rw [Nat.add_mul, one_mul, pow_add, mul_one, mul_comm]
  σ_ε₂ := by
    rintro i _ j rfl
    change (-1 : ℤˣ) ^ (i*(j+1)) * (-1)^i = 1 * (-1)^(i*j)
    rw [Nat.mul_add, Nat.mul_one, pow_add, mul_assoc, Int.units_mul_self, mul_one, one_mul]

section
variable {C : Type*} [Category* C] [Preadditive C] [MonoidalCategory C]
  [BraidedCategory C] [MonoidalPreadditive C]

def tensorBicomplexBraid (P Q : ChainComplex C ℕ) :
    (((curriedTensor C).mapBifunctorHomologicalComplex c c).obj P).obj Q ⟶
    (((curriedTensor C).flip.mapBifunctorHomologicalComplex c c).obj P).obj Q :=
  HomologicalComplex₂.homMk (fun ij => (β_ (P.X ij.1) (Q.X ij.2)).hom)
    (by intros; dsimp; simp) (by intros; dsimp; simp)

def tensorChainBraid (P Q : ChainComplex C ℕ)
    [HasMapBifunctor P Q (curriedTensor C) c]
    [HasMapBifunctor Q P (curriedTensor C) c] :
    mapBifunctor P Q (curriedTensor C) c ⟶ mapBifunctor Q P (curriedTensor C) c :=
  HomologicalComplex₂.total.map (tensorBicomplexBraid P Q) c ≫
    (mapBifunctorFlipIso Q P (curriedTensor C) c).hom

@[reassoc] theorem tensorChainBraid_ι (P Q : ChainComplex C ℕ)
    [HasMapBifunctor P Q (curriedTensor C) c]
    [HasMapBifunctor Q P (curriedTensor C) c]
    (i j n : ℕ) (h : ComplexShape.π c c c (i,j) = n) :
    ιMapBifunctor P Q (curriedTensor C) c i j n h ≫ (tensorChainBraid P Q).f n =
      (β_ (P.X i) (Q.X j)).hom ≫
        (ComplexShape.σ c c c j i • ιMapBifunctor Q P (curriedTensor C) c j i n
          (by rw [ComplexShape.π_symm]; exact h)) := by
  change _ ≫ (HomologicalComplex₂.total.map (tensorBicomplexBraid P Q) c).f n ≫
    (mapBifunctorFlipIso Q P (curriedTensor C) c).hom.f n = _
  rw [← Category.assoc]
  rw [HomologicalComplex₂.ιTotal_map, Category.assoc, ι_mapBifunctorFlipIso_hom]
  rfl
end

theorem tensorTotalIso_symmetry (P Q : ChainComplex CM.Ambient.{u} ℕ) :
    (tensorTotalIso P Q).hom ≫ reflectedMap (tensorChainBraid P Q) =
      tensorChainBraid (reflectedComplex P) (reflectedComplex Q) ≫ (tensorTotalIso Q P).hom := by
  apply Hom.ext
  funext n
  apply mapBifunctor.hom_ext (K₁ := reflectedComplex P) (K₂ := reflectedComplex Q)
    (F := curriedTensor Solid.{u}) («c» := c)
  intro i j h
  have h' : j+i=n := by change i+j=n at h; omega
  change _ ≫ (tensorTotalDegreeIso P Q n).hom ≫ solidify.map ((tensorChainBraid P Q).f n) =
    _ ≫ (tensorChainBraid (reflectedComplex P) (reflectedComplex Q)).f n ≫ (tensorTotalDegreeIso Q P n).hom
  rw [tensorTotalDegreeIso_ι_assoc, ← Functor.map_comp, tensorChainBraid_ι, tensorChainBraid_ι_assoc]
  let X := P.X i
  let Y := Q.X j
  let a : Y ⊗ X ⟶ (ambientTensorComplex Q P).X n :=
    ιMapBifunctor Q P (curriedTensor CM.Ambient.{u}) c j i n h'
  let b : solidify.obj Y ⊗ solidify.obj X ⟶ (reflectedTensorComplex Q P).X n :=
    ιMapBifunctor (reflectedComplex Q) (reflectedComplex P) (curriedTensor Solid.{u}) c j i n h'
  let e : ℤˣ := ComplexShape.σ c c c j i
  change Functor.LaxMonoidal.μ solidify X Y ≫ solidify.map ((β_ X Y).hom ≫ (e • a)) =
    (β_ (solidify.obj X) (solidify.obj Y)).hom ≫ (e • b) ≫ (tensorTotalDegreeIso Q P n).hom
  have hb : b ≫ (tensorTotalDegreeIso Q P n).hom =
    Functor.LaxMonoidal.μ solidify Y X ≫ solidify.map a := tensorTotalDegreeIso_ι Q P j i n h'
  rw [Linear.units_smul_comp, hb, Functor.map_comp, Functor.map_units_smul,
    Linear.comp_units_smul, Linear.comp_units_smul]
  rw [← Category.assoc, Functor.LaxBraided.braided, Category.assoc]
  simp only [Linear.comp_units_smul]

#print axioms tensorTotalIso_symmetry
end CM
