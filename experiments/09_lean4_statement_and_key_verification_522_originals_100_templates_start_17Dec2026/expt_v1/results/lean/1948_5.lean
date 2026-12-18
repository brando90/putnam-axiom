import Mathlib
open Finset
namespace PA
-- @@core
noncomputable abbrev answer : ℕ → ℂ := fun n => (n : ℂ) ^ n * (-1 : ℂ) ^ ((n - 1) * (n - 2) / 2)

/-- `x : Fin n → ℂ` is an enumeration of the n-th roots of unity: it is injective and
every value is an n-th root of unity. Since there are exactly n such roots, x hits each one. -/
theorem statement (n : ℕ) (hn : 0 < n) (x : Fin n → ℂ) (hinj : Function.Injective x)
    (hroot : ∀ i, x i ^ n = 1) :
    (∏ i : Fin n, ∏ j ∈ Finset.Ioi i, (x i - x j) ^ 2) = answer n := by sorry
-- @@nonvac
theorem nonvacuity : ∃ (n : ℕ) (x : Fin n → ℂ), 0 < n ∧ Function.Injective x ∧ ∀ i, x i ^ n = 1 :=
  ⟨1, fun _ => 1, by norm_num, fun a b _ => Subsingleton.elim a b, fun _ => by simp⟩
end PA
