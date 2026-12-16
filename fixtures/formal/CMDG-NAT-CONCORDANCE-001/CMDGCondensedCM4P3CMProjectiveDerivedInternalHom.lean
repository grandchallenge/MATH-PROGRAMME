import CMDGCondensedCM4P3CMProjectiveHomotopyAdjunction

noncomputable section
set_option backward.isDefEq.respectTransparency false
set_option maxHeartbeats 350000
open CategoryTheory CategoryTheory.Functor Limits MonoidalCategory MonoidalClosed HomologicalComplex
open scoped CM
universe u
namespace CM
local instance : HasDerivedCategory.{u+2} Solid.{u} := HasDerivedCategory.standard _
local instance (P : Solid.{u}) : (tensorLeft P).Additive := by
  apply rightExactFunctor_le_additiveFunctor _ _ _
  rw [rightExactFunctor_iff]
  infer_instance
local instance (P : Solid.{u}) : (ihom P).Additive := by
  apply leftExactFunctor_le_additiveFunctor _ _ _
  rw [leftExactFunctor_iff]
  infer_instance

def projectiveDerivedTermTensor (P : Solid.{u}) :
    SolidDerivedMonoidal.{u} ⥤ SolidDerivedMonoidal.{u} :=
  derivedFromProjective ((tensorLeft P).mapHomotopyCategory (.down ℕ))

def projectiveDerivedInternalHom (P : Solid.{u}) :
    SolidDerivedMonoidal.{u} ⥤ SolidDerivedMonoidal.{u} :=
  derivedFromProjective ((ihom P).mapHomotopyCategory (.down ℕ))

def projectiveDerivedTensorHomAdjunction (P : Solid.{u}) [Projective P] :
    projectiveDerivedTermTensor P ⊣ projectiveDerivedInternalHom P :=
  derivedProjectiveAdjunction (additiveHomotopyAdjunction (.down ℕ) (ihom.adjunction P))
    (fun X h n => by
      letI := h n
      exact solidProjectiveTensor_projective P (X.as.X n))

#print axioms projectiveDerivedTensorHomAdjunction
end CM
