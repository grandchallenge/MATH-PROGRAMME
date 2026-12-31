import CMDGCondensedCM4P3DerivedCM5R0InternalDerivedAcyclic

/-! Induction through the actual syzygies of an injective resolution.
The probe condition guarantees exactness after internal Hom. -/
noncomputable section
set_option backward.isDefEq.respectTransparency false
universe u
open CategoryTheory Limits MonoidalCategory MonoidalClosed
namespace CMDG.CondensedCM5R0.BreenDeligneProbe

variable {Y : Ambient.{u}} (I : InjectiveResolution Y)

abbrev syzygy (n : ℕ) := kernel (I.cocomplex.d n (n+1))

def syzygyProjection (n : ℕ) : I.cocomplex.X n ⟶ syzygy I (n+1) :=
  kernel.lift _ (I.cocomplex.d n (n+1)) (I.complex_d_comp n)

theorem syzygyProjection_ι (n : ℕ) :
    syzygyProjection I n ≫ kernel.ι (I.cocomplex.d (n+1) (n+2)) =
      I.cocomplex.d n (n+1) := kernel.lift_ι _ _ _

theorem syzygySeq_zero (n : ℕ) :
    kernel.ι (I.cocomplex.d n (n+1)) ≫ syzygyProjection I n = 0 := by
  apply (cancel_mono (kernel.ι (I.cocomplex.d (n+1) (n+2)))).1
  rw [Category.assoc,syzygyProjection_ι,kernel.condition,zero_comp]

def syzygySeq (n : ℕ) : ShortComplex Ambient.{u} :=
  ShortComplex.mk _ _ (syzygySeq_zero I n)

theorem syzygySeq_shortExact (n : ℕ) : (syzygySeq I n).ShortExact := by
  have hp : Epi (syzygyProjection I n) :=
    (ShortComplex.exact_iff_epi_kernel_lift _).1 (I.exact_succ n)
  apply ShortComplex.ShortExact.mk' ?_ (by change Mono (kernel.ι _); infer_instance) hp
  apply ShortComplex.exact_of_f_is_kernel
  change IsLimit (KernelFork.ofι (kernel.ι (I.cocomplex.d n (n+1))) (syzygySeq_zero I n))
  refine isLimitAux _ (fun s => kernel.lift (I.cocomplex.d n (n+1)) s.ι ?_) ?_ ?_
  · rw [← syzygyProjection_ι I n,← Category.assoc,s.condition,zero_comp]
  · intro s
    exact kernel.lift_ι _ _ _
  · intro s m hm
    apply (cancel_mono (kernel.ι (I.cocomplex.d n (n+1)))).1
    rw [kernel.lift_ι]
    exact hm

def syzygyZeroIso : Y ≅ syzygy I 0 :=
  I.isLimitKernelFork.conePointUniqueUpToIso (limit.isLimit _)

theorem probeAcyclic_iso (A X Z : Ambient.{u}) (i : X ≅ Z)
    (h : ProbeAcyclic A X) : ProbeAcyclic A Z := by
  intro U q e
  have hz := h U q (e.comp (Abelian.Ext.mk₀ i.inv) (add_zero (q+1)))
  have hh := congrArg (fun a => a.comp (Abelian.Ext.mk₀ i.hom) (add_zero (q+1))) hz
  rw [Abelian.Ext.comp_assoc_of_second_deg_zero,Abelian.Ext.mk₀_comp_mk₀,
    Iso.inv_hom_id,Abelian.Ext.comp_mk₀_id,Abelian.Ext.zero_comp] at hh
  exact hh

theorem syzygy_probeAcyclic (A : Ambient.{u}) (h : ProbeAcyclic A Y) (n : ℕ) :
    ProbeAcyclic A (syzygy I n) := by
  induction n with
  | zero => exact probeAcyclic_iso A Y _ (syzygyZeroIso I) h
  | succ n ih =>
    exact probeAcyclic_cokernel A (syzygySeq I n) (syzygySeq_shortExact I n)
      (I.injective n) ih

theorem ihomResolution_exactAt (A : Ambient.{u}) (h : ProbeAcyclic A Y) (n : ℕ) :
    (((ihom A).mapHomologicalComplex (ComplexShape.up ℕ)).obj I.cocomplex).ExactAt (n+1) := by
  let F := ihom A
  have he : Epi (F.map (syzygyProjection I n)) :=
    ihom_epi_of_probeAcyclic A (syzygySeq I n) (syzygySeq_shortExact I n)
      (syzygy_probeAcyclic I A h n)
  let e := PreservesKernel.iso F (I.cocomplex.d (n+1) (n+2))
  have hm : F.map (syzygyProjection I n) ≫ e.hom =
      kernel.lift (F.map (I.cocomplex.d (n+1) (n+2)))
        (F.map (I.cocomplex.d n (n+1))) (by rw [← F.map_comp,I.complex_d_comp,F.map_zero]) := by
    apply (cancel_mono (kernel.ι (F.map (I.cocomplex.d (n+1) (n+2))))).1
    rw [Category.assoc,PreservesKernel.iso_hom,kernelComparison_comp_ι,
      ← F.map_comp,syzygyProjection_ι,kernel.lift_ι]
  rw [HomologicalComplex.exactAt_iff' _ n (n+1) (n+2) (by simp) (by simp)]
  apply (ShortComplex.exact_iff_epi_kernel_lift _).2
  change Epi (kernel.lift (F.map (I.cocomplex.d (n+1) (n+2)))
        (F.map (I.cocomplex.d n (n+1))) _)
  rw [← hm]
  infer_instance

include I in
theorem internalDerived_isZero_of_probeAcyclic (A : Ambient.{u}) (h : ProbeAcyclic A Y)
    (n : ℕ) : IsZero ((internalDerived A (n+1)).obj Y) := by
  apply IsZero.of_iso _ (I.isoRightDerivedObj (ihom A) (n+1))
  change IsZero ((((ihom A).mapHomologicalComplex (ComplexShape.up ℕ)).obj I.cocomplex).homology (n+1))
  rw [← HomologicalComplex.exactAt_iff_isZero_homology]
  exact ihomResolution_exactAt I A h n

theorem solidInternalDerived_isZero (T S : Profinite.{u}) (n : ℕ) :
    IsZero ((internalDerived (underivedObject T) (n+1)).obj (underivedObject S)) :=
  internalDerived_isZero_of_probeAcyclic (injectiveResolution (underivedObject S)) _
    (solidProbeAcyclic T S) n

#print axioms internalDerived_isZero_of_probeAcyclic
#print axioms solidInternalDerived_isZero
end CMDG.CondensedCM5R0.BreenDeligneProbe
