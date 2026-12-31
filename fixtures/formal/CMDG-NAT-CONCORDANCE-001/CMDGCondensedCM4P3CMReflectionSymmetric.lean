import CMDGCondensedCM4P3CMDerivedSymmetric

noncomputable section
set_option backward.isDefEq.respectTransparency false
set_option maxHeartbeats 400000
open CategoryTheory Limits MonoidalCategory
open scoped CM
universe u
namespace CM

section
variable {A B D : Type*} [Category* A] [Category* B] [Category* D]
  [MonoidalCategory A] [MonoidalCategory B] [MonoidalCategory D]
  [BraidedCategory A] [BraidedCategory B] [BraidedCategory D]

theorem braided_of_essSurj_comp (L : A ⥤ B) [L.Braided] [L.EssSurj]
    (F : B ⥤ D) [F.Monoidal]
    (hb : ∀ P Q : A, Functor.LaxMonoidal.μ (L ⋙ F) P Q ≫ (L ⋙ F).map (β_ P Q).hom =
      (β_ ((L ⋙ F).obj P) ((L ⋙ F).obj Q)).hom ≫ Functor.LaxMonoidal.μ (L ⋙ F) Q P)
    (X Y : B) :
    Functor.LaxMonoidal.μ F X Y ≫ F.map (β_ X Y).hom =
      (β_ (F.obj X) (F.obj Y)).hom ≫ Functor.LaxMonoidal.μ F Y X := by
  have h (P Q : A) :
      Functor.LaxMonoidal.μ F (L.obj P) (L.obj Q) ≫ F.map (β_ (L.obj P) (L.obj Q)).hom =
        (β_ (F.obj (L.obj P)) (F.obj (L.obj Q))).hom ≫
          Functor.LaxMonoidal.μ F (L.obj Q) (L.obj P) := by
    have hh := hb P Q
    change (Functor.LaxMonoidal.μ F (L.obj P) (L.obj Q) ≫
      F.map (Functor.LaxMonoidal.μ L P Q)) ≫ F.map (L.map (β_ P Q).hom) =
      (β_ (F.obj (L.obj P)) (F.obj (L.obj Q))).hom ≫ Functor.LaxMonoidal.μ F (L.obj Q) (L.obj P) ≫
        F.map (Functor.LaxMonoidal.μ L Q P) at hh
    simp only [Category.assoc, ← F.map_comp] at hh
    rw [Functor.LaxBraided.braided (F := L), F.map_comp] at hh
    exact (cancel_mono (F.map (Functor.LaxMonoidal.μ L Q P))).1 (by
      simpa only [Category.assoc] using hh)
  let e := L.objObjPreimageIso X
  let d := L.objObjPreimageIso Y
  apply (cancel_epi (F.map e.hom ⊗ₘ F.map d.hom)).1
  rw [Functor.LaxMonoidal.μ_natural_assoc, ← F.map_comp,
    BraidedCategory.braiding_naturality, F.map_comp, ← Category.assoc,
    h, Category.assoc, BraidedCategory.braiding_naturality_assoc,
    Functor.LaxMonoidal.μ_natural]

end

variable [HasDerivedCategory CM.Ambient.{u}] [HasDerivedCategory Solid.{u}]

scoped instance derivedSolidificationBraided : derivedSolidification.{u}.Braided where
  braided X Y := by
    let L := ambientDerivedLocalization.{u}
    let F := derivedSolidification.{u}
    let G := modelReflection.{u} ⋙ solidDerivedLocalization.{u}
    let W := modelChainWeakEquivalence probeModel.{u}
    letI : L.EssSurj := Localization.essSurj L W
    letI : (derivedSolidification_fac.{u}).hom.IsMonoidal :=
      Localization.Monoidal.lifting_isMonoidal L W F G
    letI : (derivedSolidification_fac.{u}).inv.IsMonoidal := inferInstanceAs (NatTrans.IsMonoidal (derivedSolidification_fac.{u}).inv)
    letI : (derivedSolidification_fac.{u}.symm.hom).IsMonoidal :=
      inferInstanceAs (NatTrans.IsMonoidal (derivedSolidification_fac.{u}).inv)
    let H : (ambientDerivedLocalization.{u} ⋙ derivedSolidification.{u}).LaxBraided :=
      Functor.LaxBraided.ofNatIso derivedSolidification_fac.symm
    apply braided_of_essSurj_comp L F _ X Y
    intro P Q
    exact H.braided P Q

#print axioms derivedSolidificationBraided
end CM
