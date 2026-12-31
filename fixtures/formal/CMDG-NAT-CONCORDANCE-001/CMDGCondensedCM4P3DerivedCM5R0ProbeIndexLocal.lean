import CMDGCondensedCM4P3DerivedCM5R0ProbeRelativeRealCircle
import Mathlib.Algebra.Category.ModuleCat.Products
import Mathlib.CategoryTheory.Sites.LocallyBijective

/-! Local bijections are preserved by free probe indexing. Finite
support allows all coefficient lifts or vanishing certificates
to be witnessed on a common covering sieve, even when indices collide
under restriction. -/
noncomputable section
set_option backward.isDefEq.respectTransparency false
universe u
open CategoryTheory Limits Opposite
namespace CMDG.CondensedCM5R0.BreenDeligneProbe
open RealProductProjection
abbrev J := coherentTopology CompHaus.{u}

theorem sigmaInduction {K : Type (u+1)} (A : K → Mod.{u})
    (m : ↥(∐ A) → Prop) (x : ↥(∐ A))
    (hz : m 0) (hi : ∀ k a, m (Sigma.ι A k a))
    (ha : ∀ x y, m x → m y → m (x+y)) : m x := by
  classical
  let e := ModuleCat.coprodIsoDirectSum.{u+1,u+1,0} A
  have h : m (e.inv (e.hom x)) := by
    induction e.hom x using DirectSum.induction_on with
    | zero => simpa only [map_zero] using hz
    | of i a =>
      change m (e.inv (DirectSum.lof Coeff.{u} K (fun i => ↥(A i)) i a))
      have hh := ModuleCat.lof_coprodIsoDirectSum_inv.{u+1,u+1,0} A i
      exact (congrArg m (DFunLike.congr_fun (congrArg ModuleCat.Hom.hom hh) a)).mpr (hi i a)
    | add x y hx hy =>
      rw [map_add]
      exact ha _ _ hx hy
  have hh : e.inv (e.hom x) = x :=
    DFunLike.congr_fun (congrArg ModuleCat.Hom.hom e.hom_inv_id) x
  rwa [hh] at h

theorem indexed_map_generator (P : SetPsh.{u}) {A B : Psh.{u}}
    (f : A ⟶ B) (T : CompHaus.{u}ᵒᵖ) (k : P.obj T) (a : A.obj T) :
    ((indexedFunctor P).map f).app T (Sigma.ι (fun _ : P.obj T => A.obj T) k a) =
      Sigma.ι (fun _ : P.obj T => B.obj T) k (f.app T a) := by
  exact DFunLike.congr_fun (congrArg ModuleCat.Hom.hom
    (Sigma.ι_map (fun _ : P.obj T => f.app T) k)) a

theorem indexed_restrict_generator (P : SetPsh.{u}) (A : Psh.{u})
    {T U : CompHaus.{u}ᵒᵖ} (f : T ⟶ U) (k : P.obj T) (a : A.obj T) :
    (indexedSum P A).map f (Sigma.ι (fun _ : P.obj T => A.obj T) k a) =
      Sigma.ι (fun _ : P.obj U => A.obj U) (P.map f k) (A.map f a) := by
  have hh : Sigma.ι (fun _ : P.obj T => A.obj T) k ≫ (indexedSum P A).map f =
      A.map f ≫ Sigma.ι (fun _ : P.obj U => A.obj U) (P.map f k) := by
    change _ ≫ Limits.Sigma.map' (f:=fun _ : P.obj T => A.obj T) (g:=fun _ : P.obj U => A.obj U) (P.map f) (fun _ => A.map f) = _
    exact Sigma.ι_comp_map' _ _ _
  exact DFunLike.congr_fun (congrArg ModuleCat.Hom.hom hh) a

theorem indexed_localSurj (P : SetPsh.{u}) {A B : Psh.{u}} (f : A ⟶ B)
    [Presheaf.IsLocallySurjective J f] :
    Presheaf.IsLocallySurjective J ((indexedFunctor P).map f) := by
  constructor
  intro T x
  let g := (indexedFunctor P).map f
  change Presheaf.imageSieve g x ∈ J T
  apply sigmaInduction (fun _ : P.obj (op T) => B.obj (op T))
    (fun x => Presheaf.imageSieve g x ∈ J T) x
  · apply J.superset_covering (S := ⊤) _ (J.top_mem T)
    intro V h _
    exact ⟨0, by simp⟩
  · intro k b
    apply J.superset_covering (S := Presheaf.imageSieve f b) _
      (Presheaf.imageSieve_mem J f b)
    intro V h hh
    obtain ⟨a,ha⟩ := hh
    refine ⟨Sigma.ι (fun _ : P.obj (op V) => A.obj (op V)) (P.map h.op k) a,?_⟩
    change g.app (op V) _ = (indexedSum P B).map h.op _
    rw [indexed_map_generator,indexed_restrict_generator,ha]
  · intro x y hx hy
    apply J.superset_covering (S := Presheaf.imageSieve g x ⊓ Presheaf.imageSieve g y) _
      (J.intersection_covering hx hy)
    intro V h hh
    obtain ⟨⟨a,ha⟩,⟨b,hb⟩⟩ := hh
    exact ⟨a+b, by rw [map_add,ha,hb,map_add]⟩

theorem indexed_localZero (P : SetPsh.{u}) (A : Psh.{u})
    (h : ∀ T (a : A.obj T), Presheaf.equalizerSieve (F:=A) a 0 ∈ J T.unop)
    (T : CompHaus.{u}ᵒᵖ) (x : (indexedSum P A).obj T) :
    Presheaf.equalizerSieve (F:=indexedSum P A) x 0 ∈ J T.unop := by
  apply sigmaInduction (fun _ : P.obj T => A.obj T)
    (fun x => Presheaf.equalizerSieve (F:=indexedSum P A) x 0 ∈ J T.unop) x
  · rw [Presheaf.equalizerSieve_self_eq_top]
    exact J.top_mem _
  · intro k a
    apply J.superset_covering (S := Presheaf.equalizerSieve (F:=A) a 0) _ (h T a)
    intro V f hf
    change A.map f.op a = A.map f.op 0 at hf
    rw [map_zero] at hf
    change (indexedSum P A).map f.op _ = (indexedSum P A).map f.op 0
    rw [indexed_restrict_generator,hf,map_zero,map_zero]
  · intro a b ha hb
    apply J.superset_covering (S := Presheaf.equalizerSieve (F:=indexedSum P A) a 0 ⊓ Presheaf.equalizerSieve (F:=indexedSum P A) b 0) _
      (J.intersection_covering ha hb)
    intro V f hf
    have ha' : (indexedSum P A).map f.op a = (indexedSum P A).map f.op 0 := hf.1
    have hb' : (indexedSum P A).map f.op b = (indexedSum P A).map f.op 0 := hf.2
    change (indexedSum P A).map f.op (a+b) = (indexedSum P A).map f.op 0
    rw [map_add,ha',hb',map_zero,add_zero]

#print axioms indexed_localSurj
#print axioms indexed_localZero
end CMDG.CondensedCM5R0.BreenDeligneProbe
