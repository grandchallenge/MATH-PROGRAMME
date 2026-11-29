import CMDGCondensedCM4P3DerivedCM5R0InternalCanonicalComparison

/-! Scalar-valued probe-indexed morphisms are determined by their
constant-probe slices. Compactness controls the variation of these slices. -/
noncomputable section
set_option backward.isDefEq.respectTransparency false
universe u
open CategoryTheory Limits Opposite
namespace CMDG.CondensedCM5R0.BreenDeligneProbe

theorem locallyConstant_slices {X Y V : Type*} [TopologicalSpace X]
    [TopologicalSpace Y] [CompactSpace Y] (f : LocallyConstant (X × Y) V) :
    IsLocallyConstant (fun x : X => fun y : Y => f (x,y)) := by
  apply (IsLocallyConstant.iff_exists_open _).2
  intro x
  let N : Set (X × Y) := {z | f z = f (x,z.2)}
  have hN : IsOpen N := by
    have h := f.isLocallyConstant.prodMk
      (f.isLocallyConstant.comp_continuous ((continuous_const (y := x)).prodMk continuous_snd))
    have hh := h.comp (fun z : V × V => z.1 = z.2) {True}
    convert hh using 1
    ext z
    simp [N]
  obtain ⟨U,W,hU,hW,hx,hY,hUW⟩ :=
    generalized_tube_lemma (isCompact_singleton (x := x)) isCompact_univ hN
      (by intro z hz; have hh := hz.1; simp only [Set.mem_singleton_iff] at hh
          change f z = f (x,z.2); rw [← hh])
  refine ⟨U,hU,hx rfl,?_⟩
  intro x' hx'
  funext y
  exact hUW ⟨hx',hY (Set.mem_univ y)⟩

abbrev ScalarIndexedHom (P : Profinite.{u}) (A : Ambient.{u}) :=
  indexedSum (probeSet P) A.obj ⟶ discreteIntegerCoeff.obj

def constIndex (P : Profinite.{u}) (p : P) (U : CompHaus.{u}ᵒᵖ) :
    (probeSet P).obj U :=
  ⟨CompHausLike.ofHom _ (⟨fun _ => p,continuous_const⟩ : C(U.unop,P))⟩

def scalarSlice {P : Profinite.{u}} {A : Ambient.{u}}
    (f : ScalarIndexedHom P A) (p : P) : A ⟶ discreteIntegerCoeff :=
  ⟨{ app U := Sigma.ι (fun _ : (probeSet P).obj U => A.obj.obj U) (constIndex P p U) ≫ f.app U
     naturality := by
       intro U V g
       rw [Category.assoc, ← f.naturality, ← Category.assoc]
       rw [Category.assoc]
       change A.obj.map g ≫ Sigma.ι (fun _ : (probeSet P).obj V => A.obj.obj V) (constIndex P p V) ≫ f.app V =
         Sigma.ι (fun _ : (probeSet P).obj U => A.obj.obj U) (constIndex P p U) ≫ Limits.Sigma.map' ((probeSet P).map g)
           (fun _ => A.obj.map g) ≫ f.app V
       rw [Sigma.ι_comp_map'_assoc]
       rfl }⟩

def indexedValue {P : Profinite.{u}} {A : Ambient.{u}} (f : ScalarIndexedHom P A)
    (U : CompHaus.{u}ᵒᵖ) (k : (probeSet P).obj U) (a : A.obj.obj U) :
    LocallyConstant U.unop Coeff :=
  f.app U (Sigma.ι (fun _ : (probeSet P).obj U => A.obj.obj U) k a)

theorem indexedValue_at {P : Profinite.{u}} {A : Ambient.{u}} (f : ScalarIndexedHom P A)
    (U : CompHaus.{u}ᵒᵖ) (k : (probeSet P).obj U) (a : A.obj.obj U) (x : U.unop) :
    indexedValue f U k a x = (show LocallyConstant U.unop Coeff from (scalarSlice f (k.down.hom.hom x)).hom.app U a) x := by
  let b := (CMDG.CondensedCM4P3G.coefficientPointProbeMap U.unop x).op
  have h₁ := ConcreteCategory.congr_hom (f.naturality b)
    (Sigma.ι (fun _ : (probeSet P).obj U => A.obj.obj U) k a)
  rw [ConcreteCategory.comp_apply,ConcreteCategory.comp_apply,indexed_restrict_generator] at h₁
  have h₂ := ConcreteCategory.congr_hom ((scalarSlice f (k.down.hom.hom x)).hom.naturality b) a
  change (indexedValue f _ ((probeSet P).map b k) (A.obj.map b a) :
    LocallyConstant (CompHaus.of PUnit.{u+1}) Coeff) =
      LocallyConstant.comap b.unop.hom.hom (indexedValue f U k a) at h₁
  have hk : (probeSet P).map b k = constIndex P (k.down.hom.hom x) _ := by
    apply ULift.ext
    apply ConcreteCategory.hom_ext
    intro z
    rfl
  rw [hk] at h₁
  change indexedValue f _ (constIndex P (k.down.hom.hom x) _) (A.obj.map b a) =
    LocallyConstant.comap b.unop.hom.hom
      (show LocallyConstant U.unop Coeff from (scalarSlice f (k.down.hom.hom x)).hom.app U a) at h₂
  exact congrArg (fun q : LocallyConstant (CompHaus.of PUnit.{u+1}) Coeff => q PUnit.unit)
    (h₁.symm.trans h₂)

theorem scalarSlice_injective (P : Profinite.{u}) (A : Ambient.{u}) :
    Function.Injective (fun f : ScalarIndexedHom P A => scalarSlice f) := by
  intro f g h
  apply NatTrans.ext
  funext U
  apply Sigma.hom_ext
  intro k
  apply ConcreteCategory.hom_ext
  intro a
  apply LocallyConstant.ext
  intro x
  change indexedValue f U k a x = indexedValue g U k a x
  change scalarSlice f = scalarSlice g at h
  rw [indexedValue_at,indexedValue_at,h]

#print axioms locallyConstant_slices
#print axioms scalarSlice_injective
end CMDG.CondensedCM5R0.BreenDeligneProbe
