import CMDGCondensedCM4P3CMReflectiveDerived

noncomputable section
set_option backward.isDefEq.respectTransparency false
set_option maxHeartbeats 200000
open CategoryTheory CategoryTheory.Functor Limits HomologicalComplex
namespace CM
section
variable {C D : Type*} [Category* C] [Category* D] [Abelian C] [Abelian D]
variable {I J : Type*} {c : ComplexShape I} {d : ComplexShape J}
variable (e : c.Embedding d) (F : C ⥤ D) [F.Additive]

def mapExtendOptionIso (K : HomologicalComplex C c) (o : Option I) :
    F.obj (HomologicalComplex.extend.X K o) ≅
      HomologicalComplex.extend.X ((F.mapHomologicalComplex c).obj K) o :=
  match o with
  | some _ => Iso.refl _
  | none => IsZero.iso (F.map_isZero (isZero_zero C)) (isZero_zero D)

theorem mapExtendOptionIso_d (K : HomologicalComplex C c) (i j : Option I) :
    (mapExtendOptionIso F K i).hom ≫
      HomologicalComplex.extend.d ((F.mapHomologicalComplex c).obj K) i j =
    F.map (HomologicalComplex.extend.d K i j) ≫ (mapExtendOptionIso F K j).hom := by
  cases i <;> cases j
  · exact (isZero_zero D).eq_of_tgt _ _
  · exact (F.map_isZero (isZero_zero C)).eq_of_src _ _
  · exact (isZero_zero D).eq_of_tgt _ _
  · simp [mapExtendOptionIso, HomologicalComplex.extend.d]

def mapExtendObjIso (K : HomologicalComplex C c) :
    (F.mapHomologicalComplex d).obj (K.extend e) ≅
      ((F.mapHomologicalComplex c).obj K).extend e :=
  HomologicalComplex.Hom.isoOfComponents (fun j => mapExtendOptionIso F K (e.r j))
    (fun i j _ => mapExtendOptionIso_d F K (e.r i) (e.r j))

theorem mapExtendOptionIso_map {K L : HomologicalComplex C c} (f : K ⟶ L) (j : Option I) :
    F.map (HomologicalComplex.extend.mapX f j) ≫ (mapExtendOptionIso F L j).hom =
      (mapExtendOptionIso F K j).hom ≫
        HomologicalComplex.extend.mapX ((F.mapHomologicalComplex c).map f) j := by
  cases j
  · exact (isZero_zero D).eq_of_tgt _ _
  · simp [mapExtendOptionIso, HomologicalComplex.extend.mapX]

def mapExtendFunctorIso :
    e.extendFunctor C ⋙ F.mapHomologicalComplex d ≅
      F.mapHomologicalComplex c ⋙ e.extendFunctor D :=
  NatIso.ofComponents (mapExtendObjIso e F) (by
    intro K L f
    apply Hom.ext
    funext j
    exact mapExtendOptionIso_map F f (e.r j))

end
#print axioms mapExtendFunctorIso
end CM
