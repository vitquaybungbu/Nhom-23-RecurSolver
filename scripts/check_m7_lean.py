"""Run the real M7.1/M7.2/M7.3/M7.4 proof gate from any working directory.

Requires an installed Lean/elan toolchain and a prepared Mathlib project.
This script never converts a skipped Lean test into a successful verification.
"""
import os
from pathlib import Path
import shutil
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
PROJECT = ROOT / 'lean4'


def main() -> int:
    lake = shutil.which('lake')
    if lake is None:
        print('ERROR: lake is missing. Install Lean 4 via elan first.', file=sys.stderr)
        return 2
    if not (PROJECT / '.lake/packages/mathlib/.lake/build/lib/lean/Mathlib.olean').is_file():
        print('ERROR: Mathlib is not built. Prepare the Lean project first.', file=sys.stderr)
        return 2
    for args in ([lake, 'build'], [lake, 'env', 'lean', 'examples/M7LinearUniqueness.lean'],
                 [lake, 'env', 'lean', 'examples/M7RationalNonhomogeneous.lean'],
                 [lake, 'env', 'lean', 'examples/M7AlgebraicFibonacci.lean'],
                 [lake, 'env', 'lean', 'examples/M7GeneratingFibonacci.lean']):
        result = subprocess.run(args, cwd=PROJECT)
        if result.returncode:
            return result.returncode
    env = dict(os.environ, RECURSOLVER_TEST_REAL_LEAN='1', RECURSOLVER_LEAN_PROJECT=str(PROJECT))
    return subprocess.run([sys.executable, '-m', 'pytest', '-q', '-o', 'pythonpath=.',
                           'tests/test_request_proof.py', 'tests/test_m7_uniqueness.py', 'tests/test_m7_algebraic.py', 'tests/test_m7_generating.py'],
                          cwd=ROOT / 'backend', env=env).returncode


if __name__ == '__main__':
    raise SystemExit(main())
