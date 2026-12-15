import CMDGCondensedCM4P3CMProjectiveDerivedInternalHom

noncomputable section
set_option backward.isDefEq.respectTransparency false
set_option maxHeartbeats 400000
open CategoryTheory Limits MonoidalCategory HomologicalComplex HomologicalComplex.mapBifunctor
open scoped CM
universe u
namespace CM
local notation "c" => ComplexShape.down ℕ
local notation "T" => curriedTensor Solid
local notation "K" => ChainComplex Solid ℕ

def zeroDegreeTensorIn (P : Solid.{u}) (X : K) (n : ℕ) :
    P ⊗ X.X n ⟶ (mapBifunctor ((single Solid.{u} c 0).obj P) X T c).X n :=
  ((singleObjXSelf c 0 P).inv ▷ X.X n) ≫
    ιMapBifunctor _ X T c 0 n n (by simp)

def zeroDegreeTensorOut (P : Solid.{u}) (X : K) (n : ℕ) :
    (mapBifunctor ((single Solid.{u} c 0).obj P) X T c).X n ⟶ P ⊗ X.X n :=
  mapBifunctorDesc (fun i j h =>
    if hi : i=0 then by
      subst i
      change 0+j=n at h
      have hj : j=n := by omega
      subst j
      exact (singleObjXSelf c 0 P).hom ▷ X.X n
    else 0)

theorem zeroDegreeTensorInOut (P : Solid.{u}) (X : K) (n : ℕ) :
    zeroDegreeTensorIn P X n ≫ zeroDegreeTensorOut P X n = 𝟙 _ := by
  unfold zeroDegreeTensorIn zeroDegreeTensorOut
  rw [Category.assoc, ι_mapBifunctorDesc, dif_pos rfl]
  change ((singleObjXSelf c 0 P).inv ▷ X.X n) ≫
    ((singleObjXSelf c 0 P).hom ▷ X.X n) = 𝟙 _
  rw [← comp_whiskerRight, Iso.inv_hom_id, id_whiskerRight]

theorem zeroDegreeTensorOutIn (P : Solid.{u}) (X : K) (n : ℕ) :
    zeroDegreeTensorOut P X n ≫ zeroDegreeTensorIn P X n = 𝟙 _ := by
  apply mapBifunctor.hom_ext
  intro i j h
  unfold zeroDegreeTensorOut
  rw [ι_mapBifunctorDesc_assoc]
  by_cases hi : i=0
  · subst i
    change 0+j=n at h
    have hj : j=n := by omega
    subst j
    rw [dif_pos rfl]
    change ((singleObjXSelf c 0 P).hom ▷ X.X n) ≫ zeroDegreeTensorIn P X n = _
    rw [zeroDegreeTensorIn, ← comp_whiskerRight_assoc,
      Iso.hom_inv_id, id_whiskerRight, Category.id_comp, Category.comp_id]
  · rw [dif_neg hi, zero_comp, Category.comp_id]
    exact (((curriedTensor Solid.{u}).flip.obj (X.X j)).map_isZero (isZero_single_obj_X c 0 P i hi)).eq_of_src _ _

def zeroDegreeTensorIso (P : Solid.{u}) (X : K) (n : ℕ) :
    P ⊗ X.X n ≅ (mapBifunctor ((single Solid.{u} c 0).obj P) X T c).X n :=
  ⟨zeroDegreeTensorIn P X n, zeroDegreeTensorOut P X n,
    zeroDegreeTensorInOut P X n, zeroDegreeTensorOutIn P X n⟩

local instance (P : Solid.{u}) : (tensorLeft P).Additive :=
  rightExactFunctor_le_additiveFunctor _ _ _ (by rw [rightExactFunctor_iff]; infer_instance)

def zeroDegreeChainTensorIso (P : Solid.{u}) (X : K) :
    ((tensorLeft P).mapHomologicalComplex c).obj X ≅
      mapBifunctor ((single Solid.{u} c 0).obj P) X T c :=
  Hom.isoOfComponents (zeroDegreeTensorIso P X) (by
    intro i j hij
    symm
    change (P ◁ X.d i j) ≫ zeroDegreeTensorIn P X j =
      zeroDegreeTensorIn P X i ≫ (mapBifunctor ((single Solid.{u} c 0).obj P) X T c).d i j
    unfold zeroDegreeTensorIn
    simp only [Category.assoc, mapBifunctor.d_eq, Preadditive.comp_add,
      mapBifunctor.ι_D₁, mapBifunctor.ι_D₂]
    have h₁ : mapBifunctor.d₁ ((single Solid.{u} c 0).obj P) X T c 0 i j = 0 := by
      apply mapBifunctor.d₁_eq_zero
      change ¬ ((ComplexShape.down ℕ).next 0 + 1 = 0)
      omega
    rw [h₁, comp_zero, zero_add]
    rw [mapBifunctor.d₂_eq _ _ _ _ _ hij _ (by simp)]
    symm
    change ((singleObjXSelf c 0 P).inv ▷ X.X i) ≫
      (ComplexShape.ε c 0 • ((((single Solid.{u} c 0).obj P).X 0 ◁ X.d i j) ≫
        ιMapBifunctor _ X T c 0 j j (by simp))) = _
    simp only [ComplexShape.ε_zero, one_smul, ← whisker_exchange_assoc])

def zeroDegreeChainTensorNatIso (P : Solid.{u}) :
    (tensorLeft P).mapHomologicalComplex c ≅
      tensorLeft ((single Solid.{u} c 0).obj P) :=
  NatIso.ofComponents (zeroDegreeChainTensorIso P) (by
    intro X Y f
    apply HomologicalComplex.Hom.ext
    funext n
    change (P ◁ f.f n) ≫ zeroDegreeTensorIn P Y n =
      zeroDegreeTensorIn P X n ≫ (mapBifunctorMap (𝟙 ((single Solid.{u} c 0).obj P)) f T c).f n
    unfold zeroDegreeTensorIn
    rw [Category.assoc, ι_mapBifunctorMap]
    simp only [HomologicalComplex.id_f]
    rw [CategoryTheory.Functor.map_id (curriedTensor Solid.{u}), NatTrans.id_app, Category.id_comp]
    change (P ◁ f.f n) ≫ (singleObjXSelf c 0 P).inv ▷ Y.X n ≫ _ =
      (singleObjXSelf c 0 P).inv ▷ X.X n ≫ (((single Solid.{u} c 0).obj P).X 0 ◁ f.f n) ≫ _
    rw [← whisker_exchange_assoc])

#print axioms zeroDegreeChainTensorNatIso
#print axioms zeroDegreeTensorIso
#print axioms zeroDegreeChainTensorIso
end CM
