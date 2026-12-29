"""M7.2: shared proof integration; real compilation is an opt-in gate."""
from fractions import Fraction

import pytest
from test_m7_request_bound import CASES, make

from app.core.verification.request_proof import (
    ProofProblem,
    Term,
    generate_request_lean,
    proof_problem,
)
from app.services.request_verification import RequestLeanVerifier, shared_library_built


@pytest.mark.parametrize('case', CASES)
def test_shared_certificate_uses_general_lemma(case):
    _, output, classification = make(case)
    p = proof_problem(classification, output.method, output.steps)
    source = generate_request_lean(p, use_shared_library=True)
    assert 'import Recursolver.LinearUniqueness' in source
    assert f'RecurSolver.window_unique (k := {len(p.coefficients)})' in source
    assert 'theorem candidate_step : Sat candidate' in source
    assert 'theorem closed_form' in source
    assert 'sorry' not in source and 'axiom' not in source
    for i in range(len(p.initial)):
        assert f'theorem candidate_initial_{i}' in source
    assert 'have block' not in source
    standalone = generate_request_lean(p)
    assert 'import Recursolver.LinearUniqueness' not in standalone
    assert 'have block' in standalone
    assert source.split('theorem closed_form')[0].replace('import Recursolver.LinearUniqueness\n', '') == standalone.split('theorem closed_form')[0]


@pytest.mark.parametrize('built', [False, True])
def test_adapter_selects_built_library(tmp_path, monkeypatch, built):
    project = tmp_path / 'lean4'
    olean = project / '.lake/build/lib/lean/Recursolver/LinearUniqueness.olean'
    if built:
        olean.parent.mkdir(parents=True)
        olean.touch()
    assert shared_library_built(project) is built
    assert not shared_library_built(None)
    monkeypatch.setattr('app.services.request_verification.mathlib_project', lambda: (project, ['lake', 'env', 'lean']))
    def fake_run(source, command, timeout, *, cwd):
        assert ('import Recursolver.LinearUniqueness' in source) is built
        assert cwd == project
        return {'compiled': True, 'has_sorry': False}
    monkeypatch.setattr('app.services.request_verification.run_lean', fake_run)
    req, output, _ = make(CASES[2])
    monkeypatch.delenv('RECURSOLVER_LEAN', raising=False)
    assert RequestLeanVerifier().verify_request(req, output) == {'compiled': True, 'has_sorry': False}


@pytest.mark.parametrize('k', range(1, 7))
def test_shared_generation_for_all_supported_orders(k):
    # Constant sequence 1 satisfies a(n+k) = a(n) for arbitrary k.
    p = ProofProblem((Fraction(0),) * (k-1) + (Fraction(1),),
                     (Fraction(1),) * k, 0, (), (Term(Fraction(1), 0, Fraction(1)),))
    src = generate_request_lean(p, use_shared_library=True)
    assert f'RecurSolver.window_unique (k := {k})' in src
    assert f'candidate_initial_{k-1}' in src
    for i in range(k):
        assert f'have h{i} :' in src
