"""Reproducible, targeted mutation analysis of the BM core (not all possible mutants)."""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from fractions import Fraction
from itertools import product
from random import Random

ROOT = Path(__file__).resolve().parents[1]
TARGET = Path('app/core/sequence/berlekamp_massey.py')
MUTANTS = {
    'delta_subtract': ('delta += current[i] * seq[n - i]', 'delta -= current[i] * seq[n - i]'),
    'skip_nonzero': ('if delta == 0:', 'if delta != 0:'),
    'reverse_update': ('updated[i + shift] -= factor * coefficient', 'updated[i + shift] += factor * coefficient'),
    'strict_order_update': ('if 2 * order <= n:', 'if 2 * order < n:'),
    'order_off_by_one': ('order = n + 1 - order', 'order = n - order'),
    'reset_shift_zero': ('shift = 1\n        else:', 'shift = 0\n        else:'),
    'forget_previous_delta': ('previous_delta = delta', 'previous_delta = Fraction(1)'),
    'wrong_output_sign': ('return [-c for c in padded[1 : order + 1]]', 'return [c for c in padded[1 : order + 1]]'),
}
sys.path.insert(0, str(ROOT/'backend'))
from app.core.sequence.reference import minimum_fit  # noqa: E402


def check(function):
    # Exact independent oracle: finite prefixes only, no assumption of infinite validity.
    rng = Random(2305)
    samples = [list(x) for n in range(1, 6) for x in product((-1, 0, 1), repeat=n)]
    samples.extend([[Fraction(rng.randint(-5, 5), rng.randint(1, 5))
                     for _ in range(rng.randint(1, 12))] for _ in range(100)])
    for sample in samples:
        terms = list(map(Fraction, sample))
        ref = minimum_fit(terms)
        assert ref is not None
        actual = function(terms)
        assert len(actual) == ref.order, f'order: {sample}'
        assert all(terms[n] == sum(c * terms[n-i-1] for i, c in enumerate(actual))
                   for n in range(len(actual), len(terms))), f'fit: {sample}'
        if ref.unique:
            assert tuple(actual) == ref.coefficients, f'coefficients: {sample}'
    return len(samples)


def load(source, path):
    # The production module is never edited; each mutation has its own namespace.
    namespace = {'__name__': 'app.core.sequence._mutation', '__package__': 'app.core.sequence'}
    exec(compile(source, str(path), 'exec'), namespace)
    return namespace['berlekamp_massey']


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--report', type=Path, default=ROOT/'docs/validation/m5_mutation.json')
    args = parser.parse_args()
    path = ROOT/'backend'/TARGET
    original = path.read_text(encoding='utf-8')
    report = {'module': str(TARGET), 'oracle': 'exact minimum_fit, fit equality, unique coefficients',
              'seed': 2305, 'baseline_cases': check(load(original, path)), 'mutants': []}
    for name, (before, after) in MUTANTS.items():
        if original.count(before) != 1:
            report['mutants'].append({'id': name, 'status': 'invalid'})
            continue
        mutant = load(original.replace(before, after), path)
        try:
            check(mutant)
        except (AssertionError, ArithmeticError, IndexError, ValueError) as exc:
            result = {'status': 'killed', 'witness': f'{type(exc).__name__}: {exc}'}
        else:
            result = {'status': 'survived'}
        report['mutants'].append({'id': name, **result})
        print(f'{name}: {result["status"]}', flush=True)
    killed = sum(m['status'] == 'killed' for m in report['mutants'])
    survived = sum(m['status'] == 'survived' for m in report['mutants'])
    report.update(killed=killed, survived=survived, total=len(MUTANTS),
                  score=killed/(killed+survived) if killed+survived else None)
    args.report.parent.mkdir(parents=True, exist_ok=True)
    args.report.write_text(json.dumps(report, indent=2, ensure_ascii=False), encoding='utf-8')
    print(f'Killed {killed}/{len(MUTANTS)}; report: {args.report}')
    return 0 if killed+survived == len(MUTANTS) else 2


if __name__ == '__main__':
    raise SystemExit(main())
