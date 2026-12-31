import CMDGCondensedCM4P3CMSolidExactClosure
import CMDGCondensedCM4P3CMSolidPresentable
import CMDGCondensedCM4P3DerivedCM5R0StoneanPresentation
import Mathlib.CategoryTheory.Limits.Constructions.Filtered
import CMDGCondensedCM4P3DerivedCM5R0UniformGenuineSolidExtAcyclic

/-! Ambient arbitrary coproducts of solid objects are solid.
This uses compact Stonean generators, not an ambient compactness
assertion about free-solid objects. -/
noncomputable section
open CategoryTheory Limits
open CategoryTheory.Limits.CoproductsFromFiniteFiltered
open CMDG.CondensedCM5R0
universe u
namespace CM
attribute [local instance] Classical.decEq Abelian.hasFiniteBiproducts
variable {J : Type (u+1)} (X : J → CM.Ambient.{u})

private abbrev finiteFamily (s : Finset (Discrete J)) (j : s) := X j.val.as

private def inc (s : Finset (Discrete J)) :
    (∐ finiteFamily X s) ⟶ ∐ X :=
  Sigma.desc (fun j => Sigma.ι X j.val.as)

private def ret (s : Finset (Discrete J)) :
    (∐ X) ⟶ ∐ finiteFamily X s := by
  classical
  exact Sigma.desc (fun j => if h : Discrete.mk j ∈ s then
    Sigma.ι (finiteFamily X s) ⟨Discrete.mk j,h⟩ else 0)

private theorem inc_ret (s : Finset (Discrete J)) :
    inc X s ≫ ret X s = 𝟙 _ := by
  classical
  apply Sigma.hom_ext
  rintro ⟨⟨j⟩,hj⟩
  simp [inc,ret,hj]

theorem stonean_finiteSupport (S : Stonean.{u})
    (f : stoneanFree S ⟶ ∐ X) :
    ∃ (s : Finset (Discrete J)) (g : stoneanFree S ⟶ ∐ finiteFamily X s),
      g ≫ inc X s = f := by
  letI : Fact (Cardinal.aleph0 : Cardinal.{u+1}).IsRegular := Cardinal.fact_isRegular_aleph0
  letI := stoneanFree_presentable S (Cardinal.aleph0 : Cardinal.{u+1})
  letI : IsCardinalFiltered (Finset (Discrete J)) (Cardinal.aleph0 : Cardinal.{u+1}) :=
    (isCardinalFiltered_aleph0_iff _).mpr inferInstance
  exact IsCardinalPresentable.exists_hom_of_isColimit Cardinal.aleph0
    (isColimitFiniteSubproductsCocone X) f

theorem free_finiteSupport (T : Profinite.{u}) (f : F T ⟶ ∐ X) :
    ∃ (s : Finset (Discrete J)) (g : F T ⟶ ∐ finiteFamily X s),
      g ≫ inc X s = f := by
  let p := freeStoneanPresentationMap T
  letI : Epi p := freeStoneanPresentationMap_epi T
  obtain ⟨s,g,hg⟩ := stonean_finiteSupport X T.presentation (p ≫ f)
  refine ⟨s,f ≫ ret X s, ?_⟩
  apply (cancel_epi p).1
  have hh : inc X s ≫ ret X s ≫ inc X s = inc X s := by
    rw [← Category.assoc, inc_ret, Category.id_comp]
  rw [← Category.assoc, ← Category.assoc, ← hg]
  simp only [Category.assoc,hh]

private theorem finite_projection (s : Finset (Discrete J)) (j : s) :
    inc X s ≫ Sigma.π X j.val.as = Sigma.π (finiteFamily X s) j := by
  classical
  apply Sigma.hom_ext
  intro i
  by_cases h : i = j
  · subst i
    simp [inc]
  · have h' : i.val.as ≠ j.val.as := by
      intro hh
      apply h
      apply Subtype.ext
      exact Discrete.ext hh
    simp [inc, Sigma.ι_π_of_ne _ h, Sigma.ι_π_of_ne _ h']

private theorem finite_detect {A : CM.Ambient.{u}} (s : Finset (Discrete J))
    (f : A ⟶ ∐ finiteFamily X s)
    (h : ∀ j : s, f ≫ Sigma.π (finiteFamily X s) j = 0) : f = 0 := by
  classical
  let Y := finiteFamily X s
  let i := biproduct.isoCoproduct Y
  have hp (j : s) : i.inv ≫ biproduct.π Y j = Sigma.π Y j := by
    apply Sigma.hom_ext
    intro k
    by_cases hk : k = j
    · subst k
      simp [i]
    · simp [i,biproduct.ι_π_ne _ hk,Sigma.ι_π_of_ne _ hk]
  apply (cancel_mono i.inv).1
  apply biproduct.hom_ext
  intro j
  rw [Category.assoc,hp,h,zero_comp,zero_comp]

theorem coproduct_projections_detect {A : CM.Ambient.{u}} (f : A ⟶ ∐ X)
    (h : ∀ j, f ≫ Sigma.π X j = 0) : f = 0 := by
  classical
  letI := generatorCover_epi A
  apply (cancel_epi (generatorCover A)).1
  rw [comp_zero]
  apply Sigma.hom_ext
  intro j
  rw [comp_zero]
  obtain ⟨s,g,hg⟩ := stonean_finiteSupport X j.1 (Sigma.ι (generatorFamily A) j ≫ generatorCover A ≫ f)
  have hz : g = 0 := by
    apply finite_detect X s
    intro k
    rw [← finite_projection X s k, ← Category.assoc,hg, Category.assoc, Category.assoc,h,comp_zero,comp_zero]
  rw [← hg, hz, zero_comp]

private theorem finite_solid (s : Finset (Discrete J))
    (hX : ∀ j, solidObjects (X j)) : solidObjects (∐ finiteFamily X s) :=
  solidObjects.prop_of_iso
    ((biproduct.isoProduct (finiteFamily X s)).symm ≪≫ biproduct.isoCoproduct _)
    (solidObjects.prop_pi _ (fun j => hX j.val.as))

theorem solid_coproduct (hX : ∀ j, solidObjects (X j)) :
    solidObjects (∐ X) := by
  classical
  apply (isSolid_iff_local _).mpr
  intro P Q f hf
  cases hf with
  | mk T =>
    constructor
    · intro a b hab
      apply sub_eq_zero.mp
      apply coproduct_projections_detect X
      intro j
      rw [Preadditive.sub_comp,sub_eq_zero]
      apply ((isSolid_iff_local (X j)).mp (hX j) _ ⟨T⟩).1
      change eta T ≫ (a ≫ Sigma.π X j) = eta T ≫ (b ≫ Sigma.π X j)
      change eta T ≫ a = eta T ≫ b at hab
      rw [← Category.assoc, ← Category.assoc, hab]
    · intro a
      obtain ⟨s,g,hg⟩ := free_finiteSupport X T a
      obtain ⟨b,hb⟩ := ((isSolid_iff_local _).mp (finite_solid X s hX) _ ⟨T⟩).2 g
      refine ⟨b ≫ inc X s, ?_⟩
      change eta T ≫ b = g at hb
      change eta T ≫ (b ≫ inc X s) = a
      rw [← Category.assoc,hb,hg]

private noncomputable instance : HasExt.{u+2} CM.Ambient.{u} := HasExt.standard _

/-- Finite support descends along any epi from a free profinite object. -/
theorem epi_free_finiteSupport (T : Profinite.{u}) {A : CM.Ambient.{u}}
    (p : F T ⟶ A) [Epi p] (f : A ⟶ ∐ X) :
    ∃ (s : Finset (Discrete J)) (g : A ⟶ ∐ finiteFamily X s),
      g ≫ inc X s = f := by
  obtain ⟨s,g,hg⟩ := free_finiteSupport X T (p ≫ f)
  refine ⟨s,f ≫ ret X s, ?_⟩
  apply (cancel_epi p).1
  have hh : inc X s ≫ ret X s ≫ inc X s = inc X s := by
    rw [← Category.assoc, inc_ret, Category.id_comp]
  rw [← Category.assoc, ← Category.assoc, ← hg]
  simp only [Category.assoc,hh]

private theorem hom_extend_of_extOne_zero (S : ShortComplex CM.Ambient.{u})
    (hS : S.ShortExact) (Y : CM.Ambient.{u})
    (h : ∀ e : Abelian.Ext S.X₃ Y 1, e=0) (f : S.X₁ ⟶ Y) :
    ∃ g : S.X₂ ⟶ Y, S.f ≫ g = f := by
  obtain ⟨e,he⟩ := Abelian.Ext.contravariant_sequence_exact₁ hS Y
    (Abelian.Ext.mk₀ f) (show 1+0=1 by rfl) (h _)
  refine ⟨Abelian.Ext.homEquiv₀ e, ?_⟩
  apply Abelian.Ext.homEquiv₀.symm.injective
  change Abelian.Ext.mk₀ _ = Abelian.Ext.mk₀ _
  rw [← Abelian.Ext.mk₀_comp_mk₀, Abelian.Ext.mk₀_homEquiv₀_apply]
  exact he

private theorem extend_finite_sum (S : ShortComplex CM.Ambient.{u})
    (s : Finset (Discrete J)) (f : S.X₁ ⟶ ∐ finiteFamily X s)
    (h : ∀ j : s, ∀ a : S.X₁ ⟶ finiteFamily X s j,
      ∃ b : S.X₂ ⟶ finiteFamily X s j, S.f ≫ b = a) :
    ∃ g : S.X₂ ⟶ ∐ finiteFamily X s, S.f ≫ g = f := by
  classical
  let Y := finiteFamily X s
  let i := biproduct.isoCoproduct Y
  choose b hb using fun j => h j (f ≫ Sigma.π Y j)
  refine ⟨biproduct.lift b ≫ i.hom, ?_⟩
  apply (cancel_mono i.inv).1
  simp only [Category.assoc, Iso.hom_inv_id, Category.comp_id]
  apply biproduct.hom_ext
  intro j
  have hp : i.inv ≫ biproduct.π Y j = Sigma.π Y j := by
    apply Sigma.hom_ext
    intro k
    by_cases hk : k = j
    · subst k; simp [i]
    · simp [i,biproduct.ι_π_ne _ hk,Sigma.ι_π_of_ne _ hk]
  rw [Category.assoc,biproduct.lift_π, hb, Category.assoc,hp]

/-- Hom-extension transfers from individual summands to the actual coproduct
whenever the left term has a free profinite cover. -/
theorem extend_sum_of_free_cover (S : ShortComplex CM.Ambient.{u})
    (T : Profinite.{u}) (p : F T ⟶ S.X₁) [Epi p]
    (h : ∀ j, ∀ a : S.X₁ ⟶ X j, ∃ b : S.X₂ ⟶ X j, S.f ≫ b = a)
    (f : S.X₁ ⟶ ∐ X) :
    ∃ g : S.X₂ ⟶ ∐ X, S.f ≫ g = f := by
  obtain ⟨s,a,ha⟩ := epi_free_finiteSupport X T p f
  obtain ⟨b,hb⟩ := extend_finite_sum X S s a (fun j => h j.val.as)
  exact ⟨b ≫ inc X s, by rw [← Category.assoc,hb,ha]⟩

private abbrev sumG (T : J → Profinite.{u}) := ∐ (fun j => G (T j))

/-- All higher Ext from free profinite sources into arbitrary sums of
free-solid objects, using the actual Čech syzygy covers. -/
theorem freeAndSyzygy_extPositive_sumG_zero (U : J → Profinite.{u}) (q : ℕ) :
    (∀ T : Profinite.{u}, ∀ e : Abelian.Ext (F T) (sumG U) (q+1), e=0) ∧
    (∀ (T : Profinite.{u}) (n : ℕ), ∀ e : Abelian.Ext (cechSyzygy T n) (sumG U) (q+1), e=0) := by
  induction q with
  | zero =>
    have hFree : ∀ T : Profinite.{u}, ∀ e : Abelian.Ext (F T) (sumG U) 1, e=0 := by
      intro T
      apply shortExact_extOne_right_zero_of_hom_extensions _ (cechAug_shortExact T)
      · letI := cechTerm_zero_projective T
        intro e; exact e.eq_zero_of_projective
      · letI := cechSyzygyCover_epi T 0
        let S := ShortComplex.mk (cechSyzygyι T 0) (cechAug T) (kernel.condition (cechAug T))
        exact @extend_sum_of_free_cover _ (fun j => G (U j)) S
          (uniformRelationProfinite (Stonean.toProfinite.obj T.presentation) T (Profinite.presentation.π T) 1)
          (cechSyzygyCover T 0) (cechSyzygyCover_epi T 0) (fun j => hom_extend_of_extOne_zero _ (cechAug_shortExact T) _
            (freeProfinite_extPositive_genuineSolid_zero T (U j) 0))
    refine ⟨hFree, ?_⟩
    intro T n
    apply shortExact_extOne_right_zero_of_hom_extensions _ (cechSyzygy_shortExact T n)
    · exact hFree _
    · letI := cechSyzygyCover_epi T (n+1)
      let S := ShortComplex.mk (cechSyzygyι T (n+1)) (cechSyzygyCover T n)
        (cechSyzygyι_comp_cover_zero T n)
      exact @extend_sum_of_free_cover _ (fun j => G (U j)) S
        (uniformRelationProfinite (Stonean.toProfinite.obj T.presentation) T (Profinite.presentation.π T) (n+1+1))
        (cechSyzygyCover T (n+1)) (cechSyzygyCover_epi T (n+1)) (fun j => hom_extend_of_extOne_zero _ (cechSyzygy_shortExact T n) _
          ((freeAndCechSyzygy_extPositive_genuineSolid_zero 0).2 T (U j) n))
  | succ q ih =>
    obtain ⟨hF,hK⟩ := ih
    have hn : ∀ T : Profinite.{u}, ∀ e : Abelian.Ext (F T) (sumG U) (q+2), e=0 := by
      intro T
      apply shortExact_extSucc_right_zero _ (cechAug_shortExact T) _ q
      · exact hK T 0
      · letI := cechTerm_zero_projective T
        intro e; exact e.eq_zero_of_projective
    refine ⟨hn, ?_⟩
    intro T n
    apply shortExact_extSucc_right_zero _ (cechSyzygy_shortExact T n) _ q
    · exact hK T (n+1)
    · exact hn _

#print axioms freeAndSyzygy_extPositive_sumG_zero
#print axioms solid_coproduct
end CM
