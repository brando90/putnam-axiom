import Mathlib
open Polynomial

namespace PA

-- @@core
/-- The polynomial `q(x) = ∑_{k=1}^{p-1} a_k x^k` over `𝔽_p` with `a_k = k^((p-1)/2) mod p`. -/
noncomputable def q (p : ℕ) : Polynomial (ZMod p) :=
  ∑ k ∈ Finset.Icc 1 (p - 1), C ((k : ZMod p) ^ ((p - 1) / 2)) * X ^ k

noncomputable abbrev answer (p : ℕ) : ℕ := (p - 1) / 2

theorem statement (p : ℕ) (hp : p.Prime) (hodd : Odd p) :
    IsGreatest {n : ℕ | (X - C (1 : ZMod p)) ^ n ∣ q p} (answer p) := by
  sorry

-- @@nonvac
theorem nonvacuity : ∃ p : ℕ, p.Prime ∧ Odd p :=
  ⟨3, by norm_num, by decide⟩

end PA
