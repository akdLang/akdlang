"""Benchmark generated akdLang executables. Emit CSV on stdout."""
import csv
import math
import os
from pathlib import Path
import platform
import random
import re
import statistics
import subprocess
import sys
import tempfile
import time

COMPILER = Path(__file__).resolve().parents[1] / 'akdlangc'
BATCH = 10000
RUNS = 15
CASES = [
    ('poly', '$VR_X*$VR_X-2', 1, '0,2', math.sqrt(2), lambda x: x*x-2),
    ('sin', 'Fcc_SIN($VR_X)', 3, '3,4', math.pi, math.sin),
    ('exp', 'Fcc_EXP($VR_X)-2', 1, '0,1', math.log(2), lambda x: math.exp(x)-2),
    ('log', 'Fcc_LN($VR_X)-1', 2, '1,4', math.e, lambda x: math.log(x)-1),
]


def compile_case(folder, name, formula, method, initial, count):
    exe = folder / f'{name}-{method}-{count}'
    src = exe.with_suffix('.akdl')
    src.write_text(f'''CALL_LIB AKSOLVER;
CALL_LIB AKMATH;
Double Fcc_F(Double $VR_X) :: ret {formula}; ::EFcc
Int Fcc_MAIN () ::
    Int $VR_I;
    Double $VR_R = 0;
    FOR $VR_I = 0; $VR_I < {count}; $VR_I++ ::
        $VR_R = Fcc_{method}("Fcc_F", {initial}, 1e-12, 100);
    ::EFOR
    Psh >> $VR_R \\L;
    ret 0;
::EFcc
''')
    subprocess.run([COMPILER, src, '-o', exe], check=True, stdout=subprocess.DEVNULL)
    return exe


def main(folder):
    jobs, metrics, samples = {}, {}, {}
    env = dict(os.environ, AKDLANG_SOLVER_STATS='0', AKDLANG_GC_STRESS='0')
    for name, formula, start, interval, exact, f in CASES:
        for method, initial in [('NEWTON', start), ('BISECTION', interval), ('SECANT', interval)]:
            key = name, method
            probe = compile_case(folder, name, formula, method, initial, 1)
            result = subprocess.run([probe], capture_output=True, text=True, check=True,
                                    env=dict(env, AKDLANG_SOLVER_STATS='1'), timeout=10)
            stats = re.fullmatch(r'AKSOLVER iterations=(\d+) evaluations=(\d+)\s*', result.stderr)
            root = float(result.stdout)
            error, residual = abs(root-exact), abs(f(root))
            if not stats or not (error <= 1e-12 and residual <= 1e-12):
                raise ValueError((key, result))
            metrics[key] = [root, error, error/abs(exact), residual, *stats.groups()]
            jobs[key] = compile_case(folder, name, formula, method, initial, BATCH)
            samples[key] = []
    order = list(jobs)
    rng = random.Random(7)
    for i in range(RUNS+2):
        rng.shuffle(order)
        for key in order:
            begin = time.perf_counter_ns()
            out = subprocess.check_output([jobs[key]], env=env, timeout=30)
            elapsed = time.perf_counter_ns()-begin
            if float(out) != metrics[key][0]:
                raise ValueError((key, out))
            if i >= 2:
                samples[key].append(elapsed)
    cpu = next(line.split(':', 1)[1].strip() for line in Path('/proc/cpuinfo').read_text().splitlines()
               if line.startswith('model name'))
    writer = csv.writer(sys.stdout, lineterminator='\n')
    writer.writerow(['case','method','root','abs_error','rel_error','abs_residual','iterations',
                     'evaluations','batch','q1_ms','median_ms','q3_ms','ns_per_root','cpu','system']+
                    [f'run_{i+1}_ns' for i in range(RUNS)])
    for key, times in samples.items():
        q1, median, q3 = statistics.quantiles(times, method='inclusive')
        writer.writerow([*key,*metrics[key],BATCH,q1/1e6,median/1e6,q3/1e6,median/BATCH,
                         cpu,platform.platform(),*times])


if __name__ == '__main__':
    with tempfile.TemporaryDirectory() as directory:
        main(Path(directory))
