import Lean

/-! Exact signed-word uniqueness and moving-prefix transport kernel checks.
The six disjuncts express equality of three-element multisets, with repetition
allowed. The finite-cardinality and infinite-density deductions remain written
proofs; no additional mathematical axioms are postulated. -/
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
