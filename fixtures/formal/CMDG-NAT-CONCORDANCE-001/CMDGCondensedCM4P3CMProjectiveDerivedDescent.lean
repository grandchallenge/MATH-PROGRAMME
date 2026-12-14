import CMDGCondensedCM4P3CMTensorModelNaturality

/-! Actual derived morphisms from projective models are precisely
homotopy classes. No choice of roof is part of the resulting morphism. -/
noncomputable section
set_option backward.isDefEq.respectTransparency false
set_option maxHeartbeats 100000
open CategoryTheory Limits HomologicalComplex
namespace CM
section
variable {C : Type*} [Category* C] [Abelian C] [HasDerivedCategory C]
local notation "e" => ComplexShape.embeddingDownNat
def projectiveModelLocalization :
    HomotopyCategory C (ComplexShape.down ℕ) ⥤ DerivedCategory C :=
  ComplexShape.embeddingDownNat.extendHomotopyFunctor C ⋙ DerivedCategory.Qh

theorem projectiveModelLocalization_bijective (P Q : ChainComplex C ℕ)
    [∀ n, Projective (P.X n)] :
    Function.Bijective ((projectiveModelLocalization (C := C)).map :
      ((HomotopyCategory.quotient C _).obj P ⟶
        (HomotopyCategory.quotient C _).obj Q) → _) := by
  unfold projectiveModelLocalization
  exact (CochainComplex.IsKProjective.Qh_map_bijective (P.extend e)
    ((ComplexShape.embeddingDownNat.extendHomotopyFunctor C).obj ((HomotopyCategory.quotient C _).obj Q))).comp
      ⟨Functor.map_injective (ComplexShape.embeddingDownNat.extendHomotopyFunctor C),Functor.map_surjective (ComplexShape.embeddingDownNat.extendHomotopyFunctor C)⟩

def projectiveDerivedHomEquiv (P Q : ChainComplex C ℕ)
    [∀ n, Projective (P.X n)] :=
  Equiv.ofBijective _ (projectiveModelLocalization_bijective P Q)

theorem projectiveDerivedMap_eq_iff_homotopy {P Q : ChainComplex C ℕ}
    [∀ n, Projective (P.X n)] (f g : P ⟶ Q) :
    (projectiveModelLocalization (C := C)).map ((HomotopyCategory.quotient C _).map f) =
    (projectiveModelLocalization (C := C)).map ((HomotopyCategory.quotient C _).map g) ↔
    Nonempty (Homotopy f g) := by
  constructor
  · intro h
    exact ⟨HomotopyCategory.homotopyOfEq _ _
      ((projectiveModelLocalization_bijective P Q).injective h)⟩
  · rintro ⟨h⟩
    rw [HomotopyCategory.eq_of_homotopy f g h]

theorem projectiveDerivedMap_exists (P Q : ChainComplex C ℕ)
    [∀ n, Projective (P.X n)]
    (f : (projectiveModelLocalization (C := C)).obj ((HomotopyCategory.quotient C _).obj P) ⟶
      (projectiveModelLocalization (C := C)).obj ((HomotopyCategory.quotient C _).obj Q)) :
    ∃ g : P ⟶ Q, (projectiveModelLocalization (C := C)).map
      ((HomotopyCategory.quotient C _).map g) = f := by
  obtain ⟨g,rfl⟩ := (projectiveModelLocalization_bijective P Q).surjective f
  obtain ⟨h,rfl⟩ := (HomotopyCategory.quotient C _).map_surjective g
  exact ⟨h,rfl⟩
def projectiveHomotopyObjects (C : Type*) [Category* C] [Abelian C] :
    ObjectProperty (HomotopyCategory C (ComplexShape.down ℕ)) :=
  fun X => ∀ n, Projective (X.as.X n)

def projectiveLocalization (C : Type*) [Category* C] [Abelian C] [HasDerivedCategory C] :
    (projectiveHomotopyObjects C).FullSubcategory ⥤ DerivedCategory C :=
  (projectiveHomotopyObjects C).ι ⋙ projectiveModelLocalization

instance projectiveLocalization_full : (projectiveLocalization C).Full where
  map_surjective {X Y} f := by
    letI : ∀ n, Projective (X.obj.as.X n) := X.property
    obtain ⟨g,hg⟩ := (projectiveModelLocalization_bijective X.obj.as Y.obj.as).surjective f
    exact ⟨ObjectProperty.homMk g,hg⟩

instance projectiveLocalization_faithful : (projectiveLocalization C).Faithful where
  map_injective {X Y} f g h := by
    letI : ∀ n, Projective (X.obj.as.X n) := X.property
    exact ObjectProperty.hom_ext _ ((projectiveModelLocalization_bijective X.obj.as Y.obj.as).injective h)

def nonnegativeDerivedObjects (C : Type*) [Category* C] [Abelian C] [HasDerivedCategory C] :
    ObjectProperty (DerivedCategory C) := (projectiveModelLocalization (C := C)).essImage

theorem projectiveLocalization_mem (X : (projectiveHomotopyObjects C).FullSubcategory) :
    nonnegativeDerivedObjects C ((projectiveLocalization C).obj X) :=
  ⟨X.obj,⟨Iso.refl _⟩⟩

def projectiveLocalizationToImage :
    (projectiveHomotopyObjects C).FullSubcategory ⥤ (nonnegativeDerivedObjects C).FullSubcategory :=
  (nonnegativeDerivedObjects C).lift (projectiveLocalization C) (projectiveLocalization_mem (C := C))

theorem projectiveModelLocalization_isIso {P Q : ChainComplex C ℕ}
    (f : P ⟶ Q) (hf : QuasiIso f) :
    IsIso ((projectiveModelLocalization (C := C)).map ((HomotopyCategory.quotient C _).map f)) := by
  letI := hf
  haveI : QuasiIso (extendMap f ComplexShape.embeddingDownNat) := inferInstance
  change IsIso (DerivedCategory.Qh.map ((HomotopyCategory.quotient C _).map
    (extendMap f ComplexShape.embeddingDownNat)))
  exact HomologicalComplexUpToQuasiIso.Qh_inverts_quasiIso _ _ _ ((HomotopyCategory.quotient_map_mem_quasiIso_iff _).2 (show QuasiIso (extendMap f ComplexShape.embeddingDownNat) from inferInstance))

instance projectiveLocalizationToImage_essSurj [EnoughProjectives C] :
    (projectiveLocalizationToImage (C := C)).EssSurj where
  mem_essImage Y := by
    obtain ⟨K,⟨i⟩⟩ := Y.property
    obtain ⟨P,f,_,hf,hP⟩ := exists_epi_quasiIso_projective_nat K.as
    let X : (projectiveHomotopyObjects C).FullSubcategory :=
      ⟨(HomotopyCategory.quotient C _).obj P,hP⟩
    letI := projectiveModelLocalization_isIso f hf
    exact ⟨X,⟨ObjectProperty.isoMk _ (asIso ((projectiveModelLocalization (C := C)).map
      ((HomotopyCategory.quotient C _).map f)) ≪≫ i)⟩⟩

def projectiveDerivedEquivalence [EnoughProjectives C] :
    (projectiveHomotopyObjects C).FullSubcategory ≌ (nonnegativeDerivedObjects C).FullSubcategory := by
  letI : (projectiveLocalizationToImage (C := C)).Full := inferInstanceAs
    ((nonnegativeDerivedObjects C).lift (projectiveLocalization C) (projectiveLocalization_mem (C := C))).Full
  letI : (projectiveLocalizationToImage (C := C)).Faithful := inferInstanceAs
    ((nonnegativeDerivedObjects C).lift (projectiveLocalization C) (projectiveLocalization_mem (C := C))).Faithful
  letI : (projectiveLocalizationToImage (C := C)).IsEquivalence := {}
  exact (projectiveLocalizationToImage (C := C)).asEquivalence
end
#print axioms projectiveDerivedEquivalence
#print axioms projectiveModelLocalization_bijective
#print axioms projectiveDerivedMap_eq_iff_homotopy
#print axioms projectiveDerivedMap_exists
end CM
