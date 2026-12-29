"""Strict M7 acceptance gate. Run from any working directory.

Requires elan, the pinned Lean toolchain, and a prepared Mathlib checkout.
Exit 0 means every required check completed; missing tools and skips fail.
"""
from __future__ import annotations

import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
PROJECT = ROOT / 'lean4'
TEST_FILES = (
    'tests/test_request_proof.py', 'tests/test_m7_uniqueness.py',
    'tests/test_m7_algebraic.py', 'tests/test_m7_generating.py',
    'tests/test_lean_cases.py',
)
REAL_MINIMUM = {
    'test_request_proof': 8, 'test_m7_uniqueness': 8,
    'test_m7_algebraic': 8, 'test_m7_generating': 9,
}
# Conservative source policy for project-owned files, including comments.
FORBIDDEN = re.compile(r'\b(?:sorry|admit|sorryAx|axiom|native_decide)\b')
SORRY_WARNING = re.compile(r'declaration uses .sorry|sorryAx', re.IGNORECASE)


def source_files(root: Path) -> list[Path]:
    project = root / 'lean4'
    files = [p for p in project.rglob('*.lean')
             if not any(part.startswith('.') for part in p.relative_to(project).parts)]
    return sorted(files) + [root / 'backend/benchmarks/lean_cases.lean']


def audit_sources(root: Path) -> list[str]:
    """Reject placeholders and explicit axioms; this is not a kernel axiom audit."""
    errors = []
    required = ['lean4/Recursolver.lean', 'lean4/Recursolver/LinearUniqueness.lean',
                'lean4/examples/M7LinearUniqueness.lean',
                'lean4/examples/M7RationalNonhomogeneous.lean',
                'lean4/examples/M7AlgebraicFibonacci.lean',
                'lean4/examples/M7GeneratingFibonacci.lean',
                'backend/benchmarks/lean_cases.lean']
    for name in required:
        if not (root / name).is_file():
            errors.append(f'Missing required proof file: {name}')
    for path in source_files(root):
        if not path.is_file():
            continue
        for n, line in enumerate(path.read_text(encoding='utf-8').splitlines(), 1):
            if FORBIDDEN.search(line):
                errors.append(f'{path.relative_to(root)}:{n}: forbidden proof token')
    benchmark = root / required[-1]
    if benchmark.is_file():
        count = len(re.findall(r'^\s*theorem\s+closed_form\b', benchmark.read_text(encoding='utf-8'), re.M))
        if count < 100:
            errors.append(f'Benchmark only contains {count} closed_form declarations; expected >=100')
    return errors


def audit_junit(path: Path) -> list[str]:
    """Require successful real-Lean cases in each group, not merely pytest exit 0."""
    try:
        cases = list(ET.parse(path).getroot().iter('testcase'))
    except (OSError, ET.ParseError) as exc:
        return [f'Cannot read pytest JUnit report: {exc}']
    errors = []
    actual = dict.fromkeys(REAL_MINIMUM, 0)
    if not cases:
        errors.append('No pytest cases reported')
    for case in cases:
        name = case.get('name', '')
        group = case.get('classname', '').split('.')[-1]
        if any(case.find(status) is not None for status in ('skipped', 'failure', 'error')):
            errors.append(f'Unsuccessful required test: {group}.{name}')
        elif group in actual and name.startswith('test_real_'):
            actual[group] += 1
    benchmark_ok = any(
        c.get('classname', '').split('.')[-1] == 'test_lean_cases'
        and c.get('name') == 'test_build'
        and not any(c.find(status) is not None for status in ('skipped', 'failure', 'error'))
        for c in cases
    )
    if not benchmark_ok:
        errors.append('Missing successful M4 benchmark regeneration test')
    for group, minimum in REAL_MINIMUM.items():
        if actual[group] < minimum:
            errors.append(f'{group}: {actual[group]} real Lean cases passed; expected >= {minimum}')
    return errors


def run_checked(args: list[str], cwd: Path, env: dict[str, str] | None = None,
                *, timeout: int = 1800) -> int:
    print('+', ' '.join(args), flush=True)
    try:
        result = subprocess.run(args, cwd=cwd, env=env, capture_output=True,
                                text=True, encoding='utf-8', errors='replace', timeout=timeout)
    except (OSError, subprocess.TimeoutExpired) as exc:
        print(f'ERROR: {exc}', file=sys.stderr)
        return 2
    if result.stdout:
        print(result.stdout, end='')
    if result.stderr:
        print(result.stderr, end='', file=sys.stderr)
    if SORRY_WARNING.search(result.stdout + result.stderr):
        print('ERROR: Lean reported an incomplete proof.', file=sys.stderr)
        return 1
    return result.returncode


def main() -> int:
    errors = audit_sources(ROOT)
    if errors:
        print('\n'.join(errors), file=sys.stderr)
        return 1
    lake = shutil.which('lake')
    if lake is None:
        print('ERROR: lake is missing. Install Lean 4 via elan first.', file=sys.stderr)
        return 2
    if not (PROJECT / '.lake/packages/mathlib/.lake/build/lib/lean/Mathlib.olean').is_file():
        print('ERROR: Mathlib is not built. Run lake update and lake exe cache get.', file=sys.stderr)
        return 2
    expected = (PROJECT / 'lean-toolchain').read_text(encoding='utf-8').strip()
    installed = (PROJECT / '.lake/packages/mathlib/lean-toolchain')
    if not installed.is_file() or installed.read_text(encoding='utf-8').strip() != expected:
        print('ERROR: Mathlib toolchain does not match the project pin.', file=sys.stderr)
        return 2
    # Resolve Lean through Lake in the pinned project, including on Windows.
    try:
        version = subprocess.run([lake, 'env', 'lean', '--version'], cwd=PROJECT,
                                 capture_output=True, text=True, timeout=60)
    except (OSError, subprocess.TimeoutExpired) as exc:
        print(f'ERROR: {exc}', file=sys.stderr)
        return 2
    expected_version = expected.rsplit(':v', 1)[-1]
    if version.returncode or not re.search(r'\bversion\s+' + re.escape(expected_version) + r'(?:\s|,|$)', version.stdout):
        print(f'ERROR: Expected Lean {expected_version}; got {version.stdout} {version.stderr}', file=sys.stderr)
        return 2
    code = run_checked([lake, 'build'], PROJECT)
    if code:
        return code
    # Recheck every owned Lean file, including files not imported by the library.
    for path in source_files(ROOT):
        code = run_checked([lake, 'env', 'lean', str(path.resolve())], PROJECT)
        if code:
            return code
    env = dict(os.environ, RECURSOLVER_TEST_REAL_LEAN='1', RECURSOLVER_LEAN_PROJECT=str(PROJECT))
    # External pytest options must not silently deselect required cases.
    env.pop('PYTEST_ADDOPTS', None)
    with tempfile.TemporaryDirectory() as tmp:
        report = Path(tmp) / 'm7.xml'
        code = run_checked([sys.executable, '-m', 'pytest', '-q', '-o', 'pythonpath=.',
                            '-o', 'addopts=', f'--junitxml={report}', *TEST_FILES],
                           ROOT / 'backend', env)
        if code:
            return code
        errors = audit_junit(report)
        if errors:
            print('\n'.join(errors), file=sys.stderr)
            return 1
    print('M7 PASS: static Lean files and all required real-Lean test groups checked.')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
