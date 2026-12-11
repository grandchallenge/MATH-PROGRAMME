import CMDGCondensedCM4P3CMFiniteHeartComparison

/-! Full faithfulness for bounded derived objects by two independent
inductions through finite extension constructions. -/
noncomputable section
set_option backward.isDefEq.respectTransparency false
set_option maxHeartbeats 60000
open CategoryTheory Limits Abelian DerivedCategory Pretriangulated
universe u v w t u' v' w' t'
namespace CM
section Shift
variable {C : Type u} [Category.{v} C] [Abelian C] [HasDerivedCategory.{t} C]

theorem finiteHeart_shift {X : DerivedCategory C} (h : FiniteHeart X) (k : ℤ) :
    FiniteHeart (X⟦k⟧) := by
  induction h with
  | single A n =>
    exact FiniteHeart.iso (((singleFunctors C).shiftIso k (n-k) n (by omega)).app A).symm
      (FiniteHeart.single A (n-k))
  | zero X h => exact FiniteHeart.zero _ ((shiftFunctor _ k).map_isZero h)
  | iso e h ih => exact FiniteHeart.iso ((shiftFunctor _ k).mapIso e) ih
  | triangle T hT h₁ h₃ ih₁ ih₃ =>
    exact FiniteHeart.triangle ((Triangle.shiftFunctor _ k).obj T)
      (Triangle.shift_distinguished _ hT k) ih₁ ih₃

theorem finiteHeart_of_bounds (X : DerivedCategory C) (a b : ℤ)
    (ha : X.IsGE a) (hb : X.IsLE b) : FiniteHeart X := by
  by_cases hab : a ≤ b
  · have h : a + ((b-a).toNat : ℤ) = b := by omega
    exact bounded_finiteHeart X a (b-a).toNat ha (h.symm ▸ hb)
  · letI := ha
    letI := hb
    exact FiniteHeart.zero X (DerivedCategory.TStructure.t.isZero X b a (by omega))
end Shift

section Compare
variable {C : Type u} [Category.{v} C] [Abelian C] [HasDerivedCategory.{t} C]
  {D : Type u'} [Category.{v'} D] [Abelian D] [HasDerivedCategory.{t'} D]
  (F : C ⥤ D) [F.Additive] [PreservesFiniteLimits F] [PreservesFiniteColimits F]
  [HasExt.{w} C] [HasExt.{w'} D]
local notation "G" => F.mapDerivedCategory

omit [HasExt C] [HasExt D] in
theorem single_shift_target_mapBij (A : C) (m : ℤ) (Y : DerivedCategory C)
    (h : ∀ n : ℤ, MapHomBij G ((singleFunctor C n).obj A) Y) (k : ℤ) :
    MapHomBij G ((singleFunctor C m).obj A) (Y⟦k⟧) := by
  let U := (singleFunctor C (k+m)).obj A
  have hU : MapHomBij G U Y := h (k+m)
  have hs : MapHomBij G (U⟦k⟧) (Y⟦k⟧) := mapHomBij_shift F hU k
  let e : U⟦k⟧ ≅ (singleFunctor C m).obj A :=
    ((singleFunctors C).shiftIso k m (k+m) rfl).app A
  exact mapHomBij_iso F e (Iso.refl (Y⟦k⟧)) hs

theorem single_finiteHeart_mapBij
    (h : ∀ X Y : C, ∀ n, Function.Bijective (F.mapExtAddHom X Y n))
    {Y : DerivedCategory C} (hY : FiniteHeart Y) (A : C) (m : ℤ) :
    MapHomBij G ((singleFunctor C m).obj A) Y := by
  induction hY generalizing m with
  | single B n => exact derived_single_map_bijective F h A B m n
  | zero Y hz => exact mapHomBij_zero_right F _ _ hz
  | iso e hY ih => exact mapHomBij_iso F (Iso.refl _) e (ih m)
  | triangle T hT h₁ h₃ ih₁ ih₃ =>
    exact triangle_cov_map_bijective G T hT _ (single_shift_target_mapBij F A m T.obj₃ ih₃ (-1))
      (ih₁ m) (ih₃ m) (single_shift_target_mapBij F A m T.obj₁ ih₁ 1)

omit [HasExt C] [HasExt D] in
theorem shift_source_finiteHeart_mapBij (X Y : DerivedCategory C) (hY : FiniteHeart Y)
    (h : ∀ Z : DerivedCategory C, FiniteHeart Z → MapHomBij G X Z) (k : ℤ) :
    MapHomBij G (X⟦k⟧) Y := by
  let Z := Y⟦-k⟧
  have hZ : FiniteHeart Z := finiteHeart_shift hY (-k)
  have hh : MapHomBij G X Z := h Z hZ
  have hs : MapHomBij G (X⟦k⟧) (Z⟦k⟧) := mapHomBij_shift F hh k
  let e : Z⟦k⟧ ≅ Y :=
    (shiftFunctorAdd' (DerivedCategory C) (-k) k 0 (by omega)).symm.app Y ≪≫
      (shiftFunctorZero (DerivedCategory C) ℤ).app Y
  exact mapHomBij_iso F (Iso.refl (X⟦k⟧)) e hs

theorem finiteHeart_mapBij
    (h : ∀ X Y : C, ∀ n, Function.Bijective (F.mapExtAddHom X Y n))
    {X Y : DerivedCategory C} (hX : FiniteHeart X) (hY : FiniteHeart Y) :
    MapHomBij G X Y := by
  induction hX generalizing Y with
  | single A m => exact single_finiteHeart_mapBij F h hY A m
  | zero X hz => exact mapHomBij_zero_left F _ _ hz
  | iso e hX ih => exact mapHomBij_iso F e (Iso.refl _) (ih hY)
  | triangle T hT h₁ h₃ ih₁ ih₃ =>
    exact triangle_contra_map_bijective G T hT Y
      (shift_source_finiteHeart_mapBij F T.obj₁ Y hY (fun _ hZ => ih₁ hZ) 1)
      (ih₃ hY) (ih₁ hY)
      (shift_source_finiteHeart_mapBij F T.obj₃ Y hY (fun _ hZ => ih₃ hZ) (-1))

theorem boundedDerived_mapBij
    (h : ∀ X Y : C, ∀ n, Function.Bijective (F.mapExtAddHom X Y n))
    (X Y : DerivedCategory C) (a b c d : ℤ)
    (ha : X.IsGE a) (hb : X.IsLE b) (hc : Y.IsGE c) (hd : Y.IsLE d) :
    MapHomBij G X Y :=
  finiteHeart_mapBij F h (finiteHeart_of_bounds X a b ha hb) (finiteHeart_of_bounds Y c d hc hd)

end Compare
#print axioms finiteHeart_shift
#print axioms finiteHeart_of_bounds
#print axioms boundedDerived_mapBij
end CM
