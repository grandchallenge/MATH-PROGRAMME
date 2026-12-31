import CMDGCondensedCM4P3CMTriangleComparison
import Mathlib.CategoryTheory.Triangulated.TStructure.TruncLTGE

/-! Finite Postnikov constructions and the comparison on their morphisms. -/
noncomputable section
set_option backward.isDefEq.respectTransparency false
set_option maxHeartbeats 200000
open CategoryTheory Limits Abelian DerivedCategory Pretriangulated
universe u v w t u' v' w' t'
namespace CM
section Abstract
variable {C : Type u} [Category.{v} C] [Abelian C] [HasDerivedCategory.{t} C]
  {D : Type u'} [Category.{v'} D] [Abelian D] [HasDerivedCategory.{t'} D]
  (F : C ⥤ D) [F.Additive] [PreservesFiniteLimits F] [PreservesFiniteColimits F]
  [HasExt.{w} C] [HasExt.{w'} D]

local notation "G" => F.mapDerivedCategory

omit [HasExt C] [HasExt D] in
theorem mapHomBij_iso {X Y X' Y' : DerivedCategory C} (a : X ≅ X') (b : Y ≅ Y')
    (h : MapHomBij G X Y) : MapHomBij G X' Y' := by
  have hh := (((G).mapIso a).homCongr ((G).mapIso b)).bijective.comp h
  have he : (G).map ∘ a.homCongr b =
      (((G).mapIso a).homCongr ((G).mapIso b)) ∘ (G).map := by
    funext f
    exact (G).map_homCongr a b f
  rw [← he] at hh
  exact (Function.Bijective.of_comp_iff (G).map (a.homCongr b).bijective).mp hh

omit [HasExt C] [HasExt D] in
theorem mapHomBij_shift {X Y : DerivedCategory C} (h : MapHomBij G X Y) (k : ℤ) :
    MapHomBij G (X⟦k⟧) (Y⟦k⟧) := by
  let S := shiftFunctor (DerivedCategory C) k
  let T := shiftFunctor (DerivedCategory D) k
  let a := ((G).commShiftIso k).app X
  let b := ((G).commShiftIso k).app Y
  have hS : Function.Bijective (S.map : (X ⟶ Y) → _) :=
    ⟨S.map_injective,S.map_surjective⟩
  have hT : Function.Bijective (T.map : ((G).obj X ⟶ (G).obj Y) → _) :=
    ⟨T.map_injective,T.map_surjective⟩
  have he : a.homCongr b ∘ (G).map ∘ S.map = T.map ∘ (G).map := by
    funext f
    change a.inv ≫ (G).map (S.map f) ≫ b.hom = T.map ((G).map f)
    have hh := ((G).commShiftIso k).hom.naturality f
    change (G).map (S.map f) ≫ b.hom = a.hom ≫ T.map ((G).map f) at hh
    rw [hh,Iso.inv_hom_id_assoc]
  have hh := hT.comp h
  rw [← he] at hh
  exact (Function.Bijective.of_comp_iff' (a.homCongr b).bijective (G).map).mp
    ((Function.Bijective.of_comp_iff (a.homCongr b ∘ (G).map) hS).mp hh)

omit [HasExt C] [HasExt D] in
theorem mapHomBij_zero_left (X Y : DerivedCategory C) (h : IsZero X) :
    MapHomBij G X Y := by
  constructor
  · intro f g _
    exact h.eq_of_src f g
  · intro g
    exact ⟨0, ((G).map_isZero h).eq_of_src _ _⟩

omit [HasExt C] [HasExt D] in
theorem mapHomBij_zero_right (X Y : DerivedCategory C) (h : IsZero Y) :
    MapHomBij G X Y := by
  constructor
  · intro f g _
    exact h.eq_of_tgt f g
  · intro g
    exact ⟨0, ((G).map_isZero h).eq_of_tgt _ _⟩

theorem derived_single_map_bijective
    (h : ∀ X Y : C, ∀ n, Function.Bijective (F.mapExtAddHom X Y n))
    (X Y : C) (m n : ℤ) :
    MapHomBij G ((singleFunctor C m).obj X) ((singleFunctor C n).obj Y) := by
  let a := ((singleFunctors C).shiftIso (-m) m 0 (by omega)).app X
  have hz := derived_heart_shift_map_bijective F h X Y (m-n)
  have hz' := mapHomBij_iso F (Iso.refl ((singleFunctor C 0).obj X))
      (((singleFunctors C).shiftIso (m-n) (n-m) 0 (by omega)).app Y) hz
  have hs := mapHomBij_shift F hz' (-m)
  exact mapHomBij_iso F a
    (((singleFunctors C).shiftIso (-m) n (n-m) (by omega)).app Y) hs
end Abstract

/-- The finite extension closure of all single objects, allowing isomorphisms
and zero objects. It is not assumed that complexes split as sums of their cohomology. -/
inductive FiniteHeart {C : Type u} [Category.{v} C] [Abelian C]
    [HasDerivedCategory.{t} C] : DerivedCategory C → Prop
  | single (A : C) (n : ℤ) : FiniteHeart ((singleFunctor C n).obj A)
  | zero (X) (h : IsZero X) : FiniteHeart X
  | iso {X Y} (e : X ≅ Y) (h : FiniteHeart X) : FiniteHeart Y
  | triangle (T : Triangle (DerivedCategory C)) (hT : T ∈ distTriang _)
      (h₁ : FiniteHeart T.obj₁) (h₃ : FiniteHeart T.obj₃) : FiniteHeart T.obj₂

section Bounded
variable {C : Type u} [Category.{v} C] [Abelian C] [HasDerivedCategory.{t} C]
local notation "tt" => (DerivedCategory.TStructure.t (C := C))

theorem bounded_finiteHeart (X : DerivedCategory C) (a : ℤ) (n : ℕ)
    (ha : X.IsGE a) (hb : X.IsLE (a+n)) : FiniteHeart X := by
  induction n generalizing X a with
  | zero =>
    letI := ha
    letI : X.IsLE a := by simpa using hb
    obtain ⟨A,⟨e⟩⟩ := X.exists_iso_singleFunctor_obj_of_isGE_of_isLE a
    exact FiniteHeart.iso e.symm (FiniteHeart.single A a)
  | succ n ih =>
    letI := ha
    letI := hb
    let T := ((tt).triangleLTGE (a+1)).obj X
    have hT := (tt).triangleLTGE_distinguished (a+1) X
    have h₁ : T.obj₁.IsGE a := by
      change (((tt).truncLT (a+1)).obj X).IsGE a
      infer_instance
    have h₂ : T.obj₁.IsLE a := by
      have h : T.obj₁.IsLE (a+1-1) := by dsimp [T]; infer_instance
      simpa using h
    have h₃ : T.obj₃.IsGE (a+1) := by dsimp [T]; infer_instance
    have h₄ : T.obj₃.IsLE ((a+1)+n) := by
      have h : T.obj₃.IsLE (a+(n+1 : ℕ)) := by
        change (((tt).truncGE (a+1)).obj X).IsLE (a+(n+1 : ℕ))
        infer_instance
      convert h using 1; omega
    letI := h₁
    letI := h₂
    obtain ⟨A,⟨e⟩⟩ := T.obj₁.exists_iso_singleFunctor_obj_of_isGE_of_isLE a
    exact FiniteHeart.triangle T hT (FiniteHeart.iso e.symm (FiniteHeart.single A a))
      (ih T.obj₃ (a+1) h₃ h₄)

end Bounded
#print axioms derived_single_map_bijective
#print axioms bounded_finiteHeart
end CM
