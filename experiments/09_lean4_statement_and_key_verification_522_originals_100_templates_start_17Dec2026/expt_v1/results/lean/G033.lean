import Mathlib

open MeasureTheory

namespace PA

-- @@core
/-- The template's only meaningful parameter is the temperature value `k`
(generator: `RandomInt(2,200)`); the variable letters `x`, `y` are rename-only. -/
def Dom (k : ℕ) : Prop := 2 ≤ k ∧ k ≤ 200

/-- Key: P(min = k) = P(x = k) + P(y = k) - P(max = k), as a function of the three
given probabilities `pA = P(x = k)`, `pB = P(y = k)`, `pC = P(max(x,y) = k)`. -/
noncomputable abbrev answer (_k : ℕ) (pA pB pC : ℝ) : ℝ := pA + pB - pC

/-- For any probability space and any two (not necessarily independent) real-valued
random variables `X` (Chicago) and `Y` (Detroit), the probability that `min X Y = k`
is determined by the three given probabilities via `answer`. -/
theorem statement (k : ℕ) (h : Dom k)
    (Ω : Type) [MeasurableSpace Ω] (μ : Measure Ω) [IsProbabilityMeasure μ]
    (X Y : Ω → ℝ) (hX : Measurable X) (hY : Measurable Y) :
    (μ {ω | min (X ω) (Y ω) = (k : ℝ)}).toReal =
      answer k (μ {ω | X ω = (k : ℝ)}).toReal (μ {ω | Y ω = (k : ℝ)}).toReal
        (μ {ω | max (X ω) (Y ω) = (k : ℝ)}).toReal := by sorry

-- @@inst_R1
example := statement 81 (by norm_num [Dom])
-- @@key_R1
example : answer 81 = fun pA pB pC => pA + pB - pC := rfl
-- @@inst_R2
example := statement 85 (by norm_num [Dom])
-- @@key_R2
example : answer 85 = fun pA pB pC => pA + pB - pC := rfl
-- @@inst_R3
example := statement 77 (by norm_num [Dom])
-- @@key_R3
example : answer 77 = fun pA pB pC => pA + pB - pC := rfl
-- @@inst_R4
example := statement 51 (by norm_num [Dom])
-- @@key_R4
example : answer 51 = fun pA pB pC => pA + pB - pC := rfl
-- @@inst_R5
example := statement 99 (by norm_num [Dom])
-- @@key_R5
example : answer 99 = fun pA pB pC => pA + pB - pC := rfl
-- @@inst_D1
example := statement 176 (by norm_num [Dom])
-- @@key_D1
example : answer 176 = fun pA pB pC => pA + pB - pC := rfl
-- @@inst_D2
example := statement 10 (by norm_num [Dom])
-- @@key_D2
example : answer 10 = fun pA pB pC => pA + pB - pC := rfl
-- @@inst_D3
example := statement 140 (by norm_num [Dom])
-- @@key_D3
example : answer 140 = fun pA pB pC => pA + pB - pC := rfl
-- @@inst_D4
example := statement 108 (by norm_num [Dom])
-- @@key_D4
example : answer 108 = fun pA pB pC => pA + pB - pC := rfl
-- @@inst_D5
example := statement 67 (by norm_num [Dom])
-- @@key_D5
example : answer 67 = fun pA pB pC => pA + pB - pC := rfl
-- @@inst_D6
example := statement 17 (by norm_num [Dom])
-- @@key_D6
example : answer 17 = fun pA pB pC => pA + pB - pC := rfl
-- @@inst_D7
example := statement 2 (by norm_num [Dom])
-- @@key_D7
example : answer 2 = fun pA pB pC => pA + pB - pC := rfl
-- @@inst_D8
example := statement 200 (by norm_num [Dom])
-- @@key_D8
example : answer 200 = fun pA pB pC => pA + pB - pC := rfl

-- @@nonvac
theorem nonvacuity : ∃ k : ℕ, Dom k ∧ ∃ (Ω : Type) (_ : MeasurableSpace Ω) (μ : Measure Ω),
    IsProbabilityMeasure μ ∧ ∃ X Y : Ω → ℝ, Measurable X ∧ Measurable Y :=
  ⟨70, by norm_num [Dom], Unit, inferInstance, Measure.dirac (), inferInstance,
    fun _ => 70, fun _ => 70, measurable_const, measurable_const⟩

end PA
