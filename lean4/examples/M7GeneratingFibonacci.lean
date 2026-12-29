import Mathlib
import Recursolver.LinearUniqueness

namespace RecurSolverRequest

def gfSeed : ℚ × ℚ :=
  let s0 : ℚ := ((0 : ℚ) - ((0 : ℚ))) / (1 : ℚ)
  let s1 : ℚ := ((1 : ℚ) - ((-1 : ℚ) * s0)) / (1 : ℚ)
  (s0, s1)

def gfAdvance (v : ℚ × ℚ) : ℚ × ℚ :=
  ((v).2, (1 : ℚ) * (v).1 + (1 : ℚ) * (v).2)

def gfState : Nat → ℚ × ℚ
  | 0 => gfSeed
  | n+1 => gfAdvance (gfState n)

def candidate (t : Nat) : ℚ := (gfState t).1

def forcing (t : Nat) : ℚ := (0 : ℚ)

theorem gf_shift_0 (n : Nat) : candidate n = (gfState n).1 := rfl
theorem gf_shift_1 (n : Nat) : candidate (n + 1) = (gfState n).2 := rfl

theorem gf_recurrence (n : Nat) : candidate (n + 2) = (1 : ℚ) * candidate n + (1 : ℚ) * candidate (n + 1) := by
  rfl

theorem gf_boundary_0 : (1 : ℚ) * candidate 0 = (0 : ℚ) := by
  norm_num [candidate, gfState, gfSeed, gfAdvance]

theorem gf_boundary_1 : (1 : ℚ) * candidate 1 + (-1 : ℚ) * candidate 0 = (1 : ℚ) := by
  norm_num [candidate, gfState, gfSeed, gfAdvance]

theorem gf_zero_tail (n : Nat) : (1 : ℚ) * candidate (n + 2) + (-1 : ℚ) * candidate (n + 1) + (-1 : ℚ) * candidate n = 0 := by
  linear_combination (1 : ℚ) * gf_recurrence n

theorem forcing_recurrence (n : Nat) : forcing (n + 2) = (1 : ℚ) * forcing n + (1 : ℚ) * forcing (n + 1) := by
  simp only [forcing, Nat.cast_add, pow_add] <;> norm_num <;> ring

def residual (n : Nat) : ℚ := candidate (n + 2) - ((1 : ℚ) * candidate (n + 1) + (1 : ℚ) * candidate n + forcing (n + 2))

theorem residual_recurrence (n : Nat) : residual (n + 2) = (1 : ℚ) * residual n + (1 : ℚ) * residual (n + 1) := by
  have hc0 := gf_recurrence n
  have hc1 := gf_recurrence (n + 1)
  have hc2 := gf_recurrence (n + 2)
  have hf := forcing_recurrence (n + 2)
  simp only [residual, Nat.add_assoc] at *
  norm_num at * <;>
    linear_combination hc2 - (1 : ℚ) * hc1 - (1 : ℚ) * hc0 - hf

theorem residual_initial_0 : residual 0 = 0 := by
  norm_num [residual, candidate, gfState, gfSeed, gfAdvance, forcing]

theorem residual_initial_1 : residual 1 = 0 := by
  norm_num [residual, candidate, gfState, gfSeed, gfAdvance, forcing]

theorem residual_zero : ∀ n : Nat, residual n = (fun _ : Nat => (0 : ℚ)) n := by
  apply RecurSolver.window_unique (k := 2) (a := residual) (b := fun _ => (0 : ℚ)) (by omega)
  · intro j hj
    interval_cases j <;> first | exact residual_initial_0 | exact residual_initial_1
  · intro n h
    change residual (n + 2) = 0
    rw [residual_recurrence n]
    have hz0 : residual n = 0 := by
      simpa only [Nat.add_zero] using h 0 (by omega)
    have hz1 : residual (n + 1) = 0 := by
      simpa only [Nat.add_zero] using h 1 (by omega)
    norm_num [hz0, hz1]

def Sat (a : Nat → ℚ) : Prop := ∀ n : Nat, a (n + 2) = (1 : ℚ) * a (n + 1) + (1 : ℚ) * a n + forcing (n + 2)

theorem candidate_step : Sat candidate := by
  intro n
  have h := residual_zero n
  change residual n = 0 at h
  unfold residual at h
  exact sub_eq_zero.mp h

theorem candidate_initial_0 : candidate 0 = (0 : ℚ) := by
  norm_num [candidate, gfState, gfSeed, gfAdvance]

theorem candidate_initial_1 : candidate 1 = (1 : ℚ) := by
  norm_num [candidate, gfState, gfSeed, gfAdvance]

theorem closed_form (a : Nat → ℚ) (ha : Sat a)
    (b0 : a 0 = (0 : ℚ))
    (b1 : a 1 = (1 : ℚ))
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

end RecurSolverRequest
