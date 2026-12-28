"""Reproducible finite-prefix benchmark; no infinite-sequence classification.

Use a pinned local OEIS stripped.gz snapshot. No network or third-party
packages are required to run the benchmark. See docs/M5_CP03_CP04.md.
"""
from __future__ import annotations

import argparse
import gzip
import hashlib
import json
import platform
import re
import statistics
import sys
import time
from fractions import Fraction
from pathlib import Path
from random import Random

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'backend'))
from app.core.sequence import analyze_sequence, first_mismatch  # noqa: E402
from app.core.sequence.reference import minimum_fit  # noqa: E402

SOURCE = 'https://oeis.org/stripped.gz'
LICENSE = 'https://oeis.org/LICENSE'


def sample(path: Path, count: int, length: int, seed: int):
    """Uniform reservoir sample of distinct eligible A-numbers, in file order."""
    rng = Random(seed)
    reservoir = []
    seen = set()
    eligible = 0
    with gzip.open(path, 'rt', encoding='utf-8') as stream:
        for line in stream:
            match = re.fullmatch(r'(A[0-9]+)\s+,([+-]?[0-9]+(?:,[+-]?[0-9]+)*),', line.strip())
            if not match:
                continue
            aid, raw = match.groups()
            values = raw.split(',')
            if aid in seen:
                raise ValueError(f'Duplicate OEIS ID: {aid}')
            seen.add(aid)
            if len(values) < length:
                continue
            values = values[:length]
            if any(len(v.lstrip('+-')) > 100 for v in values):
                continue
            eligible += 1
            item = (aid, [str(int(v)) for v in values])
            if len(reservoir) < count:
                reservoir.append(item)
            else:
                j = rng.randrange(eligible)
                if j < count:
                    reservoir[j] = item
    if len(reservoir) != count:
        raise ValueError(f'Only {eligible} eligible sequences; need {count}')
    return sorted(reservoir), eligible


def evaluate(values, split, max_order, repeats):
    fit = list(map(Fraction, values[:split]))
    ref = minimum_fit(fit, max_order)
    durations = []
    result = None
    from app.core.sequence import SequenceInputError
    for _ in range(repeats):
        start = time.perf_counter_ns()
        try:
            result = analyze_sequence(values, max_order, training_terms=split)
        except SequenceInputError:
            result = None
        durations.append((time.perf_counter_ns() - start) / 1e6)
    if result is None:
        return {'status': 'no_candidate_within_cap' if ref is None else 'unexpected_rejection',
                'reference_agrees': ref is None, 'median_ms': statistics.median(durations),
                'iqr_ms': iqr(durations)}
    agrees = (ref is not None and result.order == ref.order
              and result.uniquely_determined == ref.unique
              and first_mismatch(fit, result.coefficients) is None
              and (not ref.unique or tuple(result.coefficients) == ref.coefficients))
    return {'status': 'holdout_pass' if result.holdout_passed else 'holdout_fail',
            'order': result.order, 'unique_on_fit': result.uniquely_determined,
            'coefficients': list(map(str, result.coefficients)),
            'first_holdout_mismatch': result.first_holdout_mismatch,
            'reference_agrees': agrees, 'median_ms': statistics.median(durations),
            'iqr_ms': iqr(durations)}


def iqr(values):
    q1, _, q3 = statistics.quantiles(values, n=4, method='inclusive')
    return q3 - q1


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('snapshot', type=Path)
    p.add_argument('--access-date', required=True, help='Actual download/access date YYYY-MM-DD')
    p.add_argument('--output', type=Path, required=True)
    p.add_argument('--count', type=int, default=500)
    p.add_argument('--length', type=int, default=24)
    p.add_argument('--training', type=int, default=16)
    p.add_argument('--max-order', type=int, default=6)
    p.add_argument('--seed', type=int, default=2305)
    p.add_argument('--repeats', type=int, default=5)
    a = p.parse_args()
    from datetime import date
    date.fromisoformat(a.access_date)
    if not (0 < a.count and 1 <= a.training < a.length <= 5000
            and 0 <= a.max_order <= 100 and a.repeats >= 2):
        p.error('Invalid benchmark parameters')
    rows, eligible = sample(a.snapshot, a.count, a.length, a.seed)
    cases = [{'id': aid, 'terms': values, **evaluate(values, a.training, a.max_order, a.repeats)}
             for aid, values in rows]
    counts = {status: sum(c['status'] == status for c in cases) for status in
              ('holdout_pass', 'holdout_fail', 'no_candidate_within_cap', 'unexpected_rejection')}
    with a.snapshot.open('rb') as f:
        digest = hashlib.file_digest(f, 'sha256').hexdigest()
    report = {'source': SOURCE, 'attribution': 'The Online Encyclopedia of Integer Sequences (https://oeis.org/)',
              'license': 'CC BY-SA 4.0', 'license_url': LICENSE, 'access_date': a.access_date,
              'sha256': digest, 'seed': a.seed, 'eligible': eligible, 'count': a.count,
              'length': a.length, 'training': a.training, 'max_order': a.max_order,
              'repeats': a.repeats, 'python': sys.version, 'platform': platform.platform(),
              'processor': platform.processor(), 'counts': counts,
              'reference_agreements': sum(c['reference_agrees'] for c in cases),
              'median_case_ms': statistics.median(c['median_ms'] for c in cases),
              'cases': cases, 'scope': 'finite prefixes only; no claim of infinite recurrence or N3 acceptance'}
    a.output.parent.mkdir(parents=True, exist_ok=True)
    a.output.write_text(json.dumps(report, indent=2) + '\n', encoding='utf-8')
    print(json.dumps({k: v for k, v in report.items() if k != 'cases'}, indent=2))
    return 0 if report['reference_agreements'] == a.count else 1


if __name__ == '__main__':
    raise SystemExit(main())
