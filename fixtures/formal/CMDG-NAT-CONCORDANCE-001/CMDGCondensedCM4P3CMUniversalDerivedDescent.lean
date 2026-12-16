import CMDGCondensedCM4P3CMDerivedMorphismTensor

/-! Universal localization onto the actual derived essential image.
Functorial projective replacement is constructed in the homotopy category,
where the comparison theorem guarantees unique lifts. -/
noncomputable section
set_option backward.isDefEq.respectTransparency false
set_option maxHeartbeats 200000
open CategoryTheory CategoryTheory.Functor Limits HomologicalComplex
namespace CM
variable {C : Type*} [Category* C] [Abelian C] [HasDerivedCategory C]
local notation "c" => ComplexShape.down ℕ
local notation "H" => HomotopyCategory C c
local notation "P" => ObjectProperty.FullSubcategory (projectiveHomotopyObjects C)
local notation "N" => ObjectProperty.FullSubcategory (nonnegativeDerivedObjects C)
local notation "L" => projectiveModelLocalization (C := C)
local notation "W" => HomotopyCategory.quasiIso C c

def nonnegativeLocalization : H ⥤ N :=
  (nonnegativeDerivedObjects C).lift L (fun X => ⟨X,⟨Iso.refl _⟩⟩)

theorem modelLocalization_isIso_iff {X Y : H} (f : X ⟶ Y) :
    IsIso ((L).map f) ↔ W f := by
  obtain ⟨X,rfl⟩ := HomotopyCategory.quotient_obj_surjective X
  obtain ⟨Y,rfl⟩ := HomotopyCategory.quotient_obj_surjective Y
  obtain ⟨g,rfl⟩ := (HomotopyCategory.quotient C c).map_surjective f
  change IsIso (DerivedCategory.Qh.map ((HomotopyCategory.quotient C (.up ℤ)).map
    (extendMap g ComplexShape.embeddingDownNat))) ↔ _
  rw [DerivedCategory.isIso_Qh_map_iff,HomotopyCategory.quotient_map_mem_quasiIso_iff,
    HomotopyCategory.quotient_map_mem_quasiIso_iff]
  exact quasiIso_extendMap_iff g ComplexShape.embeddingDownNat

theorem nonnegativeLocalization_inverts :
    (W).IsInvertedBy (nonnegativeLocalization (C := C)) := by
  intro X Y f hf
  apply (ObjectProperty.isIso_hom_iff _).1
  exact (modelLocalization_isIso_iff f).2 hf

variable [EnoughProjectives C]
def homotopyReplacement : H ⥤ P :=
  nonnegativeLocalization ⋙ (projectiveDerivedEquivalence (C := C)).inverse

def replacementComparisonIso :
    homotopyReplacement ⋙ (projectiveHomotopyObjects C).ι ⋙ L ≅ L := by
  let E := projectiveDerivedEquivalence (C := C)
  exact (Functor.associator _ _ _).symm ≪≫
    isoWhiskerRight (Functor.associator nonnegativeLocalization E.inverse E.functor ≪≫
      isoWhiskerLeft nonnegativeLocalization E.counitIso ≪≫
      Functor.rightUnitor _) (nonnegativeDerivedObjects C).ι

def replacementCounitApp (X : H) : (((homotopyReplacement (C := C)).obj X).obj) ⟶ X := by
  let A := (homotopyReplacement (C := C)).obj X
  letI : ∀ n, Projective (A.obj.as.X n) := A.property
  exact (Equiv.ofBijective _ (projectiveModelLocalization_bijective A.obj.as X.as)).symm
    ((replacementComparisonIso (C := C)).hom.app X)

theorem replacementCounitApp_map (X : H) :
    (L).map (replacementCounitApp X) = (replacementComparisonIso (C := C)).hom.app X := by
  unfold replacementCounitApp
  letI : ∀ n, Projective (((homotopyReplacement (C := C)).obj X).obj.as.X n) := ((homotopyReplacement (C := C)).obj X).property
  dsimp only
  exact Equiv.apply_symm_apply (Equiv.ofBijective _ (projectiveModelLocalization_bijective _ _)) _

def replacementCounit : homotopyReplacement ⋙ (projectiveHomotopyObjects C).ι ⟶ 𝟭 H where
  app := replacementCounitApp
  naturality X Y f := by
    let A := (homotopyReplacement (C := C)).obj X
    letI : ∀ n, Projective (A.obj.as.X n) := A.property
    apply (projectiveModelLocalization_bijective A.obj.as Y.as).injective
    change (L).map (((homotopyReplacement (C := C)).map f).hom ≫ replacementCounitApp Y) =
      (L).map (replacementCounitApp X ≫ f)
    rw [Functor.map_comp,Functor.map_comp,replacementCounitApp_map,replacementCounitApp_map]
    exact (replacementComparisonIso (C := C)).hom.naturality f

theorem replacementCounit_quasiIso (X : H) : W ((replacementCounit (C := C)).app X) := by
  apply (modelLocalization_isIso_iff _).1
  change IsIso ((L).map (replacementCounitApp X))
  rw [replacementCounitApp_map]
  infer_instance

def universalDescent {D : Type*} [Category* D] (F : H ⥤ D) : N ⥤ D :=
  (projectiveDerivedEquivalence (C := C)).inverse ⋙ (projectiveHomotopyObjects C).ι ⋙ F

def universalDescentIso {D : Type*} [Category* D] (F : H ⥤ D)
    (hf : (W).IsInvertedBy F) : nonnegativeLocalization ⋙ universalDescent F ≅ F := by
  letI : ∀ X, IsIso ((whiskerRight (replacementCounit (C := C)) F).app X) :=
    fun X => hf _ (replacementCounit_quasiIso X)
  letI : IsIso (whiskerRight (replacementCounit (C := C)) F) := NatIso.isIso_of_isIso_app _
  exact (Functor.associator _ _ _).symm ≪≫
    (Functor.associator _ _ _).symm ≪≫
    asIso (whiskerRight (replacementCounit (C := C)) F) ≪≫ Functor.leftUnitor F

theorem nonnegativeLocalization_isLocalization :
    (nonnegativeLocalization (C := C)).IsLocalization W := by
  let J := nonnegativeLocalization (C := C)
  let T := Localization.lift J nonnegativeLocalization_inverts (W).Q
  let G := universalDescent (C := C) (W).Q
  let E := projectiveDerivedEquivalence (C := C)
  have eT : (W).Q ⋙ T ≅ J := Localization.fac J nonnegativeLocalization_inverts (W).Q
  letI : Localization.Lifting (W).Q W J T := ⟨eT⟩
  have h₁ : T ⋙ G ≅ 𝟭 _ :=
    Localization.liftNatIso (W).Q W (J ⋙ G) (W).Q (T ⋙ G) (𝟭 _)
      (universalDescentIso (W).Q (W).Q_inverts)
  have h₂ : G ⋙ T ≅ 𝟭 N := by
    change (E.inverse ⋙ (projectiveHomotopyObjects C).ι ⋙ (W).Q) ⋙ T ≅ 𝟭 N
    exact Functor.associator _ _ _ ≪≫
      isoWhiskerLeft E.inverse (Functor.associator _ _ _ ≪≫
        isoWhiskerLeft (projectiveHomotopyObjects C).ι eT) ≪≫ E.counitIso
  exact Functor.IsLocalization.of_equivalence_target (W).Q W J
    (CategoryTheory.Equivalence.mk T G h₁.symm h₂) eT

#print axioms nonnegativeLocalization_isLocalization
#print axioms replacementCounit_quasiIso
#print axioms universalDescentIso
end CM
