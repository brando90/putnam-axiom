import Mathlib

open Finset

namespace PA

-- @@core

/-- `S a n = a_1 + ... + a_n`, with the 0-indexed convention `a 0 = a_1`. -/
noncomputable def S (a : ℕ → ℝ) (n : ℕ) : ℝ := ∑ i ∈ Finset.range n, a i

/-- The method's pair bound with constant `c`: for every `t`, every positive sequence,
every sorting permutation `σ` of the first `2t` terms (`b_p = a (σ (p-1))`), and every
`1 ≤ p ≤ t`, the terms of index `2p-1` and `2p` of the left sum together are at most `c / b_p`. -/
def PairBound (c : ℝ) : Prop :=
  ∀ (t : ℕ) (a : ℕ → ℝ) (σ : Equiv.Perm (Fin (2 * t))),
    (∀ n, 0 < a n) → Monotone (fun i : Fin (2 * t) => a (σ i)) →
    ∀ (p : ℕ) (hp1 : 1 ≤ p) (hpt : p ≤ t),
      ((2 * p - 1 : ℕ) : ℝ) / S a (2 * p - 1) + ((2 * p : ℕ) : ℝ) / S a (2 * p)
        ≤ c / a (σ ⟨p - 1, by omega⟩)

noncomputable abbrev answer : ℝ := 4

theorem statement :
    (∀ a : ℕ → ℝ, (∀ n, 0 < a n) → Summable (fun n => 1 / a n) →
      Summable (fun n : ℕ => ((n + 1 : ℕ) : ℝ) / S a (n + 1)) ∧
      ∑' n : ℕ, ((n + 1 : ℕ) : ℝ) / S a (n + 1) ≤ answer * ∑' n : ℕ, 1 / a n) ∧
    IsLeast {c : ℝ | PairBound c} answer := by
  sorry

-- @@nonvac

theorem nonvacuity :
    (∃ a : ℕ → ℝ, (∀ n, 0 < a n) ∧ Summable (fun n => 1 / a n)) ∧
    ∃ (t : ℕ) (a : ℕ → ℝ) (σ : Equiv.Perm (Fin (2 * t))) (p : ℕ),
      (∀ n, 0 < a n) ∧ Monotone (fun i : Fin (2 * t) => a (σ i)) ∧ 1 ≤ p ∧ p ≤ t := by
  refine ⟨⟨fun n => (2:ℝ) ^ n, fun n => by positivity, ?_⟩,
    1, fun _ => 1, 1, 1, fun _ => one_pos, monotone_const, le_rfl, le_rfl⟩
  simpa [one_div, inv_pow] using summable_geometric_two

end PA
