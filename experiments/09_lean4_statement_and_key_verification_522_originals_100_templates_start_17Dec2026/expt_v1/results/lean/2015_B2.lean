import Mathlib

namespace PA

-- @@core
noncomputable def leastRemaining (crossed : Finset ℕ) : ℕ :=
  sInf {k : ℕ | 0 < k ∧ k ∉ crossed}

noncomputable def first (crossed : Finset ℕ) : ℕ :=
  leastRemaining crossed

noncomputable def second (crossed : Finset ℕ) : ℕ :=
  leastRemaining (insert (first crossed) crossed)

noncomputable def third (crossed : Finset ℕ) : ℕ :=
  leastRemaining (insert (second crossed) (insert (first crossed) crossed))

noncomputable def stepSum (crossed : Finset ℕ) : ℕ :=
  first crossed + second crossed + third crossed

noncomputable def crossed : ℕ → Finset ℕ
  | 0 => ∅
  | n + 1 =>
      let C := crossed n
      insert (stepSum C) (insert (third C) (insert (second C) (insert (first C) C)))

noncomputable def sumAt (n : ℕ) : ℕ := stepSum (crossed n)

noncomputable abbrev answer : ℕ := 12015

theorem statement :
    IsLeast {s : ℕ | (∃ n : ℕ, sumAt n = s) ∧ s % 10000 = 2015} answer := by
  sorry

-- @@nonvac
example : True := trivial

end PA
