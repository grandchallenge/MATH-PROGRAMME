import CMDGCondensedCM4P3CMSolidLocal
import Mathlib.CategoryTheory.Presentable.OrthogonalReflection

/-! Reduction of the integer solidification adjunction to the actual
presentability of the domains and codomains of the canonical maps.
The common regular cardinal hypothesis is explicit. -/
noncomputable section
open CategoryTheory Limits
universe u v w t
namespace CM

/-- A small family of individually presentable objects has a common
regular presentability cardinal, in the same indexing universe. -/
theorem common_presentability_cardinal {C : Type v} [Category.{t} C]
    {I : Type w} (X : I → C) (h : ∀ i, IsPresentable.{w} (X i)) :
    ∃ (κ : Cardinal.{w}) (_ : Fact κ.IsRegular),
      ∀ i, IsCardinalPresentable (X i) κ := by
  choose k hk hp using fun i => (h i).exists_cardinal
  obtain ⟨κ, hκ, hb⟩ :=
    HasCardinalLT.exists_regular_cardinal_forall (fun i => (k i).out)
  letI : Fact κ.IsRegular := ⟨hκ⟩
  refine ⟨κ, inferInstance, ?_⟩
  intro i
  letI : Fact (k i).IsRegular := hk i
  letI : IsCardinalPresentable (X i) (k i) := hp i
  apply isCardinalPresentable_of_le (X i) (κ := k i)
  exact le_of_lt (by
    have hi := hb i
    rw [hasCardinalLT_iff_cardinal_mk_lt, Cardinal.mk_out] at hi
    exact hi)


theorem solid_inclusion_isRightAdjoint
    (κ : Cardinal.{u+1}) [Fact κ.IsRegular]
    (h : ∀ S : Profinite.{u},
      IsCardinalPresentable ((Condensed.profiniteFree ZLift).obj S) κ ∧
      IsCardinalPresentable ((Condensed.profiniteSolid ZLift).obj S) κ) :
    solidObjects.{u}.ι.IsRightAdjoint := by
  rw [solidObjects_eq_local]
  apply MorphismProperty.isRightAdjoint_ι_isLocal solidMaps κ
  intro X Y f hf
  cases hf
  exact h _

def solidification
    (κ : Cardinal.{u+1}) [Fact κ.IsRegular]
    (h : ∀ S : Profinite.{u},
      IsCardinalPresentable ((Condensed.profiniteFree ZLift).obj S) κ ∧
      IsCardinalPresentable ((Condensed.profiniteSolid ZLift).obj S) κ) :
    Ambient.{u} ⥤ solidObjects.{u}.FullSubcategory := by
  letI := solid_inclusion_isRightAdjoint κ h
  exact solidObjects.ι.leftAdjoint

def solidificationAdjunction
    (κ : Cardinal.{u+1}) [Fact κ.IsRegular]
    (h : ∀ S : Profinite.{u},
      IsCardinalPresentable ((Condensed.profiniteFree ZLift).obj S) κ ∧
      IsCardinalPresentable ((Condensed.profiniteSolid ZLift).obj S) κ) :
    solidification κ h ⊣ solidObjects.{u}.ι := by
  letI := solid_inclusion_isRightAdjoint κ h
  exact Adjunction.ofIsRightAdjoint _

theorem solid_inclusion_isRightAdjoint_of_presentable
    (hF : ∀ S : Profinite.{u}, IsPresentable.{u+1} ((Condensed.profiniteFree ZLift).obj S))
    (hG : ∀ S : Profinite.{u}, IsPresentable.{u+1} ((Condensed.profiniteSolid ZLift).obj S)) :
    solidObjects.{u}.ι.IsRightAdjoint := by
  let X : Profinite.{u} ⊕ Profinite.{u} → Ambient.{u} :=
    Sum.elim (Condensed.profiniteFree ZLift).obj (Condensed.profiniteSolid ZLift).obj
  have hX (i : Profinite.{u} ⊕ Profinite.{u}) : IsPresentable.{u+1} (X i) := by
    cases i with
    | inl S => exact hF S
    | inr S => exact hG S
  obtain ⟨κ, _, hκ⟩ := common_presentability_cardinal X hX
  exact solid_inclusion_isRightAdjoint κ (fun S => ⟨hκ (.inl S), hκ (.inr S)⟩)

#print axioms common_presentability_cardinal
#print axioms solid_inclusion_isRightAdjoint_of_presentable
#print axioms solid_inclusion_isRightAdjoint
#print axioms solidificationAdjunction
end CM
