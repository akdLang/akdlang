"""Run from any directory with Python 3. Writes CSV to stdout."""
import csv
import math
from pathlib import Path
import random
import statistics
import subprocess
import sys
import tempfile
import time

COMPILER = Path(__file__).resolve().parents[1] / 'akdlangc'
RUNS = 15


def build(folder, method, n, formula):
    binary = folder / f'{method}-{n}-{formula}'
    src = binary.with_suffix('.akdl')
    body = {'square': '$VR_X * $VR_X', 'exp': 'Fcc_EXP($VR_X)'}[formula]
    if method == 'DERIV':
        count = 500000
        call = 'Fcc_DERIV("Fcc_F", 1, 0.125)'
        want = 2 if formula == 'square' else (math.exp(1.125)-math.exp(.875))/.25
    else:
        count = 1000000 // n
        call = f'Fcc_{method}("Fcc_F", 0, 1, {n})'
        if formula == 'square':
            want = 1/3 if method == 'SIMPSON' else 1/3 + 1/(6*n*n)
        else:
            # Closed form of trapezoidal sum for exp; Simpson by extrapolation.
            def trap(k):
                return math.expm1(1)/(2*k*math.tanh(.5/k))
            want = trap(n) if method == 'TRAPEZOID' else (4*trap(n)-trap(n//2))/3
    src.write_text(f'''CALL_LIB AKFLUX;
CALL_LIB AKMATH;
Double Fcc_F(Double $VR_X) :: ret {body}; ::EFcc
Int Fcc_MAIN () ::
    Double $VR_SUM = 0;
    Int $VR_I;
    FOR $VR_I = 0; $VR_I < {count}; $VR_I++ ::
        $VR_SUM = $VR_SUM + {call};
    ::EFOR
    Psh >> $VR_SUM \\L;
    ret 0;
::EFcc
''')
    subprocess.run([COMPILER, src, '-o', binary], check=True, stdout=subprocess.DEVNULL)
    return binary, count, want * count


def main():
    with tempfile.TemporaryDirectory() as tmp:
        jobs = {}
        for fn in ('square', 'exp'):
            for method in ('DERIV', 'SIMPSON', 'TRAPEZOID'):
                for n in ([0] if method == 'DERIV' else [100, 10000, 1000000]):
                    jobs[fn, method, n] = build(Path(tmp), method, n, fn)
        samples = {key: [] for key in jobs}
        order = list(jobs)
        rng = random.Random(7)
        for i in range(2 + RUNS):
            rng.shuffle(order)
            for key in order:
                exe, count, expected = jobs[key]
                start = time.perf_counter_ns()
                output = subprocess.check_output([exe], timeout=15)
                elapsed = time.perf_counter_ns() - start
                if not math.isclose(float(output), expected, rel_tol=1e-10):
                    raise ValueError((key, output, expected))
                if i >= 2:
                    samples[key].append(elapsed)
        writer = csv.writer(sys.stdout, lineterminator='\n')
        writer.writerow(['function','method','n','calls','median_ms','q1_ms','q3_ms',
                         'ns_per_call','million_samples_s'] + [f'run_{i+1}_ns' for i in range(RUNS)])
        for key, times in samples.items():
            count = jobs[key][1]
            n = key[2]
            q1, med, q3 = statistics.quantiles(times, method='inclusive')
            writer.writerow([*key, count, *(round(t/1e6, 3) for t in (med,q1,q3)),
                             round(med/count, 2), round(count*(n+1 if n else 2)*1e3/med, 2), *times])


if __name__ == '__main__':
    main()
