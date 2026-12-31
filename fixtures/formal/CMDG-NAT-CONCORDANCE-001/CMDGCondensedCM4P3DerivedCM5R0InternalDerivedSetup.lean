import CMDGCondensedCM4P3DerivedCM5R0ProbeTensorExact
import Mathlib.CategoryTheory.Abelian.GrothendieckCategory.EnoughInjectives
import Mathlib.CategoryTheory.Abelian.RightDerived
import Mathlib.Algebra.Homology.DerivedCategory.Ext.EnoughInjectives

/-! Injective resolutions in the full pinned category, and the
genuine right-derived internal Hom functors. -/
noncomputable section
set_option backward.isDefEq.respectTransparency false
universe u
open CategoryTheory Limits MonoidalCategory MonoidalClosed
namespace CMDG.CondensedCM5R0.BreenDeligneProbe

instance fullCondensedGrothendieck : IsGrothendieckAbelian.{u+1} Ambient.{u} where
  locallySmall := inferInstance
  hasFilteredColimitsOfSize := inferInstance
  ab5OfSize := inferInstance
  hasSeparator := Sheaf.hasSeparator J Mod

instance ihomAdditive (A : Ambient.{u}) : (ihom A).Additive :=
  Functor.additive_of_preserves_binary_products _

abbrev internalDerived (A : Ambient.{u}) (n : ℕ) : Ambient.{u} ⥤ Ambient.{u} :=
  (ihom A).rightDerived n

abbrev internalDerivedComplex (A : Ambient.{u}) :=
  (ihom A).rightDerivedToHomotopyCategory

def internalDerivedPre {A B : Ambient.{u}} (f : A ⟶ B) (n : ℕ) :
    internalDerived B n ⟶ internalDerived A n :=
  (MonoidalClosed.pre f).rightDerived n

def internalDerivedComplexPre {A B : Ambient.{u}} (f : A ⟶ B) :
    internalDerivedComplex B ⟶ internalDerivedComplex A :=
  (MonoidalClosed.pre f).rightDerivedToHomotopyCategory

def internalDerivedZeroIso (A : Ambient.{u}) :
    internalDerived A 0 ≅ ihom A :=
  (ihom A).rightDerivedZeroIsoSelf

#print axioms fullCondensedGrothendieck
#print axioms internalDerivedPre
#print axioms internalDerivedZeroIso
end CMDG.CondensedCM5R0.BreenDeligneProbe
