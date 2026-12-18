import Mathlib
open Filter Topology
namespace PA
-- @@core
noncomputable abbrev answer : ℝ := 1

theorem statement (x : ℕ → ℝ) (h0 : 0 < x 1) (h1 : x 1 < 1)
    (hrec : ∀ n : ℕ, 1 ≤ n → x (n + 1) = x n * (1 - x n)) :
    Tendsto (fun n : ℕ => (n : ℝ) * x n) atTop (𝓝 answer) := by sorry
-- @@nonvac
noncomputable def nvSeq : ℕ → ℝ
  | 0 => 1 / 2
  | n + 1 => nvSeq n * (1 - nvSeq n)

theorem nonvacuity : ∃ x : ℕ → ℝ, 0 < x 1 ∧ x 1 < 1 ∧
    ∀ n : ℕ, 1 ≤ n → x (n + 1) = x n * (1 - x n) := by
  refine ⟨nvSeq, ?_, ?_, fun n _ => rfl⟩
  · norm_num [nvSeq]
  · norm_num [nvSeq]
end PA
