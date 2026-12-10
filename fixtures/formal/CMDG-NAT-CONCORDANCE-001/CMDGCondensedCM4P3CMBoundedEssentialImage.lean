import CMDGCondensedCM4P3CMTruncationCohomology

/-! Lift the actual connecting morphisms through the fully faithful
finite-heart comparison. No splitting of the truncation tower is used. -/
noncomputable section
set_option backward.isDefEq.respectTransparency false
set_option maxHeartbeats 120000
open CategoryTheory Limits Abelian DerivedCategory Pretriangulated ZeroObject
universe u v w t u' v' w' t'
namespace CM
section Abstract
variable {C : Type u} [Category.{v} C] [Abelian C] [HasDerivedCategory.{t} C]
  {D : Type u'} [Category.{v'} D] [Abelian D] [HasDerivedCategory.{t'} D]
  (F : C ⥤ D) [F.Additive] [PreservesFiniteLimits F] [PreservesFiniteColimits F]
  [HasExt.{w} C] [HasExt.{w'} D]
local notation "G" => F.mapDerivedCategory

def FiniteDerivedImage (K : DerivedCategory D) : Prop :=
  ∃ X : DerivedCategory C, FiniteHeart X ∧ Nonempty ((G).obj X ≅ K)

omit [HasExt C] [HasExt D] in
theorem finiteDerivedImage_iso {K L : DerivedCategory D} (e : K ≅ L)
    (h : FiniteDerivedImage F K) : FiniteDerivedImage F L := by
  obtain ⟨X,hX,⟨f⟩⟩ := h
  exact ⟨X,hX,⟨f ≪≫ e⟩⟩

omit [HasExt C] [HasExt D] in
theorem finiteDerivedImage_zero (K : DerivedCategory D) (h : IsZero K) :
    FiniteDerivedImage F K :=
  ⟨0,FiniteHeart.zero _ (isZero_zero _),⟨((G).map_isZero (isZero_zero _)).iso h⟩⟩

theorem finiteDerivedImage_triangle
    (h : ∀ X Y : C, ∀ n, Function.Bijective (F.mapExtAddHom X Y n))
    (T : Triangle (DerivedCategory D)) (hT : T ∈ distTriang _)
    (h₁ : FiniteDerivedImage F T.obj₁) (h₃ : FiniteDerivedImage F T.obj₃) :
    FiniteDerivedImage F T.obj₂ := by
  obtain ⟨A,hA,⟨eA⟩⟩ := h₁
  obtain ⟨B,hB,⟨eB⟩⟩ := h₃
  let s := ((G).commShiftIso (1 : ℤ)).app A
  let e : (G).obj B ⟶ (G).obj (A⟦(1 : ℤ)⟧) :=
    eB.hom ≫ T.mor₃ ≫ (shiftFunctor _ (1 : ℤ)).map eA.inv ≫ s.inv
  have hm : MapHomBij G B (A⟦(1 : ℤ)⟧) :=
    finiteHeart_mapBij F h hB (finiteHeart_shift hA 1)
  obtain ⟨g,hg⟩ := hm.surjective e
  obtain ⟨X,f₁,f₂,hX⟩ := distinguished_cocone_triangle₂ g
  let U := Triangle.mk f₁ f₂ g
  have hU : U ∈ distTriang _ := hX
  have hc : ((G).mapTriangle.obj U).mor₃ ≫ (shiftFunctor _ (1 : ℤ)).map eA.hom =
      eB.hom ≫ T.mor₃ := by
    change ((G).map g ≫ s.hom) ≫ (shiftFunctor _ (1 : ℤ)).map eA.hom = _
    rw [hg]
    simp [e,Category.assoc,← Functor.map_comp]
  let a := isoTriangleOfIso₁₃ ((G).mapTriangle.obj U) T
    ((G).map_distinguished U hU) hT eA eB hc
  exact ⟨X,FiniteHeart.triangle U hU hA hB,⟨Triangle.π₂.mapIso a⟩⟩

omit [HasExt C] [HasExt D] in
omit [HasDerivedCategory C] [HasDerivedCategory D] [PreservesFiniteLimits F] [PreservesFiniteColimits F] in
theorem cohomology_essImage_zero (K : D) (hK : IsZero K) : F.essImage K :=
  ⟨0,⟨(F.map_isZero (isZero_zero _)).iso hK⟩⟩

omit [HasExt C] [HasExt D] in
theorem single_degree_image (K : DerivedCategory D) (n : ℤ) (ha : K.IsGE n) (hb : K.IsLE n)
    (h : F.essImage ((homologyFunctor D n).obj K)) : FiniteDerivedImage F K := by
  letI := ha
  letI := hb
  obtain ⟨B,⟨e⟩⟩ := K.exists_iso_singleFunctor_obj_of_isGE_of_isLE n
  obtain ⟨A,⟨f⟩⟩ := h
  let g : F.obj A ≅ B := f ≪≫ (homologyFunctor D n).mapIso e ≪≫
    (singleFunctorCompHomologyFunctorIso D n).app B
  exact ⟨(singleFunctor C n).obj A,FiniteHeart.single A n,
    ⟨(F.mapDerivedCategorySingleFunctor n).app A ≪≫
      (singleFunctor D n).mapIso g ≪≫ e.symm⟩⟩

theorem bounded_cohomology_image
    (h : ∀ X Y : C, ∀ n, Function.Bijective (F.mapExtAddHom X Y n))
    (K : DerivedCategory D) (a : ℤ) (n : ℕ)
    (ha : K.IsGE a) (hb : K.IsLE (a+n))
    (hK : ∀ i : ℤ, F.essImage ((homologyFunctor D i).obj K)) :
    FiniteDerivedImage F K := by
  induction n generalizing K a with
  | zero => exact single_degree_image F K a ha (by simpa using hb) (hK a)
  | succ n ih =>
    let tt := DerivedCategory.TStructure.t (C := D)
    letI := ha
    letI := hb
    let T := (tt.triangleLTGE (a+1)).obj K
    have hT := tt.triangleLTGE_distinguished (a+1) K
    have h₁ : T.obj₁.IsGE a := by
      change ((tt.truncLT (a+1)).obj K).IsGE a
      infer_instance
    have h₂ : T.obj₁.IsLE a := by
      have hh : T.obj₁.IsLE (a+1-1) := by dsimp [T]; infer_instance
      simpa using hh
    have h₃ : T.obj₃.IsGE (a+1) := by dsimp [T]; infer_instance
    have h₄ : T.obj₃.IsLE ((a+1)+n) := by
      have hh : T.obj₃.IsLE (a+(n+1 : ℕ)) := by
        change ((tt.truncGE (a+1)).obj K).IsLE (a+(n+1 : ℕ))
        infer_instance
      convert hh using 1; omega
    have hlow := triangle_low_cohomologyIso T hT (a+1) a h₃ (by omega)
    have hleft : F.essImage ((homologyFunctor D a).obj T.obj₁) := by
      obtain ⟨A,⟨e⟩⟩ := hK a
      exact ⟨A,⟨e ≪≫ hlow.symm⟩⟩
    have hright (i : ℤ) : F.essImage ((homologyFunctor D i).obj T.obj₃) := by
      by_cases hi : i < a+1
      · letI := h₃
        exact cohomology_essImage_zero F _ (isZero_of_isGE T.obj₃ (a+1) i hi)
      · have hle : T.obj₁.IsLE (a+1-1) := by simpa using h₂
        obtain ⟨A,⟨e⟩⟩ := hK i
        exact ⟨A,⟨e ≪≫ triangle_high_cohomologyIso T hT (a+1) i hle (by omega)⟩⟩
    exact finiteDerivedImage_triangle F h T hT
      (single_degree_image F _ a h₁ h₂ hleft)
      (ih T.obj₃ (a+1) h₃ h₄ hright)

end Abstract
#print axioms finiteDerivedImage_triangle
#print axioms single_degree_image
#print axioms bounded_cohomology_image
end CM
