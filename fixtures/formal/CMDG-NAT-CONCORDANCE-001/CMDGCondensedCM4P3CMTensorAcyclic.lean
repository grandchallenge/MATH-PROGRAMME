import CMDGCondensedCM4P3CMTensorCycleLift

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









/-! First-quadrant totalization of flat terms against an acyclic
complex is acyclic, by finite descending row elimination. -/
section
variable (P Q : ChainComplex CM.Ambient.{u} ℕ)
local notation "T" => mapBifunctor P Q (curriedTensor CM.Ambient) c

theorem tensorTotal_lift_cycle
    (hP : ∀ i, PreservesFiniteLimits (tensorLeft (P.X i)))
    (hQ : ∀ j, Q.ExactAt j) (n : ℕ) {E : CM.Ambient.{u}} [Projective E]
    (z : E ⟶ (T).X n) (hz : z ≫ (T).d n (n-1) = 0) :
    ∃ w : E ⟶ (T).X (n+1), w ≫ (T).d (n+1) n = z := by
  have aux (m : ℕ) (z : E ⟶ (T).X n)
      (hz : z ≫ (T).d n (n-1) = 0)
      (hzero : ∀ a b (e : a+b=n), m ≤ a → z ≫ tensorDiagonalπ P Q a b n e = 0) :
      ∃ w : E ⟶ (T).X (n+1), w ≫ (T).d (n+1) n = z := by
    induction m generalizing z with
    | zero =>
      refine ⟨0,?_⟩
      rw [zero_comp]
      apply tensorDiagonal_hom_ext
      intro a b e
      rw [zero_comp, hzero a b e (by omega)]
    | succ m ih =>
      by_cases hm : m ≤ n
      · let j := n-m
        have hj : m+j=n := by dsimp [j]; omega
        let x := z ≫ tensorDiagonalπ P Q m j n hj
        have hx := tensorDiagonal_top_cycle P Q m j n hj z hz
          (fun a b e ha => hzero a b e (by omega))
        obtain ⟨w,hw⟩ := tensorColumn_lift P Q m j (hP m) (hQ j) x hx
        let v : E ⟶ (T).X (n+1) :=
          ((ComplexShape.ε c m)⁻¹ • w) ≫
            ιMapBifunctor P Q (curriedTensor CM.Ambient.{u}) c m (j+1) (n+1)
              (by change m+(j+1)=n+1; omega)
        have hk : (v ≫ (T).d (n+1) n) ≫ tensorDiagonalπ P Q m j n hj = x := by
          rw [Category.assoc]
          dsimp only [v]
          rw [tensorDiagonal_boundary_top P Q m j n hj, Linear.units_smul_comp,
            Linear.comp_units_smul, smul_smul, inv_mul_cancel, one_smul, hw]
        let z' := z - v ≫ (T).d (n+1) n
        have hz' : z' ≫ (T).d n (n-1) = 0 := by
          dsimp only [z']
          rw [Preadditive.sub_comp, hz, Category.assoc, HomologicalComplex.d_comp_d, comp_zero, sub_zero]
        have hzero' : ∀ a b (e : a+b=n), m ≤ a →
            z' ≫ tensorDiagonalπ P Q a b n e = 0 := by
          intro a b e ha
          by_cases he : a=m
          · subst a
            have hb : b=j := by omega
            subst b
            dsimp only [z']
            rw [Preadditive.sub_comp, hk]
            exact sub_self _
          · dsimp only [z']
            rw [Preadditive.sub_comp, hzero a b e (by omega), Category.assoc]
            dsimp only [v]
            rw [tensorDiagonal_boundary_above P Q m j n hj _ a b e (by omega), sub_zero]
        obtain ⟨w',hw'⟩ := ih z' hz' hzero'
        refine ⟨w'+v,?_⟩
        rw [Preadditive.add_comp, hw']
        change (z - v ≫ (T).d (n+1) n) + v ≫ (T).d (n+1) n = z
        abel
      · exact ih z hz (fun a b e ha => by omega)
  exact aux (n+1) z hz (fun a b e ha => by omega)

local instance : EnoughProjectives CM.Ambient.{u} := ambientEnoughProjectives

theorem tensorTotal_exact_of_flat (hP : ∀ i, PreservesFiniteLimits (tensorLeft (P.X i)))
    (hQ : ∀ j, Q.ExactAt j) (n : ℕ) : (T).ExactAt n := by
  have hp : (ComplexShape.down ℕ).prev n = n+1 :=
    ComplexShape.prev_eq' _ (show (ComplexShape.down ℕ).Rel (n+1) n from rfl)
  have hn : (ComplexShape.down ℕ).next n = n-1 := by
    cases n with
    | zero => exact ComplexShape.next_eq_self' _ _ (by intro k; change ¬ (k+1=0); omega)
    | succ n => exact ComplexShape.next_eq' _ (show (ComplexShape.down ℕ).Rel (n+1) n from rfl)
  apply ((T).exactAt_iff' (n+1) n (n-1) hp hn).2
  let S := (T).sc' (n+1) n (n-1)
  change S.Exact
  obtain ⟨E⟩ := EnoughProjectives.presentation S.cycles
  let z := E.f ≫ S.iCycles
  have hz : z ≫ (T).d n (n-1) = 0 := by
    change (E.f ≫ S.iCycles) ≫ S.g = 0
    rw [Category.assoc, S.iCycles_g, comp_zero]
  obtain ⟨w,hw⟩ := tensorTotal_lift_cycle P Q hP hQ n z hz
  have hh : w ≫ S.toCycles = E.f := by
    apply (cancel_mono S.iCycles).1
    rw [Category.assoc, S.toCycles_i]
    exact hw
  haveI : Epi (w ≫ S.toCycles) := by rw [hh]; infer_instance
  letI : Epi S.toCycles := epi_of_epi w S.toCycles
  exact S.exact_iff_epi_toCycles.2 inferInstance
end
#print axioms tensorTotal_lift_cycle
#print axioms tensorTotal_exact_of_flat
end CM
