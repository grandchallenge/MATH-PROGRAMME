import CMDGCondensedCM4P3CMTensorAcyclic

noncomputable section
set_option backward.isDefEq.respectTransparency false
set_option maxHeartbeats 200000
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










/-! The total tensor with a termwise flat complex preserves short exact
sequences of complexes. Each degree is the finite diagonal coproduct. -/

def tensorDiagonalCoproductIso (P Q : ChainComplex CM.Ambient.{u} ℕ) (n : ℕ) :
    (∐ fun i : Fin (n+1) => P.X i.val ⊗ Q.X (n-i.val)) ≅
      (mapBifunctor P Q (curriedTensor CM.Ambient.{u}) c).X n where
  hom := Sigma.desc (fun i => ιMapBifunctor P Q (curriedTensor CM.Ambient.{u}) c i.val (n-i.val) n
    (by change i.val+(n-i.val)=n; omega))
  inv := ∑ i : Fin (n+1), tensorDiagonalπ P Q i.val (n-i.val) n (by omega) ≫
    Sigma.ι (fun k : Fin (n+1) => P.X k.val ⊗ Q.X (n-k.val)) i
  hom_inv_id := by
    classical
    apply Sigma.hom_ext
    intro i
    rw [Sigma.ι_desc_assoc, Preadditive.comp_sum, Category.comp_id, Finset.sum_eq_single i]
    · rw [tensorDiagonalι_π_same_assoc]
    · intro k hk hki
      rw [tensorDiagonalι_π_ne_assoc P Q i.val (n-i.val) k.val (n-k.val) n (by omega) (by omega)]
      · exact zero_comp
      · intro h
        exact hki (Fin.ext h.symm)
    · simp
  inv_hom_id := by
    classical
    rw [Preadditive.sum_comp]
    simpa only [Category.assoc,Sigma.ι_desc] using tensorDiagonal_decompose P Q n

theorem tensorDiagonalCoproductIso_natural (P : ChainComplex CM.Ambient.{u} ℕ)
    {Q R : ChainComplex CM.Ambient.{u} ℕ} (f : Q ⟶ R) (n : ℕ) :
    Limits.Sigma.map (fun i : Fin (n+1) => P.X i.val ◁ f.f (n-i.val)) ≫
      (tensorDiagonalCoproductIso P R n).hom =
    (tensorDiagonalCoproductIso P Q n).hom ≫
      (mapBifunctorMap (𝟙 P) f (curriedTensor CM.Ambient.{u}) c).f n := by
  apply Sigma.hom_ext
  intro i
  change _ ≫ _ ≫ Sigma.desc _ = _ ≫ Sigma.desc _ ≫ _
  rw [Sigma.ι_map_assoc, Sigma.ι_desc, Sigma.ι_desc_assoc, ι_mapBifunctorMap]
  simp

def ambientTensorLeftComplex (P : ChainComplex CM.Ambient.{u} ℕ) :
    ChainComplex CM.Ambient.{u} ℕ ⥤ ChainComplex CM.Ambient.{u} ℕ :=
  (((curriedTensor CM.Ambient.{u}).map₂HomologicalComplex c c c).obj P)

instance ambientTensorLeftComplex_zero (P : ChainComplex CM.Ambient.{u} ℕ) :
    (ambientTensorLeftComplex P).PreservesZeroMorphisms where
  map_zero Q R := by
    apply Hom.ext
    funext n
    apply mapBifunctor.hom_ext (K₁ := P) (K₂ := Q) (F := curriedTensor CM.Ambient.{u}) («c» := c)
    intro i j h
    change _ ≫ (mapBifunctorMap (𝟙 P) (0 : Q ⟶ R) (curriedTensor CM.Ambient.{u}) c).f n = _ ≫ 0
    rw [ι_mapBifunctorMap]
    simp

theorem ambientTensorLeftComplex_shortExact (P : ChainComplex CM.Ambient.{u} ℕ)
    (hP : ∀ i, PreservesFiniteLimits (tensorLeft (P.X i)))
    (S : ShortComplex (ChainComplex CM.Ambient.{u} ℕ)) (hS : S.ShortExact) :
    (S.map (ambientTensorLeftComplex P)).ShortExact := by
  apply HomologicalComplex.shortExact_of_degreewise_shortExact
  intro n
  let V (K : ChainComplex CM.Ambient.{u} ℕ) : Discrete (Fin (n+1)) ⥤ CM.Ambient.{u} :=
    Discrete.functor (fun i => P.X i.val ⊗ K.X (n-i.val))
  let f : V S.X₁ ⟶ V S.X₂ := Discrete.natTrans (fun i => P.X i.as.val ◁ S.f.f (n-i.as.val))
  let g : V S.X₂ ⟶ V S.X₃ := Discrete.natTrans (fun i => P.X i.as.val ◁ S.g.f (n-i.as.val))
  have hz : f ≫ g = 0 := by
    apply NatTrans.ext
    funext i
    change (tensorLeft (P.X i.as.val)).map (S.f.f (n-i.as.val)) ≫
      (tensorLeft (P.X i.as.val)).map (S.g.f (n-i.as.val)) = 0
    rw [← Functor.map_comp]
    have h := congrArg (fun t => Hom.f t (n-i.as.val)) S.zero
    change S.f.f (n-i.as.val) ≫ S.g.f (n-i.as.val) = 0 at h
    rw [h,Functor.map_zero]
  let D := ShortComplex.mk f g hz
  have hd : D.ShortExact := by
    apply CategoryExactness.shortExact_of_pointwise
    intro i
    letI := hP i.as.val
    exact ((HomologicalComplex.shortExact_iff_degreewise_shortExact S).1 hS
      (n-i.as.val)).map_of_exact (tensorLeft (P.X i.as.val))
  let G : (Discrete (Fin (n+1)) ⥤ CM.Ambient.{u}) ⥤ CM.Ambient.{u} := colim
  letI : HasFiniteBiproducts CM.Ambient.{u} := Abelian.hasFiniteBiproducts
  letI : HasExactColimitsOfShape (Discrete (Fin (n+1))) CM.Ambient.{u} :=
    hasExactColimitsOfShape_discrete_finite _ _
  let D' : ShortComplex CM.Ambient.{u} := D.map G
  have hcol : D'.ShortExact := hd.map_of_exact G
  let S' : ShortComplex CM.Ambient.{u} := (S.map (ambientTensorLeftComplex P)).map (eval CM.Ambient.{u} c n)
  change S'.ShortExact
  apply ShortComplex.shortExact_of_iso ?_ hcol
  exact ShortComplex.isoMk (S₁ := D') (S₂ := S') (tensorDiagonalCoproductIso P S.X₁ n)
    (tensorDiagonalCoproductIso P S.X₂ n) (tensorDiagonalCoproductIso P S.X₃ n)
    (tensorDiagonalCoproductIso_natural P S.f n).symm
    (tensorDiagonalCoproductIso_natural P S.g n).symm

#print axioms ambientTensorLeftComplex_shortExact
end CM
