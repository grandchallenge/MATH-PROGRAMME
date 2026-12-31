import CMDGCondensedCM4P3CMDerivedHeart

/-! Five-term comparison on both sides of Hom for actual distinguished
triangles. Use the first two arrows of the three rotations, so that
commutation with shifts is not hidden inside a sign convention. -/
noncomputable section
set_option backward.isDefEq.respectTransparency false
set_option maxHeartbeats 200000
open CategoryTheory Limits Preadditive Pretriangulated
universe u v u' v'
namespace CM
variable {C : Type u} [Category.{v} C] [HasZeroObject C] [HasShift C ℤ]
  [Preadditive C] [∀ n : ℤ, (shiftFunctor C n).Additive] [Pretriangulated C]
  {D : Type u'} [Category.{v'} D] [HasZeroObject D] [HasShift D ℤ]
  [Preadditive D] [∀ n : ℤ, (shiftFunctor D n).Additive] [Pretriangulated D]
  (F : C ⥤ D) [F.Additive] [F.CommShift ℤ] [F.IsTriangulated]

abbrev MapHomBij (X Y : C) := Function.Bijective (F.map : (X ⟶ Y) → _)

theorem hom_pair_exact (T : Triangle C) (hT : T ∈ distTriang C) (X : C) :
    Function.Exact (rightComp X T.mor₁) (rightComp X T.mor₂) := by
  intro f
  change f ≫ T.mor₂ = 0 ↔ f ∈ Set.range (rightComp X T.mor₁)
  constructor
  · intro h
    obtain ⟨g,hg⟩ := T.coyoneda_exact₂ hT f h
    exact ⟨g,hg.symm⟩
  · rintro ⟨g,rfl⟩
    change (g ≫ T.mor₁) ≫ T.mor₂ = 0
    rw [Category.assoc,comp_distTriang_mor_zero₁₂ _ hT,comp_zero]

theorem hom_pair_exact_contra (T : Triangle C) (hT : T ∈ distTriang C) (Y : C) :
    Function.Exact (leftComp Y T.mor₂) (leftComp Y T.mor₁) := by
  intro f
  change T.mor₁ ≫ f = 0 ↔ f ∈ Set.range (leftComp Y T.mor₂)
  constructor
  · intro h
    obtain ⟨g,hg⟩ := T.yoneda_exact₂ hT f h
    exact ⟨g,hg.symm⟩
  · rintro ⟨g,rfl⟩
    change T.mor₁ ≫ T.mor₂ ≫ g = 0
    rw [← Category.assoc,comp_distTriang_mor_zero₁₂ _ hT,zero_comp]

theorem triangle_cov_map_bijective (T : Triangle C) (hT : T ∈ distTriang C) (X : C)
    (h₁ : MapHomBij F X (T.obj₃⟦(-1 : ℤ)⟧))
    (h₂ : MapHomBij F X T.obj₁) (h₄ : MapHomBij F X T.obj₃)
    (h₅ : MapHomBij F X (T.obj₁⟦(1 : ℤ)⟧)) :
    MapHomBij F X T.obj₂ := by
  let a := T.invRotate.mor₁
  let b := T.mor₁
  let c := T.mor₂
  let d := T.mor₃
  have commute {A B : C} (f : A ⟶ B) :
      (rightComp (F.obj X) (F.map f)).comp F.mapAddHom =
        F.mapAddHom.comp (rightComp X f) := by
    ext g
    exact (F.map_comp g f).symm
  exact AddMonoidHom.bijective_of_surjective_of_bijective_of_bijective_of_injective
    (rightComp X a) (rightComp X b) (rightComp X c) (rightComp X d)
    (rightComp (F.obj X) (F.map a)) (rightComp (F.obj X) (F.map b))
    (rightComp (F.obj X) (F.map c)) (rightComp (F.obj X) (F.map d))
    F.mapAddHom F.mapAddHom F.mapAddHom F.mapAddHom F.mapAddHom
    (commute a) (commute b) (commute c) (commute d)
    (hom_pair_exact T.invRotate (inv_rot_of_distTriang _ hT) X)
    (hom_pair_exact T hT X)
    (hom_pair_exact T.rotate (rot_of_distTriang _ hT) X)
    (hom_pair_exact (F.mapTriangle.obj T.invRotate)
      (F.map_distinguished _ (inv_rot_of_distTriang _ hT)) (F.obj X))
    (hom_pair_exact (F.mapTriangle.obj T) (F.map_distinguished _ hT) (F.obj X))
    (hom_pair_exact (F.mapTriangle.obj T.rotate)
      (F.map_distinguished _ (rot_of_distTriang _ hT)) (F.obj X))
    h₁.surjective h₂ h₄ h₅.injective

theorem triangle_contra_map_bijective (T : Triangle C) (hT : T ∈ distTriang C) (Y : C)
    (h₁ : MapHomBij F (T.obj₁⟦(1 : ℤ)⟧) Y)
    (h₂ : MapHomBij F T.obj₃ Y) (h₄ : MapHomBij F T.obj₁ Y)
    (h₅ : MapHomBij F (T.obj₃⟦(-1 : ℤ)⟧) Y) :
    MapHomBij F T.obj₂ Y := by
  let a := T.invRotate.mor₁
  let b := T.mor₁
  let c := T.mor₂
  let d := T.mor₃
  have commute {A B : C} (f : A ⟶ B) :
      (leftComp (F.obj Y) (F.map f)).comp F.mapAddHom =
        F.mapAddHom.comp (leftComp Y f) := by
    ext g
    exact (F.map_comp f g).symm
  exact AddMonoidHom.bijective_of_surjective_of_bijective_of_bijective_of_injective
    (leftComp Y d) (leftComp Y c) (leftComp Y b) (leftComp Y a)
    (leftComp (F.obj Y) (F.map d)) (leftComp (F.obj Y) (F.map c))
    (leftComp (F.obj Y) (F.map b)) (leftComp (F.obj Y) (F.map a))
    F.mapAddHom F.mapAddHom F.mapAddHom F.mapAddHom F.mapAddHom
    (commute d) (commute c) (commute b) (commute a)
    (hom_pair_exact_contra T.rotate (rot_of_distTriang _ hT) Y)
    (hom_pair_exact_contra T hT Y)
    (hom_pair_exact_contra T.invRotate (inv_rot_of_distTriang _ hT) Y)
    (hom_pair_exact_contra (F.mapTriangle.obj T.rotate)
      (F.map_distinguished _ (rot_of_distTriang _ hT)) (F.obj Y))
    (hom_pair_exact_contra (F.mapTriangle.obj T) (F.map_distinguished _ hT) (F.obj Y))
    (hom_pair_exact_contra (F.mapTriangle.obj T.invRotate)
      (F.map_distinguished _ (inv_rot_of_distTriang _ hT)) (F.obj Y))
    h₁.surjective h₂ h₄ h₅.injective

#print axioms triangle_cov_map_bijective
#print axioms triangle_contra_map_bijective
end CM
