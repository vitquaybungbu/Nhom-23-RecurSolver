"""Synthetic fixtures only: never count these as actual OEIS observations."""
import gzip
import importlib.util
from pathlib import Path

import pytest

SCRIPT = Path(__file__).resolve().parents[2] / 'scripts' / 'benchmark_m5_oeis.py'
spec = importlib.util.spec_from_file_location('benchmark_m5_oeis', SCRIPT)
assert spec is not None and spec.loader is not None
benchmark = importlib.util.module_from_spec(spec)
spec.loader.exec_module(benchmark)


def test_sample_reproducible(tmp_path):
    path = tmp_path / 'fixture.gz'
    with gzip.open(path, 'wt') as f:
        f.write('# synthetic fixture\n')
        for i in range(1, 11):
            f.write(f'A{i:06d} ,{i},{i*2},{i*4},{i*8},\n')
        f.write('A000011 ,1,2,\n')
    a, eligible = benchmark.sample(path, 5, 4, 2305)
    assert eligible == 10
    assert len(a) == len({aid for aid, _ in a}) == 5
    assert (a, eligible) == benchmark.sample(path, 5, 4, 2305)
    with pytest.raises(ValueError):
        benchmark.sample(path, 11, 4, 2305)


@pytest.mark.parametrize('values,cap,status', [
    (['1','2','4','8','16'], 1, 'holdout_pass'),
    (['1','2','4','8','17'], 1, 'holdout_fail'),
    (['0','0','1','2','3'], 1, 'no_candidate_within_cap'),
])
def test_evaluate(values, cap, status):
    result = benchmark.evaluate(values, 3, cap, 3)
    assert result['status'] == status
    assert result['reference_agrees']
    assert result['median_ms'] >= 0
    assert result['iqr_ms'] >= 0
