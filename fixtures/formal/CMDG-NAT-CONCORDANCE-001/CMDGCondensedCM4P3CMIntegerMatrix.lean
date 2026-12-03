import CMDGCondensedCM4P3CMGeneratorSumAcyclic
import Mathlib.Algebra.BigOperators.Finsupp.Basic

/-! Recover actual row-finite integer matrices from condensed morphisms
between products. Work on Stonean sheaves and use their point naturality. -/
noncomputable section
set_option backward.isDefEq.respectTransparency false
set_option maxHeartbeats 800000
open CategoryTheory Limits Opposite
open CMDG.CondensedCM5R0
open CMDG.CondensedCM5R0.RealCircleStoneanPresheaf
open CMDG.CondensedCM5R0.RealCircleFiniteCoordinateNaturality
open CMDG.CondensedCM5R0.IntegerProductBridge
open CMDG.CondensedCM5R0.FiniteTorusBoundary
open CMDG.CondensedCM5R0.BreenDeligneProbe
universe u
namespace CM
local instance : HasLimitsOfSize.{u,u+1} IntegerProductBridge.Mod.{u} :=
  hasLimitsOfSizeShrink.{u,u+1,u+1,u} _
abbrev oneStonean : Stonean.{u} := Stonean.of (PUnit : Type u)
abbrev onePoint : oneStonean.{u} := PUnit.unit

variable {M N : Type (u+1)} [TopologicalSpace M] [AddCommGroup M] [IsTopologicalAddGroup M]
  [TopologicalSpace N] [AddCommGroup N] [IsTopologicalAddGroup N]

def probeAt (f : condensedTopologicalGroupViaSheaf M ⟶ condensedTopologicalGroupViaSheaf N)
    (S : Stonean.{u}) : C(S,M) →ₗ[ULift.{u+1} ℤ] C(S,N) :=
  (E.functor.preimage f).hom.app (op S) |>.hom

def pointMap (f : condensedTopologicalGroupViaSheaf M ⟶ condensedTopologicalGroupViaSheaf N) :
    M →+ N where
  toFun x := probeAt f oneStonean (ContinuousMap.const _ x) onePoint
  map_zero' := by
    change probeAt f oneStonean 0 onePoint = _
    rw [(probeAt f oneStonean).map_zero]
    rfl
  map_add' x y := by
    change probeAt f oneStonean (ContinuousMap.const _ x + ContinuousMap.const _ y) onePoint = _
    rw [(probeAt f oneStonean).map_add]
    rfl

theorem pointMap_probe (f : condensedTopologicalGroupViaSheaf M ⟶ condensedTopologicalGroupViaSheaf N)
    (S : Stonean.{u}) (g : C(S,M)) (x : S) :
    probeAt f S g x = pointMap f (g x) := by
  let p : oneStonean ⟶ S := CompHausLike.ofHom _ (ContinuousMap.const _ x)
  have h := (E.functor.preimage f).hom.naturality p.op
  have hh := congrArg (fun k : (probePresheaf M).obj (op S) ⟶
    (probePresheaf N).obj (op oneStonean) =>
      (show C(oneStonean,N) from k.hom g) onePoint) h
  exact hh.symm

theorem pointMap_ext {f g : condensedTopologicalGroupViaSheaf M ⟶ condensedTopologicalGroupViaSheaf N}
    (h : pointMap f = pointMap g) : f = g := by
  have hh : E.functor.preimage f = E.functor.preimage g := by
    apply Sheaf.hom_ext
    apply NatTrans.ext
    funext S
    apply ModuleCat.hom_ext
    apply LinearMap.ext
    intro z
    change probeAt f S.unop z = probeAt g S.unop z
    apply ContinuousMap.ext
    intro x
    rw [pointMap_probe,pointMap_probe,h]
  exact (by simpa using congrArg (fun k => E.functor.map k) hh)

theorem pointMap_induced (f : M →+ N) (hf : Continuous f) :
    pointMap (condensedGroupMap M f hf) = f := by
  apply AddMonoidHom.ext
  intro x
  unfold pointMap probeAt
  change (show C(oneStonean,N) from ((E.functor.preimage (E.functor.map (stoneanSheafMap M f hf))).hom.app
    (op oneStonean)).hom (ContinuousMap.const _ x)) onePoint = f x
  rw [Functor.preimage_map]
  rfl

variable {K : Type (u+1)} [TopologicalSpace K] [AddCommGroup K] [IsTopologicalAddGroup K]

theorem pointMap_comp (f : condensedTopologicalGroupViaSheaf M ⟶ condensedTopologicalGroupViaSheaf N)
    (g : condensedTopologicalGroupViaSheaf N ⟶ condensedTopologicalGroupViaSheaf K) :
    pointMap (f ≫ g) = (pointMap g).comp (pointMap f) := by
  have h : E.functor.preimage (f ≫ g) = E.functor.preimage f ≫ E.functor.preimage g := by
    apply E.functor.map_injective
    simp
  have hp (x : C(oneStonean,M)) : probeAt (f ≫ g) oneStonean x =
      probeAt g oneStonean (probeAt f oneStonean x) := by
    unfold probeAt
    rw [h]
    rfl
  apply AddMonoidHom.ext
  intro x
  change probeAt (f ≫ g) oneStonean (ContinuousMap.const _ x) onePoint = _
  rw [hp,pointMap_probe]
  rfl

variable (I J : Type u)
abbrev IntTop (I : Type u) := ULift.{u+1,u} (I → ℤ)
abbrev ZProd (I : Type u) := condensedTopologicalGroupViaSheaf (IntTop I)

def singletonIso : ZProd (PUnit : Type u) ≅ discreteIntegerCoeff.{u} where
  hom := (integerFan (PUnit : Type u)).proj PUnit.unit
  inv := (integerFanIsLimit (PUnit : Type u)).lift (Fan.mk discreteIntegerCoeff (fun _ => 𝟙 _))
  hom_inv_id := by
    apply (integerFanIsLimit (PUnit : Type u)).hom_ext
    intro j
    rw [Category.assoc]
    have h := (integerFanIsLimit (PUnit : Type u)).fac
      (Fan.mk discreteIntegerCoeff (fun _ => 𝟙 _)) j
    rw [h]
    change (integerFan (PUnit : Type u)).proj PUnit.unit ≫ 𝟙 Zdisc =
      𝟙 (integerFan (PUnit : Type u)).pt ≫ (integerFan (PUnit : Type u)).proj j.as
    rw [Category.comp_id,Category.id_comp]
  inv_hom_id := (integerFanIsLimit (PUnit : Type u)).fac _ (Discrete.mk PUnit.unit)

theorem integerReindex_proj (I J : Type u) (σ : J → I) (j : J) :
    integerReindex I J σ ≫ (integerFan J).proj j =
      (integerFan I).proj (σ j) := by
  change E.functor.map _ ≫ E.functor.map _ ≫ E.counitIso.hom.app Zdisc =
    E.functor.map _ ≫ E.counitIso.hom.app Zdisc
  rw [← E.functor.map_comp_assoc]
  congr 2

theorem integer_row_factor (f : ZProd I ⟶ ZProd J) (j : J) :
    ∃ s : Finset I, ∃ b : ZProd (↥s) ⟶ ZProd (PUnit : Type u),
      integerReindex I (↥s) Subtype.val ≫ b = f ≫ integerReindex J (PUnit : Type u) (fun _ => j) := by
  obtain ⟨s,b,hb⟩ := integerHom_finiteSupport I actualUniversalBD
    (f ≫ (integerFan J).proj j)
  refine ⟨s,b ≫ (singletonIso.{u}).inv,?_⟩
  apply (cancel_mono (singletonIso.{u}).hom).1
  simp only [Category.assoc,Iso.inv_hom_id,Category.comp_id]
  change integerReindex I (↥s) Subtype.val ≫ b = f ≫
    (integerReindex J (PUnit : Type u) (fun _ => j) ≫ (integerFan (PUnit : Type u)).proj PUnit.unit)
  rw [integerReindex_proj,hb]

theorem pointMap_integer_continuous (f : ZProd I ⟶ ZProd J) : Continuous (pointMap f) := by
  apply continuous_uliftUp.comp
  -- use the point-map equality at each output coordinate
  change Continuous (fun x : IntTop I => (pointMap f x).down)
  apply continuous_pi
  intro j
  obtain ⟨s,b,hb⟩ := integer_row_factor I J f j
  have hh := congrArg (fun k => pointMap k) hb
  rw [pointMap_comp,pointMap_comp] at hh
  change (pointMap b).comp (pointMap (condensedGroupMap _ _ _)) =
    (pointMap (condensedGroupMap _ _ _)).comp (pointMap f) at hh
  rw [pointMap_induced,pointMap_induced] at hh
  have he : (fun x : IntTop I => (pointMap f x).down j) =
      fun x => (pointMap b (reindexTopHom I (↥s) ℤ Subtype.val x)).down PUnit.unit := by
    funext x
    exact (congrArg (fun k : IntTop I →+ IntTop (PUnit : Type u) => (k x).down PUnit.unit) hh).symm
  rw [he]
  exact (continuous_of_discreteTopology : Continuous (fun z : IntTop (↥s) => (pointMap b z).down PUnit.unit)).comp (reindexTopHom_continuous I (↥s) ℤ Subtype.val)


/-- The finite coordinate support of each output row is obtained from
the actual condensed Hom factorization, not an assumed matrix model. -/
def rowSupport (f : ZProd I ⟶ ZProd J) (j : J) : Finset I :=
  Classical.choose (integer_row_factor I J f j)

theorem row_depends (f : ZProd I ⟶ ZProd J) (j : J) (x y : IntTop I)
    (h : ∀ i ∈ rowSupport I J f j, x.down i = y.down i) :
    (pointMap f x).down j = (pointMap f y).down j := by
  obtain ⟨b,hb⟩ := Classical.choose_spec (integer_row_factor I J f j)
  have hh := congrArg (fun k => pointMap k) hb
  rw [pointMap_comp,pointMap_comp] at hh
  change (pointMap b).comp (pointMap (condensedGroupMap _ _ _)) =
    (pointMap (condensedGroupMap _ _ _)).comp (pointMap f) at hh
  rw [pointMap_induced,pointMap_induced] at hh
  have he : reindexTopHom I (↥(rowSupport I J f j)) ℤ Subtype.val x =
      reindexTopHom I (↥(rowSupport I J f j)) ℤ Subtype.val y := by
    apply ULift.ext
    funext i
    exact h i.val i.property
  have hx := congrArg (fun k => (k x).down PUnit.unit) hh
  have hy := congrArg (fun k => (k y).down PUnit.unit) hh
  change (pointMap b (reindexTopHom I _ ℤ Subtype.val x)).down PUnit.unit =
    (pointMap f x).down j at hx
  change (pointMap b (reindexTopHom I _ ℤ Subtype.val y)).down PUnit.unit =
    (pointMap f y).down j at hy
  unfold rowSupport at he
  rw [he] at hx
  exact hx.symm.trans hy

attribute [local instance] Classical.decEq

def rowCoeff (f : ZProd I ⟶ ZProd J) (j : J) (i : I) : ℤ :=
  (pointMap f ⟨Pi.single i 1⟩).down j

theorem rowCoeff_zero (f : ZProd I ⟶ ZProd J) (j : J) (i : I)
    (h : i ∉ rowSupport I J f j) : rowCoeff I J f j i = 0 := by
  have hh := row_depends I J f j ⟨Pi.single i 1⟩ 0 (by
    intro k hk
    have hne : k ≠ i := fun he => h (he ▸ hk)
    simp [hne])
  simpa [rowCoeff] using hh

def integerMatrix (f : ZProd I ⟶ ZProd J) : J → I →₀ ℤ :=
  fun j => Finsupp.onFinset (rowSupport I J f j) (rowCoeff I J f j)
    (fun i hi => by by_contra hn; exact hi (rowCoeff_zero I J f j i hn))

def evalInt (I : Type u) (i : I) : IntTop I →+ ℤ where
  toFun x := x.down i
  map_zero' := rfl
  map_add' _ _ := rfl

theorem integerMatrix_apply (f : ZProd I ⟶ ZProd J) (x : IntTop I) (j : J) :
    (pointMap f x).down j =
      ∑ i ∈ (integerMatrix I J f j).support, integerMatrix I J f j i * x.down i := by
  let a := integerMatrix I J f j
  let y : IntTop I := ∑ i ∈ rowSupport I J f j, x.down i • (ULift.up (Pi.single i 1) : IntTop I)
  have hxy : (pointMap f x).down j = (pointMap f y).down j := by
    apply row_depends I J f j
    intro i hi
    change x.down i = evalInt I i y
    unfold y
    rw [map_sum]
    simp only [map_zsmul]
    change x.down i = ∑ k ∈ rowSupport I J f j, x.down k • ((Pi.single k 1 : I→ℤ) i)
    simp [Pi.single_apply, hi]
  rw [hxy]
  change (evalInt J j).comp (pointMap f) y = _
  unfold y
  rw [map_sum]
  simp only [map_zsmul]
  change ∑ i ∈ rowSupport I J f j, x.down i * rowCoeff I J f j i = _
  rw [← Finset.sum_subset (show a.support ⊆ rowSupport I J f j from
    Finsupp.support_onFinset_subset)]
  · apply Finset.sum_congr rfl
    intro i hi
    simp [integerMatrix,mul_comm]
  · intro i hi hni
    have hz : a i = 0 := Finsupp.notMem_support_iff.mp hni
    change rowCoeff I J f j i = 0 at hz
    rw [hz,mul_zero]

#print axioms pointMap_ext
#print axioms pointMap_integer_continuous
#print axioms integerMatrix_apply
end CM
