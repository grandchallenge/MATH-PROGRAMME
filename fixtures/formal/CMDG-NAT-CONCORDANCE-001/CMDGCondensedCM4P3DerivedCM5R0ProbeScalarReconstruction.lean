import CMDGCondensedCM4P3DerivedCM5R0ProbeScalarSlices

noncomputable section
set_option backward.isDefEq.respectTransparency false
universe u
open CategoryTheory Limits Opposite
namespace CMDG.CondensedCM5R0.BreenDeligneProbe

abbrev testObj (T : Profinite.{u}) := op (profiniteToCompHaus.obj T)

def sliceSection {P T : Profinite.{u}} (f : ScalarIndexedHom P (freeProbe T)) :
    LocallyConstant (P × T) Coeff :=
  let U := testObj (Profinite.of (P × T))
  let k : (probeSet P).obj U :=
    ⟨CompHausLike.ofHom _ (⟨Prod.fst,continuous_fst⟩ : C(P × T,P))⟩
  let a := freeProfiniteSectionsEquiv T (freeProbe T) (𝟙 _)
  indexedValue f U k ((freeProbe T).obj.map
    (CompHausLike.ofHom _ (⟨Prod.snd,continuous_snd⟩ : C(P × T,T))).op a)

theorem sliceSection_apply {P T : Profinite.{u}} (f : ScalarIndexedHom P (freeProbe T))
    (p : P) (t : T) :
    sliceSection f (p,t) = freeProfiniteDiscreteIntegerHomEquiv T (scalarSlice f p) t := by
  let a := freeProfiniteSectionsEquiv T (freeProbe T) (𝟙 _)
  let U := testObj (Profinite.of (P × T))
  let k : (probeSet P).obj U :=
    ⟨CompHausLike.ofHom _ (⟨Prod.fst,continuous_fst⟩ : C(P × T,P))⟩
  let b : (profiniteToCompHaus.obj (Profinite.of (P × T))) ⟶ profiniteToCompHaus.obj T :=
    CompHausLike.ofHom _ (⟨Prod.snd,continuous_snd⟩ : C(P × T,T))
  change indexedValue f U k ((freeProbe T).obj.map b.op a) (p,t) = _
  rw [indexedValue_at]
  have h := ConcreteCategory.congr_hom ((scalarSlice f p).hom.naturality b.op) a
  change (show LocallyConstant (P × T) Coeff from
    (scalarSlice f p).hom.app U ((freeProbe T).obj.map b.op a)) =
      LocallyConstant.comap b.hom.hom (show LocallyConstant T Coeff from
        (scalarSlice f p).hom.app (testObj T) a) at h
  have h' := freeProfiniteSectionsEquiv_naturality_target T (𝟙 (freeProbe T)) (scalarSlice f p)
  rw [Category.id_comp] at h'
  change (show LocallyConstant T Coeff from freeProfiniteSectionsEquiv T _ (scalarSlice f p)) =
    (show LocallyConstant T Coeff from (scalarSlice f p).hom.app (testObj T) a) at h'
  exact (congrArg (fun v : LocallyConstant (P × T) Coeff => v (p,t)) h).trans
    (congrArg (fun v : LocallyConstant T Coeff => v t) h').symm

theorem freeScalarSlice_locallyConstant {P T : Profinite.{u}} (f : ScalarIndexedHom P (freeProbe T)) :
    IsLocallyConstant (scalarSlice f) := by
  have h := locallyConstant_slices (sliceSection f)
  apply (IsLocallyConstant.iff_exists_open _).2
  intro p
  obtain ⟨U,hU,hp,hf⟩ := h.exists_open p
  refine ⟨U,hU,hp,?_⟩
  intro p' hp'
  apply (freeProfiniteDiscreteIntegerHomEquiv T).injective
  ext t
  rw [← sliceSection_apply, ← sliceSection_apply]
  exact congrArg ULift.down (congrFun (hf p' hp') t)

def sliceAssemblyValue {P : Profinite.{u}} {A : Ambient.{u}}
    (g : LocallyConstant P (A ⟶ discreteIntegerCoeff))
    (U : CompHaus.{u}ᵒᵖ) (k : (probeSet P).obj U) (a : A.obj.obj U) :
    LocallyConstant U.unop Coeff :=
  ⟨fun x => (show LocallyConstant U.unop Coeff from (g (k.down.hom.hom x)).hom.app U a) x,
    by
      apply (IsLocallyConstant.iff_eventually_eq _).2
      intro x
      have hg := (g.isLocallyConstant.comp_continuous k.down.hom.hom.continuous).eventually_eq x
      have ha := (show LocallyConstant U.unop Coeff from
        (g (k.down.hom.hom x)).hom.app U a).isLocallyConstant.eventually_eq x
      filter_upwards [hg,ha] with y hy hya
      change g (k.down.hom.hom y) = g (k.down.hom.hom x) at hy
      rw [hy]
      exact hya⟩

def sliceAssemblyLeg {P : Profinite.{u}} {A : Ambient.{u}}
    (g : LocallyConstant P (A ⟶ discreteIntegerCoeff))
    (U : CompHaus.{u}ᵒᵖ) (k : (probeSet P).obj U) :
    A.obj.obj U ⟶ discreteIntegerCoeff.obj.obj U :=
  ModuleCat.ofHom {
    toFun := sliceAssemblyValue g U k
    map_add' := by
      intro a b
      change sliceAssemblyValue g U k (a+b) =
        sliceAssemblyValue g U k a + sliceAssemblyValue g U k b
      apply LocallyConstant.ext
      intro x
      have h := ((g (k.down.hom.hom x)).hom.app U).hom.map_add a b
      have hh := congrArg (fun v : discreteIntegerCoeff.obj.obj U =>
        (show LocallyConstant U.unop Coeff from v) x) h
      exact hh
    map_smul' := by
      intro r a
      apply LocallyConstant.ext
      intro x
      have h := ((g (k.down.hom.hom x)).hom.app U).hom.map_smulₛₗ r a
      have hh := congrArg (fun v : discreteIntegerCoeff.obj.obj U =>
        (show LocallyConstant U.unop Coeff from v) x) h
      exact hh }

def scalarAssemble {P : Profinite.{u}} {A : Ambient.{u}}
    (g : LocallyConstant P (A ⟶ discreteIntegerCoeff)) : ScalarIndexedHom P A where
  app U := Sigma.desc (sliceAssemblyLeg g U)
  naturality := by
    intro U V b
    apply Sigma.hom_ext
    intro k
    change Sigma.ι (fun _ : (probeSet P).obj U => A.obj.obj U) k ≫
      Limits.Sigma.map' ((probeSet P).map b) (fun _ => A.obj.map b) ≫
      Sigma.desc (sliceAssemblyLeg g V) =
      Sigma.ι (fun _ : (probeSet P).obj U => A.obj.obj U) k ≫
      Sigma.desc (sliceAssemblyLeg g U) ≫ discreteIntegerCoeff.obj.map b
    rw [Sigma.ι_comp_map'_assoc,Sigma.ι_desc,Sigma.ι_desc_assoc]
    apply ConcreteCategory.hom_ext
    intro a
    change (sliceAssemblyValue g V ((probeSet P).map b k) (A.obj.map b a)) =
      LocallyConstant.comap b.unop.hom.hom (sliceAssemblyValue g U k a)
    apply LocallyConstant.ext
    intro x
    have h := ConcreteCategory.congr_hom
      ((g (k.down.hom.hom (b.unop.hom.hom x))).hom.naturality b) a
    have hh := congrArg (fun v : discreteIntegerCoeff.obj.obj V =>
      (show LocallyConstant V.unop Coeff from v) x) h
    exact hh

theorem scalarAssemble_slice {P : Profinite.{u}} {A : Ambient.{u}}
    (g : LocallyConstant P (A ⟶ discreteIntegerCoeff)) (p : P) :
    scalarSlice (scalarAssemble g) p = g p := by
  apply ObjectProperty.hom_ext
  apply NatTrans.ext
  funext U
  change Sigma.ι (fun _ : (probeSet P).obj U => A.obj.obj U) (constIndex P p U) ≫
    Sigma.desc (sliceAssemblyLeg g U) = (g p).hom.app U
  rw [Sigma.ι_desc]
  apply ConcreteCategory.hom_ext
  intro a
  change sliceAssemblyValue g U (constIndex P p U) a =
    (show LocallyConstant U.unop Coeff from (g p).hom.app U a)
  apply LocallyConstant.ext
  intro x
  rfl

#print axioms freeScalarSlice_locallyConstant
#print axioms scalarAssemble_slice
end CMDG.CondensedCM5R0.BreenDeligneProbe
