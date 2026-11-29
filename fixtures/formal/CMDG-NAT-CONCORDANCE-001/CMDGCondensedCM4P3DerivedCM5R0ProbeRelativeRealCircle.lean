import CMDGCondensedCM4P3DerivedCM5R0ProbeRelativeExact

/-! The actual real/circle sequence with an arbitrary profinite
probe inserted by free indexing and sheafification. -/
noncomputable section
set_option backward.isDefEq.respectTransparency false
universe u
open CategoryTheory Limits Opposite
namespace CMDG.CondensedCM5R0.BreenDeligneProbe
open RealProductProjection RealCircleStoneanPresheaf RealCircleSheafExact

local instance (I : Type u) : IsTopologicalAddGroup (ULift.{u+1,u} (I → UnitAddCircle)) := ⟨⟩

def integerPsh (I : Type u) : Psh.{u} where
  obj T := ModuleCat.of Coeff (C(T.unop, ULift.{u+1,u} (I → ℤ)))
  map f := ModuleCat.ofHom
    { toFun := fun g => g.comp f.unop.hom.hom
      map_add' := by intros; rfl
      map_smul' := by intros; rfl }
  map_id T := by ext g t; rfl
  map_comp f g := by ext h t; rfl

def integerRealPsh (I : Type u) : integerPsh I ⟶ realPsh I where
  app T := ModuleCat.ofHom
    { toFun := fun g => ⟨fun t => intProductTopHom I (g t),
        (intProductTopHom_continuous I).comp g.continuous⟩
      map_add' := by
        intro g h
        apply ContinuousMap.ext
        intro t
        exact map_add (intProductTopHom I) (g t) (h t)
      map_smul' := by
        intro r g
        apply ContinuousMap.ext
        intro t
        change (intProductTopHom I) (r.down • g t) = r.down • (intProductTopHom I) (g t)
        exact map_zsmul (intProductTopHom I) r.down (g t) }
  naturality := by intro T U f; apply ConcreteCategory.hom_ext; intro g; rfl

def realCirclePsh (I : Type u) : realPsh I ⟶ circlePsh I where
  app T := ModuleCat.ofHom
    { toFun := fun g => ⟨fun t => realProductTopHom I (g t),
        (realProductTopHom_continuous I).comp g.continuous⟩
      map_add' := by
        intro g h
        apply ContinuousMap.ext
        intro t
        exact map_add (realProductTopHom I) (g t) (h t)
      map_smul' := by
        intro r g
        apply ContinuousMap.ext
        intro t
        change (realProductTopHom I) (r.down • g t) = r.down • (realProductTopHom I) (g t)
        exact map_zsmul (realProductTopHom I) r.down (g t) }
  naturality := by intro T U f; apply ConcreteCategory.hom_ext; intro g; rfl

theorem pshRealCircle_zero (I : Type u) : integerRealPsh I ≫ realCirclePsh I = 0 := by
  apply NatTrans.ext
  funext T
  apply ConcreteCategory.hom_ext
  intro g
  change C(T.unop, ULift.{u+1,u} (I → ℤ)) at g
  apply ContinuousMap.ext
  intro t
  exact DFunLike.congr_fun (realProductTopHom_comp_intProductTopHom I) (g t)

def pshRealCircleSeq (I : Type u) : ShortComplex Psh.{u} :=
  ShortComplex.mk (integerRealPsh I) (realCirclePsh I) (pshRealCircle_zero I)

theorem pshRealCircle_stonean (I : Type u) (U : Stonean.{u}ᵒᵖ) :
    ((pshRealCircleSeq I).map ((evaluation _ _).obj (Stonean.toCompHaus.op.obj U))).ShortExact := by
  apply ShortComplex.ShortExact.mk'
  · apply (ShortComplex.moduleCat_exact_iff _).2
    intro g hg
    exact realToCircle_probe_kernel_lifts_integer I U.unop g hg
  · apply (ModuleCat.mono_iff_injective _).2
    exact intToReal_probe_injective I U.unop
  · apply (ModuleCat.epi_iff_surjective _).2
    exact realToCircle_probe_surjective I U.unop

abbrev relativeInteger (I : Type u) (S : Profinite.{u}) : Ambient.{u} :=
  moduleSheafification.obj (indexedSum (probeSet S) (integerPsh I))

abbrev relativeReal (I : Type u) (S : Profinite.{u}) : Ambient.{u} :=
  moduleSheafification.obj (indexedSum (probeSet S) (realPsh I))

def relativeRealCircleSeq (I : Type u) (S : Profinite.{u}) : ShortComplex Ambient.{u} :=
  (pshRealCircleSeq I).map (relativeSheafify (probeSet S))

theorem relativeRealCircle_shortExact (I : Type u) (S : Profinite.{u}) :
    (relativeRealCircleSeq I S).ShortExact :=
  relativeSheafify_shortExact_of_stonean _ _ (pshRealCircle_stonean I)

#print axioms relativeRealCircle_shortExact
end CMDG.CondensedCM5R0.BreenDeligneProbe
