import CMDGCondensedCM4P3CMKoszulHexagon
import CMDGCondensedCM4P3CMReflectionDescent

noncomputable section
set_option backward.isDefEq.respectTransparency false
set_option maxHeartbeats 300000
open CategoryTheory Limits MonoidalCategory HomologicalComplex
open scoped CM
namespace CM
section
variable {C : Type*} [Category* C] [Preadditive C] [MonoidalCategory C]
  [SymmetricCategory C] [MonoidalPreadditive C] [HasZeroObject C]
  [HasFiniteCoproducts C]
  [∀ X : C, PreservesFiniteCoproducts ((curriedTensor C).obj X)]
  [∀ X : C, PreservesFiniteCoproducts ((curriedTensor C).flip.obj X)]
local notation "K" => ChainComplex C ℕ

theorem chainKoszul_hexagon_reverse (P Q R : K) :
    (α_ P Q R).inv ≫ tensorChainBraid (P ⊗ Q) R ≫ (α_ R P Q).inv =
      (P ◁ tensorChainBraid Q R) ≫ (α_ P R Q).inv ≫ (tensorChainBraid P R ▷ Q) := by
  have h : (α_ R P Q) ≪≫ tensorChainBraidIso R (P ⊗ Q) ≪≫ (α_ P Q R) =
      whiskerRightIso (tensorChainBraidIso R P) Q ≪≫ (α_ P R Q) ≪≫
        whiskerLeftIso P (tensorChainBraidIso R Q) := by
    apply Iso.ext
    exact chainKoszul_hexagon_forward R P Q
  have hh := congrArg Iso.inv h
  simpa only [Iso.trans_inv, Category.assoc, whiskerLeftIso_inv,
    whiskerRightIso_inv, tensorChainBraidIso] using hh

@[instance_reducible] def chainKoszulSymmetric : SymmetricCategory K where
  braiding := tensorChainBraidIso
  braiding_naturality_right := by
    intro X Y Z f
    exact (tensorChainBraid_natural (𝟙 X) f).symm
  braiding_naturality_left := by
    intro X Y f Z
    exact (tensorChainBraid_natural f (𝟙 Z)).symm
  hexagon_forward := chainKoszul_hexagon_forward
  hexagon_reverse := chainKoszul_hexagon_reverse
  symmetry := tensorChainBraid_involutive

end
#print axioms chainKoszul_hexagon_reverse
#print axioms chainKoszulSymmetric
end CM
