import Mathlib

open scoped BigOperators
open Filter

namespace PA
-- @@core

-- Interior squares are numbered 0,...,N-1; both exterior neighbors are black.
abbrev State (N : ℕ) := Finset (Fin N)

def terminal {N : ℕ} (S : State N) : Prop :=
  ∀ i ∈ S, ∀ j ∈ S, i.val + 1 ≠ j.val

-- Choosing an already black neighbor leaves the state unchanged.
def moveLeft {N : ℕ} (S : State N) (i : Fin N) : State N :=
  S.filter (fun j => j.val + 1 ≠ i.val)

def moveRight {N : ℕ} (S : State N) (i : Fin N) : State N :=
  S.filter (fun j => j.val ≠ i.val + 1)

-- Each choice of a white square and a direction has equal probability.
noncomputable def transition {N : ℕ} (S T : State N) : ℝ :=
  (∑ i ∈ S, ((if moveLeft S i = T then (1 : ℝ) else 0) +
    (if moveRight S i = T then (1 : ℝ) else 0))) /
      (2 * (S.card : ℝ))

-- Probability of reaching S at time t without having stopped earlier.
-- Terminal mass is counted once and does not propagate.
noncomputable def arrivalMass (N : ℕ) : ℕ → State N → ℝ
  | 0, S => if S = Finset.univ then 1 else 0
  | t + 1, T => by
      classical
      exact ∑ S : State N,
        if terminal S then 0 else arrivalMass N t S * transition S T

-- Expected terminal white-square count, summed over stopping times.
noncomputable def w (N : ℕ) : ℝ := by
  classical
  exact ∑' t : ℕ, ∑ S : State N,
    if terminal S then (S.card : ℝ) * arrivalMass N t S else 0

noncomputable abbrev answer : ℝ := 1 / Real.exp 1

theorem statement :
    Tendsto (fun N : ℕ => w N / (N : ℝ)) atTop (nhds answer) := by
  sorry

-- @@nonvac
example : True := trivial

end PA
