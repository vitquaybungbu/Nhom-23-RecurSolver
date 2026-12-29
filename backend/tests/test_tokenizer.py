import pytest
from hypothesis import given
from hypothesis import strategies as st

from app.core.algebra.rational import Rational as R
from app.core.parser.errors import ParseError
from app.core.parser.tokenizer import MAX_LENGTH, tokenize
from app.core.parser.tokenizer import TokenKind as K


def texts(s):
    return [t.text for t in tokenize(s)][:-1]


def test_project_example():
    s = "a(n)=5a(n-1)-6a(n-2)+2^n, a(0)=1, a(1)=4"
    assert texts(s) == (
        ["a", "(", "n", ")", "=", "5", "a", "(", "n", "-", "1", ")", "-", "6", "a", "(", "n", "-", "2", ")", "+", "2", "^", "n"]
        + [","] + ["a", "(", "0", ")", "=", "1"] + [","] + ["a", "(", "1", ")", "=", "4"]
    )
    assert [t.kind for t in tokenize(s)].count(K.SEP) == 2


def test_numbers_and_idents():
    toks = tokenize("12 0.125 1/2 T1 log_2")
    assert [t.value for t in toks if t.kind is K.NUMBER] == [12, R(1, 8), 1, 2]
    assert [t.text for t in toks if t.kind is K.IDENT] == ["T1", "log_2"]


def test_operator_variants():
    kinds = [t.kind for t in tokenize("\u2212\u2010\u2013-\u00b7\u00d7**^")][:-1]
    assert kinds == [K.MINUS] * 4 + [K.STAR] * 2 + [K.CARET] * 2


def test_separators_collapsed():
    assert texts("\n;a,,\n b;\n") == ["a", ",", "b"]
    assert [t.kind for t in tokenize("  ")] == [K.END]


@pytest.mark.parametrize("bad,pos", [("a(n)=?", 5), ("1.", 1), (".5", 0), ("a_{n}", 2),
                                     ("2\u00b2", 1), ("\u0111(n)", 0), ("[1]", 0)])
def test_errors_with_position(bad, pos):
    with pytest.raises(ParseError) as e:
        tokenize(bad)
    assert e.value.pos == pos


def test_limits():
    assert len(tokenize("1" * MAX_LENGTH)) == 2
    with pytest.raises(ParseError):
        tokenize("1" * (MAX_LENGTH + 1))
    with pytest.raises(TypeError):
        tokenize(None)  # type: ignore[arg-type]


@given(st.one_of(st.text(max_size=60), st.text("an(T)0123456789.+-*/^=,; \n", max_size=60)))
def test_only_parse_error_and_positions(s):
    try:
        toks = tokenize(s)
    except ParseError as e:
        assert 0 <= e.pos < len(s)
        return
    assert toks[-1].kind is K.END
    for t in toks[:-1]:
        assert s[t.pos:t.pos + len(t.text)] == t.text
    assert [t.pos for t in toks] == sorted({t.pos for t in toks})
