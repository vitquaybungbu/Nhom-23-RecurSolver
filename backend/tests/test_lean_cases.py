from benchmarks.gen_lean_cases import build, cases


def test_at_least_100_distinct_cases():
    all_cases = cases()
    assert len(all_cases) >= 100
    assert len({(tuple(c), tuple(a)) for c, a in all_cases}) == len(all_cases)
    assert all_cases == cases()          # tái lập được


def test_build():
    text = build()                       # đã đối chiếu 100 số hạng mỗi ca
    assert text.count("theorem closed_form") == len(cases())
    assert "sorry" not in text
