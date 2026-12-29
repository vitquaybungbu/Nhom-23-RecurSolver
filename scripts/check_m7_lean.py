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
TEST_GROUPS = {'test_m7_request_bound': 16, 'test_m7_extended': 8,
               'test_m7_algebraic': 3, 'test_m7_generating': 3}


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
        return 2, str(exc) + '\n' + ''.join(v.decode('utf-8', errors='replace') if isinstance(v, bytes) else (v or '') for v in (getattr(exc, 'stdout', None), getattr(exc, 'stderr', None)))
    log = result.stdout + result.stderr
    return (1 if result.returncode or WARNING.search(log) else 0), log


def save(report, path):
    if path is None:
        return
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(path.suffix + '.tmp')
    tmp.write_text(json.dumps(report, indent=2), encoding='utf-8')
    tmp.replace(path)


def gate(report: dict, *, output=None, test_timeout=3600, case_timeout=120, evidence=None) -> int:
    def checkpoint():
        save(report, output)
    def progress(message):
        print(message, flush=True)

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
    progress('[M7] Building pinned Lean project')
    code, log = run([lake, 'build'], PROJECT)
    report['build'] = {'exit': code, 'log': log}
    checkpoint()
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
    # Independent benchmark first: retain actual accepted proofs even if pytest later fails.
    sys.path.insert(0, str(BACKEND))
    from benchmarks.gen_lean_cases import build_cases, cases, SEED
    report['seed'] = SEED
    report['expected'] = len(cases())
    with tempfile.TemporaryDirectory() as folder:
        directory = Path(folder) if evidence is None else evidence
        directory.mkdir(parents=True, exist_ok=True)
        for index, (name, source) in enumerate(build_cases(), 1):
            if not audit(source) or source.count('theorem closed_form') != 1:
                report['error'] = f'Invalid certificate {name}'
                return 1
            path = directory / f'{name}.lean'
            path.write_text(source, encoding='utf-8')
            progress(f'[M7] {index}/{report["expected"]} {name}: compiling')
            start = time.perf_counter()
            code, log = run([lake, 'env', 'lean', str(path.resolve())], PROJECT, timeout=case_timeout)
            report['cases'].append({'id': name, 'exit': code, 'seconds': time.perf_counter()-start, 'log': log})
            report['accepted'] = sum(c['exit'] == 0 for c in report['cases'])
            checkpoint()
            progress(f'[M7] {name}: exit {code}; accepted {report["accepted"]}/{index}')
        # Preserve a separate JUnit and compiler output for every test group.
        report['tests'] = []
        tests_ok = True
        unavailable = False
        for group in (*TEST_GROUPS, 'test_lean_cases'):
            junit = directory / f'{group}.xml'
            junit.unlink(missing_ok=True)
            progress(f'[M7] pytest {group}')
            # pytest prints each test name before running; stream it to console and file.
            args = [sys.executable, '-u', '-m', 'pytest', '-vv', '-s', f'tests/{group}.py', f'--junitxml={junit.resolve()}']
            log_path = directory / f'{group}.log'
            # Inherit console for live output via a reader thread; keep timeout independent.
            import threading
            import queue
            lines = queue.Queue()
            code = 2
            with log_path.open('w', encoding='utf-8') as stream:
                try:
                    proc = subprocess.Popen(args, cwd=BACKEND, env=env, stdout=subprocess.PIPE,
                                            stderr=subprocess.STDOUT, text=True, encoding='utf-8', errors='replace')
                    def reader():
                        assert proc.stdout is not None
                        for line in proc.stdout:
                            lines.put(line)
                        lines.put(None)
                    threading.Thread(target=reader, daemon=True).start()
                    deadline = time.monotonic() + test_timeout
                    while time.monotonic() < deadline:
                        try:
                            line = lines.get(timeout=0.25)
                        except queue.Empty:
                            continue
                        if line is None:
                            code = 0 if proc.wait() == 0 else 1
                            break
                        print(line, end='', flush=True)
                        stream.write(line)
                        stream.flush()
                    if code == 2:
                        if os.name == 'nt':
                            subprocess.run(['taskkill', '/PID', str(proc.pid), '/T', '/F'],
                                           capture_output=True, check=False)
                        if proc.poll() is None:
                            proc.kill()
                        proc.wait()
                        stream.write(f'\nTimed out after {test_timeout} seconds\n')
                except OSError as exc:
                    stream.write(str(exc))
            log = log_path.read_text(encoding='utf-8')
            valid = False
            if code == 0 and junit.is_file():
                rows = list(ET.parse(junit).getroot().iter('testcase'))
                valid = bool(rows) and not any(row.find(tag) is not None for row in rows for tag in ('skipped','failure','error'))
                if group in TEST_GROUPS:
                    valid = valid and sum(row.get('name','').startswith('test_real_') for row in rows) >= TEST_GROUPS[group]
            if code == 0 and not valid:
                code = 1
            report['tests'].append({'group': group, 'exit': code, 'junit_valid': valid, 'log': log})
            tests_ok = tests_ok and code == 0
            unavailable = unavailable or code == 2
            checkpoint()
        if unavailable or any(c['exit'] == 2 for c in report['cases']):
            return 2
        if not tests_ok or report['accepted'] != report['expected'] or report['accepted'] < 100:
            return 1
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--report', type=Path, default=ROOT / 'docs/validation/m7_gate.json')
    parser.add_argument('--test-timeout', type=int, default=3600, help='Seconds per pytest group')
    parser.add_argument('--case-timeout', type=int, default=120)
    parser.add_argument('--evidence', type=Path, default=ROOT / 'docs/validation/m7_evidence')
    args = parser.parse_args()
    if min(args.test_timeout, args.case_timeout) <= 0:
        parser.error('Timeouts must be positive')
    report = {'cases': [], 'accepted': 0, 'expected': 120, 'toolchain': PIN}
    try:
        code = gate(report, output=args.report, test_timeout=args.test_timeout, case_timeout=args.case_timeout, evidence=args.evidence.resolve())
    except KeyboardInterrupt:
        report['error'] = 'Interrupted by operator'
        code = 2
    except Exception as exc:
        report['error'] = f'{type(exc).__name__}: {exc}'
        code = 2
    report['exit'] = code
    save(report, args.report)
    print(f'M7 gate exit {code}; accepted {report["accepted"]}/{report["expected"]}; {args.report}')
    return code


if __name__ == '__main__':
    raise SystemExit(main())
