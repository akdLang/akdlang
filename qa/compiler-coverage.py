"""Combine per-file gcov summaries for the compiler, including inline code.

gcov prints two decimal places. Below 10,000 sites per file and metric
these recover the exact integer counts. Fail if a future module exceeds
that bound instead of silently estimating a counter.
"""
from pathlib import Path
import re
import sys

root = Path(__file__).resolve().parents[1]
labels = ('Lines executed', 'Branches executed', 'Taken at least once', 'Calls executed')
hits = dict.fromkeys(labels, 0)
counts = hits.copy()
seen = set()
for name, block in re.findall(r"^File '(.+)'\n((?:[^\n]+\n)+)", Path(sys.argv[1]).read_text(), re.M):
    source = Path(name).resolve()
    if source != root / 'akdlangc.cpp' and (root / 'compiler' not in source.parents or
                                            source.suffix not in ('.cpp', '.hpp')):
        continue
    if source in seen:
        raise SystemExit(f'Duplicate gcov entry for {source}')
    seen.add(source)
    for label in labels:
        metric = re.search(rf'^{label}:([0-9.]+)% of (\d+)$', block, re.M)
        if metric:
            number = int(metric[2])
            if number >= 10000:
                raise SystemExit(f'{source}: too many sites for {label}')
            hits[label] += round(float(metric[1]) * number / 100)
            counts[label] += number
expected = {root / 'akdlangc.cpp', *(root / 'compiler').rglob('*.cpp')}
if expected - seen or not all(counts.values()):
    raise SystemExit(f'Incomplete compiler coverage: {expected - seen}')
for label in labels:
    print(f'{label}:{100 * hits[label] / counts[label]:.2f}% of {counts[label]}')
