import CMDGCondensedCM4P3CMTensorDiagonal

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







/-! The two diagonal differential contributions lower one index at a time. -/
section
variable (P Q : ChainComplex CM.Ambient.{u} ℕ)

theorem tensorDiagonal_D₁ (i j n : ℕ) (h : i+j=n) :
    D₁ P Q (curriedTensor CM.Ambient.{u}) c (n+1) n ≫ tensorDiagonalπ P Q i j n h =
    tensorDiagonalπ P Q (i+1) j (n+1) (by omega) ≫
      (P.d (i+1) i ▷ Q.X j) := by
  apply mapBifunctor.hom_ext (K₁ := P) (K₂ := Q) (F := (curriedTensor CM.Ambient.{u})) («c» := c)
  intro a b hab
  change a+b=n+1 at hab
  rw [ι_D₁_assoc]
  cases a with
  | zero =>
    rw [d₁_eq_zero _ _ _ _ _ _ _ (by change ¬ ((ComplexShape.down ℕ).next 0 + 1 = 0); omega),
      zero_comp, tensorDiagonalι_π_ne_assoc P Q 0 b (i+1) j (n+1) hab (by omega) (by omega),zero_comp]
  | succ a =>
    have h' : a+b=n := by omega
    rw [d₁_eq P Q (curriedTensor CM.Ambient.{u}) c (show (ComplexShape.down ℕ).Rel (a+1) a from rfl) b n (show ComplexShape.π c c c (a,b)=n from h')]
    rw [show ComplexShape.ε₁ c c c (a+1,b) = 1 from rfl, one_smul]
    change ((P.d (a+1) a ▷ Q.X b) ≫ ιMapBifunctor P Q (curriedTensor CM.Ambient.{u}) c a b n h') ≫ _ = _
    rw [Category.assoc]
    by_cases ha : a=i
    · subst a
      have hb : b=j := by omega
      subst b
      rw [tensorDiagonalι_π_same, tensorDiagonalι_π_same_assoc]
      change (P.d (i+1) i ▷ Q.X j) ≫ 𝟙 (P.X i ⊗ Q.X j) = _
      exact Category.comp_id _
    · rw [tensorDiagonalι_π_ne P Q a b i j n h' h ha, comp_zero,
        tensorDiagonalι_π_ne_assoc P Q (a+1) b (i+1) j (n+1) hab (by omega) (by omega),zero_comp]

theorem tensorDiagonal_D₂ (i j n : ℕ) (h : i+j=n) :
    D₂ P Q (curriedTensor CM.Ambient.{u}) c (n+1) n ≫ tensorDiagonalπ P Q i j n h =
    tensorDiagonalπ P Q i (j+1) (n+1) (by omega) ≫
      (ComplexShape.ε c i • (P.X i ◁ Q.d (j+1) j)) := by
  apply mapBifunctor.hom_ext (K₁ := P) (K₂ := Q) (F := (curriedTensor CM.Ambient.{u})) («c» := c)
  intro a b hab
  change a+b=n+1 at hab
  rw [ι_D₂_assoc]
  cases b with
  | zero =>
    rw [d₂_eq_zero _ _ _ _ _ _ _ (by change ¬ ((ComplexShape.down ℕ).next 0 + 1 = 0); omega),
      zero_comp, tensorDiagonalι_π_ne_assoc P Q a 0 i (j+1) (n+1) hab (by omega) (by omega),zero_comp]
  | succ b =>
    have h' : a+b=n := by omega
    rw [d₂_eq P Q (curriedTensor CM.Ambient.{u}) c a (show (ComplexShape.down ℕ).Rel (b+1) b from rfl) n (show ComplexShape.π c c c (a,b)=n from h')]
    change (ComplexShape.ε c a • ((P.X a ◁ Q.d (b+1) b) ≫ ιMapBifunctor P Q (curriedTensor CM.Ambient.{u}) c a b n h')) ≫ _ = _
    rw [Linear.units_smul_comp, Category.assoc]
    by_cases ha : a=i
    · subst a
      have hb : b=j := by omega
      subst b
      rw [tensorDiagonalι_π_same, tensorDiagonalι_π_same_assoc]
      change ComplexShape.ε c i • ((P.X i ◁ Q.d (j+1) j) ≫ 𝟙 (P.X i ⊗ Q.X j)) = _
      rw [Category.comp_id]
    · rw [tensorDiagonalι_π_ne P Q a b i j n h' h ha, comp_zero, smul_zero,
        tensorDiagonalι_π_ne_assoc P Q a (b+1) i (j+1) (n+1) hab (by omega) ha,zero_comp]

theorem tensorDiagonal_d (i j n : ℕ) (h : i+j=n) :
    (mapBifunctor P Q (curriedTensor CM.Ambient.{u}) c).d (n+1) n ≫ tensorDiagonalπ P Q i j n h =
    tensorDiagonalπ P Q (i+1) j (n+1) (by omega) ≫
      (P.d (i+1) i ▷ Q.X j) +
    tensorDiagonalπ P Q i (j+1) (n+1) (by omega) ≫
      (ComplexShape.ε c i • (P.X i ◁ Q.d (j+1) j)) := by
  rw [mapBifunctor.d_eq, Preadditive.add_comp, tensorDiagonal_D₁, tensorDiagonal_D₂]
end
#print axioms tensorDiagonal_d
end CM
