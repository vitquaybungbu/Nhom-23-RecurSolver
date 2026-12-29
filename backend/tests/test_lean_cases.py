from benchmarks.gen_lean_cases import build, cases, solve_case


def test_at_least_100_distinct_cases():
    all_cases = cases()
    assert len(all_cases) >= 100
    assert len({(tuple(c), tuple(a)) for c, a in all_cases}) == len(all_cases)
    assert all_cases == cases()          # tái lập được


def test_build():
    text = build()                       # đã đối chiếu 100 số hạng mỗi ca
    assert text.count("theorem closed_form") == len(cases())
    assert "sorry" not in text


def test_benchmark_uses_m4_without_legacy_solver(monkeypatch):
    import benchmarks.gen_lean_cases as benchmark

    import app.core.verification.lean_generator as legacy
    original = benchmark.DispatchSolver.solve
    calls = []

    def tracked(self, request):
        calls.append(request.recurrence)
        return original(self, request)

    def forbidden(*args, **kwargs):
        raise AssertionError("Benchmark must not solve via legacy M7 closed_form")

    monkeypatch.setattr(benchmark.DispatchSolver, "solve", tracked)
    monkeypatch.setattr(legacy, "closed_form", forbidden)
    assert {t.base for t in solve_case([5, -6], [1, 4]).candidate} == {2, 3}
    assert len(calls) == 1
