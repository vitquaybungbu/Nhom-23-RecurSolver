"""M6.7: So sánh Fiduccia với lũy thừa ma trận.

Chạy trong backend/:  python benchmarks/bench_fast_compute.py
Dữ liệu sinh từ seed cố định nên tái lập được (thời gian phụ thuộc máy).
"""
from __future__ import annotations

import csv
import platform
import random
import statistics
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from app.core.fast_compute import nth_term_fiduccia, nth_term_matrix  # noqa: E402

Q = 10**9 + 7
SEED = 2026
N_MAIN = 10**18
N_WORST = 2**59 - 1  # <= 10^18, mọi bit bằng 1: nhiều phép nhân thêm nhất
REPEATS = 3


def measure(func, *args):
    times, value = [], None
    for _ in range(REPEATS):
        start = time.perf_counter()
        value = func(*args)
        times.append(time.perf_counter() - start)
    return value, statistics.median(times), max(times)


def main() -> int:
    rng = random.Random(SEED)
    rows = []
    cases = [(k, N_MAIN) for k in (2, 5, 10, 20, 50, 100)] + [(100, N_WORST)]
    print(f"Python {platform.python_version()} | {platform.machine()} | "
          f"q={Q} | seed={SEED} | {REPEATS} lần, lấy trung vị")
    for k, n in cases:
        c = [rng.randrange(1, Q) for _ in range(k)]
        a = [rng.randrange(Q) for _ in range(k)]
        vf, tf, tf_max = measure(nth_term_fiduccia, c, a, n, Q)
        vm, tm, _ = measure(nth_term_matrix, c, a, n, Q)
        if vf != vm:
            print(f"SAI KẾT QUẢ tại k={k}, n={n}: {vf} != {vm}")
            return 1
        rows.append({"k": k, "n": n, "fiduccia_s": f"{tf:.6f}",
                     "fiduccia_max_s": f"{tf_max:.6f}",
                     "matrix_s": f"{tm:.6f}", "speedup": f"{tm / tf:.1f}"})
        print(f"k={k:<4} n={n:<20} fiduccia={tf:.6f}s  "
              f"matrix={tm:.6f}s  x{tm / tf:.1f}", flush=True)

    out = Path(__file__).with_name("results_m6.csv")
    with out.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=rows[0].keys())
        writer.writeheader()
        writer.writerows(rows)

    ok = all(float(r["fiduccia_max_s"]) < 2 and float(r["speedup"]) >= 10
             for r in rows if r["k"] == 100)
    print("Tiêu chí k=100 (<2s và nhanh hơn >=10 lần):",
          "ĐẠT" if ok else "KHÔNG ĐẠT")
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
