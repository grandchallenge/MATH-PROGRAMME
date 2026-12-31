import Std
namespace Cognition

-- Project a trace onto the labels of fresh reservations, newest first.
inductive Reach (allow : Nat → Prop) (cap : Nat) : List Nat → Prop where
  | initial : Reach allow cap []
  | start {xs k} : Reach allow cap xs → allow k → xs.length < cap →
      Reach allow cap (k :: xs)
  | inert {xs} : Reach allow cap xs → Reach allow cap xs

theorem bounded {A B xs} (h : Reach A B xs) :
    xs.length ≤ B ∧ ∀ k ∈ xs, A k := by
  induction h with
  | initial => simp
  | inert _ ih => exact ih
  | start _ ok spare ih =>
    constructor
    · exact spare
    · intro k hk
      rcases List.mem_cons.mp hk with rfl | m
      · exact ok
      · exact ih.2 k m

-- Every direct premise of a supported receipt must be supported.
variable {parent : Nat → Nat → Prop} {valid dead : Nat → Prop}
inductive Live (parent : Nat → Nat → Prop) (valid dead : Nat → Prop) : Nat → Prop where
  | intro (x) : valid x → ¬dead x → (∀ y, parent x y → Live parent valid dead y) →
      Live parent valid dead x

inductive Path (parent : Nat → Nat → Prop) : Nat → Nat → Prop where
  | refl (x) : Path parent x x
  | step {x y z} : parent x y → Path parent y z → Path parent x z

theorem withdrawal {x z} (p : Path parent x z) (d : dead z) :
    ¬Live parent valid dead x := by
  induction p with
  | refl => rintro ⟨_, _, hn, _⟩; exact hn d
  | step edge _ ih =>
    intro h
    cases h with
    | intro _ _ _ all => exact ih d (all _ edge)

theorem replay {S E : Type} (step : S → E → S) (s : S) (a b : List E) :
    (a ++ b).foldl step s = b.foldl step (a.foldl step s) :=
  List.foldl_append

-- a and b count probes through the first acceptable witness.
-- h is the overhead measured in the same units, paid only on pooling.
def splitOK (a b k : Nat) := a ≤ k ∧ b ≤ k
def poolOK (a b k h : Nat) := a + b + h ≤ 2*k

theorem dominates {a b k} (hs : splitOK a b k) : poolOK a b k 0 := by
  unfold splitOK at hs
  unfold poolOK
  omega

theorem strictGain (a b k h : Nat) :
    (poolOK a b k h ∧ ¬splitOK a b k) ↔
    (k < a ∧ (a-k)+h ≤ k-b ∧ b ≤ k) ∨
    (k < b ∧ (b-k)+h ≤ k-a ∧ a ≤ k) := by
  unfold splitOK poolOK
  omega

theorem loss (a b k h : Nat) :
    (splitOK a b k ∧ ¬poolOK a b k h) ↔
    (a ≤ k ∧ b ≤ k ∧ (k-a)+(k-b) < h) := by
  unfold splitOK poolOK
  omega

#print axioms dominates
#print axioms strictGain
#print axioms loss
#print axioms bounded
#print axioms withdrawal
#print axioms replay
end Cognition
