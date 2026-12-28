from dataclasses import replace
from random import Random

import pytest

from app.core.algebra.polynomial import Polynomial
from app.core.algebra.rational import Rational
from app.core.classifier.classifier import classify_source
from app.core.solvers.linear import evaluate
from app.core.solvers.linear_algebraic import solve_algebraic_linear


@pytest.mark.parametrize('source', [
    'a(n)=a(n-1)+a(n-2), a(0)=0, a(1)=1',
    'a(n)=-a(n-2), a(0)=0, a(1)=1',
    'a(n)=4*a(n-2)-4*a(n-4), a(0)=1, a(1)=0, a(2)=2, a(3)=0',
    'a(n)=-2*a(n-2)-a(n-4), a(0)=0, a(1)=0, a(2)=-2, a(3)=0',
    'a(n)=a(n-1)+a(n-5), a(0)=1, a(1)=2, a(2)=3, a(3)=4, a(4)=5',
    'a(n)=2*a(n-2)+n*2^n, a(0)=0, a(1)=0',
    'a(n)=2*a(n-1)-a(n-2)+n, a(3)=1, a(4)=4',
    'a(n)=1/2*a(n-1)-1/3*a(n-2), a(4)=1/2, a(5)=2/3',
    'a(n)=2*a(n-1)+n*2^n, a(0)=1',
    'a(n)=a(n-1)+a(n-2)-a(n-3), a(0)=1, a(1)=3, a(2)=2',
])
def test_matches_iteration(source):
    c = classify_source(source)
    s = solve_algebraic_linear(c)
    k = len(c.coefficients)
    values = [c.problem.initial_conditions[n] for n in range(s.start, s.start+k)]
    for n in range(s.start+k, s.start+25):
        values.append(sum((a*values[-i] for i,a in enumerate(c.coefficients, 1)), Rational(0)) + evaluate(c.forcing,n))
    assert [s.value(n) for n in range(s.start,s.start+25)] == values
    assert sum(g.factor.degree*g.multiplicity for g in s.groups) == k
    assert s.to_dict()['representation'] == 'algebraic_root_sum'


def test_fibonacci_weights():
    s = solve_algebraic_linear(classify_source('a(n)=a(n-1)+a(n-2), a(0)=0, a(1)=1'))
    g, = s.groups
    assert g.factor == Polynomial([-1,-1,1])
    assert g.weights == (Polynomial([Rational(-1,5), Rational(2,5)]),)


def test_repeated_complex_group():
    s = solve_algebraic_linear(classify_source('a(n)=-2*a(n-2)-a(n-4), a(0)=0, a(1)=0, a(2)=-2, a(3)=0'))
    g, = s.groups
    assert g.factor == Polynomial([1,0,1])
    assert g.multiplicity == 2
    assert s.value(10**9) == 10**9


def test_random_rational_recurrences():
    rng = Random(43)
    for k in range(1,7):
        for _ in range(8):
            coeff = [Rational(rng.randint(-3,3),rng.randint(1,3)) for _ in range(k-1)] + [Rational(rng.choice([-2,-1,1,2]),rng.randint(1,3))]
            values = [Rational(rng.randint(-3,3),rng.randint(1,3)) for _ in range(k)]
            c = classify_source('a(n)=' + '+'.join(f'({a})*a(n-{i})' for i,a in enumerate(coeff,1)) + ', ' + ', '.join(f'a({i})={v}' for i,v in enumerate(values)))
            s = solve_algebraic_linear(c)
            for n in range(k, k+10):
                values.append(sum((a*values[-i] for i,a in enumerate(coeff,1)), Rational(0)))
            assert [s.value(n) for n in range(len(values))] == values


@pytest.mark.parametrize('n', [-1, True, 1.2, '2'])
def test_bad_index(n):
    s = solve_algebraic_linear(classify_source('a(n)=a(n-1), a(0)=1'))
    with pytest.raises(ValueError):
        s.value(n)


@pytest.mark.parametrize('source', ['a(n)=a(n-1)', 'T(n)=2*T(n/2)+n', 'a(n)=a(n-1)+a(n-2), a(0)=1'])
def test_bad_problem(source):
    with pytest.raises(ValueError):
        solve_algebraic_linear(classify_source(source))


def test_extra_conditions():
    c = classify_source('a(n)=a(n-1)+a(n-2), a(0)=0, a(1)=1')
    valid = replace(c, problem=replace(c.problem, initial_conditions={0:Rational(0),1:Rational(1),5:Rational(5)}))
    assert solve_algebraic_linear(valid).value(5) == 5
    invalid = replace(c, problem=replace(c.problem, initial_conditions={0:Rational(0),1:Rational(1),5:Rational(6)}))
    with pytest.raises(ValueError, match='mau thuan'):
        solve_algebraic_linear(invalid)


def test_invalid_group_index():
    g, = solve_algebraic_linear(classify_source('a(n)=a(n-1), a(0)=1')).groups
    with pytest.raises(ValueError):
        g.value(-1)
