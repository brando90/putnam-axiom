import Mathlib

namespace PA

-- @@core
/-- The allowed terms. -/
def D : Finset ℕ := {1, 2, 3, 4, 5, 6, 10}

/-- Number of sequences of length `k` with terms in `D` and sum `m`. -/
def count (k m : ℕ) : ℕ :=
  ((Fintype.piFinset (fun _ : Fin k => D)).filter (fun f => ∑ i, f i = m)).card

noncomputable abbrev answer : ℝ := 1009 / 1024

theorem statement :
    IsLeast {c : ℝ | ∀ k m : ℕ, 0 < k → 0 < m → (count k m : ℝ) ≤ 2 ^ m * c ^ k} answer := by
  sorry

-- @@nonvac
theorem nonvacuity :
    ∃ c : ℝ, ∀ k m : ℕ, 0 < k → 0 < m → (count k m : ℝ) ≤ 2 ^ m * c ^ k := by
  refine ⟨7, fun k m _ _ => ?_⟩
  have h1 : count k m ≤ 7 ^ k := by
    unfold count
    refine (Finset.card_filter_le _ _).trans ?_
    rw [Fintype.card_piFinset]
    simp [D]
  have h2 : ((7:ℝ) ^ k) ≤ 2 ^ m * 7 ^ k := by
    have : (1:ℝ) ≤ 2 ^ m := one_le_pow₀ (by norm_num)
    nlinarith [pow_pos (by norm_num : (0:ℝ) < 7) k]
  calc (count k m : ℝ) ≤ ((7 ^ k : ℕ) : ℝ) := by exact_mod_cast h1
    _ = 7 ^ k := by push_cast; ring
    _ ≤ _ := h2

end PA
