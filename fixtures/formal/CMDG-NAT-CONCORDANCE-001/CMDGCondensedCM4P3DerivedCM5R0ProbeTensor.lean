import CMDGCondensedCM4P3DerivedCM5R0CondensedMonoidal

/-! The free generator tensor comparison before and after sheafification. -/
noncomputable section
set_option backward.isDefEq.respectTransparency false
universe u
open CategoryTheory Limits MonoidalCategory Opposite
open scoped TensorProduct DirectSum
namespace CMDG.CondensedCM5R0.BreenDeligneProbe
open RealProductProjection

def moduleIndexTensorIso (K : Type (u+1)) (M : Mod.{u}) :
    (∐ fun _ : K => M) ≅ (Free.obj K ⊗ M) := by
  classical
  exact ModuleCat.coprodIsoDirectSum.{u+1,u+1,0} (fun _ : K => M) ≪≫
    ((finsuppLEquivDirectSum Coeff M K).symm.trans
      (TensorProduct.finsuppScalarLeft Coeff M K).symm).toModuleIso

theorem moduleIndexTensorIso_generator (K : Type (u+1)) (M : Mod.{u}) (k : K) (a : M) :
    (moduleIndexTensorIso K M).hom (Sigma.ι (fun _ : K => M) k a) =
      ModuleCat.freeMk k ⊗ₜ[Coeff] a := by
  classical
  change ((TensorProduct.finsuppScalarLeft Coeff M K).symm
    ((finsuppLEquivDirectSum Coeff M K).symm
      ((ModuleCat.coprodIsoDirectSum.{u+1,u+1,0} (fun _ : K => M)).hom
        (Sigma.ι (fun _ : K => M) k a)))) = _
  rw [← ConcreteCategory.comp_apply,ModuleCat.ι_coprodIsoDirectSum_hom]
  change (TensorProduct.finsuppScalarLeft Coeff M K).symm
    ((finsuppLEquivDirectSum Coeff M K).symm (DirectSum.lof Coeff K (fun _ => M) k a)) = _
  rw [finsuppLEquivDirectSum_symm_lof,TensorProduct.finsuppScalarLeft_symm_apply_single]
  rfl

def indexedTensorIso (P : SetPsh.{u}) (A : Psh.{u}) :
    indexedSum P A ≅ (freeOn.obj P ⊗ A) :=
  NatIso.ofComponents (fun T => moduleIndexTensorIso (P.obj T) (A.obj T)) (by
    intro T U f
    apply Sigma.hom_ext
    intro k
    apply ConcreteCategory.hom_ext
    intro a
    change (moduleIndexTensorIso (P.obj U) (A.obj U)).hom
      ((indexedSum P A).map f (Sigma.ι (fun _ : P.obj T => A.obj T) k a)) =
      (Free.map (P.map f) ⊗ₘ A.map f)
        ((moduleIndexTensorIso (P.obj T) (A.obj T)).hom (Sigma.ι (fun _ : P.obj T => A.obj T) k a))
    rw [indexed_restrict_generator,moduleIndexTensorIso_generator,moduleIndexTensorIso_generator,
      ModuleCat.MonoidalCategory.tensorHom_tmul,ModuleCat.free_map_apply])

theorem indexedTensorIso_natural (P : SetPsh.{u}) {A B : Psh.{u}} (f : A ⟶ B) :
    (indexedFunctor P).map f ≫ (indexedTensorIso P B).hom =
      (indexedTensorIso P A).hom ≫ (freeOn.obj P ◁ f) := by
  apply NatTrans.ext
  funext T
  apply Sigma.hom_ext
  intro k
  apply ConcreteCategory.hom_ext
  intro a
  change (moduleIndexTensorIso (P.obj T) (B.obj T)).hom
    (((indexedFunctor P).map f).app T (Sigma.ι (fun _ : P.obj T => A.obj T) k a)) =
    (𝟙 (Free.obj (P.obj T)) ⊗ₘ f.app T)
      ((moduleIndexTensorIso (P.obj T) (A.obj T)).hom (Sigma.ι (fun _ : P.obj T => A.obj T) k a))
  rw [indexed_map_generator,moduleIndexTensorIso_generator,moduleIndexTensorIso_generator,
    ModuleCat.MonoidalCategory.tensorHom_tmul]
  rfl

def relativeTensorIso (P : SetPsh.{u}) (A : Ambient.{u}) :
    (relativeOnSheaf P).obj A ≅ (FFree.obj P ⊗ A) :=
  moduleSheafification.mapIso (indexedTensorIso P A.obj) ≪≫
    (Functor.Monoidal.μIso moduleSheafification (freeOn.obj P) A.obj).symm ≪≫
    (Iso.refl _ ⊗ᵢ (sheafificationIso A).symm)

#print axioms relativeTensorIso
#print axioms indexedTensorIso_natural
end CMDG.CondensedCM5R0.BreenDeligneProbe
