"""Compare two Linux compiler builds on the same machine, alternating order."""
import argparse
import json
from pathlib import Path
from statistics import median
import subprocess
import tempfile
from threading import Timer
import time


def measure(binary, args):
    # A wait with a timeout polls with growing pauses, which would round the
    # samples to about 4, 8, 16 and 32 ms. A timer keeps the limit instead.
    start = time.perf_counter_ns()
    process = subprocess.Popen([binary, *args], stdout=subprocess.DEVNULL)
    limit = Timer(60, process.kill)
    limit.start()
    try:
        status = process.wait()
        elapsed = time.perf_counter_ns() - start
    finally:
        limit.cancel()
    if status:
        raise subprocess.CalledProcessError(status, process.args)
    return elapsed / 1e6


def compare(binaries, args, limit):
    samples = [[], []]
    for i in range(12):
        for index in (i % 2, 1 - i % 2):
            elapsed = measure(binaries[index], args)
            if i:
                samples[index].append(elapsed)
    base, candidate = map(median, samples)
    factor = 1 + limit / 100
    slower = sum(b > a * factor for a, b in zip(*samples))
    return dict(base_ms=base, candidate_ms=candidate, change_pct=100*(candidate/base-1),
                slower_pairs=slower, alert=candidate > base * factor and slower >= 9,
                samples_ms=samples)


parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('base', type=Path)
parser.add_argument('candidate', type=Path)
parser.add_argument('--limit', type=float, default=20)
parser.add_argument('--fail', action='store_true')
options = parser.parse_args()
if not 0 <= options.limit < float('inf'):
    parser.error('limit must be finite and nonnegative')
builds = [options.base.resolve(), options.candidate.resolve()]
results = []
with tempfile.TemporaryDirectory() as folder:
    source = Path(folder) / 'sample.akdl'
    output = Path(folder) / 'sample'
    for size in (100, 1000, 5000, 10000):
        source.write_text('Int Fcc_MAIN() ::\n Int $VR_A = 0;\n' +
                          ' $VR_A = $VR_A + 1;\n'*size + ' ret 0;\n::EFcc\n')
        for mode, command in [('check', ['--check', source]), ('check-all', ['--check-all', source]),
                              ('build', [source, '-o', output])]:
            results.append(dict(mode=mode, size=size, **compare(builds, command, options.limit)))
print(json.dumps(dict(limit_pct=options.limit, results=results), indent=2))
if options.fail and any(row['alert'] for row in results):
    raise SystemExit(1)
