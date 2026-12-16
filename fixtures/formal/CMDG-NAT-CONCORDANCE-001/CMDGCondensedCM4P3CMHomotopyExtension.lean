import CMDGCondensedCM4P3CMChainInternalHom

noncomputable section
set_option backward.isDefEq.respectTransparency false
set_option maxHeartbeats 400000
open CategoryTheory Limits MonoidalCategory HomologicalComplex HomologicalComplex.mapBifunctor
namespace CM
section
variable {C : Type*} [Category* C] [Abelian C]
local notation "c" => ComplexShape.down ℕ
local notation "K" => ChainComplex C ℕ

def extendNullHomotopic {A B D : K} (i : A ⟶ B) (r : ∀ n, B.X n ⟶ A.X n)
    (_hr : ∀ n, i.f n ≫ r n = 𝟙 _) {f : A ⟶ D} (h : Homotopy f 0) :
    B ⟶ D :=
  Homotopy.nullHomotopicMap (fun n m => r n ≫ h.hom n m)

theorem extendNullHomotopic_fac {A B D : K} (i : A ⟶ B) (r : ∀ n, B.X n ⟶ A.X n)
    (hr : ∀ n, i.f n ≫ r n = 𝟙 _) {f : A ⟶ D} (h : Homotopy f 0) :
    i ≫ extendNullHomotopic i r hr h = f := by
  unfold extendNullHomotopic
  rw [Homotopy.comp_nullHomotopicMap]
  have he : (fun n m => i.f n ≫ r n ≫ h.hom n m) = h.hom := by
    funext n m
    rw [← Category.assoc, hr, Category.id_comp]
  rw [he]
  apply Hom.ext
  funext n
  change dNext n h.hom + prevD n h.hom = f.f n
  exact (by simpa only [zero_f, add_zero] using (h.comm n).symm)

end

section
variable {C : Type*} [Category* C] [Abelian C] [MonoidalCategory C]
  [MonoidalPreadditive C]
local notation "c" => ComplexShape.down ℕ
local notation "K" => ChainComplex C ℕ
variable [∀ (P Q : ChainComplex C ℕ), P.HasMapBifunctor Q (curriedTensor C) c]

def signedTensorDegreeRetraction (P : K) {A B : K} (r : ∀ n, B.X n ⟶ A.X n) (n : ℕ) :
    (mapBifunctor P B (curriedTensor C) c).X n ⟶ (mapBifunctor P A (curriedTensor C) c).X n :=
  mapBifunctorDesc (fun i j e => (P.X i ◁ r j) ≫ ιMapBifunctor P A (curriedTensor C) c i j n e)

theorem signedTensorDegreeRetraction_fac (P : K) {A B : K} (i : A ⟶ B)
    (r : ∀ n, B.X n ⟶ A.X n) (hr : ∀ n, i.f n ≫ r n = 𝟙 _) (n : ℕ) :
    (mapBifunctorMap (𝟙 P) i (curriedTensor C) c).f n ≫ signedTensorDegreeRetraction P r n = 𝟙 _ := by
  apply mapBifunctor.hom_ext
  intro a b e
  unfold signedTensorDegreeRetraction
  rw [ι_mapBifunctorMap_assoc, ι_mapBifunctorDesc]
  simp only [HomologicalComplex.id_f, CategoryTheory.Functor.map_id, NatTrans.id_app, Category.id_comp, Category.comp_id]
  change (P.X a ◁ i.f b) ≫ (P.X a ◁ r b) ≫ _ = _
  rw [← whiskerLeft_comp_assoc, hr, whiskerLeft_id, Category.id_comp]

end
#print axioms extendNullHomotopic_fac
#print axioms signedTensorDegreeRetraction_fac
end CM
