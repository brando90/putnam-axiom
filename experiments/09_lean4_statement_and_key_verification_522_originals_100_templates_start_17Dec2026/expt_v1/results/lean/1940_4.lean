import Mathlib

namespace PA

-- @@core
/-- Fixed parabola `y^2 = 4 p x`. -/
def fixedParabola (p : ℝ) : Set (ℝ × ℝ) := {P | P.2 ^ 2 = 4 * p * P.1}

/-- Rolling parabola (initial position) `y^2 = -4 p x`. -/
def rollingParabola (p : ℝ) : Set (ℝ × ℝ) := {P | P.2 ^ 2 = -4 * p * P.1}

/-- Closed convex region bounded by the fixed parabola. -/
def fixedRegion (p : ℝ) : Set (ℝ × ℝ) := {P | P.2 ^ 2 ≤ 4 * p * P.1}

/-- Closed convex region bounded by the rolling parabola. -/
def rollingRegion (p : ℝ) : Set (ℝ × ℝ) := {P | P.2 ^ 2 ≤ -4 * p * P.1}

/-- Linear part of a rotation by angle `θ`. -/
noncomputable def rotLin (θ : ℝ) (P : ℝ × ℝ) : ℝ × ℝ :=
  (Real.cos θ * P.1 - Real.sin θ * P.2, Real.sin θ * P.1 + Real.cos θ * P.2)

/-- Proper rigid motion: rotation by `θ` about the origin followed by translation by `v`. -/
noncomputable def rigidMotion (θ : ℝ) (v : ℝ × ℝ) (P : ℝ × ℝ) : ℝ × ℝ :=
  rotLin θ P + v

/-- Signed arc length along either parabola `x = ± y^2/(4p)`, measured from the vertex
(where `y = 0`) to the point with ordinate `y`. -/
noncomputable def arcLen (p y : ℝ) : ℝ :=
  ∫ t in (0 : ℝ)..y, Real.sqrt (1 + (t / (2 * p)) ^ 2)

/-- A position of the rolling parabola reached by rolling without slipping around the outside
of the fixed parabola, starting from the initial position (both vertices at the origin):
the rolling parabola is moved by a proper rigid motion `(θ, v)`; its point `q` (ordinate `a`)
is brought to the point `Q` (ordinate `b`) of the fixed parabola; the two closed regions meet
only at `Q` (the parabolas touch, from outside); the signed arc lengths from the vertices to
the contact points agree, and the image of the forward tangent of the rolling parabola at `q`
points along the forward tangent of the fixed parabola at `Q` (no slipping). -/
def IsRollingPosition (p θ : ℝ) (v : ℝ × ℝ) : Prop :=
  ∃ a b : ℝ,
    let q : ℝ × ℝ := (-(a ^ 2) / (4 * p), a)
    let Q : ℝ × ℝ := (b ^ 2 / (4 * p), b)
    q ∈ rollingParabola p ∧ Q ∈ fixedParabola p ∧
    rigidMotion θ v q = Q ∧
    fixedRegion p ∩ (rigidMotion θ v '' rollingRegion p) = {Q} ∧
    arcLen p a = arcLen p b ∧
    ∃ c : ℝ, 0 < c ∧ rotLin θ (-a / (2 * p), 1) = c • (b / (2 * p), 1)

/-- Locus of the vertex (image of the origin, the vertex of `y^2 = -4px`) of the rolling
parabola. -/
def vertexLocus (p : ℝ) : Set (ℝ × ℝ) :=
  {V | ∃ θ : ℝ, ∃ v : ℝ × ℝ, IsRollingPosition p θ v ∧ V = rigidMotion θ v (0, 0)}

noncomputable abbrev answer : ℝ → Set (ℝ × ℝ) :=
  fun p => {V | (V.1 ^ 2 + V.2 ^ 2) * V.1 + 2 * p * V.2 ^ 2 = 0}

theorem statement (p : ℝ) (hp : p ≠ 0) : vertexLocus p = answer p := by sorry

-- @@nonvac
theorem nonvacuity : ∃ p : ℝ, p ≠ 0 := ⟨1, one_ne_zero⟩

end PA
