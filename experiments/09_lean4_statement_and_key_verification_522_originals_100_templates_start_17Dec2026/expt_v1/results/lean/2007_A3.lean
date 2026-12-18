import Mathlib

namespace PA

-- @@core
/-- Stored key, as a function of `k`. -/
noncomputable abbrev answer (k : ℕ) : ℚ :=
  ((k.factorial : ℚ) * ((k + 1).factorial : ℚ)) / (((3 * k + 1 : ℕ) : ℚ) * ((2 * k).factorial : ℚ))

/-- A uniformly random ordering of `1, …, 3k+1` is a permutation `σ` of `Fin (3k+1)`;
position `i` carries the integer `σ i + 1`. The ordering is good if no nonempty prefix sum
is divisible by 3 (every nonempty prefix sum is positive). -/
theorem statement (k : ℕ) (hk : 0 < k) :
    (((Finset.univ.filter (fun σ : Equiv.Perm (Fin (3 * k + 1)) =>
        ∀ m : Fin (3 * k + 1),
          ¬ (3 ∣ ∑ i ∈ Finset.univ.filter (fun i : Fin (3 * k + 1) => i ≤ m),
                ((σ i : ℕ) + 1)))).card : ℚ)
      / ((3 * k + 1).factorial : ℚ)) = answer k := by
  sorry

-- @@nonvac
theorem nonvacuity : ∃ k : ℕ, 0 < k := ⟨1, Nat.one_pos⟩

end PA
