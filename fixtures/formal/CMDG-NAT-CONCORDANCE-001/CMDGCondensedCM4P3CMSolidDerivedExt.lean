import CMDGCondensedCM4P3CMSolidProjectiveGenerators
import Mathlib.Algebra.Homology.DerivedCategory.Ext.MapBijective

/-! An exact full inclusion need not preserve ambient projectivity:
relative Ext acyclicity of its projectives suffices. -/
noncomputable section
set_option backward.isDefEq.respectTransparency false
set_option maxHeartbeats 180000
open CategoryTheory Limits Abelian
open CMDG.CondensedCM5R0
universe u v w u' v' w'
namespace CM

section Abstract
variable {C : Type u} [Category.{v} C] [Abelian C]
variable {D : Type u'} [Category.{v'} D] [Abelian D]

theorem closedSubcategory_preservesFiniteLimits (P : ObjectProperty C)
    [P.ContainsZero] [P.IsClosedUnderKernels] [P.IsClosedUnderCokernels]
    [P.IsClosedUnderFiniteProducts] :
    PreservesFiniteLimits P.ι := by
  letI : ∀ {X Y : P.FullSubcategory} (f : X ⟶ Y),
      PreservesLimit (parallelPair f 0) P.ι := fun f => P.preservesKernels_ι f
  exact P.ι.preservesFiniteLimits_of_preservesKernels

theorem closedSubcategory_preservesFiniteColimits (P : ObjectProperty C)
    [P.ContainsZero] [P.IsClosedUnderKernels] [P.IsClosedUnderCokernels]
    [P.IsClosedUnderFiniteProducts] :
    PreservesFiniteColimits P.ι := by
  letI : ∀ {X Y : P.FullSubcategory} (f : X ⟶ Y),
      PreservesColimit (parallelPair f 0) P.ι := fun f => P.preservesCokernels_ι f
  exact P.ι.preservesFiniteColimits_of_preservesCokernels

variable (F : C ⥤ D) [F.Additive] [PreservesFiniteLimits F] [PreservesFiniteColimits F]
  [F.Full] [F.Faithful] [HasExt.{w} C] [HasExt.{w'} D] [EnoughProjectives C]

attribute [local simp] Ext.mapExactFunctor_comp Ext.mapExactFunctor_mk₀ Ext.mapExactFunctor_extClass
attribute [local instance] Ext.subsingleton_of_projective

theorem mapExt_bijective_of_relativeAcyclic
    (h : ∀ (P Y : C), Projective P → ∀ n (e : Ext (F.obj P) (F.obj Y) (n+1)), e=0)
    (X Y : C) (n : ℕ) : Function.Bijective (F.mapExtAddHom X Y n) := by
  induction n generalizing X with
  | zero =>
    change Function.Bijective (Ext.mapExactFunctor F (X := X) (Y := Y) (n := 0))
    rw [Ext.mapExactFunctor₀]
    exact Ext.homEquiv₀.symm.bijective.comp
      ((show Function.Bijective (F.map : (X ⟶ Y) → _) from
        ⟨F.map_injective, F.map_surjective⟩).comp Ext.homEquiv₀.bijective)
  | succ n hn =>
    let P : ProjectivePresentation X := Classical.arbitrary _
    let S := ShortComplex.mk _ _ (kernel.condition P.f)
    have hS : S.ShortExact := { exact := ShortComplex.exact_kernel P.f }
    let hT : (S.map F).ShortExact := hS.map F
    letI : Projective S.X₂ := P.projective
    have hsurj : Function.Surjective (hS.extClass.precomp Y (add_comm 1 n)) := by
      intro x
      exact Ext.contravariant_sequence_exact₃ hS Y x
        (Ext.eq_zero_of_projective _) (add_comm 1 n)
    have hsurj' : Function.Surjective (hT.extClass.precomp (F.obj Y) (add_comm 1 n)) := by
      intro x
      exact Ext.contravariant_sequence_exact₃ hT (F.obj Y) x
        (h P.p Y P.projective n _) (add_comm 1 n)
    have h1 : (F.mapExtAddHom S.X₁ Y n).comp ((Ext.mk₀ S.f).precomp Y (zero_add n)) =
        ((Ext.mk₀ (F.map S.f)).precomp (F.obj Y) (zero_add n)).comp
          (F.mapExtAddHom S.X₂ Y n) := by
      ext x
      change ((Ext.mk₀ S.f).comp x (zero_add n)).mapExactFunctor F =
        (Ext.mk₀ (F.map S.f)).comp (x.mapExactFunctor F) (zero_add n)
      rw [Ext.mapExactFunctor_comp,Ext.mapExactFunctor_mk₀]
    have h2 : (F.mapExtAddHom S.X₃ Y (n+1)).comp (hS.extClass.precomp Y (add_comm 1 n)) =
        (hT.extClass.precomp (F.obj Y) (add_comm 1 n)).comp
          (F.mapExtAddHom S.X₁ Y n) := by
      ext x
      change (hS.extClass.comp x (add_comm 1 n)).mapExactFunctor F =
        hT.extClass.comp (x.mapExactFunctor F) (add_comm 1 n)
      rw [Ext.mapExactFunctor_comp,Ext.mapExactFunctor_extClass]
    exact AddMonoidHom.bijective_of_surjective_of_bijective_of_right_exact
      ((Ext.mk₀ S.f).precomp Y (zero_add n)) (hS.extClass.precomp Y (add_comm 1 n))
      ((Ext.mk₀ (F.map S.f)).precomp (F.obj Y) (zero_add n))
      (hT.extClass.precomp (F.obj Y) (add_comm 1 n))
      (F.mapExtAddHom S.X₂ Y n) (F.mapExtAddHom S.X₁ Y n) (F.mapExtAddHom S.X₃ Y (n+1))
      h1.symm h2.symm
      ((ShortComplex.ab_exact_iff_function_exact _).1
        (Ext.contravariant_sequence_exact₁' hS Y n (n+1) (add_comm 1 n)))
      ((ShortComplex.ab_exact_iff_function_exact _).1
        (Ext.contravariant_sequence_exact₁' hT (F.obj Y) n (n+1) (add_comm 1 n)))
      (hn _).surjective (hn _) hsurj hsurj'
end Abstract

local instance : solidObjects.{u}.IsClosedUnderCokernels := solid_cokernels_unconditional

theorem solidInclusion_preservesFiniteLimits : PreservesFiniteLimits solidObjects.{u}.ι :=
  closedSubcategory_preservesFiniteLimits solidObjects

theorem solidInclusion_preservesFiniteColimits : PreservesFiniteColimits solidObjects.{u}.ι :=
  closedSubcategory_preservesFiniteColimits solidObjects

local instance : PreservesFiniteLimits solidObjects.{u}.ι := solidInclusion_preservesFiniteLimits
local instance : PreservesFiniteColimits solidObjects.{u}.ι := solidInclusion_preservesFiniteColimits
local instance : EnoughProjectives Solid.{u} := solid_enoughProjectives
private noncomputable instance : HasExt.{u+2} CM.Ambient.{u} := HasExt.standard _
private noncomputable instance : HasExt.{u+2} Solid.{u} := HasExt.standard _

theorem solid_mapExt_bijective (X Y : Solid.{u}) (n : ℕ) :
    Function.Bijective (solidObjects.ι.mapExtAddHom X Y n) :=
  mapExt_bijective_of_relativeAcyclic solidObjects.ι
    (fun P B hp q e => solidProjective_relativeExtZero P B hp q e) X Y n

def solidExtCompare (X Y : Solid.{u}) (n : ℕ) :
    Ext X Y n ≃+ Ext X.obj Y.obj n :=
  AddEquiv.ofBijective (solidObjects.ι.mapExtAddHom X Y n) (solid_mapExt_bijective X Y n)

#print axioms mapExt_bijective_of_relativeAcyclic
#print axioms solidInclusion_preservesFiniteLimits
#print axioms solidInclusion_preservesFiniteColimits
#print axioms solidExtCompare
end CM
