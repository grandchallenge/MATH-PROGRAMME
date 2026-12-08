import CMDGCondensedCM4P3CMScalarFreeFP

/-! A finite scalar-free projective resolution transports the vanishing
of a single positive scalar Ext degree to every row-finite kernel.
The induction shifts along actual projective covers. -/
noncomputable section
set_option backward.isDefEq.respectTransparency false
set_option maxHeartbeats 1000000
open CategoryTheory Limits
open CMDG.CondensedCM5R0
open CMDG.CondensedCM5R0.BreenDeligneFP
open CMDG.CondensedCM5R0.RealProductProjection
open CMDG.CondensedCM5R0.RealProductCondensedColimit
open CMDG.CondensedCM5R0.RealCircleStoneanPresheaf
open CMDG.CondensedCM5R0.CompactCover
universe u w
namespace CM
attribute [local instance] Classical.decEq
private noncomputable instance : HasExt.{u+2} CM.Ambient.{u} := HasExt.standard _

variable {I J : Type w}
variable (p : Fan (fun _ : I => discreteIntegerCoeff.{u}))
  (r : Fan (fun _ : J => discreteIntegerCoeff.{u}))
  (hp : IsLimit p) (hr : IsLimit r)
variable (a : J → I →₀ ℤ) (f : p.pt ⟶ r.pt)
variable (hf : ∀ j, f ≫ r.proj j = ∑ i ∈ (a j).support, a j i • p.proj i)
include hp hr hf

theorem fp_rowKernel_ext_zero (q : ℕ) {X : CM.Ambient.{u}}
    (hFP : FP scalarFreeProjectives (q+1) X)
    (hScalar : ∀ e : Abelian.Ext X discreteIntegerCoeff (q+1), e=0)
    (e : Abelian.Ext X (kernel f) (q+1)) : e=0 := by
  induction q generalizing X with
  | zero =>
    obtain ⟨P,hP,b,hb,hK⟩ := hFP
    obtain ⟨Q,hQ,c,hc⟩ := hK
    letI := hb
    letI := hc
    letI := hP.1
    letI := hQ.2
    let S := ShortComplex.kernelSequence b
    letI : Epi S.g := inferInstanceAs (Epi b)
    letI : Projective S.X₂ := inferInstanceAs (Projective P)
    let hS : S.ShortExact := ShortComplex.ShortExact.mk (ShortComplex.kernelSequence_exact b)
    let m : (kernel b ⟶ discreteIntegerCoeff.{u}) →ₗ[ℤ] (Q ⟶ discreteIntegerCoeff.{u}) :=
      { toFun := fun g => c ≫ g
        map_add' := fun x y => by rw [Preadditive.comp_add]
        map_smul' := fun z x => Preadditive.comp_zsmul _ _ _ }
    letI : Module.Free ℤ (kernel b ⟶ discreteIntegerCoeff.{u}) :=
      integralFree_of_injective m (fun x y h => (cancel_epi c).1 h)
    have hHom (g : kernel b ⟶ discreteIntegerCoeff.{u}) :
        ∃ k : P ⟶ discreteIntegerCoeff.{u}, kernel.ι b ≫ k = g := by
      obtain ⟨x,hx⟩ := Abelian.Ext.contravariant_sequence_exact₁ hS discreteIntegerCoeff
        (Abelian.Ext.mk₀ g) (by omega : 1+0=1) (hScalar _)
      obtain ⟨k,rfl⟩ := Abelian.Ext.homEquiv₀.symm.surjective x
      refine ⟨k,?_⟩
      change (Abelian.Ext.mk₀ (kernel.ι b)).comp (Abelian.Ext.mk₀ k) (zero_add 0) = _ at hx
      rw [Abelian.Ext.mk₀_comp_mk₀] at hx
      exact Abelian.Ext.homEquiv₀.symm.injective hx
    exact shortExact_extOne_right_zero_of_hom_extensions S hS _
      (fun x => x.eq_zero_of_projective)
      (fun g => rowFanKernel_hom_extends_of_free p r hp hr a f hf (kernel.ι b) hHom g) e
  | succ q ih =>
    obtain ⟨P,hP,b,hb,hK⟩ := hFP
    letI := hb
    letI := hP.1
    let S := ShortComplex.kernelSequence b
    letI : Epi S.g := inferInstanceAs (Epi b)
    letI : Projective S.X₂ := inferInstanceAs (Projective P)
    let hS : S.ShortExact := ShortComplex.ShortExact.mk (ShortComplex.kernelSequence_exact b)
    have hScalarLeft (z : Abelian.Ext (kernel b) discreteIntegerCoeff (q+1)) : z=0 := by
      obtain ⟨x,hx⟩ := Abelian.Ext.contravariant_sequence_exact₁ hS discreteIntegerCoeff z
        (by omega : 1+(q+1)=q+2) (hScalar _)
      have hz : x=0 := x.eq_zero_of_projective
      rw [hz,Abelian.Ext.comp_zero] at hx
      exact hx.symm
    exact shortExact_extSucc_right_zero S hS _ q
      (fun x => ih hK hScalarLeft x) (fun x => x.eq_zero_of_projective) e

theorem radius_rowKernel_ext_zero (S : Profinite.{u}) (L : Type u)
    (s : Radius L) (q : ℕ)
    (e : Abelian.Ext (compactFreeFunctor.obj (radiusBox S L s)) (kernel f) (q+1)) : e=0 :=
  fp_rowKernel_ext_zero p r hp hr a f hf q
    (scalarFree_compact_fp _ (q+1)) (radiusExtZero S L s q) e

theorem circle_rowKernel_extHigh_zero (L : Type u) (q : ℕ)
    (e : Abelian.Ext (circleProductCondensed L) (kernel f) (q+2)) : e=0 :=
  fp_rowKernel_ext_zero p r hp hr a f hf (q+1)
    (scalarFree_circle_fp L (q+2)) (FiniteTorusBoundary.circle_extHigh_zero L actualUniversalBD q) e

#print axioms fp_rowKernel_ext_zero
#print axioms radius_rowKernel_ext_zero
#print axioms circle_rowKernel_extHigh_zero
end CM
