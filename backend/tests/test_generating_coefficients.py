"""M4.6/M6 exact coefficient extraction, independently checked by recurrence."""
from fractions import Fraction
from random import Random

import pytest

from app.core.algebra.polynomial import Polynomial
from app.core.algebra.rational import Rational
from app.core.classifier.classifier import classify_source
from app.core.solvers.generating import GeneratingSolution, solve_generating
from app.core.solvers.generating_coefficients import (
    compile_generating_coefficients,
    compile_verified_generating,
)
from app.core.solvers.generating_function import GeneratingFunctionResult, solve_generating_function


def _compile(source):
    return compile_generating_coefficients(solve_generating_function(classify_source(source)))


@pytest.mark.parametrize('source, start, initial, update', [
    ('a(n)=a(n-1)+a(n-2), a(0)=0, a(1)=1', 0, [0, 1], lambda n,a: a[-1]+a[-2]),
    ('a(n)=-a(n-2), a(0)=0, a(1)=1', 0, [0, 1], lambda n,a: -a[-2]),
    ('a(n)=2a(n-1)-a(n-2)+n, a(0)=0, a(1)=0', 0, [0, 0], lambda n,a: 2*a[-1]-a[-2]+n),
    ('a(n)=a(n-1)+(n+1)*2^n+3^n, a(0)=0', 0, [0], lambda n,a: a[-1]+(n+1)*2**n+3**n),
    ('a(n)=2a(n-1)+3^n, a(5)=1', 5, [1], lambda n,a: 2*a[-1]+3**n),
    ('a(n)=1/2*a(n-1), a(0)=3', 0, [3], lambda n,a: a[-1]*Fraction(1,2)),
])
def test_recurrence(source, start, initial, update):
    compiled = _compile(source)
    direct = list(initial)
    for n in range(start+len(initial), start+100):
        direct.append(update(n, direct))
    assert [compiled.value(n) for n in range(start,start+100)] == [Rational(Fraction(x).numerator, Fraction(x).denominator) for x in direct]


def _raw(num, den, start=0):
    return compile_generating_coefficients(GeneratingFunctionResult('success', start=start, numerator=Polynomial(num), denominator=Polynomial(den)))


def test_improper_fraction():
    # (1+x^3)/(1-x): 1, 1, 1, 2, 2, ...
    compiled = _raw([1,0,0,1], [1,-1])
    assert [compiled.value(n) for n in range(8)] == [1,1,1,2,2,2,2,2]


def test_constant_denominator_and_zero_numerator():
    assert [_raw([2,4], [2]).value(n) for n in range(4)] == [1,2,0,0]
    assert _raw([], [1,-2]).value(10**8) == 0


def test_nonunit_denominator_constant():
    assert [_raw([1],[2,-1]).value(n) for n in range(5)] == [Rational(1,2**(n+1)) for n in range(5)]


def test_large_index():
    assert _compile('a(n)=a(n-1)+1, a(0)=7').value(10**9) == 10**9+7


@pytest.mark.parametrize('n, error', [(-1, ValueError), (True, TypeError), (1.5, TypeError), ('2', TypeError)])
def test_invalid_index(n, error):
    with pytest.raises(error):
        _raw([1],[1,-1]).value(n)


def test_unsupported_and_singular_denominator():
    with pytest.raises(ValueError):
        compile_generating_coefficients(GeneratingFunctionResult('unsupported'))
    with pytest.raises(ValueError):
        _raw([1], [0,1])


def test_random_rational_series_identity():
    rng = Random(2026)
    for _ in range(60):
        numerator = [rng.randint(-3,3) for _ in range(rng.randint(1,8))]
        denominator = [rng.choice([1,2,-2])] + [rng.randint(-2,2) for _ in range(rng.randint(0,4))]
        compiled = _raw(numerator, denominator, 3)
        values = [compiled.value(3+n) for n in range(20)]
        for n in range(20):
            assert sum((denominator[j]*values[n-j] for j in range(min(n+1,len(denominator)))), Rational(0)) == (numerator[n] if n<len(numerator) else 0)


@pytest.mark.parametrize('source', [
    'a(n)=a(n-2)+a(n-3), a(0)=0, a(1)=1, a(2)=1',
    'a(n)=a(n-1)+a(n-2), a(0)=0, a(1)=1',
    'a(n)=2*a(n-1)+3^n, a(5)=1',
    'a(n)=a(n-1)+1, a(0)=7',
])
def test_current_solver_fraction_matches_independent_solver(source):
    c = classify_source(source)
    current = solve_generating(c)
    compiled = compile_verified_generating(current)
    oracle = _compile(source)
    assert compiled.start == oracle.start
    for n in range(compiled.start, compiled.start + 100):
        assert compiled.value(n) == oracle.value(n)
    if source == 'a(n)=a(n-1)+1, a(0)=7':
        assert compiled.value(10**9) == 10**9 + 7


def test_unverified_current_fraction_rejected():
    with pytest.raises(ValueError):
        compile_verified_generating(GeneratingSolution('unsupported'))
