"""M7.3: certify the exact rational power-sum interpretation of M4 root sums.

The factor, weights and particular terms come from the returned solution.
The recurrence and initial data come from the independent normalized request.
No numerical root approximation or second solve is used.
"""
from dataclasses import dataclass
from fractions import Fraction
from typing import Any

from ..classifier.classifier import Classification
from ..algebra.polynomial import Polynomial
from ..algebra.polynomial_gcd import poly_gcd
from ..algebra.rational import Rational
from .request_proof import (MAX_ORDER, MAX_POWER, MAX_TERMS, ProofProblem, Term, _expr,
                            _lit, _q, _term, proof_problem, generate_request_lean)


@dataclass(frozen=True)
class RootGroup:
    factor: tuple[Fraction, ...]  # ascending, monic
    weights: tuple[tuple[Fraction, ...], ...]


@dataclass(frozen=True)
class AlgebraicProof:
    problem: ProofProblem
    groups: tuple[RootGroup, ...]


def algebraic_problem(c: Classification, data: Any) -> AlgebraicProof:
    """Validate bounded, structured metadata; never parse display strings."""
    if not isinstance(data, dict) or data.get('representation') != 'algebraic_root_sum':
        raise ValueError('Expected algebraic root-sum metadata')
    p = proof_problem(c, c.kind.value, [{'kind': 'final_formula', 'data': {'expression': []}}])
    if type(data.get('start')) is not int or data['start'] != p.start:
        raise ValueError('Candidate start does not match request')
    groups = []
    size = 0
    raw_groups = data['groups']
    if not isinstance(raw_groups, list) or not 1 <= len(raw_groups) <= MAX_ORDER:
        raise ValueError('Invalid group count')
    for group in raw_groups:
        f = group['factor']
        weights = group['weights']
        m = group['multiplicity']
        if not isinstance(f, list) or not 2 <= len(f) <= MAX_ORDER + 1:
            raise ValueError('Invalid factor degree')
        d = len(f) - 1
        if type(m) is not int or not 1 <= m <= MAX_ORDER or not isinstance(weights, list) or len(weights) != m:
            raise ValueError('Invalid multiplicity')
        size += d*m
        if size > len(p.coefficients):
            raise ValueError('Candidate dimension exceeds recurrence order')
        factor = tuple(_q(v) for v in f)
        if factor[-1] != 1 or not factor[0]:
            raise ValueError('Expected monic factor with nonzero constant')
        if any(not isinstance(w, list) or len(w) > d for w in weights):
            raise ValueError('Invalid weight polynomial')
        groups.append(RootGroup(factor, tuple(tuple(_q(v) for v in w) for w in weights)))
    if size != len(p.coefficients):
        raise ValueError('Candidate dimension does not match recurrence order')
    # Independently validate the factorization contract before interpreting root sums.
    product = Polynomial([1])
    seen = []
    for g in groups:
        f = Polynomial(Rational(q.numerator, q.denominator) for q in g.factor)
        if poly_gcd(f, f.derivative()).degree != 0 or any(poly_gcd(f, other).degree != 0 for other in seen):
            raise ValueError('Factors must be square-free and pairwise coprime')
        seen.append(f)
        product *= f ** len(g.weights)
    if product != c.characteristic_polynomial():
        raise ValueError('Factors do not reconstruct the characteristic polynomial')
    particular = []
    raw_particular = data['particular']
    if not isinstance(raw_particular, list) or len(raw_particular) > MAX_TERMS:
        raise ValueError('Invalid particular terms')
    for item in raw_particular:
        poly = item['polynomial']
        if not isinstance(poly, list) or len(poly) > MAX_POWER + 1:
            raise ValueError('Invalid particular polynomial')
        particular.extend(_term(v, j, item['base']) for j,v in enumerate(poly))
    if len(particular) > MAX_TERMS:
        raise ValueError('Too many particular terms')
    # Avoid 0^n case splits in symbolic proofs. M4 has nonzero forcing bases.
    if any(not term.base for term in (*particular, *p.forcing)):
        raise ValueError('Zero exponential base not supported')
    return AlgebraicProof(ProofProblem(p.coefficients, p.initial, p.start, p.forcing, tuple(particular)), tuple(groups))


def power_sum_seed(f: tuple[Fraction, ...]) -> tuple[Fraction, ...]:
    """Newton-Girard p_0,...,p_(d-1), for independent Python tests."""
    d = len(f) - 1
    values = [Fraction(d)]
    for j in range(1, d):
        values.append(-j*f[d-j] - sum((f[d-i]*values[j-i] for i in range(1,j)), Fraction(0)))
    return tuple(values)


def _tuple(items: list[str]) -> str:
    return items[0] if len(items) == 1 else '(' + ', '.join(items) + ')'


def _component(value: str, i: int, d: int) -> str:
    if d == 1:
        return f'({value})'
    return f'({value})' + '.2'*i + ('.1' if i < d-1 else '')


def generate_algebraic_lean(cert: AlgebraicProof, *, use_shared_library: bool = False) -> str:
    """Generate a proof over Q; all-index identity via a finite recurrence state.

    The Lean seed is expressed with Newton-Girard arithmetic, rather than
    importing unchecked numerical values calculated by Python.
    """
    p = cert.problem
    k = len(p.coefficients)
    lines = ['import Mathlib', *(['import Recursolver.LinearUniqueness'] if use_shared_library else []),
             '', 'namespace RecurSolverRequest', '']
    components = []
    simp_defs = []
    shifts = []
    for idx, group in enumerate(cert.groups):
        f = group.factor
        d = len(f)-1
        typ = ' × '.join(['ℚ']*d)
        seed, advance, state = f'seed{idx}', f'advance{idx}', f'powerSums{idx}'
        lines += [f'def {seed} : {typ} :=', f'  let s0 : ℚ := {d}']
        for j in range(1,d):
            terms = [f'{_lit(-j*f[d-j])}'] + [f'{_lit(-f[d-i])} * s{j-i}' for i in range(1,j)]
            lines += [f'  let s{j} : ℚ := ' + ' + '.join(terms)]
        lines += ['  ' + _tuple([f's{i}' for i in range(d)]), '']
        new = ' + '.join(f'{_lit(-f[i])} * {_component("v",i,d)}' for i in range(d))
        lines += [f'def {advance} (v : {typ}) : {typ} :=',
                  '  ' + _tuple([*[_component('v',i,d) for i in range(1,d)],new]), '',
                  f'def {state} : Nat → {typ}', f'  | 0 => {seed}',
                  f'  | n+1 => {advance} ({state} n)', '']
        simp_defs.extend([seed, advance, state])
        for j in range(k,0,-1):
            name = f'{state}_shift_{j}'
            expr = f'{state} n'
            for _ in range(j):
                expr = f'{advance} ({expr})'
            lines += [f'theorem {name} (n : Nat) : {state} (n + {j}) = {expr} := rfl', '']
            shifts.append(name)
        for j, weight in enumerate(group.weights):
            for i,q in enumerate(weight):
                if q:
                    components.append(f'({_lit(q)} * (t : ℚ)^{j} * {_component(state+" t",i,d)})')
    components.append(_expr(p.candidate, f'(t + {p.start})'))
    def at(j):
        return 'n' if j == 0 else f'(n + {j})'
    def rhs(name):
        return ' + '.join(f'{_lit(c)} * {name} {at(k-i)}' for i,c in enumerate(p.coefficients,1)) + f' + forcing (n + {k})'
    lines += ['def candidate (t : Nat) : ℚ := ' + ' + '.join(components),
              f'def forcing (t : Nat) : ℚ := {_expr(p.forcing, f"(t + {p.start})")}', '',
              f'def Sat (a : Nat → ℚ) : Prop := ∀ n : Nat, a (n + {k}) = {rhs("a")}', '',
              'theorem candidate_step : Sat candidate := by', '  intro n',
              f'  change candidate (n + {k}) = {rhs("candidate")}',
              '  simp only [candidate, forcing, ' + ', '.join(shifts) + ', ' + ', '.join(f'advance{i}' for i in range(len(cert.groups))) + ', Nat.cast_add, pow_add] <;> norm_num <;> ring', '']
    for i,q in enumerate(p.initial):
        lines += [f'theorem candidate_initial_{i} : candidate {i} = {_lit(q)} := by',
                  '  norm_num [candidate, ' + ', '.join(simp_defs) + ']', '']
    # Reuse the exact M7.2 uniqueness suffix, independent of candidate syntax.
    _, marker, suffix = generate_request_lean(p, use_shared_library=use_shared_library).partition('theorem closed_form')
    if not marker:
        raise RuntimeError('M7.2 uniqueness template is missing')
    return '\n'.join(lines) + '\n' + marker + suffix
