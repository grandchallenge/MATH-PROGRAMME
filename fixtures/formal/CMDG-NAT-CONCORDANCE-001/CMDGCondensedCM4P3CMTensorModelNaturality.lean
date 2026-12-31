import CMDGCondensedCM4P3CMProjectiveRefinement

/-! Naturality of the actual tensorator and resolution independence
under common projective refinements. -/
noncomputable section
set_option backward.isDefEq.respectTransparency false
set_option maxHeartbeats 100000
set_option synthInstance.maxHeartbeats 10000
open CategoryTheory Limits MonoidalCategory MonoidalClosed HomologicalComplex HomologicalComplex.mapBifunctor
open CMDG.CondensedCM5R0
open CMDG.CondensedCM5R0.BreenDeligneProbe
universe u
namespace CM
local instance : solidObjects.{u}.IsClosedUnderCokernels := solid_cokernels_unconditional
local instance : MonoidalCategory Solid.{u} := solidMonoidalCategory
local instance : SymmetricCategory Solid.{u} := solidSymmetricCategory
local instance : MonoidalClosed Solid.{u} := solidMonoidalClosed
local instance : solidify.{u}.IsLeftAdjoint := solidifyAdjunction.isLeftAdjoint
local instance : solidify.{u}.Additive :=
  rightExactFunctor_le_additiveFunctor _ _ _ (by rw [rightExactFunctor_iff]; infer_instance)

private theorem closed_monoidalPreadditive (C : Type*) [Category* C] [Abelian C]
    [MonoidalCategory C] [SymmetricCategory C] [MonoidalClosed C] :
    MonoidalPreadditive C := by
  have hL (X : C) : (tensorLeft X).Additive :=
    rightExactFunctor_le_additiveFunctor _ _ _ (by rw [rightExactFunctor_iff]; infer_instance)
  have hR (X : C) : (tensorRight X).Additive :=
    rightExactFunctor_le_additiveFunctor _ _ _ (by rw [rightExactFunctor_iff]; infer_instance)
  exact ⟨fun {X Y Z} => (tensorLeft X).map_zero Y Z,
    fun {X Y Z} => (tensorRight X).map_zero Y Z,
    fun {X Y Z} f g => (tensorLeft X).map_add,
    fun {X Y Z} f g => (tensorRight X).map_add⟩

local instance : MonoidalPreadditive CM.Ambient.{u} := closed_monoidalPreadditive _
local instance : MonoidalPreadditive Solid.{u} := closed_monoidalPreadditive _
local instance (J : Type) : HasCoproductsOfShape J Solid.{u} :=
  solid_hasColimitsOfShape (Discrete J)
local notation "c" => ComplexShape.down ℕ

def reflectedMap {P Q : ChainComplex CM.Ambient.{u} ℕ} (f : P ⟶ Q) :
    reflectedComplex P ⟶ reflectedComplex Q :=
  (solidify.mapHomologicalComplex c).map f

def ambientTensorMap {P Q R S : ChainComplex CM.Ambient.{u} ℕ}
    (f : P ⟶ R) (g : Q ⟶ S) :
    ambientTensorComplex P Q ⟶ ambientTensorComplex R S :=
  mapBifunctorMap f g (curriedTensor CM.Ambient.{u}) c

def solidTensorMap {P Q R S : ChainComplex Solid.{u} ℕ}
    (f : P ⟶ R) (g : Q ⟶ S) :
    solidTensorComplex P Q ⟶ solidTensorComplex R S :=
  mapBifunctorMap f g (curriedTensor Solid.{u}) c

theorem tensorTotalIso_natural {P Q R S : ChainComplex CM.Ambient.{u} ℕ}
    (f : P ⟶ R) (g : Q ⟶ S) :
    solidTensorMap (reflectedMap f) (reflectedMap g) ≫ (tensorTotalIso R S).hom =
    (tensorTotalIso P Q).hom ≫ reflectedMap (ambientTensorMap f g) := by
  apply Hom.ext
  funext n
  apply mapBifunctor.hom_ext (K₁ := reflectedComplex P) (K₂ := reflectedComplex Q) (F := curriedTensor Solid.{u}) («c» := ComplexShape.down ℕ)
  intro i j h
  change ιMapBifunctor (reflectedComplex P) (reflectedComplex Q) (curriedTensor Solid.{u}) c i j n h ≫
    (mapBifunctorMap (reflectedMap f) (reflectedMap g) (curriedTensor Solid.{u}) c).f n ≫
    (tensorTotalDegreeIso R S n).hom =
    ιMapBifunctor (reflectedComplex P) (reflectedComplex Q) (curriedTensor Solid.{u}) c i j n h ≫
      (tensorTotalDegreeIso P Q n).hom ≫ solidify.map ((ambientTensorMap f g).f n)
  rw [ι_mapBifunctorMap_assoc,tensorTotalDegreeIso_ι,
    tensorTotalDegreeIso_ι_assoc,← Functor.map_comp]
  change (solidify.map (f.f i) ▷ solidify.obj (Q.X j)) ≫
      (solidify.obj (R.X i) ◁ solidify.map (g.f j)) ≫
      Functor.LaxMonoidal.μ solidify (R.X i) (S.X j) ≫ _ =
    Functor.LaxMonoidal.μ solidify (P.X i) (Q.X j) ≫
      solidify.map (ιMapBifunctor P Q (curriedTensor CM.Ambient.{u}) c i j n h ≫
        (mapBifunctorMap f g (curriedTensor CM.Ambient.{u}) c).f n)
  rw [Functor.LaxMonoidal.μ_natural_right_assoc, Functor.LaxMonoidal.μ_natural_left_assoc,
    ι_mapBifunctorMap]
  simp only [Functor.map_comp]
  rfl

theorem ambientTensorMap_quasiIso {P Q R S : ChainComplex CM.Ambient.{u} ℕ}
    (f : P ⟶ R) (g : Q ⟶ S) (hf : QuasiIso f) (hg : QuasiIso g)
    (hP : ∀ n, Projective (P.X n)) (hQ : ∀ n, Projective (Q.X n))
    (hR : ∀ n, Projective (R.X n)) (hS : ∀ n, Projective (S.X n)) :
    QuasiIso (ambientTensorMap f g) :=
  tensorMap_quasiIso_of_projective (curriedTensor CM.Ambient.{u}) f g hf hg

theorem reflectedMap_quasiIso_projective {P Q : ChainComplex CM.Ambient.{u} ℕ}
    (f : P ⟶ Q) (hf : QuasiIso f)
    (hP : ∀ n, Projective (P.X n)) (hQ : ∀ n, Projective (Q.X n)) :
    QuasiIso (reflectedMap f) := by
  letI := hP
  letI := hQ
  obtain ⟨e,rfl⟩ := (ChainComplex.quasiIso_iff_of_projective f).1 hf
  exact ((solidify.mapHomotopyEquiv e)).quasiIso_hom

theorem reflectedTensorMap_quasiIso {P Q R S : ChainComplex CM.Ambient.{u} ℕ}
    (f : P ⟶ R) (g : Q ⟶ S) (hf : QuasiIso f) (hg : QuasiIso g)
    (hP : ∀ n, Projective (P.X n)) (hQ : ∀ n, Projective (Q.X n))
    (hR : ∀ n, Projective (R.X n)) (hS : ∀ n, Projective (S.X n)) :
    QuasiIso (solidTensorMap (reflectedMap f) (reflectedMap g)) := by
  letI := reflectedComplex_projective P hP
  letI := reflectedComplex_projective Q hQ
  letI := reflectedComplex_projective R hR
  letI := reflectedComplex_projective S hS
  exact tensorMap_quasiIso_of_projective (curriedTensor Solid.{u}) _ _
    (reflectedMap_quasiIso_projective f hf hP hR)
    (reflectedMap_quasiIso_projective g hg hQ hS)

local instance : EnoughProjectives CM.Ambient.{u} := ambientEnoughProjectives

theorem derivedTensorReplacement_exists (P Q : ChainComplex CM.Ambient.{u} ℕ)
    (hP : ∀ n, Projective (P.X n)) (hQ : ∀ n, Projective (Q.X n)) :
    ∃ (R : ChainComplex CM.Ambient.{u} ℕ) (f : R ⟶ ambientTensorComplex P Q),
      (∀ n, Projective (R.X n)) ∧ Epi f ∧ QuasiIso f ∧
      QuasiIso (derivedTensorReplacementComparison f) := by
  obtain ⟨R,f,he,hf,hR⟩ := exists_epi_quasiIso_projective_nat (ambientTensorComplex P Q)
  letI := he
  exact ⟨R,f,hR,he,hf,derivedTensorReplacementComparison_quasiIso f hf hP hQ hR⟩

theorem derivedTensorReplacementComparison_natural
    {P Q R S U V : ChainComplex CM.Ambient.{u} ℕ}
    (a : P ⟶ R) (b : Q ⟶ S) (t : U ⟶ V)
    (f : U ⟶ ambientTensorComplex P Q) (g : V ⟶ ambientTensorComplex R S)
    (h : t ≫ g = f ≫ ambientTensorMap a b) :
    reflectedMap t ≫ derivedTensorReplacementComparison g =
      derivedTensorReplacementComparison f ≫ solidTensorMap (reflectedMap a) (reflectedMap b) := by
  have hn := tensorTotalIso_natural a b
  apply (cancel_mono (tensorTotalIso R S).hom).1
  unfold derivedTensorReplacementComparison
  simp only [Category.assoc, Iso.inv_hom_id, Category.comp_id, hn]
  change reflectedMap t ≫ reflectedMap g =
    reflectedMap f ≫ (tensorTotalIso P Q).inv ≫ (tensorTotalIso P Q).hom ≫
      reflectedMap (ambientTensorMap a b)
  rw [Iso.inv_hom_id_assoc]
  unfold reflectedMap
  rw [← Functor.map_comp, ← Functor.map_comp, h]

theorem exists_common_reflectedTensor_model
    {A B P P' Q Q' : ChainComplex CM.Ambient.{u} ℕ}
    (f : P ⟶ A) (f' : P' ⟶ A) (g : Q ⟶ B) (g' : Q' ⟶ B)
    [Epi f] [Epi f'] [Epi g] [Epi g']
    (hf : QuasiIso f) (hf' : QuasiIso f') (hg : QuasiIso g) (hg' : QuasiIso g')
    (hP : ∀ n, Projective (P.X n)) (hP' : ∀ n, Projective (P'.X n))
    (hQ : ∀ n, Projective (Q.X n)) (hQ' : ∀ n, Projective (Q'.X n)) :
    ∃ (R S : ChainComplex CM.Ambient.{u} ℕ)
      (a : R ⟶ P) (a' : R ⟶ P') (b : S ⟶ Q) (b' : S ⟶ Q'),
      (∀ n, Projective (R.X n)) ∧ (∀ n, Projective (S.X n)) ∧
      a ≫ f = a' ≫ f' ∧ b ≫ g = b' ≫ g' ∧
      QuasiIso (ambientTensorMap a b) ∧ QuasiIso (ambientTensorMap a' b') ∧
      QuasiIso (solidTensorMap (reflectedMap a) (reflectedMap b)) ∧
      QuasiIso (solidTensorMap (reflectedMap a') (reflectedMap b')) := by
  obtain ⟨R,a,a',hR,_,_,ha,ha',he⟩ := exists_common_projective_refinement f f' hf hf'
  obtain ⟨S,b,b',hS,_,_,hb,hb',he'⟩ := exists_common_projective_refinement g g' hg hg'
  exact ⟨R,S,a,a',b,b',hR,hS,he,he',
    ambientTensorMap_quasiIso a b ha hb hR hS hP hQ,
    ambientTensorMap_quasiIso a' b' ha' hb' hR hS hP' hQ',
    reflectedTensorMap_quasiIso a b ha hb hR hS hP hQ,
    reflectedTensorMap_quasiIso a' b' ha' hb' hR hS hP' hQ'⟩

#print axioms exists_common_reflectedTensor_model
#print axioms derivedTensorReplacementComparison_natural
#print axioms tensorTotalIso_natural
#print axioms reflectedTensorMap_quasiIso
#print axioms derivedTensorReplacement_exists
end CM
