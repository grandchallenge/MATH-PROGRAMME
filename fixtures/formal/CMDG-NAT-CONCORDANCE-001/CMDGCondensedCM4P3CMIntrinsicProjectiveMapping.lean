import CMDGCondensedCM4P3CMZeroDegreeTensor

noncomputable section
set_option backward.isDefEq.respectTransparency false
set_option maxHeartbeats 500000
open CategoryTheory CategoryTheory.Functor Limits MonoidalCategory MonoidalClosed HomologicalComplex
open scoped CM
universe u
namespace CM
local instance : HasDerivedCategory.{u+2} Solid.{u} := HasDerivedCategory.standard _
local notation "c" => ComplexShape.down ℕ
local instance (P : Solid.{u}) : (tensorLeft P).Additive :=
  rightExactFunctor_le_additiveFunctor _ _ _ (by rw [rightExactFunctor_iff]; infer_instance)

def zeroDegreeSolidModel (P : Solid.{u}) [Projective P] : SolidModels.{u} :=
  ⟨(single Solid.{u} c 0).obj P, fun n => by
    by_cases hn : n=0
    · subst n
      exact Projective.of_iso (singleObjXSelf c 0 P).symm inferInstance
    · exact (isZero_single_obj_X c 0 P n hn).projective⟩

def zeroDegreeDerivedObject (P : Solid.{u}) [Projective P] : SolidDerivedMonoidal.{u} :=
  solidDerivedLocalization.obj (zeroDegreeSolidModel P)

def zeroDegreeTensorModelCompare (P : Solid.{u}) [Projective P] :
    solidDerivedLocalization.{u} ⋙ projectiveDerivedTermTensor P ≅
      solidDerivedLocalization ⋙ tensorLeft (zeroDegreeDerivedObject P) := by
  let A := projectiveTerm Solid.{u}
  let E := projectiveDerivedEquivalence (C := Solid.{u})
  let I := (projectiveHomotopyObjects Solid.{u}).ι
  let J := modelQuotient A
  let L := nonnegativeLocalization (C := Solid.{u})
  let H := (tensorLeft P).mapHomotopyCategory c
  let U := (modelChainObjects A).ι
  let Q := HomotopyCategory.quotient Solid.{u} c
  let S := zeroDegreeSolidModel P
  let D := solidDerivedLocalization.{u}
  let e : D ⋙ projectiveDerivedTermTensor P ≅ J ⋙ I ⋙ H ⋙ L := by
    change (J ⋙ E.functor) ⋙ ((E.inverse ⋙ I) ⋙ H ⋙ L) ≅ _
    exact (Iso.refl (J ⋙ ((E.functor ⋙ E.inverse) ⋙ (I ⋙ H ⋙ L)))) ≪≫
      isoWhiskerLeft J (isoWhiskerRight E.unitIso.symm (I ⋙ H ⋙ L)) ≪≫ Iso.refl _
  let k : J ⋙ I ⋙ H ⋙ L ≅ U ⋙ (tensorLeft P).mapHomologicalComplex c ⋙ Q ⋙ L := by
    exact Iso.refl _
  let m : U ⋙ (tensorLeft P).mapHomologicalComplex c ⋙ Q ⋙ L ≅
      U ⋙ tensorLeft S.obj ⋙ Q ⋙ L :=
    isoWhiskerLeft U (isoWhiskerRight (zeroDegreeChainTensorNatIso P) (Q ⋙ L))
  let z : U ⋙ tensorLeft S.obj ⋙ Q ⋙ L ≅ tensorLeft S ⋙ D := Iso.refl _
  let t : D ⋙ tensorLeft (D.obj S) ≅ tensorLeft S ⋙ D :=
    NatIso.ofComponents (fun X => solidDerivedTensorIso S X) (by
      intro X Y f
      exact Functor.LaxMonoidal.μ_natural_right D S f)
  exact e ≪≫ k ≪≫ m ≪≫ z ≪≫ t.symm

def zeroDegreeDerivedTensorCompare (P : Solid.{u}) [Projective P] :
    projectiveDerivedTermTensor P ≅ tensorLeft (zeroDegreeDerivedObject P) := by
  let L := solidDerivedLocalization.{u}
  let W := modelChainWeakEquivalence (projectiveTerm Solid.{u})
  letI : Localization.Lifting L W (L ⋙ projectiveDerivedTermTensor P)
      (projectiveDerivedTermTensor P) := ⟨Iso.refl _⟩
  letI : Localization.Lifting L W (L ⋙ tensorLeft (zeroDegreeDerivedObject P))
      (tensorLeft (zeroDegreeDerivedObject P)) := ⟨Iso.refl _⟩
  exact Localization.liftNatIso L W _ _ _ _ (zeroDegreeTensorModelCompare P)

def intrinsicProjectiveTensorHomAdjunction (P : Solid.{u}) [Projective P] :
    tensorLeft (zeroDegreeDerivedObject P) ⊣ projectiveDerivedInternalHom P :=
  (projectiveDerivedTensorHomAdjunction P).ofNatIsoLeft (zeroDegreeDerivedTensorCompare P)

#print axioms zeroDegreeDerivedTensorCompare
#print axioms intrinsicProjectiveTensorHomAdjunction
end CM
