import Recursolver.LinearUniqueness

open RecurSolver

-- Arbitrary sequences satisfying the same forced rational recurrence.
example (a b : Nat → ℚ)
    (ha : SatisfiesLinear 2 (fun j => if j = 0 then -2 else 3 / 2) (fun n => n) a)
    (hb : SatisfiesLinear 2 (fun j => if j = 0 then -2 else 3 / 2) (fun n => n) b)
    (h0 : a 0 = b 0) (h1 : a 1 = b 1) : ∀ n, a n = b n := by
  apply linear_unique (by omega) ha hb
  intro j hj
  interval_cases j <;> assumption

-- Also applies to recurrence relations not expressed by a linear sum.
example (a b : Nat → Nat) (h0 : a 0 = b 0)
    (ha : ∀ n, a (n + 1) = a n + 2)
    (hb : ∀ n, b (n + 1) = b n + 2) : ∀ n, a n = b n := by
  apply window_unique (k := 1) (by omega)
  · intro j hj
    have he : j = 0 := by omega
    simpa only [he] using h0
  · intro n h
    have he : a n = b n := by simpa only [Nat.add_zero] using h 0 (by omega)
    rw [ha n, hb n, he]

#print axioms RecurSolver.window_unique
#print axioms RecurSolver.linear_unique
