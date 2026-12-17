import Mathlib

open MeasureTheory

namespace PA

-- @@core
abbrev Dom (bound : ℤ) : Prop :=
  1 ≤ bound ∧ bound ≤ 100

noncomputable abbrev answer (_bound : ℤ) : ℝ :=
  Real.exp 1

noncomputable def uniformIcc (b : ℝ) : Measure ℝ :=
  (ENNReal.ofReal b)⁻¹ • (volume : Measure ℝ).restrict (Set.Icc 0 b)

def IsIIDUniform {Ω : Type*} [MeasurableSpace Ω] (b : ℝ) (μ : Measure Ω)
    (X : ℕ → Ω → ℝ) : Prop :=
  (∀ i : ℕ, Measurable (X i)) ∧
  ∀ k : ℕ, Measure.map (fun (ω : Ω) (i : Fin k) => X i.val ω) μ =
    Measure.pi (fun _ : Fin k => uniformIcc b)

noncomputable def firstExceed {Ω : Type*} (b : ℝ) (X : ℕ → Ω → ℝ) (ω : Ω) : ℕ :=
  sInf {n : ℕ | 1 ≤ n ∧ b < (Finset.range n).sum (fun i => X i ω)}

theorem statement (bound : ℤ) (h : Dom bound) :
    (∃ μ : Measure (ℕ → ℝ),
      IsProbabilityMeasure μ ∧ IsIIDUniform (bound : ℝ) μ (fun (i : ℕ) (ω : ℕ → ℝ) => ω i)) ∧
    ∀ (Ω : Type) [MeasurableSpace Ω] (μ : Measure Ω) [IsProbabilityMeasure μ]
      (X : ℕ → Ω → ℝ),
      IsIIDUniform (bound : ℝ) μ X →
      (∀ᵐ ω ∂μ, ∃ n : ℕ, 1 ≤ n ∧ (bound : ℝ) < (Finset.range n).sum (fun i => X i ω)) ∧
      Integrable (fun (ω : Ω) => (firstExceed (bound : ℝ) X ω : ℝ)) μ ∧
      (∫ ω, (firstExceed (bound : ℝ) X ω : ℝ) ∂μ) = answer bound := by
  sorry

-- @@inst_R1
example := statement 35 (by decide)

-- @@key_R1
example : answer 35 = Real.exp 1 := by simp

-- @@inst_R2
example := statement 78 (by decide)

-- @@key_R2
example : answer 78 = Real.exp 1 := by simp

-- @@inst_R3
example := statement 92 (by decide)

-- @@key_R3
example : answer 92 = Real.exp 1 := by simp

-- @@inst_R4
example := statement 27 (by decide)

-- @@key_R4
example : answer 27 = Real.exp 1 := by simp

-- @@inst_R5
example := statement 82 (by decide)

-- @@key_R5
example : answer 82 = Real.exp 1 := by simp

-- @@inst_D1
example := statement 39 (by decide)

-- @@key_D1
example : answer 39 = Real.exp 1 := by simp

-- @@inst_D2
example := statement 97 (by decide)

-- @@key_D2
example : answer 97 = Real.exp 1 := by simp

-- @@inst_D3
example := statement 41 (by decide)

-- @@key_D3
example : answer 41 = Real.exp 1 := by simp

-- @@inst_D4
example := statement 12 (by decide)

-- @@key_D4
example : answer 12 = Real.exp 1 := by simp

-- @@inst_D5
example := statement 74 (by decide)

-- @@key_D5
example : answer 74 = Real.exp 1 := by simp

-- @@inst_D6
example := statement 2 (by decide)

-- @@key_D6
example : answer 2 = Real.exp 1 := by simp

-- @@inst_D7
example := statement 1 (by decide)

-- @@key_D7
example : answer 1 = Real.exp 1 := by simp

-- @@inst_D8
example := statement 100 (by decide)

-- @@key_D8
example : answer 100 = Real.exp 1 := by simp

-- @@nonvac
theorem nonvacuity : ∃ bound : ℤ, Dom bound :=
  ⟨1, by decide⟩

end PA
