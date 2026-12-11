import CMDGCondensedCM4P3CMTensorGeneratorSum
import CMDGCondensedCM4P3CMSolidification

/-! The free-probe internal Hom functor is exact on the actual solid category
and takes all solid targets into solid objects. -/
noncomputable section
set_option backward.isDefEq.respectTransparency false
set_option maxHeartbeats 180000
open CategoryTheory Limits MonoidalCategory MonoidalClosed Abelian
open CMDG.CondensedCM5R0
open CMDG.CondensedCM5R0.BreenDeligneProbe
universe u
namespace CM
local instance : solidObjects.{u}.IsClosedUnderCokernels := solid_cokernels_unconditional
local instance : PreservesFiniteLimits solidObjects.{u}.ι := solidInclusion_preservesFiniteLimits
local instance : PreservesFiniteColimits solidObjects.{u}.ι := solidInclusion_preservesFiniteColimits
private noncomputable instance : HasExt.{u+2} CM.Ambient.{u} := HasExt.standard _

theorem freeTensor_solid_extZero (P T : Profinite.{u}) (Y : CM.Ambient.{u})
    (hY : solidObjects Y) (q : ℕ) (e : Ext (F P ⊗ F T) Y (q+1)) : e=0 := by
  let i := freeProbeProductIso P T
  exact ext_zero_of_source_retract i.hom i.inv i.hom_inv_id (q+1)
    ((all_solid_probeExtPositive Y hY q (Profinite.of (P × T))).1) e

theorem freeTensor_solid_probeAcyclic (P : Profinite.{u}) (Y : CM.Ambient.{u})
    (hY : solidObjects Y) :
    BreenDeligneProbe.ProbeAcyclic (F P) Y :=
  fun U q e => freeTensor_solid_extZero P (Stonean.toProfinite.obj U) Y hY q e

theorem ihom_free_solid_preservesFiniteColimits (P : Profinite.{u}) :
    PreservesFiniteColimits (solidObjects.ι ⋙ ihom (F P)) := by
  let H := solidObjects.ι ⋙ ihom (F P)
  apply (Functor.preservesFiniteColimits_iff_forall_exact_map_and_epi H).mpr
  intro S hS
  letI : Mono S.f := hS.mono_f
  letI : Epi S.g := hS.epi_g
  have hm := (Functor.preservesFiniteLimits_iff_forall_exact_map_and_mono H).mp
    (by infer_instance) S hS
  exact ⟨hm.1, ihom_epi_of_probeAcyclic (F P) (S.map solidObjects.ι)
    (hS.map solidObjects.ι) (freeTensor_solid_probeAcyclic P _ S.X₁.property)⟩

theorem ihom_free_solid (P : Profinite.{u}) (Y : CM.Ambient.{u})
    (hY : solidObjects Y) : solidObjects ((ihom (F P)).obj Y) := by
  let H := solidObjects.ι ⋙ ihom (F P)
  letI : PreservesFiniteColimits H := ihom_free_solid_preservesFiniteColimits P
  let B : Solid := ⟨Y,hY⟩
  let A : Solid := solidCoverSource B
  let K : Solid := ⟨solidRelations Y hY,solidRelations_solid Y hY⟩
  let L : Solid := solidCoverSource K
  let f : L ⟶ A := ObjectProperty.homMk (solidPresentationMap Y hY)
  let g : A ⟶ B := solidCoverMap B
  have hz : f ≫ g = 0 := by
    apply ObjectProperty.hom_ext _
    change solidPresentationMap Y hY ≫ solidGeneratorCover Y hY = 0
    simp [solidPresentationMap,Category.assoc]
  let S := ShortComplex.mk f g hz
  have hS : (S.map solidObjects.ι).Exact := solidPresentation_exact Y hY
  letI : Epi (S.map solidObjects.ι).g := solidGeneratorCover_epi Y hY
  let c := hS.gIsCokernel
  have cc : IsColimit (CokernelCofork.ofπ S.g S.zero) := by
    apply isColimitOfReflects solidObjects.ι
    exact (CokernelCofork.isColimitMapCoconeEquiv _ solidObjects.ι).symm c
  have d := CokernelCofork.mapIsColimit _ cc H
  let e := (cokernelIsCokernel (H.map f)).coconePointUniqueUpToIso d
  exact solidObjects.prop_of_iso e
    (solidObjects.prop_cokernel (H.map f)
      (ihom_free_sum_solid (fun j : generatorIndex K.obj => Stonean.toProfinite.obj j.1) P)
      (ihom_free_sum_solid (fun j : generatorIndex Y => Stonean.toProfinite.obj j.1) P))

#print axioms freeTensor_solid_extZero
#print axioms ihom_free_solid_preservesFiniteColimits
#print axioms ihom_free_solid
end CM
