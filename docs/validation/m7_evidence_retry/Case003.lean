import Mathlib
import Recursolver.LinearUniqueness

namespace Case003

def candidate (t : Nat) : ℚ := ((-2 : ℚ) * (((t + 0) : Nat) : ℚ)^0 * (-4 : ℚ)^((t + 0)))
def forcing (t : Nat) : ℚ := (0 : ℚ)

def Sat (a : Nat → ℚ) : Prop := ∀ n : Nat, a (n + 1) = (-4 : ℚ) * a n + forcing (n + 1)

theorem candidate_step : Sat candidate := by
  intro n
  change candidate (n + 1) = (-4 : ℚ) * candidate n + forcing (n + 1)
  simp only [candidate, forcing, Nat.cast_add, pow_add] <;> norm_num <;> ring

theorem candidate_initial_0 : candidate 0 = (-2 : ℚ) := by
  norm_num [candidate]

theorem closed_form (a : Nat → ℚ) (ha : Sat a)
    (b0 : a 0 = (-2 : ℚ))
    : ∀ n : Nat, a n = candidate n := by
  have e0 : a 0 = candidate 0 := b0.trans candidate_initial_0.symm
  apply RecurSolver.window_unique (k := 1) (a := a) (b := candidate) (by omega)
  · intro j hj
    interval_cases j <;> assumption
  · intro n h
    have h0 : a n = candidate n := by
      simpa only [Nat.add_zero] using h 0 (by omega)
    rw [ha n, candidate_step n, h0]

end Case003
