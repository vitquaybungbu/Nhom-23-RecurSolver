import pytest
from hypothesis import given, settings
from hypothesis import strategies as st

from app.core.algebra.rational import Rational as R
from app.core.parser.ast import Call, Neg, Num, Var
from app.core.parser.errors import ParseError
from app.core.parser.validator import process


def refs(r):
    return [(a, c) for a, c in r.references]


def test_project_example():
    r = process("a(n)=5a(n-1)-6a(n-2)+2^n, a(0)=1, a(1)=4")
    assert (r.sequence, r.order, r.initial_conditions) == ("a", 2, {0: 1, 1: 4})
    assert refs(r) == [(1, -2), (1, -1)]


def test_order_of_lines_fractions_and_start_index():
    r = process("f(2)=1/2\nf(n)=f(n-1)+f(n-2)\nf(1)=-3^2; f(1)=-9")
    assert r.initial_conditions == {1: -9, 2: R(1, 2)}
    assert list(r.initial_conditions) == [1, 2]


def test_general_solution_without_conditions():
    assert process("a(n)=3a(n-1)").initial_conditions == {}


def test_divide_and_conquer_and_akra_bazzi():
    r = process("T(n)=2T(n/2)+n log(n), T(1)=1")
    assert r.order is None and refs(r) == [(R(1, 2), 0)]
    r = process("T(x)=T(x/3)+T(2x/3+1)+x", variable="x")
    assert refs(r) == [(R(1, 3), 0), (R(2, 3), 1)]


def value(e, n, a):
    """Tinh ve phai bang so nguyen, a: ham tra so hang."""
    if isinstance(e, Num):
        return e.value.num
    if isinstance(e, Var):
        return n
    if isinstance(e, Neg):
        return -value(e.operand, n, a)
    if isinstance(e, Call):
        return a(value(e.arg, n, a))
    x, y = value(e.left, n, a), value(e.right, n, a)
    return {"+": x + y, "-": x - y, "*": x * y}[e.op] if e.op != "^" else x ** y


def test_shifted_left_side_is_equivalent():
    r = process("a(n+2)=5a(n+1)-6a(n)+n^2, a(0)=1, a(1)=4")
    assert r.order == 2 and refs(r) == [(1, -2), (1, -1)]
    seq = {0: 1, 1: 4}
    for n in range(10):  # dang goc
        seq[n + 2] = 5 * seq[n + 1] - 6 * seq[n] + n ** 2
    for m in range(2, 12):  # dang chuan hoa
        assert value(r.rhs, m, seq.__getitem__) == seq[m]


@pytest.mark.parametrize("bad", [
    "a(0)=1",                       # thieu truy hoi
    "y=a(n-1)",                     # ve trai
    "a(n)=a(n-1), a(n)=a(n-2)",     # hai truy hoi
    "a(n)=a(n-1), b(0)=1",          # sai ten
    "a(n)=a(n-1), a(-1)=1",
    "a(n)=a(n-1), a(1/2)=1",
    "a(n)=a(n-1), a(0)=n",
    "a(n)=a(n-1), a(0)=1, a(0)=2",  # mau thuan
    "a(n)=a(n-1), a(0)=1/0",
    "a(n)=a(n-1)+a(n-2), a(0)=1",   # thieu
    "a(n)=a(n-1), a(0)=1, a(1)=1",  # thua
    "a(n)=a(n-1)+a(n-2), a(0)=1, a(2)=1",  # khong lien tiep
    "a(n)=n+1", "a(n)=a(n)+1", "a(n)=a(n+1)", "a(n)=a(n-1/2)", "a(n)=a(2n)",
    "a(n)=a(n^2)", "a(n)=a(a(n-1))", "a(n)=a(5)", "a(n)=a(n-101)",
    "a(2n)=a(n-1)", "a(n)=a(n-1)+log n", "a(n)=a(n-1)+an", "a(n)=a(n-1)+b(n-1)",
    "a(n)=a(n-1)/0", "a(n)=a(n-1)/(2-2)", "a(n)=a(n-1)+n^1001",
    "a(n)=a(n-1)+(2^1000)^1000", "a(n)=a(n-1)+2^(1/2)", "a(n)=a(n-1)+0^-1",
    "n(n)=n(n-1)", "log(n)=log(n-1)",
])
def test_rejected(bad):
    with pytest.raises(ParseError):
        process(bad)


def test_error_position_points_at_cause():
    with pytest.raises(ParseError) as e:
        process("a(n)=a(n-1)+q")
    assert e.value.pos == 12


@settings(max_examples=200)
@given(st.lists(st.integers(-9, 9), min_size=1, max_size=6), st.integers(0, 3))
def test_random_linear(cs, start):
    k = len(cs)
    text = "a(n)=" + "+".join(f"({c})a(n-{i})" for i, c in enumerate(cs, 1))
    text += "".join(f", a({start + i})={i}" for i in range(k))
    r = process(text)
    assert r.order == k and r.initial_conditions == {start + i: i for i in range(k)}


pieces = st.sampled_from(["a(", "a(n)", "a(n-1)", "n", ")", "(", "=", "+", "-", "*", "/", "^",
                          "0", "1", "2", "999999", ",", "log", "T", " "])


@settings(max_examples=1500)
@given(st.lists(pieces, max_size=25).map("".join))
def test_only_parse_error(s):
    try:
        process(s)
    except ParseError as e:
        assert 0 <= e.pos <= len(s)
