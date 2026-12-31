import CMDGCondensedCM4P3CMExactDerivedInclusion
import CMDGCondensedCM4P3CMBoundedEssentialImage

noncomputable section
set_option backward.isDefEq.respectTransparency false
set_option maxHeartbeats 250000
open CategoryTheory CategoryTheory.Functor Limits HomologicalComplex DerivedCategory
namespace CM
variable {C : Type*} [Category* C] [Abelian C] [HasDerivedCategory C]

theorem nonnegativeDerivedObjects_iff_isLE (X : DerivedCategory C) :
    nonnegativeDerivedObjects C X ↔ X.IsLE 0 := by
  constructor
  · rintro ⟨K,⟨e⟩⟩
    let P := K.as.extend ComplexShape.embeddingDownNat
    let i : (projectiveModelLocalization (C := C)).obj K ≅ Q.obj P :=
      (quotientCompQhIso C).app P
    exact TStructure.t.isLE_of_iso (i.symm ≪≫ e) 0
  · intro h
    letI := h
    obtain ⟨K,hK,⟨e⟩⟩ := X.exists_iso_Q_obj_of_isLE 0
    letI := hK
    let emb := ComplexShape.embeddingDownNat
    have hs : K.IsStrictlySupported emb := by
      constructor
      intro i hi
      apply K.isZero_of_isStrictlyLE 0 i (hi := ?_)
      by_contra hn
      apply hi i.natAbs
      change -(i.natAbs : ℤ) = i
      omega
    letI := hs
    let P := K.truncLE' emb
    let i : (projectiveModelLocalization (C := C)).obj ((HomotopyCategory.quotient C _).obj P) ≅
        Q.obj (P.extend emb) := (quotientCompQhIso C).app _
    let j : P.extend emb ≅ K := (K.truncLEIso emb).symm ≪≫ asIso (HomologicalComplex.ιTruncLE K emb)
    exact ⟨(HomotopyCategory.quotient C _).obj P,⟨i ≪≫ Q.mapIso j ≪≫ e.symm⟩⟩

#print axioms nonnegativeDerivedObjects_iff_isLE
end CM
