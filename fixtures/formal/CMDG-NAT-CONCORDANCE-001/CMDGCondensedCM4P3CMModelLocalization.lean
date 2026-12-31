import CMDGCondensedCM4P3CMUniversalDerivedDescent
import Mathlib.CategoryTheory.Localization.Adjunction
import Mathlib.CategoryTheory.Monoidal.Subcategory

noncomputable section
set_option backward.isDefEq.respectTransparency false
set_option maxHeartbeats 180000
open CategoryTheory CategoryTheory.Functor Limits HomologicalComplex
namespace CM
section
variable {C : Type*} [Category* C] [Abelian C] [HasDerivedCategory C]
local notation "c" => ComplexShape.down ℕ
local notation "H" => HomotopyCategory C c
local notation "N" => ObjectProperty.FullSubcategory (nonnegativeDerivedObjects C)
variable (A : ObjectProperty C)

def modelChainObjects : ObjectProperty (ChainComplex C ℕ) := fun X => ∀ n, A (X.X n)
def modelHomotopyObjects : ObjectProperty H := fun X => ∀ n, A (X.as.X n)

def modelQuotient : (modelChainObjects A).FullSubcategory ⥤ (modelHomotopyObjects A).FullSubcategory :=
  (modelHomotopyObjects A).lift ((modelChainObjects A).ι ⋙ HomotopyCategory.quotient C c)
    (fun X => X.property)

instance : (modelQuotient A).Full where
  map_surjective {X Y} f := by
    obtain ⟨g,hg⟩ := (HomotopyCategory.quotient C c).map_surjective f.hom
    exact ⟨ObjectProperty.homMk g,ObjectProperty.hom_ext _ hg⟩

instance : (modelQuotient A).EssSurj where
  mem_essImage Y := ⟨⟨Y.obj.as,Y.property⟩,⟨ObjectProperty.isoMk _ (Iso.refl _)⟩⟩

def modelHomotopyLocalization : (modelHomotopyObjects A).FullSubcategory ⥤ N :=
  (modelHomotopyObjects A).ι ⋙ nonnegativeLocalization

def modelHomotopyWeakEquivalence : MorphismProperty (modelHomotopyObjects A).FullSubcategory :=
  (HomotopyCategory.quasiIso C c).inverseImage (modelHomotopyObjects A).ι

def modelChainWeakEquivalence : MorphismProperty (modelChainObjects A).FullSubcategory :=
  (HomologicalComplex.quasiIso C c).inverseImage (modelChainObjects A).ι

theorem modelHomotopyLocalization_isIso_iff {X Y : (modelHomotopyObjects A).FullSubcategory}
    (f : X ⟶ Y) :
    IsIso ((modelHomotopyLocalization A).map f) ↔ modelHomotopyWeakEquivalence A f := by
  rw [← ObjectProperty.isIso_hom_iff]
  change IsIso ((projectiveModelLocalization (C := C)).map f.hom) ↔ _
  exact modelLocalization_isIso_iff f.hom

omit [HasDerivedCategory C] in
theorem modelChainWeakEquivalence_iff {X Y : (modelChainObjects A).FullSubcategory} (f : X ⟶ Y) :
    modelChainWeakEquivalence A f ↔ modelHomotopyWeakEquivalence A ((modelQuotient A).map f) :=
  (HomotopyCategory.quotient_map_mem_quasiIso_iff f.hom).symm

section
variable [EnoughProjectives C]
variable (hp : ∀ X : C, Projective X → A X)
def projectiveModelInclusion :
    (projectiveHomotopyObjects C).FullSubcategory ⥤ (modelHomotopyObjects A).FullSubcategory :=
  ObjectProperty.ιOfLE (fun X h n => hp (X.as.X n) (h n))

def modelSection : N ⥤ (modelHomotopyObjects A).FullSubcategory :=
  (projectiveDerivedEquivalence (C := C)).inverse ⋙ projectiveModelInclusion A hp

instance : (modelSection A hp).Full := by
  unfold modelSection projectiveModelInclusion
  infer_instance
instance : (modelSection A hp).Faithful := by
  unfold modelSection projectiveModelInclusion
  infer_instance

def modelSectionIso : modelSection A hp ⋙ modelHomotopyLocalization A ≅ 𝟭 N :=
  (Functor.associator _ _ _) ≪≫ (projectiveDerivedEquivalence (C := C)).counitIso

theorem modelSection_map_bijective (X : N) (Y : (modelHomotopyObjects A).FullSubcategory) :
    Function.Bijective ((modelHomotopyLocalization A).map :
      ((modelSection A hp).obj X ⟶ Y) → _) := by
  let P := ((projectiveDerivedEquivalence (C := C)).inverse.obj X)
  letI : ∀ n, Projective (P.obj.as.X n) := P.property
  have h := projectiveModelLocalization_bijective P.obj.as Y.obj.as
  constructor
  · intro f g e
    apply ObjectProperty.hom_ext
    exact h.injective (congrArg (fun t => t.hom) e)
  · intro f
    obtain ⟨g,hg⟩ := h.surjective f.hom
    exact ⟨ObjectProperty.homMk g,ObjectProperty.hom_ext _ hg⟩

def modelSectionHomEquiv (X : N) (Y : (modelHomotopyObjects A).FullSubcategory) :
    ((modelSection A hp).obj X ⟶ Y) ≃ (X ⟶ (modelHomotopyLocalization A).obj Y) :=
  (Equiv.ofBijective _ (modelSection_map_bijective A hp X Y)).trans
    (Iso.homCongr ((modelSectionIso A hp).app X) (Iso.refl _))

theorem modelSectionHomEquiv_apply (X : N) (Y : (modelHomotopyObjects A).FullSubcategory)
    (f : (modelSection A hp).obj X ⟶ Y) :
    modelSectionHomEquiv A hp X Y f =
      (modelSectionIso A hp).inv.app X ≫ (modelHomotopyLocalization A).map f := by
  simp [modelSectionHomEquiv, Iso.homCongr]

def modelSectionAdjunction : modelSection A hp ⊣ modelHomotopyLocalization A :=
  Adjunction.mkOfHomEquiv {
    homEquiv := modelSectionHomEquiv A hp
    homEquiv_naturality_left_symm := by
      intro X' X Y f g
      apply (modelSectionHomEquiv A hp X' Y).injective
      simp only [Equiv.apply_symm_apply, modelSectionHomEquiv_apply, Functor.map_comp]
      rw [← Category.assoc]
      rw [show (modelSectionIso A hp).inv.app X' ≫
        (modelHomotopyLocalization A).map ((modelSection A hp).map f) =
        f ≫ (modelSectionIso A hp).inv.app X from
          ((modelSectionIso A hp).inv.naturality f).symm]
      rw [Category.assoc]
      congr 1
      exact Eq.symm ((modelSectionHomEquiv_apply A hp X Y _).symm.trans
        ((modelSectionHomEquiv A hp X Y).apply_symm_apply g))
    homEquiv_naturality_right := by
      intro X Y Y' f g
      simp only [modelSectionHomEquiv_apply, Functor.map_comp,Category.assoc] }

include hp in
theorem modelHomotopyLocalization_isLocalization :
    (modelHomotopyLocalization A).IsLocalization (modelHomotopyWeakEquivalence A) := by
  have e : modelHomotopyWeakEquivalence A =
      (MorphismProperty.isomorphisms N).inverseImage (modelHomotopyLocalization A) := by
    ext X Y f
    exact (modelHomotopyLocalization_isIso_iff A f).symm
  rw [e]
  exact (modelSectionAdjunction A hp).isLocalization'

end
end
#print axioms modelHomotopyLocalization_isLocalization
end CM
