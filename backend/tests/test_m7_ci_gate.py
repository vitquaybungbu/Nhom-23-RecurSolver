"""Acceptance gate regressions: a mocked process is never counted as a proof."""
import subprocess
import xml.etree.ElementTree as ET
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
spec = spec_from_file_location('m7_gate', ROOT / 'scripts/check_m7_lean.py')
assert spec is not None and spec.loader is not None
gate = module_from_spec(spec)
spec.loader.exec_module(gate)


@pytest.mark.parametrize('token', ['sorry','admit','sorryAx','axiom','native_decide'])
def test_reject_forbidden_source(token):
    assert not gate.audit('theorem bad : True := by '+token)


def test_gate_fails_without_lake(monkeypatch):
    monkeypatch.setattr(gate.shutil,'which',lambda _:None)
    report = {'cases':[]}
    assert gate.gate(report) == 2 and 'lake missing' in report['error']


@pytest.mark.parametrize('code,stdout,expected', [
    (0,'',0), (7,'',1), (0,"warning: declaration uses 'sorry'",1),
])
def test_compiler_status(monkeypatch,tmp_path,code,stdout,expected):
    monkeypatch.setattr(gate.subprocess,'run',lambda *a,**kw:subprocess.CompletedProcess(a,code,stdout,''))
    assert gate.run(['fake'],tmp_path)[0] == expected


def test_compiler_timeout(monkeypatch,tmp_path):
    def timeout(*a,**kw):
        raise subprocess.TimeoutExpired(a,1)
    monkeypatch.setattr(gate.subprocess,'run',timeout)
    assert gate.run(['fake'],tmp_path)[0] == 2


@pytest.mark.parametrize('option', ['ok','skip','failure','omit','empty'])
def test_junit_completeness(tmp_path,option):
    suite = ET.Element('testsuite')
    if option != 'empty':
        for group,count in gate.TEST_GROUPS.items():
            for i in range(count-int(option == 'omit')):
                case = ET.SubElement(suite,'testcase',classname='tests.'+group,name=f'test_real_case[{i}]')
                if i == 0 and option in ('skip','failure'):
                    ET.SubElement(case,'skipped' if option == 'skip' else 'failure')
    path = tmp_path/'junit.xml'
    ET.ElementTree(suite).write(path)
    assert gate.audit_junit(path) is (option == 'ok')
