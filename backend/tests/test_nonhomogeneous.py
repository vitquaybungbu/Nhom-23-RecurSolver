from dataclasses import replace
from random import Random

import pytest

from app.core.algebra.polynomial import Polynomial
from app.core.algebra.rational import Rational
from app.core.classifier.classifier import classify_source
from app.core.solvers.linear import evaluate, solve_linear
from app.core.solvers.nonhomogeneous import particular_solution, solve_nonhomogeneous


@pytest.mark.parametrize('source', [
    'a(n)=2*a(n-1)+3^n, a(0)=1',
    'a(n)=2*a(n-1)+n*2^n, a(0)=1',
    'a(n)=4*a(n-1)-4*a(n-2)+(n+1)*2^n, a(0)=1, a(1)=4',
    'a(n)=2*a(n-2)+n*2^n, a(0)=0, a(1)=0',
    'a(n)=-a(n-2)+n+1, a(0)=0, a(1)=1',
    'a(n)=-2*a(n-2)-a(n-4)+2^n, a(0)=0, a(1)=0, a(2)=-2, a(3)=0',
    'a(n)=1/2*a(n-1)+(n+1)*(1/2)^n, a(3)=1/3',
    'a(n)=a(n-1)+(n+1)*(-2)^n+3^n+n^2, a(5)=2',
    'a(n)=3*a(n-1)-3*a(n-2)+a(n-3)+1, a(0)=0, a(1)=0, a(2)=0',
])
def test_matches_iteration(source):
    c = classify_source(source)
    result = solve_nonhomogeneous(c)
    k = len(c.coefficients)
    values = [c.problem.initial_conditions[n] for n in range(result.start, result.start + k)]
    for n in range(result.start + k, result.start + 30):
        values.append(sum((v * values[-i] for i, v in enumerate(c.coefficients, 1)), Rational(0)) + evaluate(c.forcing, n))
    assert [result.value(n) for n in range(result.start, result.start + 30)] == values
    assert result.to_dict()['representation'] == 'particular_plus_homogeneous_recurrence'
    # Independently check each particular component against its forcing.
    for term in result.particular:
        for n in range(k, k+10):
            assert term.value(n) - sum((v * term.value(n-i) for i,v in enumerate(c.coefficients,1)), Rational(0)) == c.forcing[term.base](n) * term.base**n


def test_resonance_without_initial_conditions():
    c = classify_source('a(n)=4*a(n-1)-4*a(n-2)+2^n')
    term, = particular_solution(c)
    assert term.multiplicity == 2
    assert term.polynomial == Polynomial([0, 0, Rational(1, 2)])
    with pytest.raises(ValueError):
        solve_nonhomogeneous(c)


def test_large_index_polynomial_growth():
    result = solve_nonhomogeneous(classify_source('a(n)=a(n-1)+n, a(0)=0'))
    n = 10**9
    assert result.value(n) == n*(n+1)//2


@pytest.mark.parametrize('n', [-1, True, 1.5, '2'])
def test_invalid_index(n):
    result = solve_nonhomogeneous(classify_source('a(n)=a(n-1)+1, a(0)=0'))
    with pytest.raises(ValueError):
        result.value(n)


def test_extra_conditions():
    c = classify_source('a(n)=a(n-1)+1, a(0)=0')
    good = replace(c, problem=replace(c.problem, initial_conditions={0:Rational(0), 3:Rational(3)}))
    assert solve_nonhomogeneous(good).value(3) == 3
    bad = replace(c, problem=replace(c.problem, initial_conditions={0:Rational(0), 3:Rational(4)}))
    with pytest.raises(ValueError, match='mau thuan'):
        solve_nonhomogeneous(bad)


@pytest.mark.parametrize('source', ['a(n)=a(n-1), a(0)=0', 'T(n)=2*T(n/2)+n', 'a(n)=a(n-1)+0*a(n-2)+1, a(0)=0, a(1)=1'])
def test_unsupported(source):
    with pytest.raises(ValueError):
        solve_nonhomogeneous(classify_source(source))


def test_random_against_direct_iteration_and_existing_rational_solver():
    rng = Random(47)
    for _ in range(50):
        root = rng.choice([-2,-1,1,2])
        base = rng.choice([-2,-1,1,2,3])
        u, v = rng.randint(-3,3), rng.choice([-2,-1,1,2])
        c = classify_source(f'a(n)=({root})*a(n-1)+(({u})*n+({v}))*({base})^n, a(0)=1')
        result = solve_nonhomogeneous(c)
        old = solve_linear(c)
        assert old.status == 'success'
        x = Rational(1)
        for n in range(1, 12):
            x = root*x + evaluate(c.forcing,n)
            assert result.value(n) == x == old.value(n)
