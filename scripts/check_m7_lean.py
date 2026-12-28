"""Fail-closed M7 gate: regenerate actual M4 certificates and compile each case.
Exit 0: all checks passed; 1: failed; 2: unavailable infrastructure.
"""
from __future__ import annotations

import argparse
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
import time
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
PROJECT = ROOT / 'lean4'
BACKEND = ROOT / 'backend'
PIN = 'leanprover/lean4:v4.19.0'
FORBIDDEN = re.compile(r'\b(?:sorry|admit|sorryAx|axiom|native_decide)\b')
WARNING = re.compile(r'declaration uses .sorry|sorryAx', re.I)
TEST_GROUPS = {'test_m7_request_bound': 16, 'test_m7_extended': 6}


def audit(source: str) -> bool:
    return FORBIDDEN.search(source) is None


def audit_junit(path: Path) -> bool:
    cases = list(ET.parse(path).getroot().iter('testcase'))
    counts = dict.fromkeys(TEST_GROUPS, 0)
    for case in cases:
        if any(case.find(tag) is not None for tag in ('skipped', 'failure', 'error')):
            return False
        group = case.get('classname', '').split('.')[-1]
        if group in counts and case.get('name', '').startswith('test_real_'):
            counts[group] += 1
    return all(counts[g] >= n for g, n in TEST_GROUPS.items())


def run(args, cwd, *, env=None, timeout=1800):
    try:
        result = subprocess.run(args, cwd=cwd, env=env, capture_output=True,
                                text=True, encoding='utf-8', errors='replace', timeout=timeout)
    except (OSError, subprocess.TimeoutExpired) as exc:
        return 2, str(exc)
    log = result.stdout + result.stderr
    return (1 if result.returncode or WARNING.search(log) else 0), log


def gate(report: dict) -> int:
    lake = shutil.which('lake')
    if not lake:
        report['error'] = 'lake missing; install elan and pinned toolchain'
        return 2
    if (PROJECT / 'lean-toolchain').read_text().strip() != PIN:
        report['error'] = 'Unexpected project toolchain'
        return 2
    mathlib = PROJECT / '.lake/packages/mathlib'
    if not (mathlib / 'lean-toolchain').is_file() or (mathlib / 'lean-toolchain').read_text().strip() != PIN:
        report['error'] = 'Mathlib missing or toolchain mismatch; prepare pinned dependencies'
        return 2
    files = [PROJECT / 'Recursolver.lean', PROJECT / 'Main.lean',
             *sorted((PROJECT / 'Recursolver').rglob('*.lean')),
             *sorted((PROJECT / 'examples').rglob('*.lean'))]
    required = PROJECT / 'Recursolver/LinearUniqueness.lean'
    if required not in files or any(not p.is_file() or not audit(p.read_text(encoding='utf-8')) for p in files):
        report['error'] = 'Missing or forbidden static proof source'
        return 1
    code, log = run([lake, 'build'], PROJECT)
    report['build'] = {'exit': code, 'log': log}
    if code:
        return code
    for path in [PROJECT / 'Main.lean', *sorted((PROJECT / 'examples').rglob('*.lean'))]:
        code, log = run([lake, 'env', 'lean', str(path)], PROJECT)
        report.setdefault('examples', []).append({'file': str(path.relative_to(ROOT)), 'exit': code, 'log': log})
        if code:
            return code
    env = os.environ.copy()
    env.pop('RECURSOLVER_LEAN', None)
    env['RECURSOLVER_TEST_REAL_LEAN'] = '1'
    env['RECURSOLVER_LEAN_PROJECT'] = str(PROJECT)
    with tempfile.TemporaryDirectory() as folder:
        junit = Path(folder) / 'junit.xml'
        code, log = run([sys.executable, '-m', 'pytest', '-q',
                         'tests/test_m7_request_bound.py', 'tests/test_m7_extended.py',
                         'tests/test_lean_cases.py', f'--junitxml={junit}'], BACKEND, env=env)
        report['tests'] = {'exit': code, 'log': log}
        if code:
            return code
        if not audit_junit(junit):
            report['error'] = 'Required real-Lean tests missing or skipped'
            return 1
        sys.path.insert(0, str(BACKEND))
        from benchmarks.gen_lean_cases import build_cases, cases, SEED
        report['seed'] = SEED
        report['expected'] = len(cases())
        for name, source in build_cases():
            if not audit(source) or source.count('theorem closed_form') != 1:
                report['error'] = f'Invalid certificate {name}'
                return 1
            path = Path(folder) / f'{name}.lean'
            path.write_text(source, encoding='utf-8')
            start = time.perf_counter()
            code, log = run([lake, 'env', 'lean', str(path)], PROJECT, timeout=120)
            report['cases'].append({'id': name, 'exit': code, 'seconds': time.perf_counter()-start, 'log': log})
            print(f'{name}: {code}', flush=True)
        report['accepted'] = sum(c['exit'] == 0 for c in report['cases'])
        if report['accepted'] != report['expected'] or report['accepted'] < 100:
            return 1
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--report', type=Path, default=ROOT / 'docs/validation/m7_gate.json')
    args = parser.parse_args()
    report = {'cases': [], 'accepted': 0, 'expected': 120, 'toolchain': PIN}
    try:
        code = gate(report)
    except Exception as exc:
        report['error'] = f'{type(exc).__name__}: {exc}'
        code = 2
    report['exit'] = code
    args.report.parent.mkdir(parents=True, exist_ok=True)
    args.report.write_text(json.dumps(report, indent=2), encoding='utf-8')
    print(f'M7 gate exit {code}; accepted {report["accepted"]}/{report["expected"]}; {args.report}')
    return code


if __name__ == '__main__':
    raise SystemExit(main())
