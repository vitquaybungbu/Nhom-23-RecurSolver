"""M7.2: shared proof integration; real compilation is an opt-in gate."""
from dataclasses import replace
from fractions import Fraction
import os

import pytest

from app.core.verification.lean_runner import run_lean
from app.core.verification.request_proof import ProofProblem, Term, generate_request_lean, proof_problem
from app.services.request_verification import RequestLeanVerifier, _mathlib_project, _shared_library_built
from test_request_proof import CASES, make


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
    assert _shared_library_built(project) is built
    assert not _shared_library_built(None)
    monkeypatch.setattr('app.services.request_verification._mathlib_project', lambda: (project, ['lake', 'env', 'lean']))
    def fake_run(source, command, timeout, *, cwd):
        assert ('import Recursolver.LinearUniqueness' in source) is built
        assert cwd == project
        return {'compiled': True, 'has_sorry': False}
    monkeypatch.setattr('app.services.request_verification.run_lean', fake_run)
    req, output, _ = make(CASES[2])
    assert RequestLeanVerifier().verify_request(req, output).status.value == 'passed'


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


@pytest.mark.skipif(os.environ.get('RECURSOLVER_TEST_REAL_LEAN') != '1', reason='Requires built Lean library')
@pytest.mark.parametrize('case', CASES)
def test_real_shared_certificate(case):
    _, output, classification = make(case)
    p = proof_problem(classification, output.method, output.steps)
    project, command = _mathlib_project()
    assert command is not None and _shared_library_built(project), 'Build Lean project first'
    def check(problem):
        return run_lean(generate_request_lean(problem, use_shared_library=True), command, cwd=project)
    assert check(p) == {'compiled': True, 'has_sorry': False}
    bad_initial = replace(p, initial=(p.initial[0]+1, *p.initial[1:]))
    rejected = check(bad_initial)
    assert rejected is not None and not rejected['compiled']
    # Change the candidate rather than the recurrence; initial checks must reject it.
    bad_candidate = replace(p, candidate=(*p.candidate, Term(Fraction(1), 0, Fraction(1))))
    rejected = check(bad_candidate)
    assert rejected is not None and not rejected['compiled']
