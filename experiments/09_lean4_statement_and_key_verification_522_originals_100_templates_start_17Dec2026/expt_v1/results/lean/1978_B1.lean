import Mathlib
open Real

namespace PA

-- @@core
/-- Vertex `i` of the octagon: the point at angle `θ i` on the circle of radius `R` about the origin. -/
noncomputable def vx (R : ℝ) (θ : Fin 8 → ℝ) (i : Fin 8) : ℝ := R * Real.cos (θ i)
noncomputable def vy (R : ℝ) (θ : Fin 8 → ℝ) (i : Fin 8) : ℝ := R * Real.sin (θ i)

/-- Length of side `i`, joining vertex `i` and vertex `i+1` (indices mod 8). -/
noncomputable def side (R : ℝ) (θ : Fin 8 → ℝ) (i : Fin 8) : ℝ :=
  Real.sqrt ((vx R θ (i + 1) - vx R θ i) ^ 2 + (vy R θ (i + 1) - vy R θ i) ^ 2)

/-- Shoelace area of the polygon with vertices 0,1,...,7 in order. -/
noncomputable def area (R : ℝ) (θ : Fin 8 → ℝ) : ℝ :=
  (1 / 2) * |∑ i : Fin 8, (vx R θ i * vy R θ (i + 1) - vx R θ (i + 1) * vy R θ i)|

noncomputable abbrev answer : ℝ := 13 + 12 * Real.sqrt 2

/-- Every convex octagon inscribed in a circle (vertices at strictly increasing angles within one
turn, which is exactly a convex inscribed octagon listed counterclockwise) whose sides 0,1,2,3 have
length 3 and sides 4,5,6,7 have length 2 has area `answer`. -/
theorem statement : ∀ (R : ℝ) (θ : Fin 8 → ℝ), 0 < R → StrictMono θ → θ 7 < θ 0 + 2 * Real.pi →
    (∀ i : Fin 8, i.val < 4 → side R θ i = 3) → (∀ i : Fin 8, 4 ≤ i.val → side R θ i = 2) →
    area R θ = answer := by sorry

-- @@nonvac
lemma chord_sq (R a b : ℝ) :
    (R * Real.cos b - R * Real.cos a) ^ 2 + (R * Real.sin b - R * Real.sin a) ^ 2
      = 2 * R ^ 2 * (1 - Real.cos (b - a)) := by
  rw [Real.cos_sub]
  linear_combination R ^ 2 * (Real.sin_sq_add_cos_sq a) + R ^ 2 * (Real.sin_sq_add_cos_sq b)

lemma side_eq (R : ℝ) (θ : Fin 8 → ℝ) (i : Fin 8) :
    side R θ i = Real.sqrt (2 * R ^ 2 * (1 - Real.cos (θ (i + 1) - θ i))) := by
  simp only [side, vx, vy, chord_sq]

theorem nonvacuity : ∃ (R : ℝ) (θ : Fin 8 → ℝ), 0 < R ∧ StrictMono θ ∧ θ 7 < θ 0 + 2 * Real.pi ∧
    (∀ i : Fin 8, i.val < 4 → side R θ i = 3) ∧ (∀ i : Fin 8, 4 ≤ i.val → side R θ i = 2) := by
  set t : ℝ := 9 - 6 * Real.sqrt 2 with ht
  have h2 : Real.sqrt 2 ^ 2 = 2 := Real.sq_sqrt (by norm_num)
  have h2lo : (1.41 : ℝ) < Real.sqrt 2 := by
    rw [Real.lt_sqrt (by norm_num)]; norm_num
  have h2hi : Real.sqrt 2 < 1.42 := by
    rw [Real.sqrt_lt' (by norm_num)]; norm_num
  have tpos : 0 < t := by rw [ht]; linarith
  have tlt1 : t < 1 := by rw [ht]; linarith
  have key : 9 * (1 - t) ^ 2 = 8 * t ^ 2 := by
    rw [ht]; linear_combination 36 * h2
  clear_value t
  set a : ℝ := Real.arctan t with ha
  set u : ℝ := Real.sqrt (1 + t ^ 2) with hu
  have upos : 0 < u := Real.sqrt_pos.mpr (by positivity)
  have usq : u ^ 2 = 1 + t ^ 2 := Real.sq_sqrt (by positivity)
  have hs : Real.sin a = t / u := Real.sin_arctan t
  have hc : Real.cos a = 1 / u := Real.cos_arctan t
  have apos : 0 < a := by rw [ha]; exact Real.arctan_pos.mpr tpos
  have alt : a < Real.pi / 4 := by
    rw [ha, ← Real.arctan_one]; exact Real.arctan_strictMono tlt1
  set R : ℝ := 3 * u / (2 * t) with hR
  have Rpos : 0 < R := by positivity
  have c1 : 2 * R ^ 2 * (1 - Real.cos (2 * a)) = 3 ^ 2 := by
    rw [Real.cos_two_mul, hc, hR]; field_simp; linear_combination 36 * u ^ 2 * usq
  have c2 : 2 * R ^ 2 * (1 - Real.cos (Real.pi / 2 - 2 * a)) = 2 ^ 2 := by
    rw [Real.cos_pi_div_two_sub, Real.sin_two_mul, hs, hc, hR]
    field_simp; linear_combination 2 * u ^ 2 * key + 18 * u ^ 2 * usq
  have cyc : Real.cos (Real.pi / 2 - 2 * a - 2 * Real.pi) = Real.cos (Real.pi / 2 - 2 * a) :=
    Real.cos_sub_two_pi _
  refine ⟨R, ![0, 2 * a, 4 * a, 6 * a, 8 * a, 6 * a + Real.pi / 2, 4 * a + Real.pi,
      2 * a + 3 * Real.pi / 2], Rpos, ?_, ?_, ?_, ?_⟩
  · rw [Fin.strictMono_iff_lt_succ]
    intro i; fin_cases i <;> simp <;> linarith [Real.pi_pos]
  · simp; linarith [Real.pi_pos]
  · intro i hi
    rw [side_eq]
    have e : Real.cos (![0, 2 * a, 4 * a, 6 * a, 8 * a, 6 * a + Real.pi / 2, 4 * a + Real.pi,
      2 * a + 3 * Real.pi / 2] (i + 1) - ![0, 2 * a, 4 * a, 6 * a, 8 * a, 6 * a + Real.pi / 2,
      4 * a + Real.pi, 2 * a + 3 * Real.pi / 2] i) = Real.cos (2 * a) := by
      fin_cases i <;> simp at hi <;> simp <;> ring_nf
    rw [e, c1, Real.sqrt_sq (by norm_num)]
  · intro i hi
    rw [side_eq]
    have e : Real.cos (![0, 2 * a, 4 * a, 6 * a, 8 * a, 6 * a + Real.pi / 2, 4 * a + Real.pi,
      2 * a + 3 * Real.pi / 2] (i + 1) - ![0, 2 * a, 4 * a, 6 * a, 8 * a, 6 * a + Real.pi / 2,
      4 * a + Real.pi, 2 * a + 3 * Real.pi / 2] i) = Real.cos (Real.pi / 2 - 2 * a) := by
      fin_cases i <;> simp at hi <;> simp
      · congr 1; ring
      · congr 1; ring
      · congr 1; ring
      · rw [← cyc]; congr 1; ring
    rw [e, c2, Real.sqrt_sq (by norm_num)]

end PA
