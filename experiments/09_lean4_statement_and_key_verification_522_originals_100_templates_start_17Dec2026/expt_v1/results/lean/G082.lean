import Mathlib
open Real EuclideanGeometry
namespace PA
-- @@core
abbrev P2 := EuclideanSpace ℝ (Fin 2)
/-- centroid of triangle ABC -/
noncomputable def centroid3 (A B C : P2) : P2 := (1/3 : ℝ) • (A + B + C)
/-- incenter: barycentric (a : b : c) with a = |BC|, b = |CA|, c = |AB| -/
noncomputable def incenter3 (A B C : P2) : P2 :=
  (1 / (dist B C + dist C A + dist A B)) • (dist B C • A + dist C A • B + dist A B • C)
noncomputable abbrev answer : ℝ := π / 2
def Dom : Prop := True
theorem statement (_h : Dom) (A B C : P2) (hT : ¬ Collinear ℝ ({A, B, C} : Set P2))
    (hIG : incenter3 A B C ≠ centroid3 A B C)
    (hpar : ∃ t : ℝ, centroid3 A B C - incenter3 A B C = t • (B - A))
    (hβ : ∠ A B C = 2 * arctan (1/3)) :
    ∠ C A B = answer := by sorry
-- @@nonvac
lemma n1 : dist (!₂[(4:ℝ),0]) (!₂[0,3]) = 5 := by
  rw [EuclideanSpace.dist_eq]; simp [Fin.sum_univ_two]
  rw [show (4:ℝ)^2 + 3^2 = 5^2 by norm_num, Real.sqrt_sq (by norm_num)]
lemma n2 : dist (!₂[(0:ℝ),3]) (!₂[0,0]) = 3 := by
  rw [EuclideanSpace.dist_eq]; simp [Fin.sum_univ_two]
lemma n3 : dist (!₂[(0:ℝ),0]) (!₂[4,0]) = 4 := by
  rw [EuclideanSpace.dist_eq]; simp [Fin.sum_univ_two]
lemma atan2 : 2 * arctan (1/3) = arctan (3/4) := by
  rw [two_mul, Real.arctan_add (by norm_num)]; norm_num
lemma ang : ∠ (!₂[(0:ℝ),0]) (!₂[4,0]) (!₂[0,3]) = 2 * arctan (1/3) := by
  rw [atan2, EuclideanGeometry.angle, InnerProductGeometry.angle]
  have h1 : ‖(!₂[(0:ℝ),0]) -ᵥ (!₂[4,0])‖ = 4 := by
    rw [← dist_eq_norm_vsub]; exact n3
  have h2 : ‖(!₂[(0:ℝ),3]) -ᵥ (!₂[4,0])‖ = 5 := by
    rw [← dist_eq_norm_vsub, dist_comm]; exact n1
  rw [h1, h2]
  have h3 : inner ℝ ((!₂[(0:ℝ),0]) -ᵥ (!₂[4,0])) ((!₂[(0:ℝ),3]) -ᵥ (!₂[4,0])) = 16 := by
    simp [EuclideanSpace.inner_eq_star_dotProduct, Fin.sum_univ_two, dotProduct]
    norm_num
  rw [h3, Real.arccos_eq_arctan (by norm_num)]
  congr 1
  rw [show (1:ℝ) - (16/(4*5))^2 = (3/5)^2 by norm_num, Real.sqrt_sq (by norm_num)]; norm_num
theorem nonvacuity : Dom ∧ ∃ A B C : P2, ¬ Collinear ℝ ({A, B, C} : Set P2) ∧
    incenter3 A B C ≠ centroid3 A B C ∧
    (∃ t : ℝ, centroid3 A B C - incenter3 A B C = t • (B - A)) ∧
    ∠ A B C = 2 * arctan (1/3) := by
  refine ⟨trivial, !₂[0,0], !₂[4,0], !₂[0,3], ?_, ?_, ⟨1/12, ?_⟩, ang⟩
  · rw [collinear_iff_of_mem (p₀ := !₂[(0:ℝ),0]) (by simp)]
    rintro ⟨v, hv⟩
    obtain ⟨r1, h1⟩ := hv (!₂[4,0]) (by simp)
    obtain ⟨r2, h2⟩ := hv (!₂[0,3]) (by simp)
    have a0 := congrArg (fun w : P2 => w 0) h1
    have a1 := congrArg (fun w : P2 => w 1) h1
    have b1 := congrArg (fun w : P2 => w 1) h2
    simp at a0 a1 b1
    rcases a1 with h | h
    · rw [h] at a0; norm_num at a0
    · rw [h] at b1; norm_num at b1
  · unfold incenter3 centroid3; rw [n1, n2, n3]
    intro h
    have := congrArg (fun v : P2 => v 0) h
    simp at this; norm_num at this
  · unfold incenter3 centroid3; rw [n1, n2, n3]
    ext i; fin_cases i <;> simp <;> norm_num
end PA
