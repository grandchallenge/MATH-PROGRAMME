import CMDGCondensedCM4P3CMSolidDerivedExt
import Mathlib.Algebra.Homology.DerivedCategory.TStructure
import Mathlib.CategoryTheory.HomCongr

/-! Actual derived morphisms of shifted heart objects, in all integer degrees,
and cohomology comparison for arbitrary complexes. -/
noncomputable section
set_option backward.isDefEq.respectTransparency false
set_option maxHeartbeats 200000
open CategoryTheory Limits Abelian DerivedCategory
universe u v w t u' v' w' t'
namespace CM
section Abstract
variable {C : Type u} [Category.{v} C] [Abelian C] [HasDerivedCategory.{t} C]
  {D : Type u'} [Category.{v'} D] [Abelian D] [HasDerivedCategory.{t'} D]
  (F : C ⥤ D) [F.Additive] [PreservesFiniteLimits F] [PreservesFiniteColimits F]
  [HasExt.{w} C] [HasExt.{w'} D]

theorem derived_heart_shift_map_bijective
    (h : ∀ X Y : C, ∀ n, Function.Bijective (F.mapExtAddHom X Y n))
    (X Y : C) (k : ℤ) :
    Function.Bijective (F.mapDerivedCategory.map :
      ((singleFunctor C 0).obj X ⟶ ((singleFunctor C 0).obj Y)⟦k⟧) → _) := by
  by_cases hk : 0 ≤ k
  · obtain ⟨n,rfl⟩ := Int.eq_ofNat_of_zero_le hk
    let G := F.mapDerivedCategory
    let a := (F.mapDerivedCategorySingleFunctor 0).app X
    let b := (G.commShiftIso (n : ℤ)).app ((singleFunctor C 0).obj Y) ≪≫
      (shiftFunctor (DerivedCategory D) (n : ℤ)).mapIso ((F.mapDerivedCategorySingleFunctor 0).app Y)
    let e := a.homCongr b
    have hcomp : (fun x : Ext X Y n => (Ext.homEquiv (C := D)) (F.mapExtAddHom X Y n x)) =
        e ∘ G.map ∘ (Ext.homEquiv (C := C)) := by
      funext x
      change (x.mapExactFunctor F).hom = _
      rw [Ext.mapExactFunctor_hom]
      simp [e,a,b,G,ShiftedHom.map,Category.assoc]
    have hb := (Ext.homEquiv (C := D)).bijective.comp (h X Y n)
    rw [show (Ext.homEquiv (C := D)) ∘ F.mapExtAddHom X Y n = _ from hcomp] at hb
    exact (Function.Bijective.of_comp_iff' e.bijective G.map).mp
      ((Function.Bijective.of_comp_iff (e ∘ G.map) (Ext.homEquiv (C := C)).bijective).mp hb)
  · have hneg : 0 < -k := by omega
    letI : (((singleFunctor C 0).obj Y)⟦k⟧).IsGE (-k) :=
      DerivedCategory.TStructure.t.isGE_shift _ 0 k (-k) (by omega)
    have hz (f : (singleFunctor C 0).obj X ⟶ ((singleFunctor C 0).obj Y)⟦k⟧) : f = 0 :=
      DerivedCategory.TStructure.t.zero f 0 (-k) hneg
    let G := F.mapDerivedCategory
    let a := (F.mapDerivedCategorySingleFunctor 0).app X
    let b := (G.commShiftIso k).app ((singleFunctor C 0).obj Y) ≪≫
      (shiftFunctor (DerivedCategory D) k).mapIso ((F.mapDerivedCategorySingleFunctor 0).app Y)
    letI : (((singleFunctor D 0).obj (F.obj Y))⟦k⟧).IsGE (-k) :=
      DerivedCategory.TStructure.t.isGE_shift _ 0 k (-k) (by omega)
    have hz' (g : G.obj ((singleFunctor C 0).obj X) ⟶ G.obj (((singleFunctor C 0).obj Y)⟦k⟧)) : g = 0 := by
      have hh : a.homCongr b g = 0 := by
        exact DerivedCategory.TStructure.t.zero (X := (singleFunctor D 0).obj (F.obj X)) (Y := ((singleFunctor D 0).obj (F.obj Y))⟦k⟧) (a.homCongr b g) 0 (-k) hneg
      apply (a.homCongr b).injective
      rw [hh]
      simp
    constructor
    · intro f g _
      rw [hz f,hz g]
    · intro g
      exact ⟨0,by rw [hz' g]; exact G.map_zero _ _⟩

def derived_cohomologyIso (K : DerivedCategory C) (i : ℤ) :
    (homologyFunctor D i).obj (F.mapDerivedCategory.obj K) ≅
      F.obj ((homologyFunctor C i).obj K) := by
  let L := Q.objPreimage K
  let e : Q.obj L ≅ K := Q.objObjPreimageIso K
  let G := F.mapHomologicalComplex (ComplexShape.up ℤ)
  let a := F.mapDerivedCategoryFactors.app L
  let b := (homologyFunctorFactors D i).app (G.obj L)
  let c := (homologyFunctorFactors C i).app L
  let d : (G.obj L).homology i ≅ F.obj (L.homology i) := by
    exact (L.sc i).mapHomologyIso F
  exact (homologyFunctor D i).mapIso (F.mapDerivedCategory.mapIso e.symm) ≪≫
    (homologyFunctor D i).mapIso a ≪≫ b ≪≫ d ≪≫
    F.mapIso c.symm ≪≫ F.mapIso ((homologyFunctor C i).mapIso e)
end Abstract
#print axioms derived_heart_shift_map_bijective
#print axioms derived_cohomologyIso
end CM
