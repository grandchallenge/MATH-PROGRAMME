import CMDGCondensedCM4P3DerivedCM5R0ProbeRelativeDiscrete
import Mathlib.CategoryTheory.Sites.Monoidal
import Mathlib.Algebra.Category.ModuleCat.Monoidal.Closed
import Mathlib.CategoryTheory.Monoidal.Braided.Reflection

/-! Closed symmetric monoidal structure on the full condensed
coefficient category, by localization of the pointwise tensor. -/
noncomputable section
universe u
open CategoryTheory Limits MonoidalCategory MonoidalClosed
open MonoidalClosed.FunctorCategory
namespace CMDG.CondensedCM5R0.BreenDeligneProbe

instance fullCondensedWMonoidal : (J.{u}.W (A := Mod.{u})).IsMonoidal := by
  infer_instance

instance fullCondensedMonoidal : MonoidalCategory Ambient.{u} :=
  Sheaf.monoidalCategory J Mod

instance fullCondensedSymmetric : SymmetricCategory Ambient.{u} :=
  Sheaf.symmetricCategory J Mod

instance fullCondensedClosed : MonoidalClosed Ambient.{u} :=
  Monoidal.Reflective.monoidalClosed (sheafificationAdjunction J Mod)

#print axioms fullCondensedMonoidal
#print axioms fullCondensedClosed
end CMDG.CondensedCM5R0.BreenDeligneProbe
