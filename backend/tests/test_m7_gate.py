"""Proof gate tests without requiring a Lean installation."""
import importlib.util
from pathlib import Path
import sys

from app.core.verification.lean_runner import run_lean

SCRIPT = Path(__file__).resolve().parents[2] / 'scripts/check_m7_lean.py'
SPEC = importlib.util.spec_from_file_location('check_m7_lean', SCRIPT)
assert SPEC is not None and SPEC.loader is not None
GATE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(GATE)


def test_audit_rejects_untrusted_proof_tokens():
    for token in ('sorry', 'admit', 'sorryAx', 'axiom', 'native_decide'):
        assert not GATE.audit(token)
        assert run_lean(token, [sys.executable, '-c', 'pass']) == {
            'compiled': True, 'has_sorry': True,
        }
    assert GATE.audit('theorem t : True := by trivial')


def test_junit_requires_real_cases(tmp_path):
    path = tmp_path / 'results.xml'
    rows = []
    for group, count in GATE.TEST_GROUPS.items():
        rows.extend(f'<testcase classname="tests.{group}" name="test_real_{i}"/>'
                    for i in range(count))
    path.write_text('<testsuite>' + ''.join(rows) + '</testsuite>')
    assert GATE.audit_junit(path)
    path.write_text('<testsuite>' + ''.join(rows[:-1]) + '</testsuite>')
    assert not GATE.audit_junit(path)
    path.write_text('<testsuite>' + ''.join(rows) + '<testcase name="x"><skipped/></testcase></testsuite>')
    assert not GATE.audit_junit(path)


def test_missing_lake_is_not_success(monkeypatch):
    monkeypatch.setattr(GATE.shutil, 'which', lambda _: None)
    report = {'cases': [], 'accepted': 0}
    assert GATE.gate(report) == 2
    assert report['accepted'] == 0
