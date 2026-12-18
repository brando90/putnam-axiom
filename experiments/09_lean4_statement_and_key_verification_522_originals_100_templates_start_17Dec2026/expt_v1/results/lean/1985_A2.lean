import Mathlib

namespace PA

-- @@core
noncomputable abbrev answer : ℝ := 2 / 3

/-- Configuration: triangle T with vertices (0,0), (d,0), (p,h); acute at all three vertices
(0 < p < d gives acute base angles, p*(d-p) < h^2 gives acute apex angle).
R = [a,b] × [0,y] with top corners (a,y),(b,y) on the two other sides;
S = [a',b'] × [y,t] with bottom side on the top side of R and top corners on the two other sides. -/
def config (q : ℝ) : Prop :=
  ∃ d p h a b y a' b' t : ℝ,
    0 < d ∧ 0 < h ∧ 0 < p ∧ p < d ∧ p * (d - p) < h ^ 2 ∧
    0 < y ∧ y < h ∧ a = p * y / h ∧ b = d - (d - p) * y / h ∧
    y < t ∧ t < h ∧ a' = p * t / h ∧ b' = d - (d - p) * t / h ∧
    q = ((b - a) * y + (b' - a') * (t - y)) / (d * h / 2)

theorem statement : IsGreatest {q : ℝ | config q} answer := by sorry

-- @@nonvac
theorem nonvacuity : ∃ q : ℝ, config q :=
  ⟨((3/2 - 1/2) * 1 + (5/4 - 3/4) * (3/2 - 1)) / (2 * 2 / 2),
    2, 1, 2, 1/2, 3/2, 1, 3/4, 5/4, 3/2, by norm_num⟩

end PA
