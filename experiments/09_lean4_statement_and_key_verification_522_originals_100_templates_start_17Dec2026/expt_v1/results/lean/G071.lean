import Mathlib

namespace PA

-- @@core
abbrev GLMat (n p : ℕ) : Type :=
  Units (Matrix (Fin n) (Fin n) (ZMod p))

def LegalMove (n p : ℕ) (hist : List (GLMat n p)) (g : GLMat n p) : Prop :=
  g ∉ hist ∧ ∀ h, h ∈ hist → g * h = h * g

inductive WinsToMove (n p : ℕ) : List (GLMat n p) → Prop
  | step (hist : List (GLMat n p)) (g : GLMat n p) :
      LegalMove n p hist g →
      (∀ h : GLMat n p, LegalMove n p (g :: hist) h → WinsToMove n p (h :: g :: hist)) →
      WinsToMove n p hist

def FirstPlayerWins (n p : ℕ) : Prop :=
  WinsToMove n p []

def SecondPlayerWins (n p : ℕ) : Prop :=
  ∀ g : GLMat n p, LegalMove n p [] g → WinsToMove n p [g]

inductive Player : Type
  | patniss
  | keeta
  deriving DecidableEq

def firstPlayer (Patniss_bool : ℤ) : Player :=
  if Patniss_bool = 1 then Player.keeta else Player.patniss

def secondPlayer (Patniss_bool : ℤ) : Player :=
  if Patniss_bool = 1 then Player.patniss else Player.keeta

def PlayerWins (n p : ℕ) (first who : Player) : Prop :=
  if who = first then FirstPlayerWins n p else SecondPlayerWins n p

abbrev Dom (Patniss_bool : ℤ) : Prop :=
  Patniss_bool = 0 ∨ Patniss_bool = 1

noncomputable abbrev answer (Patniss_bool : ℤ) : ℕ :=
  6

theorem statement (Patniss_bool : ℤ) (h : Dom Patniss_bool) :
    ∀ n : ℕ, 0 < n →
      ∃ p₁ p₂ : ℕ,
        IsLeast {p : ℕ | Nat.Prime p ∧
          PlayerWins n p (firstPlayer Patniss_bool) (firstPlayer Patniss_bool)} p₁ ∧
        IsLeast {p : ℕ | Nat.Prime p ∧
          PlayerWins n p (firstPlayer Patniss_bool) (secondPlayer Patniss_bool)} p₂ ∧
        p₁ * p₂ = answer Patniss_bool := by
  sorry

-- @@inst_R1
example := statement 1 (by decide)

-- @@key_R1
example : answer 1 = 6 := by norm_num

-- @@inst_R4
example := statement 1 (by decide)

-- @@key_R4
example : answer 1 = 6 := by norm_num

-- @@inst_D1
example := statement 1 (by decide)

-- @@key_D1
example : answer 1 = 6 := by norm_num

-- @@inst_D2
example := statement 1 (by decide)

-- @@key_D2
example : answer 1 = 6 := by norm_num

-- @@inst_D3
example := statement 1 (by decide)

-- @@key_D3
example : answer 1 = 6 := by norm_num

-- @@inst_D4
example := statement 1 (by decide)

-- @@key_D4
example : answer 1 = 6 := by norm_num

-- @@inst_D5
example := statement 1 (by decide)

-- @@key_D5
example : answer 1 = 6 := by norm_num

-- @@inst_D6
example := statement 1 (by decide)

-- @@key_D6
example : answer 1 = 6 := by norm_num

-- @@inst_D7
example := statement 0 (by decide)

-- @@key_D7
example : answer 0 = 6 := by norm_num

-- @@inst_D8
example := statement 1 (by decide)

-- @@key_D8
example : answer 1 = 6 := by norm_num

-- @@nonvac
theorem nonvacuity : ∃ Patniss_bool : ℤ, Dom Patniss_bool :=
  ⟨0, Or.inl rfl⟩

end PA
