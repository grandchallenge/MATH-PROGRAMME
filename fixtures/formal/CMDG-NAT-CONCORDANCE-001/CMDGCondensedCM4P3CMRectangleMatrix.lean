import CMDGCondensedCM4P3CMTopologicalKernel
import CMDGCondensedCM4P3CMCircleKernelSupport

/-! Flatten actual finite generator rectangles via binary product cones. -/
noncomputable section
set_option backward.isDefEq.respectTransparency false
set_option maxHeartbeats 400000
open CategoryTheory Limits ZeroObject
open CMDG.CondensedCM5R0
open CMDG.CondensedCM5R0.IntegerProductBridge
open CMDG.CondensedCM5R0.RealCircleStoneanPresheaf
universe u
namespace CM
attribute [local instance] Classical.decEq Abelian.hasFiniteBiproducts
local instance : HasLimitsOfSize.{u,u+1} IntegerProductBridge.Mod.{u} :=
  hasLimitsOfSizeShrink.{u,u+1,u+1,u} _

def zprodPairFan (I J : Type u) : Fan (fun _ : I ⊕ J => Zdisc.{u}) :=
  Fan.mk (ZProd I ⊞ ZProd J) (Sum.elim
    (fun i => biprod.fst ≫ (integerFan I).proj i)
    (fun j => biprod.snd ≫ (integerFan J).proj j))

def zprodPairFanIsLimit (I J : Type u) : IsLimit (zprodPairFan I J) := by
  refine Fan.IsLimit.mk _ (fun s => biprod.lift
    ((integerFanIsLimit I).lift (Fan.mk s.pt (fun i => s.proj (Sum.inl i))))
    ((integerFanIsLimit J).lift (Fan.mk s.pt (fun j => s.proj (Sum.inr j))))) ?_ ?_
  · intro s x
    cases x with
    | inl i =>
      change _ ≫ (biprod.fst ≫ (integerFan I).proj i) = _
      rw [← Category.assoc,biprod.lift_fst]
      exact (integerFanIsLimit I).fac _ ⟨i⟩
    | inr j =>
      change _ ≫ (biprod.snd ≫ (integerFan J).proj j) = _
      rw [← Category.assoc,biprod.lift_snd]
      exact (integerFanIsLimit J).fac _ ⟨j⟩
  · intro s m h
    apply biprod.hom_ext
    · rw [biprod.lift_fst]
      apply (integerFanIsLimit I).hom_ext
      rintro ⟨i⟩
      change (m ≫ biprod.fst) ≫ (integerFan I).proj i =
        (integerFanIsLimit I).lift (Fan.mk s.pt (fun i => s.proj (Sum.inl i))) ≫ (integerFan I).proj i
      rw [Category.assoc,show (integerFanIsLimit I).lift (Fan.mk s.pt (fun i => s.proj (Sum.inl i))) ≫ (integerFan I).proj i = s.proj (Sum.inl i) from (integerFanIsLimit I).fac _ ⟨i⟩]
      exact h (Sum.inl i)
    · rw [biprod.lift_snd]
      apply (integerFanIsLimit J).hom_ext
      rintro ⟨j⟩
      change (m ≫ biprod.snd) ≫ (integerFan J).proj j =
        (integerFanIsLimit J).lift (Fan.mk s.pt (fun j => s.proj (Sum.inr j))) ≫ (integerFan J).proj j
      rw [Category.assoc,show (integerFanIsLimit J).lift (Fan.mk s.pt (fun j => s.proj (Sum.inr j))) ≫ (integerFan J).proj j = s.proj (Sum.inr j) from (integerFanIsLimit J).fac _ ⟨j⟩]
      exact h (Sum.inr j)

def zprodPairIso (I J : Type u) : ZProd I ⊞ ZProd J ≅ ZProd (I ⊕ J) :=
  (zprodPairFanIsLimit I J).conePointUniqueUpToIso (integerFanIsLimit _)

def finGenIndex : (k : ℕ) → (Fin k → Profinite.{u}) → Type u
  | 0, _ => PEmpty
  | k+1, T => SolidIntegerProduct.Index (T 0) ⊕ finGenIndex k (fun j => T j.succ)

def finGeneratorSum_zprodIso : (k : ℕ) → (T : Fin k → Profinite.{u}) →
    (∐ fun j => G (T j)) ≅ ZProd (finGenIndex k T)
  | 0, T => by
    have hz : IsZero (∐ fun j => G (T j)) := (IsZero.iff_id_eq_zero _).mpr (by
      apply Sigma.hom_ext
      intro j
      exact Fin.elim0 j)
    have hz' : IsZero (ZProd (finGenIndex 0 T)) := (IsZero.iff_id_eq_zero _).mpr (by
      apply (integerFanIsLimit (finGenIndex 0 T)).hom_ext
      rintro ⟨j⟩
      exact PEmpty.elim j)
    exact hz.isoZero ≪≫ hz'.isoZero.symm
  | k+1, T =>
    (finCoproductSuccIso (fun j => G (T j))).symm ≪≫
    biprod.mapIso (SolidIntegerProduct.solidIntegerIso (T 0))
      (finGeneratorSum_zprodIso k (fun j => T j.succ)) ≪≫ zprodPairIso _ _

variable {J L : Type (u+1)} (U : J → Profinite.{u}) (V : L → Profinite.{u})

def rectIndices (s : Finset (Discrete J)) : Type u :=
  finGenIndex (Fintype.card s) (fun k => U ((Fintype.equivFin s).symm k).val.as)

def rectObj_zprodIso (s : Finset (Discrete J)) :
    rectObj U s ≅ ZProd (rectIndices U s) :=
  (Sigma.whiskerEquiv (f := rectFamily U s)
    (g := fun k : Fin (Fintype.card s) => G (U ((Fintype.equivFin s).symm k).val.as))
    (Fintype.equivFin s) (fun j => eqToIso (by simp))) ≪≫
    finGeneratorSum_zprodIso _ _

def rectMatrix (f : sumObj U ⟶ sumObj V) (s : Finset (Discrete J))
    (t : Finset (Discrete L)) : rectIndices V t → rectIndices U s →₀ ℤ :=
  integerMatrix _ _ ((rectObj_zprodIso U s).inv ≫ rectMap U V f s t ≫
    (rectObj_zprodIso V t).hom)

def rectKernel_matrixIso (f : sumObj U ⟶ sumObj V) (s : Finset (Discrete J))
    (t : Finset (Discrete L)) :
    kernel (rectMap U V f s t) ≅ kernel (matrixMap (rectMatrix U V f s t) ℤ) := by
  let i := rectObj_zprodIso U s
  let j := rectObj_zprodIso V t
  let g := i.inv ≫ rectMap U V f s t ≫ j.hom
  have hg : matrixMap (rectMatrix U V f s t) ℤ = g := integerMap_eq_matrix g
  refine kernel.mapIso _ _ i j ?_
  rw [hg]
  simp only [g,Iso.hom_inv_id_assoc]

#print axioms rectObj_zprodIso
#print axioms rectKernel_matrixIso
end CM
