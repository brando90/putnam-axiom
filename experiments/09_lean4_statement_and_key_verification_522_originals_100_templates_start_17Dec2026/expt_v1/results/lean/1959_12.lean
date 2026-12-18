import Mathlib

namespace PA

-- @@core
abbrev Point := Fin 3 → ℝ

def sqDist (p q : Point) : ℝ :=
  (p 0 - q 0)^2 + (p 1 - q 1)^2 + (p 2 - q 2)^2

def line₁ (t : ℝ) : Point := ![t + 1, 2*t + 4, -3*t + 5]

def line₂ (t : ℝ) : Point := ![4*t - 12, -t + 8, t + 17]

def sphere (c : Point) (r : ℝ) : Set Point :=
  {p | sqDist p c = r^2}

-- The line meets the sphere and never enters its open interior.
def Tangent (line : ℝ → Point) (c : Point) (r : ℝ) : Prop :=
  (∃ t : ℝ, sqDist (line t) c = r^2) ∧
  ∀ t : ℝ, r^2 ≤ sqDist (line t) c

def Admissible (c : Point) (r : ℝ) : Prop :=
  0 < r ∧ Tangent line₁ c r ∧ Tangent line₂ c r

noncomputable abbrev answer : Set Point :=
  {p | (502*p 0 + 915)^2 + (502*p 1 - 791)^2 +
    (502*p 2 - 8525)^2 = (251 : ℝ)*147^2}

theorem statement :
    {S : Set Point | ∃ c : Point, ∃ r : ℝ,
      Admissible c r ∧ S = sphere c r ∧
      ∀ c' : Point, ∀ r' : ℝ, Admissible c' r' → r ≤ r'} =
    {answer} := by
  sorry

-- @@nonvac
example : True := trivial

end PA
