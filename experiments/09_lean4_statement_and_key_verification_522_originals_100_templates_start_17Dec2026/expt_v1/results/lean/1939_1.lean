import Mathlib

open Set

namespace PA

-- @@core
/-- The plane curve `y^2 = x^3`. -/
def curve : Set (ℝ × ℝ) :=
  {p | p.2 ^ 2 = p.1 ^ 3}

/-- A subset `S ⊆ ℝ × ℝ` has a regular tangent at `P` making an unoriented angle `θ`
with the x-axis, witnessed by a local differentiable curve in `S` through `P`
with non-vertical velocity `(vx, vy)` satisfying `|vy / vx| = tan θ`. -/
def hasTangentAngleWithXAxis (S : Set (ℝ × ℝ)) (P : ℝ × ℝ) (θ : ℝ) : Prop :=
  ∃ (σ : ℝ → ℝ × ℝ) (t₀ δ vx vy : ℝ),
    0 < δ ∧
    (∀ t, |t - t₀| < δ → σ t ∈ S) ∧
    σ t₀ = P ∧
    HasDerivAt (fun t => (σ t).1) vx t₀ ∧
    HasDerivAt (fun t => (σ t).2) vy t₀ ∧
    vx ≠ 0 ∧
    |vy / vx| = Real.tan θ

/-- Euclidean (`ℓ₂`) distance on `ℝ × ℝ` (note that `dist` on `ℝ × ℝ` in Mathlib is `ℓ_∞`). -/
noncomputable def euclidDist (p q : ℝ × ℝ) : ℝ :=
  Real.sqrt ((p.1 - q.1) ^ 2 + (p.2 - q.2) ^ 2)

/-- The set of Euclidean polygonal approximation lengths of `γ` over partitions of `[a, b]`. -/
def polygonalLengths (γ : ℝ → ℝ × ℝ) (a b : ℝ) : Set ℝ :=
  {l | ∃ (n : ℕ) (t : ℕ → ℝ),
    Monotone t ∧ t 0 = a ∧ t n = b ∧
    l = Finset.sum (Finset.range n) (fun i => euclidDist (γ (t i)) (γ (t (i + 1))))}

noncomputable abbrev answer : ℝ :=
  (8 / 27) * (2 * Real.sqrt 2 - 1)

theorem statement
    (P : ℝ × ℝ)
    (a b : ℝ)
    (γ : ℝ → ℝ × ℝ)
    (hP_curve : P ∈ curve)
    (hP_tan : hasTangentAngleWithXAxis curve P (45 * Real.pi / 180))
    (hab : a ≤ b)
    (hγ_cont : ContinuousOn γ (Icc a b))
    (hγ_inj : InjOn γ (Icc a b))
    (hγ_curve : MapsTo γ (Icc a b) curve)
    (hγ_start : γ a = (0, 0))
    (hγ_end : γ b = P) :
    IsLUB (polygonalLengths γ a b) answer := by
  sorry

-- @@nonvac
theorem nonvacuity :
    ∃ (P : ℝ × ℝ) (a b : ℝ) (γ : ℝ → ℝ × ℝ),
      P ∈ curve ∧
      hasTangentAngleWithXAxis curve P (45 * Real.pi / 180) ∧
      a ≤ b ∧
      ContinuousOn γ (Icc a b) ∧
      InjOn γ (Icc a b) ∧
      MapsTo γ (Icc a b) curve ∧
      γ a = (0, 0) ∧
      γ b = P := by
  refine ⟨((4 / 9 : ℝ), (8 / 27 : ℝ)), 0, 2 / 3, fun t : ℝ => (t ^ 2, t ^ 3),
    ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_⟩
  · change (8 / 27 : ℝ) ^ 2 = (4 / 9 : ℝ) ^ 3
    norm_num
  · refine ⟨fun t : ℝ => (t ^ 2, t ^ 3), 2 / 3, 1, 4 / 3, 4 / 3,
      by norm_num, ?_, Prod.ext (by norm_num) (by norm_num), ?_, ?_, by norm_num, ?_⟩
    · intro t _
      change (t ^ 3) ^ 2 = (t ^ 2) ^ 3
      ring
    · change HasDerivAt (fun t : ℝ => t ^ 2) (4 / 3) (2 / 3)
      convert hasDerivAt_pow 2 (2 / 3 : ℝ) using 1
      norm_num
    · change HasDerivAt (fun t : ℝ => t ^ 3) (4 / 3) (2 / 3)
      convert hasDerivAt_pow 3 (2 / 3 : ℝ) using 1
      norm_num
    · have hangle : (45 : ℝ) * Real.pi / 180 = Real.pi / 4 := by ring
      rw [hangle, Real.tan_pi_div_four, div_self (by norm_num : (4 / 3 : ℝ) ≠ 0)]
      exact abs_one
  · norm_num
  · exact (by fun_prop : Continuous fun t : ℝ => (t ^ 2, t ^ 3)).continuousOn
  · intro t₁ ht₁ t₂ ht₂ h
    have h1 : t₁ ^ 2 = t₂ ^ 2 := congrArg Prod.fst h
    have hfac : (t₁ - t₂) * (t₁ + t₂) = 0 := by
      rw [show (t₁ - t₂) * (t₁ + t₂) = t₁ ^ 2 - t₂ ^ 2 by ring, h1, sub_self]
    rcases mul_eq_zero.mp hfac with hsub | hadd
    · linarith
    · have h01 : 0 ≤ t₁ := ht₁.1
      have h02 : 0 ≤ t₂ := ht₂.1
      linarith
  · intro t _
    change (t ^ 3) ^ 2 = (t ^ 2) ^ 3
    ring
  · exact Prod.ext (by norm_num) (by norm_num)
  · exact Prod.ext (by norm_num) (by norm_num)

end PA
