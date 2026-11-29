import CMDGCondensedCM4P3DerivedCM5R0ProbeIndexLocal

/-! Free probe indexing respects sheafification equivalences. -/
noncomputable section
set_option backward.isDefEq.respectTransparency false
universe u
open CategoryTheory Limits Opposite
namespace CMDG.CondensedCM5R0.BreenDeligneProbe
open RealProductProjection

theorem kernel_localZero {A B : Psh.{u}} (f : A ⟶ B)
    [Presheaf.IsLocallyInjective J f]
    (T : CompHaus.{u}ᵒᵖ) (a : (kernel f).obj T) :
    Presheaf.equalizerSieve (F:=kernel f) a 0 ∈ J T.unop := by
  have hh : f.app T ((kernel.ι f).app T a) = f.app T 0 := by
    rw [map_zero]
    have h := NatTrans.congr_app (kernel.condition f) T
    exact DFunLike.congr_fun (congrArg ModuleCat.Hom.hom h) a
  apply J.superset_covering
    (S := Presheaf.equalizerSieve (F:=A) ((kernel.ι f).app T a) 0) _
    (Presheaf.equalizerSieve_mem J f _ _ hh)
  intro V g hg
  have hm : Mono ((kernel.ι f).app (op V)) :=
    (NatTrans.mono_iff_mono_app _).1 inferInstance _
  apply (ModuleCat.mono_iff_injective _).1 hm
  change A.map g.op ((kernel.ι f).app T a) = A.map g.op 0 at hg
  change (kernel.ι f).app (op V) ((kernel f).map g.op a) =
    (kernel.ι f).app (op V) ((kernel f).map g.op 0)
  rw [NatTrans.naturality_apply, NatTrans.naturality_apply,map_zero]
  exact hg

theorem indexed_localInj (P : SetPsh.{u}) {A B : Psh.{u}} (f : A ⟶ B)
    [Presheaf.IsLocallyInjective J f] :
    Presheaf.IsLocallyInjective J ((indexedFunctor P).map f) := by
  constructor
  intro T x y hxy
  let K := ShortComplex.kernelSequence f
  have he := (indexedFunctor_exact P K (ShortComplex.kernelSequence_exact f)).map
    ((evaluation _ _).obj T)
  obtain ⟨z,hz⟩ := (ShortComplex.moduleCat_exact_iff _).1 he (x-y) (by
    change ((indexedFunctor P).map f).app T (x-y) = 0
    rw [map_sub,hxy,sub_self])
  change ↥((indexedSum P (kernel f)).obj T) at z
  change ((indexedFunctor P).map (kernel.ι f)).app T z = x-y at hz
  apply J.superset_covering
    (S:=Presheaf.equalizerSieve (F:=indexedSum P (kernel f)) z 0) _
    (indexed_localZero P (kernel f) (kernel_localZero f) T z)
  intro V g hg
  change (indexedSum P (kernel f)).map g.op z =
    (indexedSum P (kernel f)).map g.op 0 at hg
  change (indexedSum P A).map g.op x = (indexedSum P A).map g.op y
  apply sub_eq_zero.mp
  rw [← map_sub,← hz]
  have hn := NatTrans.naturality_apply ((indexedFunctor P).map (kernel.ι f)) g.op z
  change ((indexedFunctor P).map (kernel.ι f)).app (op V)
    ((indexedSum P (kernel f)).map g.op z) =
    (indexedSum P A).map g.op (((indexedFunctor P).map (kernel.ι f)).app T z) at hn
  rw [← hn,hg,map_zero,map_zero]

theorem indexed_W (P : SetPsh.{u}) {A B : Psh.{u}} (f : A ⟶ B)
    (hf : J.W f) : J.W ((indexedFunctor P).map f) := by
  letI := hf.isLocallyInjective
  letI := hf.isLocallySurjective
  letI := indexed_localInj P f
  letI := indexed_localSurj P f
  exact J.W_of_isLocallyBijective _

theorem relativeSheafify_isIso_of_W (P : SetPsh.{u}) {A B : Psh.{u}}
    (f : A ⟶ B) (hf : J.W f) :
    IsIso ((relativeSheafify P).map f) :=
  (J.W_iff _).1 (indexed_W P f hf)

#print axioms relativeSheafify_isIso_of_W
end CMDG.CondensedCM5R0.BreenDeligneProbe
