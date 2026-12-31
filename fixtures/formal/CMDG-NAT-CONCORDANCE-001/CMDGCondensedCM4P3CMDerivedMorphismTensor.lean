import CMDGCondensedCM4P3CMProjectiveDerivedDescent

/-! Tensor morphisms in the actual derived category, independent of
representatives and compatible with composition. -/
noncomputable section
set_option backward.isDefEq.respectTransparency false
set_option maxHeartbeats 150000
open CategoryTheory Limits HomologicalComplex
namespace CM
section
variable {C : Type*} [Category* C] [Abelian C] [HasDerivedCategory C]
abbrev modelObj (P : ChainComplex C ℕ) :=
  (projectiveModelLocalization (C := C)).obj ((HomotopyCategory.quotient C _).obj P)
def modelMap {P Q : ChainComplex C ℕ} (f : P ⟶ Q) : modelObj P ⟶ modelObj Q :=
  (projectiveModelLocalization (C := C)).map ((HomotopyCategory.quotient C _).map f)

@[simp] theorem modelMap_id (P : ChainComplex C ℕ) :
    modelMap (𝟙 P) = 𝟙 (modelObj P) := by
  unfold modelMap
  rw [CategoryTheory.Functor.map_id, CategoryTheory.Functor.map_id]

@[simp] theorem modelMap_comp {P Q R : ChainComplex C ℕ} (f : P ⟶ Q) (g : Q ⟶ R) :
    modelMap (f ≫ g) = modelMap f ≫ modelMap g := by
  unfold modelMap
  rw [Functor.map_comp, Functor.map_comp]

theorem modelMap_homotopy {P Q : ChainComplex C ℕ} {f g : P ⟶ Q}
    (h : Homotopy f g) : modelMap f = modelMap g := by
  unfold modelMap
  rw [HomotopyCategory.eq_of_homotopy f g h]

def derivedRepresentative {P Q : ChainComplex C ℕ} [∀ n, Projective (P.X n)]
    (f : modelObj P ⟶ modelObj Q) : P ⟶ Q :=
  Classical.choose (projectiveDerivedMap_exists P Q f)

@[simp] theorem modelMap_derivedRepresentative {P Q : ChainComplex C ℕ}
    [∀ n, Projective (P.X n)] (f : modelObj P ⟶ modelObj Q) :
    modelMap (derivedRepresentative f) = f :=
  Classical.choose_spec (projectiveDerivedMap_exists P Q f)

theorem roof_normalForm {C : Type*} [Category* C] [Abelian C] [HasDerivedCategory C]
    [EnoughProjectives C] {P Q X : ChainComplex C ℕ}
    [∀ n, Projective (P.X n)] (s : X ⟶ P) (f : X ⟶ Q) (hs : QuasiIso s) :
    ∃ g : P ⟶ Q, modelMap s ≫ modelMap g = modelMap f := by
  letI : IsIso (modelMap s) := projectiveModelLocalization_isIso s hs
  obtain ⟨g,hg⟩ := projectiveDerivedMap_exists P Q (inv (modelMap s) ≫ modelMap f)
  exact ⟨g,by rw [show modelMap g = _ from hg]; simp⟩

theorem roof_normalForm_unique {P Q X : ChainComplex C ℕ}
    [∀ n, Projective (P.X n)] (s : X ⟶ P) (hs : QuasiIso s)
    (f g : P ⟶ Q) (h : modelMap s ≫ modelMap f = modelMap s ≫ modelMap g) :
    Nonempty (Homotopy f g) := by
  letI : IsIso (modelMap s) := projectiveModelLocalization_isIso s hs
  exact (projectiveDerivedMap_eq_iff_homotopy f g).1 ((cancel_epi (modelMap s)).1 h)
end

section Tensor
variable {C D : Type*} [Category* C] [Category* D] [Abelian C] [Abelian D]
    [HasDerivedCategory C] [HasDerivedCategory D]
variable (F : C ⥤ C ⥤ D) [F.Additive] [∀ X, (F.obj X).Additive]
local notation "c" => ComplexShape.down ℕ
variable [∀ (K Q : ChainComplex C ℕ), K.HasMapBifunctor Q F c]

theorem modelTensorMap_congr {P Q R S : ChainComplex C ℕ}
    [∀ n, Projective (P.X n)] [∀ n, Projective (Q.X n)]
    {f f' : P ⟶ R} {g g' : Q ⟶ S}
    (hf : modelMap f = modelMap f') (hg : modelMap g = modelMap g') :
    modelMap (mapBifunctorMap f g F c) = modelMap (mapBifunctorMap f' g' F c) := by
  obtain ⟨a⟩ := (projectiveDerivedMap_eq_iff_homotopy f f').1 hf
  obtain ⟨b⟩ := (projectiveDerivedMap_eq_iff_homotopy g g').1 hg
  exact modelMap_homotopy ((mapBifunctorMapHomotopy₁ a g F c).trans
    (mapBifunctorMapHomotopy₂ f' b F c))

def modelDerivedTensorMap {P Q R S : ChainComplex C ℕ}
    [∀ n, Projective (P.X n)] [∀ n, Projective (Q.X n)]
    (f : modelObj P ⟶ modelObj R) (g : modelObj Q ⟶ modelObj S) :
    modelObj (mapBifunctor P Q F c) ⟶ modelObj (mapBifunctor R S F c) :=
  modelMap (mapBifunctorMap (derivedRepresentative f) (derivedRepresentative g) F c)

@[simp] theorem modelDerivedTensorMap_modelMap {P Q R S : ChainComplex C ℕ}
    [∀ n, Projective (P.X n)] [∀ n, Projective (Q.X n)]
    (f : P ⟶ R) (g : Q ⟶ S) :
    modelDerivedTensorMap F (modelMap f) (modelMap g) =
      modelMap (mapBifunctorMap f g F c) :=
  modelTensorMap_congr F (modelMap_derivedRepresentative _) (modelMap_derivedRepresentative _)

theorem modelDerivedTensorMap_id (P Q : ChainComplex C ℕ)
    [∀ n, Projective (P.X n)] [∀ n, Projective (Q.X n)] :
    modelDerivedTensorMap F (𝟙 (modelObj P)) (𝟙 (modelObj Q)) = 𝟙 _ := by
  have h := modelDerivedTensorMap_modelMap F (𝟙 P) (𝟙 Q)
  rw [tensorMap_id] at h
  simpa only [modelMap_id] using h

theorem modelDerivedTensorMap_comp {P Q R U V W : ChainComplex C ℕ}
    [∀ n, Projective (P.X n)] [∀ n, Projective (Q.X n)]
    [∀ n, Projective (U.X n)] [∀ n, Projective (V.X n)]
    (f : modelObj P ⟶ modelObj Q) (g : modelObj Q ⟶ modelObj R)
    (a : modelObj U ⟶ modelObj V) (b : modelObj V ⟶ modelObj W) :
    modelDerivedTensorMap F (f ≫ g) (a ≫ b) =
      modelDerivedTensorMap F f a ≫ modelDerivedTensorMap F g b := by
  obtain ⟨f,rfl⟩ := projectiveDerivedMap_exists P Q f
  obtain ⟨g,rfl⟩ := projectiveDerivedMap_exists Q R g
  obtain ⟨a,rfl⟩ := projectiveDerivedMap_exists U V a
  obtain ⟨b,rfl⟩ := projectiveDerivedMap_exists V W b
  change modelDerivedTensorMap F (modelMap f ≫ modelMap g) (modelMap a ≫ modelMap b) = modelDerivedTensorMap F (modelMap f) (modelMap a) ≫ modelDerivedTensorMap F (modelMap g) (modelMap b)
  have hfg : modelMap (f ≫ g) = modelMap f ≫ modelMap g := by simp [modelMap]
  have hab : modelMap (a ≫ b) = modelMap a ≫ modelMap b := by simp [modelMap]
  rw [← hfg, ← hab]
  rw [modelDerivedTensorMap_modelMap,modelDerivedTensorMap_modelMap,modelDerivedTensorMap_modelMap, tensorMap_comp, modelMap_comp]
end Tensor
#print axioms roof_normalForm
#print axioms roof_normalForm_unique
#print axioms modelDerivedTensorMap_modelMap
#print axioms modelDerivedTensorMap_comp
end CM
