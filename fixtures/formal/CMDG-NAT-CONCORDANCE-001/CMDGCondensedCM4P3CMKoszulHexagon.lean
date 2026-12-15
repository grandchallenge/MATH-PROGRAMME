import CMDGCondensedCM4P3CMAmbientBraidIso
import Mathlib.Algebra.Homology.Monoidal
import Mathlib.CategoryTheory.Monoidal.Linear

noncomputable section
set_option backward.isDefEq.respectTransparency false
set_option maxHeartbeats 300000
set_option linter.unusedSectionVars false
open CategoryTheory Limits MonoidalCategory HomologicalComplex HomologicalComplex.mapBifunctor
namespace CM
section
variable {C : Type*} [Category* C] [Preadditive C] [MonoidalCategory C]
  [SymmetricCategory C] [MonoidalPreadditive C] [HasZeroObject C]
  [HasFiniteCoproducts C]
  [∀ X : C, PreservesFiniteCoproducts ((curriedTensor C).obj X)]
  [∀ X : C, PreservesFiniteCoproducts ((curriedTensor C).flip.obj X)]
local notation "c" => ComplexShape.down ℕ
local notation "T" => curriedTensor C
local notation "K" => ChainComplex C ℕ

def tripleL (P Q R : K) (i j k n : ℕ) (h : i+j+k=n) :
    (P.X i ⊗ Q.X j) ⊗ R.X k ⟶ ((P ⊗ Q) ⊗ R).X n :=
  mapBifunctor₁₂.ι T T P Q R c c i j k n h

def tripleR (P Q R : K) (i j k n : ℕ) (h : i+j+k=n) :
    P.X i ⊗ (Q.X j ⊗ R.X k) ⟶ (P ⊗ (Q ⊗ R)).X n :=
  mapBifunctor₂₃.ι T T P Q R c c c i j k n h

theorem tripleL_eq (P Q R : K) (i j k n : ℕ) (h : i+j+k=n) :
    tripleL P Q R i j k n h =
      (ιMapBifunctor P Q T c i j (i+j) rfl ▷ R.X k) ≫
      ιMapBifunctor (P ⊗ Q) R T c (i+j) k n h :=
  mapBifunctor₁₂.ι_eq T T P Q R c c i j k (i+j) n rfl h

theorem tripleR_eq (P Q R : K) (i j k n : ℕ) (h : i+j+k=n) :
    tripleR P Q R i j k n h =
      (P.X i ◁ ιMapBifunctor Q R T c j k (j+k) rfl) ≫
      ιMapBifunctor P (Q ⊗ R) T c i (j+k) n (by change i+(j+k)=n; omega) :=
  mapBifunctor₂₃.ι_eq T T P Q R c c c i j k (j+k) n rfl (by change i+(j+k)=n; omega)

theorem tripleL_eq_at (P Q R : K) (i j k l n : ℕ) (h₁ : i+j=l)
    (h₂ : l+k=n) :
    tripleL P Q R i j k n (by omega) =
      (ιMapBifunctor P Q T c i j l h₁ ▷ R.X k) ≫
      ιMapBifunctor (P ⊗ Q) R T c l k n h₂ :=
  mapBifunctor₁₂.ι_eq T T P Q R c c i j k l n h₁ h₂

theorem tripleR_eq_at (P Q R : K) (i j k l n : ℕ) (h₁ : j+k=l)
    (h₂ : i+l=n) :
    tripleR P Q R i j k n (by omega) =
      (P.X i ◁ ιMapBifunctor Q R T c j k l h₁) ≫
      ιMapBifunctor P (Q ⊗ R) T c i l n h₂ :=
  mapBifunctor₂₃.ι_eq T T P Q R c c c i j k l n h₁ h₂

@[reassoc] theorem tripleL_assoc (P Q R : K) (i j k n : ℕ) (h : i+j+k=n) :
    tripleL P Q R i j k n h ≫ (α_ P Q R).hom.f n =
      (α_ (P.X i) (Q.X j) (R.X k)).hom ≫ tripleR P Q R i j k n h :=
  ι_mapBifunctorAssociatorX_hom (curriedAssociatorNatIso C) P Q R c c c i j k n h

@[reassoc] theorem tripleR_braid (P Q R : K) (i j k n : ℕ) (h : i+j+k=n) :
    tripleR P Q R i j k n h ≫ (tensorChainBraid P (Q ⊗ R)).f n =
      (-1 : ℤˣ)^((j+k)*i) •
        ((β_ (P.X i) (Q.X j ⊗ R.X k)).hom ≫
          tripleL Q R P j k i n (by omega)) := by
  rw [tripleR_eq, Category.assoc, tensorChainBraid_ι_koszul, Linear.comp_units_smul,
    Linear.comp_units_smul, tripleL_eq]
  congr 1
  exact BraidedCategory.braiding_naturality_right_assoc _ _ _

@[reassoc] theorem tripleL_braid_left (P Q R : K) (i j k n : ℕ) (h : i+j+k=n) :
    tripleL P Q R i j k n h ≫ ((tensorChainBraid P Q) ▷ R).f n =
      (-1 : ℤˣ)^(j*i) •
        (((β_ (P.X i) (Q.X j)).hom ▷ R.X k) ≫
          tripleL Q P R j i k n (by omega)) := by
  rw [tripleL_eq, Category.assoc]
  change _ ≫ (ιMapBifunctor (P ⊗ Q) R T c (i+j) k n h) ≫
    (mapBifunctorMap (tensorChainBraid P Q) (𝟙 R) T c).f n = _
  rw [ι_mapBifunctorMap]
  change _ ≫ ((tensorChainBraid P Q).f (i+j) ▷ R.X k) ≫
    ((Q ⊗ P).X (i+j) ◁ 𝟙 (R.X k)) ≫ _ = _
  rw [whiskerLeft_id]
  erw [Category.id_comp]
  rw [← comp_whiskerRight_assoc,
    tensorChainBraid_ι_koszul, Linear.comp_units_smul]
  change (tensorRight (R.X k)).map (_ • _) ≫ _ = _
  rw [Functor.map_units_smul, Linear.units_smul_comp, tripleL_eq_at Q P R j i k (i+j) n (by omega) h]
  rw [Functor.map_comp, Category.assoc]
  rfl

@[reassoc] theorem tripleR_braid_right (P Q R : K) (i j k n : ℕ) (h : i+j+k=n) :
    tripleR P Q R i j k n h ≫ (P ◁ tensorChainBraid Q R).f n =
      (-1 : ℤˣ)^(k*j) •
        ((P.X i ◁ (β_ (Q.X j) (R.X k)).hom) ≫
          tripleR P R Q i k j n (by omega)) := by
  rw [tripleR_eq, Category.assoc]
  change _ ≫ (ιMapBifunctor P (Q ⊗ R) T c i (j+k) n _) ≫
    (mapBifunctorMap (𝟙 P) (tensorChainBraid Q R) T c).f n = _
  rw [ι_mapBifunctorMap]
  change _ ≫ (𝟙 (P.X i) ▷ (Q ⊗ R).X (j+k)) ≫
    (P.X i ◁ (tensorChainBraid Q R).f (j+k)) ≫ _ = _
  rw [id_whiskerRight, Category.id_comp, ← whiskerLeft_comp_assoc,
    tensorChainBraid_ι_koszul, Linear.comp_units_smul]
  change (tensorLeft (P.X i)).map (_ • _) ≫ _ = _
  rw [Functor.map_units_smul, Linear.units_smul_comp, tripleR_eq_at P R Q i k j (j+k) n (by omega) (by omega)]
  rw [Functor.map_comp, Category.assoc]
  rfl

theorem chainKoszul_hexagon_forward (P Q R : K) :
    (α_ P Q R).hom ≫ tensorChainBraid P (Q ⊗ R) ≫ (α_ Q R P).hom =
      (tensorChainBraid P Q ▷ R) ≫ (α_ Q P R).hom ≫ (Q ◁ tensorChainBraid P R) := by
  apply Hom.ext
  funext n
  apply mapBifunctor₁₂.hom_ext (K₁ := P) (K₂ := Q) (K₃ := R)
    (F₁₂ := T) (G := T) (c₁₂ := c) (c₄ := c)
  intro i j k h
  change i+j+k=n at h
  change tripleL P Q R i j k n h ≫ (α_ P Q R).hom.f n ≫
      (tensorChainBraid P (Q ⊗ R)).f n ≫ (α_ Q R P).hom.f n =
    tripleL P Q R i j k n h ≫ (tensorChainBraid P Q ▷ R).f n ≫
      (α_ Q P R).hom.f n ≫ (Q ◁ tensorChainBraid P R).f n
  rw [tripleL_assoc_assoc, tripleR_braid_assoc, tripleL_braid_left_assoc]
  simp only [Linear.units_smul_comp, Linear.comp_units_smul, Category.assoc]
  rw [tripleL_assoc, tripleL_assoc_assoc, tripleR_braid_right]
  simp only [Linear.comp_units_smul, smul_smul,
    Nat.add_mul, pow_add]
  congr 1
  exact BraidedCategory.hexagon_forward_assoc _ _ _ _

end
#print axioms chainKoszul_hexagon_forward
end CM
