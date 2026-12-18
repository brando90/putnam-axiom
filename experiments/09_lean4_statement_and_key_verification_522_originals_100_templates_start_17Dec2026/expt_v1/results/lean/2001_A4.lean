import Mathlib

namespace PA

-- @@core
abbrev Point := ℝ × ℝ

noncomputable def area (A B C : Point) : ℝ :=
  |(B.1 - A.1) * (C.2 - A.2) - (B.2 - A.2) * (C.1 - A.1)| / 2

def onSegment (P Q X : Point) : Prop :=
  ∃ u : ℝ, 0 ≤ u ∧ u ≤ 1 ∧
    X.1 = (1 - u) * P.1 + u * Q.1 ∧
    X.2 = (1 - u) * P.2 + u * Q.2

def isMidpoint (P Q X : Point) : Prop :=
  2 * X.1 = P.1 + Q.1 ∧ 2 * X.2 = P.2 + Q.2

def Configuration (A B C E F G R S T : Point) : Prop :=
  area A B C = 1 ∧
  onSegment B C E ∧ onSegment C A F ∧ onSegment A B G ∧
  onSegment A E R ∧ isMidpoint B F R ∧
  onSegment B F S ∧ isMidpoint C G S ∧
  onSegment C G T ∧ isMidpoint A E T

noncomputable abbrev answer : ℝ := (7 - 3 * Real.sqrt 5) / 4

theorem statement (A B C E F G R S T : Point)
    (h : Configuration A B C E F G R S T) :
    area R S T = answer := by
  sorry

-- @@nonvac
theorem nonvacuity : ∃ A B C E F G R S T : Point,
    Configuration A B C E F G R S T := by
  let z : ℝ := (Real.sqrt 5 - 1) / 2
  have hs : (Real.sqrt 5) ^ 2 = 5 := Real.sq_sqrt (by norm_num)
  have hn : 0 ≤ Real.sqrt 5 := Real.sqrt_nonneg 5
  have hz0 : 0 ≤ z := by dsimp [z]; nlinarith
  have hz1 : z ≤ 1 := by dsimp [z]; nlinarith
  have hz : z ^ 2 + z = 1 := by dsimp [z]; nlinarith
  refine ⟨(0, 0), (2, 0), (0, 1), (2*z, 1-z), (0, z),
    (2*(1-z), 0), (1, z/2), (1-z, 1/2), (z, (1-z)/2), ?_⟩
  refine ⟨by norm_num [area], ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_⟩
  · refine ⟨1-z, by linarith, by linarith, ?_, ?_⟩ <;> dsimp <;> ring
  · refine ⟨1-z, by linarith, by linarith, ?_, ?_⟩ <;> dsimp <;> ring
  · refine ⟨1-z, by linarith, by linarith, ?_, ?_⟩ <;> dsimp <;> ring
  · refine ⟨(1+z)/2, by linarith, by linarith, ?_, ?_⟩ <;> dsimp <;> nlinarith
  · constructor <;> dsimp <;> ring
  · refine ⟨(1+z)/2, by linarith, by linarith, ?_, ?_⟩ <;> dsimp <;> nlinarith
  · constructor <;> dsimp <;> ring
  · refine ⟨(1+z)/2, by linarith, by linarith, ?_, ?_⟩ <;> dsimp <;> nlinarith
  · constructor <;> dsimp <;> ring

end PA
