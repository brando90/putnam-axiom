import Mathlib

open Filter Topology

namespace PA

-- @@core

/-- Stored key: distance from the starting point to the limit point, as a function of the turning angle θ. -/
noncomputable abbrev answer : ℝ → ℝ := fun θ =>
  Real.sqrt ((Real.log (2 * Real.sin (θ / 2))) ^ 2 + (1 / 4) * (θ - Real.pi) ^ 2)

/-- The broken line starts at 0. Its p-th segment (0-indexed) has length 1/(p+1) and direction
e^{i p θ}, because each segment turns by θ from the one before. The vertices are the partial sums.
The limit point exists (the partial sums converge) and its distance from 0 equals `answer θ`. -/
theorem statement (θ : ℝ) (h0 : 0 < θ) (h1 : θ < 2 * Real.pi) :
    ∃ S : ℂ,
      Tendsto
        (fun N : ℕ => ∑ p ∈ Finset.range N,
          (1 / ((p : ℂ) + 1)) * Complex.exp (Complex.I * ((p : ℂ) * (θ : ℂ))))
        atTop (𝓝 S) ∧
      ‖S‖ = answer θ := by
  sorry

-- @@nonvac

theorem nonvacuity : ∃ θ : ℝ, 0 < θ ∧ θ < 2 * Real.pi :=
  ⟨Real.pi, Real.pi_pos, by linarith [Real.pi_pos]⟩

end PA
