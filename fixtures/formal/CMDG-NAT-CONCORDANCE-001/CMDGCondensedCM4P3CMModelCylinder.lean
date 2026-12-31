import CMDGCondensedCM4P3CMModelLocalization

noncomputable section
set_option backward.isDefEq.respectTransparency false
set_option maxHeartbeats 150000
open CategoryTheory CategoryTheory.Functor Limits HomologicalComplex
namespace CM
section
variable {C : Type*} [Category* C] [Abelian C]
local notation "c" => ComplexShape.down ℕ
variable (A : ObjectProperty C)
local notation "K" => ObjectProperty.FullSubcategory (modelChainObjects A)
local notation "H" => ObjectProperty.FullSubcategory (modelHomotopyObjects A)

def modelChainHomotopyEquivalence : MorphismProperty K :=
  (HomologicalComplex.homotopyEquivalences C c).inverseImage (modelChainObjects A).ι

variable (hiso : ∀ {X Y : C}, (X ≅ Y) → A X → A Y)
variable (hbp : ∀ {X Y : C}, A X → A Y → A (X ⊞ Y))

include hiso hbp in
theorem modelCylinder_mem (X : K) : modelChainObjects A X.obj.cylinder := by
  intro n
  let P := X.obj
  let f : P ⟶ P ⊞ P := biprod.lift (𝟙 P) (-𝟙 P)
  have hP (j : ℕ) : A (P.X j) := X.property j
  have hb (j : ℕ) : A ((P ⊞ P).X j) :=
    hiso (biprodXIso P P j).symm (hbp (hP j) (hP j))
  change A ((homotopyCofiber f).X n)
  by_cases hn : (ComplexShape.down ℕ).Rel n ((ComplexShape.down ℕ).next n)
  · exact hiso (homotopyCofiber.XIsoBiprod f n ((ComplexShape.down ℕ).next n) hn).symm
      (hbp (hP ((ComplexShape.down ℕ).next n)) (hb n))
  · exact hiso (homotopyCofiber.XIso f n hn).symm (hb n)

include hiso hbp in
theorem modelChain_homotopy_map_eq {D : Type*} [Category* D] (F : K ⥤ D)
    (hF : (modelChainHomotopyEquivalence A).IsInvertedBy F)
    {X Y : K} (f g : X ⟶ Y) (h : Homotopy f.hom g.hom) :
    F.map f = F.map g := by
  let Z : K := ⟨X.obj.cylinder,modelCylinder_mem A hiso hbp X⟩
  let p : Z ⟶ X := ObjectProperty.homMk (cylinder.π X.obj)
  let i : X ⟶ Z := ObjectProperty.homMk (cylinder.ι₀ X.obj)
  let j : X ⟶ Z := ObjectProperty.homMk (cylinder.ι₁ X.obj)
  let d : Z ⟶ Y := ObjectProperty.homMk (cylinder.desc f.hom g.hom h)
  have hp : modelChainHomotopyEquivalence A p :=
    ⟨cylinder.homotopyEquiv X.obj (fun n => ⟨n+1,rfl⟩),rfl⟩
  letI : IsIso (F.map p) := hF p hp
  have hi : i ≫ p = 𝟙 X := ObjectProperty.hom_ext _ (cylinder.ι₀_π _)
  have hj : j ≫ p = 𝟙 X := ObjectProperty.hom_ext _ (cylinder.ι₁_π _)
  have hf : i ≫ d = f := ObjectProperty.hom_ext _ (cylinder.ι₀_desc _ _ h)
  have hg : j ≫ d = g := ObjectProperty.hom_ext _ (cylinder.ι₁_desc _ _ h)
  have he : F.map i = F.map j := by
    apply (cancel_mono (F.map p)).1
    rw [← F.map_comp,← F.map_comp,hi,hj]
  rw [← hf,← hg,F.map_comp,F.map_comp,he]

theorem modelQuotient_inverts : (modelChainHomotopyEquivalence A).IsInvertedBy (modelQuotient A) := by
  intro X Y f hf
  apply (ObjectProperty.isIso_hom_iff _).1
  exact HomotopyCategory.quotient_inverts_homotopyEquivalences C c f.hom hf

include hiso hbp in
def modelQuotientStrict (D : Type*) [Category* D] :
    Localization.StrictUniversalPropertyFixedTarget
      (CategoryTheory.Quotient.functor (modelQuotient A).homRel) (modelChainHomotopyEquivalence A) D where
  inverts := by
    let F := CategoryTheory.Quotient.lift (modelQuotient A).homRel (modelQuotient A) (by simp)
    intro X Y f hf
    haveI : IsIso (F.map ((CategoryTheory.Quotient.functor (modelQuotient A).homRel).map f)) :=
      modelQuotient_inverts A f hf
    exact isIso_of_reflects_iso _ F
  lift F hF := CategoryTheory.Quotient.lift (modelQuotient A).homRel F (by
    intro X Y f g h
    apply modelChain_homotopy_map_eq A hiso hbp F hF f g
    exact HomotopyCategory.homotopyOfEq _ _ (congrArg (fun t => t.hom) h))
  fac _ _ := rfl
  uniq _ _ h := CategoryTheory.Quotient.lift_unique' _ _ _ h

include hiso hbp in
theorem modelQuotient_isLocalization :
    (modelQuotient A).IsLocalization (modelChainHomotopyEquivalence A) := by
  let Q := CategoryTheory.Quotient.functor (modelQuotient A).homRel
  let F := CategoryTheory.Quotient.lift (modelQuotient A).homRel (modelQuotient A) (by simp)
  haveI : Q.IsLocalization (modelChainHomotopyEquivalence A) := by
    apply Functor.IsLocalization.mk'
    all_goals exact modelQuotientStrict A hiso hbp _
  exact Functor.IsLocalization.of_equivalence_target Q _ (modelQuotient A)
    F.asEquivalence (Iso.refl _)

end
#print axioms modelQuotient_isLocalization
end CM
