import Mathlib

open Polynomial

namespace PA

-- @@core

/-- The stored key `101^99`, as a natural number (101 is prime, so this is already
the factorization into powers of distinct primes). -/
noncomputable abbrev answer : ℕ := 101 ^ 99

/-- Any family of real polynomials `f n` with `f 0 = 1`, `f n (0) = 0` for `n ≥ 1`,
and `f_{n+1}'(x) = (n+1) f_n(x+1)` for `n ≥ 0` satisfies `f 100 (1) = answer`. -/
theorem statement (f : ℕ → Polynomial ℝ)
    (h0 : f 0 = 1)
    (hzero : ∀ n, 1 ≤ n → (f n).eval 0 = 0)
    (hder : ∀ n, derivative (f (n + 1)) = ((n : ℝ) + 1) • (f n).comp (X + 1)) :
    (f 100).eval 1 = (answer : ℝ) := by sorry

-- @@nonvac

theorem nonvacuity : ∃ f : ℕ → Polynomial ℝ,
    f 0 = 1 ∧ (∀ n, 1 ≤ n → (f n).eval 0 = 0) ∧
    (∀ n, derivative (f (n + 1)) = ((n : ℝ) + 1) • (f n).comp (X + 1)) := by
  refine ⟨fun n => if n = 0 then 1 else X * (X + C ((n : ℝ))) ^ (n - 1), by simp, ?_, ?_⟩
  · intro n hn
    have : n ≠ 0 := by omega
    simp [this]
  · intro n
    rcases n with _ | m
    · simp
    · simp only [Nat.add_eq_zero_iff, one_ne_zero, and_false, if_false,
        Nat.add_sub_cancel]
      simp only [derivative_mul, derivative_X, derivative_pow, derivative_add,
        derivative_C, add_zero, one_mul, mul_comp, X_comp, pow_comp, add_comp, C_comp,
        Nat.add_sub_cancel]
      rw [pow_succ]
      simp only [Nat.cast_add, Nat.cast_one, map_add, map_one, smul_eq_C_mul, map_natCast]
      ring

end PA
