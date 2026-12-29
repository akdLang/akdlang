"""Differential check for behavior-preserving compiler refactors on Linux."""
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
import hashlib
import os
from pathlib import Path
import random
import re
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


def mutate(text, rng):
    """Break one to four tokens, so that the recovery has something to do."""
    pieces = re.findall(r'\s+|"[^"\n]*"|[$\w]+|::|.', text)
    places = [i for i, piece in enumerate(pieces) if not piece.isspace()]
    for at in rng.sample(places, min(len(places), rng.randint(1, 4))):
        pieces[at] = rng.choice(['', ';', ')', '$VR_NAODECLARADA', '"texto"', '1.5', pieces[at] + ' ' + pieces[at],
                                 pieces[rng.choice(places)]])
    return ''.join(pieces)


def compare_mutants(base, candidate, count, seed=20261215):
    """Same diagnostics after errors, also in the mode of the editor."""
    sources = sorted((root / 'examples').rglob('*.akdl')) + sorted((root / 'tests').rglob('*.akdl'))
    rng = random.Random(seed)
    cases = []
    for i in range(count):
        source = sources[i % len(sources)]
        cases.append((source, mutate(source.read_text(encoding='utf-8'), rng).encode()))

    def check(case):
        source, text = case
        # The editor mode reads the text from stdin and the imports beside the file.
        results = [subprocess.run([binary, '--check-editor', source], input=text, capture_output=True, timeout=30,
                                  env={**os.environ, 'AKDLANG_LANG': 'C', 'LC_ALL': 'C'})
                   for binary in (base, candidate)]
        expected, actual = [(r.returncode, r.stdout, r.stderr) for r in results]
        if expected[0] not in (0, 1) or expected != actual:
            raise SystemExit(f'Difference in a mutation of {source}: {expected!r} vs {actual!r}\n{text.decode()}')
        return expected[2].count(b'AKD_DIAG ')

    with ThreadPoolExecutor(os.cpu_count()) as pool:
        errors = Counter(pool.map(check, cases))
    if not sum(n for found, n in errors.items() if found > 1):
        raise SystemExit('No mutation went past its first error')
    print(f'{count} mutations match; diagnostics per program: {dict(sorted(errors.items()))}')


if __name__ == '__main__':
    binaries = [Path(arg).resolve() for arg in sys.argv[1:3]]
    compare(*binaries)
    compare_mutants(*binaries, int(sys.argv[3]) if len(sys.argv) > 3 else 3000)
