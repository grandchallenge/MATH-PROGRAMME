import CMDGCondensedCM4P3CMIntrinsicProjectiveMapping

noncomputable section
set_option backward.isDefEq.respectTransparency false
set_option maxHeartbeats 400000
open CategoryTheory CategoryTheory.Functor Limits MonoidalCategory HomologicalComplex HomologicalComplex.mapBifunctor
open scoped CM
namespace CM
section
variable {C : Type*} [Category* C] [Abelian C] [MonoidalCategory C]
  [MonoidalPreadditive C] [MonoidalClosed C]
local notation "c" => ComplexShape.down ℕ
local notation "K" => ChainComplex C ℕ
variable [∀ (P Q : ChainComplex C ℕ), P.HasMapBifunctor Q (curriedTensor C) c]
variable {J : Type*} [Category* J] [HasColimitsOfShape J C]

def diagonalTensorColimit (P : K) {F : J ⥤ K} {s : Cocone F} (hs : IsColimit s) (n : ℕ) :
    IsColimit ((((curriedTensor C).map₂HomologicalComplex c c c).obj P ⋙ eval C c n).mapCocone s) := by
  let T := ((curriedTensor C).map₂HomologicalComplex c c c).obj P
  let H := T ⋙ eval C c n
  let A (i j : ℕ) := eval C c j ⋙ tensorLeft (P.X i)
  let h (i j : ℕ) := isColimitOfPreserves (A i j) hs
  let l (i j : ℕ) (e : i+j=n) (t : Cocone (F ⋙ H)) : Cocone (F ⋙ A i j) :=
    { pt := t.pt
      ι := {
        app k := ιMapBifunctor P (F.obj k) (curriedTensor C) c i j n e ≫ t.ι.app k
        naturality k k' f := by
          change (P.X i ◁ (F.map f).f j) ≫ _ ≫ _ = _
          rw [← Category.assoc]
          have he := ι_mapBifunctorMap (𝟙 P) (F.map f) (curriedTensor C) c i j n e
          simp only [HomologicalComplex.id_f, CategoryTheory.Functor.map_id, NatTrans.id_app, Category.id_comp] at he
          change _ = (P.X i ◁ (F.map f).f j) ≫ _ at he
          rw [← he, Category.assoc]
          change ιMapBifunctor P (F.obj k) (curriedTensor C) c i j n e ≫ (F ⋙ H).map f ≫ t.ι.app k' = _
          rw [t.w f]
          change _ = _ ≫ 𝟙 t.pt
          exact (Category.comp_id _).symm
          } }
  refine {
    desc t := mapBifunctorDesc (fun i j e => (h i j).desc (l i j e t))
    fac t k := ?_
    uniq t m hm := ?_ }
  · apply mapBifunctor.hom_ext
    intro i j e
    change ιMapBifunctor P (F.obj k) (curriedTensor C) c i j n e ≫
      (mapBifunctorMap (𝟙 P) (s.ι.app k) (curriedTensor C) c).f n ≫ _ = _
    rw [ι_mapBifunctorMap_assoc, ι_mapBifunctorDesc]
    simp only [HomologicalComplex.id_f, CategoryTheory.Functor.map_id, NatTrans.id_app, Category.id_comp]
    exact (h i j).fac (l i j e t) k
  · apply mapBifunctor.hom_ext
    intro i j e
    rw [ι_mapBifunctorDesc]
    apply (h i j).hom_ext
    intro k
    rw [(h i j).fac]
    change (P.X i ◁ (s.ι.app k).f j) ≫ ιMapBifunctor P s.pt (curriedTensor C) c i j n e ≫ m = _
    rw [← Category.assoc]
    have he := ι_mapBifunctorMap (𝟙 P) (s.ι.app k) (curriedTensor C) c i j n e
    simp only [HomologicalComplex.id_f, CategoryTheory.Functor.map_id, NatTrans.id_app, Category.id_comp] at he
    change _ = (P.X i ◁ (s.ι.app k).f j) ≫ ιMapBifunctor P s.pt (curriedTensor C) c i j n e at he
    rw [← he, Category.assoc]
    exact congrArg (fun z => ιMapBifunctor P (F.obj k) (curriedTensor C) c i j n e ≫ z) (hm k)

theorem signedTensor_preservesColimitsOfShape (P : K) :
    PreservesColimitsOfShape J (((curriedTensor C).map₂HomologicalComplex c c c).obj P) :=
  HomologicalComplex.preservesColimitsOfShape_of_eval _ (fun n =>
    ⟨fun {_} => ⟨fun {_} hs => ⟨diagonalTensorColimit P hs n⟩⟩⟩)

end
#print axioms signedTensor_preservesColimitsOfShape
end CM
