import Mathlib.Tactic

namespace PutnamAxiom.P10_Var_1965_A5

def template_ans (b : ℕ) : ℕ := 2 ^ (b - 1)

/-- Number of ways to choose an initial anchor k ∈ {1, ..., b} and interleave the (k-1) decreasing left elements
    with the (b-k) increasing right elements: ∑_{j=0}^{b-1} C(b-1, j) = 2^{b-1}. -/
def validOrderingsCount (b : ℕ) : ℕ :=
  ∑ j ∈ Finset.range b, Nat.choose (b - 1) j

theorem gold_solves (b : ℕ) (hb : b ≥ 1) : validOrderingsCount b = template_ans b := by
  unfold validOrderingsCount template_ans
  rcases Nat.exists_eq_succ_of_ne_zero (by omega : b ≠ 0) with ⟨m, rfl⟩
  simp [Nat.sum_range_choose]

theorem witness : ∃ b : ℕ, b ≥ 1 ∧ validOrderingsCount b = 8 := by
  refine ⟨4, by omega, ?_⟩
  rw [gold_solves 4 (by omega)]
  unfold template_ans
  decide

theorem neg_control : validOrderingsCount 5 ≠ template_ans 3 := by
  rw [gold_solves 5 (by omega)]
  unfold template_ans
  decide

end PutnamAxiom.P10_Var_1965_A5
