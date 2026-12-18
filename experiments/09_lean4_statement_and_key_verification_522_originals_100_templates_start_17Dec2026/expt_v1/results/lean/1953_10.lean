import Mathlib

open Real Set

namespace PA

-- @@core

/-- Domain where the solution lives: `1 - n x > 0`. -/
def dom (n : ℝ) : Set ℝ := {x | 0 < 1 - n * x}

/-- Stored key: `y + z = (1 - n x)^(-1/n)`. -/
noncomputable abbrev answer : ℝ → ℝ → ℝ := fun n x => (1 - n * x) ^ (-1 / n)

/-- `(y,z)` solves the system on `I` with `y(0)=1`, `z(0)=0`. -/
def IsSol (n : ℝ) (I : Set ℝ) (y z : ℝ → ℝ) : Prop :=
  (∀ x ∈ I, HasDerivAt y (z x * (y x + z x) ^ n) x) ∧
  (∀ x ∈ I, HasDerivAt z (y x * (y x + z x) ^ n) x) ∧
  y 0 = 1 ∧ z 0 = 0

theorem statement (n : ℝ) (hn : n ≠ 0) :
    (∃ y z : ℝ → ℝ, IsSol n (dom n) y z) ∧
    ∀ (I : Set ℝ), IsOpen I → I.OrdConnected → (0 : ℝ) ∈ I → I ⊆ dom n →
      ∀ y z : ℝ → ℝ, IsSol n I y z → ∀ x ∈ I, y x + z x = answer n x := by
  sorry

-- @@nonvac

theorem nonvacuity : ∃ (n : ℝ) (I : Set ℝ) (y z : ℝ → ℝ), n ≠ 0 ∧ IsOpen I ∧
    I.OrdConnected ∧ (0 : ℝ) ∈ I ∧ I ⊆ dom n ∧ IsSol n I y z := by
  refine ⟨1, Iio 1, fun x => (1 / (1 - x) + (1 - x)) / 2,
    fun x => (1 / (1 - x) - (1 - x)) / 2, one_ne_zero, isOpen_Iio, ordConnected_Iio,
    by norm_num, ?_, ?_, ?_, ?_, ?_⟩
  · intro x hx; simp only [dom, mem_setOf_eq, mem_Iio] at *; linarith
  · intro x hx
    have hx' : (1 - x) ≠ 0 := by simp only [mem_Iio] at hx; linarith
    have h1 : HasDerivAt (fun x : ℝ => 1 - x) (-1) x := by
      simpa using (hasDerivAt_id x).const_sub 1
    have h2 := ((h1.inv hx').add h1).div_const 2
    simp only [one_div, Real.rpow_one]
    convert h2 using 1
    field_simp; ring
  · intro x hx
    have hx' : (1 - x) ≠ 0 := by simp only [mem_Iio] at hx; linarith
    have h1 : HasDerivAt (fun x : ℝ => 1 - x) (-1) x := by
      simpa using (hasDerivAt_id x).const_sub 1
    have h2 := ((h1.inv hx').sub h1).div_const 2
    simp only [one_div, Real.rpow_one]
    convert h2 using 1
    field_simp; ring
  · norm_num
  · norm_num

end PA
