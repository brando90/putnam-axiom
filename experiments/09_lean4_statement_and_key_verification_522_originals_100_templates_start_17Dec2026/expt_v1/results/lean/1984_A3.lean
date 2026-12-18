import Mathlib

open Filter Topology

namespace PA

-- @@core
noncomputable abbrev answer (n : ℕ) (a b : ℝ) : ℝ :=
  (n : ℝ) ^ 2 * (a ^ 2 - b ^ 2)

def M (n : ℕ) (a b x : ℝ) : Matrix (Fin (2 * n)) (Fin (2 * n)) ℝ :=
  fun i j => if i = j then x else if (i.val + j.val) % 2 = 0 then a else b

theorem statement (n : ℕ) (a b : ℝ) (hn : 0 < n) (hab : a ≠ b) :
    Tendsto (fun x : ℝ => Matrix.det (M n a b x) / (x - a) ^ (2 * n - 2))
      (𝓝[≠] a) (𝓝 (answer n a b)) := by
  sorry

-- @@nonvac
theorem nonvacuity : ∃ (n : ℕ) (a b : ℝ), 0 < n ∧ a ≠ b := by
  exact ⟨1, 0, 1, by norm_num, by norm_num⟩

end PA
