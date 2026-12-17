import Mathlib

namespace D24
-- The constant term "a_k" is read as a_0. Candidate = (the function k(n), the value k(10^6)).
def S (n : ℕ) : Set ℕ :=
  {k | ∃ f : Polynomial ℤ, f.Monic ∧ f.natDegree = k ∧ ∀ x : ℤ, (n : ℤ) ∣ f.eval x}
def Spec (candidate : (ℕ → ℕ) × ℕ) : Prop :=
  (∀ n : ℕ, 0 < n → IsLeast (S n) (candidate.1 n)) ∧ IsLeast (S 1000000) candidate.2
noncomputable def gold : (ℕ → ℕ) × ℕ := (fun n => sInf {k : ℕ | n ∣ Nat.factorial k}, 25)
def wrong : (ℕ → ℕ) × ℕ := (fun n => n, 24)
end D24

namespace D28
def Good (p n : ℕ) : Prop :=
  p.Prime ∧ 0 < n ∧
  ∃ (v : Fin n → ZMod p) (M : Matrix (Fin n) (Fin n) (ZMod p)),
    Function.Injective
      (fun k : Fin (p ^ n) => (fun x => v + M.mulVec x)^[k.val + 1] 0)
def Spec (candidate : ℕ) : Prop :=
  ∃ T : Finset (ℕ × ℕ), T.card = 4 ∧ (∀ q ∈ T, Good q.1 q.2) ∧
    (∀ q : ℕ × ℕ, Good q.1 q.2 → q ∉ T → ∀ q' ∈ T, q'.1 + q'.2 ≤ q.1 + q.2) ∧
    candidate = ∑ q ∈ T, (q.1 + q.2)
def gold : ℕ := 13
def wrong : ℕ := 14
end D28

namespace D29
def Spec (candidate : ℕ) : Prop :=
  IsLeast {j : ℕ | 0 < j ∧ ∀ p : Polynomial ℤ, ∀ k : ℤ,
    (2016 : ℤ) ∣ (Polynomial.derivative^[j] p).eval k} candidate
def gold : ℕ := 8
def wrong : ℕ := 7
end D29

namespace D30
-- (a, b) stands for each variant's (o,x), (a,m), (o,v), (d,m), (r,t). Ordered pairs.
def S : Set (ℕ × ℕ) :=
  {q | 0 < q.1 ∧ 0 < q.2 ∧ (1 / (q.1 : ℚ) + 1 / (q.2 : ℚ)) = 3 / 2018}
def Spec (candidate : ℚ) : Prop :=
  candidate = (∑ᶠ q ∈ S, (q.1 : ℚ)) / (∑ᶠ q ∈ S, (q.2 : ℚ))
def gold : ℚ := 344407 / 1705848
def wrong : ℚ := 2
end D30

namespace D32
-- The two conditions are b < f(a) or b > g(a). The candidate returns f(a) + g(a).
def Spec (candidate : ℝ → ℝ) : Prop :=
  ∀ a : ℝ, 0 < |a| → |a| < 1 →
    ∃ f g : ℝ, f < g ∧
      (∀ b : ℝ, (∃! x : ℝ, a * x + b = Real.log (1 + x ^ 2)) ↔ (b < f ∨ g < b)) ∧
      candidate a = f + g
noncomputable def gold : ℝ → ℝ := fun a => 2 * Real.log (2 - 2 / a) - 2
noncomputable def wrong : ℝ → ℝ := fun a => Real.log (2 - 2 / a) - 2
end D32

-- The independent definitions above come from second.json. The following
-- checks are separate. P24, P29 and P30 use the primary proofs explicitly.
namespace D24

theorem accepts : Spec gold := by
  constructor
  · intro n hn
    have hnz : {k : ℕ | n ∣ Nat.factorial k}.Nonempty :=
      ⟨n, Nat.dvd_factorial hn le_rfl⟩
    refine ⟨(P24.criterion n _).mpr (Nat.sInf_mem hnz), ?_⟩
    intro k hk
    exact Nat.sInf_le (s := {j : ℕ | n ∣ Nat.factorial j}) ((P24.criterion n k).mp hk)
  · exact P24.solves.2

theorem negative : ¬ Spec wrong := by
  intro h
  exact (by decide : ¬ (25 : ℕ) ≤ 24) (accepts.2.2 h.2.1)

end D24

namespace D28

-- No classification needed to refute the two proposed sums. At most one
-- pair has weight 3. Every other pair costs at least 4.
theorem floor_sum (s : ℕ) (h : Spec s) : 15 ≤ s := by
  obtain ⟨T, size, good, _, total⟩ := h
  have bound (q : ℕ × ℕ) (hq : q ∈ T) :
      4 ≤ (q.1+q.2) + (if q = (2,1) then 1 else 0) := by
    have hp := (good q hq).1.two_le
    have hn := (good q hq).2.1
    split
    · omega
    · rename_i ne
      by_contra hsmall
      exact ne (Prod.ext (by omega) (by omega))
  have hsum : (∑ _q ∈ T, (4 : ℕ)) ≤
      ∑ q ∈ T, ((q.1+q.2) + (if q = (2,1) then 1 else 0)) := Finset.sum_le_sum bound
  rw [Finset.sum_const, size, smul_eq_mul, Finset.sum_add_distrib, ← total,
      Finset.sum_ite_eq'] at hsum
  split at hsum <;> omega

theorem refutes : ¬ Spec gold := fun h => (by decide : ¬ 15 ≤ gold) (floor_sum gold h)
theorem negative : ¬ Spec wrong := fun h => (by decide : ¬ 15 ≤ wrong) (floor_sum wrong h)

end D28

namespace D29

theorem accepts : Spec gold := P29.solves
theorem negative : ¬ Spec wrong := P29.negative

end D29

namespace D30

theorem coverage : S = (P30.pairs : Set (ℕ × ℕ)) := by
  ext q
  exact (P30.coverage q).symm

theorem actual (q : ℚ) : Spec q ↔ q = 1 := by
  unfold Spec
  rw [coverage, finsum_mem_coe_finset, finsum_mem_coe_finset, ← Nat.cast_sum, ← Nat.cast_sum,
      P30.sums.1, P30.sums.2]
  norm_num

theorem refutes : ¬ Spec gold := fun h => (by norm_num [gold] : gold ≠ 1) ((actual _).mp h)
theorem negative : ¬ Spec wrong := fun h => (by norm_num [wrong] : wrong ≠ 1) ((actual _).mp h)
theorem corrected : Spec 1 := (actual _).mpr rfl

end D30

namespace D32

-- The independent Spec uses totalized Real.log. It misses the standard
-- real logarithm's domain guard. Record the domain error separately.
theorem missing_guard : 0 < |(1/2 : ℝ)| ∧ |(1/2 : ℝ)| < 1 ∧ 2 - 2/(1/2 : ℝ) < 0 := by
  norm_num [abs_of_pos (by norm_num : (0 : ℝ) < 1/2)]

-- Even under totalization, reflecting the graph forces the threshold sum
-- to be unchanged when the slope is negated.
theorem reflect {a b : ℝ} (h : ∃! x : ℝ, a*x+b = Real.log (1+x^2)) :
    ∃! x : ℝ, (-a)*x+b = Real.log (1+x^2) := by
  obtain ⟨x,hx,hu⟩ := h
  refine ⟨-x, ?_, ?_⟩
  · change (-a)*(-x)+b = Real.log (1+(-x)^2)
    rw [neg_mul_neg, neg_sq]
    exact hx
  · intro y hy
    have he : a*(-y)+b = Real.log (1+(-y)^2) := by
      rw [mul_neg, ← neg_mul, neg_sq]
      exact hy
    linarith [hu (-y) he]

theorem endpoints (f g F G : ℝ) (fg : f < g)
    (same : ∀ b : ℝ, b < f ∨ g < b ↔ b < F ∨ G < b) : F ≤ f ∧ g ≤ G := by
  constructor
  · by_contra! h
    rcases (same f).mpr (Or.inl h) with v | v <;> linarith
  · by_contra! h
    rcases (same g).mpr (Or.inr h) with v | v <;> linarith

theorem symmetry (c : ℝ → ℝ) (h : Spec c) : c (1/2) = c (-(1/2)) := by
  obtain ⟨f,g,fg,hfg,hc⟩ := h (1/2) missing_guard.1 missing_guard.2.1
  obtain ⟨F,G,FG,hFG,hC⟩ := h (-(1/2)) (by rw [abs_neg]; exact missing_guard.1)
    (by rw [abs_neg]; exact missing_guard.2.1)
  have same (b : ℝ) : b < f ∨ g < b ↔ b < F ∨ G < b := by
    rw [← hfg b, ← hFG b]
    exact ⟨reflect, fun hx => by simpa only [neg_neg] using reflect hx⟩
  obtain ⟨h1,h2⟩ := endpoints _ _ _ _ fg same
  obtain ⟨h3,h4⟩ := endpoints _ _ _ _ FG (fun b => (same b).symm)
  rw [hc, hC, le_antisymm h3 h1, le_antisymm h2 h4]

theorem logs : Real.log (2 - 2 / (1/2 : ℝ)) < Real.log (2 - 2 / (-(1/2) : ℝ)) := by
  rw [show 2 - 2 / (1/2 : ℝ) = -2 by norm_num,
      show 2 - 2 / (-(1/2) : ℝ) = 6 by norm_num, Real.log_neg_eq_log]
  exact Real.log_lt_log (by norm_num) (by norm_num)

theorem refutes : ¬ Spec gold := by
  intro h
  have he := symmetry gold h
  unfold gold at he
  linarith [logs]

theorem negative : ¬ Spec wrong := by
  intro h
  have he := symmetry wrong h
  unfold wrong at he
  linarith [logs]

end D32
