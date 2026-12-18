import Mathlib

open MeasureTheory Set

namespace PA

-- @@core
abbrev Point := ℝ × ℝ

def dot (a p : Point) : ℝ := a.1 * p.1 + a.2 * p.2

-- Supporting half-planes of a polygon circumscribed about the unit circle.
def body (S : Finset Point) : Set Point :=
  {p | ∀ a ∈ S, dot a p ≤ 1}

def Admissible (S : Finset Point) : Prop :=
  (∀ a ∈ S, dot a a = 1) ∧
  ∃ R : ℝ, 0 < R ∧ ∀ p ∈ body S, |p.1| ≤ R ∧ |p.2| ≤ R

noncomputable def N (S : Finset Point) (c : Point) : ℕ :=
  {p : Point | p ∈ frontier (body S) ∧
    (p.1 - c.1)^2 + (p.2 - c.2)^2 = 1}.ncard

def H (S : Finset Point) : Set Point := {c | 1 ≤ N S c}

noncomputable def F (S : Finset Point) : ℝ :=
  (volume (H S)).toReal

noncomputable def average (S : Finset Point) : ℝ :=
  (1 / F S) * ∫ c in H S, (N S c : ℝ)

noncomputable abbrev answer : ℝ := 8 / 3

theorem statement :
    IsLeast {u : ℝ | ∀ S : Finset Point, Admissible S → average S < u} answer := by
  sorry

-- @@nonvac
theorem nonvacuity : ∃ S : Finset Point, Admissible S := by
  classical
  refine ⟨{(1, 0), (-1, 0), (0, 1), (0, -1)}, ?_⟩
  constructor
  · intro a ha
    simp only [Finset.mem_insert, Finset.mem_singleton] at ha
    rcases ha with rfl | rfl | rfl | rfl <;> norm_num [dot]
  · refine ⟨1, by norm_num, ?_⟩
    intro p hp
    have h1 := hp (1, 0) (by simp)
    have h2 := hp (-1, 0) (by simp)
    have h3 := hp (0, 1) (by simp)
    have h4 := hp (0, -1) (by simp)
    simp only [dot, one_mul, zero_mul, zero_add, add_zero, neg_one_mul] at h1 h2 h3 h4
    exact ⟨abs_le.mpr ⟨by linarith, h1⟩, abs_le.mpr ⟨by linarith, h3⟩⟩

end PA
