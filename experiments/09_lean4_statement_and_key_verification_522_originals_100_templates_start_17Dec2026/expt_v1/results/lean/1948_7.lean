import Mathlib

open Polynomial

namespace PA

-- @@core
noncomputable abbrev answer : ℂ × ℂ × ℂ :=
  (1, (-2 : ℂ) + 2 * (Real.sqrt 3 : ℂ) * Complex.I, (-2 : ℂ) - 2 * (Real.sqrt 3 : ℂ) * Complex.I)

theorem statement
    (f : Polynomial ℂ) (x₁ x₂ x₃ : ℂ)
    (hf_deg : f.natDegree = 3)
    (hf_roots : ∃ a : ℂ, a ≠ 0 ∧ f = C a * (X - C x₁) * (X - C x₂) * (X - C x₃))
    (hne : (x₁, x₂, x₃) ≠ (0, 0, 0))
    (hdvd : derivative f ∣ f.comp (C 2 * X)) :
    ∃ c : ℂ, c ≠ 0 ∧
      List.Perm [x₁, x₂, x₃] [c * answer.1, c * answer.2.1, c * answer.2.2] := by
  sorry

-- @@nonvac
theorem nonvacuity :
    ∃ (f : Polynomial ℂ) (x₁ x₂ x₃ : ℂ),
      f.natDegree = 3 ∧
      (∃ a : ℂ, a ≠ 0 ∧ f = C a * (X - C x₁) * (X - C x₂) * (X - C x₃)) ∧
      (x₁, x₂, x₃) ≠ (0, 0, 0) ∧
      derivative f ∣ f.comp (C 2 * X) := by
  let x₁ : ℂ := 1
  let x₂ : ℂ := (-2 : ℂ) + 2 * (Real.sqrt 3 : ℂ) * Complex.I
  let x₃ : ℂ := (-2 : ℂ) - 2 * (Real.sqrt 3 : ℂ) * Complex.I
  let p₁ : Polynomial ℂ := X - C x₁
  let p₂ : Polynomial ℂ := X - C x₂
  let p₃ : Polynomial ℂ := X - C x₃
  let f : Polynomial ℂ := p₁ * p₂ * p₃
  have hd1 : p₁.natDegree = 1 := by dsimp only [p₁]; rw [natDegree_X_sub_C]
  have hd2 : p₂.natDegree = 1 := by dsimp only [p₂]; rw [natDegree_X_sub_C]
  have hd3 : p₃.natDegree = 1 := by dsimp only [p₃]; rw [natDegree_X_sub_C]
  have hne1 : p₁ ≠ 0 := by intro h; rw [h, natDegree_zero] at hd1; norm_num at hd1
  have hne2 : p₂ ≠ 0 := by intro h; rw [h, natDegree_zero] at hd2; norm_num at hd2
  have hne3 : p₃ ≠ 0 := by intro h; rw [h, natDegree_zero] at hd3; norm_num at hd3
  have hd12 : (p₁ * p₂).natDegree = 2 := by rw [natDegree_mul hne1 hne2, hd1, hd2]
  have hne12 : p₁ * p₂ ≠ 0 := by intro h; rw [h, natDegree_zero] at hd12; norm_num at hd12
  have hdf_deg : f.natDegree = 3 := by dsimp only [f]; rw [natDegree_mul hne12 hne3, hd12, hd3]
  have hf_roots : ∃ a : ℂ, a ≠ 0 ∧ f = C a * (X - C x₁) * (X - C x₂) * (X - C x₃) := by
    refine ⟨1, one_ne_zero, ?_⟩
    dsimp only [f, p₁, p₂, p₃]
    rw [map_one C, one_mul]
  have hne : (x₁, x₂, x₃) ≠ (0, 0, 0) := by
    intro h
    have h1 : x₁ = 0 := congrArg Prod.fst h
    dsimp only [x₁] at h1
    exact one_ne_zero h1
  have hC2 : (C (2 : ℂ) : Polynomial ℂ) = 2 := by
    rw [show (2 : ℂ) = 1 + 1 by norm_num, map_add, map_one]; ring
  have hC3 : (C (3 : ℂ) : Polynomial ℂ) = 3 := by
    rw [show (3 : ℂ) = 1 + 1 + 1 by norm_num, map_add, map_add, map_one]; ring
  have hC4 : (C (4 : ℂ) : Polynomial ℂ) = 4 := by
    rw [show (4 : ℂ) = 2 + 2 by norm_num, map_add, hC2]; ring
  have hC12 : (C (12 : ℂ) : Polynomial ℂ) = 12 := by
    rw [show (12 : ℂ) = 3 * 4 by norm_num, map_mul, hC3, hC4]; ring
  have hC16 : (C (16 : ℂ) : Polynomial ℂ) = 16 := by
    rw [show (16 : ℂ) = 4 * 4 by norm_num, map_mul, hC4]; ring
  have hx23_add : x₂ + x₃ = (-4 : ℂ) := by
    dsimp only [x₂, x₃]; ring
  have h3r : Real.sqrt 3 ^ 2 = 3 := by
    rw [Real.sq_sqrt]; norm_num
  have h3c : (Real.sqrt 3 : ℂ) ^ 2 = 3 := by
    exact_mod_cast h3r
  have hx23_mul : x₂ * x₃ = (16 : ℂ) := by
    dsimp only [x₂, x₃]
    calc ((-2 : ℂ) + 2 * (Real.sqrt 3 : ℂ) * Complex.I) *
          ((-2 : ℂ) - 2 * (Real.sqrt 3 : ℂ) * Complex.I)
        = 4 - 4 * (Real.sqrt 3 : ℂ) ^ 2 * Complex.I ^ 2 := by ring
      _ = 4 - 4 * 3 * (-1) := by rw [h3c, Complex.I_sq]
      _ = 16 := by norm_num
  have hquad : p₂ * p₃ = X * X + 4 * X + 16 := by
    dsimp only [p₂, p₃]
    calc ((X : Polynomial ℂ) - C x₂) * (X - C x₃)
        = X * X - (C x₂ + C x₃) * X + C x₂ * C x₃ := by ring
      _ = X * X - C (x₂ + x₃) * X + C (x₂ * x₃) := by
          rw [← map_add C x₂ x₃, ← map_mul C x₂ x₃]
      _ = X * X - C (-4 : ℂ) * X + C (16 : ℂ) := by rw [hx23_add, hx23_mul]
      _ = X * X - (-C (4 : ℂ)) * X + C (16 : ℂ) := by rw [map_neg C (4 : ℂ)]
      _ = X * X - (-4) * X + 16 := by rw [hC4, hC16]
      _ = X * X + 4 * X + 16 := by ring
  have hf_eq : f = X * X * X + C 3 * (X * X) + C 12 * X - C 16 := by
    dsimp only [f]
    rw [mul_assoc, hquad]
    dsimp only [p₁, x₁]
    rw [map_one C, hC3, hC12, hC16]
    ring
  have hderiv : derivative f = 3 * (X * X + 2 * X + 4) := by
    rw [hf_eq]
    simp only [map_sub, map_add, derivative_mul, derivative_X, derivative_C]
    rw [hC3, hC12]
    ring
  have hcomp : f.comp (C 2 * X) = 4 * ((X * X + 2 * X + 4) * (2 * X - 1)) := by
    rw [hf_eq]
    simp only [sub_comp, add_comp, mul_comp, X_comp, C_comp]
    rw [hC2, hC3, hC12, hC16]
    ring
  have h3_43 : (3 : Polynomial ℂ) * C (4 / 3 : ℂ) = 4 := by
    rw [← hC3, ← map_mul C (3 : ℂ) (4 / 3 : ℂ)]
    rw [show (3 : ℂ) * (4 / 3 : ℂ) = 4 by norm_num]
    exact hC4
  have hdvd : derivative f ∣ f.comp (C 2 * X) := by
    refine ⟨C (4 / 3 : ℂ) * (2 * X - 1), ?_⟩
    rw [hcomp, hderiv]
    calc (4 : Polynomial ℂ) * ((X * X + 2 * X + 4) * (2 * X - 1))
        = ((3 : Polynomial ℂ) * C (4 / 3 : ℂ)) * ((X * X + 2 * X + 4) * (2 * X - 1)) := by
            rw [h3_43]
      _ = 3 * (X * X + 2 * X + 4) * (C (4 / 3 : ℂ) * (2 * X - 1)) := by ring
  exact ⟨f, x₁, x₂, x₃, hdf_deg, hf_roots, hne, hdvd⟩

end PA
