import CMDGCondensedCM4P3CMSolidKernelSupportReduction

noncomputable section
set_option backward.isDefEq.respectTransparency false
set_option maxHeartbeats 1500000
open CategoryTheory Limits
open CMDG.CondensedCM5R0
open CMDG.CondensedCM5R0.CompactCover
open CMDG.CondensedCM5R0.RealProductProjection
open CMDG.CondensedCM5R0.RealProductCondensedColimit
open CMDG.CondensedCM5R0.AcyclicResolution
universe u
namespace CM
attribute [local instance] Classical.decEq
private noncomputable instance : HasExt.{u+2} CM.Ambient.{u} := HasExt.standard _
variable {J L : Type (u+1)} (U : J → Profinite.{u}) (V : L → Profinite.{u})

theorem resolution_tower_extZero_bounded (R : Resolution.{u}) (A : CM.Ambient.{u})
    (hh : HomExact R A) (q : ℕ)
    (ht : ∀ n k, k ≤ q → ∀ e : Abelian.Ext (R.term n) A (k+1), e=0) :
    ∀ n (e : Abelian.Ext (tower R n) A (q+1)), e=0 := by
  induction q with
  | zero =>
    intro n e
    exact shortExact_extOne_right_zero_of_hom_extensions _
      (seq_shortExact R n) A (ht n 0 (by omega)) (syzygy_hom_extends R A hh n) e
  | succ q ih =>
    intro n e
    exact shortExact_extSucc_right_zero _ (seq_shortExact R n) A q
      (ih (fun n k hk => ht n k (by omega)) (n+1))
      (ht n (q+1) (by omega)) e

variable (S : Profinite.{u}) (I : Type u)
theorem radiusSumHomEquiv_inv_formula (r : Radius I)
    (g : compactFreeFunctor.obj (radiusBox S I r) ⟶ sumObj U) :
    (radiusSumHomEquiv U S I r).symm g =
      compactFreeFunctor.map (radiusZero S I r) ≫ g := rfl

/-- The existing sum-valued contraction has a natural representative on
any subobject: each primitive component uses the zero-radius section. -/
theorem boxCech_subobjectHomExact {A : CM.Ambient.{u}}
    (j : A ⟶ sumObj U) [Mono j] :
    HomExact (boxCechResolution S I) A := by
  intro n f hf
  change boxCechTerm S I (n+1) ⟶ A at f
  change boxCechD S I (n+1) ≫ f = 0 at hf
  have hz : boxCechD S I (n+1) ≫ (f ≫ j) = 0 := by
    rw [← Category.assoc,hf,zero_comp]
  let c := sumH U S I n (boxSum U S I (n+1) (f ≫ j))
  have hd : boxCechD S I n ≫ boxSumLift U S I n c = f ≫ j := by
    apply boxSum_injective U S I (n+1)
    rw [boxSum_d,boxSum_lift]
    have hc : sumD U S I (n+1) (boxSum U S I (n+1) (f ≫ j)) = 0 := by
      rw [← boxSum_d,hz]
      exact (boxSumAddHom U S I (n+2)).map_zero
    have h := sum_contraction U S I n (boxSum U S I (n+1) (f ≫ j))
    rw [hc] at h
    have hzero : sumH U S I (n+1) (0 : SumBoxCochain U S I (n+2)) = 0 := rfl
    rw [hzero,add_zero] at h
    exact h
  let g : boxCechTerm S I n ⟶ A :=
    (boxCechCofanIsColimit S I n).desc (Cofan.mk _ (fun r =>
      compactFreeFunctor.map (radiusProjection S I (intersectionRadius I n r)) ≫
      compactFreeFunctor.map (radiusZero S I (intersectionRadius I (n+1)
        (Fin.cons (zeroRadius I) r))) ≫
      boxCechLeg S I (n+1) (Fin.cons (zeroRadius I) r) ≫ f))
  have hg : g ≫ j = boxSumLift U S I n c := by
    apply (boxCechCofanIsColimit S I n).hom_ext
    rintro ⟨r⟩
    change boxCechLeg S I n r ≫ (g ≫ j) = boxCechLeg S I n r ≫ boxSumLift U S I n c
    rw [← Category.assoc,boxSumLift_leg]
    have hleg := (boxCechCofanIsColimit S I n).fac (Cofan.mk A (fun r =>
      compactFreeFunctor.map (radiusProjection S I (intersectionRadius I n r)) ≫
      compactFreeFunctor.map (radiusZero S I (intersectionRadius I (n+1)
        (Fin.cons (zeroRadius I) r))) ≫
      boxCechLeg S I (n+1) (Fin.cons (zeroRadius I) r) ≫ f)) ⟨r⟩
    change boxCechLeg S I n r ≫ g = _ at hleg
    rw [hleg]
    change (_ ≫ _ ≫ _ ≫ f) ≫ j = _ ≫ _ ≫ _ ≫ f ≫ j
    simp only [Category.assoc]
  refine ⟨g,?_⟩
  apply (cancel_mono j).1
  change (boxCechD S I n ≫ g) ≫ j = f ≫ j
  rw [Category.assoc,hg,hd]


/-- Compact-box conditions need be checked only at compatible finite
rectangles, and only through the degree being transported. -/
def RectCompactBoxAcyclic (f : sumObj U ⟶ sumObj V) (q : ℕ) : Prop :=
  ∀ (S : Profinite.{u}) (I : Type u) (r : Radius I)
    (s : Finset (Discrete J)) (t : Finset (Discrete L)),
    (rectInc U s ≫ f) ≫ sumTrunc V t = rectInc U s ≫ f →
    ∀ k, k ≤ q → ∀ e : Abelian.Ext
      (compactFreeFunctor.obj (radiusBox S I r))
      (kernel (rectMap U V f s t)) (k+1), e=0

theorem radiusKernel_extZero_bounded (f : sumObj U ⟶ sumObj V)
    (q : ℕ) (h : RectCompactBoxAcyclic U V f q)
    (r : Radius I) (k : ℕ) (hk : k ≤ q)
    (e : Abelian.Ext (compactFreeFunctor.obj (radiusBox S I r))
      (kernel f) (k+1)) : e=0 := by
  obtain ⟨s,t,hs,b,hb⟩ := compactFree_kernelExtSupport U V f _ (k+1) e
  rw [← hb,h S I r s t hs k hk b,map_zero]

theorem boxCech_kernelTerm_extZero_bounded (f : sumObj U ⟶ sumObj V)
    (q : ℕ) (h : RectCompactBoxAcyclic U V f q)
    (n k : ℕ) (hk : k ≤ q)
    (e : Abelian.Ext (boxCechTerm S I n) (kernel f) (k+1)) : e=0 := by
  let iso := boxCechCoproductIso S I n
  exact ext_zero_of_source_retract iso.inv iso.hom iso.inv_hom_id (k+1)
    (coproduct_extPositive_zero _ (kernel f) k (fun r =>
      radiusKernel_extZero_bounded U V S I f q h (intersectionRadius I n r) k hk)) e

theorem freeProbeReal_kernelExtZero_bounded (f : sumObj U ⟶ sumObj V)
    (q : ℕ) (h : RectCompactBoxAcyclic U V f q)
    (k : ℕ) (hk : k ≤ q)
    (e : Abelian.Ext (freeProbeRealCocone S I).pt (kernel f) (k+1)) : e=0 := by
  exact resolution_tower_extZero_bounded (boxCechResolution S I) (kernel f)
    (boxCech_subobjectHomExact U S I (kernel.ι f)) k
    (fun n l hl => boxCech_kernelTerm_extZero_bounded U V S I f q h n l
      (le_trans hl hk)) 0 e

#print axioms radiusKernel_extZero_bounded
#print axioms freeProbeReal_kernelExtZero_bounded
#print axioms resolution_tower_extZero_bounded
#print axioms boxCech_subobjectHomExact
end CM
