import Mathlib

open Filter Topology

namespace PA

-- @@core

/-- First sum: ∑_{k=1}^{n} 1/√(n² + k²). -/
noncomputable def S1 (n : ℕ) : ℝ :=
  ∑ k ∈ Finset.Icc 1 n, 1 / Real.sqrt ((n : ℝ) ^ 2 + (k : ℝ) ^ 2)

/-- Second sum: ∑_{k=1}^{n} 1/√(n² + k). -/
noncomputable def S2 (n : ℕ) : ℝ :=
  ∑ k ∈ Finset.Icc 1 n, 1 / Real.sqrt ((n : ℝ) ^ 2 + (k : ℝ))

/-- Third sum: ∑_{k=1}^{n²} 1/√(n² + k). -/
noncomputable def S3 (n : ℕ) : ℝ :=
  ∑ k ∈ Finset.Icc 1 (n ^ 2), 1 / Real.sqrt ((n : ℝ) ^ 2 + (k : ℝ))

/-- Stored key (log(1+√2), 1, ∞), as a triple of extended reals. -/
noncomputable abbrev answer : EReal × EReal × EReal :=
  (((Real.log (1 + Real.sqrt 2) : ℝ) : EReal), (1 : EReal), (⊤ : EReal))

theorem statement :
    Tendsto (fun n : ℕ => ((S1 n : ℝ) : EReal)) atTop (𝓝 answer.1) ∧
    Tendsto (fun n : ℕ => ((S2 n : ℝ) : EReal)) atTop (𝓝 answer.2.1) ∧
    Tendsto (fun n : ℕ => ((S3 n : ℝ) : EReal)) atTop (𝓝 answer.2.2) := by
  sorry

-- @@nonvac
example : True := trivial
