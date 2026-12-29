import Mathlib
open scoped BigOperators

namespace RecurSolver

/-- Two sequences with equal first k values and equal next values whenever
    the previous k values agree must agree at every index. -/
theorem window_unique {α : Type*} {k : Nat} {a b : Nat → α}
    (hk : 0 < k)
    (initial : ∀ j : Nat, j < k → a j = b j)
    (step : ∀ n : Nat, (∀ j : Nat, j < k → a (n + j) = b (n + j)) →
      a (n + k) = b (n + k)) : ∀ n : Nat, a n = b n := by
  have block : ∀ n : Nat, ∀ j : Nat, j < k → a (n + j) = b (n + j) := by
    intro n
    induction n with
    | zero =>
      intro j hj
      simpa only [Nat.zero_add] using initial j hj
    | succ n ih =>
      intro j hj
      change a (n + 1 + j) = b (n + 1 + j)
      by_cases hnext : j + 1 < k
      · have he : n + 1 + j = n + (j + 1) := by omega
        rw [he]
        exact ih (j + 1) hnext
      · have he : n + 1 + j = n + k := by omega
        rw [he]
        exact step n ih
  intro n
  simpa only [Nat.add_zero] using block n 0 hk

/-- A k-th order rational recurrence with a common forcing function.
    Coefficients are in chronological order: c j multiplies a (n+j).
    For the backend's lag-order coefficients, c j is c_(k-j). -/
def SatisfiesLinear (k : Nat) (c : Nat → ℚ) (g : Nat → ℚ)
    (a : Nat → ℚ) : Prop :=
  ∀ n : Nat, a (n + k) = (∑ j ∈ Finset.range k, c j * a (n + j)) + g (n + k)

/-- Uniqueness for arbitrary positive order, rational coefficients and forcing. -/
theorem linear_unique {k : Nat} {c g a b : Nat → ℚ}
    (hk : 0 < k) (ha : SatisfiesLinear k c g a)
    (hb : SatisfiesLinear k c g b)
    (initial : ∀ j : Nat, j < k → a j = b j) : ∀ n : Nat, a n = b n := by
  apply window_unique hk initial
  intro n h
  have hsum : (∑ j ∈ Finset.range k, c j * a (n + j)) =
      (∑ j ∈ Finset.range k, c j * b (n + j)) := by
    apply Finset.sum_congr rfl
    intro j hj
    rw [h j (Finset.mem_range.mp hj)]
  rw [ha n, hb n, hsum]

end RecurSolver
