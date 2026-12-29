"""Differential check for behavior-preserving compiler refactors on Linux."""
from collections import Counter
import hashlib
import os
from pathlib import Path
import subprocess
import sys
import tempfile

root = Path(__file__).resolve().parents[1]


def compile_case(binary, source, mode, output):
    artifacts = [output, Path(str(output) + '.lines'), Path(str(output) + '.modules')]
    for path in artifacts:
        path.unlink(missing_ok=True)
    args = [binary, *mode, source]
    if '--check-all' not in mode:
        args += ['-o', output]
    result = subprocess.run(args, cwd=root, capture_output=True, timeout=30,
                            env={**os.environ, 'AKDLANG_LANG': 'C', 'LC_ALL': 'C'})
    if result.returncode not in (0, 1):
        raise RuntimeError((source, mode, result.returncode, result.stderr))
    if output.exists() != (result.returncode == 0 and '--check-all' not in mode):
        raise RuntimeError((source, mode, 'unexpected executable state'))
    hashes = [hashlib.sha256(path.read_bytes()).hexdigest() if path.exists() else None
              for path in artifacts]
    return result.returncode, result.stdout, result.stderr, hashes


def compare(base, candidate):
    sources = sorted((root / 'examples').rglob('*.akdl')) + [root / 'tests/invalido.akdl']
    counts = Counter()
    with tempfile.TemporaryDirectory() as folder:
        for source in sources:
            if not source.is_file():
                raise FileNotFoundError(source)
            for mode in ([], ['--debug'], ['--check-all']):
                expected, actual = [compile_case(binary, source, mode, Path(folder) / 'program')
                                    for binary in (base, candidate)]
                if expected != actual:
                    raise SystemExit(f'Difference in {source} {mode}: {expected!r} vs {actual!r}')
                counts[(mode or ['build'])[0], expected[0]] += 1
    if not counts['build', 0] or not counts['--check-all', 1]:
        raise SystemExit('Missing positive or negative cases')
    print(f'{len(sources)} inputs, {sum(counts.values())} matching comparisons')
    for (mode, status), count in sorted(counts.items()):
        print(f'{mode} exit={status} count={count}')


if __name__ == '__main__':
    compare(*(Path(arg).resolve() for arg in sys.argv[1:]))
