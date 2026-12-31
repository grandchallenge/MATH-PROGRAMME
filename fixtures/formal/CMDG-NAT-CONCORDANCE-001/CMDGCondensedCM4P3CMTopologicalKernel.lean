import CMDGCondensedCM4P3CMMatrixAnalyticLifts

/-! The categorical kernel of a continuous additive map between the
actual topological condensed groups is represented by its topological
kernel. In particular circle-matrix kernels are genuinely compact. -/
noncomputable section
set_option backward.isDefEq.respectTransparency false
set_option maxHeartbeats 800000
open CategoryTheory Limits Opposite
open CMDG.CondensedCM5R0
open CMDG.CondensedCM5R0.RealCircleStoneanPresheaf
open CMDG.CondensedCM5R0.RealCircleFiniteCoordinateNaturality
open CMDG.CondensedCM5R0.IntegerProductBridge
universe u
namespace CM
local instance : HasLimitsOfSize.{u,u+1} IntegerProductBridge.Mod.{u} :=
  hasLimitsOfSizeShrink.{u,u+1,u+1,u} _
variable {M N : Type (u+1)} [TopologicalSpace M] [AddCommGroup M] [IsTopologicalAddGroup M]
  [TopologicalSpace N] [AddCommGroup N] [IsTopologicalAddGroup N]
variable (f : M →+ N) (hf : Continuous f)

def topKernelInclusion :
    condensedTopologicalGroupViaSheaf (↥f.ker) ⟶ condensedTopologicalGroupViaSheaf M :=
  condensedGroupMap _ f.ker.subtype continuous_subtype_val

theorem topKernel_zero : topKernelInclusion f ≫ condensedGroupMap M f hf = 0 := by
  apply condensedGroupMap_comp_zero
  ext x
  exact x.property

def topKernelProbe {A : Sh.{u}} (g : A ⟶ stoneanModuleSheaf M)
    (hg : g ≫ stoneanSheafMap M f hf = 0) (S : Stonean.{u}ᵒᵖ)
    (a : A.obj.obj S) : C(S.unop,↥f.ker) := by
  let h : C(S.unop,M) := (g.hom.app S).hom a
  have hz (x : S.unop) : f (h x) = 0 := by
    have hh := congrArg (fun k : A ⟶ stoneanModuleSheaf N =>
      (show C(S.unop,N) from (k.hom.app S).hom a) x) hg
    exact hh
  exact ⟨fun x => ⟨h x,hz x⟩, h.continuous.subtype_mk _⟩

def topKernelProbeLinear {A : Sh.{u}} (g : A ⟶ stoneanModuleSheaf M)
    (hg : g ≫ stoneanSheafMap M f hf = 0) (S : Stonean.{u}ᵒᵖ) :
    A.obj.obj S →ₗ[ULift.{u+1} ℤ] C(S.unop,↥f.ker) where
  toFun := topKernelProbe f hf g hg S
  map_add' := by
    intro a b
    apply ContinuousMap.ext
    intro x
    apply Subtype.ext
    exact congrArg (fun h : C(S.unop,M) => h x) ((g.hom.app S).hom.map_add a b)
  map_smul' := by
    intro r a
    apply ContinuousMap.ext
    intro x
    apply Subtype.ext
    simp only [RingHom.id_apply,ContinuousMap.smul_apply]
    exact congrArg (fun h : C(S.unop,M) => h x) ((g.hom.app S).hom.map_smul r a)

def topKernelSheafLift {A : Sh.{u}} (g : A ⟶ stoneanModuleSheaf M)
    (hg : g ≫ stoneanSheafMap M f hf = 0) :
    A ⟶ stoneanModuleSheaf (↥f.ker) :=
  ⟨{ app := fun S => ModuleCat.ofHom (topKernelProbeLinear f hf g hg S),
      naturality := by
        intro S T k
        apply ModuleCat.hom_ext
        apply LinearMap.ext
        intro a
        apply ContinuousMap.ext
        intro x
        apply Subtype.ext
        exact congrArg (fun t : A.obj.obj S ⟶ (probePresheaf M).obj T =>
          (show C(T.unop,M) from t.hom a) x) (g.hom.naturality k) }⟩

theorem topKernelSheafLift_fac {A : Sh.{u}} (g : A ⟶ stoneanModuleSheaf M)
    (hg : g ≫ stoneanSheafMap M f hf = 0) :
    topKernelSheafLift f hf g hg ≫ stoneanSheafMap (↥f.ker) f.ker.subtype continuous_subtype_val = g := by
  apply Sheaf.hom_ext
  apply NatTrans.ext
  funext S
  apply ModuleCat.hom_ext
  apply LinearMap.ext
  intro a
  apply ContinuousMap.ext
  intro x
  rfl

omit [TopologicalSpace N] [IsTopologicalAddGroup N] in
theorem topKernelSheafInclusion_mono :
    Mono (stoneanSheafMap (↥f.ker) f.ker.subtype continuous_subtype_val) := by
  constructor
  intro A g h he
  apply Sheaf.hom_ext
  apply NatTrans.ext
  funext S
  apply ModuleCat.hom_ext
  apply LinearMap.ext
  intro a
  apply ContinuousMap.ext
  intro x
  apply Subtype.ext
  exact congrArg (fun k : A ⟶ stoneanModuleSheaf M =>
    (show C(S.unop,M) from (k.hom.app S).hom a) x) he

def topKernelSheafIsLimit :
    IsLimit (KernelFork.ofι
      (stoneanSheafMap (↥f.ker) f.ker.subtype continuous_subtype_val)
      (stoneanSheafMap_comp_zero _ f.ker.subtype continuous_subtype_val f hf
        (by ext x; exact x.property))) := by
  letI := topKernelSheafInclusion_mono f
  apply KernelFork.IsLimit.ofι'
  intro A g hg
  exact ⟨topKernelSheafLift f hf g hg,topKernelSheafLift_fac f hf g hg⟩

instance topKernelInclusion_mono : Mono (topKernelInclusion f) := by
  letI := topKernelSheafInclusion_mono f
  change Mono (E.functor.map (stoneanSheafMap (↥f.ker) f.ker.subtype continuous_subtype_val))
  infer_instance

def topKernelIsLimit :
    IsLimit (KernelFork.ofι (topKernelInclusion f) (topKernel_zero f hf)) := by
  apply KernelFork.IsLimit.ofι'
  intro A g hg
  let e := E.counitIso.app A
  let g' : E.inverse.obj A ⟶ stoneanModuleSheaf M :=
    E.functor.preimage (e.hom ≫ g)
  have hg' : g' ≫ stoneanSheafMap M f hf = 0 := by
    apply E.functor.map_injective
    rw [Functor.map_comp,Functor.map_zero]
    change E.functor.map g' ≫ condensedGroupMap M f hf = 0
    rw [show E.functor.map g' = e.hom ≫ g from E.functor.map_preimage _,
      Category.assoc,hg,comp_zero]
  refine ⟨e.inv ≫ E.functor.map (topKernelSheafLift f hf g' hg'),?_⟩
  change (e.inv ≫ E.functor.map _) ≫ E.functor.map _ = _
  rw [Category.assoc,← Functor.map_comp,topKernelSheafLift_fac]
  rw [show E.functor.map g' = e.hom ≫ g from E.functor.map_preimage _,
    Iso.inv_hom_id_assoc]

def topKernelIso :
    condensedTopologicalGroupViaSheaf (↥f.ker) ≅ kernel (condensedGroupMap M f hf) :=
  (topKernelIsLimit f hf).conePointUniqueUpToIso (limit.isLimit _)

local instance (L : Type u) : IsTopologicalAddGroup (TopProd L UnitAddCircle) := ⟨⟩
variable {I J : Type u} (a : J → I →₀ ℤ)

theorem circleMatrixKernel_compact :
    CompactSpace (↥(matrixTopHom a UnitAddCircle).ker) := by
  apply isCompact_iff_compactSpace.mp
  exact (isClosed_eq (matrixTopHom_continuous a UnitAddCircle) continuous_const).isCompact

def circleMatrixKernelIso :
    condensedTopologicalGroupViaSheaf (↥(matrixTopHom a UnitAddCircle).ker) ≅
      kernel (matrixMap a UnitAddCircle) :=
  topKernelIso _ (matrixTopHom_continuous a UnitAddCircle)

#print axioms topKernelIso
#print axioms circleMatrixKernel_compact
#print axioms circleMatrixKernelIso
end CM
