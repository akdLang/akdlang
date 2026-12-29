#!/usr/bin/env python3
"""Coverage of each source file, from the objects of medir-cobertura.sh.
  cobertura-arquivos.py FOLDER   FOLDER has runtime.o, runtime_native.o and akdlangc.o
It only reads the counters. The first column of branches is the total of gcov
and the second leaves out those that gcov marks as throw, which exist only in
C++. A file that is in both runtimes is counted in runtime.o."""
import collections, json, os, pathlib, subprocess, sys

root = pathlib.Path(__file__).resolve().parents[1]
folder = pathlib.Path(sys.argv[1]).resolve()
files = {}
for unit in ['runtime', 'runtime_native', 'akdlangc']:
    text = subprocess.run(['gcov', '-b', '--json-format', '--stdout', '-o', folder / f'{unit}.o', f'{unit}.o'], cwd=folder, capture_output=True, check=True, text=True).stdout
    for file in json.loads(text)['files']:
        path = pathlib.Path(os.path.normpath(folder / file['file']))
        if root not in path.parents or str(path.relative_to(root)) in files or unit == 'akdlangc' and path.suffix not in ('.cpp', '.hpp'):
            continue
        lines, branches = collections.Counter(), []
        for line in file['lines']:
            lines[line['line_number']] += line['count']
            branches += [(b['count'] > 0, b['throw']) for b in line['branches']]
        if lines:
            files[str(path.relative_to(root))] = [[n > 0 for n in lines.values()], [taken for taken, _ in branches], [taken for taken, throw in branches if not throw]]
percent = lambda hits: f'{sum(hits)}/{len(hits)} {100 * sum(hits) / len(hits):6.2f}%' if hits else '-'
print(f'{"arquivo":32}{"linhas":>20}{"branches":>20}{"sem throw":>20}')
for name, columns in sorted(files.items()):
    print(f'{name:32}' + ''.join(f'{percent(x):>20}' for x in columns))
