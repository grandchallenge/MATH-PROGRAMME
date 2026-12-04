import CMDGCondensedCM4P3CMRealBoxSumExt
import CMDGCondensedCM4P3DerivedCM5R0BreenDeligneRealGroup

noncomputable section
set_option backward.isDefEq.respectTransparency false
set_option maxHeartbeats 800000
open CategoryTheory Limits
open CMDG.CondensedCM5R0
open CMDG.CondensedCM5R0.CompactCover
open CMDG.CondensedCM5R0.RealProductProjection
open CMDG.CondensedCM5R0.RealCircleStoneanPresheaf
open CMDG.CondensedCM5R0.BreenDeligneProbe
open CMDG.CondensedCM5R0.AcyclicResolution
universe u
namespace CM
private noncomputable instance : HasExt.{u+2} CM.Ambient.{u} := HasExt.standard _
variable {J : Type (u+1)} (U : J → Profinite.{u})

theorem ext_zero_of_source_retract {A B C : CM.Ambient.{u}} (s : A ⟶ B) (r : B ⟶ A)
    (h : s ≫ r = 𝟙 A) (q : ℕ) (hz : ∀ e : Abelian.Ext B C q, e=0)
    (e : Abelian.Ext A C q) : e=0 := by
  have hh := congrArg (pb C s q) (hz (pb C r q e))
  rw [pb_comp,h,map_zero] at hh
  simpa [pb,Abelian.Ext.mk₀_id_comp] using hh

theorem realProjection_sum_hom_bijective (S : Profinite.{u}) (I : Type u) :
    Function.Bijective (fun g : FreeProbe S ⟶ sumObj U => realProjection S I ≫ g) := by
  constructor
  · intro g h he
    have h' := congrArg (fun z => realZeroSection S I ≫ z) he
    simpa only [← Category.assoc,realZeroSection_projection,Category.id_comp] using h'
  · intro f
    refine ⟨realZeroSection S I ≫ f,?_⟩
    apply scalarCoord_hom_ext U
    intro j i
    obtain ⟨g,hg⟩ := (realProjection_hom_bijective S I).2 (f ≫ scalarCoord U j i)
    change realProjection S I ≫ g = f ≫ scalarCoord U j i at hg
    rw [Category.assoc,Category.assoc,← hg,← Category.assoc (realZeroSection S I),
      realZeroSection_projection,Category.id_comp]

variable (S : Profinite.{u}) (I : Type u)
theorem powerProjection_sum_homSurj {k : ℕ} (arity : Fin k → ℕ) :
    Function.Surjective (fun g : (∐ baseFamily S k) ⟶ sumObj U =>
      powerProjection S I arity ≫ g) := by
  intro f
  choose g hg using fun j : Fin k =>
    (realProjection_sum_hom_bijective U S (Fin (arity j) × I)).2
      (Sigma.ι (powerFamily S I arity) j ≫ f)
  refine ⟨Sigma.desc g,?_⟩
  apply Sigma.hom_ext
  intro j
  change Sigma.ι (powerFamily S I arity) j ≫
    Limits.Sigma.map (fun j => realProjection S (Fin (arity j) × I)) ≫ Sigma.desc g = _
  rw [Sigma.ι_map_assoc,Sigma.ι_desc]
  exact hg j

theorem powerFamily_sum_extZero {k : ℕ} (arity : Fin k → ℕ) (q : ℕ)
    (e : Abelian.Ext (∐ powerFamily S I arity) (sumObj U) (q+1)) : e=0 := by
  let X (j : ULift.{u} (Fin k)) : CM.Ambient.{u} := powerFamily S I arity j.down
  let iso : (∐ powerFamily S I arity) ≅ (∐ X) :=
    Sigma.whiskerEquiv (f := powerFamily S I arity) (g := X)
      (Equiv.ulift.symm : Fin k ≃ ULift.{u} (Fin k)) (fun _ => Iso.refl _)
  exact ext_zero_of_source_retract iso.hom iso.inv iso.hom_inv_id (q+1)
    (coproduct_extPositive_zero X (sumObj U) q
      (fun j => freeProbeReal_sumExtPositive_zero U S (Fin (arity j.down) × I) q)) e

namespace SumRealResolution
variable {S I} (B : FiniteTypeRealResolution S I)
theorem term_extZero (n q : ℕ)
    (e : Abelian.Ext (B.resolution.term n) (sumObj U) (q+1)) : e=0 :=
  ext_zero_of_source_retract (B.termIso n).hom (B.termIso n).inv
    (B.termIso n).hom_inv_id (q+1) (powerFamily_sum_extZero U S I (B.arity n) q) e

theorem projection_homSurj (n : ℕ) :
    Function.Surjective (fun g : B.zeroSplit.base n ⟶ sumObj U =>
      B.zeroSplit.p n ≫ g) := by
  intro f
  obtain ⟨g,hg⟩ := powerProjection_sum_homSurj U S I (B.arity n)
    ((B.termIso n).inv ≫ f)
  refine ⟨(B.baseIso n).hom ≫ g,?_⟩
  change B.zeroSplit.p n ≫ (B.baseIso n).hom ≫ g = f
  rw [← Category.assoc,B.projection_square,Category.assoc]
  change powerProjection S I (B.arity n) ≫ g = (B.termIso n).inv ≫ f at hg
  rw [hg,Iso.hom_inv_id_assoc]

theorem reduced_term_homZero (n : ℕ) (f : B.zeroSplit.K n ⟶ sumObj U) : f=0 :=
  splitKernel_homZero _ (B.zeroSplit.s n) (B.zeroSplit.split n)
    (projection_homSurj U B n) f

theorem reduced_term_extZero (n q : ℕ)
    (e : Abelian.Ext (B.zeroSplit.K n) (sumObj U) (q+1)) : e=0 :=
  ext_zero_of_source_retract (B.zeroSplit.i n) (B.zeroSplit.r n)
    (B.zeroSplit.ir n) (q+1) (term_extZero U B n q) e

theorem target_homZero (f : B.resolution.target ⟶ sumObj U) : f=0 := by
  letI := B.zeroSplit.ka_epi
  apply (cancel_epi B.zeroSplit.ka).1
  rw [comp_zero]
  exact reduced_term_homZero U B 0 _

theorem target_extZero (q : ℕ)
    (e : Abelian.Ext B.resolution.target (sumObj U) q) : e=0 := by
  cases q with
  | zero =>
    apply Abelian.Ext.addEquiv₀.injective
    rw [map_zero]
    exact target_homZero U B _
  | succ q =>
    apply AcyclicResolution.target_extZero B.zeroSplit.reducedResolution (sumObj U)
      (reduced_term_extZero U B) _ q e
    intro n f hf
    refine ⟨0,?_⟩
    rw [comp_zero]
    exact (reduced_term_homZero U B (n+1) f).symm
end SumRealResolution

theorem realGroup_sum_extZero (I : Type u) (q : ℕ)
    (e : Abelian.Ext (realProductCondensed I) (sumObj U) q) : e=0 :=
  ext_zero_of_source_retract (pointRealIso I).inv (pointRealIso I).hom
    (pointRealIso I).inv_hom_id q
    (SumRealResolution.target_extZero U (realBD pointProbe I actualUniversalBD) q) e

theorem solidSource_sum_extPositive_zero (T : Profinite.{u}) (q : ℕ)
    (e : Abelian.Ext (G T) (sumObj U) (q+1)) : e=0 := by
  let i := SolidIntegerProduct.solidIntegerIso T
  apply ext_zero_of_source_retract i.hom i.inv i.hom_inv_id (q+1) _ e
  exact RealCircleExtDimensionShift.integerProduct_extPositive_zero_of_analytic_inputs
    (SolidIntegerProduct.Index T) (sumObj U) q
    (realGroup_sum_extZero U _) (circle_extHigh_sum_zero U _ q)

#print axioms realGroup_sum_extZero
#print axioms solidSource_sum_extPositive_zero
end CM
