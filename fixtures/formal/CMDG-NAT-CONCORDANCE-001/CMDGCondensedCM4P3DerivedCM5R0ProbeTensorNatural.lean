import CMDGCondensedCM4P3DerivedCM5R0ProbeTensor
import CMDGCondensedCM4P3DerivedCM5R0ProbeRelativeSolid

noncomputable section
set_option backward.isDefEq.respectTransparency false
universe u
open CategoryTheory Limits MonoidalCategory Opposite
namespace CMDG.CondensedCM5R0.BreenDeligneProbe
open RealProductProjection

def indexedTensorNatIso (P : SetPsh.{u}) :
    indexedFunctor P ≅ tensorLeft (freeOn.obj P) :=
  NatIso.ofComponents (indexedTensorIso P) (fun f => indexedTensorIso_natural P f)

def relativeTensorNatIso (P : SetPsh.{u}) :
    relativeOnSheaf P ≅ tensorLeft (FFree.obj P) :=
  Functor.isoWhiskerLeft (sheafToPresheaf J Mod)
    (Functor.isoWhiskerRight (indexedTensorNatIso P) moduleSheafification) ≪≫
  Functor.isoWhiskerLeft (sheafToPresheaf J Mod)
    (Functor.Monoidal.commTensorLeft moduleSheafification (freeOn.obj P)).symm ≪≫
  Functor.isoWhiskerRight (sheafificationNatIso J Mod).symm (tensorLeft (FFree.obj P)) ≪≫
  Functor.leftUnitor _

theorem freeProbeTensor_extPositive_zero (P T S : Profinite.{u}) (q : ℕ)
    (e : Abelian.Ext ((Condensed.profiniteFree Coeff).obj P ⊗ underivedObject T)
        (underivedObject S) (q+1)) : e=0 := by
  let i := relativeTensorIso (probeSet P) (underivedObject T)
  have hz := relativeSolid_genuineTarget_extPositive_zero P T S q
    ((Abelian.Ext.mk₀ i.hom).comp e (zero_add (q+1)))
  have h := congrArg (fun x => (Abelian.Ext.mk₀ i.inv).comp x (zero_add (q+1))) hz
  rw [Abelian.Ext.mk₀_comp_mk₀_assoc,Iso.inv_hom_id,Abelian.Ext.mk₀_id_comp,Abelian.Ext.comp_zero] at h
  exact h

#print axioms relativeTensorNatIso
#print axioms freeProbeTensor_extPositive_zero
end CMDG.CondensedCM5R0.BreenDeligneProbe
