import CMDGCondensedCM4P3CMCircleSumExt
import CMDGCondensedCM4P3DerivedCM5R0RealBoxCechHom

noncomputable section
set_option backward.isDefEq.respectTransparency false
set_option maxHeartbeats 800000
open CategoryTheory Limits
open CMDG.CondensedCM5R0
open CMDG.CondensedCM5R0.CompactCover
open CMDG.CondensedCM5R0.RealProductProjection
open CMDG.CondensedCM5R0.RealProductCondensedColimit
universe u
namespace CM
attribute [local instance] Classical.decEq
private noncomputable instance : HasExt.{u+2} CM.Ambient.{u} := HasExt.standard _
variable {J : Type (u+1)} (U : J → Profinite.{u})

def scalarCoord (j : J) (i : LiftedSourceBasisIndex (U j)) :
    sumObj U ⟶ discreteIntegerCoeff.{u} :=
  Sigma.π (sumFamily U) j ≫ (gsFreeSolidToCoefficientProductIso (U j)).hom ≫
    Pi.π (fun _ : LiftedSourceBasisIndex (U j) => discreteIntegerCoeff.{u}) i

theorem scalarCoord_hom_ext {A : CM.Ambient.{u}} (f g : A ⟶ sumObj U)
    (h : ∀ j i, f ≫ scalarCoord U j i = g ≫ scalarCoord U j i) : f=g := by
  apply sub_eq_zero.mp
  apply coproduct_projections_detect
  intro j
  rw [Preadditive.sub_comp,sub_eq_zero]
  apply (cancel_mono (gsFreeSolidToCoefficientProductIso (U j)).hom).1
  apply Pi.hom_ext
  intro i
  simpa only [scalarCoord,Category.assoc] using h j i

variable (S : Profinite.{u}) (I : Type u)

def radiusSumHomEquiv (r : Radius I) :
    (compactFreeFunctor.obj (profiniteToCompHaus.obj S) ⟶ sumObj U) ≃
    (compactFreeFunctor.obj (radiusBox S I r) ⟶ sumObj U) where
  toFun g := compactFreeFunctor.map (radiusProjection S I r) ≫ g
  invFun f := compactFreeFunctor.map (radiusZero S I r) ≫ f
  left_inv g := by
    change compactFreeFunctor.map (radiusZero S I r) ≫ (compactFreeFunctor.map (radiusProjection S I r) ≫ g) = g
    rw [← Category.assoc,← Functor.map_comp,radiusZero_projection,compactFreeFunctor.map_id,Category.id_comp]
  right_inv f := by
    apply scalarCoord_hom_ext U
    intro j i
    let e := radiusHomEquiv S I r
    have hh := e.apply_symm_apply (f ≫ scalarCoord U j i)
    rw [radiusHomEquiv_symm_zero] at hh
    change compactFreeFunctor.map (radiusProjection S I r) ≫
      (compactFreeFunctor.map (radiusZero S I r) ≫ (f ≫ scalarCoord U j i)) = _ at hh
    simpa only [Category.assoc] using hh

theorem radiusSumHomEquiv_natural {r t : Radius I} (f : r ⟶ t)
    (g : compactFreeFunctor.obj (profiniteToCompHaus.obj S) ⟶ sumObj U) :
    compactFreeFunctor.map (radiusInclusion S I f) ≫ radiusSumHomEquiv U S I t g =
      radiusSumHomEquiv U S I r g := by
  change compactFreeFunctor.map (radiusInclusion S I f) ≫
    (compactFreeFunctor.map (radiusProjection S I t) ≫ g) = _
  rw [← Category.assoc,← Functor.map_comp,radiusInclusion_projection]
  rfl

theorem radiusSumExtZero (r : Radius I) (q : ℕ)
    (e : Abelian.Ext (compactFreeFunctor.obj (radiusBox S I r)) (sumObj U) (q+1)) : e=0 := by
  apply targetFinite_detect U _ (compactFree_targetFinite U _ _) e
  intro j
  exact gs_target_ext_zero (U j) _ (radiusExtZero S I r q) _

theorem boxSumCechTerm_extZero (n q : ℕ)
    (e : Abelian.Ext (boxCechTerm S I n) (sumObj U) (q+1)) : e=0 := by
  let iso := boxCechCoproductIso S I n
  have hz : AcyclicResolution.pb (sumObj U) iso.hom (q+1) e = 0 := by
    apply coproduct_extPositive_zero
    intro r a
    exact radiusSumExtZero U S I (intersectionRadius I n r) q a
  have hh := congrArg (AcyclicResolution.pb (sumObj U) iso.inv (q+1)) hz
  rw [map_zero,AcyclicResolution.pb_comp,Iso.inv_hom_id] at hh
  simpa [AcyclicResolution.pb,Abelian.Ext.mk₀_id_comp] using hh

abbrev SumProbeHom := compactFreeFunctor.obj (profiniteToCompHaus.obj S) ⟶ (sumObj U)
abbrev SumBoxCochain (n : ℕ) := labels I n → SumProbeHom U S

def radiusSumHomAddEquiv (r : Radius I) :
    SumProbeHom U S ≃+ (compactFreeFunctor.obj (radiusBox S I r) ⟶ (sumObj U)) where
  toEquiv := radiusSumHomEquiv U S I r
  map_add' g h := by
    change compactFreeFunctor.map (radiusProjection S I r) ≫ (g+h) =
      compactFreeFunctor.map (radiusProjection S I r) ≫ g +
      compactFreeFunctor.map (radiusProjection S I r) ≫ h
    rw [Preadditive.comp_add]

def boxSum (n : ℕ) (f : boxCechTerm S I n ⟶ (sumObj U)) : SumBoxCochain U S I n :=
  fun r => (radiusSumHomAddEquiv U S I (intersectionRadius I n r)).symm
    (boxCechLeg S I n r ≫ f)

def boxSumLift (n : ℕ) (c : SumBoxCochain U S I n) :
    boxCechTerm S I n ⟶ (sumObj U) :=
  (boxCechCofanIsColimit S I n).desc (Cofan.mk _
    (fun r => radiusSumHomAddEquiv U S I (intersectionRadius I n r) (c r)))

theorem boxSumLift_leg (n : ℕ) (c : SumBoxCochain U S I n) (r : labels I n) :
    boxCechLeg S I n r ≫ boxSumLift U S I n c =
      radiusSumHomAddEquiv U S I (intersectionRadius I n r) (c r) :=
  (boxCechCofanIsColimit S I n).fac _ ⟨r⟩

theorem boxSum_lift (n : ℕ) (c : SumBoxCochain U S I n) :
    boxSum U S I n (boxSumLift U S I n c) = c := by
  funext r
  unfold boxSum
  rw [boxSumLift_leg,AddEquiv.symm_apply_apply]

theorem boxSum_injective (n : ℕ) : Function.Injective (boxSum U S I n) := by
  intro f g h
  apply (boxCechCofanIsColimit S I n).hom_ext
  rintro ⟨r⟩
  exact (radiusSumHomAddEquiv U S I (intersectionRadius I n r)).symm.injective (congrFun h r)

def sumD (n : ℕ) (c : SumBoxCochain U S I n) : SumBoxCochain U S I (n+1) :=
  fun r => ∑ k : Fin (n+2), (-1 : ℤ)^(k : ℕ) • c (k.removeNth r)

theorem boxSum_face (n : ℕ) (k : Fin (n+2))
    (f : boxCechTerm S I n ⟶ (sumObj U)) (r : labels I (n+1)) :
    boxSum U S I (n+1) (moduleSheafification.map (boxCechPshFace S I n k) ≫ f) r =
      boxSum U S I n f (k.removeNth r) := by
  unfold boxSum
  apply (radiusSumHomAddEquiv U S I (intersectionRadius I (n+1) r)).injective
  rw [AddEquiv.apply_symm_apply,← Category.assoc,boxCechLeg_face,Category.assoc]
  let e := radiusSumHomAddEquiv U S I (intersectionRadius I n (k.removeNth r))
  let g := boxCechLeg S I n (k.removeNth r) ≫ f
  have h := radiusSumHomEquiv_natural U S I (homOfLE (intersection_face_le I n k r)) (e.symm g)
  change compactFreeFunctor.map (radiusInclusion S I (homOfLE (intersection_face_le I n k r))) ≫
    e (e.symm g) = _
    at h
  rw [AddEquiv.apply_symm_apply] at h
  exact h

theorem boxSum_add (n : ℕ) (f g : boxCechTerm S I n ⟶ (sumObj U)) :
    boxSum U S I n (f+g) = boxSum U S I n f + boxSum U S I n g := by
  funext r
  exact (by unfold boxSum; rw [Preadditive.comp_add,map_add]; rfl)

def boxSumAddHom (n : ℕ) :
    (boxCechTerm S I n ⟶ (sumObj U)) →+ SumBoxCochain U S I n where
  toFun := boxSum U S I n
  map_zero' := by funext r; unfold boxSum; rw [comp_zero,map_zero]; rfl
  map_add' := boxSum_add U S I n

theorem boxSum_d (n : ℕ) (f : boxCechTerm S I n ⟶ (sumObj U)) :
    boxSum U S I (n+1) (boxCechD S I n ≫ f) =
      sumD U S I n (boxSum U S I n f) := by
  change boxSumAddHom U S I (n+1) (moduleSheafification.map (boxCechPshD S I n) ≫ f) = _
  unfold boxCechPshD
  rw [Functor.map_sum]
  simp only [Functor.map_zsmul,Preadditive.sum_comp,Preadditive.zsmul_comp,map_sum,map_zsmul]
  funext r
  rw [Finset.sum_apply]
  unfold sumD
  apply Finset.sum_congr rfl
  intro k hk
  rw [Pi.smul_apply]
  exact congrArg (fun x : SumProbeHom U S => (-1 : ℤ)^(k : ℕ) • x)
    (boxSum_face U S I n k f r)


def sumH (n : ℕ) (c : SumBoxCochain U S I (n+1)) : SumBoxCochain U S I n :=
  fun r => c (Fin.cons (zeroRadius I) r)

theorem sum_contraction (n : ℕ) (c : SumBoxCochain U S I (n+1)) :
    sumD U S I n (sumH U S I n c) +
      sumH U S I (n+1) (sumD U S I (n+1) c) = c := by
  funext r
  exact fullTuple_contraction (zeroRadius I) n c r

theorem boxCech_sumHomExact :
    AcyclicResolution.HomExact (boxCechResolution S I) (sumObj U) := by
  intro n f hf
  change boxCechD S I (n+1) ≫ f = 0 at hf
  have hc : sumD U S I (n+1) (boxSum U S I (n+1) f) = 0 := by
    rw [← boxSum_d,hf]
    exact (boxSumAddHom U S I (n+2)).map_zero
  refine ⟨boxSumLift U S I n (sumH U S I n (boxSum U S I (n+1) f)),?_⟩
  apply boxSum_injective U S I (n+1)
  change boxSum U S I (n+1) (boxCechD S I n ≫ boxSumLift U S I n
    (sumH U S I n (boxSum U S I (n+1) f))) = _
  rw [boxSum_d,boxSum_lift]
  have h := sum_contraction U S I n (boxSum U S I (n+1) f)
  rw [hc] at h
  have hz : sumH U S I (n+1) (0 : SumBoxCochain U S I (n+2)) = 0 := rfl
  rw [hz,add_zero] at h
  exact h

/-- Actual free relative real product, arbitrary I and profinite S:
all positive Ext against the discrete integers vanish. -/
theorem freeProbeReal_sumExtPositive_zero (q : ℕ)
    (e : Abelian.Ext (freeProbeRealCocone S I).pt (sumObj U) (q+1)) : e=0 :=
  AcyclicResolution.target_extZero (boxCechResolution S I) (sumObj U)
    (boxSumCechTerm_extZero U S I) (boxCech_sumHomExact U S I) q e


#print axioms freeProbeReal_sumExtPositive_zero
end CM
