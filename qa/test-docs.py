#!/usr/bin/env python3
"""Compiles and runs the programs of docs/en and checks its links.
Usage: test-docs.py COMPILER"""
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parent.parent
compiler = os.path.abspath(sys.argv[1])
results = []


def check(name, good, detail=''):
    results.append(good)
    print(('PASS' if good else 'FAIL')+' DOCS '+name+('' if good else '\n '+detail))


def anchors(path):
    titles = re.findall(r'^#+ (.+)$', path.read_text(), re.M)
    return {re.sub(r'[^\w\- ]', '', t.lower()).replace(' ', '-') for t in titles}


for page in sorted((ROOT/'docs/en').glob('*.md')):
    text = page.read_text()
    for i, (source, expected) in enumerate(re.findall(r'```akdlang\n(.*?)```\n(?:```output\n(.*?)```)?', text, re.S), 1):
        with tempfile.TemporaryDirectory() as d:
            (Path(d)/'p.akdl').write_text(source)
            p = subprocess.run([compiler, 'exec', 'p.akdl'], cwd=d, capture_output=True, text=True)
            check(f'{page.name} programa {i}', (p.returncode, p.stdout) == (0, expected), f'{p.returncode} {p.stdout!r} {p.stderr}\n esperado {expected!r}')
    bad = []
    for link in re.findall(r'\]\(([^)#\s]*(?:#[^)]*)?)\)', re.sub(r'(?s)```.*?```|`[^`\n]*`', '', text)):
        file, _, anchor = link.partition('#')
        if '://' in link:
            continue
        target = (page.parent/file).resolve() if file else page
        if not target.exists() or anchor and anchor not in anchors(target):
            bad.append(link)
    check(f'{page.name} links', not bad, ', '.join(bad))
check('paginas geradas em dia', subprocess.run([sys.executable, ROOT/'qa/referencia.py', '--check']).returncode == 0)
print(f'RESULTADO DOCS {sum(results)}/{len(results)}')
sys.exit(not all(results))
