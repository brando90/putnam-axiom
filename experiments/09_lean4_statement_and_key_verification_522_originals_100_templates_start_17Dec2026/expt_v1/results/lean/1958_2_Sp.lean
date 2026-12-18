import Mathlib

namespace PA

-- @@core
noncomputable def seq : ℕ → ℝ
  | 0 => 1
  | k + 1 => 1 + ((k + 1 : ℕ) : ℝ) / seq k

noncomputable def R (n : ℕ) : ℝ := seq (n - 1)

def lowerOffsets : Set ℤ :=
  {c | ∀ n : ℕ, 1 ≤ n → Real.sqrt (n : ℝ) + (c : ℝ) ≤ R n}

def upperOffsets : Set ℤ :=
  {c | ∀ n : ℕ, 1 ≤ n → R n ≤ Real.sqrt (n : ℝ) + (c : ℝ)}

noncomputable abbrev answer (n : ℕ) : ℝ :=
  2 * Real.sqrt (n : ℝ) + 1

theorem statement (n : ℕ) (hn : 1 ≤ n) :
    {s : ℝ | ∃ c₁ c₂ : ℤ,
      IsGreatest lowerOffsets c₁ ∧
      IsLeast upperOffsets c₂ ∧
      s = (Real.sqrt (n : ℝ) + (c₁ : ℝ)) +
          (Real.sqrt (n : ℝ) + (c₂ : ℝ))} =
    {answer n} := by
  sorry

-- @@nonvac
theorem nonvacuity : ∃ n : ℕ, 1 ≤ n := by
  exact ⟨1, le_rfl⟩

end PA
