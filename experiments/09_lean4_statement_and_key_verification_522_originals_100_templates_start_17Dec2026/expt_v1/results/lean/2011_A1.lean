import Mathlib

namespace PA

-- @@core
/-- x-component of the unit vector for step `i` (E, N, W, S, E, ...). -/
def dirX (i : ℕ) : ℤ := if i % 4 = 0 then 1 else if i % 4 = 2 then -1 else 0

/-- y-component of the unit vector for step `i` (E, N, W, S, E, ...). -/
def dirY (i : ℕ) : ℤ := if i % 4 = 1 then 1 else if i % 4 = 3 then -1 else 0

/-- Last point `P_n` of the spiral with segment lengths `l 0, ..., l (n-1)`, starting at `P_0 = (0,0)`. -/
def lastPoint (l : ℕ → ℕ) (n : ℕ) : ℤ × ℤ :=
  (∑ i ∈ Finset.range n, dirX i * (l i : ℤ), ∑ i ∈ Finset.range n, dirY i * (l i : ℤ))

/-- `p` is the last point of some growing spiral. -/
def IsSpiralEnd (p : ℤ × ℤ) : Prop :=
  ∃ n : ℕ, 2 ≤ n ∧ ∃ l : ℕ → ℕ,
    (∀ i, i < n → 0 < l i) ∧ (∀ i j, i < j → j < n → l i < l j) ∧ lastPoint l n = p

noncomputable abbrev answer : ℕ := 10053

theorem statement :
    Set.ncard {p : ℤ × ℤ | 0 ≤ p.1 ∧ p.1 ≤ 2011 ∧ 0 ≤ p.2 ∧ p.2 ≤ 2011 ∧ ¬ IsSpiralEnd p}
      = answer := by sorry

-- @@nonvac
-- `statement` has no hypotheses; sanity check that the spiral notion is inhabited: (1,2) is P_2.
theorem nonvacuity : IsSpiralEnd (1, 2) := by
  refine ⟨2, le_refl _, fun i => i + 1, ?_, ?_, ?_⟩
  · intro i _; show 0 < i + 1; omega
  · intro i j hij _; show i + 1 < j + 1; omega
  · simp [lastPoint, Finset.sum_range_succ, dirX, dirY]

end PA
