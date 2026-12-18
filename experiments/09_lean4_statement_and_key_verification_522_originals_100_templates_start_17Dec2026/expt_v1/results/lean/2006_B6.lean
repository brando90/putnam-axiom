import Mathlib

open Filter Topology

namespace PA

-- @@core
noncomputable abbrev answer : ℕ → ℝ := fun k => (((k : ℝ) + 1) / (k : ℝ)) ^ k

theorem statement (k : ℕ) (hk : 1 < k) (a : ℕ → ℝ) (ha0 : 0 < a 0)
    (hrec : ∀ n : ℕ, a (n + 1) = a n + 1 / (a n) ^ ((1 : ℝ) / (k : ℝ))) :
    Tendsto (fun n : ℕ => (a n) ^ (k + 1) / (n : ℝ) ^ k) atTop (𝓝 (answer k)) := by
  sorry

-- @@nonvac
noncomputable def wseq : ℕ → ℝ
  | 0 => 1
  | n + 1 => wseq n + 1 / (wseq n) ^ ((1 : ℝ) / ((2 : ℕ) : ℝ))

theorem nonvacuity : ∃ (k : ℕ) (a : ℕ → ℝ), 1 < k ∧ 0 < a 0 ∧
    ∀ n : ℕ, a (n + 1) = a n + 1 / (a n) ^ ((1 : ℝ) / (k : ℝ)) :=
  ⟨2, wseq, by norm_num, by simp [wseq], fun n => rfl⟩

end PA
