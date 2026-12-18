import Mathlib

open Finset

namespace PA

-- @@core
/-- Points of the plane. -/
abbrev Pt := EuclideanSpace ℝ (Fin 2)

/-- The greatest distance between two points of `S` is `d`. -/
def MaxDist (S : Finset Pt) (d : ℝ) : Prop :=
  (∀ p ∈ S, ∀ q ∈ S, dist p q ≤ d) ∧ ∃ p ∈ S, ∃ q ∈ S, dist p q = d

/-- Number of ordered pairs of points of `S` at distance `d` (twice the number of unordered pairs, as `d > 0`). -/
noncomputable def orderedCount (S : Finset Pt) (d : ℝ) : ℕ :=
  ((S ×ˢ S).filter (fun x => dist x.1 x.2 = d)).card

/-- Domain: `n ≥ 3` points (as stated in the original and released texts), `d` a positive integer (generator: 1..100). -/
def Dom (n d : ℕ) : Prop := 3 ≤ n ∧ 1 ≤ d

noncomputable abbrev answer (n d : ℕ) : ℕ := n

theorem statement (n d : ℕ) (h : Dom n d) :
    IsGreatest
      {m : ℕ | ∃ S : Finset Pt, S.card = n ∧ MaxDist S (d : ℝ) ∧ 2 * m = orderedCount S (d : ℝ)}
      (answer n d) := by sorry

-- @@inst_R1
example (h : ℕ) (hh : 3 ≤ h) := statement h 87 ⟨hh, by norm_num⟩
-- @@key_R1
example (h : ℕ) : answer h 87 = h := rfl
-- @@inst_R2
example (z : ℕ) (hz : 3 ≤ z) := statement z 16 ⟨hz, by norm_num⟩
-- @@key_R2
example (z : ℕ) : answer z 16 = z := rfl
-- @@inst_R3
example (q : ℕ) (hq : 3 ≤ q) := statement q 75 ⟨hq, by norm_num⟩
-- @@key_R3
example (q : ℕ) : answer q 75 = q := rfl
-- @@inst_R4
example (b : ℕ) (hb : 3 ≤ b) := statement b 80 ⟨hb, by norm_num⟩
-- @@key_R4
example (b : ℕ) : answer b 80 = b := rfl
-- @@inst_R5
example (l : ℕ) (hl : 3 ≤ l) := statement l 85 ⟨hl, by norm_num⟩
-- @@key_R5
example (l : ℕ) : answer l 85 = l := rfl
-- @@inst_D1
-- GENERATOR DEFECT: the D-draw texts drop "≥ 3". The key n holds only for n ≥ 3 (at n = 2 the true maximum is 1),
-- so these instances are specialized on the template domain 3 ≤ n, and the defect is flagged in the JSON.
example (l : ℕ) (hl : 3 ≤ l) := statement l 65 ⟨hl, by norm_num⟩
-- @@key_D1
example (l : ℕ) : answer l 65 = l := rfl
-- @@inst_D2
example (c : ℕ) (hc : 3 ≤ c) := statement c 62 ⟨hc, by norm_num⟩
-- @@key_D2
example (c : ℕ) : answer c 62 = c := rfl
-- @@inst_D3
example (t : ℕ) (ht : 3 ≤ t) := statement t 27 ⟨ht, by norm_num⟩
-- @@key_D3
example (t : ℕ) : answer t 27 = t := rfl
-- @@inst_D4
example (k : ℕ) (hk : 3 ≤ k) := statement k 25 ⟨hk, by norm_num⟩
-- @@key_D4
example (k : ℕ) : answer k 25 = k := rfl
-- @@inst_D5
example (b : ℕ) (hb : 3 ≤ b) := statement b 72 ⟨hb, by norm_num⟩
-- @@key_D5
example (b : ℕ) : answer b 72 = b := rfl
-- @@inst_D6
example (o : ℕ) (ho : 3 ≤ o) := statement o 84 ⟨ho, by norm_num⟩
-- @@key_D6
example (o : ℕ) : answer o 84 = o := rfl
-- @@inst_D7
example (s : ℕ) (hs : 3 ≤ s) := statement s 1 ⟨hs, by norm_num⟩
-- @@key_D7
example (s : ℕ) : answer s 1 = s := rfl
-- @@inst_D8
example (t : ℕ) (ht : 3 ≤ t) := statement t 100 ⟨ht, by norm_num⟩
-- @@key_D8
example (t : ℕ) : answer t 100 = t := rfl

-- @@nonvac
theorem nonvacuity : ∃ n d : ℕ, Dom n d := ⟨3, 1, by norm_num [Dom]⟩

end PA
