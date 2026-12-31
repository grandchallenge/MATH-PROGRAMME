import CMDGCondensedCM4P3CMHomotopyAdjunction

noncomputable section
set_option backward.isDefEq.respectTransparency false
set_option maxHeartbeats 350000
open CategoryTheory CategoryTheory.Functor Limits HomologicalComplex
namespace CM
variable {C : Type*} [Category* C] [Abelian C] [HasDerivedCategory C] [EnoughProjectives C]
local notation "c" => ComplexShape.down ℕ
local notation "H" => HomotopyCategory C c
local notation "N" => ObjectProperty.FullSubcategory (nonnegativeDerivedObjects C)
local notation "P" => ObjectProperty.FullSubcategory (projectiveHomotopyObjects C)

def projectiveSection : N ⥤ H :=
  (projectiveDerivedEquivalence (C := C)).inverse ⋙ (projectiveHomotopyObjects C).ι

instance : (projectiveSection (C := C)).Full := by unfold projectiveSection; infer_instance
instance : (projectiveSection (C := C)).Faithful := by unfold projectiveSection; infer_instance

def projectiveSectionIso : projectiveSection (C := C) ⋙ nonnegativeLocalization ≅ 𝟭 N :=
  (Functor.associator _ _ _) ≪≫ (projectiveDerivedEquivalence (C := C)).counitIso

theorem projectiveSection_map_bijective (X : N) (Y : H) :
    Function.Bijective ((nonnegativeLocalization (C := C)).map :
      ((projectiveSection (C := C)).obj X ⟶ Y) → _) := by
  let P' := ((projectiveDerivedEquivalence (C := C)).inverse.obj X)
  letI : ∀ n, Projective (P'.obj.as.X n) := P'.property
  have h := projectiveModelLocalization_bijective P'.obj.as Y.as
  constructor
  · intro f g e
    exact h.injective (congrArg (fun t => t.hom) e)
  · intro f
    obtain ⟨g,hg⟩ := h.surjective f.hom
    exact ⟨g,ObjectProperty.hom_ext _ hg⟩

def projectiveSectionHomEquiv (X : N) (Y : H) :
    ((projectiveSection (C := C)).obj X ⟶ Y) ≃ (X ⟶ nonnegativeLocalization.obj Y) :=
  (Equiv.ofBijective _ (projectiveSection_map_bijective X Y)).trans
    (Iso.homCongr ((projectiveSectionIso (C := C)).app X) (Iso.refl _))

theorem projectiveSectionHomEquiv_apply (X : N) (Y : H)
    (f : (projectiveSection (C := C)).obj X ⟶ Y) :
    projectiveSectionHomEquiv X Y f =
      (projectiveSectionIso (C := C)).inv.app X ≫ nonnegativeLocalization.map f := by
  simp [projectiveSectionHomEquiv, Iso.homCongr]

def projectiveSectionAdjunction : projectiveSection (C := C) ⊣ nonnegativeLocalization :=
  Adjunction.mkOfHomEquiv {
    homEquiv := projectiveSectionHomEquiv
    homEquiv_naturality_left_symm := by
      intro X' X Y f g
      apply (projectiveSectionHomEquiv X' Y).injective
      simp only [Equiv.apply_symm_apply, projectiveSectionHomEquiv_apply, Functor.map_comp]
      rw [← Category.assoc]
      rw [show (projectiveSectionIso (C := C)).inv.app X' ≫
        nonnegativeLocalization.map (projectiveSection.map f) =
        f ≫ (projectiveSectionIso (C := C)).inv.app X from
          ((projectiveSectionIso (C := C)).inv.naturality f).symm]
      rw [Category.assoc]
      congr 1
      exact Eq.symm ((projectiveSectionHomEquiv_apply X Y _).symm.trans
        ((projectiveSectionHomEquiv X Y).apply_symm_apply g))
    homEquiv_naturality_right := by
      intro X Y Y' f g
      simp only [projectiveSectionHomEquiv_apply, Functor.map_comp,Category.assoc] }

variable {F G : HomotopyCategory C (ComplexShape.down ℕ) ⥤ HomotopyCategory C (ComplexShape.down ℕ)} (a : F ⊣ G)
variable (hF : ∀ X : HomotopyCategory C (ComplexShape.down ℕ), projectiveHomotopyObjects C X → projectiveHomotopyObjects C (F.obj X))

def projectiveHomotopyMap : P ⥤ P :=
  (projectiveHomotopyObjects C).lift ((projectiveHomotopyObjects C).ι ⋙ F)
    (fun X => hF X.obj X.property)

def derivedFromProjective (F : H ⥤ H) : N ⥤ N :=
  projectiveSection ⋙ F ⋙ nonnegativeLocalization

def projectiveSectionMapIso :
    projectiveSection ⋙ F ≅ derivedFromProjective F ⋙ projectiveSection := by
  let E := projectiveDerivedEquivalence (C := C)
  let I := (projectiveHomotopyObjects C).ι
  let T := projectiveHomotopyMap hF
  change (E.inverse ⋙ I) ⋙ F ≅ ((E.inverse ⋙ I) ⋙ F ⋙ nonnegativeLocalization) ⋙ E.inverse ⋙ I
  exact (Iso.refl ((E.inverse ⋙ T) ⋙ I)) ≪≫
    isoWhiskerRight ((isoWhiskerLeft (E.inverse ⋙ T) E.unitIso) ≪≫ (Iso.refl _)) I

def derivedProjectiveAdjunction :
    derivedFromProjective F ⊣ derivedFromProjective G := by
  let J := projectiveSection (C := C)
  let L := nonnegativeLocalization (C := C)
  let h := projectiveSectionAdjunction.comp a
  exact h.restrictFullyFaithful (iC := 𝟭 N) (iD := J)
    (Functor.FullyFaithful.ofFullyFaithful _) (Functor.FullyFaithful.ofFullyFaithful _)
    ((Functor.leftUnitor _ ) ≪≫ projectiveSectionMapIso hF)
    (Functor.rightUnitor _).symm

#print axioms projectiveSectionAdjunction
#print axioms derivedProjectiveAdjunction
end CM
