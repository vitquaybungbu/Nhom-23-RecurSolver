import Mathlib
import Recursolver.LinearUniqueness

namespace Case022

def candidate (t : Nat) : ℚ := (((-18 : ℚ) / 7) * (((t + 0) : Nat) : ℚ)^0 * (5 : ℚ)^((t + 0))) + (((-17 : ℚ) / 7) * (((t + 0) : Nat) : ℚ)^0 * (-2 : ℚ)^((t + 0)))
def forcing (t : Nat) : ℚ := (0 : ℚ)

def Sat (a : Nat → ℚ) : Prop := ∀ n : Nat, a (n + 2) = (3 : ℚ) * a (n + 1) + (10 : ℚ) * a n + forcing (n + 2)

theorem candidate_step : Sat candidate := by
  intro n
  change candidate (n + 2) = (3 : ℚ) * candidate (n + 1) + (10 : ℚ) * candidate n + forcing (n + 2)
  simp only [candidate, forcing, Nat.cast_add, pow_add] <;> norm_num <;> ring

theorem candidate_initial_0 : candidate 0 = (-5 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_1 : candidate 1 = (-8 : ℚ) := by
  norm_num [candidate]

theorem closed_form (a : Nat → ℚ) (ha : Sat a)
    (b0 : a 0 = (-5 : ℚ))
    (b1 : a 1 = (-8 : ℚ))
    : ∀ n : Nat, a n = candidate n := by
  have e0 : a 0 = candidate 0 := b0.trans candidate_initial_0.symm
  have e1 : a 1 = candidate 1 := b1.trans candidate_initial_1.symm
  apply RecurSolver.window_unique (k := 2) (a := a) (b := candidate) (by omega)
  · intro j hj
    interval_cases j <;> assumption
  · intro n h
    have h0 : a n = candidate n := by
      simpa only [Nat.add_zero] using h 0 (by omega)
    have h1 : a (n + 1) = candidate (n + 1) := h 1 (by omega)
    rw [ha n, candidate_step n, h0, h1]

end Case022
