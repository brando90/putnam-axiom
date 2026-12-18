import Mathlib

namespace PA

-- @@core
noncomputable def x (n : ℕ) (c : ℝ) : ℕ → ℝ
  | 0 => 0
  | 1 => 1
  | k + 2 => (c * x n c (k + 1) - ((n : ℝ) - (k : ℝ)) * x n c k) /
      ((k : ℝ) + 1)

noncomputable abbrev answer (n k : ℕ) : ℝ :=
  ((n - 1).choose (k - 1) : ℝ)

theorem statement (n k : ℕ) (c : ℝ) (hn : 0 < n)
    (hc : IsGreatest {d : ℝ | x n d (n + 1) = 0} c)
    (hk : 1 ≤ k) (hkn : k ≤ n) :
    x n c k = answer n k := by
  sorry

-- @@nonvac
theorem nonvacuity : ∃ (n k : ℕ) (c : ℝ),
    0 < n ∧ IsGreatest {d : ℝ | x n d (n + 1) = 0} c ∧
    1 ≤ k ∧ k ≤ n := by
  refine ⟨1, 1, 0, by norm_num, ?_, by norm_num, by norm_num⟩
  constructor
  · norm_num [x]
  · intro d hd
    have hd' : d = 0 := by simpa [x] using hd
    exact le_of_eq hd'

end PA
