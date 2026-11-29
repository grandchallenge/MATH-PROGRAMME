import CMDGCondensedCM4P3DerivedCM5R0InternalDerivedSetup

/-! Detection of internal Hom acyclicity by Stonean probes. All Ext
groups are in the existing standard derived category. -/
noncomputable section
set_option backward.isDefEq.respectTransparency false
universe u
open CategoryTheory Limits MonoidalCategory MonoidalClosed Opposite
namespace CMDG.CondensedCM5R0.BreenDeligneProbe
open RealProductProjection

abbrev freeProbe (P : Profinite.{u}) : Ambient.{u} :=
  (Condensed.profiniteFree Coeff).obj P

abbrev ProbeAcyclic (A Y : Ambient.{u}) : Prop :=
  ∀ (U : Stonean.{u}) (q : ℕ)
    (e : Abelian.Ext (A ⊗ freeProbe (Stonean.toProfinite.obj U)) Y (q+1)), e = 0

theorem solidProbeAcyclic (T S : Profinite.{u}) :
    ProbeAcyclic (underivedObject T) (underivedObject S) := by
  intro U q e
  let P := Stonean.toProfinite.obj U
  let i := β_ (underivedObject T) (freeProbe P)
  have hz := freeProbeTensor_extPositive_zero P T S q
    ((Abelian.Ext.mk₀ i.inv).comp e (zero_add (q+1)))
  have h := congrArg (fun a => (Abelian.Ext.mk₀ i.hom).comp a (zero_add (q+1))) hz
  rw [Abelian.Ext.mk₀_comp_mk₀_assoc,Iso.hom_inv_id,Abelian.Ext.mk₀_id_comp,Abelian.Ext.comp_zero] at h
  exact h

theorem probeAcyclic_cokernel (A : Ambient.{u}) (Q : ShortComplex Ambient.{u})
    (hQ : Q.ShortExact) (hI : Injective Q.X₂) (h : ProbeAcyclic A Q.X₁) :
    ProbeAcyclic A Q.X₃ := by
  intro U q e
  letI := hI
  obtain ⟨z,hz⟩ := Abelian.Ext.covariant_sequence_exact₃
    (A ⊗ freeProbe (Stonean.toProfinite.obj U)) hQ e
    (rfl : q+1+1 = q+2) (h U (q+1) _)
  rw [Abelian.Ext.eq_zero_of_injective z,Abelian.Ext.zero_comp] at hz
  exact hz.symm

theorem ihom_epi_of_probeAcyclic (A : Ambient.{u}) (Q : ShortComplex Ambient.{u})
    (hQ : Q.ShortExact) (h : ProbeAcyclic A Q.X₁) :
    Epi ((ihom A).map Q.g) := by
  rw [CondensedMod.epi_iff_surjective_on_stonean]
  intro U y
  let P := Stonean.toProfinite.obj U
  let f := (freeProfiniteSectionsEquiv P ((ihom A).obj Q.X₃)).symm y
  let a := uncurry f
  obtain ⟨b,hb⟩ := Abelian.Ext.covariant_sequence_exact₃
    (A ⊗ freeProbe P) hQ (Abelian.Ext.mk₀ a)
    (rfl : 0+1=1) (h U 0 _)
  let g := Abelian.Ext.addEquiv₀ b
  have hg : g ≫ Q.g = a := by
    apply Abelian.Ext.addEquiv₀.symm.injective
    change Abelian.Ext.mk₀ (g ≫ Q.g) = Abelian.Ext.mk₀ a
    rw [← Abelian.Ext.mk₀_comp_mk₀,Abelian.Ext.mk₀_addEquiv₀_apply]
    exact hb
  refine ⟨freeProfiniteSectionsEquiv P _ (curry g),?_⟩
  change (((Condensed.forget Coeff).map ((ihom A).map Q.g)).hom.app
    (op (profiniteToCompHaus.obj P))) (freeProfiniteSectionsEquiv P _ (curry g)) = y
  rw [← freeProfiniteSectionsEquiv_naturality_target]
  rw [← curry_natural_right,hg]
  change freeProfiniteSectionsEquiv P _ (curry (uncurry f)) = y
  rw [curry_uncurry]
  exact (freeProfiniteSectionsEquiv P _).apply_symm_apply y

#print axioms solidProbeAcyclic
#print axioms probeAcyclic_cokernel
#print axioms ihom_epi_of_probeAcyclic
end CMDG.CondensedCM5R0.BreenDeligneProbe
