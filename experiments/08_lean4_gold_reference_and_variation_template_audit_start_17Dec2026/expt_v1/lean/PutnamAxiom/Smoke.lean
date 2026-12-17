import Mathlib.Tactic

namespace PutnamAxiom.Smoke

def smoke_gold : ℤ := 4

def SmokeSpec (ans : ℤ) : Prop := ans = 2 + 2

theorem smoke_witness : ∃ ans : ℤ, SmokeSpec ans := ⟨4, by unfold SmokeSpec; norm_num⟩

theorem smoke_solves : SmokeSpec smoke_gold := by
  unfold SmokeSpec smoke_gold
  norm_num

theorem smoke_unique (y : ℤ) : SmokeSpec y ↔ y = smoke_gold := by
  unfold SmokeSpec smoke_gold
  omega

theorem smoke_neg_control : ¬ SmokeSpec 5 := by
  unfold SmokeSpec
  norm_num

end PutnamAxiom.Smoke
