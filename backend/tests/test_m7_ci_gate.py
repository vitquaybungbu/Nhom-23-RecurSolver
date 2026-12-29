"""Tests for the acceptance gate itself; no Lean installation is simulated as proof."""
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path
import subprocess
import xml.etree.ElementTree as ET

import pytest

ROOT = Path(__file__).resolve().parents[2]
spec = spec_from_file_location('m7_gate', ROOT / 'scripts/check_m7_lean.py')
assert spec is not None and spec.loader is not None
gate = module_from_spec(spec)
spec.loader.exec_module(gate)


def report(tmp_path, *, skip=False, failure=False, omit=False, empty=False):
    suite = ET.Element('testsuite')
    if not empty:
        for group, count in gate.REAL_MINIMUM.items():
            if omit and group == 'test_m7_generating':
                continue
            for i in range(count):
                case = ET.SubElement(suite, 'testcase', classname='tests.' + group,
                                     name=f'test_real_case[{i}]')
                if i == 0 and skip:
                    ET.SubElement(case, 'skipped')
                if i == 0 and failure:
                    ET.SubElement(case, 'failure')
        ET.SubElement(suite, 'testcase', classname='tests.test_lean_cases', name='test_build')
    path = tmp_path / 'report.xml'
    ET.ElementTree(suite).write(path)
    return path


def test_project_sources_present_and_complete():
    assert gate.audit_sources(ROOT) == []


@pytest.mark.parametrize('token', ['sorry', 'admit', 'sorryAx', 'axiom', 'native_decide'])
def test_source_rejects_placeholder(tmp_path, token):
    file = tmp_path / 'lean4/bad.lean'
    file.parent.mkdir()
    file.write_text('theorem bad : True := by ' + token, encoding='utf-8')
    assert any('bad.lean:1: forbidden proof token' in e for e in gate.audit_sources(tmp_path))


def test_missing_proofs_rejected(tmp_path):
    assert any('Missing required proof file' in e for e in gate.audit_sources(tmp_path))


def test_dependency_cache_excluded(tmp_path):
    dep = tmp_path / 'lean4/.lake/packages/dependency/Bad.lean'
    dep.parent.mkdir(parents=True)
    dep.write_text('sorry', encoding='utf-8')
    assert dep not in gate.source_files(tmp_path)


def test_junit_success(tmp_path):
    assert gate.audit_junit(report(tmp_path)) == []


@pytest.mark.parametrize('option', ['skip', 'failure', 'omit', 'empty'])
def test_junit_never_accepts_incomplete_results(tmp_path, option):
    assert gate.audit_junit(report(tmp_path, **{option: True}))


def test_missing_junit_rejected(tmp_path):
    assert gate.audit_junit(tmp_path / 'missing.xml')


def test_missing_lake_fails(monkeypatch):
    monkeypatch.setattr(gate.shutil, 'which', lambda _: None)
    assert gate.main() == 2


def test_compiler_sorry_warning_is_failure(monkeypatch, tmp_path):
    monkeypatch.setattr(gate.subprocess, 'run', lambda *a, **kw:
                        subprocess.CompletedProcess(a, 0, "warning: declaration uses 'sorry'", ''))
    assert gate.run_checked(['fake'], tmp_path) == 1


def test_compiler_error_propagated(monkeypatch, tmp_path):
    monkeypatch.setattr(gate.subprocess, 'run', lambda *a, **kw:
                        subprocess.CompletedProcess(a, 7, '', 'error'))
    assert gate.run_checked(['fake'], tmp_path) == 7


def test_timeout_fails(monkeypatch, tmp_path):
    def timeout(*a, **kw):
        raise subprocess.TimeoutExpired(a, 1)
    monkeypatch.setattr(gate.subprocess, 'run', timeout)
    assert gate.run_checked(['fake'], tmp_path) == 2


def test_toolchain_pin_matches_lakefile():
    import tomllib
    version = (ROOT / 'lean4/lean-toolchain').read_text().strip().split(':')[-1]
    config = tomllib.loads((ROOT / 'lean4/lakefile.toml').read_text())
    mathlib = next(x for x in config['require'] if x['name'] == 'mathlib')
    assert version == mathlib['rev'] and version.startswith('v')


def test_junit_requires_benchmark_regeneration(tmp_path):
    path = report(tmp_path)
    tree = ET.parse(path)
    suite = tree.getroot()
    for case in list(suite):
        if case.get('classname') == 'tests.test_lean_cases':
            suite.remove(case)
    tree.write(path)
    assert any('benchmark regeneration' in e for e in gate.audit_junit(path))
