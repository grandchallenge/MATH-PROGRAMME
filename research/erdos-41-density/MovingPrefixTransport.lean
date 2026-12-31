import Lean

/-! Exact signed-word uniqueness and moving-prefix transport kernel checks.
The six disjuncts express equality of three-element multisets, with repetition
allowed. The file verifies finite packing, exact signed-image cardinality,
ranked moments, and the rational-density exponent bounds using Lean core.
No additional mathematical axioms are postulated. -/
namespace GCLErdos41.MovingPrefix

def B3 (A : Int → Prop) : Prop :=
  ∀ a b c d e f : Int,
    A a → A b → A c → A d → A e → A f →
    a + b + c = d + e + f →
    (a = d ∧ b = e ∧ c = f) ∨
    (a = d ∧ b = f ∧ c = e) ∨
    (a = e ∧ b = d ∧ c = f) ∨
    (a = e ∧ b = f ∧ c = d) ∨
    (a = f ∧ b = d ∧ c = e) ∨
    (a = f ∧ b = e ∧ c = d)

theorem signed_unique {A : Int → Prop} (h : B3 A)
    {a b c d e f : Int}
    (ha : A a) (hb : A b) (hc : A c)
    (hd : A d) (he : A e) (hf : A f)
    (hca : c ≠ a) (hcb : c ≠ b)
    (hfd : f ≠ d) (hfe : f ≠ e)
    (eq : a + b - c = d + e - f) :
    c = f ∧ ((a = d ∧ b = e) ∨ (a = e ∧ b = d)) := by
  have heq : a + b + f = d + e + c := by omega
  rcases h a b f d e c ha hb hf hd he hc heq with
    h1 | h2 | h3 | h4 | h5 | h6 <;> omega

theorem signed_not_member {A : Int → Prop} (h : B3 A)
    {a b c v : Int} (ha : A a) (hb : A b) (hc : A c) (hv : A v)
    (hca : c ≠ a) (hcb : c ≠ b) :
    a + b - c ≠ v := by
  intro eq
  have heq : a + b + c = v + c + c := by omega
  rcases h a b c v c c ha hb hc hv hc hc heq with
    h1 | h2 | h3 | h4 | h5 | h6 <;> omega

/-- The ordered smaller positive summand is the anchor, for either sign. -/
theorem moving_prefix_injective {A : Int → Prop} (h : B3 A)
    {p u v q x y : Int}
    (hp : A p) (hu : A u) (hv : A v)
    (hq : A q) (hx : A x) (hy : A y)
    (hpu : p < u) (hpv : p < v) (huv : u ≠ v)
    (hqx : q < x) (hqy : q < y) (hxy : x ≠ y)
    (eq : p + u - v = q + x - y) :
    p = q ∧ u = x ∧ v = y := by
  obtain ⟨hden, hs⟩ :=
    signed_unique h hp hu hv hq hx hy (by omega) (by omega)
      (by omega) (by omega) eq
  rcases hs with h1 | h2 <;> omega

/-- A moving-prefix word with denominator beyond R cannot hit the old shadow. -/
theorem old_shadow_exclusion {A : Int → Prop} (h : B3 A)
    {p u v a b c R : Int}
    (hp : A p) (hu : A u) (hv : A v)
    (ha : A a) (hb : A b) (hc : A c)
    (hpv : p ≠ v) (huv : u ≠ v) (hR : R < v) (hcR : c ≤ R) :
    p + u - v ≠ a + b - c := by
  intro eq
  by_cases hca : c = a
  · have eqb : p + u - v = b := by omega
    exact signed_not_member h hp hu hv hb (Ne.symm hpv) (Ne.symm huv) eqb
  by_cases hcb : c = b
  · have eqa : p + u - v = a := by omega
    exact signed_not_member h hp hu hv ha (Ne.symm hpv) (Ne.symm huv) eqa
  · obtain ⟨hden, _⟩ :=
      signed_unique h hp hu hv ha hb hc (Ne.symm hpv) (Ne.symm huv) hca hcb eq
    omega

#print axioms signed_unique
#print axioms signed_not_member
#print axioms moving_prefix_injective
#print axioms old_shadow_exclusion
end GCLErdos41.MovingPrefix

namespace GCLErdos41.MovingPrefix

/-- A duplicate-free finite enumeration cannot be longer than a covering list. -/
theorem nodup_length_le_cover {α : Type} [BEq α] [LawfulBEq α]
    (xs ys : List α) (hn : xs.Nodup) (hs : xs ⊆ ys) :
    xs.length ≤ ys.length := by
  induction xs generalizing ys with
  | nil => simp
  | cons a xs ih =>
    obtain ⟨ha, hn'⟩ := List.nodup_cons.mp hn
    have hy : a ∈ ys := hs (by simp)
    have hs' : xs ⊆ ys.erase a := by
      intro x hx
      have hxy : x ∈ ys := hs (by simp [hx])
      have hne : x ≠ a := by
        intro he
        subst x
        exact ha hx
      exact (List.mem_erase_of_ne hne).mpr hxy
    have hi := ih (ys.erase a) hn' hs'
    have hl := List.length_erase_of_mem hy
    have hpos : 0 < ys.length := List.length_pos_of_mem hy
    simp
    omega

/-- An injective map on a duplicate-free finite enumeration preserves cardinality. -/
theorem nodup_map_on {α β : Type} (xs : List α) (f : α → β)
    (hn : xs.Nodup)
    (hi : ∀ x ∈ xs, ∀ y ∈ xs, f x = f y → x = y) :
    (xs.map f).Nodup := by
  induction xs with
  | nil => simp
  | cons a xs ih =>
    obtain ⟨ha, hn'⟩ := List.nodup_cons.mp hn
    simp only [List.map_cons, List.nodup_cons]
    constructor
    · intro hm
      obtain ⟨x, hx, he⟩ := List.mem_map.mp hm
      have hxa := hi x (by simp [hx]) a (by simp) he
      exact ha (hxa ▸ hx)
    · exact ih hn' (fun x hx y hy => hi x (by simp [hx]) y (by simp [hy]))

/-- A bounded integer interval has exactly the required covering capacity. -/
theorem integer_interval_capacity (xs : List Int) (lo hi : Int)
    (hn : xs.Nodup) (hr : ∀ x ∈ xs, lo ≤ x ∧ x ≤ hi) :
    xs.length ≤ (hi - lo + 1).toNat := by
  let ys := (List.range (hi-lo+1).toNat).map (fun n : Nat => lo + (n : Int))
  have hs : xs ⊆ ys := by
    intro x hx
    obtain ⟨hl, hu⟩ := hr x hx
    apply List.mem_map.mpr
    refine ⟨(x-lo).toNat, List.mem_range.mpr ?_, ?_⟩ <;> omega
  simpa [ys] using nodup_length_le_cover xs ys hn hs

/-- The exact signed code is (anchor, positive endpoint, denominator). -/
abbrev Word := Int × Int × Int

def value (w : Word) : Int := w.1 + w.2.1 - w.2.2

def Valid (A : Int → Prop) (R : Int) (w : Word) : Prop :=
  A w.1 ∧ A w.2.1 ∧ A w.2.2 ∧
  w.1 < w.2.1 ∧ w.1 < w.2.2 ∧ w.2.1 ≠ w.2.2 ∧
  R < w.2.1 ∧ R < w.2.2

def InShadow (A : Int → Prop) (R z : Int) : Prop :=
  ∃ a b c : Int, A a ∧ A b ∧ A c ∧ a ≤ R ∧ b ≤ R ∧ c ≤ R ∧
    z = a + b - c

/-- Finite moving-prefix transport capacity, with the old shadow charged once.
The word list can enumerate either sign and arbitrary varying anchor sets.
No counting or injectivity premise on the images is assumed. -/
theorem moving_prefix_capacity {A : Int → Prop} (h : B3 A)
    (R lo hi : Int) (ws : List Word) (old : List Int)
    (hw : ws.Nodup) (ho : old.Nodup)
    (hv : ∀ w ∈ ws, Valid A R w)
    (hs : ∀ z ∈ old, InShadow A R z)
    (hr : ∀ w ∈ ws, lo ≤ value w ∧ value w ≤ hi)
    (hor : ∀ z ∈ old, lo ≤ z ∧ z ≤ hi) :
    old.length + ws.length ≤ (hi-lo+1).toNat := by
  have hmap : (ws.map value).Nodup := by
    apply nodup_map_on ws value hw
    intro x hx y hy heq
    obtain ⟨hp, hu, hd, hpu, hpd, hud, _, _⟩ := hv x hx
    obtain ⟨hq, hx', hy', hqx, hqy, hxy, _, _⟩ := hv y hy
    obtain ⟨h1,h2,h3⟩ := moving_prefix_injective h hp hu hd hq hx' hy'
      hpu hpd hud hqx hqy hxy heq
    exact Prod.ext h1 (Prod.ext h2 h3)
  have hdis : ∀ a ∈ old, ∀ b ∈ ws.map value, a ≠ b := by
    intro a ha b hb he
    obtain ⟨x,hx,hxb⟩ := List.mem_map.mp hb
    obtain ⟨p,q,c,hp,hq,hc,_,_,hcR,hac⟩ := hs a ha
    obtain ⟨hw1,hw2,hw3,_,hpd,hud,_,hdR⟩ := hv x hx
    have bad : value x = p+q-c := hxb.trans (he.symm.trans hac)
    exact old_shadow_exclusion h hw1 hw2 hw3 hp hq hc
      (by omega) hud hdR hcR bad
  have hn := List.nodup_append.mpr ⟨ho,hmap,hdis⟩
  have hcap := integer_interval_capacity (old ++ ws.map value) lo hi hn (by
    intro z hz
    rcases List.mem_append.mp hz with hz | hz
    · exact hor z hz
    · obtain ⟨x,hx,he⟩ := List.mem_map.mp hz
      rw [← he]
      exact hr x hx)
  simpa using hcap

#print axioms nodup_length_le_cover
#print axioms integer_interval_capacity
#print axioms moving_prefix_capacity
end GCLErdos41.MovingPrefix

namespace GCLErdos41.MovingPrefix

/-- A tag distinguishes the only possible swap of positive summands. -/
def taggedValue (w : Word) : Int × Bool := (value w, decide (w.1 ≤ w.2.1))

theorem tagged_injective {A : Int → Prop} (h : B3 A)
    {x y : Word} (hp : A x.1) (hu : A x.2.1) (hv : A x.2.2)
    (hq : A y.1) (hx : A y.2.1) (hy : A y.2.2)
    (hpx : x.1 ≠ x.2.2) (hux : x.2.1 ≠ x.2.2)
    (hqy : y.1 ≠ y.2.2) (hxy : y.2.1 ≠ y.2.2)
    (he : taggedValue x = taggedValue y) : x = y := by
  have heq := congrArg Prod.fst he
  have ht := congrArg Prod.snd he
  obtain ⟨hd,hs⟩ := signed_unique h hp hu hv hq hx hy
    (Ne.symm hpx) (Ne.symm hux) (Ne.symm hqy) (Ne.symm hxy) heq
  rcases hs with ⟨h1,h2⟩ | ⟨h1,h2⟩
  · exact Prod.ext h1 (Prod.ext h2 hd)
  · have htag : decide (x.1 ≤ x.2.1) = decide (y.1 ≤ y.2.1) := ht
    have hsame : x.1 = y.1 := by
      by_cases hle : x.1 ≤ x.2.1
      · have hle' : y.1 ≤ y.2.1 := by simpa [hle] using htag.symm
        omega
      · have hle' : ¬ y.1 ≤ y.2.1 := by simpa [hle] using htag.symm
        omega
    exact Prod.ext hsame (Prod.ext (by omega) hd)

/-- Capacity of a finite interval with two possible tags per integer. -/
theorem tagged_interval_capacity (xs : List (Int × Bool)) (lo hi : Int)
    (hn : xs.Nodup) (hr : ∀ x ∈ xs, lo ≤ x.1 ∧ x.1 ≤ hi) :
    xs.length ≤ 2 * (hi-lo+1).toNat := by
  let ys := (List.range (hi-lo+1).toNat).map (fun n : Nat => lo + (n : Int))
  let zs := ys.flatMap (fun x => [(x,false),(x,true)])
  have hs : xs ⊆ zs := by
    intro x hx
    obtain ⟨hl,hu⟩ := hr x hx
    have hm : x.1 ∈ ys := by
      apply List.mem_map.mpr
      refine ⟨(x.1-lo).toNat, List.mem_range.mpr ?_, ?_⟩ <;> omega
    apply List.mem_flatMap.mpr
    refine ⟨x.1,hm,?_⟩
    rcases x with ⟨a,b⟩
    cases b <;> simp
  have hcap := nodup_length_le_cover xs zs hn hs
  have hlen : zs.length = 2 * ys.length := by
    simp only [zs, List.length_flatMap, List.length_cons, List.length_nil]
    induction ys with
    | nil => simp
    | cons a as ih => simp only [List.map_cons, List.sum_cons, List.length_cons]; omega
  rw [hlen] at hcap
  simpa [ys] using hcap

/-- General twofold capacity, without assuming disjoint anchor and endpoint sets. -/
theorem arbitrary_anchor_capacity {A : Int → Prop} (h : B3 A)
    (ws : List Word) (lo hi : Int) (hw : ws.Nodup)
    (hv : ∀ w ∈ ws, A w.1 ∧ A w.2.1 ∧ A w.2.2 ∧
      w.1 ≠ w.2.2 ∧ w.2.1 ≠ w.2.2)
    (hr : ∀ w ∈ ws, lo ≤ value w ∧ value w ≤ hi) :
    ws.length ≤ 2 * (hi-lo+1).toNat := by
  have hn : (ws.map taggedValue).Nodup := by
    apply nodup_map_on ws taggedValue hw
    intro x hx y hy eq
    obtain ⟨hp,hu,hv',hpx,hux⟩ := hv x hx
    obtain ⟨hq,hx',hy',hqy,hxy⟩ := hv y hy
    exact tagged_injective h hp hu hv' hq hx' hy' hpx hux hqy hxy eq
  have hc := tagged_interval_capacity (ws.map taggedValue) lo hi hn (by
    intro x hx
    obtain ⟨w,hm,he⟩ := List.mem_map.mp hx
    rw [← he]
    exact hr w hm)
  simpa using hc

#print axioms tagged_injective
#print axioms arbitrary_anchor_capacity
end GCLErdos41.MovingPrefix

namespace GCLErdos41.MovingPrefix

def anchorWords (P : List Int) (e : Int × Int) : List Word :=
  (P.erase e.2).map (fun p => (p,e.1,e.2))

def allWords (P : List Int) (E : List (Int × Int)) : List Word :=
  E.flatMap (anchorWords P)

theorem mem_anchorWords {P : List Int} {e : Int × Int} {w : Word}
    (hn : P.Nodup) (hm : w ∈ anchorWords P e) :
    w.1 ∈ P ∧ w.1 ≠ e.2 ∧ w.2 = e := by
  obtain ⟨p,hp,he⟩ := List.mem_map.mp hm
  obtain ⟨hne,hmem⟩ := hn.mem_erase_iff.mp hp
  subst w
  exact ⟨hmem,hne,rfl⟩

theorem anchorWords_nodup (P : List Int) (e : Int × Int) (hn : P.Nodup) :
    (anchorWords P e).Nodup := by
  apply nodup_map_on _ _ (hn.erase e.2)
  intro x hx y hy he
  exact congrArg Prod.fst he

theorem allWords_nodup (P : List Int) (E : List (Int × Int))
    (hp : P.Nodup) (he : E.Nodup) : (allWords P E).Nodup := by
  induction E with
  | nil => simp [allWords]
  | cons e es ih =>
    obtain ⟨hne,hn⟩ := List.nodup_cons.mp he
    simp only [allWords, List.flatMap_cons, List.nodup_append]
    refine ⟨anchorWords_nodup P e hp, ih hn, ?_⟩
    intro a ha b hb eq
    obtain ⟨f,hf,hb'⟩ := List.mem_flatMap.mp hb
    have ha' := (mem_anchorWords hp ha).2.2
    have hb'' := (mem_anchorWords hp hb').2.2
    exact hne (by rw [← ha',eq,hb'']; exact hf)

theorem allWords_length_lower (P : List Int) (E : List (Int × Int)) :
    (P.length-1)*E.length ≤ (allWords P E).length := by
  induction E with
  | nil => simp [allWords]
  | cons e es ih =>
    have hlen := List.le_length_erase (a := e.2) (l := P)
    simp only [allWords, List.flatMap_cons, List.length_append, anchorWords,
      List.length_map, List.length_cons, Nat.mul_succ] at *
    omega

/-- The paper's arbitrary-anchor inequality, for any finite collection of
distinct ordered endpoint pairs. The cancellation exclusion is constructed,
not assumed as an input bound. -/
theorem difference_interval_bound {A : Int → Prop} (h : B3 A)
    (P : List Int) (E : List (Int × Int)) (lo hi t H : Int)
    (hp : P.Nodup) (he : E.Nodup)
    (ha : ∀ p ∈ P, A p ∧ lo ≤ p ∧ p ≤ hi)
    (hb : ∀ e ∈ E, A e.1 ∧ A e.2 ∧ e.2 < e.1 ∧
      t ≤ e.1-e.2 ∧ e.1-e.2 ≤ t+H) :
    (P.length-1)*E.length ≤ 2*(hi-lo+H+1).toNat := by
  have hcap := arbitrary_anchor_capacity h (allWords P E) (lo+t) (hi+t+H)
    (allWords_nodup P E hp he) (by
      intro w hw
      obtain ⟨e,he',hm⟩ := List.mem_flatMap.mp hw
      obtain ⟨hp',hne,hw'⟩ := mem_anchorWords hp hm
      obtain ⟨hx,hy,hyx,_,_⟩ := hb e he'
      rw [hw']
      exact ⟨(ha w.1 hp').1,hx,hy,hne,by omega⟩)
    (by
      intro w hw
      obtain ⟨e,he',hm⟩ := List.mem_flatMap.mp hw
      obtain ⟨hp',_,hw'⟩ := mem_anchorWords hp hm
      obtain ⟨_,hl,hu⟩ := ha w.1 hp'
      obtain ⟨_,_,_,hd,hd'⟩ := hb e he'
      simp only [value, hw']
      omega)
  have hnorm : hi+t+H-(lo+t)+1 = hi-lo+H+1 := by omega
  rw [hnorm] at hcap
  exact Nat.le_trans (allWords_length_lower P E) hcap

/-- Distinct positive differences have unique ordered endpoint pairs. -/
theorem positive_difference_unique {A : Int → Prop} (h : B3 A)
    {x y u v : Int} (hx : A x) (hy : A y) (hu : A u) (hv : A v)
    (hxy : y < x) (huv : v < u) (he : x-y = u-v) :
    x = u ∧ y = v := by
  have eq : x+v+x = u+y+x := by omega
  rcases h x v x u y x hx hv hx hu hy hx eq with
    h1 | h2 | h3 | h4 | h5 | h6 <;> omega

#print axioms difference_interval_bound
#print axioms positive_difference_unique
end GCLErdos41.MovingPrefix

namespace GCLErdos41.MovingPrefix

/-- Cubed form of the uniform global density bound, avoiding floating-point
roots.  If c=a/b and n-1 >= (c/2) H^(1/3), expressed exactly in integers,
then |D| <= (8/c) H^(2/3), expressed by cubing both sides. -/
theorem uniform_difference_cubed {A : Int → Prop} (h : B3 A)
    (P : List Int) (E : List (Int × Int)) (H a b : Nat) (t : Int)
    (hH : 0 < H) (hp : P.Nodup) (he : E.Nodup)
    (ha : ∀ p ∈ P, A p ∧ 1 ≤ p ∧ p ≤ (H : Int))
    (hb : ∀ e ∈ E, A e.1 ∧ A e.2 ∧ e.2 < e.1 ∧
      t ≤ e.1-e.2 ∧ e.1-e.2 ≤ t+(H : Int))
    (hdensity : a^3 * H ≤ (2*b*(P.length-1))^3) :
    a^3 * E.length^3 ≤ (8*b)^3 * H^2 := by
  have hc := difference_interval_bound h P E 1 (H : Int) t (H : Int) hp he ha hb
  have hz : ((H : Int)-1+(H : Int)+1).toNat = 2*H := by omega
  rw [hz] at hc
  have h4 : (P.length-1)*E.length ≤ 4*H := by omega
  have h8 : 2*b*((P.length-1)*E.length) ≤ 2*b*(4*H) :=
    Nat.mul_le_mul_left _ h4
  have hpow := Nat.pow_le_pow_left h8 3
  have hleft : a^3*H*E.length^3 ≤ (2*b*(P.length-1))^3*E.length^3 :=
    Nat.mul_le_mul_right _ hdensity
  have hmid : (2*b*(P.length-1))^3*E.length^3 =
      (2*b*((P.length-1)*E.length))^3 := by
    rw [← Nat.mul_pow, Nat.mul_assoc]
  have hright : (2*b*(4*H))^3 = (8*b)^3*H^2*H := by
    have h1 : 2*b*(4*H) = (8*b)*H := by
      rw [← Nat.mul_assoc]
      congr 1
      calc
        2*b*4 = 2*4*b := by ac_rfl
        _ = 8*b := rfl
    rw [h1, Nat.mul_pow]
    have h2 : H^3 = H^2*H := rfl
    rw [h2, ← Nat.mul_assoc]
  have hchain := Nat.le_trans (Nat.le_trans hleft (Nat.le_of_eq hmid)) hpow
  rw [hright] at hchain
  have hperm : a^3*E.length^3*H = a^3*H*E.length^3 := by ac_rfl
  rw [← hperm] at hchain
  exact Nat.le_of_mul_le_mul_right hchain hH

#print axioms uniform_difference_cubed
end GCLErdos41.MovingPrefix

namespace GCLErdos41.MovingPrefix

theorem perm_sum_int {xs ys : List Int} (h : xs.Perm ys) : xs.sum = ys.sum := by
  induction h with
  | nil => rfl
  | cons a h ih => simp [List.sum_cons, ih]
  | swap a b l => simp only [List.sum_cons]; omega
  | trans h1 h2 ih1 ih2 => exact ih1.trans ih2

theorem sorted_sum_lower (xs : List Int) (lo : Int)
    (hs : xs.Pairwise (· < ·)) (hl : ∀ x ∈ xs, lo ≤ x) :
    2*xs.sum ≥ (xs.length : Int)*(2*lo+(xs.length : Int)-1) := by
  induction xs generalizing lo with
  | nil => simp
  | cons a as ih =>
    obtain ⟨hhead,htail⟩ := List.pairwise_cons.mp hs
    have ha := hl a (by simp)
    have htailLo : ∀ x ∈ as, lo+1 ≤ x := by
      intro x hx
      have hax := hhead x hx
      omega
    have hb := ih (lo+1) htail htailLo
    simp only [List.sum_cons, List.length_cons]
    grind

/-- First moment of any duplicate-free positive integer list. -/
theorem positive_sum_lower (xs : List Int) (hn : xs.Nodup)
    (hp : ∀ x ∈ xs, 1 ≤ x) :
    (xs.length : Int)*((xs.length : Int)+1) ≤ 2*xs.sum := by
  let ys := xs.mergeSort (fun a b => decide (a ≤ b))
  have hperm : ys.Perm xs := List.mergeSort_perm _ _
  have hn' : ys.Nodup := hperm.nodup_iff.mpr hn
  have hs : ys.Pairwise (fun a b => decide (a ≤ b) = true) :=
    List.pairwise_mergeSort (by intro a b c hab hbc; simp_all; omega)
      (by intro a b; simp; omega) xs
  have strengthen (zs : List Int) (hnz : zs.Nodup)
      (hsz : zs.Pairwise (fun a b => decide (a ≤ b) = true)) :
      zs.Pairwise (· < ·) := by
    induction zs with
    | nil => simp
    | cons a as ih =>
      obtain ⟨ha,hn''⟩ := List.nodup_cons.mp hnz
      obtain ⟨hle,ht⟩ := List.pairwise_cons.mp hsz
      apply List.pairwise_cons.mpr
      refine ⟨?_,?_⟩
      · intro b hb
        have hab := hle b hb
        have hne : a ≠ b := by intro he; subst b; exact ha hb
        simp at hab
        omega
      · exact ih hn'' ht
  have hlt := strengthen ys hn' hs
  have hlow := sorted_sum_lower ys 1 hlt (fun x hx => hp x (hperm.mem_iff.mp hx))
  rw [hperm.length_eq, perm_sum_int hperm] at hlow
  grind

#print axioms positive_sum_lower
end GCLErdos41.MovingPrefix

namespace GCLErdos41.MovingPrefix

/-- The two summation operations in the rank-moment proof. -/
theorem sum_shift (xs : List Int) (c : Int) :
    (xs.map (fun x => x+c)).sum = xs.sum + (xs.length : Int)*c := by
  induction xs with
  | nil => simp
  | cons a as ih =>
    simp only [List.map_cons, List.sum_cons, List.length_cons, ih]
    grind

theorem sum_value_anchor (P : List Int) (e : Int × Int)
    (hn : e.2 ∉ P) :
    ((anchorWords P e).map value).sum =
      P.sum + (P.length : Int)*(e.1-e.2) := by
  have herase : P.erase e.2 = P := List.erase_of_not_mem hn
  rw [anchorWords,herase,List.map_map]
  change (P.map (fun p => p+e.1-e.2)).sum = _
  have he : (fun p : Int => p+e.1-e.2) = (fun p : Int => p+(e.1-e.2)) := by
    funext p
    omega
  rw [he,sum_shift]

theorem sum_allWords (P : List Int) (E : List (Int × Int))
    (hn : ∀ e ∈ E, e.2 ∉ P) :
    ((allWords P E).map value).sum =
      (E.length : Int)*P.sum + (P.length : Int)*(E.map (fun e => e.1-e.2)).sum := by
  induction E with
  | nil => simp [allWords]
  | cons e es ih =>
    have he := hn e (by simp)
    have hs := ih (fun f hf => hn f (by simp [hf]))
    simp only [allWords, List.flatMap_cons, List.map_append,List.sum_append,
      List.map_cons,List.sum_cons,List.length_cons] at *
    rw [sum_value_anchor P e he,hs]
    grind

theorem allWords_length_exact (P : List Int) (E : List (Int × Int))
    (hn : ∀ e ∈ E, e.2 ∉ P) :
    (allWords P E).length = P.length*E.length := by
  induction E with
  | nil => simp [allWords]
  | cons e es ih =>
    have he := List.erase_of_not_mem (hn e (by simp))
    have ht := ih (fun f hf => hn f (by simp [hf]))
    simp only [allWords,List.flatMap_cons,List.length_append,anchorWords,List.length_map,
      List.length_cons,Nat.mul_succ] at *
    rw [he]
    omega

/-- General common-prefix first moment, before the telescoping estimate.
The list E contains the genuine retained ordered endpoint pairs, not just
their asserted number or a supplied distinctness premise on the signed images. -/
theorem ranked_first_moment {A : Int → Prop} (h : B3 A)
    (P : List Int) (E : List (Int × Int)) (hp : P.Nodup) (he : E.Nodup)
    (ha : ∀ p ∈ P, A p ∧ 0 ≤ p)
    (hb : ∀ e ∈ E, A e.1 ∧ A e.2 ∧ e.2 < e.1 ∧ e.1 ∉ P ∧ e.2 ∉ P) :
    ((P.length : Int)*(E.length : Int))*((P.length : Int)*(E.length : Int)+1)
      ≤ 2*((E.length : Int)*P.sum+(P.length : Int)*(E.map (fun e => e.1-e.2)).sum) := by
  have hn := allWords_nodup P E hp he
  have hmap : ((allWords P E).map value).Nodup := by
    apply nodup_map_on _ _ hn
    intro x hx y hy eq
    obtain ⟨e,he',hme⟩ := List.mem_flatMap.mp hx
    obtain ⟨f,hf',hmf⟩ := List.mem_flatMap.mp hy
    obtain ⟨hpx,hneX,hxe⟩ := mem_anchorWords hp hme
    obtain ⟨hpy,hneY,hyf⟩ := mem_anchorWords hp hmf
    obtain ⟨he1,he2,heord,heout1,heout2⟩ := hb e he'
    obtain ⟨hf1,hf2,hford,hfout1,hfout2⟩ := hb f hf'
    have eq' : x.1+e.1-e.2 = y.1+f.1-f.2 := by
      simpa only [value,hxe,hyf] using eq
    obtain ⟨hden,hs⟩ := signed_unique h (ha _ hpx).1 he1 he2 (ha _ hpy).1 hf1 hf2
      (Ne.symm hneX) (by omega) (Ne.symm hneY) (by omega) eq'
    have hfirst : x.1 = y.1 ∧ e.1 = f.1 := by
      rcases hs with hsame | hswap
      · exact hsame
      · exact False.elim (hfout1 (hswap.1 ▸ hpx))
    exact Prod.ext hfirst.1 (by rw [hxe,hyf]; exact Prod.ext hfirst.2 hden)
  have hpos : ∀ v ∈ (allWords P E).map value, 1 ≤ v := by
    intro v hv
    obtain ⟨w,hw,heq⟩ := List.mem_map.mp hv
    obtain ⟨e,he',hm⟩ := List.mem_flatMap.mp hw
    obtain ⟨hmem,_,hwe⟩ := mem_anchorWords hp hm
    have hp0 := (ha _ hmem).2
    have hord := (hb _ he').2.2.1
    rw [← heq]
    simp only [value,hwe]
    omega
  have hnot : ∀ e ∈ E, e.2 ∉ P := fun e he' => (hb e he').2.2.2.2
  have hbound := positive_sum_lower _ hmap hpos
  rw [List.length_map,allWords_length_exact P E hnot,sum_allWords P E hnot] at hbound
  grind

#print axioms ranked_first_moment
end GCLErdos41.MovingPrefix

namespace GCLErdos41.MovingPrefix

def interval (lo hi : Int) : List Int :=
  (List.range (hi-lo+1).toNat).map (fun n : Nat => lo + (n : Int))

theorem interval_nodup (lo hi : Int) : (interval lo hi).Nodup := by
  apply nodup_map_on _ _ List.nodup_range
  intro x hx y hy he
  omega

theorem mem_interval {lo hi x : Int} : x ∈ interval lo hi ↔ lo ≤ x ∧ x ≤ hi := by
  constructor
  · intro h
    obtain ⟨n,hn,he⟩ := List.mem_map.mp h
    have hn' := List.mem_range.mp hn
    omega
  · intro h
    apply List.mem_map.mpr
    refine ⟨(x-lo).toNat, List.mem_range.mpr ?_, ?_⟩ <;> omega

def HasDifference (A : Int → Prop) (d : Int) : Prop :=
  ∃ e : Int × Int, A e.1 ∧ A e.2 ∧ e.2 < e.1 ∧ e.1-e.2=d

noncomputable def prefixSet (A : Int → Prop) (H : Nat) : List Int :=
  (interval 1 (H : Int)).filter (fun p => @decide (A p) (Classical.propDecidable _))

noncomputable def differences (A : Int → Prop) (lo hi : Int) : List Int :=
  (interval lo hi).filter (fun d => @decide (HasDifference A d) (Classical.propDecidable _))

theorem prefix_nodup (A : Int → Prop) (H : Nat) : (prefixSet A H).Nodup :=
  List.Nodup.sublist List.filter_sublist (interval_nodup _ _)

theorem differences_nodup (A : Int → Prop) (lo hi : Int) :
    (differences A lo hi).Nodup :=
  List.Nodup.sublist List.filter_sublist (interval_nodup _ _)

theorem mem_prefix {A : Int → Prop} {H : Nat} {p : Int} :
    p ∈ prefixSet A H ↔ A p ∧ 1 ≤ p ∧ p ≤ (H : Int) := by
  classical
  simp only [prefixSet,List.mem_filter,mem_interval,decide_eq_true_eq]
  grind

theorem mem_differences {A : Int → Prop} {lo hi d : Int} :
    d ∈ differences A lo hi ↔ HasDifference A d ∧ lo ≤ d ∧ d ≤ hi := by
  classical
  simp only [differences,List.mem_filter,mem_interval,decide_eq_true_eq]
  grind

noncomputable def choosePair (A : Int → Prop) (d : Int) : Int × Int :=
  @dite _ (HasDifference A d) (Classical.propDecidable _)
    (fun h => Classical.choose h) (fun _ => (0,0))

theorem choosePair_spec {A : Int → Prop} {d : Int} (h : HasDifference A d) :
    A (choosePair A d).1 ∧ A (choosePair A d).2 ∧
    (choosePair A d).2 < (choosePair A d).1 ∧
    (choosePair A d).1-(choosePair A d).2 = d := by
  classical
  simpa only [choosePair,dif_pos h] using Classical.choose_spec h

/-- Uniform inequality on the actual set of all positive difference values
in a finite interval, rather than a merely selected list of pairs. -/
theorem full_difference_cubed {A : Int → Prop} (h : B3 A)
    (H a b : Nat) (t : Int) (hH : 0 < H)
    (hd : a^3*H ≤ (2*b*((prefixSet A H).length-1))^3) :
    a^3*(differences A t (t+(H : Int))).length^3 ≤ (8*b)^3*H^2 := by
  let ds := differences A t (t+(H : Int))
  let es := ds.map (choosePair A)
  have hen : es.Nodup := by
    apply nodup_map_on _ _ (differences_nodup _ _ _)
    intro x hx y hy he
    have h1 := (choosePair_spec (mem_differences.mp hx).1).2.2.2
    have h2 := (choosePair_spec (mem_differences.mp hy).1).2.2.2
    rw [he] at h1
    exact h1.symm.trans h2
  have heb : ∀ e ∈ es, A e.1 ∧ A e.2 ∧ e.2 < e.1 ∧
      t ≤ e.1-e.2 ∧ e.1-e.2 ≤ t+(H : Int) := by
    intro e he
    obtain ⟨d,hd',he'⟩ := List.mem_map.mp he
    obtain ⟨hd'',hl,hu⟩ := mem_differences.mp hd'
    obtain ⟨ha,hb,hord,heq⟩ := choosePair_spec hd''
    subst e
    exact ⟨ha,hb,hord,by omega,by omega⟩
  have hc := uniform_difference_cubed h (prefixSet A H) es H a b t hH
    (prefix_nodup _ _) hen (fun p hp => mem_prefix.mp hp) heb hd
  simpa [es,ds] using hc

/-- Persistent rational critical-density assumption, expressed without real roots. -/
def Persistent (A : Int → Prop) (a b N₀ : Nat) : Prop :=
  ∀ H : Nat, N₀ ≤ H → a^3*H ≤ b^3*(prefixSet A H).length^3

/-- Eventual uniform upper bound over the entire infinite difference set.
This theorem includes the eventual threshold and the full enumeration bridge. -/
theorem persistent_uniform_upper {A : Int → Prop} (h : B3 A)
    (a b N₀ : Nat) (ha : 0 < a) (hd : Persistent A a b N₀) :
    ∀ H : Nat, max N₀ (b^3+1) ≤ H → ∀ t : Int,
      a^3*(differences A t (t+(H : Int))).length^3 ≤ (8*b)^3*H^2 := by
  intro H hH t
  have hH0 : N₀ ≤ H := Nat.le_trans (Nat.le_max_left _ _) hH
  have hbH : b^3 < H := by
    have hh := Nat.le_trans (Nat.le_max_right N₀ (b^3+1)) hH
    omega
  have h1 := hd H hH0
  let n := (prefixSet A H).length
  have hn : 2 ≤ n := by
    apply Classical.byContradiction
    intro hlt
    have hn' : n ≤ 1 := by omega
    have hn3 := Nat.pow_le_pow_left hn' 3
    have h2 : b^3*n^3 ≤ b^3 := by
      simpa using Nat.mul_le_mul_left (b^3) hn3
    have h3 : H ≤ a^3*H := Nat.le_mul_of_pos_left _ (Nat.pow_pos ha)
    exact (Nat.not_le_of_lt hbH) (Nat.le_trans h3 (Nat.le_trans h1 h2))
  have h2 : n ≤ 2*(n-1) := by omega
  have h3 := Nat.mul_le_mul_left b h2
  have h4 : b*n ≤ 2*b*(n-1) := by
    calc
      b*n ≤ b*(2*(n-1)) := h3
      _ = 2*b*(n-1) := by ac_rfl
  have h5 := Nat.pow_le_pow_left h4 3
  rw [Nat.mul_pow] at h5
  exact full_difference_cubed h H a b t (by omega) (Nat.le_trans h1 h5)

#print axioms full_difference_cubed
#print axioms persistent_uniform_upper
end GCLErdos41.MovingPrefix

namespace GCLErdos41.MovingPrefix

/-- Both signs of each retained tail difference, with every prefix anchor. -/
def signedPairs (E : List (Int × Int)) : List (Int × Int) :=
  E ++ E.map (fun e => (e.2,e.1))

theorem signedPairs_nodup (E : List (Int × Int)) (hn : E.Nodup)
    (ho : ∀ e ∈ E, e.2 < e.1) : (signedPairs E).Nodup := by
  apply List.nodup_append.mpr
  refine ⟨hn, nodup_map_on _ _ hn ?_, ?_⟩
  · intro x hx y hy eq
    exact Prod.ext (congrArg Prod.snd eq) (congrArg Prod.fst eq)
  · intro x hx y hy eq
    obtain ⟨z,hz,he⟩ := List.mem_map.mp hy
    have hx' := ho x hx
    have hz' := ho z hz
    have h1 := congrArg Prod.fst (eq.trans he.symm)
    have h2 := congrArg Prod.snd (eq.trans he.symm)
    simp at h1 h2
    omega

theorem tail_capacity {A : Int → Prop} (h : B3 A)
    (P : List Int) (E : List (Int × Int)) (old : List Int) (lo R H : Int)
    (hp : P.Nodup) (he : E.Nodup) (ho : old.Nodup)
    (ha : ∀ p ∈ P, A p ∧ lo ≤ p ∧ p ≤ R)
    (hb : ∀ e ∈ E, A e.1 ∧ A e.2 ∧ R < e.2 ∧ e.2 < e.1 ∧ e.1-e.2 ≤ H)
    (hs : ∀ z ∈ old, ∃ a b c : Int, A a ∧ A b ∧ A c ∧
      lo ≤ a ∧ a ≤ R ∧ lo ≤ b ∧ b ≤ R ∧ lo ≤ c ∧ c ≤ R ∧ z = a+b-c)
    (hH : R-lo ≤ H) :
    old.length + 2*P.length*E.length ≤ (R-lo+2*H+1).toNat := by
  let F := signedPairs E
  have hf : F.Nodup := signedPairs_nodup E he (fun e hm => (hb e hm).2.2.2.1)
  have hF : ∀ e ∈ F, A e.1 ∧ A e.2 ∧ R < e.1 ∧ R < e.2 ∧
      e.1 ≠ e.2 ∧ -H ≤ e.1-e.2 ∧ e.1-e.2 ≤ H := by
    intro e hm
    rcases List.mem_append.mp hm with he' | he'
    · obtain ⟨hx,hy,hyR,hyx,hd⟩ := hb e he'
      exact ⟨hx,hy,by omega,hyR,by omega,by omega,hd⟩
    · obtain ⟨f,hf',heq⟩ := List.mem_map.mp he'
      obtain ⟨hx,hy,hyR,hyx,hd⟩ := hb f hf'
      subst e
      exact ⟨hy,hx,hyR,by omega,by omega,by omega,by omega⟩
  have hnot : ∀ e ∈ F, e.2 ∉ P := by
    intro e he' hm
    have hp' := (ha e.2 hm).2.2
    have heR := (hF e he').2.2.2.1
    omega
  have hcap := moving_prefix_capacity h R (lo-H) (R+H) (allWords P F) old
    (allWords_nodup P F hp hf) ho (by
      intro w hw
      obtain ⟨e,he',hm⟩ := List.mem_flatMap.mp hw
      obtain ⟨hp',_,hwe⟩ := mem_anchorWords hp hm
      obtain ⟨hpa,_,hpr⟩ := ha w.1 hp'
      obtain ⟨hx,hy,hxr,hyr,hne,_,_⟩ := hF e he'
      rw [Valid,hwe]
      exact ⟨hpa,hx,hy,by omega,by omega,hne,hxr,hyr⟩)
    (by
      intro z hz
      obtain ⟨a,b,c,ha',hb',hc',_,har,_,hbr,_,hcr,heq⟩ := hs z hz
      exact ⟨a,b,c,ha',hb',hc',har,hbr,hcr,heq⟩)
    (by
      intro w hw
      obtain ⟨e,he',hm⟩ := List.mem_flatMap.mp hw
      obtain ⟨hp',_,hwe⟩ := mem_anchorWords hp hm
      obtain ⟨_,hl,hu⟩ := ha w.1 hp'
      obtain ⟨_,_,_,_,_,hd,hd'⟩ := hF e he'
      simp only [value,hwe]
      omega)
    (by
      intro z hz
      obtain ⟨a,b,c,_,_,_,hal,har,hbl,hbr,hcl,hcr,heq⟩ := hs z hz
      omega)
  rw [allWords_length_exact P F hnot] at hcap
  have hlen : F.length = 2*E.length := by simp [F,signedPairs]; omega
  rw [hlen] at hcap
  have hz : R+H-(lo-H)+1=R-lo+2*H+1 := by omega
  rw [hz] at hcap
  simpa only [Nat.mul_assoc,Nat.mul_comm,Nat.mul_left_comm] using hcap

#print axioms tail_capacity
end GCLErdos41.MovingPrefix

namespace GCLErdos41.MovingPrefix

/-- Fixed index separation h: take each pair (upper,lower) exactly once. -/
def rankPairs (xs : List Int) (h : Nat) : List (Int × Int) :=
  (xs.drop h).zip xs

theorem rankPairs_length (xs : List Int) (h : Nat) :
    (rankPairs xs h).length = xs.length-h := by
  simp [rankPairs,List.length_zip,Nat.min_eq_left (Nat.sub_le _ _)]

theorem zip_diff_sum (xs ys : List Int) (h : xs.length ≤ ys.length) :
    ((xs.zip ys).map (fun e => e.1-e.2)).sum =
      xs.sum-(ys.take xs.length).sum := by
  induction xs generalizing ys with
  | nil => simp
  | cons x xs ih =>
    cases ys with
    | nil => simp at h
    | cons y ys =>
      have ht : xs.length ≤ ys.length := by simpa using h
      simp only [List.zip_cons_cons,List.map_cons,List.sum_cons,List.length_cons,
        List.take_succ_cons,ih ys ht]
      omega

theorem list_sum_bounds (xs : List Int) (lo hi : Int)
    (h : ∀ x ∈ xs, lo ≤ x ∧ x ≤ hi) :
    (xs.length : Int)*lo ≤ xs.sum ∧ xs.sum ≤ (xs.length : Int)*hi := by
  induction xs with
  | nil => simp
  | cons a as ih =>
    obtain ⟨ha,hb⟩ := h a (by simp)
    obtain ⟨hc,hd⟩ := ih (fun x hx => h x (by simp [hx]))
    simp only [List.length_cons,List.sum_cons]
    grind

/-- The actual rank-h telescoping identity and its diameter estimate.
No assumption of non-overlap between the first and last h elements. -/
theorem rank_telescope (xs : List Int) (h : Nat) (lo hi : Int)
    (hh : h ≤ xs.length) (hb : ∀ x ∈ xs, lo ≤ x ∧ x ≤ hi) :
    ((rankPairs xs h).map (fun e => e.1-e.2)).sum =
      (xs.drop (xs.length-h)).sum-(xs.take h).sum ∧
    ((rankPairs xs h).map (fun e => e.1-e.2)).sum ≤ (h : Int)*(hi-lo) := by
  have he := zip_diff_sum (xs.drop h) xs (by simp [List.length_drop])
  simp only [List.length_drop] at he
  have h1 := congrArg List.sum (List.take_append_drop h xs)
  have h2 := congrArg List.sum (List.take_append_drop (xs.length-h) xs)
  simp only [List.sum_append] at h1 h2
  have hid : ((rankPairs xs h).map (fun e => e.1-e.2)).sum =
      (xs.drop (xs.length-h)).sum-(xs.take h).sum := by
    unfold rankPairs
    omega
  refine ⟨hid,?_⟩
  rw [hid]
  have hlast := (list_sum_bounds (xs.drop (xs.length-h)) lo hi
    (fun x hm => hb x ((List.drop_sublist _ _).subset hm))).2
  have hfirst := (list_sum_bounds (xs.take h) lo hi
    (fun x hm => hb x ((List.take_sublist _ _).subset hm))).1
  have hl : (xs.drop (xs.length-h)).length = h := by simp [List.length_drop]; omega
  have hf : (xs.take h).length = h := by simp [List.length_take,Nat.min_eq_left hh]
  rw [hl] at hlast
  rw [hf] at hfirst
  grind

def rankedPairs (xs : List Int) : Nat → List (Int × Int)
  | 0 => []
  | r+1 => rankedPairs xs r ++ rankPairs xs (r+1)

theorem ranked_count (xs : List Int) (r : Nat) (hr : r ≤ xs.length) :
    2*(rankedPairs xs r).length+r*(r+1)=2*r*xs.length := by
  induction r with
  | zero => simp [rankedPairs]
  | succ r ih =>
    have h := ih (by omega)
    have he := rankPairs_length xs (r+1)
    simp only [rankedPairs,List.length_append]
    grind

theorem ranked_sum_upper (xs : List Int) (r : Nat) (lo hi : Int)
    (hr : r ≤ xs.length) (hb : ∀ x ∈ xs, lo ≤ x ∧ x ≤ hi) :
    2*((rankedPairs xs r).map (fun e => e.1-e.2)).sum ≤
      (r : Int)*((r : Int)+1)*(hi-lo) := by
  induction r with
  | zero => simp [rankedPairs]
  | succ r ih =>
    have h := ih (by omega)
    have he := (rank_telescope xs (r+1) lo hi hr hb).2
    simp only [rankedPairs,List.map_append,List.sum_append]
    grind

#print axioms rank_telescope
#print axioms ranked_count
#print axioms ranked_sum_upper
end GCLErdos41.MovingPrefix

namespace GCLErdos41.MovingPrefix

theorem rank_mem_indices {xs : List Int} {h : Nat} {e : Int × Int}
    (he : e ∈ rankPairs xs h) :
    ∃ i : Nat, ∃ hi : i < xs.length, ∃ hj : h+i < xs.length,
      e = (xs[h+i],xs[i]) := by
  obtain ⟨i,hm,hval⟩ := List.mem_iff_getElem.mp he
  have hn := rankPairs_length xs h
  have hi : i < xs.length := by omega
  have hj : h+i < xs.length := by omega
  refine ⟨i,hi,hj,?_⟩
  rw [← hval]
  simp only [rankPairs,List.getElem_zip,List.getElem_drop]

theorem sorted_index_unique {xs : List Int} (hs : xs.Pairwise (· < ·))
    (i j : Nat) (hi : i < xs.length) (hj : j < xs.length)
    (he : xs[i] = xs[j]) : i=j := by
  have hp := List.pairwise_iff_getElem.mp hs
  by_cases hlt : i<j
  · have h := hp i j hi hj hlt
    omega
  · by_cases hgt : j<i
    · have h := hp j i hj hi hgt
      omega
    · omega

theorem rankPairs_nodup (xs : List Int) (h : Nat)
    (hs : xs.Pairwise (· < ·)) : (rankPairs xs h).Nodup := by
  apply List.nodup_iff_pairwise_ne.mpr
  apply List.pairwise_iff_getElem.mpr
  intro i j hi hj hlt he
  have hi' : i < xs.length := by rw [rankPairs_length] at hi; omega
  have hj' : j < xs.length := by rw [rankPairs_length] at hj; omega
  have he' : xs[i] = xs[j] := by
    have h2 := congrArg Prod.snd he
    simpa only [rankPairs,List.getElem_zip] using h2
  have heq := sorted_index_unique hs i j hi' hj' he'
  omega

theorem ranked_mem_rank {xs : List Int} {r : Nat} {e : Int × Int}
    (he : e ∈ rankedPairs xs r) :
    ∃ h : Nat, 1 ≤ h ∧ h ≤ r ∧ e ∈ rankPairs xs h := by
  induction r with
  | zero => simp [rankedPairs] at he
  | succ r ih =>
    rcases List.mem_append.mp he with h | h
    · obtain ⟨j,hj,hjr,hm⟩ := ih h
      exact ⟨j,hj,by omega,hm⟩
    · exact ⟨r+1,by omega,by omega,h⟩

theorem rankedPairs_nodup (xs : List Int) (r : Nat)
    (hs : xs.Pairwise (· < ·)) : (rankedPairs xs r).Nodup := by
  induction r with
  | zero => simp [rankedPairs]
  | succ r ih =>
    apply List.nodup_append.mpr
    refine ⟨ih,rankPairs_nodup xs (r+1) hs,?_⟩
    intro e he f hf eq
    obtain ⟨h,hh,hhr,hm⟩ := ranked_mem_rank he
    obtain ⟨i,hi,hhi,hie⟩ := rank_mem_indices hm
    obtain ⟨j,hj,hhj,hjf⟩ := rank_mem_indices hf
    have hpair := hie.symm.trans (eq.trans hjf)
    have h1 := sorted_index_unique hs i j hi hj (congrArg Prod.snd hpair)
    have h2 := sorted_index_unique hs (h+i) (r+1+j) hhi hhj (congrArg Prod.fst hpair)
    omega

theorem ranked_pair_properties {xs : List Int} {r : Nat} {e : Int × Int}
    (hs : xs.Pairwise (· < ·)) (he : e ∈ rankedPairs xs r) :
    e.1 ∈ xs ∧ e.2 ∈ xs ∧ e.2 < e.1 := by
  obtain ⟨h,hh,_,hm⟩ := ranked_mem_rank he
  obtain ⟨i,hi,hj,heq⟩ := rank_mem_indices hm
  rw [heq]
  exact ⟨List.getElem_mem hj,List.getElem_mem hi,
    List.pairwise_iff_getElem.mp hs i (h+i) hi hj (by omega)⟩

/-- Single-block rank-moment inequality, cleared of denominators.
s is constructed from the retained pairs and its exact count is ranked_count. -/
theorem single_block_ranked_bound {A : Int → Prop} (h : B3 A)
    (P Z : List Int) (r : Nat) (lo hi : Int)
    (hp : P.Nodup) (hz : Z.Pairwise (· < ·)) (hr : r ≤ Z.length)
    (ha : ∀ p ∈ P, A p ∧ 0 ≤ p)
    (hb : ∀ z ∈ Z, A z ∧ z ∉ P ∧ lo ≤ z ∧ z ≤ hi) :
    let n := (P.length : Int)
    let s := ((rankedPairs Z r).length : Int)
    n*s*(n*s+1) ≤ 2*s*P.sum+n*(r : Int)*((r : Int)+1)*(hi-lo) := by
  dsimp
  have hfirst := ranked_first_moment h P (rankedPairs Z r) hp
    (rankedPairs_nodup Z r hz) ha (by
      intro e he
      obtain ⟨hx,hy,hord⟩ := ranked_pair_properties hz he
      exact ⟨(hb _ hx).1,(hb _ hy).1,hord,(hb _ hx).2.1,(hb _ hy).2.1⟩)
  have hsum := ranked_sum_upper Z r lo hi hr (fun z hz' => (hb z hz').2.2)
  have hn : 0 ≤ (P.length : Int) := by omega
  have hmul := Int.mul_le_mul_of_nonneg_left hsum hn
  grind

#print axioms rankedPairs_nodup
#print axioms single_block_ranked_bound
end GCLErdos41.MovingPrefix

namespace GCLErdos41.MovingPrefix

structure RankedBlock where
  pts : List Int
  rank : Nat
  lo : Int
  hi : Int

def RankedBlock.edges (b : RankedBlock) := rankedPairs b.pts b.rank
def RankedBlock.budget (b : RankedBlock) : Int :=
  (b.rank : Int)*((b.rank : Int)+1)*(b.hi-b.lo)

def BlockOK (A : Int → Prop) (P : List Int) (b : RankedBlock) : Prop :=
  b.pts.Pairwise (· < ·) ∧ b.rank ≤ b.pts.length ∧
  (∀ z ∈ b.pts, A z ∧ z ∉ P ∧ b.lo ≤ z ∧ z ≤ b.hi)

def BlocksDisjoint (bs : List RankedBlock) : Prop :=
  bs.Pairwise (fun b c => ∀ x ∈ b.pts, x ∉ c.pts)

def blockEdges (bs : List RankedBlock) : List (Int × Int) :=
  bs.flatMap RankedBlock.edges

theorem blocks_edges_nodup {A : Int → Prop} {P : List Int}
    (bs : List RankedBlock) (hok : ∀ b ∈ bs, BlockOK A P b)
    (hdis : BlocksDisjoint bs) : (blockEdges bs).Nodup := by
  induction bs with
  | nil => simp [blockEdges]
  | cons b bs ih =>
    obtain ⟨hb,hsep⟩ := List.pairwise_cons.mp hdis
    have hbo := hok b (by simp)
    have htail : ∀ c ∈ bs, BlockOK A P c := fun c hc => hok c (by simp [hc])
    simp only [blockEdges,List.flatMap_cons,List.nodup_append]
    refine ⟨rankedPairs_nodup b.pts b.rank hbo.1,ih htail hsep,?_⟩
    intro e he f hf heq
    obtain ⟨c,hc,hfc⟩ := List.mem_flatMap.mp hf
    have h1 := (ranked_pair_properties hbo.1 he).1
    have h2 := (ranked_pair_properties (htail c hc).1 hfc).1
    exact hb c hc e.1 h1 (by rw [heq]; exact h2)

theorem blocks_sum_upper {A : Int → Prop} {P : List Int}
    (bs : List RankedBlock) (hok : ∀ b ∈ bs, BlockOK A P b) :
    2*((blockEdges bs).map (fun e => e.1-e.2)).sum ≤
      (bs.map RankedBlock.budget).sum := by
  induction bs with
  | nil => simp [blockEdges]
  | cons b bs ih =>
    obtain ⟨_,hr,hb⟩ := hok b (by simp)
    have h1 := ranked_sum_upper b.pts b.rank b.lo b.hi hr (fun z hz => (hb z hz).2.2)
    have h2 := ih (fun c hc => hok c (by simp [hc]))
    simp only [blockEdges,List.flatMap_cons,List.map_append,List.sum_append,
      List.map_cons,List.sum_cons,RankedBlock.edges,RankedBlock.budget] at *
    omega

/-- Simultaneous multiblock ranked first-moment inequality, with the exact
retained pair count and no assumption that signed images from different blocks
are disjoint: that follows from B3 and the disjoint block hypotheses. -/
theorem multiblock_ranked_bound {A : Int → Prop} (h : B3 A)
    (P : List Int) (bs : List RankedBlock) (hp : P.Nodup)
    (ha : ∀ p ∈ P, A p ∧ 0 ≤ p)
    (hok : ∀ b ∈ bs, BlockOK A P b) (hdis : BlocksDisjoint bs) :
    let n := (P.length : Int)
    let s := ((blockEdges bs).length : Int)
    n*s*(n*s+1) ≤ 2*s*P.sum+n*(bs.map RankedBlock.budget).sum := by
  dsimp
  have hfirst := ranked_first_moment h P (blockEdges bs) hp
    (blocks_edges_nodup bs hok hdis) ha (by
      intro e he
      obtain ⟨b,hb,hbe⟩ := List.mem_flatMap.mp he
      obtain ⟨hs,_,hh⟩ := hok b hb
      obtain ⟨hx,hy,hord⟩ := ranked_pair_properties hs hbe
      exact ⟨(hh _ hx).1,(hh _ hy).1,hord,(hh _ hx).2.1,(hh _ hy).2.1⟩)
  have hsum := blocks_sum_upper bs hok
  have hn : 0 ≤ (P.length : Int) := by omega
  have hmul := Int.mul_le_mul_of_nonneg_left hsum hn
  grind

#print axioms multiblock_ranked_bound
end GCLErdos41.MovingPrefix

namespace GCLErdos41.MovingPrefix

theorem sum_erase_int (xs : List Int) (a : Int) (hm : a ∈ xs) :
    (xs.erase a).sum + a = xs.sum := by
  induction xs with
  | nil => simp at hm
  | cons b bs ih =>
    by_cases he : b = a
    · subst b
      simp [List.erase_cons_head,List.sum_cons]
      omega
    · have hm' : a ∈ bs := by
        rcases List.mem_cons.mp hm with hh | hh
        · exact False.elim (he hh.symm)
        · exact hh
      have h := ih hm'
      have hb : (b == a) = false := by simpa using he
      simp only [List.erase_cons,hb,Bool.false_eq_true,↓reduceIte,List.sum_cons]
      omega

/-- The first k entries of an increasing covering list minimize the sum
among all k distinct entries, even if the selected list is unordered. -/
theorem least_prefix_sum (ys xs : List Int)
    (hs : ys.Pairwise (· ≤ ·)) (hn : xs.Nodup) (hsub : xs ⊆ ys) :
    (ys.take xs.length).sum ≤ xs.sum := by
  induction ys generalizing xs with
  | nil =>
    cases xs with
    | nil => simp
    | cons a as => exact False.elim (by simpa using hsub (a := a) (by simp))
  | cons y ys ih =>
    obtain ⟨hhead,htail⟩ := List.pairwise_cons.mp hs
    cases xs with
    | nil => simp
    | cons x xs =>
      by_cases hy : y ∈ x::xs
      · let zs := (x::xs).erase y
        have hz : zs.Nodup := hn.erase y
        have hzsub : zs ⊆ ys := by
          intro z hm
          obtain ⟨hne,hm'⟩ := hn.mem_erase_iff.mp hm
          rcases List.mem_cons.mp (hsub hm') with hh | hh
          · exact False.elim (hne hh)
          · exact hh
        have hrec := ih zs htail hz hzsub
        have hlen : zs.length = xs.length := by
          simp [zs,List.length_erase_of_mem hy]
        have hsum := sum_erase_int (x::xs) y hy
        change zs.sum+y = (x::xs).sum at hsum
        simp only [List.sum_cons] at hsum
        rw [hlen] at hrec
        simp only [List.length_cons,List.take_succ_cons,List.sum_cons]
        omega
      · have hx : x ∈ ys := by
          rcases List.mem_cons.mp (hsub (a := x) (by simp)) with hh | hh
          · exact False.elim (hy (by simp [hh]))
          · exact hh
        have hxs : xs ⊆ ys := by
          intro a ha
          rcases List.mem_cons.mp (hsub (a := a) (by simp [ha])) with hh | hh
          · exact False.elim (hy (by simp [← hh,ha]))
          · exact hh
        have hrec := ih xs htail (List.nodup_cons.mp hn).2 hxs
        have hyx := hhead x hx
        simp only [List.length_cons,List.take_succ_cons,List.sum_cons]
        omega

def InFiniteShadow (P : List Int) (z : Int) : Prop :=
  ∃ a ∈ P, ∃ b ∈ P, ∃ c ∈ P, z=a+b-c

noncomputable def holes (P : List Int) (B : Int) : List Int :=
  (interval 1 B).filter (fun z => @decide (¬ InFiniteShadow P z) (Classical.propDecidable _))

theorem mem_holes {P : List Int} {B z : Int} :
    z ∈ holes P B ↔ 1 ≤ z ∧ z ≤ B ∧ ¬ InFiniteShadow P z := by
  classical
  simp only [holes,List.mem_filter,mem_interval,decide_eq_true_eq]
  grind

theorem interval_sorted (lo hi : Int) : (interval lo hi).Pairwise (· ≤ ·) := by
  apply List.pairwise_iff_getElem.mpr
  intro i j hi' hj' h
  simp only [interval,List.getElem_map,List.getElem_range]
  omega

theorem holes_sorted (P : List Int) (B : Int) :
    (holes P B).Pairwise (· ≤ ·) :=
  (interval_sorted 1 B).sublist List.filter_sublist

/-- Hole-weighted first moment for the genuine common-prefix images.
B is any upper bound for all images; thus taking the required number of
positive holes below B gives the first holes of the infinite complement. -/
theorem hole_weighted_moment {A : Int → Prop} (h : B3 A)
    (P : List Int) (E : List (Int × Int)) (B : Int)
    (hp : P.Nodup) (he : E.Nodup)
    (ha : ∀ p ∈ P, A p ∧ 0 ≤ p)
    (hb : ∀ e ∈ E, A e.1 ∧ A e.2 ∧ e.2 < e.1 ∧ e.1 ∉ P ∧ e.2 ∉ P)
    (hB : ∀ p ∈ P, ∀ e ∈ E, p+e.1-e.2 ≤ B) :
    ((holes P B).take (P.length*E.length)).length = P.length*E.length ∧
      ((holes P B).take (P.length*E.length)).sum ≤
      (E.length : Int)*P.sum+(P.length : Int)*(E.map (fun e => e.1-e.2)).sum := by
  have hnd := allWords_nodup P E hp he
  have hmap : ((allWords P E).map value).Nodup := by
    apply nodup_map_on _ _ hnd
    intro x hx y hy eq
    obtain ⟨e,he',hme⟩ := List.mem_flatMap.mp hx
    obtain ⟨f,hf',hmf⟩ := List.mem_flatMap.mp hy
    obtain ⟨hpx,hneX,hxe⟩ := mem_anchorWords hp hme
    obtain ⟨hpy,hneY,hyf⟩ := mem_anchorWords hp hmf
    obtain ⟨he1,he2,heord,heout1,heout2⟩ := hb e he'
    obtain ⟨hf1,hf2,hford,hfout1,hfout2⟩ := hb f hf'
    have eq' : x.1+e.1-e.2 = y.1+f.1-f.2 := by
      simpa only [value,hxe,hyf] using eq
    obtain ⟨hden,hs⟩ := signed_unique h (ha _ hpx).1 he1 he2 (ha _ hpy).1 hf1 hf2
      (Ne.symm hneX) (by omega) (Ne.symm hneY) (by omega) eq'
    have hfirst : x.1 = y.1 ∧ e.1 = f.1 := by
      rcases hs with hsame | hswap
      · exact hsame
      · exact False.elim (hfout1 (hswap.1 ▸ hpx))
    exact Prod.ext hfirst.1 (by rw [hxe,hyf]; exact Prod.ext hfirst.2 hden)
  have hsub : (allWords P E).map value ⊆ holes P B := by
    intro v hv
    obtain ⟨w,hw,heq⟩ := List.mem_map.mp hv
    obtain ⟨e,he',hm⟩ := List.mem_flatMap.mp hw
    obtain ⟨hmem,hne,hwe⟩ := mem_anchorWords hp hm
    obtain ⟨hpA,hp0⟩ := ha w.1 hmem
    obtain ⟨hx,hy,hord,hxout,hyout⟩ := hb e he'
    have hval : v=w.1+e.1-e.2 := by simpa [value,hwe] using heq.symm
    apply mem_holes.mpr
    refine ⟨by omega,by rw [hval]; exact hB w.1 hmem e he',?_⟩
    intro hs
    obtain ⟨a,ham,b,hbm,c,hcm,hvc⟩ := hs
    have eq : w.1+e.1-e.2 = a+b-c := hval.symm.trans hvc
    by_cases hca : c=a
    · exact signed_not_member h hpA hx hy (ha b hbm).1
        (Ne.symm hne) (by omega) (by omega)
    by_cases hcb : c=b
    · exact signed_not_member h hpA hx hy (ha a ham).1
        (Ne.symm hne) (by omega) (by omega)
    obtain ⟨hden,_⟩ := signed_unique h hpA hx hy (ha a ham).1 (ha b hbm).1
      (ha c hcm).1 (Ne.symm hne) (by omega) hca hcb eq
    exact hyout (hden ▸ hcm)
  have hnot : ∀ e ∈ E, e.2 ∉ P := fun e hm => (hb e hm).2.2.2.2
  have hlow := least_prefix_sum (holes P B) ((allWords P E).map value)
    (holes_sorted _ _) hmap hsub
  rw [List.length_map,allWords_length_exact P E hnot,sum_allWords P E hnot] at hlow
  have hcap := nodup_length_le_cover _ _ hmap hsub
  rw [List.length_map,allWords_length_exact P E hnot] at hcap
  exact ⟨by simp [List.length_take,Nat.min_eq_left hcap],hlow⟩

#print axioms least_prefix_sum
#print axioms hole_weighted_moment
end GCLErdos41.MovingPrefix

namespace GCLErdos41.MovingPrefix

def unorderedPairs : List Int → List (Int × Int)
  | [] => []
  | a::as => (a::as).map (fun b => (a,b)) ++ unorderedPairs as

theorem unorderedPairs_count (xs : List Int) :
    2*(unorderedPairs xs).length = xs.length*(xs.length+1) := by
  induction xs with
  | nil => simp [unorderedPairs]
  | cons a as ih =>
    simp only [unorderedPairs,List.length_append,List.length_map,List.length_cons]
    grind

theorem unorderedPairs_props {xs : List Int} {e : Int × Int}
    (hs : xs.Pairwise (· < ·)) (hm : e ∈ unorderedPairs xs) :
    e.1 ∈ xs ∧ e.2 ∈ xs ∧ e.1 ≤ e.2 := by
  induction xs with
  | nil => simp [unorderedPairs] at hm
  | cons a as ih =>
    obtain ⟨hhead,htail⟩ := List.pairwise_cons.mp hs
    rcases List.mem_append.mp hm with h | h
    · obtain ⟨b,hb,he⟩ := List.mem_map.mp h
      subst e
      refine ⟨by simp,hb,?_⟩
      rcases List.mem_cons.mp hb with hb' | hb'
      · omega
      · have hlt := hhead b hb'
        omega
    · obtain ⟨h1,h2,h3⟩ := ih htail h
      exact ⟨by simp [h1],by simp [h2],h3⟩

theorem unorderedPairs_nodup (xs : List Int)
    (hs : xs.Pairwise (· < ·)) : (unorderedPairs xs).Nodup := by
  induction xs with
  | nil => simp [unorderedPairs]
  | cons a as ih =>
    obtain ⟨hhead,htail⟩ := List.pairwise_cons.mp hs
    have hn : (a::as).Nodup :=
      List.nodup_iff_pairwise_ne.mpr (hs.imp (by intro x y h; omega))
    apply List.nodup_append.mpr
    refine ⟨nodup_map_on _ _ hn (by intro x hx y hy eq; exact congrArg Prod.snd eq),
      ih htail,?_⟩
    intro x hx y hy eq
    obtain ⟨b,hb,he⟩ := List.mem_map.mp hx
    have hmem := (unorderedPairs_props htail hy).1
    have hlt := hhead y.1 hmem
    have heq := congrArg Prod.fst (he.trans eq)
    simp at heq
    omega

theorem unorderedPairs_complete {xs : List Int} {a b : Int}
    (hs : xs.Pairwise (· < ·)) (ha : a ∈ xs) (hb : b ∈ xs) (hab : a ≤ b) :
    (a,b) ∈ unorderedPairs xs := by
  induction xs with
  | nil => simp at ha
  | cons x xs ih =>
    obtain ⟨hhead,htail⟩ := List.pairwise_cons.mp hs
    rcases List.mem_cons.mp ha with he | he
    · subst a
      apply List.mem_append.mpr
      exact Or.inl (List.mem_map.mpr ⟨b,hb,rfl⟩)
    · rcases List.mem_cons.mp hb with he' | he'
      · have hx := hhead a he
        omega
      · exact List.mem_append.mpr (Or.inr (ih htail he he'))

def shadowWords (P : List Int) : List Word :=
  P.flatMap (fun c => (unorderedPairs (P.erase c)).map (fun e => (e.1,e.2,c)))

theorem shadowWords_props {P : List Int} {w : Word}
    (hp : P.Pairwise (· < ·)) (hm : w ∈ shadowWords P) :
    w.1 ∈ P ∧ w.2.1 ∈ P ∧ w.2.2 ∈ P ∧
    w.1 ≤ w.2.1 ∧ w.1 ≠ w.2.2 ∧ w.2.1 ≠ w.2.2 := by
  obtain ⟨c,hc,hw⟩ := List.mem_flatMap.mp hm
  obtain ⟨e,he,heq⟩ := List.mem_map.mp hw
  have hsort := hp.sublist (List.erase_sublist (a := c) (l := P))
  obtain ⟨h1,h2,hord⟩ := unorderedPairs_props hsort he
  have hn := List.nodup_iff_pairwise_ne.mpr (hp.imp (by intro x y h; omega))
  obtain ⟨hne1,hm1⟩ := hn.mem_erase_iff.mp h1
  obtain ⟨hne2,hm2⟩ := hn.mem_erase_iff.mp h2
  subst w
  exact ⟨hm1,hm2,hc,hord,hne1,hne2⟩

theorem shadowWords_nodup (P : List Int) (hp : P.Pairwise (· < ·)) :
    (shadowWords P).Nodup := by
  have hn := List.nodup_iff_pairwise_ne.mpr (hp.imp (by intro x y h; omega))
  have hgen : ∀ cs : List Int, cs.Nodup →
      (cs.flatMap (fun c => (unorderedPairs (P.erase c)).map (fun e => (e.1,e.2,c)))).Nodup := by
    intro cs hc
    induction cs with
    | nil => simp
    | cons c cs ih =>
      obtain ⟨hne,hcn⟩ := List.nodup_cons.mp hc
      simp only [List.flatMap_cons,List.nodup_append]
      refine ⟨nodup_map_on _ _ (unorderedPairs_nodup _ (hp.sublist List.erase_sublist)) ?_,
        ih hcn,?_⟩
      · intro a ha b hb eq
        exact Prod.ext (congrArg (fun x : Word => x.1) eq) (congrArg (fun x : Word => x.2.1) eq)
      · intro a ha b hb eq
        obtain ⟨e,he,heq⟩ := List.mem_map.mp ha
        obtain ⟨d,hd,hdb⟩ := List.mem_flatMap.mp hb
        obtain ⟨f,hf,hfe⟩ := List.mem_map.mp hdb
        have hh := congrArg (fun x : Word => x.2.2) (heq.trans (eq.trans hfe.symm))
        have hdEq : c = d := hh
        exact hne (hdEq.symm ▸ hd)
  exact hgen P hn

theorem shadowWords_count (P : List Int) :
    2*(shadowWords P).length = P.length*P.length*(P.length-1) := by
  have hgen : ∀ cs : List Int, cs ⊆ P →
      2*(cs.flatMap (fun c => (unorderedPairs (P.erase c)).map (fun e => (e.1,e.2,c)))).length =
        cs.length*P.length*(P.length-1) := by
    intro cs hc
    induction cs with
    | nil => simp
    | cons c cs ih =>
      have hmem : c ∈ P := hc (by simp)
      have hlen := List.length_erase_of_mem hmem
      have hpos := List.length_pos_of_mem hmem
      have hcount := unorderedPairs_count (P.erase c)
      have hrest := ih (fun x hx => hc (by simp [hx]))
      simp only [List.flatMap_cons,List.length_append,List.length_map,List.length_cons]
      rw [hlen] at hcount
      have hsub : P.length-1+1=P.length := by omega
      rw [hsub] at hcount
      grind
  exact hgen P (fun _ h => h)
end GCLErdos41.MovingPrefix

namespace GCLErdos41.MovingPrefix
def shadowList (P : List Int) : List Int :=
  P ++ (shadowWords P).map value

theorem shadowList_nodup {A : Int → Prop} (h : B3 A) (P : List Int)
    (hp : P.Pairwise (· < ·)) (ha : ∀ p ∈ P, A p) : (shadowList P).Nodup := by
  have hn := List.nodup_iff_pairwise_ne.mpr (hp.imp (by intro x y h; omega))
  apply List.nodup_append.mpr
  refine ⟨hn,nodup_map_on _ _ (shadowWords_nodup P hp) ?_,?_⟩
  · intro x hx y hy eq
    obtain ⟨hp1,hp2,hp3,ho1,hne1,hne2⟩ := shadowWords_props hp hx
    obtain ⟨hq1,hq2,hq3,ho2,hne3,hne4⟩ := shadowWords_props hp hy
    obtain ⟨hden,hs⟩ := signed_unique h (ha _ hp1) (ha _ hp2) (ha _ hp3)
      (ha _ hq1) (ha _ hq2) (ha _ hq3) (Ne.symm hne1) (Ne.symm hne2)
      (Ne.symm hne3) (Ne.symm hne4) eq
    rcases hs with ⟨h1,h2⟩ | ⟨h1,h2⟩
    · exact Prod.ext h1 (Prod.ext h2 hden)
    · exact Prod.ext (by omega) (Prod.ext (by omega) hden)
  · intro a ha' b hb eq
    obtain ⟨w,hw,hwe⟩ := List.mem_map.mp hb
    obtain ⟨h1,h2,h3,_,hne1,hne2⟩ := shadowWords_props hp hw
    exact signed_not_member h (ha _ h1) (ha _ h2) (ha _ h3) (ha _ ha')
      (Ne.symm hne1) (Ne.symm hne2) (hwe.trans eq.symm)

theorem shadowList_count (P : List Int) :
    2*(shadowList P).length = 2*P.length+P.length*P.length*(P.length-1) := by
  have hcount := shadowWords_count P
  simp only [shadowList,List.length_append,List.length_map]
  omega

theorem shadowList_mem {P : List Int} {z : Int} (hp : P.Pairwise (· < ·)) :
    z ∈ shadowList P ↔ InFiniteShadow P z := by
  have hn := List.nodup_iff_pairwise_ne.mpr (hp.imp (by intro x y h; omega))
  constructor
  · intro hm
    rcases List.mem_append.mp hm with h | h
    · exact ⟨z,h,z,h,z,h,by omega⟩
    · obtain ⟨w,hw,heq⟩ := List.mem_map.mp h
      obtain ⟨h1,h2,h3,_,_,_⟩ := shadowWords_props hp hw
      exact ⟨w.1,h1,w.2.1,h2,w.2.2,h3,heq.symm⟩
  · intro hm
    obtain ⟨a,ha,b,hb,c,hc,he⟩ := hm
    by_cases hca : c=a
    · have hz : z=b := by omega
      exact List.mem_append.mpr (Or.inl (hz.symm ▸ hb))
    by_cases hcb : c=b
    · have hz : z=a := by omega
      exact List.mem_append.mpr (Or.inl (hz.symm ▸ ha))
    have hsort := hp.sublist (List.erase_sublist (a := c) (l := P))
    have ha' : a ∈ P.erase c := hn.mem_erase_iff.mpr ⟨Ne.symm hca,ha⟩
    have hb' : b ∈ P.erase c := hn.mem_erase_iff.mpr ⟨Ne.symm hcb,hb⟩
    apply List.mem_append.mpr
    apply Or.inr
    apply List.mem_map.mpr
    by_cases hab : a≤b
    · refine ⟨(a,b,c),?_,?_⟩
      · exact List.mem_flatMap.mpr ⟨c,hc,List.mem_map.mpr
          ⟨(a,b),unorderedPairs_complete hsort ha' hb' hab,rfl⟩⟩
      · simp [value]; omega
    · refine ⟨(b,a,c),?_,?_⟩
      · exact List.mem_flatMap.mpr ⟨c,hc,List.mem_map.mpr
          ⟨(b,a),unorderedPairs_complete hsort hb' ha' (by omega),rfl⟩⟩
      · simp [value]; omega

/-- The exact cubic old-shadow charge, without a shadow-cardinality hypothesis. -/
theorem tail_capacity_exact_shadow {A : Int → Prop} (h : B3 A)
    (P : List Int) (E : List (Int × Int)) (lo R H : Int)
    (hp : P.Pairwise (· < ·)) (he : E.Nodup)
    (ha : ∀ p ∈ P, A p ∧ lo ≤ p ∧ p ≤ R)
    (hb : ∀ e ∈ E, A e.1 ∧ A e.2 ∧ R < e.2 ∧ e.2 < e.1 ∧ e.1-e.2 ≤ H)
    (hH : R-lo ≤ H) :
    4*P.length*E.length+2*P.length+P.length*P.length*(P.length-1)
      ≤ 2*(R-lo+2*H+1).toNat := by
  have hn := List.nodup_iff_pairwise_ne.mpr (hp.imp (by intro x y h; omega))
  have hc := tail_capacity h P E (shadowList P) lo R H hn he
    (shadowList_nodup h P hp (fun p hm => (ha p hm).1)) ha hb (by
      intro z hz
      obtain ⟨a,ha',b,hb',c,hc',heq⟩ := (shadowList_mem hp).mp hz
      obtain ⟨haa,hal,har⟩ := ha a ha'
      obtain ⟨hba,hbl,hbr⟩ := ha b hb'
      obtain ⟨hca,hcl,hcr⟩ := ha c hc'
      exact ⟨a,b,c,haa,hba,hca,hal,har,hbl,hbr,hcl,hcr,heq⟩) hH
  have hcount := shadowList_count P
  grind

#print axioms shadowList_nodup
#print axioms shadowList_count
#print axioms shadowList_mem
#print axioms tail_capacity_exact_shadow
end GCLErdos41.MovingPrefix

namespace GCLErdos41.MovingPrefix

/-- Strict pairs from a sorted list. Upper endpoint first. -/
def strictPairs : List Int → List (Int × Int)
  | [] => []
  | a::as => as.map (fun b => (b,a)) ++ strictPairs as

theorem strictPairs_count (xs : List Int) :
    2*(strictPairs xs).length = xs.length*(xs.length-1) := by
  induction xs with
  | nil => simp [strictPairs]
  | cons a as ih =>
    simp only [strictPairs,List.length_append,List.length_map,List.length_cons]
    rw [Nat.mul_add,ih]
    by_cases hzero : as.length=0
    · simp [hzero]
    · have h : 2+(as.length-1)=as.length+1 := by omega
      calc
        2*as.length + as.length*(as.length-1) =
            as.length*(2+(as.length-1)) := by rw [Nat.mul_add,Nat.mul_comm as.length 2]
        _ = (as.length+1)*as.length := by rw [h,Nat.mul_comm]

theorem strictPairs_props {xs : List Int} {e : Int × Int}
    (hs : xs.Pairwise (· < ·)) (hm : e ∈ strictPairs xs) :
    e.1 ∈ xs ∧ e.2 ∈ xs ∧ e.2 < e.1 := by
  induction xs with
  | nil => simp [strictPairs] at hm
  | cons a as ih =>
    obtain ⟨hhead,htail⟩ := List.pairwise_cons.mp hs
    rcases List.mem_append.mp hm with h | h
    · obtain ⟨b,hb,he⟩ := List.mem_map.mp h
      subst e
      exact ⟨by simp [hb],by simp,hhead b hb⟩
    · obtain ⟨h1,h2,h3⟩ := ih htail h
      exact ⟨by simp [h1],by simp [h2],h3⟩

theorem strictPairs_nodup (xs : List Int)
    (hs : xs.Pairwise (· < ·)) : (strictPairs xs).Nodup := by
  induction xs with
  | nil => simp [strictPairs]
  | cons a as ih =>
    obtain ⟨hhead,htail⟩ := List.pairwise_cons.mp hs
    have hn : as.Nodup :=
      List.nodup_iff_pairwise_ne.mpr (htail.imp (by intro x y h; omega))
    apply List.nodup_append.mpr
    refine ⟨nodup_map_on _ _ hn (by intro x hx y hy eq; exact congrArg Prod.fst eq),
      ih htail,?_⟩
    intro x hx y hy eq
    obtain ⟨b,hb,he⟩ := List.mem_map.mp hx
    have hmem := (strictPairs_props htail hy).2.1
    have hlt := hhead y.2 hmem
    have heq := congrArg Prod.snd (he.trans eq)
    simp at heq
    omega

theorem strictPairs_complete {xs : List Int} {a b : Int}
    (hs : xs.Pairwise (· < ·)) (ha : a ∈ xs) (hb : b ∈ xs) (hab : a < b) :
    (b,a) ∈ strictPairs xs := by
  induction xs with
  | nil => simp at ha
  | cons x xs ih =>
    obtain ⟨hhead,htail⟩ := List.pairwise_cons.mp hs
    rcases List.mem_cons.mp ha with he | he
    · subst a
      have hb' : b ∈ xs := by
        rcases List.mem_cons.mp hb with he' | he'
        · omega
        · exact he'
      exact List.mem_append.mpr (Or.inl (List.mem_map.mpr ⟨b,hb',rfl⟩))
    · rcases List.mem_cons.mp hb with he' | he'
      · have hx := hhead a he
        omega
      · exact List.mem_append.mpr (Or.inr (ih htail he he'))

theorem strict_sorted {xs : List Int} (hn : xs.Nodup) (hs : xs.Pairwise (· ≤ ·)) :
    xs.Pairwise (· < ·) := by
  apply List.pairwise_iff_getElem.mpr
  intro i j hi hj hij
  have hle := List.pairwise_iff_getElem.mp hs i j hi hj hij
  have hne := List.pairwise_iff_getElem.mp (List.nodup_iff_pairwise_ne.mp hn) i j hi hj hij
  omega

theorem prefix_sorted (A : Int → Prop) (H : Nat) : (prefixSet A H).Pairwise (· < ·) :=
  strict_sorted (prefix_nodup _ _) ((interval_sorted _ _).sublist List.filter_sublist)

theorem prefix_cube_upper {A : Int → Prop} (h : B3 A) (H : Nat) :
    (prefixSet A H).length^3 ≤ 27*H := by
  let P := prefixSet A H
  let n := P.length
  change n^3 ≤ 27*H
  have hn := shadowList_nodup h P (prefix_sorted A H) (fun p hp => (mem_prefix.mp hp).1)
  have hcap := integer_interval_capacity (shadowList P) (2-(H : Int)) (2*(H : Int)-1) hn (by
    intro z hz
    obtain ⟨a,ha,b,hb,c,hc,he⟩ := (shadowList_mem (prefix_sorted A H)).mp hz
    obtain ⟨_,hal,har⟩ := mem_prefix.mp ha
    obtain ⟨_,hbl,hbr⟩ := mem_prefix.mp hb
    obtain ⟨_,hcl,hcr⟩ := mem_prefix.mp hc
    omega)
  have hlen := shadowList_count P
  have hcap' : (shadowList P).length ≤ 3*H := by omega
  have haux : n*n*(n-1)+2*n ≤ 6*H := by grind
  by_cases hsmall : n≤1
  · have hpow := Nat.pow_le_pow_left hsmall 3
    by_cases hz : H=0
    · subst H
      have hzero : (prefixSet A 0).length = 0 := by simp [prefixSet,interval]
      simp [n,P,hzero]
    · omega
  · have hnn : n ≤ 2*(n-1) := by omega
    have hm := Nat.mul_le_mul_left (n*n) hnn
    have hprod : n^3 ≤ 2*(n*n*(n-1)) := by grind
    omega

/-- Any genuine block in an interval of span H gives the corresponding
quadratic supply of differences in [1,H]. -/
theorem block_difference_supply {A : Int → Prop} (h : B3 A)
    (Z : List Int) (lo H : Int) (hz : Z.Pairwise (· < ·))
    (hb : ∀ z ∈ Z, A z ∧ lo ≤ z ∧ z ≤ lo+H) :
    Z.length*(Z.length-1) ≤ 2*(differences A 1 H).length := by
  let E := strictPairs Z
  let ds := E.map (fun e => e.1-e.2)
  have hn : ds.Nodup := by
    apply nodup_map_on _ _ (strictPairs_nodup Z hz)
    intro e he f hf eq
    obtain ⟨hx,hy,ho⟩ := strictPairs_props hz he
    obtain ⟨hu,hv,hp⟩ := strictPairs_props hz hf
    obtain ⟨h1,h2⟩ := positive_difference_unique h (hb _ hx).1 (hb _ hy).1
      (hb _ hu).1 (hb _ hv).1 ho hp eq
    exact Prod.ext h1 h2
  have hsub : ds ⊆ differences A 1 H := by
    intro d hd
    obtain ⟨e,he,heq⟩ := List.mem_map.mp hd
    obtain ⟨hx,hy,ho⟩ := strictPairs_props hz he
    obtain ⟨hxa,hxl,hxu⟩ := hb _ hx
    obtain ⟨hya,hyl,hyu⟩ := hb _ hy
    exact mem_differences.mpr ⟨⟨e,hxa,hya,ho,heq⟩,by omega,by omega⟩
  have hcap := nodup_length_le_cover ds (differences A 1 H) hn hsub
  have hcount := strictPairs_count Z
  simp only [ds,List.length_map,E] at hcap
  omega

#print axioms prefix_cube_upper
#print axioms block_difference_supply
end GCLErdos41.MovingPrefix

namespace GCLErdos41.MovingPrefix

noncomputable def window (A : Int → Prop) (H j : Nat) : List Int :=
  (interval ((j*H : Nat)+1) (((j+1)*H : Nat) : Int)).filter
    (fun z => @decide (A z) (Classical.propDecidable _))

theorem mem_window {A : Int → Prop} {H j : Nat} {z : Int} :
    z ∈ window A H j ↔ A z ∧ ((j*H : Nat) : Int)+1 ≤ z ∧ z ≤ (((j+1)*H : Nat) : Int) := by
  classical
  simp only [window,List.mem_filter,mem_interval,decide_eq_true_eq]
  grind

theorem window_sorted (A : Int → Prop) (H j : Nat) :
    (window A H j).Pairwise (· < ·) :=
  strict_sorted (List.Nodup.sublist List.filter_sublist (interval_nodup _ _))
    ((interval_sorted _ _).sublist List.filter_sublist)

theorem window_zero (A : Int → Prop) (H : Nat) : window A H 0 = prefixSet A H := by
  simp [window,prefixSet]

/-- Every positive integer through KH belongs to one of the K actual blocks. -/
theorem prefix_window_cover {A : Int → Prop} (H K : Nat) (hH : 0<H) :
    prefixSet A (K*H) ⊆ (List.range K).flatMap (window A H) := by
  intro z hz
  obtain ⟨hA,hlo,hhi⟩ := mem_prefix.mp hz
  let j := (z.toNat-1)/H
  have hjlt : j < K := by
    apply (Nat.div_lt_iff_lt_mul hH).mpr
    omega
  have hmul := Nat.div_mul_le_self (z.toNat-1) H
  have hrem := Nat.mod_lt (z.toNat-1) hH
  have hdiv := Nat.mod_add_div (z.toNat-1) H
  have hjle : j*H ≤ z.toNat-1 := hmul
  have hjhi : z.toNat ≤ (j+1)*H := by
    rw [Nat.add_mul,Nat.one_mul]
    have he : (z.toNat-1)%H+j*H=z.toNat-1 := by simpa [j,Nat.mul_comm] using hdiv
    omega
  exact List.mem_flatMap.mpr ⟨j,List.mem_range.mpr hjlt,mem_window.mpr ⟨hA,by omega,by omega⟩⟩

/-- A finite list of blocks has one of maximal length. -/
theorem list_max_length (bs : List (List Int)) (hne : bs ≠ []) :
    ∃ B ∈ bs, ∀ Z ∈ bs, Z.length ≤ B.length := by
  induction bs with
  | nil => contradiction
  | cons b bs ih =>
    by_cases he : bs=[]
    · subst bs
      exact ⟨b,by simp,by intro Z hz; simp at hz; subst Z; simp⟩
    · obtain ⟨c,hc,hmax⟩ := ih he
      by_cases hbc : b.length≤c.length
      · refine ⟨c,by simp [hc],?_⟩
        intro Z hz
        rcases List.mem_cons.mp hz with hz | hz
        · simpa [hz] using hbc
        · exact hmax Z hz
      · refine ⟨b,by simp,?_⟩
        intro Z hz
        rcases List.mem_cons.mp hz with hz | hz
        · simp [hz]
        · have hm := hmax Z hz
          omega

theorem sum_lengths_upper (bs : List (List Int)) (m : Nat)
    (hb : ∀ Z ∈ bs, Z.length ≤ m) :
    bs.flatten.length ≤ bs.length*m := by
  induction bs with
  | nil => simp
  | cons b bs ih =>
    have h1 := hb b (by simp)
    have h2 := ih (fun Z hz => hb Z (by simp [hz]))
    simp only [List.flatten_cons,List.length_append,List.length_cons,Nat.add_mul,Nat.one_mul]
    omega

/-- Pigeonhole for the actual annulus, retaining a concrete occupied block. -/
theorem annulus_block {A : Int → Prop} (H K : Nat) (hH : 0<H) (hK : 2≤K)
    (hg : 2*(prefixSet A H).length ≤ (prefixSet A (K*H)).length) :
    ∃ j : Nat, 1≤j ∧ j<K ∧
      (prefixSet A H).length ≤ (K-1)*(window A H j).length := by
  let is := (List.range K).erase 0
  let bs := is.map (window A H)
  have hiz : 0 ∈ List.range K := List.mem_range.mpr (by omega)
  have hil : is.length=K-1 := by simp [is,List.length_erase_of_mem hiz]
  have hbl : bs.length=K-1 := by simp [bs,hil]
  have hne : bs ≠ [] := by intro he; rw [he] at hbl; simp at hbl; omega
  obtain ⟨B,hB,hmax⟩ := list_max_length bs hne
  obtain ⟨j,hj,hje⟩ := List.mem_map.mp hB
  obtain ⟨hj0,hjK⟩ := List.nodup_range.mem_erase_iff.mp hj
  have hjlt := List.mem_range.mp hjK
  have hcov : prefixSet A (K*H) ⊆ prefixSet A H ++ bs.flatten := by
    intro z hz
    obtain ⟨i,hi,hiz'⟩ := List.mem_flatMap.mp (prefix_window_cover H K hH hz)
    by_cases he : i=0
    · subst i
      exact List.mem_append.mpr (Or.inl (by simpa [window_zero] using hiz'))
    · have hi' : i ∈ is := List.nodup_range.mem_erase_iff.mpr ⟨he,hi⟩
      have hwin : window A H i ∈ bs := List.mem_map.mpr ⟨i,hi',rfl⟩
      exact List.mem_append.mpr (Or.inr (List.mem_flatten.mpr ⟨_,hwin,hiz'⟩))
  have hc := nodup_length_le_cover _ _ (prefix_nodup A (K*H)) hcov
  have hsum := sum_lengths_upper bs B.length hmax
  rw [hbl] at hsum
  simp only [List.length_append] at hc
  rw [← hje] at hsum
  exact ⟨j,by omega,hjlt,by omega⟩

#print axioms annulus_block
end GCLErdos41.MovingPrefix

namespace GCLErdos41.MovingPrefix

def Tail (A : Int → Prop) (H : Nat) : Int → Prop := fun x => A x ∧ (H : Int)<x

theorem tail_B3 {A : Int → Prop} (h : B3 A) (H : Nat) : B3 (Tail A H) := by
  intro a b c d e f ha hb hc hd he hf eq
  exact h a b c d e f ha.1 hb.1 hc.1 hd.1 he.1 hf.1 eq

theorem le_of_cube_le {x y : Nat} (h : x^3 ≤ y^3) : x≤y := by
  apply Classical.byContradiction
  intro hn
  have hh := Nat.pow_lt_pow_left (show y<x by omega) (show 3≠0 by decide)
  omega

/-- Matching order-H^(2/3) tail supply under persistent rational density.
The explicit (nonoptimized) constants avoid all irrational powers.
The annulus length K depends only on the denominator of c. -/
theorem persistent_tail_lower {A : Int → Prop} (h : B3 A)
    (a b N₀ : Nat) (ha : 0<a) (hb : 0<b) (hd : Persistent A a b N₀) :
    let K := 216*b^3
    let C := b*(K-1)
    ∀ H : Nat, max N₀ (C^3+1) ≤ H →
      a^6*H^2 ≤ (4^3*C^6)*(differences (Tail A H) 1 (H : Int)).length^3 := by
  dsimp
  intro H hH
  let K := 216*b^3
  let C := b*(K-1)
  have hH0 : N₀≤H := Nat.le_trans (Nat.le_max_left _ _) hH
  have hCH : C^3<H := by
    have h0 := Nat.le_trans (Nat.le_max_right N₀ (C^3+1)) hH
    omega
  have hHp : 0<H := by omega
  have hK : 2≤K := by
    have hb3 : 1≤b^3 := Nat.one_le_pow _ _ hb
    dsimp [K]
    omega
  have hKH : H≤K*H := Nat.le_mul_of_pos_left _ (by omega)
  have hp0 := hd H hH0
  have hpK := hd (K*H) (Nat.le_trans hH0 hKH)
  let n := (prefixSet A H).length
  let nK := (prefixSet A (K*H)).length
  have hK3 : b^3*(216*H) ≤ b^3*nK^3 := by
    have hlo : K*H ≤ a^3*(K*H) := Nat.le_mul_of_pos_left _ (Nat.pow_pos ha)
    have he : K*H=b^3*(216*H) := by dsimp [K]; ac_rfl
    rw [← he]
    exact Nat.le_trans hlo hpK
  have hkLower := Nat.le_of_mul_le_mul_left hK3 (Nat.pow_pos hb)
  have hnUpper := prefix_cube_upper h H
  have hdouble : (2*n)^3≤nK^3 := by
    rw [Nat.mul_pow]
    have hl : 8*n^3≤8*(27*H) := Nat.mul_le_mul_left 8 hnUpper
    have hl' : 8*n^3≤216*H := by omega
    exact Nat.le_trans hl' hkLower
  obtain ⟨j,hj0,hjK,hjpop⟩ := annulus_block H K hHp hK (le_of_cube_le hdouble)
  let Z := window A H j
  let m := Z.length
  have hpop : n≤(K-1)*m := hjpop
  have hmpow := Nat.pow_le_pow_left (Nat.mul_le_mul_left b hpop) 3
  have hmLower : a^3*H≤C^3*m^3 := by
    have hmid : (b*n)^3=b^3*n^3 := Nat.mul_pow _ _ _
    have hright : (b*((K-1)*m))^3=C^3*m^3 := by rw [← Nat.mul_assoc,Nat.mul_pow]
    rw [hmid,hright] at hmpow
    exact Nat.le_trans hp0 hmpow
  have hm : 2≤m := by
    apply Classical.byContradiction
    intro hlt
    have hpow := Nat.pow_le_pow_left (show m≤1 by omega) 3
    have hcap : C^3*m^3≤C^3 := by simpa using Nat.mul_le_mul_left (C^3) hpow
    have hsmall := Nat.le_trans (Nat.le_mul_of_pos_left H (Nat.pow_pos ha)) (Nat.le_trans hmLower hcap)
    omega
  have hdiff := block_difference_supply (tail_B3 h H) Z ((j*H : Nat) : Int) (H : Int)
    (window_sorted A H j) (by
      intro z hz
      obtain ⟨hA,hl,hu⟩ := mem_window.mp hz
      have hh : H≤j*H := Nat.le_mul_of_pos_left _ (by omega)
      have he : (j+1)*H=j*H+H := by rw [Nat.add_mul,Nat.one_mul]
      rw [he] at hu
      exact ⟨⟨hA,by omega⟩,by omega,by omega⟩)
  let D := (differences (Tail A H) 1 (H : Int)).length
  have hmd : m*(m-1)≤2*D := hdiff
  have hmul := Nat.mul_le_mul_left m (show m≤2*(m-1) by omega)
  have hm2 : m^2≤4*D := by
    have h0 : m^2≤2*(m*(m-1)) := by grind
    have hh := Nat.mul_le_mul_left 2 hmd
    omega
  have hh1 := Nat.pow_le_pow_left hmLower 2
  have hh2 := Nat.pow_le_pow_left hm2 3
  have h1 : a^6*H^2 ≤ C^6*m^6 := by
    simpa only [Nat.mul_pow, ← Nat.pow_mul] using hh1
  have h2 : m^6 ≤ 4^3*D^3 := by
    simpa only [Nat.mul_pow, ← Nat.pow_mul] using hh2
  have h3 := Nat.mul_le_mul_left (C^6) h2
  have heq : C^6*(4^3*D^3)=(4^3*C^6)*D^3 := by ac_rfl
  rw [heq] at h3
  exact Nat.le_trans h1 h3

#print axioms persistent_tail_lower
end GCLErdos41.MovingPrefix

namespace GCLErdos41.MovingPrefix

def swapWord (w : Word) : Word := (w.2.1,w.1,w.2.2)
def isDuplicate (ws : List Word) (w : Word) : Bool :=
  decide (w.2.1 < w.1 ∧ swapWord w ∈ ws)
def canonicalWords (ws : List Word) : List Word := ws.filter (fun w => !(isDuplicate ws w))
def duplicateWords (ws : List Word) : List Word := ws.filter (isDuplicate ws)

theorem mem_allWords {P : List Int} {E : List (Int × Int)} {w : Word}
    (hp : P.Nodup) : w ∈ allWords P E ↔ w.1 ∈ P ∧ w.1 ≠ w.2.2 ∧ w.2 ∈ E := by
  constructor
  · intro hm
    obtain ⟨e,he,hw⟩ := List.mem_flatMap.mp hm
    obtain ⟨h1,h2,h3⟩ := mem_anchorWords hp hw
    exact ⟨h1,by rw [h3]; exact h2,by rw [h3]; exact he⟩
  · intro ⟨h1,h2,h3⟩
    exact List.mem_flatMap.mpr ⟨w.2,h3,List.mem_map.mpr
      ⟨w.1,hp.mem_erase_iff.mpr ⟨h2,h1⟩,by cases w; rfl⟩⟩

theorem duplicateWords_spec {ws : List Word} {w : Word} :
    w ∈ duplicateWords ws ↔ w ∈ ws ∧ w.2.1 < w.1 ∧ swapWord w ∈ ws := by
  simp [duplicateWords,isDuplicate]

theorem canonicalWords_spec {ws : List Word} {w : Word} :
    w ∈ canonicalWords ws ↔ w ∈ ws ∧ ¬(w.2.1 < w.1 ∧ swapWord w ∈ ws) := by
  simp [canonicalWords,isDuplicate]
  grind

theorem filter_partition_length {α : Type} (xs : List α) (p : α → Bool) :
    (xs.filter p).length+(xs.filter (fun x => !p x)).length=xs.length := by
  induction xs with
  | nil => simp
  | cons a as ih =>
    cases h : p a <;> simp [List.filter_cons,h] <;> omega

/-- Canonical representative list for the signed image. -/
theorem canonical_value_nodup {A : Int → Prop} (h : B3 A) (ws : List Word)
    (hn : ws.Nodup)
    (ha : ∀ w ∈ ws, A w.1 ∧ A w.2.1 ∧ A w.2.2 ∧
      w.1 ≠ w.2.2 ∧ w.2.1 ≠ w.2.2) :
    ((canonicalWords ws).map value).Nodup := by
  apply nodup_map_on _ _ (hn.sublist List.filter_sublist)
  intro x hx y hy eq
  obtain ⟨hx',hxc⟩ := canonicalWords_spec.mp hx
  obtain ⟨hy',hyc⟩ := canonicalWords_spec.mp hy
  obtain ⟨h1,h2,h3,h4,h5⟩ := ha x hx'
  obtain ⟨h6,h7,h8,h9,h10⟩ := ha y hy'
  obtain ⟨hd,hs⟩ := signed_unique h h1 h2 h3 h6 h7 h8
    (Ne.symm h4) (Ne.symm h5) (Ne.symm h9) (Ne.symm h10) eq
  rcases hs with ⟨hxy,hux⟩ | ⟨hxy,hux⟩
  · exact Prod.ext hxy (Prod.ext hux hd)
  · have hsw : swapWord x = y := Prod.ext hux (Prod.ext hxy hd)
    have hsw' : swapWord y = x := Prod.ext hxy.symm (Prod.ext hux.symm hd.symm)
    have hle : x.1 ≤ x.2.1 := by
      apply Classical.byContradiction
      intro hlt
      exact hxc ⟨by omega,hsw.symm ▸ hy'⟩
    have hle' : y.1 ≤ y.2.1 := by
      apply Classical.byContradiction
      intro hlt
      exact hyc ⟨by omega,hsw'.symm ▸ hx'⟩
    exact Prod.ext (by omega) (Prod.ext (by omega) hd)

theorem canonical_value_mem {ws : List Word} {z : Int} :
    z ∈ (canonicalWords ws).map value ↔ z ∈ ws.map value := by
  constructor
  · intro hz
    obtain ⟨w,hw,he⟩ := List.mem_map.mp hz
    exact List.mem_map.mpr ⟨w,(canonicalWords_spec.mp hw).1,he⟩
  · intro hz
    obtain ⟨w,hw,he⟩ := List.mem_map.mp hz
    by_cases hdup : w.2.1 < w.1 ∧ swapWord w ∈ ws
    · refine List.mem_map.mpr ⟨swapWord w,canonicalWords_spec.mpr ⟨hdup.2,?_⟩,?_⟩
      · simp only [swapWord]
        omega
      · simp only [value,swapWord] at *
        omega
    · exact List.mem_map.mpr ⟨w,canonicalWords_spec.mpr ⟨hw,hdup⟩,he⟩

def cancelledPairs (P : List Int) (E : List (Int × Int)) :=
  E.filter (fun e => decide (e.2 ∈ P))

theorem allWords_count_corrected (P : List Int) (E : List (Int × Int))
    (hp : P.Nodup) :
    (allWords P E).length+(cancelledPairs P E).length=P.length*E.length := by
  induction E with
  | nil => simp [allWords,cancelledPairs]
  | cons e es ih =>
    by_cases he : e.2 ∈ P
    · have hpos := List.length_pos_of_mem he
      simp only [allWords,List.flatMap_cons,List.length_append,anchorWords,List.length_map,
        cancelledPairs,List.filter_cons,he,decide_true,↓reduceIte,List.length_cons,
        List.length_erase_of_mem he,Nat.mul_succ] at *
      omega
    · simp only [allWords,List.flatMap_cons,List.length_append,anchorWords,List.length_map,
        cancelledPairs,List.filter_cons,he,decide_false, Bool.false_eq_true,↓reduceIte,
        List.erase_of_not_mem he,List.length_cons,Nat.mul_succ] at *
      omega

#print axioms canonical_value_nodup
#print axioms canonical_value_mem
#print axioms allWords_count_corrected
end GCLErdos41.MovingPrefix

namespace GCLErdos41.MovingPrefix

def bListRaw (P : List Int) (E : List (Int × Int)) (y : Int) : List Int :=
  (E.filter (fun e => decide (e.2=y ∧ e.1∈P))).map Prod.fst
def bList (P : List Int) (E : List (Int × Int)) (y : Int) : List Int :=
  (bListRaw P E y).mergeSort (fun a b => decide (a≤b))

theorem bList_mem {P : List Int} {E : List (Int × Int)} {y x : Int} :
    x ∈ bList P E y ↔ x ∈ P ∧ (x,y) ∈ E := by
  unfold bList
  rw [(List.mergeSort_perm _ _).mem_iff]
  constructor
  · intro h
    obtain ⟨e,he,hx⟩ := List.mem_map.mp h
    have hf := List.mem_filter.mp he
    have ⟨hy,hp⟩ := of_decide_eq_true hf.2
    have heq : e=(x,y) := Prod.ext hx hy
    exact ⟨hx ▸ hp,heq ▸ hf.1⟩
  · intro ⟨hp,he⟩
    exact List.mem_map.mpr ⟨(x,y),List.mem_filter.mpr ⟨he,by simp [hp]⟩,rfl⟩

theorem bList_sorted (P : List Int) (E : List (Int × Int)) (y : Int) (he : E.Nodup) :
    (bList P E y).Pairwise (· < ·) := by
  have hn : (bListRaw P E y).Nodup := by
    apply nodup_map_on _ _ (he.sublist List.filter_sublist)
    intro x hx z hz eq
    have h1 := (of_decide_eq_true (List.mem_filter.mp hx).2).1
    have h2 := (of_decide_eq_true (List.mem_filter.mp hz).2).1
    exact Prod.ext eq (h1.trans h2.symm)
  have hperm : (bList P E y).Perm (bListRaw P E y) := List.mergeSort_perm _ _
  have hs : (bList P E y).Pairwise (fun a b => decide (a≤b)=true) :=
    List.pairwise_mergeSort (by intro a b c hab hbc; simp_all; omega)
      (by intro a b; simp; omega) _
  exact strict_sorted (hperm.nodup_iff.mpr hn) (hs.imp (by intro a b h; simpa using h))

def duplicateEnumeration (P : List Int) (E : List (Int × Int)) (ys : List Int) : List Word :=
  ys.flatMap (fun y => (strictPairs (bList P E y)).map (fun e => (e.1,e.2,y)))

theorem duplicateEnumeration_nodup (P : List Int) (E : List (Int × Int))
    (ys : List Int) (he : E.Nodup) (hy : ys.Nodup) :
    (duplicateEnumeration P E ys).Nodup := by
  induction ys with
  | nil => simp [duplicateEnumeration]
  | cons y ys ih =>
    obtain ⟨hne,hn⟩ := List.nodup_cons.mp hy
    simp only [duplicateEnumeration,List.flatMap_cons,List.nodup_append]
    refine ⟨nodup_map_on _ _ (strictPairs_nodup _ (bList_sorted P E y he)) ?_,ih hn,?_⟩
    · intro x hx z hz eq
      exact Prod.ext (congrArg (fun w : Word => w.1) eq) (congrArg (fun w : Word => w.2.1) eq)
    · intro x hx z hz eq
      obtain ⟨e,hm,heq⟩ := List.mem_map.mp hx
      obtain ⟨v,hv,hvz⟩ := List.mem_flatMap.mp hz
      obtain ⟨f,hf,hfq⟩ := List.mem_map.mp hvz
      have hh : y=v := congrArg (fun w : Word => w.2.2) (heq.trans (eq.trans hfq.symm))
      exact hne (hh.symm ▸ hv)

theorem duplicateEnumeration_count (P : List Int) (E : List (Int × Int)) (ys : List Int) :
    2*(duplicateEnumeration P E ys).length =
      (ys.map (fun y => (bList P E y).length*((bList P E y).length-1))).sum := by
  induction ys with
  | nil => simp [duplicateEnumeration]
  | cons y ys ih =>
    have hc := strictPairs_count (bList P E y)
    simp only [duplicateEnumeration,List.flatMap_cons,List.length_append,List.length_map,
      List.map_cons,List.sum_cons] at *
    omega

theorem duplicateEnumeration_mem {P : List Int} {E : List (Int × Int)}
    {ys : List Int} {w : Word} (hp : P.Nodup) (he : E.Nodup)
    (ho : ∀ e ∈ E, e.2<e.1) (hy : ∀ e ∈ E, e.2∈ys) :
    w ∈ duplicateEnumeration P E ys ↔ w ∈ duplicateWords (allWords P E) := by
  constructor
  · intro hm
    obtain ⟨y,hy',hw⟩ := List.mem_flatMap.mp hm
    obtain ⟨e,he',heq⟩ := List.mem_map.mp hw
    obtain ⟨ha,hb,hlt⟩ := strictPairs_props (bList_sorted P E y he) he'
    obtain ⟨haP,haE⟩ := bList_mem.mp ha
    obtain ⟨hbP,hbE⟩ := bList_mem.mp hb
    have haO := ho (e.1,y) haE
    have hbO := ho (e.2,y) hbE
    subst w
    exact duplicateWords_spec.mpr ⟨(mem_allWords hp).mpr ⟨haP,by simpa using (Ne.symm (Int.ne_of_lt haO)),hbE⟩,
      hlt,(mem_allWords hp).mpr ⟨hbP,by change e.2 ≠ y; exact Ne.symm (Int.ne_of_lt hbO),haE⟩⟩
  · intro hm
    obtain ⟨hw,hlt,hsw⟩ := duplicateWords_spec.mp hm
    obtain ⟨ha,_,he1⟩ := (mem_allWords hp).mp hw
    obtain ⟨hb,_,he2⟩ := (mem_allWords hp).mp hsw
    have hbP : w.2.1 ∈ P := hb
    have he2' : (w.1,w.2.2) ∈ E := he2
    have hm1 := bList_mem.mpr ⟨ha,he2'⟩
    have hm2 := bList_mem.mpr ⟨hbP,he1⟩
    exact List.mem_flatMap.mpr ⟨w.2.2,hy w.2 he1,List.mem_map.mpr
      ⟨(w.1,w.2.1),strictPairs_complete (bList_sorted P E w.2.2 he) hm2 hm1 hlt,by cases w; rfl⟩⟩

/-- Exact cardinality correction, with the binomial sum multiplied by two.
Every denominator in E is covered by the duplicate-free list ys; extra
denominators contribute zero. The result is a duplicate-free complete
enumeration of the actual signed values. -/
theorem exact_duplicate_correction {A : Int → Prop} (h : B3 A)
    (P : List Int) (E : List (Int × Int)) (ys : List Int)
    (hp : P.Nodup) (he : E.Nodup) (hy : ys.Nodup)
    (ha : ∀ p ∈ P, A p) (hb : ∀ e ∈ E, A e.1 ∧ A e.2 ∧ e.2<e.1)
    (hys : ∀ e ∈ E, e.2 ∈ ys) :
    let U := (canonicalWords (allWords P E)).map value
    U.Nodup ∧
    (∀ z, z ∈ U ↔ z ∈ (allWords P E).map value) ∧
    2*U.length+2*(cancelledPairs P E).length+
      (ys.map (fun y => (bList P E y).length*((bList P E y).length-1))).sum
        = 2*P.length*E.length := by
  dsimp
  have hn := allWords_nodup P E hp he
  have hw : ∀ w ∈ allWords P E, A w.1 ∧ A w.2.1 ∧ A w.2.2 ∧
      w.1≠w.2.2 ∧ w.2.1≠w.2.2 := by
    intro w hw
    obtain ⟨h1,h2,h3⟩ := (mem_allWords hp).mp hw
    obtain ⟨h4,h5,h6⟩ := hb w.2 h3
    exact ⟨ha w.1 h1,h4,h5,h2,by omega⟩
  refine ⟨canonical_value_nodup h _ hn hw,fun _ => canonical_value_mem,?_⟩
  have hdn : (duplicateWords (allWords P E)).Nodup := hn.sublist List.filter_sublist
  have hen := duplicateEnumeration_nodup P E ys he hy
  have hm := fun w : Word => duplicateEnumeration_mem (w := w) hp he (fun e hm => (hb e hm).2.2) hys
  have hlen : (duplicateWords (allWords P E)).length=(duplicateEnumeration P E ys).length :=
    Nat.le_antisymm (nodup_length_le_cover _ _ hdn (fun {w} h => (hm w).mpr h))
      (nodup_length_le_cover _ _ hen (fun {w} h => (hm w).mp h))
  have hcnt := duplicateEnumeration_count P E ys
  have hsplit := filter_partition_length (allWords P E) (isDuplicate (allWords P E))
  change (duplicateWords (allWords P E)).length+(canonicalWords (allWords P E)).length =
    (allWords P E).length at hsplit
  have htotal := allWords_count_corrected P E hp
  simp only [List.length_map,Nat.mul_assoc]
  omega

#print axioms exact_duplicate_correction
end GCLErdos41.MovingPrefix

namespace GCLErdos41.MovingPrefix

/-- Full tail capacity with the actual difference values, not a selected sublist. -/
theorem full_tail_capacity {A : Int → Prop} (h : B3 A) (H : Nat) :
    4*(prefixSet A H).length*(differences (Tail A H) 1 (H : Int)).length+
      2*(prefixSet A H).length+
      (prefixSet A H).length*(prefixSet A H).length*((prefixSet A H).length-1)
      ≤ 6*H := by
  let ds := differences (Tail A H) 1 (H : Int)
  let es := ds.map (choosePair (Tail A H))
  have hen : es.Nodup := by
    apply nodup_map_on _ _ (differences_nodup _ _ _)
    intro x hx y hy he
    have h1 := (choosePair_spec (mem_differences.mp hx).1).2.2.2
    have h2 := (choosePair_spec (mem_differences.mp hy).1).2.2.2
    rw [he] at h1
    exact h1.symm.trans h2
  have heb : ∀ e ∈ es, A e.1 ∧ A e.2 ∧ (H : Int) < e.2 ∧
      e.2 < e.1 ∧ e.1-e.2 ≤ (H : Int) := by
    intro e he
    obtain ⟨d,hd,he'⟩ := List.mem_map.mp he
    obtain ⟨hd',_,hu⟩ := mem_differences.mp hd
    obtain ⟨ha,hb,hord,heq⟩ := choosePair_spec hd'
    subst e
    exact ⟨ha.1,hb.1,hb.2,hord,by omega⟩
  have hc := tail_capacity_exact_shadow h (prefixSet A H) es 1 H H
    (prefix_sorted _ _) hen (fun p hp => mem_prefix.mp hp) heb (by omega)
  have hr : (2*((H : Int)-1+2*(H : Int)+1).toNat : Nat) = 6*H := by omega
  rw [hr] at hc
  simpa [es,ds] using hc

/-- Exact block counts summed over the simultaneous ranked family. -/
theorem blocks_edge_count (bs : List RankedBlock) :
    (blockEdges bs).length = (bs.map (fun b => b.edges.length)).sum := by
  induction bs with
  | nil => rfl
  | cons b bs ih =>
    simp [blockEdges,List.flatMap_cons,List.length_append,ih]

/-- The refined ranked bound, retaining the actual hole locations. -/
theorem multiblock_hole_bound {A : Int → Prop} (h : B3 A)
    (P : List Int) (bs : List RankedBlock) (B : Int) (hp : P.Nodup)
    (ha : ∀ p ∈ P, A p ∧ 0 ≤ p)
    (hok : ∀ b ∈ bs, BlockOK A P b) (hdis : BlocksDisjoint bs)
    (hB : ∀ p ∈ P, ∀ e ∈ blockEdges bs, p+e.1-e.2 ≤ B) :
    2*((holes P B).take (P.length*(blockEdges bs).length)).sum ≤
      2*((blockEdges bs).length : Int)*P.sum+
      (P.length : Int)*(bs.map RankedBlock.budget).sum := by
  have hm := hole_weighted_moment h P (blockEdges bs) B hp
    (blocks_edges_nodup bs hok hdis) ha (by
      intro e he
      obtain ⟨b,hb,hbe⟩ := List.mem_flatMap.mp he
      obtain ⟨hs,_,hh⟩ := hok b hb
      obtain ⟨hx,hy,hord⟩ := ranked_pair_properties hs hbe
      exact ⟨(hh _ hx).1,(hh _ hy).1,hord,(hh _ hx).2.1,(hh _ hy).2.1⟩) hB
  have hu := Int.mul_le_mul_of_nonneg_left (blocks_sum_upper bs hok)
    (show 0 ≤ (P.length : Int) by omega)
  have hm' := hm.2
  grind

#print axioms full_tail_capacity
#print axioms multiblock_hole_bound
end GCLErdos41.MovingPrefix

namespace GCLErdos41.MovingPrefix

/-- Exact external-endpoint capacity even if the denominator is an anchor.
The old shadow is clipped to the same integer interval as the outputs. -/
theorem external_endpoint_capacity {A : Int → Prop} (h : B3 A)
    (P : List Int) (E : List (Int × Int)) (lo R t H : Int)
    (hp : P.Pairwise (· < ·)) (he : E.Nodup)
    (ha : ∀ p ∈ P, A p ∧ lo ≤ p ∧ p ≤ R)
    (hb : ∀ e ∈ E, A e.1 ∧ A e.2 ∧ e.2 < e.1 ∧
      e.1 ∉ P ∧ t ≤ e.1-e.2 ∧ e.1-e.2 ≤ t+H) :
    P.length*E.length+
      ((shadowList P).filter (fun z => decide (lo+t≤z ∧ z≤R+t+H))).length
      ≤ (R-lo+H+1).toNat+(cancelledPairs P E).length := by
  have hn := List.nodup_iff_pairwise_ne.mpr (hp.imp (by intro x y h; omega))
  let U := (allWords P E).map value
  let old := (shadowList P).filter (fun z => decide (lo+t≤z ∧ z≤R+t+H))
  have hu : U.Nodup := by
    apply nodup_map_on _ _ (allWords_nodup P E hn he)
    intro x hx y hy eq
    obtain ⟨hpx,hneX,hxe⟩ := (mem_allWords hn).mp hx
    obtain ⟨hpy,hneY,hyf⟩ := (mem_allWords hn).mp hy
    obtain ⟨he1,he2,heo,heout,_,_⟩ := hb x.2 hxe
    obtain ⟨hf1,hf2,hfo,hfout,_,_⟩ := hb y.2 hyf
    obtain ⟨hden,hs⟩ := signed_unique h (ha _ hpx).1 he1 he2 (ha _ hpy).1 hf1 hf2
      (Ne.symm hneX) (by omega) (Ne.symm hneY) (by omega) eq
    rcases hs with hsame | hswap
    · exact Prod.ext hsame.1 (Prod.ext hsame.2 hden)
    · exact False.elim (hfout (hswap.1 ▸ hpx))
  have hOld : old.Nodup := (shadowList_nodup h P hp (fun p hm => (ha p hm).1)).sublist List.filter_sublist
  have hsep : ∀ v ∈ U, ∀ z ∈ old, v ≠ z := by
    intro v hv z hz eq
    obtain ⟨w,hw,hwv⟩ := List.mem_map.mp hv
    obtain ⟨hmem,hne,he⟩ := (mem_allWords hn).mp hw
    obtain ⟨hx,hy,hord,hout,_,_⟩ := hb w.2 he
    obtain ⟨a,ham,b,hbm,c,hcm,hvc⟩ := (shadowList_mem hp).mp (List.mem_filter.mp hz).1
    have heq : value w=a+b-c := hwv.trans (eq.trans hvc)
    by_cases hca : c=a
    · exact signed_not_member h (ha _ hmem).1 hx hy (ha b hbm).1
        (Ne.symm hne) (by omega) (by dsimp [value] at heq; omega)
    by_cases hcb : c=b
    · exact signed_not_member h (ha _ hmem).1 hx hy (ha a ham).1
        (Ne.symm hne) (by omega) (by dsimp [value] at heq; omega)
    obtain ⟨_,hs⟩ := signed_unique h (ha _ hmem).1 hx hy (ha a ham).1
      (ha b hbm).1 (ha c hcm).1 (Ne.symm hne) (by omega) hca hcb heq
    rcases hs with hs | hs
    · exact hout (hs.2.symm ▸ hbm)
    · exact hout (hs.2.symm ▸ ham)
  have hnd := List.nodup_append.mpr ⟨hu,hOld,hsep⟩
  have hcap := integer_interval_capacity (U++old) (lo+t) (R+t+H) hnd (by
    intro z hz
    rcases List.mem_append.mp hz with hz | hz
    · obtain ⟨w,hw,heq⟩ := List.mem_map.mp hz
      obtain ⟨hm,_,he⟩ := (mem_allWords hn).mp hw
      obtain ⟨_,hl,hr⟩ := ha w.1 hm
      obtain ⟨_,_,_,_,hd,hd'⟩ := hb w.2 he
      rw [← heq]
      dsimp [value]
      omega
    · exact of_decide_eq_true (List.mem_filter.mp hz).2)
  have hcount := allWords_count_corrected P E hn
  simp only [List.length_append,U,List.length_map] at hcap
  have heq : R+t+H-(lo+t)+1=R-lo+H+1 := by omega
  rw [heq] at hcap
  change P.length*E.length+old.length ≤ _ 
  omega

#print axioms external_endpoint_capacity
end GCLErdos41.MovingPrefix

namespace GCLErdos41.MovingPrefix

def geometricLoad : List Int → Int
  | [] => 0
  | r::rs => r+2*geometricLoad rs

def geometricBudget : List Int → Int
  | [] => 0
  | r::rs => r*(r+1)+8*geometricBudget rs

/-- Weighted Cauchy bound specialized to the actual geometric scalar model.
The recurrence proves the inequality for arbitrary finite rank vectors. -/
theorem geometric_load_bound (rs : List Int) (hr : ∀ r ∈ rs, 0≤r) :
    geometricLoad rs * geometricLoad rs ≤ 2*geometricBudget rs := by
  induction rs with
  | nil => decide
  | cons r rs ih =>
    have h0 := hr r (by simp)
    have ht := ih (fun x hx => hr x (by simp [hx]))
    have hs : 0 ≤ (r-2*geometricLoad rs)*(r-2*geometricLoad rs) := by
      by_cases hh : 0≤r-2*geometricLoad rs
      · exact Int.mul_nonneg hh hh
      · exact Int.mul_nonneg_of_nonpos_of_nonpos (by omega) (by omega)
    simp only [geometricLoad,geometricBudget]
    grind

end GCLErdos41.MovingPrefix

namespace GCLErdos41.MovingPrefix

def geometricRanksOK (K : Int) : List Int → Prop
  | [] => True
  | r::rs => 0≤r ∧ r<K ∧ geometricRanksOK (2*K) rs

def geometricCount (K : Int) : List Int → Int
  | [] => 0
  | r::rs => r*K-r*(r+1)/2+geometricCount (2*K) rs

theorem geometric_count_bounds (K : Int) (rs : List Int) (hK : 0≤K)
    (hr : geometricRanksOK K rs) :
    0≤geometricCount K rs ∧ geometricCount K rs≤K*geometricLoad rs := by
  induction rs generalizing K with
  | nil => simp [geometricCount,geometricLoad]
  | cons r rs ih =>
    obtain ⟨h0,hlt,hrest⟩ := hr
    obtain ⟨hc0,hcu⟩ := ih (2*K) (by omega) hrest
    have hm := Int.mul_le_mul_of_nonneg_left (show r+1≤K by omega) h0
    have hm0 := Int.mul_nonneg h0 (show 0≤r+1 by omega)
    have hd : 0≤r*(r+1)/2 ∧ r*(r+1)/2≤r*(r+1) := by omega
    simp only [geometricCount,geometricLoad]
    grind

theorem geometric_budget_nonnegative (rs : List Int) (hr : ∀ r ∈ rs, 0≤r) :
    0≤geometricBudget rs := by
  induction rs with
  | nil => decide
  | cons r rs ih =>
    have h0 := hr r (by simp)
    have hm := Int.mul_nonneg h0 (show 0≤r+1 by omega)
    have ht := ih (fun x hx => hr x (by simp [hx]))
    simp only [geometricBudget]
    omega

theorem geometric_ranks_nonnegative (K : Int) (rs : List Int)
    (hr : geometricRanksOK K rs) : ∀ r ∈ rs, 0≤r := by
  induction rs generalizing K with
  | nil => simp
  | cons r rs ih =>
    obtain ⟨h0,_,ht⟩ := hr
    intro x hx
    rcases List.mem_cons.mp hx with hx | hx
    · exact hx.symm ▸ h0
    · exact ih (2*K) ht x hx

/-- The explicit geometric scalar relaxation satisfies every elementary
rank inequality (at nonnegative mean, the left side only decreases).
M is the initial diameter, K the initial population, n the prefix size. -/
theorem geometric_scalar_relaxation (n K M : Int) (rs : List Int)
    (hn : 0≤n) (hK : 2≤K) (hM : 2*(n+1)*K*K≤M)
    (hr : geometricRanksOK K rs) :
    let S := geometricCount K rs
    S*(n*S+1) ≤ M*geometricBudget rs := by
  dsimp
  let S := geometricCount K rs
  let T := geometricLoad rs
  let B := geometricBudget rs
  obtain ⟨hs,hst⟩ := geometric_count_bounds K rs (by omega) hr
  have hrt := geometric_ranks_nonnegative K rs hr
  have ht := geometric_load_bound rs hrt
  have hb := geometric_budget_nonnegative rs hrt
  change 0≤S at hs
  change S≤K*T at hst
  change T*T≤2*B at ht
  change 0≤B at hb
  have hkt : 0≤K*T := by omega
  have h1 := Int.mul_le_mul_of_nonneg_right hst hs
  have h2 := Int.mul_le_mul_of_nonneg_left hst hkt
  have hkk := Int.mul_nonneg (show 0≤K by omega) (show 0≤K by omega)
  have h3 := Int.mul_le_mul_of_nonneg_left ht hkk
  have h4 : S*S≤2*K*K*B := by grind
  have h5 := Int.mul_le_mul_of_nonneg_left h4 (show 0≤n+1 by omega)
  have h6 := Int.mul_le_mul_of_nonneg_right hM hb
  have hs2 : S≤S*S := by
    by_cases h0 : S=0
    · simp [h0]
    · have hm := Int.mul_nonneg hs (show 0≤S-1 by omega)
      grind
  change S*(n*S+1)≤M*B
  grind

#print axioms geometric_scalar_relaxation
end GCLErdos41.MovingPrefix

namespace GCLErdos41.MovingPrefix

/-- Quantitative short-prefix consequence of the ranked inequality, in
integer arithmetic. q controls the relative error. m is the prefix sum. -/
theorem short_prefix_quantitative (n k r s m L q : Int)
    (hn : 0<n) (hk : 0<k) (hr : 0<r) (hq : 3≤q)
    (hs : 2*s=2*r*k-r*(r+1))
    (hrq : q≤r+1) (hrk : q*(r+1)≤k) (hkr : k≤2*q*r)
    (hm : 0≤m) (hsmall : 4*q*q*m≤n*n*k*k)
    (hbound : n*s*(n*s+1)≤2*s*m+n*r*(r+1)*L) :
    q*q*q*L≥(q-1)*(q-1)*(q-2)*n*k*k := by
  have hrp : 0<r+1 := by omega
  have hq0 : 0≤q := by omega
  have hq1 : 0≤q-1 := by omega
  have hq2 : 0≤q-2 := by omega
  have hp : 0≤r*k := Int.mul_nonneg (by omega) (by omega)
  have h1 := Int.mul_le_mul_of_nonneg_left hrk (show 0≤r by omega)
  have h2 : 0≤r*(r+1) := Int.mul_nonneg (by omega) (by omega)
  have h3 : q*s≥(q-1)*r*k := by
    have hx : q*(r*(r+1))≤r*k := by grind only
    have hy : q*(2*s)=q*(2*r*k-r*(r+1)) := congrArg (fun x => q*x) hs
    have hz : 2*(q*s)=2*q*(r*k)-q*(r*(r+1)) := by grind only
    have hw := Int.mul_nonneg hq0 hp
    grind only
  have h5 := Int.mul_nonneg hq1 hp
  have hs0 : 0≤s := by
    by_cases hh : 0≤s
    · exact hh
    · have hh' := Int.mul_neg_of_pos_of_neg (show 0<q by omega) (show s<0 by omega)
      grind
  have hnn : 0≤n*n := Int.mul_nonneg (by omega) (by omega)
  have hnk : 0≤n*n*k := Int.mul_nonneg hnn (by omega)
  have hm1 := Int.mul_le_mul_of_nonneg_left hkr hnk
  have hm2 : 4*q*q*m≤2*q*n*n*r*k := by grind
  have hm3 : 2*q*m≤n*n*r*k := by
    apply Int.le_of_mul_le_mul_left (a := 2*q)
    · grind
    · omega
  have hqbound := Int.mul_le_mul_of_nonneg_left hbound hq0
  have hm4 := Int.mul_le_mul_of_nonneg_left hm3 hs0
  have hspos := Int.mul_nonneg (show 0≤n by omega) hs0
  have hqns := Int.mul_nonneg hq0 hspos
  have hmain : n*n*s*(q*s-r*k)≤q*n*r*(r+1)*L := by grind only
  have h6 : (q-2)*r*k≤q*s-r*k := by grind
  have h7 := Int.mul_le_mul_of_nonneg_left h6 (Int.mul_nonneg hnn hs0)
  have h8 := Int.mul_le_mul_of_nonneg_left (show (q-1)*r*k≤q*s by omega)
      (Int.mul_nonneg hnn (Int.mul_nonneg hq2 hp))
  have h9 := Int.mul_le_mul_of_nonneg_left (show n*n*s*((q-2)*r*k)≤q*n*r*(r+1)*L by grind) hq0
  have h10 : (q-1)*(q-2)*n*n*r*r*k*k≤q*q*n*r*(r+1)*L := by grind
  have h11 := Int.mul_le_mul_of_nonneg_left h10 hq0
  have h12 : (q-1)*(r+1)≤q*r := by grind
  have h13 := Int.mul_le_mul_of_nonneg_left h12
    (Int.mul_nonneg (Int.mul_nonneg hq1 hq2) (Int.mul_nonneg hnn (Int.mul_nonneg hp (show 0≤k by omega))))
  have h14 : (q-1)*(q-1)*(q-2)*n*k*k*(n*r*(r+1))≤(q*q*q*L)*(n*r*(r+1)) := by grind
  exact Int.le_of_mul_le_mul_right h14 (Int.mul_pos (Int.mul_pos hn hr) hrp)

#print axioms short_prefix_quantitative
end GCLErdos41.MovingPrefix

namespace GCLErdos41.MovingPrefix

/-- The rank is constructed, rather than assumed to exist. This is the
epsilon form of the short-prefix asymptotic, with coefficient tending to one
as q grows and all hypotheses expressed by finite integer inequalities. -/
theorem short_prefix_epsilon {A : Int → Prop} (h : B3 A)
    (P Z : List Int) (lo hi q : Int)
    (hp : P.Nodup) (hz : Z.Pairwise (· < ·)) (hn : 0<P.length)
    (ha : ∀ p ∈ P, A p ∧ 0≤p)
    (hb : ∀ z ∈ Z, A z ∧ z ∉ P ∧ lo≤z ∧ z≤hi)
    (hq : 3≤q) (hk : q*(q+1)≤(Z.length : Int))
    (hsmall : 4*q*q*P.sum≤(P.length : Int)*(P.length : Int)*(Z.length : Int)*(Z.length : Int)) :
    q*q*q*(hi-lo)≥(q-1)*(q-1)*(q-2)*(P.length : Int)*(Z.length : Int)*(Z.length : Int) := by
  let k : Int := Z.length
  let r : Int := k/q-1
  have hqp : 0<q := by omega
  have hd := Int.mul_ediv_add_emod k q
  have he := Int.emod_nonneg k (show q≠0 by omega)
  have hem := Int.emod_lt_of_pos k hqp
  have hkrq : q+1≤k/q := (Int.le_ediv_iff_mul_le hqp).mpr (by grind only)
  have hr : 0<r := by dsimp [r]; omega
  have hrq : q≤r+1 := by dsimp [r]; omega
  have hrk : q*(r+1)≤k := by dsimp [r]; grind only
  have hr2 : 2≤r := by dsimp [r]; omega
  have hrr := Int.mul_le_mul_of_nonneg_left (show r+2≤2*r by omega) (show 0≤q by omega)
  have hkr : k≤2*q*r := by
    have hh : k<q*(r+2) := by dsimp [r]; grind only
    grind only
  have hkpos : 0<k := by
    have hh := Int.mul_pos hqp (show 0<r+1 by omega)
    omega
  have hrc : r≤k := by
    have hh := Int.mul_le_mul_of_nonneg_right (show 1≤q by omega) (show 0≤r+1 by omega)
    grind only
  let rr := r.toNat
  have hcast : (rr : Int)=r := by dsimp [rr]; omega
  have hrrk : rr≤Z.length := by omega
  have hsNat := ranked_count Z rr hrrk
  have hsInt : 2*((rankedPairs Z rr).length : Int)+(rr : Int)*((rr : Int)+1)=2*(rr : Int)*(Z.length : Int) := by exact_mod_cast hsNat
  rw [hcast] at hsInt
  have hs : 2*((rankedPairs Z rr).length : Int)=2*r*k-r*(r+1) := by
    grind only
  have hbd := single_block_ranked_bound h P Z rr lo hi hp hz hrrk ha hb
  dsimp at hbd
  rw [hcast] at hbd
  have hsum : ∀ xs : List Int, (∀ x ∈ xs, 0≤x) → 0≤xs.sum := by
    intro xs hx
    induction xs with
    | nil => decide
    | cons x xs ih =>
      have hx0 := hx x (by simp)
      have hxs := ih (fun y hy => hx y (by simp [hy]))
      simp only [List.sum_cons]
      omega
  have hm := hsum P (fun p hp' => (ha p hp').2)
  exact short_prefix_quantitative (P.length : Int) k r _ P.sum (hi-lo) q
    (by omega) hkpos hr hq hs hrq hrk hkr hm hsmall hbd

#print axioms short_prefix_epsilon
end GCLErdos41.MovingPrefix

namespace GCLErdos41.MovingPrefix

/-- The abstract exponent-only countermodel. Not asserted to be a B3
difference set. Every base-eight digit is one of 0,1,2,3. -/
def DigitOK (n : Nat) : Prop := ∀ i : Nat, n / 8^i % 8 < 4

theorem digitOK_step (n : Nat) : DigitOK n ↔ n%8<4 ∧ DigitOK (n/8) := by
  constructor
  · intro h
    refine ⟨by simpa using h 0,?_⟩
    intro i
    rw [Nat.div_div_eq_div_mul]
    have hi := h (i+1)
    rw [Nat.pow_succ,Nat.mul_comm (8^i) 8] at hi
    exact hi
  · intro ⟨h0,ht⟩ i
    cases i with
    | zero => simpa using h0
    | succ i =>
      rw [Nat.pow_succ,Nat.mul_comm (8^i) 8,←Nat.div_div_eq_div_mul]
      exact ht i

def digitList : Nat → List Nat
  | 0 => [0]
  | j+1 => (List.range 4).flatMap (fun d => (digitList j).map (fun a => 8*a+d))

theorem digitList_mem (j n : Nat) : n∈digitList j ↔ n<8^j ∧ DigitOK n := by
  induction j generalizing n with
  | zero =>
    simp only [digitList,List.mem_singleton,Nat.pow_zero]
    constructor
    · intro h; subst n
      exact ⟨by decide,by intro i; simp⟩
    · intro h; omega
  | succ j ih =>
    simp only [digitList,List.mem_flatMap,List.mem_map,List.mem_range]
    constructor
    · intro ⟨d,hd,a,ha,he⟩
      obtain ⟨ha0,haD⟩ := (ih a).mp ha
      have hd0 : n%8=d := by omega
      have ha1 : n/8=a := by omega
      refine ⟨?_,(digitOK_step n).mpr ⟨by omega,by rw [ha1]; exact haD⟩⟩
      rw [Nat.pow_succ]
      omega
    · intro ⟨hn,hD⟩
      obtain ⟨hd,ha⟩ := (digitOK_step n).mp hD
      have hq : n/8<8^j := (Nat.div_lt_iff_lt_mul (by decide : 0<8)).mpr (by simpa [Nat.pow_succ] using hn)
      exact ⟨n%8,hd,n/8,(ih _).mpr ⟨hq,ha⟩,Nat.div_add_mod n 8⟩

theorem digitList_count (j : Nat) : (digitList j).length=4^j := by
  induction j with
  | zero => decide
  | succ j ih =>
    have hl : ∀ ds : List Nat, (ds.flatMap (fun d => (digitList j).map (fun a => 8*a+d))).length=ds.length*(digitList j).length := by
      intro ds
      induction ds with
      | nil => simp
      | cons d ds ihd =>
        simp only [List.flatMap_cons,List.length_append,List.length_map,List.length_cons,ihd,Nat.add_mul,Nat.one_mul]
        omega
    simp only [digitList,hl,List.length_range,ih,Nat.pow_succ]
    omega

theorem digitList_nodup (j : Nat) : (digitList j).Nodup := by
  induction j with
  | zero => simp [digitList]
  | succ j ih =>
    have hn : ∀ ds : List Nat, ds.Nodup → (∀ d∈ds,d<4) →
        (ds.flatMap (fun d => (digitList j).map (fun a => 8*a+d))).Nodup := by
      intro ds hd hb
      induction ds with
      | nil => simp
      | cons d ds ihd =>
        obtain ⟨hd0,hdt⟩ := List.nodup_cons.mp hd
        have hdb := hb d (by simp)
        have htail : ∀ e∈ds,e<4 := fun e he => hb e (by simp [he])
        simp only [List.flatMap_cons,List.nodup_append]
        refine ⟨nodup_map_on _ _ ih (by intro x hx y hy he; omega),ihd hdt htail,?_⟩
        intro x hx y hy he
        obtain ⟨a,ha,hax⟩ := List.mem_map.mp hx
        obtain ⟨e,he',hy'⟩ := List.mem_flatMap.mp hy
        obtain ⟨b,hb,hby⟩ := List.mem_map.mp hy'
        have heb := htail e he'
        have hh : d=e := by omega
        exact hd0 (hh.symm ▸ he')
    exact hn (List.range 4) List.nodup_range (fun d hd => List.mem_range.mp hd)

theorem digitOK_remainder (n j : Nat) (h : DigitOK n) :
    DigitOK (n%8^j) := by
  intro i
  by_cases hi : i<j
  · have hj : 8^j=8^i*(8^(j-i-1)*8) := by
      rw [←Nat.pow_succ,←Nat.pow_add]
      congr 1
      omega
    rw [hj,Nat.mod_mul_right_div_self,Nat.mod_mul_left_mod]
    exact h i
  · have hpow := Nat.pow_le_pow_right (by decide : 0<8) (show j≤i by omega)
    have hm := Nat.mod_lt n (show 0<8^j from Nat.pow_pos (by decide))
    rw [Nat.div_eq_of_lt (Nat.lt_of_lt_of_le hm hpow)]
    decide

/-- Actual finite interval enumeration of the infinite digit model. -/
noncomputable def digitWindow (t H : Nat) : List Nat :=
  ((List.range H).map (fun i => t+i)).filter (fun n => @decide (DigitOK n) (Classical.propDecidable _))

theorem digitWindow_mem {t H n : Nat} :
    n∈digitWindow t H ↔ t≤n ∧ n<t+H ∧ DigitOK n := by
  classical
  simp only [digitWindow,List.mem_filter,List.mem_map,List.mem_range,decide_eq_true_eq]
  constructor
  · intro ⟨⟨i,hi,he⟩,hd⟩
    exact ⟨by omega,by omega,hd⟩
  · intro ⟨hl,hu,hd⟩
    exact ⟨⟨n-t,by omega,by omega⟩,hd⟩

theorem digitWindow_nodup (t H : Nat) : (digitWindow t H).Nodup :=
  (nodup_map_on _ _ List.nodup_range (by intro x hx y hy he; omega)).sublist List.filter_sublist

/-- Exactly 4^j initial points, using both inclusion directions. -/
theorem digit_initial_count (j : Nat) : (digitWindow 0 (8^j)).length=4^j := by
  have hsub : ∀ n : Nat, n∈digitWindow 0 (8^j) ↔ n∈digitList j := by
    intro n
    rw [digitWindow_mem,digitList_mem]
    simp
  have h1 := nodup_length_le_cover _ _ (digitWindow_nodup 0 (8^j)) (fun {n} h => (hsub n).mp h)
  have h2 := nodup_length_le_cover _ _ (digitList_nodup j) (fun {n} h => (hsub n).mpr h)
  rw [digitList_count] at h1 h2
  omega

/-- Every interval of length at most 8^j meets at most two aligned blocks.
Each actual occupied residue belongs to the exact finite digit list. -/
theorem digit_uniform_aligned (t H j : Nat) (hH : H≤8^j) :
    (digitWindow t H).length≤2*4^j := by
  let m := 8^j
  let q := t/m
  have hm : 0<m := Nat.pow_pos (by decide)
  let cover := ((digitList j).map (fun r => q*m+r)) ++
    ((digitList j).map (fun r => (q+1)*m+r))
  have hsub : digitWindow t H ⊆ cover := by
    intro n hn
    obtain ⟨hl,hu,hd⟩ := digitWindow_mem.mp hn
    have htd := Nat.div_add_mod t m
    have htr := Nat.mod_lt t hm
    have hnd := Nat.div_add_mod n m
    have hnr := Nat.mod_lt n hm
    have hlo : q≤n/m := Nat.div_le_div_right hl
    have hhi : n/m<q+2 := (Nat.div_lt_iff_lt_mul hm).mpr (by
      change m*q+t%m=t at htd
      change H≤m at hH
      have hh : n<(q+2)*m := by grind only
      exact hh)
    have hres : n%m∈digitList j :=
      (digitList_mem j _).mpr ⟨hnr,digitOK_remainder n j hd⟩
    apply List.mem_append.mpr
    rcases (show n/m=q ∨ n/m=q+1 by omega) with hh | hh
    · left
      exact List.mem_map.mpr ⟨n%m,hres,by rw [hh] at hnd; grind only⟩
    · right
      exact List.mem_map.mpr ⟨n%m,hres,by rw [hh] at hnd; grind only⟩
  have hc := nodup_length_le_cover _ _ (digitWindow_nodup t H) hsub
  simpa [cover,List.length_append,List.length_map,digitList_count,Nat.two_mul] using hc

#print axioms digit_initial_count
#print axioms digit_uniform_aligned
end GCLErdos41.MovingPrefix

namespace GCLErdos41.MovingPrefix

theorem digit_scale (H : Nat) (hH : 0<H) :
    ∃ j : Nat, 8^j≤H ∧ H<8^(j+1) := by
  induction H using Nat.strongRecOn with
  | ind H ih =>
    by_cases hh : H<8
    · exact ⟨0,by simpa using hH,by simpa using hh⟩
    · obtain ⟨j,hl,hu⟩ := ih (H/8) (by omega) (by omega)
      refine ⟨j+1,?_,?_⟩
      · rw [Nat.pow_succ]; omega
      · rw [Nat.pow_succ]; omega

theorem digit_power_identity (j : Nat) : (4^j)^3=(8^j)^2 := by
  induction j with
  | zero => decide
  | succ j ih => simp only [Nat.pow_succ 4 j,Nat.pow_succ 8 j]; grind only

/-- Global exponent-only countermodel, with constants expressed by cubes. -/
theorem digit_exponent_model (t H : Nat) (hH : 0<H) :
    (digitWindow t H).length^3≤512*H^2 ∧
    H^2≤64*(digitWindow 0 H).length^3 := by
  obtain ⟨j,hl,hu⟩ := digit_scale H hH
  have h1 := digit_uniform_aligned t H (j+1) (Nat.le_of_lt hu)
  have h2 := Nat.pow_le_pow_left h1 3
  have h3 := Nat.pow_le_pow_left hl 2
  have heq := digit_power_identity j
  have hsub : digitWindow 0 (8^j) ⊆ digitWindow 0 H := by
    intro n hn
    obtain ⟨_,hn',hd⟩ := digitWindow_mem.mp hn
    exact digitWindow_mem.mpr ⟨by omega,by omega,hd⟩
  have h4 := nodup_length_le_cover _ _ (digitWindow_nodup 0 (8^j)) hsub
  rw [digit_initial_count] at h4
  have h5 := Nat.pow_le_pow_left h4 3
  have h6 := Nat.pow_le_pow_left (Nat.le_of_lt hu) 2
  rw [Nat.pow_succ 4 j] at h2
  rw [Nat.pow_succ 8 j] at h6
  constructor <;> grind only

#print axioms digit_exponent_model
end GCLErdos41.MovingPrefix

namespace GCLErdos41.MovingPrefix

/-- Initial difference lower bound with the original constant c²/4,
in exact cubed arithmetic. -/
theorem persistent_initial_lower {A : Int → Prop} (h : B3 A)
    (a b N₀ : Nat) (ha : 0<a) (hd : Persistent A a b N₀) :
    ∀ H : Nat, max N₀ (b^3+1)≤H →
      a^6*H^2≤64*b^6*(differences A 1 (H:Int)).length^3 := by
  intro H hH
  let n := (prefixSet A H).length
  let D := (differences A 1 (H:Int)).length
  have hN := Nat.le_trans (Nat.le_max_left N₀ (b^3+1)) hH
  have hB := Nat.le_trans (Nat.le_max_right N₀ (b^3+1)) hH
  have hden : a^3*H≤b^3*n^3 := hd H hN
  have hn : 2≤n := by
    apply Classical.byContradiction
    intro hn'
    have hh := Nat.pow_le_pow_left (show n≤1 by omega) 3
    have hh' : b^3*n^3≤b^3 := by simpa using Nat.mul_le_mul_left (b^3) hh
    have hh'' := Nat.le_trans (Nat.le_mul_of_pos_left H (Nat.pow_pos ha)) (Nat.le_trans hden hh')
    omega
  have hdiff : n*(n-1)≤2*D := block_difference_supply h (prefixSet A H) 1 (H:Int)
    (prefix_sorted _ _) (by
      intro z hz
      obtain ⟨hA,hl,hu⟩ := mem_prefix.mp hz
      exact ⟨hA,hl,by omega⟩)
  have hmul := Nat.mul_le_mul_left n (show n≤2*(n-1) by omega)
  have hn2 : n^2≤4*D := by
    have h0 : n^2≤2*(n*(n-1)) := by grind
    have hh := Nat.mul_le_mul_left 2 hdiff
    omega
  have h1 : a^6*H^2≤b^6*n^6 := by
    simpa only [Nat.mul_pow, ← Nat.pow_mul] using Nat.pow_le_pow_left hden 2
  have h2 : n^6≤64*D^3 := by
    simpa only [Nat.mul_pow, ← Nat.pow_mul] using Nat.pow_le_pow_left hn2 3
  have h3 := Nat.mul_le_mul_left (b^6) h2
  exact Nat.le_trans h1 (by simpa only [Nat.mul_assoc,Nat.mul_left_comm,Nat.mul_comm] using h3)

#print axioms persistent_initial_lower
end GCLErdos41.MovingPrefix
