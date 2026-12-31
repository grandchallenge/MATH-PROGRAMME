import CMDGCondensedCM4P3CMHomotopyExtension

noncomputable section
set_option backward.isDefEq.respectTransparency false
set_option maxHeartbeats 500000
set_option synthInstance.maxHeartbeats 100000
open CategoryTheory CategoryTheory.Functor Limits MonoidalCategory MonoidalClosed HomologicalComplex
open scoped CM
universe u
namespace CM
local notation "c" => ComplexShape.down ℕ
local notation "K" => ChainComplex Solid ℕ

def solidInternalHomNullHomotopy (P : ChainComplex Solid.{u} ℕ) {Y Z : ChainComplex Solid.{u} ℕ} {f : Y ⟶ Z} (h : Homotopy f 0) :
    Homotopy ((solidChainInternalHom P).map f) 0 := by
  let F := tensorLeft P
  let G := solidChainInternalHom P
  let adj := solidChainTensorHomAdjunction P
  let X := G.obj Y
  let b := biprod.lift (𝟙 X) (-𝟙 X)
  let i : X ⊞ X ⟶ X.cylinder := homotopyCofiber.inr b
  let r (n : ℕ) : X.cylinder.X n ⟶ (X ⊞ X).X n := homotopyCofiber.sndX b n
  have hr (n : ℕ) : i.f n ≫ r n = 𝟙 _ := homotopyCofiber.inrX_sndX b n
  let a : F.obj (X ⊞ X) ⟶ Z := F.map biprod.fst ≫ adj.counit.app Y ≫ f
  let ha : Homotopy a 0 := Homotopy.trans
    (h.compLeft (F.map biprod.fst ≫ adj.counit.app Y))
    (Homotopy.ofEq (by simp))
  let r' (n : ℕ) : (F.obj X.cylinder).X n ⟶ (F.obj (X ⊞ X)).X n :=
    signedTensorDegreeRetraction P r n
  have hr' (n : ℕ) : (F.map i).f n ≫ r' n = 𝟙 _ :=
    signedTensorDegreeRetraction_fac P i r hr n
  let v := extendNullHomotopic (F.map i) r' hr' ha
  have hv : F.map i ≫ v = a := extendNullHomotopic_fac _ _ _ _
  let w := adj.homEquiv X.cylinder Z v
  have hw : i ≫ w = biprod.fst ≫ G.map f := by
    apply (adj.homEquiv (X ⊞ X) Z).symm.injective
    rw [adj.homEquiv_naturality_left_symm, Equiv.symm_apply_apply, hv]
    rw [adj.homEquiv_counit, Functor.map_comp, Category.assoc]
    have he : F.map (G.map f) ≫ adj.counit.app Z = adj.counit.app Y ≫ f := adj.counit.naturality f
    rw [he]
  have h0 : cylinder.ι₀ X ≫ w = G.map f := by
    change (biprod.inl ≫ i) ≫ w = _
    rw [Category.assoc, hw, biprod.inl_fst_assoc]
  have h1 : cylinder.ι₁ X ≫ w = 0 := by
    change (biprod.inr ≫ i) ≫ w = _
    rw [Category.assoc, hw, biprod.inr_fst_assoc, zero_comp]
  exact (Homotopy.ofEq h0.symm).trans
    (((cylinder.homotopy₀₁ X (fun n => ⟨n+1,rfl⟩)).compRight w).trans
      (Homotopy.ofEq h1))

#print axioms solidInternalHomNullHomotopy
end CM
