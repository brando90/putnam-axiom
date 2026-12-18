import Mathlib

namespace PA

-- @@core
/-- A set of positive integers satisfying conditions (a), (b), (c). -/
def Closed (T : Set ℕ) : Prop :=
  (∀ m ∈ T, 0 < m) ∧ 2 ∈ T ∧ (∀ m : ℕ, 0 < m → m ^ 2 ∈ T → m ∈ T) ∧
    (∀ m ∈ T, (m + 5) ^ 2 ∈ T)

/-- Template key (rename-only parameters S, n do not appear); `k` is the problem's free input. -/
noncomputable abbrev answer (k : ℕ) : ℚ := (5 * (k : ℚ) ^ 2 - 5 * k + 2) / 2

/-- "first k positive integers" requires k ≥ 1 (for k = 0 the empty sum is 0 ≠ 1). -/
def Dom (k : ℕ) : Prop := 0 < k

theorem statement (k : ℕ) (h : Dom k) :
    (∃ S : Set ℕ, IsLeast {T : Set ℕ | Closed T} S) ∧
    ∀ S : Set ℕ, IsLeast {T : Set ℕ | Closed T} S →
      ((∑ i ∈ Finset.range k, Nat.nth (fun m => 0 < m ∧ m ∉ S) i : ℕ) : ℚ) = answer k := by
  sorry

-- @@nonvac
theorem nonvacuity : ∃ k : ℕ, Dom k := ⟨1, by unfold Dom; norm_num⟩

end PA
