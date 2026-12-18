import Mathlib
open Polynomial

namespace PA

-- @@core
/-- Interpolation hypothesis: `p(2n+1) = F_{2n+1}` for `n = 0, …, N` (Fibonacci via `Nat.fib`,
    which satisfies `fib 1 = fib 2 = 1`, `fib (m) = fib (m-1) + fib (m-2)`). -/
def Interp (N : ℕ) (p : Polynomial ℝ) : Prop :=
  ∀ n : ℕ, n ≤ N → p.eval (2 * (n : ℝ) + 1) = (Nat.fib (2 * n + 1) : ℝ)

/-- Template key: `(j, k) = (2N+3, N+2)`, reported as the fraction `j/k`. -/
abbrev answer (N : ℕ) : ℕ × ℕ := (2 * N + 3, N + 2)

/-- Generator domain: `deg` is drawn from `RandomInt(0, 100000)` with `assert deg > 0`. -/
def Dom (N : ℕ) : Prop := 0 < N ∧ N ≤ 100000

theorem statement (N : ℕ) (h : Dom N) :
    (∃ p : Polynomial ℝ, p.natDegree = N ∧ Interp N p) ∧
    ∀ p : Polynomial ℝ, p.natDegree = N → Interp N p →
      p.eval (2 * (N : ℝ) + 3) =
        (Nat.fib (answer N).1 : ℝ) - (Nat.fib (answer N).2 : ℝ) := by
  sorry

-- @@inst_R1
example := statement 91655 (by unfold Dom; norm_num)
-- @@key_R1
example : answer 91655 = (183313, 91657) := by norm_num
-- @@inst_R2
example := statement 89889 (by unfold Dom; norm_num)
-- @@key_R2
example : answer 89889 = (179781, 89891) := by norm_num
-- @@inst_R3
example := statement 79569 (by unfold Dom; norm_num)
-- @@key_R3
example : answer 79569 = (159141, 79571) := by norm_num
-- @@inst_R4
example := statement 99035 (by unfold Dom; norm_num)
-- @@key_R4
example : answer 99035 = (198073, 99037) := by norm_num
-- @@inst_R5
example := statement 84717 (by unfold Dom; norm_num)
-- @@key_R5
example : answer 84717 = (169437, 84719) := by norm_num
-- @@inst_D1
example := statement 17971 (by unfold Dom; norm_num)
-- @@key_D1
example : answer 17971 = (35945, 17973) := by norm_num
-- @@inst_D2
example := statement 59345 (by unfold Dom; norm_num)
-- @@key_D2
example : answer 59345 = (118693, 59347) := by norm_num
-- @@inst_D3
example := statement 8775 (by unfold Dom; norm_num)
-- @@key_D3
example : answer 8775 = (17553, 8777) := by norm_num
-- @@inst_D4
example := statement 84464 (by unfold Dom; norm_num)
-- @@key_D4
example : answer 84464 = (168931, 84466) := by norm_num
-- @@inst_D5
example := statement 65097 (by unfold Dom; norm_num)
-- @@key_D5
example : answer 65097 = (130197, 65099) := by norm_num
-- @@inst_D6
example := statement 74968 (by unfold Dom; norm_num)
-- @@key_D6
example : answer 74968 = (149939, 74970) := by norm_num
-- @@inst_D8
example := statement 100000 (by unfold Dom; norm_num)
-- @@key_D8
example : answer 100000 = (200003, 100002) := by norm_num

-- @@nonvac
/-- Witness: `N = 1`, `p = (x + 1)/2` has degree 1 with `p(1) = 1 = F_1`, `p(3) = 2 = F_3`. -/
theorem nonvacuity : ∃ N : ℕ, ∃ p : Polynomial ℝ, Dom N ∧ p.natDegree = N ∧ Interp N p := by
  refine ⟨1, C (1/2 : ℝ) * X + C (1/2 : ℝ), ⟨by norm_num, by norm_num⟩, ?_, ?_⟩
  · exact Polynomial.natDegree_linear (by norm_num)
  · intro n hn
    interval_cases n
    · simp [Nat.fib_one]; norm_num
    · simp [Nat.fib_add_two]; norm_num

end PA
