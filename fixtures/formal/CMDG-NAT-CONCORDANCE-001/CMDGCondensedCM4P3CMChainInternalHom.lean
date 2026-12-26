import CMDGCondensedCM4P3CMTensorColimits
import Mathlib.CategoryTheory.Adjunction.AdjointFunctorTheorems
import Mathlib.CategoryTheory.Generator.HomologicalComplex
import Mathlib.CategoryTheory.Abelian.Subobject

noncomputable section
set_option backward.isDefEq.respectTransparency false
set_option maxHeartbeats 400000
open CategoryTheory Limits MonoidalCategory MonoidalClosed HomologicalComplex
open scoped CM
universe u
namespace CM
local notation "c" => ComplexShape.down ℕ
local instance : HasColimits Solid.{u} :=
  ⟨fun J _ => solid_hasColimitsOfShape J⟩

theorem solid_hasSeparator : HasSeparator Solid.{u} := by
  let G := ∐ stoneanFree.{u}
  have hG : IsSeparator G := by
    apply ObjectProperty.IsSeparating.isSeparator_coproduct
    exact stoneanGenerators_strong.isSeparating
  refine ⟨solidify.obj G, (isSeparator_def _).2 ?_⟩
  intro X Y f g h
  apply solidObjects.ι.map_injective
  apply hG.def
  intro k
  let a := (solidifyAdjunction.homEquiv G X).symm k
  have ha : solidifyUnit G ≫ solidObjects.ι.map a = k :=
    (solidifyAdjunction.homEquiv_unit _ _ _).symm.trans
      ((solidifyAdjunction.homEquiv G X).apply_symm_apply k)
  rw [← ha, Category.assoc, Category.assoc, ← solidObjects.ι.map_comp,
    ← solidObjects.ι.map_comp, h a]

local instance : HasSeparator Solid.{u} := solid_hasSeparator

local instance : HasColimits (ChainComplex Solid.{u} ℕ) :=
  ⟨fun _J _ => inferInstance⟩

theorem solidChainTensor_isLeftAdjoint (P : ChainComplex Solid.{u} ℕ) :
    (tensorLeft P).IsLeftAdjoint := by
  letI : PreservesColimits (tensorLeft P) :=
    ⟨fun {J} _ => signedTensor_preservesColimitsOfShape (J := J) P⟩
  exact isLeftAdjoint_of_preservesColimits_of_isSeparating
    (P := ObjectProperty.singleton (separator (ChainComplex Solid.{u} ℕ)))
    (isSeparator_separator _) (tensorLeft P)

def solidChainInternalHom (P : ChainComplex Solid.{u} ℕ) :
    ChainComplex Solid.{u} ℕ ⥤ ChainComplex Solid.{u} ℕ := by
  letI := solidChainTensor_isLeftAdjoint P
  exact (tensorLeft P).rightAdjoint

def solidChainTensorHomAdjunction (P : ChainComplex Solid.{u} ℕ) :
    tensorLeft P ⊣ solidChainInternalHom P := by
  letI := solidChainTensor_isLeftAdjoint P
  exact Adjunction.ofIsLeftAdjoint _

#print axioms solid_hasSeparator
#print axioms solidChainTensorHomAdjunction
end CM
