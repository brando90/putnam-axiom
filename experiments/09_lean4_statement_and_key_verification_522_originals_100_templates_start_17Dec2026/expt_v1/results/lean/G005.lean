import Mathlib

namespace PA

-- @@core
abbrev Dom : Prop := True

def FixedParabola (p : ℝ) : Set (ℝ × ℝ) :=
  {q : ℝ × ℝ | q.2 ^ 2 = 4 * p * q.1}

def RollingInit (p : ℝ) : Set (ℝ × ℝ) :=
  {q : ℝ × ℝ | q.2 ^ 2 = -4 * p * q.1}

def IsParabolaVertex (C : Set (ℝ × ℝ)) (V : ℝ × ℝ) : Prop :=
  V ∈ C ∧ ∃ ν : ℝ × ℝ, ν.1 ^ 2 + ν.2 ^ 2 = 1 ∧
    ∀ Z : ℝ × ℝ, Z ∈ C ↔
      (Z.1 - 2 * ((Z.1 - V.1) * ν.1 + (Z.2 - V.2) * ν.2) * ν.1,
       Z.2 - 2 * ((Z.1 - V.1) * ν.1 + (Z.2 - V.2) * ν.2) * ν.2) ∈ C

def RollsWithoutSlipping (p : ℝ) (g : ℝ → ℝ × ℝ → ℝ × ℝ) : Prop :=
  ∃ x₀ y₀ c s P₁ P₂ : ℝ → ℝ,
    Differentiable ℝ x₀ ∧
    Differentiable ℝ y₀ ∧
    Differentiable ℝ c ∧
    Differentiable ℝ s ∧
    Differentiable ℝ P₁ ∧
    Differentiable ℝ P₂ ∧
    (∀ t : ℝ, ∀ q : ℝ × ℝ,
      g t q = (x₀ t + c t * q.1 - s t * q.2, y₀ t + s t * q.1 + c t * q.2)) ∧
    (∀ t : ℝ, (c t) ^ 2 + (s t) ^ 2 = 1) ∧
    x₀ 0 = 0 ∧ y₀ 0 = 0 ∧ c 0 = 1 ∧ s 0 = 0 ∧
    (∀ t : ℝ, (P₁ t, P₂ t) ∈ RollingInit p) ∧
    Set.range (fun t : ℝ => g t (P₁ t, P₂ t)) = FixedParabola p ∧
    (∀ t : ℝ, ∃ n : ℝ × ℝ, n ≠ (0, 0) ∧
      (∀ X : ℝ × ℝ, X ∈ FixedParabola p →
        (X.1 - (g t (P₁ t, P₂ t)).1) * n.1 + (X.2 - (g t (P₁ t, P₂ t)).2) * n.2 ≥ 0) ∧
      (∀ Y : ℝ × ℝ, Y ∈ Set.image (g t) (RollingInit p) →
        (Y.1 - (g t (P₁ t, P₂ t)).1) * n.1 + (Y.2 - (g t (P₁ t, P₂ t)).2) * n.2 ≤ 0)) ∧
    (∀ t₀ : ℝ,
      deriv (fun t : ℝ => (g t (P₁ t₀, P₂ t₀)).1) t₀ = 0 ∧
      deriv (fun t : ℝ => (g t (P₁ t₀, P₂ t₀)).2) t₀ = 0)

def VertexLocus (p : ℝ) : Set (ℝ × ℝ) :=
  {V : ℝ × ℝ | ∃ g : ℝ → ℝ × ℝ → ℝ × ℝ,
    RollsWithoutSlipping p g ∧ ∃ t : ℝ, IsParabolaVertex (Set.image (g t) (RollingInit p)) V}

noncomputable abbrev answer : ℝ → Set (ℝ × ℝ) :=
  fun p => {V : ℝ × ℝ | (V.1 ^ 2 + V.2 ^ 2) * V.1 + 2 * p * V.2 ^ 2 = 0}

theorem statement (h : Dom) (p : ℝ) (hp : p ≠ 0) :
    VertexLocus p = answer p := by
  sorry

-- @@nonvac
theorem nonvacuity : ∃ p : ℝ, Dom ∧ p ≠ 0 :=
  ⟨1, trivial, one_ne_zero⟩

end PA
