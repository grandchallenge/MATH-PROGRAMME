import CMDGCondensedCM4P3CMConnectiveTBound

noncomputable section
set_option backward.isDefEq.respectTransparency false
set_option maxHeartbeats 250000
open CategoryTheory Limits DerivedCategory
namespace CM
variable {C : Type*} [Category* C] [Abelian C] [HasDerivedCategory C]
local notation "D" => DerivedCategory C
local notation "t" => DerivedCategory.TStructure.t (C := C)

theorem truncGE_precomp_bijective (X Z : D) (a : ℤ) [Z.IsGE a] :
    Function.Bijective (fun f : ((t).truncGE a).obj X ⟶ Z => ((t).truncGEπ a).app X ≫ f) := by
  constructor
  · intro f g h
    exact (t).from_truncGE_obj_ext h
  · intro f
    exact ⟨(t).descTruncGE f a,(t).π_descTruncGE f a⟩

theorem truncGE_map_isIso_of_precomp {X Y : D} (f : X ⟶ Y) (a : ℤ)
    (hX : Function.Bijective (fun g : Y ⟶ ((t).truncGE a).obj X => f ≫ g))
    (hY : Function.Bijective (fun g : Y ⟶ ((t).truncGE a).obj Y => f ≫ g)) :
    IsIso (((t).truncGE a).map f) := by
  let T := (t).truncGE a
  let p := (t).truncGEπ a
  obtain ⟨g,hg⟩ := hX.surjective (p.app X)
  change f ≫ g = p.app X at hg
  let r := (t).descTruncGE g a
  have hr : p.app Y ≫ r = g := (t).π_descTruncGE g a
  have hn : p.app X ≫ T.map f = f ≫ p.app Y := (p.naturality f).symm
  have hl : T.map f ≫ r = 𝟙 (T.obj X) := by
    apply (truncGE_precomp_bijective X (T.obj X) a).injective
    change p.app X ≫ (T.map f ≫ r) = p.app X ≫ 𝟙 _
    rw [← Category.assoc,hn,Category.assoc,hr,hg,Category.comp_id]
  have hh : r ≫ T.map f = 𝟙 (T.obj Y) := by
    apply (truncGE_precomp_bijective Y (T.obj Y) a).injective
    apply hY.injective
    change f ≫ p.app Y ≫ (r ≫ T.map f) = f ≫ p.app Y ≫ 𝟙 _
    rw [← Category.assoc f (p.app Y),← hn,Category.assoc,← Category.assoc (T.map f) r,hl]
    simpa only [Category.id_comp, Category.comp_id] using hn
  exact ⟨⟨r,hl,hh⟩⟩

theorem isIso_of_truncGE_map_isIso {X Y : D} (f : X ⟶ Y)
    (h : ∀ a : ℤ, IsIso (((t).truncGE a).map f)) : IsIso f := by
  apply (DerivedCategory.isIso_iff C f).2
  intro i
  let T := (t).truncGE i
  let H := homologyFunctor C i
  let p := (t).truncGEπ i
  let Tx := ((t).triangleLTGE i).obj X
  let Ty := ((t).triangleLTGE i).obj Y
  let a := triangle_high_cohomologyIso Tx ((t).triangleLTGE_distinguished i X) i i
    (by dsimp [Tx]; infer_instance) (le_refl i)
  let b := triangle_high_cohomologyIso Ty ((t).triangleLTGE_distinguished i Y) i i
    (by dsimp [Ty]; infer_instance) (le_refl i)
  haveI : IsIso (H.map (p.app X)) := inferInstanceAs (IsIso a.hom)
  haveI : IsIso (H.map (p.app Y)) := inferInstanceAs (IsIso b.hom)
  letI := h i
  have hn : p.app X ≫ T.map f = f ≫ p.app Y := (p.naturality f).symm
  haveI : IsIso (H.map f ≫ H.map (p.app Y)) := by
    rw [← H.map_comp,← hn,H.map_comp]
    infer_instance
  exact IsIso.of_isIso_comp_right (H.map f) (H.map (p.app Y))

#print axioms truncGE_precomp_bijective
#print axioms truncGE_map_isIso_of_precomp
#print axioms isIso_of_truncGE_map_isIso
end CM
