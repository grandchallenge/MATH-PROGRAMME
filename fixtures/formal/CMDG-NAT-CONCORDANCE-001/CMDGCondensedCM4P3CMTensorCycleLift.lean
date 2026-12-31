import CMDGCondensedCM4P3CMTensorDiagonalDifferential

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








/-! The highest nonzero row of a total cycle can be removed by a boundary. -/
section
variable (P Q : ChainComplex CM.Ambient.{u} ℕ)
local notation "T" => mapBifunctor P Q (curriedTensor CM.Ambient) c
private theorem down_prev (n : ℕ) : (ComplexShape.down ℕ).prev n = n+1 :=
  ComplexShape.prev_eq' _ (show (ComplexShape.down ℕ).Rel (n+1) n from rfl)
private theorem down_next (n : ℕ) : (ComplexShape.down ℕ).next n = n-1 := by
  cases n with
  | zero => exact ComplexShape.next_eq_self' _ _ (by intro k; change ¬ (k+1=0); omega)
  | succ n => exact ComplexShape.next_eq' _ (show (ComplexShape.down ℕ).Rel (n+1) n from rfl)

theorem tensorColumn_lift {E : CM.Ambient.{u}} [Projective E] (i j : ℕ)
    (hP : PreservesFiniteLimits (tensorLeft (P.X i))) (hQ : Q.ExactAt j)
    (x : E ⟶ P.X i ⊗ Q.X j) (hx : x ≫ (P.X i ◁ Q.d j (j-1)) = 0) :
    ∃ w : E ⟶ P.X i ⊗ Q.X (j+1), w ≫ (P.X i ◁ Q.d (j+1) j) = x := by
  letI := hP
  let S := (Q.sc' (j+1) j (j-1)).map (tensorLeft (P.X i))
  have hS : S.Exact := ((Q.exactAt_iff' (j+1) j (j-1) (down_prev j) (down_next j)).1 hQ).map _
  exact ⟨hS.liftFromProjective x hx, hS.liftFromProjective_comp x hx⟩

theorem tensorDiagonal_top_cycle {E : CM.Ambient.{u}} (i j n : ℕ) (h : i+j=n)
    (z : E ⟶ (T).X n) (hz : z ≫ (T).d n (n-1) = 0)
    (hzero : ∀ a b (e : a+b=n), i<a → z ≫ tensorDiagonalπ P Q a b n e = 0) :
    (z ≫ tensorDiagonalπ P Q i j n h) ≫ (P.X i ◁ Q.d j (j-1)) = 0 := by
  cases j with
  | zero =>
    change _ ≫ (tensorLeft (P.X i)).map (Q.d 0 0) = 0
    rw [Q.shape 0 0 (by decide), Functor.map_zero, comp_zero]
  | succ j =>
    cases n with
    | zero => omega
    | succ n =>
      have e : i+j=n := by omega
      have hh := congrArg (fun t => t ≫ tensorDiagonalπ P Q i j n e) hz
      change (z ≫ (T).d (n+1) n) ≫ tensorDiagonalπ P Q i j n e = _ at hh
      rw [zero_comp, Category.assoc, tensorDiagonal_d, Preadditive.comp_add,
        ← Category.assoc, hzero (i+1) j (by omega) (by omega),zero_comp,zero_add,
        ← Category.assoc, Linear.comp_units_smul] at hh
      have hv := congrArg (fun x => (ComplexShape.ε c i)⁻¹ • x) hh
      change (z ≫ tensorDiagonalπ P Q i (j+1) (n+1) h) ≫ (P.X i ◁ Q.d (j+1) j) = 0
      simpa only [smul_smul, inv_mul_cancel, one_smul, smul_zero] using hv

theorem tensorDiagonal_boundary_top {E : CM.Ambient.{u}} (i j n : ℕ) (h : i+j=n)
    (w : E ⟶ P.X i ⊗ Q.X (j+1)) :
    (w ≫ ιMapBifunctor P Q (curriedTensor CM.Ambient.{u}) c i (j+1) (n+1)
      (by change i+(j+1)=n+1; omega)) ≫ (T).d (n+1) n ≫ tensorDiagonalπ P Q i j n h =
    w ≫ (ComplexShape.ε c i • (P.X i ◁ Q.d (j+1) j)) := by
  rw [Category.assoc, tensorDiagonal_d, Preadditive.comp_add,
    tensorDiagonalι_π_ne_assoc P Q i (j+1) (i+1) j (n+1) (by omega) (by omega) (by omega),
    zero_comp, zero_add, tensorDiagonalι_π_same_assoc]

theorem tensorDiagonal_boundary_above {E : CM.Ambient.{u}} (i j n : ℕ) (h : i+j=n)
    (w : E ⟶ P.X i ⊗ Q.X (j+1)) (a b : ℕ) (e : a+b=n) (ha : i<a) :
    (w ≫ ιMapBifunctor P Q (curriedTensor CM.Ambient.{u}) c i (j+1) (n+1)
      (by change i+(j+1)=n+1; omega)) ≫ (T).d (n+1) n ≫ tensorDiagonalπ P Q a b n e = 0 := by
  rw [Category.assoc, tensorDiagonal_d, Preadditive.comp_add,
    tensorDiagonalι_π_ne_assoc P Q i (j+1) (a+1) b (n+1) (by omega) (by omega) (by omega),
    zero_comp, tensorDiagonalι_π_ne_assoc P Q i (j+1) a (b+1) (n+1) (by omega) (by omega) (by omega),
    zero_comp, add_zero, comp_zero]
end
#print axioms tensorColumn_lift
#print axioms tensorDiagonal_top_cycle
#print axioms tensorDiagonal_boundary_above
end CM
