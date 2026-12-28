"""M7: prove the actual M4 exponential-polynomial formula over Q.

The recurrence and initial values come from the normalized request, never from
solver explanation steps. Only the candidate expression comes from the solver.
"""
from collections.abc import Sequence
from dataclasses import dataclass
from fractions import Fraction
from typing import Any

from ..classifier.classifier import Classification, RecurrenceType
from .lean_generator import ClosedForm, LeanNotSupported, generate_lean

MAX_ORDER = 6
MAX_POWER = 12
MAX_TERMS = 40
MAX_INDEX = 1000
MAX_BITS = 128


@dataclass(frozen=True)
class Term:
    coefficient: Fraction
    power: int
    base: Fraction


@dataclass(frozen=True)
class ProofProblem:
    coefficients: tuple[Fraction, ...]
    initial: tuple[Fraction, ...]
    start: int
    forcing: tuple[Term, ...]
    candidate: tuple[Term, ...]


def _q(value: Any) -> Fraction:
    # Never interpolate arbitrary user strings into Lean source.
    if isinstance(value, bool) or not isinstance(value, (str, int, Fraction)):
        raise ValueError('Expected exact rational')
    q = Fraction(value)
    if max(abs(q.numerator).bit_length(), q.denominator.bit_length()) > MAX_BITS:
        raise ValueError('Rational exceeds proof size limit')
    return q


def _term(coefficient: Any, power: Any, base: Any) -> Term:
    if isinstance(power, bool) or not isinstance(power, int) or not 0 <= power <= MAX_POWER:
        raise ValueError('Unsupported polynomial degree')
    return Term(_q(coefficient), power, _q(base))


def proof_problem(c: Classification, method: str, steps: Sequence[dict[str, Any]]) -> ProofProblem:
    """Build a certificate input; reject ambiguous or unsupported solver output."""
    if c.kind not in (RecurrenceType.LINEAR_HOMOGENEOUS, RecurrenceType.LINEAR_NON_HOMOGENEOUS) or method != c.kind.value:
        raise ValueError('Unsupported recurrence or mismatched method')
    k = len(c.coefficients)
    given = c.problem.initial_conditions
    if not 1 <= k <= MAX_ORDER or c.problem.order != k or not given:
        raise ValueError('Unsupported order')
    start = min(given)
    if not 0 <= start <= MAX_INDEX or len(given) != k:
        raise ValueError('Unsupported initial indices')
    if sorted(given) != list(range(start, start + len(given))) or c.valid_from != start + k:
        raise ValueError('Nonconsecutive or inconsistent initial conditions')
    final = [s['data'] for s in steps if s['kind'] == 'final_formula']
    if len(final) != 1 or 'symbolic_expression' in final[0] or 'symbolic_latex' in final[0]:
        raise ValueError('Expected one exact exponential-polynomial formula')
    if final[0].get("start", 0) != start or final[0].get("exceptions"):
        raise ValueError("Unsupported candidate domain or exceptional terms")
    expression = final[0]['expression']
    if not isinstance(expression, list) or len(expression) > MAX_TERMS:
        raise ValueError('Unsupported candidate size')
    candidate = tuple(_term(t['coefficient'], t['power'], t['base']) for t in expression)
    forcing = tuple(_term(str(a), j, str(r)) for r, p in sorted(c.forcing.items())
                    for j, a in enumerate(p.coeffs) if not a.is_zero())
    if len(forcing) > MAX_TERMS:
        raise ValueError('Unsupported forcing size')
    return ProofProblem(tuple(_q(str(v)) for v in c.coefficients),
                        tuple(_q(str(given[start+i])) for i in range(len(given))),
                        start, forcing, candidate)


def _lit(q: Fraction) -> str:
    return f'({q.numerator} : ℚ)' if q.denominator == 1 else f'(({q.numerator} : ℚ) / {q.denominator})'


def _expr(terms: tuple[Term, ...], index: str) -> str:
    return ' + '.join(f'({_lit(t.coefficient)} * (({index} : Nat) : ℚ)^{t.power} * {_lit(t.base)}^({index}))'
                      for t in terms) or '(0 : ℚ)'


def generate_request_lean(p: ProofProblem, *, use_shared_library: bool = False) -> str:
    """Generate a conditional, all-index equality theorem plus existence checks.

    f(t) represents the original a(start+t); no finite-sample claim is used.
    """
    k = len(p.coefficients)
    def at(j: int) -> str:
        return 'n' if j == 0 else f'(n + {j})'
    def rhs(f: str) -> str:
        return ' + '.join(f'{_lit(c)} * {f} {at(k-i)}' for i, c in enumerate(p.coefficients, 1)) + f' + forcing (n + {k})'
    lines = ['import Mathlib', *(['import Recursolver.LinearUniqueness'] if use_shared_library else []), '', 'namespace RecurSolverRequest', '',
             f'def candidate (t : Nat) : ℚ := {_expr(p.candidate, f"(t + {p.start})")}',
             f'def forcing (t : Nat) : ℚ := {_expr(p.forcing, f"(t + {p.start})")}', '',
             f'def Sat (a : Nat → ℚ) : Prop := ∀ n : Nat, a (n + {k}) = {rhs("a")}', '',
             'theorem candidate_step : Sat candidate := by',
             '  intro n', f'  change candidate (n + {k}) = {rhs("candidate")}',
             '  simp only [candidate, forcing, Nat.cast_add, pow_add] <;> norm_num <;> ring', '']
    for i, value in enumerate(p.initial):
        lines += [f'theorem candidate_initial_{i} : candidate {i} = {_lit(value)} := by',
                  '  norm_num [candidate]', '']
    lines += ['theorem closed_form (a : Nat → ℚ) (ha : Sat a)',
              *[f'    (b{i} : a {i} = {_lit(p.initial[i])})' for i in range(k)],
              '    : ∀ n : Nat, a n = candidate n := by']
    for i in range(k):
        lines += [f'  have e{i} : a {i} = candidate {i} := b{i}.trans candidate_initial_{i}.symm']
    if use_shared_library:
        lines += [f'  apply RecurSolver.window_unique (k := {k}) (a := a) (b := candidate) (by omega)',
                  '  · intro j hj', '    interval_cases j <;> assumption',
                  '  · intro n h']
        for i in range(k):
            if i == 0:
                lines += ['    have h0 : a n = candidate n := by',
                          '      simpa only [Nat.add_zero] using h 0 (by omega)']
            else:
                lines += [f'    have h{i} : a (n + {i}) = candidate (n + {i}) := h {i} (by omega)']
        lines += ['    rw [ha n, candidate_step n, ' + ', '.join(f'h{i}' for i in range(k)) + ']',
                  '', 'end RecurSolverRequest', '']
        return '\n'.join(lines)
    equalities = ' ∧ '.join(f'a {at(j)} = candidate {at(j)}' for j in range(k))
    base = 'e0' if k == 1 else '⟨' + ', '.join(f'e{i}' for i in range(k)) + '⟩'
    lines += [f'  have block : ∀ n : Nat, {equalities} := by', '    intro n',
              '    induction n with', f'    | zero => exact {base}', '    | succ n ih =>']
    if k > 1:
        lines += ['      obtain ⟨' + ', '.join(f'h{i}' for i in range(k)) + '⟩ := ih']
    else:
        lines += ['      have h0 := ih']
    lines += [f'      have hk : a (n + {k}) = candidate (n + {k}) := by',
              '        rw [ha n, candidate_step n, ' + ', '.join(f'h{i}' for i in range(k)) + ']',
              '      exact ' + ('hk' if k == 1 else '⟨' + ', '.join([*(f'h{i}' for i in range(1,k)), 'hk']) + '⟩'),
              '  intro n', '  exact ' + ('block n' if k == 1 else '(block n).1'), '', 'end RecurSolverRequest', '']
    return '\n'.join(lines)


def generate_core_lean(p: ProofProblem) -> str:
    """Legacy core-only path; bound to the same request, no independent solve."""
    if p.start or p.forcing or len(p.initial) != len(p.coefficients):
        raise LeanNotSupported('scope', 'Core-only Lean supports zero-start homogeneous cases with k initial values.')
    # The old generator assumes nonzero integer roots and unique (root, power).
    total: dict[tuple[int, int], Fraction] = {}
    for t in p.candidate:
        if t.base.denominator != 1 or not t.base or t.power >= MAX_ORDER:
            raise LeanNotSupported('scope', 'Core-only Lean requires nonzero integer bases and small powers.')
        key = (int(t.base), t.power)
        total[key] = total.get(key, Fraction(0)) + t.coefficient
    keys = sorted(total)
    form = ClosedForm(tuple(r for r,_ in keys), tuple(total[key] for key in keys), tuple(j for _,j in keys))
    return generate_lean(p.coefficients, p.initial, form)
