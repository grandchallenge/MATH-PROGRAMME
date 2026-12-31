import CMDGCondensedCM4P3DerivedCM5R0BreenDeligneCircleGroup
import CMDGCondensedCM4P3DerivedCM5R0RealCircleSheafTransfer
import CMDGCondensedCM4P3DerivedCM5R0StoneanDenseSheafification

/-! Probe-relative exact transport. It suffices to check the input
sequence on Stonean tests; surjectivity on every compact Hausdorff
test is neither required nor true in general. -/
noncomputable section
set_option backward.isDefEq.respectTransparency false
set_option maxHeartbeats 350000
universe u
open CategoryTheory Limits Opposite
namespace CMDG.CondensedCM5R0.BreenDeligneProbe
open RealProductProjection

abbrev restrictStonean : Psh.{u} ⥤ (Stonean.{u}ᵒᵖ ⥤ Mod.{u}) :=
  (Functor.whiskeringLeft _ _ _).obj Stonean.toCompHaus.op

theorem indexed_shortExact_at (P : SetPsh.{u}) (Q : ShortComplex Psh.{u})
    (T : CompHaus.{u}ᵒᵖ)
    (h : (Q.map ((evaluation _ _).obj T)).ShortExact) :
    ((Q.map (indexedFunctor P)).map ((evaluation _ _).obj T)).ShortExact := by
  let F : Mod.{u} ⥤ (Discrete (P.obj T) ⥤ Mod.{u}) :=
    Functor.const _
  let D := (Q.map ((evaluation _ _).obj T)).map F
  have hd : D.ShortExact := by
    apply CategoryExactness.shortExact_of_pointwise
    intro j
    exact h
  have hh := hd.map_of_exact (colim : (Discrete (P.obj T) ⥤ Mod.{u}) ⥤ Mod.{u})
  exact hh

theorem relativeSheafify_shortExact_of_stonean
    (P : SetPsh.{u}) (Q : ShortComplex Psh.{u})
    (h : ∀ U : Stonean.{u}ᵒᵖ,
      (Q.map ((evaluation _ _).obj (Stonean.toCompHaus.op.obj U))).ShortExact) :
    (Q.map (relativeSheafify P)).ShortExact := by
  let W := Q.map (indexedFunctor P)
  have hw : (W.map restrictStonean).ShortExact := by
    apply CategoryExactness.shortExact_of_pointwise
    intro U
    exact indexed_shortExact_at P Q _ (h U)
  let L := presheafToSheaf (coherentTopology Stonean.{u}) Mod.{u}
  let E := Condensed.StoneanCompHaus.equivalence Mod.{u}
  have hs := hw.map_of_exact L
  let i := stoneanCompHausSheafificationCompatibility.{u}
  have he := W.mapNatIso i
  have hx : (W.map (moduleSheafification ⋙ E.inverse)).ShortExact :=
    ShortComplex.shortExact_of_iso he (by simpa only [ShortComplex.map_comp] using hs)
  have hr := hx.map_of_exact E.functor
  have hj := (W.map moduleSheafification).mapNatIso E.counitIso
  exact ShortComplex.shortExact_of_iso hj (by simpa only [ShortComplex.map_comp] using hr)

#print axioms relativeSheafify_shortExact_of_stonean
end CMDG.CondensedCM5R0.BreenDeligneProbe
