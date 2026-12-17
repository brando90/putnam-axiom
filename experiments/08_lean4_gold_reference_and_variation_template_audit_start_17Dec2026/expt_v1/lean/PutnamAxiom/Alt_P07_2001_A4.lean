import Mathlib.Tactic
import Mathlib.Data.Real.Sqrt

namespace PutnamAxiom.Alt_P07_2001_A4

/-- Second formalization via 2D determinant area of vertices R, S, T in reference triangle A=(0,0), B=(1,0), C=(0,2*Area):
    AF/AC = z => F = (0, 2*z*Area), R = midpoint(B,F) = (1/2, z*Area);
    BG/BA = z => G = (1-z, 0), S = midpoint(C,G) = ((1-z)/2, Area);
    CE/CB = z => E = (z, 2*(1-z)*Area), T = midpoint(A,E) = (z/2, (1-z)*Area), where z^2 + z = 1!
    Notice (x_S - x_R)*(y_T - y_R) - (x_T - x_R)*(y_S - y_R) = (-z/2)*(1 - 2*z)*Area - ((z-1)/2)*(1 - z)*Area = Area*(2*z^2 - z + 1 - 2*z + z^2)/2?
    Let's check: (-z/2)*(1-2*z) - ((z-1)/2)*(1-z) = (-z + 2*z^2 - (-z^2 + 2*z - 1))/2 = (3*z^2 - 3*z + 1)/2 = (3*(1-z) - 3*z + 1)/2 = (4 - 6*z)/2 = 2 - 3*z!
    Then detArea2D = |Area * (2 - 3*z)| / 2 = Area * (2 - 3*(√5 - 1)/2) / 2 = Area * (7 - 3*√5) / 4! -/
noncomputable def detArea2D (x1 y1 x2 y2 x3 y3 : ℝ) : ℝ :=
  |(x2 - x1) * (y3 - y1) - (x3 - x1) * (y2 - y1)| / 2

theorem alt_accepts_gold (Area : ℝ) (hA : Area > 0) :
    let u := (Real.sqrt 5 - 1) / 2
    detArea2D (1 / 2) (u * Area) ((1 - u) / 2) Area (u / 2) ((1 - u) * Area) =
      Area * (7 - 3 * Real.sqrt 5) / 4 := by
  dsimp only
  unfold detArea2D
  set u := (Real.sqrt 5 - 1) / 2
  have hu_sq : u ^ 2 = 1 - u := by
    simp only [u]
    have hs : Real.sqrt 5 ^ 2 = 5 := Real.sq_sqrt (by norm_num)
    nlinarith
  have hinner : ((1 - u) / 2 - 1 / 2) * ((1 - u) * Area - u * Area) -
      (u / 2 - 1 / 2) * (Area - u * Area) = Area * (2 - 3 * u) := by
    have hpoly : ((1 - u) / 2 - 1 / 2) * ((1 - u) * Area - u * Area) -
        (u / 2 - 1 / 2) * (Area - u * Area) = Area * (3 * u ^ 2 - 3 * u + 1) / 2 := by ring
    rw [hpoly, hu_sq]
    ring
  rw [hinner]
  have hs5_lt : Real.sqrt 5 < 23 / 10 := by rw [Real.sqrt_lt' (by norm_num)]; norm_num
  have h23u : 2 - 3 * u = (7 - 3 * Real.sqrt 5) / 2 := by simp only [u]; ring
  rw [h23u]
  have h7 : 7 - 3 * Real.sqrt 5 > 0 := by linarith
  rw [abs_of_pos (by positivity)]
  ring

theorem alt_witness :
    let u := (Real.sqrt 5 - 1) / 2
    detArea2D (1 / 2) (u * 15) ((1 - u) / 2) 15 (u / 2) ((1 - u) * 15) = (105 - 45 * Real.sqrt 5) / 4 := by
  dsimp only
  rw [alt_accepts_gold 15 (by norm_num)]
  ring

theorem alt_rejects_wrong :
    let u := (Real.sqrt 5 - 1) / 2
    detArea2D (1 / 2) (u * 15) ((1 - u) / 2) 15 (u / 2) ((1 - u) * 15) ≠ (7 - 45 * Real.sqrt 5) / 4 := by
  dsimp only
  rw [alt_accepts_gold 15 (by norm_num)]
  intro h
  linarith

end PutnamAxiom.Alt_P07_2001_A4
