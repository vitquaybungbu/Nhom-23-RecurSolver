"""M7.4: coefficient-wise certificate of the returned rational generating function.

All arithmetic is exact. The request determines the recurrence and initial data;
only the numerator and denominator come from the solver result.
"""
from dataclasses import dataclass
from fractions import Fraction
from typing import Any

from ..classifier.classifier import Classification
from .algebraic_proof import _component, _tuple
from .request_proof import ProofProblem, _expr, _lit, _q, proof_problem, generate_request_lean

MAX_GF_STATE = 10


@dataclass(frozen=True)
class GeneratingProof:
    problem: ProofProblem
    numerator: tuple[Fraction, ...]
    denominator: tuple[Fraction, ...]

    @property
    def order(self) -> int:
        # Padding handles improper fractions and constant denominators.
        return max(1, len(self.numerator), len(self.denominator) - 1)

    @property
    def feedback(self) -> tuple[Fraction, ...]:
        d = self.denominator
        return tuple(-d[self.order-i]/d[0] if self.order-i < len(d) else Fraction(0)
                     for i in range(self.order))


def generating_problem(c: Classification, data: Any) -> GeneratingProof:
    if not isinstance(data, dict) or data.get('representation') != 'rational_generating_function':
        raise ValueError('Expected rational generating-function metadata')
    p = proof_problem(c, c.kind.value, [{'kind': 'final_formula', 'data': {'expression': []}}])
    if type(data.get('start')) is not int or data['start'] != p.start:
        raise ValueError('Candidate start does not match request')
    raw_n, raw_d = data['numerator'], data['denominator']
    if not isinstance(raw_n, list) or not 0 <= len(raw_n) <= MAX_GF_STATE:
        raise ValueError('Unsupported numerator size')
    if not isinstance(raw_d, list) or not 1 <= len(raw_d) <= MAX_GF_STATE+1:
        raise ValueError('Unsupported denominator size')
    n, d = tuple(_q(v) for v in raw_n), tuple(_q(v) for v in raw_d)
    if not d[0] or (len(d) > 1 and not d[-1]):
        raise ValueError('Denominator must have nonzero constant and leading coefficients')
    if any(not t.base for t in p.forcing):
        raise ValueError('Zero forcing base unsupported')
    cert = GeneratingProof(p, n, d)
    # Bound the derived coefficients as well as the serialized input.
    for b in cert.feedback:
        _q(b)
    return cert


def coefficients(cert: GeneratingProof, count: int) -> tuple[Fraction, ...]:
    """Independent direct coefficient expansion; not used as a Lean oracle."""
    if type(count) is not int or count < 0:
        raise ValueError('Expected nonnegative coefficient count')
    n, d = cert.numerator, cert.denominator
    values: list[Fraction] = []
    for i in range(count):
        rhs = n[i] if i < len(n) else Fraction(0)
        values.append((rhs-sum((d[j]*values[i-j] for j in range(1,min(i+1,len(d)))), Fraction(0)))/d[0])
    return tuple(values)


def _at(j: int) -> str:
    return 'n' if j == 0 else f'(n + {j})'


def _linear(weights, values) -> str:
    return ' + '.join(f'{_lit(q)} * {v}' for q,v in zip(weights, values) if q) or '(0 : ℚ)'


def generate_generating_lean(cert: GeneratingProof) -> str:
    """Generate a certificate for every coefficient, not just finite samples.

    Uses the M7.2 shared library. The denominator must also annihilate the
    forcing sequence (true of the unreduced fractions produced by M4.6).
    Lean checks this symbolically, without trusting a Python factorization.
    """
    p, num, den = cert.problem, cert.numerator, cert.denominator
    m, k = cert.order, len(cert.problem.coefficients)
    feedback = cert.feedback
    typ = ' × '.join(['ℚ']*m)
    lines = ['import Mathlib', 'import Recursolver.LinearUniqueness', '',
             'namespace RecurSolverRequest', '', f'def gfSeed : {typ} :=']
    for i in range(m):
        rhs = _lit(num[i] if i < len(num) else Fraction(0))
        correction = _linear(den[1:min(i+1,len(den))], [f's{i-j}' for j in range(1,min(i+1,len(den)))])
        lines += [f'  let s{i} : ℚ := ({rhs} - ({correction})) / {_lit(den[0])}']
    lines += ['  '+_tuple([f's{i}' for i in range(m)]), '', f'def gfAdvance (v : {typ}) : {typ} :=',
              '  '+_tuple([*[_component('v',i,m) for i in range(1,m)],
                             _linear(feedback, [_component('v',i,m) for i in range(m)])]), '',
              f'def gfState : Nat → {typ}', '  | 0 => gfSeed', '  | n+1 => gfAdvance (gfState n)', '',
              f'def candidate (t : Nat) : ℚ := {_component("gfState t",0,m)}', '',
              f'def forcing (t : Nat) : ℚ := {_expr(p.forcing, f"(t + {p.start})")}', '']
    for j in range(m):
        lines += [f'theorem gf_shift_{j} (n : Nat) : candidate {_at(j)} = {_component("gfState n",j,m)} := rfl']
    # The last shift is definitionally the feedback dot product of the state.
    lines += ['', f'theorem gf_recurrence (n : Nat) : candidate (n + {m}) = '+_linear(feedback,[f'candidate {_at(i)}' for i in range(m)])+' := by',
              '  rfl', '']
    # These equations are precisely the coefficients of D*A=N, split into the
    # finite numerator boundary and the infinite zero tail.
    for i in range(m):
        lhs = _linear(den[:min(i+1,len(den))],[f'candidate {i-j}' for j in range(min(i+1,len(den)))])
        lines += [f'theorem gf_boundary_{i} : {lhs} = {_lit(num[i] if i < len(num) else Fraction(0))} := by',
                  '  norm_num [candidate, gfState, gfSeed, gfAdvance]', '']
    lhs = _linear(den,[f'candidate {_at(m-j)}' for j in range(len(den))])
    lines += [f'theorem gf_zero_tail (n : Nat) : {lhs} = 0 := by',
              f'  linear_combination {_lit(den[0])} * gf_recurrence n', '',
              f'theorem forcing_recurrence (n : Nat) : forcing (n + {m}) = '+_linear(feedback,[f'forcing {_at(i)}' for i in range(m)])+' := by',
              '  simp only [forcing, Nat.cast_add, pow_add] <;> norm_num <;> ring', '']
    def rhs(name):
        return " + ".join(f"{_lit(c)} * {name} {_at(k-i)}" for i,c in enumerate(p.coefficients,1)) + f" + forcing (n + {k})"
    lines += [f'def residual (n : Nat) : ℚ := candidate (n + {k}) - ({rhs("candidate")})', '',
              f'theorem residual_recurrence (n : Nat) : residual (n + {m}) = '+_linear(feedback,[f'residual {_at(i)}' for i in range(m)])+' := by']
    for j in range(k+1):
        lines += [f'  have hc{j} := gf_recurrence {_at(j)}']
    lines += [f'  have hf := forcing_recurrence (n + {k})',
              '  simp only [residual, Nat.add_assoc] at *',
              '  norm_num at * <;>',
              '    linear_combination '+f'hc{k}'+''.join(f' - {_lit(c)} * hc{k-i}' for i,c in enumerate(p.coefficients,1) if c)+' - hf', '']
    for j in range(m):
        lines += [f'theorem residual_initial_{j} : residual {j} = 0 := by',
                  '  norm_num [residual, candidate, gfState, gfSeed, gfAdvance, forcing]', '']
    lines += ['theorem residual_zero : ∀ n : Nat, residual n = (fun _ : Nat => (0 : ℚ)) n := by',
              f'  apply RecurSolver.window_unique (k := {m}) (a := residual) (b := fun _ => (0 : ℚ)) (by omega)',
              '  · intro j hj', '    interval_cases j <;> first | '+ ' | '.join(f'exact residual_initial_{j}' for j in range(m)),
              '  · intro n h', f'    change residual (n + {m}) = 0',
              ('    rw [residual_recurrence n]' if any(feedback) else '    exact residual_recurrence n')]
    for j,b in enumerate(feedback):
        if b:
            lines += [f'    have hz{j} : residual {_at(j)} = 0 := by',
                      f'      simpa only [Nat.add_zero] using h {j} (by omega)']
    nz = [f'hz{j}' for j,b in enumerate(feedback) if b]
    if nz:
        lines += ['    norm_num ['+', '.join(nz)+']']
    lines += ['',
              f'def Sat (a : Nat → ℚ) : Prop := ∀ n : Nat, a (n + {k}) = {rhs("a")}', '',
              'theorem candidate_step : Sat candidate := by', '  intro n',
              '  have h := residual_zero n', '  change residual n = 0 at h', '  unfold residual at h',
              '  exact sub_eq_zero.mp h', '']
    for i,value in enumerate(p.initial):
        lines += [f'theorem candidate_initial_{i} : candidate {i} = {_lit(value)} := by',
                  '  norm_num [candidate, gfState, gfSeed, gfAdvance]', '']
    # Same uniqueness proof as M7.2, with the same request-based recurrence.
    _, marker, suffix = generate_request_lean(p,use_shared_library=True).partition('theorem closed_form')
    if not marker:
        raise RuntimeError('M7.2 uniqueness template missing')
    return '\n'.join(lines)+'\n'+marker+suffix
