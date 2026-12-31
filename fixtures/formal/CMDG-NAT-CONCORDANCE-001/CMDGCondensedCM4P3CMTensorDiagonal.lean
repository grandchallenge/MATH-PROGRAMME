import CMDGCondensedCM4P3CMAmbientFlat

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






/-! Finite-diagonal coordinates for the actual ambient tensor totalization. -/
section
variable (P Q : ChainComplex CM.Ambient.{u} ℕ)

def tensorDiagonalπ (i j n : ℕ) (h : i+j=n) :
    (mapBifunctor P Q (curriedTensor CM.Ambient.{u}) c).X n ⟶ P.X i ⊗ Q.X j :=
  mapBifunctorDesc (K₁ := P) (K₂ := Q) (F := curriedTensor CM.Ambient.{u})
    («c» := c) (fun a b hab =>
    if ha : a=i then eqToHom (by
      change a+b=n at hab
      have hb : b=j := by omega
      subst a; subst b; rfl) else 0)

@[reassoc] theorem tensorDiagonalι_π_same (i j n : ℕ) (h : i+j=n) :
    ιMapBifunctor P Q (curriedTensor CM.Ambient.{u}) c i j n h ≫
      tensorDiagonalπ P Q i j n h = 𝟙 _ := by
  unfold tensorDiagonalπ
  rw [ι_mapBifunctorDesc, dif_pos rfl]
  rfl

@[reassoc] theorem tensorDiagonalι_π_ne (a b i j n : ℕ) (hab : a+b=n) (h : i+j=n)
    (ha : a ≠ i) :
    ιMapBifunctor P Q (curriedTensor CM.Ambient.{u}) c a b n hab ≫
      tensorDiagonalπ P Q i j n h = 0 := by
  unfold tensorDiagonalπ
  rw [ι_mapBifunctorDesc, dif_neg ha]

theorem tensorDiagonal_decompose (n : ℕ) :
    (∑ i : Fin (n+1),
      tensorDiagonalπ P Q i.val (n-i.val) n (by omega) ≫
        ιMapBifunctor P Q (curriedTensor CM.Ambient.{u}) c i.val (n-i.val) n (by change i.val+(n-i.val)=n; omega)) =
      𝟙 ((mapBifunctor P Q (curriedTensor CM.Ambient.{u}) c).X n) := by
  classical
  apply mapBifunctor.hom_ext (K₁ := P) (K₂ := Q) (F := curriedTensor CM.Ambient.{u})
    («c» := c)
  intro a b hab
  change a+b=n at hab
  let k : Fin (n+1) := ⟨a, by omega⟩
  rw [Preadditive.comp_sum, Category.comp_id, Finset.sum_eq_single k]
  · have hb : n-a=b := by omega
    dsimp only [k]
    subst b
    rw [tensorDiagonalι_π_same_assoc]
  · intro i hi hik
    rw [tensorDiagonalι_π_ne_assoc P Q a b i.val (n-i.val) n hab (by omega)]
    · exact zero_comp
    · intro e
      exact hik (Fin.ext e.symm)
  · simp

theorem tensorDiagonal_hom_ext {E : CM.Ambient.{u}} {n : ℕ}
    {f g : E ⟶ (mapBifunctor P Q (curriedTensor CM.Ambient.{u}) c).X n}
    (h : ∀ i j (e : i+j=n), f ≫ tensorDiagonalπ P Q i j n e =
      g ≫ tensorDiagonalπ P Q i j n e) : f=g := by
  rw [← Category.comp_id f, ← Category.comp_id g, ← tensorDiagonal_decompose P Q n,
    Preadditive.comp_sum, Preadditive.comp_sum]
  apply Finset.sum_congr rfl
  intro i hi
  rw [← Category.assoc, ← Category.assoc, h]

end
#print axioms tensorDiagonal_hom_ext
end CM
