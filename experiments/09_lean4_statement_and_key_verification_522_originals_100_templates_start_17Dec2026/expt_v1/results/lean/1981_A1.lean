import Mathlib

open Filter Topology

namespace PA

-- @@core
def powerProduct (n : ℕ) : ℕ :=
  ∏ i ∈ Finset.Icc 1 n, i ^ i

noncomputable def E (n : ℕ) : ℕ :=
  sSup {k : ℕ | 5 ^ k ∣ powerProduct n}

noncomputable abbrev answer : ℝ := (1 : ℝ) / 8

theorem statement :
    Tendsto (fun n : ℕ => (E n : ℝ) / (n : ℝ) ^ 2)
      atTop (𝓝 answer) := by
  sorry

-- @@nonvac
example : True := trivial

end PA
