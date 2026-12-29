"""Profile and compare the old general product and new symmetric square in Fiduccia."""
from __future__ import annotations

import argparse
import cProfile
import io
import json
import platform
import pstats
import random
import statistics
import sys
import time
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT/'backend'))
from app.core.fast_compute import fiduccia, nth_term_matrix  # noqa: E402
from app.core.fast_compute.polymod import poly_mulmod, poly_squaremod  # noqa: E402


def old_square(a, c, mod=None):
    return poly_mulmod(a, a, c, mod)


def summarize(samples):
    quartiles = statistics.quantiles(samples, n=4, method='inclusive')
    return {'samples_s': samples, 'median_s': statistics.median(samples),
            'q1_s': quartiles[0], 'q3_s': quartiles[2], 'iqr_s': quartiles[2]-quartiles[0]}


def timed(func, args, repetitions):
    times = []
    values = []
    for _ in range(repetitions):
        start = time.perf_counter()
        values.append(func(*args))
        times.append(time.perf_counter()-start)
    if len(set(values)) != 1:
        raise RuntimeError('Non-deterministic result')
    return values[0], summarize(times)


def profile(func, args):
    profiler = cProfile.Profile()
    profiler.runcall(func, *args)
    output = io.StringIO()
    pstats.Stats(profiler, stream=output).strip_dirs().sort_stats('cumulative').print_stats(12)
    return output.getvalue()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--report', type=Path, default=ROOT/'docs/validation/m6_optimization.json')
    parser.add_argument('--repeats', type=int, default=5)
    parser.add_argument('--matrix-repeats', type=int, default=3)
    args = parser.parse_args()
    if args.repeats < 2 or args.matrix_repeats < 2:
        parser.error('At least 2 repetitions required')
    rng = random.Random(2026)
    q = 10**9+7
    report = {'seed': 2026, 'python': sys.version, 'platform': platform.platform(),
              'processor': platform.processor(), 'modulus': q, 'cases': []}
    for k in (2, 10, 50, 100):
        c = [rng.randrange(1, q) for _ in range(k)]
        a = [rng.randrange(q) for _ in range(k)]
        inputs = (c, a, 10**18, q)
        with patch.object(fiduccia, 'poly_squaremod', old_square):
            old, before = timed(fiduccia.nth_term_fiduccia, inputs, args.repeats)
            old_prof = profile(fiduccia.nth_term_fiduccia, inputs) if k == 100 else None
        with patch.object(fiduccia, 'poly_squaremod', poly_squaremod):
            new, after = timed(fiduccia.nth_term_fiduccia, inputs, args.repeats)
            new_prof = profile(fiduccia.nth_term_fiduccia, inputs) if k == 100 else None
        matrix, comparison = timed(nth_term_matrix, inputs, args.matrix_repeats)
        if old != new or new != matrix:
            raise RuntimeError(f'Mismatch at k={k}')
        row = {'k': k, 'n': inputs[2], 'value': new, 'before': before, 'after': after,
               'matrix': comparison, 'speedup_vs_before': before['median_s']/after['median_s'],
               'speedup_vs_matrix': comparison['median_s']/after['median_s']}
        if k == 100:
            row.update(profile_before=old_prof, profile_after=new_prof)
        report['cases'].append(row)
        args.report.parent.mkdir(parents=True, exist_ok=True)
        args.report.write_text(json.dumps(report, indent=2), encoding='utf-8')
        print(f'k={k}: before {before["median_s"]:.4f}s, after {after["median_s"]:.4f}s, matrix {comparison["median_s"]:.4f}s', flush=True)
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
