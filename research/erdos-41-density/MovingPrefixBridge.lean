import MovingPrefixTransport
import Mathlib.Analysis.SpecialFunctions.Pow.Real
import Mathlib.Algebra.Order.Chebyshev
import Mathlib.Data.Real.Archimedean
import Mathlib.Tactic

open scoped BigOperators
namespace GCLErdos41.MovingPrefix

theorem root_cube (x : ℝ) (hx : 0 ≤ x) :
    (x ^ (1/3 : ℝ))^3 = x := by
  rw [← Real.rpow_natCast, ← Real.rpow_mul hx]
  norm_num

theorem two_thirds_cube (x : ℝ) (hx : 0 ≤ x) :
    (x ^ (2/3 : ℝ))^3 = x^2 := by
  rw [← Real.rpow_natCast, ← Real.rpow_mul hx]
  norm_num

/-- Exact correspondence between an arbitrary rational density constant and
the integer hypothesis of the core theorem. -/
theorem persistent_of_real {A : Int → Prop} (c : ℝ) (hc : 0<c)
    (N : Nat) (hd : ∀ H : Nat, N ≤ H →
      c * (H:ℝ)^(1/3:ℝ) ≤ ((prefixSet A H).length:ℝ)) :
    ∃ a b : Nat, 0<a ∧ 0<b ∧ (a:ℝ)/(b:ℝ)<c ∧ Persistent A a b N := by
  obtain ⟨q,hq,hqc⟩ := exists_rat_btwn hc
  let a := q.num.toNat
  let b := q.den
  have hnum : 0<q.num := Rat.num_pos.mpr (Rat.cast_pos.mp hq)
  have ha : 0<a := by dsimp [a]; omega
  have hb : 0<b := q.den_pos
  have hcast : (a:ℝ)=(q.num:ℝ) := by exact_mod_cast (Int.toNat_of_nonneg (show 0≤q.num by omega))
  have hqeq : (a:ℝ)/(b:ℝ)=(q:ℝ) := by rw [Rat.cast_def,hcast]
  refine ⟨a,b,ha,hb,by rwa [hqeq],?_⟩
  intro H hH
  have hroot := Real.rpow_nonneg (show 0≤(H:ℝ) by positivity) (1/3:ℝ)
  have hle : ((a:ℝ)/(b:ℝ))*(H:ℝ)^(1/3:ℝ) ≤ ((prefixSet A H).length:ℝ) := by
    rw [hqeq]
    exact (mul_le_mul_of_nonneg_right hqc.le hroot).trans (hd H hH)
  rw [div_mul_eq_mul_div] at hle
  have hmul := (div_le_iff₀ (show 0<(b:ℝ) by exact_mod_cast hb)).mp hle
  have hpow := pow_le_pow_left₀ (show 0≤(a:ℝ)*(H:ℝ)^(1/3:ℝ) by positivity) hmul 3
  rw [mul_pow,root_cube _ (by positivity),mul_pow] at hpow
  exact_mod_cast (show (a:ℝ)^3*(H:ℝ)≤(b:ℝ)^3*((prefixSet A H).length:ℝ)^3 by
    calc
      _ ≤ ((prefixSet A H).length:ℝ)^3*(b:ℝ)^3 := hpow
      _ = _ := by ring)

/-- The exact exponent bound, expressed with genuine real powers. -/
theorem cubed_upper_to_real (a b H D : Nat) (ha : 0<a)
    (h : a^3*D^3≤(8*b)^3*H^2) :
    (D:ℝ)≤(8*(b:ℝ)/(a:ℝ))*(H:ℝ)^(2/3:ℝ) := by
  have hr : (a:ℝ)^3*(D:ℝ)^3≤(8*(b:ℝ))^3*(H:ℝ)^2 := by exact_mod_cast h
  have hroot := two_thirds_cube (H:ℝ) (by positivity)
  have hp : ((a:ℝ)*(D:ℝ))^3≤((8*(b:ℝ))*(H:ℝ)^(2/3:ℝ))^3 := by
    simpa only [mul_pow,hroot] using hr
  have hl := (pow_le_pow_iff_left₀ (by positivity) (by positivity) (by decide : (3:Nat)≠0)).mp hp
  rw [div_mul_eq_mul_div]
  apply (le_div_iff₀ (show 0<(a:ℝ) by exact_mod_cast ha)).mpr
  simpa [mul_comm (D:ℝ) (a:ℝ)] using hl

end GCLErdos41.MovingPrefix

namespace GCLErdos41.MovingPrefix

theorem cubed_lower_to_real (a b H D : Nat) (hb : 0<b)
    (h : a^6*H^2≤64*b^6*D^3) :
    ((a:ℝ)^2/(4*(b:ℝ)^2))*(H:ℝ)^(2/3:ℝ)≤(D:ℝ) := by
  have hr : (a:ℝ)^6*(H:ℝ)^2≤64*(b:ℝ)^6*(D:ℝ)^3 := by exact_mod_cast h
  have hp : ((a:ℝ)^2*(H:ℝ)^(2/3:ℝ))^3≤(4*(b:ℝ)^2*(D:ℝ))^3 := by
    rw [mul_pow,two_thirds_cube _ (by positivity)]
    calc
      _ = (a:ℝ)^6*(H:ℝ)^2 := by ring
      _ ≤ 64*(b:ℝ)^6*(D:ℝ)^3 := hr
      _ = _ := by ring
  have hl := (pow_le_pow_iff_left₀ (by positivity) (by positivity) (by decide : (3:Nat)≠0)).mp hp
  rw [div_mul_eq_mul_div]
  apply (div_le_iff₀ (show 0<4*(b:ℝ)^2 by positivity)).mpr
  simpa only [mul_comm (D:ℝ) (4*(b:ℝ)^2)] using hl

/-- The simultaneous uniform upper, initial lower, and tail lower bounds
for arbitrary real positive density, not a rational-density assumption.
All quantifiers and constants are explicit (Landau notation unpacked). -/
theorem persistent_real_difference_bounds {A : Int → Prop} (h : B3 A)
    (c : ℝ) (hc : 0<c) (N : Nat)
    (hd : ∀ H : Nat, N≤H → c*(H:ℝ)^(1/3:ℝ)≤((prefixSet A H).length:ℝ)) :
    ∃ U V : ℝ, 0<U ∧ 0<V ∧ ∃ N' : Nat, ∀ H : Nat, N'≤H →
      (∀ t : Int, ((differences A t (t+(H:Int))).length:ℝ)≤U*(H:ℝ)^(2/3:ℝ)) ∧
      V*(H:ℝ)^(2/3:ℝ)≤((differences A 1 (H:Int)).length:ℝ) ∧
      V*(H:ℝ)^(2/3:ℝ)≤((differences (Tail A H) 1 (H:Int)).length:ℝ) := by
  obtain ⟨a,b,ha,hb,_,hp⟩ := persistent_of_real c hc N hd
  let K := 216*b^3
  let C := b*(K-1)
  have hk : 2≤K := by dsimp [K]; have hh := Nat.one_le_pow 3 b hb; omega
  have hC : 0<C := Nat.mul_pos hb (by omega)
  let U : ℝ := 8*(b:ℝ)/(a:ℝ)
  let V₁ : ℝ := (a:ℝ)^2/(4*(b:ℝ)^2)
  let V₂ : ℝ := (a:ℝ)^2/(4*(C:ℝ)^2)
  refine ⟨U,min V₁ V₂,by dsimp [U]; positivity,lt_min (by dsimp [V₁]; positivity) (by dsimp [V₂]; positivity),
    max (max N (b^3+1)) (max N (C^3+1)),?_⟩
  intro H hH
  have hH1 := le_trans (le_max_left (max N (b^3+1)) (max N (C^3+1))) hH
  have hH2 := le_trans (le_max_right (max N (b^3+1)) (max N (C^3+1))) hH
  have hr : 0≤(H:ℝ)^(2/3:ℝ) := by positivity
  refine ⟨fun t => cubed_upper_to_real a b H _ ha (persistent_uniform_upper h a b N ha hp H hH1 t),?_,?_⟩
  · exact (mul_le_mul_of_nonneg_right (min_le_left V₁ V₂) hr).trans
      (cubed_lower_to_real a b H _ hb (persistent_initial_lower h a b N ha hp H hH1))
  · have ht := persistent_tail_lower h a b N ha hb hp H hH2
    exact (mul_le_mul_of_nonneg_right (min_le_right V₁ V₂) hr).trans
      (cubed_lower_to_real a C H _ hC (by simpa [C,K] using ht))

/-- General weighted Cauchy sufficient criterion of the manuscript,
for the actual integer S and an arbitrary finite rank family. -/
theorem weighted_scalar_sufficient {ι : Type} (I : Finset ι)
    (n S : Nat) (μ : ℝ) (r k L : ι → ℝ)
    (hμ : 0≤μ) (hr : ∀ i∈I,0≤r i) (_hk : ∀ i∈I,0≤k i)
    (hL : ∀ i∈I,0<L i)
    (hS : (S:ℝ)≤∑ i∈I,r i*k i)
    (hbudget : ∑ i∈I,k i^2/L i≤1/((n:ℝ)+1)) :
    (S:ℝ)*((n:ℝ)*(S:ℝ)+1-2*μ)≤∑ i∈I,r i*(r i+1)*L i := by
  let f := fun i => r i*Real.sqrt (L i)
  let g := fun i => k i/Real.sqrt (L i)
  have hfg : (∑ i∈I,f i*g i)=∑ i∈I,r i*k i := by
    apply Finset.sum_congr rfl
    intro i hi
    dsimp [f,g]
    field_simp [Real.sqrt_ne_zero'.mpr (hL i hi)]
  have hf : (∑ i∈I,f i^2)=∑ i∈I,r i^2*L i := by
    apply Finset.sum_congr rfl
    intro i hi
    dsimp [f]
    rw [mul_pow,Real.sq_sqrt (hL i hi).le]
  have hg : (∑ i∈I,g i^2)=∑ i∈I,k i^2/L i := by
    apply Finset.sum_congr rfl
    intro i hi
    dsimp [g]
    rw [div_pow,Real.sq_sqrt (hL i hi).le]
  have hc := Finset.sum_mul_sq_le_sq_mul_sq I f g
  rw [hfg,hf,hg] at hc
  have hs := (pow_le_pow_left₀ (show 0≤(S:ℝ) by positivity) hS 2).trans hc
  have hA : 0≤∑ i∈I,r i^2*L i := Finset.sum_nonneg (fun i hi => mul_nonneg (sq_nonneg _) (hL i hi).le)
  have hB := hs.trans (mul_le_mul_of_nonneg_left hbudget hA)
  rw [mul_one_div] at hB
  have hC := (le_div_iff₀ (show 0<(n:ℝ)+1 by positivity)).mp hB
  have hD : (∑ i∈I,r i^2*L i)≤∑ i∈I,r i*(r i+1)*L i :=
    Finset.sum_le_sum fun i hi => mul_le_mul_of_nonneg_right (by nlinarith [hr i hi]) (hL i hi).le
  have hS' : (S:ℝ)≤(S:ℝ)^2 := by
    cases S with
    | zero => norm_num
    | succ S => push_cast; nlinarith
  have hμS : 0≤(S:ℝ)*μ := mul_nonneg (by positivity) hμ
  exact (show (S:ℝ)*((n:ℝ)*(S:ℝ)+1-2*μ)≤(S:ℝ)^2*((n:ℝ)+1) by nlinarith).trans (hC.trans hD)

#print axioms persistent_real_difference_bounds
#print axioms weighted_scalar_sufficient
end GCLErdos41.MovingPrefix

namespace GCLErdos41.MovingPrefix

/-- The real short-prefix asymptotic, in its epsilon-eventual formulation.
The assumptions are precisely eventual k → ∞ and μ/(n*k²) → 0
for nonempty, nonnegative prefixes. -/
theorem short_prefix_real_eventual {A : Int → Prop} (h : B3 A)
    (P Z : Nat → List Int) (lo hi : Nat → Int)
    (hp : ∀ j, (P j).Nodup) (hz : ∀ j, (Z j).Pairwise (· < ·))
    (hn : ∀ j, 0<(P j).length)
    (ha : ∀ j p, p∈P j → A p ∧ 0≤p)
    (hb : ∀ j z, z∈Z j → A z ∧ z∉P j ∧ lo j≤z ∧ z≤hi j)
    (hk : ∀ M : Nat, ∃ N : Nat, ∀ j≥N, M≤(Z j).length)
    (hsmall : ∀ δ : ℝ, 0<δ → ∃ N : Nat, ∀ j≥N,
      ((P j).sum:ℝ)≤δ*((P j).length:ℝ)^2*((Z j).length:ℝ)^2) :
    ∀ ε : ℝ, 0<ε → ∃ N : Nat, ∀ j≥N,
      (1-ε)*((P j).length:ℝ)*((Z j).length:ℝ)^2≤((hi j-lo j : Int):ℝ) := by
  intro ε hε
  obtain ⟨q,hq⟩ := exists_nat_gt (max 3 (4/ε))
  have hq3 : 3≤q := by
    have hh := lt_of_le_of_lt (le_max_left 3 (4/ε)) hq
    exact_mod_cast hh.le
  have hqr : (4:ℝ)/ε<(q:ℝ) := lt_of_le_of_lt (le_max_right 3 (4/ε)) hq
  have hq0 : 0<(q:ℝ) := by positivity
  have hqε := (div_lt_iff₀ hε).mp hqr
  obtain ⟨N1,hN1⟩ := hk (q*(q+1))
  obtain ⟨N2,hN2⟩ := hsmall (1/(4*(q:ℝ)^2)) (by positivity)
  refine ⟨max N1 N2,?_⟩
  intro j hj
  have hj1 := hN1 j (le_trans (le_max_left _ _) hj)
  have hj2 := hN2 j (le_trans (le_max_right _ _) hj)
  have hj2' : 4*(q:ℝ)^2*((P j).sum:ℝ)≤((P j).length:ℝ)^2*((Z j).length:ℝ)^2 := by
    rw [one_div,mul_assoc,← div_eq_inv_mul] at hj2
    have hh := (le_div_iff₀ (show 0<4*(q:ℝ)^2 by positivity)).mp hj2
    nlinarith
  have hs : 4*(q:Int)*(q:Int)*(P j).sum≤((P j).length:Int)*((P j).length:Int)*((Z j).length:Int)*((Z j).length:Int) := by
    exact_mod_cast (show 4*(q:ℝ)*(q:ℝ)*((P j).sum:ℝ)≤
      ((P j).length:ℝ)*((P j).length:ℝ)*((Z j).length:ℝ)*((Z j).length:ℝ) by nlinarith)
  have hm := short_prefix_epsilon h (P j) (Z j) (lo j) (hi j) (q:Int)
    (hp j) (hz j) (hn j) (ha j) (hb j) (by exact_mod_cast hq3) (by exact_mod_cast hj1) hs
  have hmr : (q:ℝ)^3*((hi j-lo j:Int):ℝ)≥
      ((q:ℝ)-1)^2*((q:ℝ)-2)*((P j).length:ℝ)*((Z j).length:ℝ)^2 := by
    have hh : (q:ℝ)*(q:ℝ)*(q:ℝ)*((hi j-lo j:Int):ℝ)≥
      ((q:ℝ)-1)*((q:ℝ)-1)*((q:ℝ)-2)*((P j).length:ℝ)*((Z j).length:ℝ)*((Z j).length:ℝ) := by exact_mod_cast hm
    nlinarith
  have hq3r : 3≤(q:ℝ) := by exact_mod_cast hq3
  have hcoef : (1-ε)*(q:ℝ)^3 ≤ ((q:ℝ)-1)^2*((q:ℝ)-2) := by
    have hh := mul_le_mul_of_nonneg_right hqε.le (sq_nonneg (q:ℝ))
    nlinarith
  have hpos : 0≤((P j).length:ℝ)*((Z j).length:ℝ)^2 := by positivity
  have hmul := (mul_le_mul_of_nonneg_right hcoef hpos)
  have hfin : ((1-ε)*((P j).length:ℝ)*((Z j).length:ℝ)^2)*(q:ℝ)^3≤
      ((hi j-lo j:Int):ℝ)*(q:ℝ)^3 := by nlinarith
  by_contra! hh
  exact (not_lt_of_ge hfin) (mul_lt_mul_of_pos_right hh (show 0<(q:ℝ)^3 by positivity))

#print axioms short_prefix_real_eventual
end GCLErdos41.MovingPrefix

namespace GCLErdos41.MovingPrefix

/-- Original exact constants, with no rational approximation loss. -/
theorem real_density_exact_constants {A : Int → Prop} (h : B3 A)
    (c : ℝ) (hc : 0<c) (N : Nat)
    (hd : ∀ H : Nat, N≤H → c*(H:ℝ)^(1/3:ℝ)≤((prefixSet A H).length:ℝ)) :
    ∃ N' : Nat, ∀ H : Nat, N'≤H →
      (∀ t : Int, ((differences A t (t+(H:Int))).length:ℝ)≤8/c*(H:ℝ)^(2/3:ℝ)) ∧
      c^2/4*(H:ℝ)^(2/3:ℝ)≤((differences A 1 (H:Int)).length:ℝ) := by
  obtain ⟨a,b,ha,hb,_,hp⟩ := persistent_of_real c hc N hd
  refine ⟨max N (b^3+1),?_⟩
  intro H hH
  let P := prefixSet A H
  let n := P.length
  have hN : N≤H := le_trans (le_max_left _ _) hH
  have hB : b^3+1≤H := le_trans (le_max_right _ _) hH
  have hden : a^3*H≤b^3*n^3 := hp H hN
  have hn : 2≤n := by
    by_contra! hlt
    have hh := Nat.pow_le_pow_left (show n≤1 by omega) 3
    have hh' : b^3*n^3≤b^3 := by simpa using Nat.mul_le_mul_left (b^3) hh
    have hh'' := Nat.le_trans (Nat.le_mul_of_pos_left H (Nat.pow_pos ha)) (Nat.le_trans hden hh')
    omega
  have hnR : 2≤(n:ℝ) := by exact_mod_cast hn
  have hHpos : 0<(H:ℝ) := by exact_mod_cast (show 0<H by omega)
  let R := (H:ℝ)^(1/3:ℝ)
  let T := (H:ℝ)^(2/3:ℝ)
  have hR : 0<R := Real.rpow_pos_of_pos hHpos _
  have hR3 : R^3=(H:ℝ) := root_cube _ hHpos.le
  have hT : T=R^2 := by
    dsimp [T,R]
    rw [← Real.rpow_natCast,← Real.rpow_mul hHpos.le]
    norm_num
  have hnlow : c*R≤(n:ℝ) := hd H hN
  have hcast : ((n-1:Nat):ℝ)=(n:ℝ)-1 := by rw [Nat.cast_sub (show 1≤n by omega)]; norm_num
  constructor
  · intro t
    let ds := differences A t (t+(H:Int))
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
    have hcap := difference_interval_bound h P es 1 (H:Int) t (H:Int)
      (prefix_nodup _ _) hen (fun p hp => mem_prefix.mp hp) heb
    have hcap' : (n-1)*ds.length≤4*H := by
      have hh : ((H:Int)-1+(H:Int)+1).toNat=2*H := by omega
      rw [hh] at hcap
      have hh' : (n-1)*ds.length≤2*(2*H) := by simpa [es,n] using hcap
      omega
    have hcapR : ((n:ℝ)-1)*(ds.length:ℝ)≤4*(H:ℝ) := by
      have hh : ((n-1:Nat):ℝ)*(ds.length:ℝ)≤4*(H:ℝ) := by exact_mod_cast hcap'
      rwa [hcast] at hh
    have hcR : c*R≤2*((n:ℝ)-1) := by linarith
    have hm := mul_le_mul_of_nonneg_right hcR (show 0≤(ds.length:ℝ) by positivity)
    have hprod : R*(c*(ds.length:ℝ))≤R*(8*T) := by rw [hT]; nlinarith
    have hcd : c*(ds.length:ℝ)≤8*T := by
      by_contra! hh
      exact (not_lt_of_ge hprod) (mul_lt_mul_of_pos_left hh hR)
    rw [div_mul_eq_mul_div]
    apply (le_div_iff₀ hc).mpr
    change (ds.length:ℝ)*c≤8*T
    linarith only [hcd]
  · let D := differences A 1 (H:Int)
    have hdif : n*(n-1)≤2*D.length := block_difference_supply h P 1 (H:Int)
      (prefix_sorted _ _) (by
        intro z hz
        obtain ⟨hA,hl,hu⟩ := mem_prefix.mp hz
        exact ⟨hA,hl,by omega⟩)
    have hD : (n:ℝ)*((n:ℝ)-1)≤2*(D.length:ℝ) := by
      have hh : (n:ℝ)*((n-1:Nat):ℝ)≤2*(D.length:ℝ) := by exact_mod_cast hdif
      rwa [hcast] at hh
    have h2 := pow_le_pow_left₀ (show 0≤c*R by positivity) hnlow 2
    have hm := mul_le_mul_of_nonneg_left (show (n:ℝ)≤2*((n:ℝ)-1) by linarith) (show 0≤(n:ℝ) by positivity)
    change c^2/4*T≤(D.length:ℝ)
    rw [hT]
    nlinarith

#print axioms real_density_exact_constants
end GCLErdos41.MovingPrefix

namespace GCLErdos41.MovingPrefix

/-- The manuscript's concrete finite comparison, with all divisions exact. -/
theorem strict_comparison_arithmetic :
    let n : ℝ := 4
    let k : ℝ := 12
    let r : ℝ := 3
    let μ : ℝ := 9/2
    let s := r*k-r*(r+1)/2
    s = 30 ∧ s*(n*s+1-2*μ)/(r*(r+1)) = 280 ∧
      (803:ℝ)/3 < 280 ∧ (250:ℝ)<280 ∧ (143:ℝ)<280 ∧ (4015:ℝ)≥280 := by
  norm_num

#print axioms strict_comparison_arithmetic
end GCLErdos41.MovingPrefix
