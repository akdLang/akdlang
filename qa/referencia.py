"""Writes docs/en/libraries.md and docs/en/errors.md from the data of the
compiler and of the editor. With --check, only tells whether they are up to date."""
import json
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parent.parent
ABOUT = {
    'AKMATH': 'Mathematics', 'AKFILE': 'Files and folders', 'AKTRIX': 'Matrices and vectors', 'AKSOLVER': 'Linear systems and roots',
    'AKSTAT': 'Statistics', 'AKRAND': 'Random numbers', 'AKPROB': 'Probability', 'AKCOMPLEX': 'Complex numbers', 'AKMAG': 'Exact integers and fractions',
    'AKFLUX': 'Interpolation, derivatives and integrals', 'AKSTR': 'Texts and lists of texts', 'AKCONVERT': 'Conversions', 'AKFORMAT': 'Formatting',
    'AKTIME': 'Dates and time', 'AKJSON': 'JSON', 'AKCSV': 'CSV tables', 'AKSYS': 'Operating system', 'AKGEOMATH': 'Geometry', 'AKUNIT': 'Units of measurement',
    'AKPHYS': 'Physics', 'AKASTRO': 'Astronomy', 'AKOPT': 'Optimization', 'AKODE': 'Differential equations', 'AKFFT': 'Fourier transform',
    'AKSIGNAL': 'Signals and filters', 'AKPIXEL': 'Images', 'AKREGEX': 'Regular expressions', 'AKCRYPTO': 'Cryptography', 'AKDB': 'Databases', 'AKNET': 'Network and HTTP', 'AKQUALY': 'Testing and quality reports'}
catalog = json.loads((ROOT/'qa/catalog.json').read_text())
texts = json.loads((ROOT/'qa/textos.json').read_text())
cell = lambda t: t.replace('|', '\\|').replace('\n', ' ').replace('<', '&lt;')
libs = list(dict.fromkeys(x['lib'] for x in catalog))
assert set(libs) == set(ABOUT), set(libs) ^ set(ABOUT)
page = [f'# Libraries\n\n{len(libs)} libraries, {len(catalog)} functions. Write `CALL_LIB NAME;` at the top of the file. Names of parameters are in Portuguese, as in the compiler. The Portuguese page of each library has its limits and hypotheses.\n']
page += [f'- [{lib}](#{lib.lower()}): {ABOUT[lib]}' for lib in libs]
for lib in libs:
    page += [f'\n## {lib}\n\n{ABOUT[lib]}. [Contract and limits](../libraries/{lib}.md) (in Portuguese).\n', '| Function | Returns | Description |', '|---|---|---|']
    page += [f'| `{x["name"]}({", ".join(x["args"])})` | {x["ret"]} | {cell(texts["functions"][x["name"]]["en-US"])} |' for x in catalog if x['lib'] == lib]

script = (ROOT/'qa/diagnostics.js').read_text()
say = lambda t: texts['texts'].get(re.sub(r'\\(.)', r'\1', t), {}).get('en-US')
codes = {}
for code, category, hint in re.findall(r"code='(AKD\d+)';category='(\w+)';hint=(?:m\.includes\([^)]*\)\?|d\.token===':'\?)?'((?:\\.|[^'\\])*)'", script):
    codes.setdefault(code, (say(category), say(hint)))
codes.setdefault('AKD201', ('Syntax', 'Something expected by the grammar is missing. The message names it.'))
codes.setdefault('AKD306', ('Library', 'The library does not exist. `akdlangc --libs` lists them.'))
codes['AKD199'] = ('Compilation', 'Any other compilation error.')
codes['AKD900'] = ('Editor', 'The compiler could not be run.')
known = set(re.findall(r'AKD\d{3}', script))
assert known <= set(codes), known-set(codes)
table = dict(line.split('\t')[:2] for line in (ROOT/'locales/en-US.tsv').read_text().splitlines() if re.match(r'[CR]\d+\t', line))
errors = ['# Errors and messages\n\nThis page is generated from the message catalogs.\n\n## Codes of the editor\n\nThe extension groups the compilation errors under these codes.\n', '| Code | Group | What to do |', '|---|---|---|']
errors += [f'| {c} | {g} | {cell(h)} |' for c, (g, h) in sorted(codes.items())]
for letter, title, note in [('C', 'Compiler', 'Exit code 1. `{0}` is replaced by a name of your program. The identifier is in the field `id` of `AKD_DIAG`.'),
                            ('R', 'Running program and libraries', 'Exit code 2 when the message stops the program. The others are returned by functions such as `Fcc_FILEERR()`. Specifiers such as `%s` and `%d` are replaced by values.')]:
    errors += [f'\n## {title}\n\n{note}\n', '| Id | Message |', '|---|---|']
    errors += [f'| {k} | {cell(v)} |' for k, v in table.items() if k[0] == letter]
files = {ROOT/'docs/en/libraries.md': '\n'.join(page)+'\n', ROOT/'docs/en/errors.md': '\n'.join(errors)+'\n'}
old = [p.name for p, t in files.items() if not p.exists() or p.read_text() != t]
if '--check' in sys.argv:
    sys.exit('desatualizado, execute python3 qa/referencia.py: '+', '.join(old) if old else 0)
for p, t in files.items():
    p.write_text(t)
print(len(catalog), 'funcoes,', len(table), 'mensagens,', len(codes), 'codigos')
