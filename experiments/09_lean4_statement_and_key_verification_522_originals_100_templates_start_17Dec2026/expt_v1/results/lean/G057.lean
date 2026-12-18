import Mathlib

namespace PA

-- @@core
def Dom : Prop := True

noncomputable abbrev answer : ℝ := 0

def deck (n : ℕ) : Finset ℕ :=
  Finset.Icc 1 (2 * n)

def deals (n : ℕ) : Finset (Finset ℕ) :=
  (deck n).powerset.filter (fun H => H.card = n)

def IsValidStrategy (s : Finset ℕ → List ℕ → ℕ) : Prop :=
  ∀ (hand : Finset ℕ) (hist : List ℕ),
    (hand.filter (fun c => c ∉ hist)).Nonempty →
      s hand hist ∈ hand.filter (fun c => c ∉ hist)

def Strategy : Type :=
  { s : Finset ℕ → List ℕ → ℕ // IsValidStrategy s }

def playAux (n : ℕ) (sA sB : Strategy) (handA handB : Finset ℕ) :
    ℕ → List ℕ → Bool → Bool
  | 0, _, _ => false
  | steps + 1, hist, aTurn =>
    let card := if aTurn = true then sA.val handA hist else sB.val handB hist
    let hist' := hist ++ [card]
    if (2 * n + 1) ∣ hist'.sum then
      aTurn
    else
      playAux n sA sB handA handB steps hist' (!aTurn)

def aWinsDeal (n : ℕ) (sA sB : Strategy) (handA : Finset ℕ) : Bool :=
  let handB := (deck n).filter (fun c => c ∉ handA)
  playAux n sA sB handA handB (2 * n) [] true

noncomputable def pureWinProbA (n : ℕ) (sA sB : Strategy) : ℝ :=
  (((deals n).filter (fun handA => aWinsDeal n sA sB handA = true)).card : ℝ) /
    ((deals n).card : ℝ)

structure MixedStrategy : Type where
  k : ℕ
  strat : Fin k → Strategy
  weight : Fin k → ℝ
  weight_nonneg : ∀ i, 0 ≤ weight i
  weight_sum : (∑ i, weight i) = 1

noncomputable def expectedWinProbA (n : ℕ) (μA μB : MixedStrategy) : ℝ :=
  ∑ i : Fin μA.k, ∑ j : Fin μB.k,
    μA.weight i * μB.weight j * pureWinProbA n (μA.strat i) (μB.strat j)

def IsOptimalWinProbA (n : ℕ) (p : ℝ) : Prop :=
  ∃ (μA μB : MixedStrategy),
    (∀ μB' : MixedStrategy, p ≤ expectedWinProbA n μA μB') ∧
    (∀ μA' : MixedStrategy, expectedWinProbA n μA' μB ≤ p)

theorem statement (h : Dom) (n : ℕ) (hn : 1 ≤ n) :
    ∀ p : ℝ, IsOptimalWinProbA n p ↔ p = answer := by
  sorry

-- @@nonvac
theorem nonvacuity : ∃ (n : ℕ), Dom ∧ 1 ≤ n :=
  ⟨1, trivial, Nat.le_refl 1⟩

end PA
