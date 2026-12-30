"""Generate seven-language library and diagnostic references from the
versioned compiler/editor catalogs and reviewed library contracts. --check verifies generated pages."""
import json
from functools import lru_cache
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parent.parent
ABOUT = {
    'AKMATH': 'Mathematics', 'AKFILE': 'Files and folders', 'AKTRIX': 'Matrices and vectors', 'AKSOLVER': 'Linear systems and roots',
    'AKSTAT': 'Statistics', 'AKRAND': 'Random numbers', 'AKPROB': 'Probability', 'AKCOMPLEX': 'Complex numbers', 'AKMAG': 'Exact numbers with arbitrary precision (runtime limits apply)',
    'AKFLUX': 'Interpolation, derivatives and integrals', 'AKSTR': 'Texts and lists of texts', 'AKCONVERT': 'Conversions', 'AKFORMAT': 'Formatting',
    'AKTIME': 'Dates and time', 'AKJSON': 'JSON', 'AKCSV': 'CSV tables', 'AKSYS': 'Operating system', 'AKGEOMATH': 'Geometry', 'AKUNIT': 'Units of measurement',
    'AKPHYS': 'Physics', 'AKASTRO': 'Astronomy', 'AKOPT': 'Optimization', 'AKODE': 'Differential equations', 'AKFFT': 'Fourier transform',
    'AKSIGNAL': 'Signals and filters', 'AKPIXEL': 'Images', 'AKREGEX': 'Regular expressions', 'AKCRYPTO': 'Cryptography', 'AKDB': 'Databases', 'AKNET': 'Network and HTTP', 'AKQUALY': 'Testing and quality reports'}
catalog = json.loads((ROOT/'qa/catalog.json').read_text())
texts = json.loads((ROOT/'qa/textos.json').read_text())
cell = lambda t: t.replace('|', '\\|').replace('\n', ' ').replace('<', '&lt;').replace('](', '] (')
libs = list(dict.fromkeys(x['lib'] for x in catalog))
@lru_cache(maxsize=None)
def contract_rows(locale, lib):
    path = ROOT/'docs'/('libraries' if locale == 'pt-BR' else locale+'/libraries')/f'{lib}.md'
    rows = re.findall(r'^\| `(Fcc_\w+\([^\n]*?\))` \| ([^|]+?) \| (.*?) \|$', path.read_text(), re.M)
    expected = [(f'{x["name"]}({", ".join(x["args"])})',x["ret"]) for x in catalog if x['lib']==lib]
    assert [(sig, ret) for sig,ret,_ in rows] == expected, (locale, lib)
    return {sig: desc.replace('\\|','|') for sig,_,desc in rows}

def doc_description(locale, x):
    return contract_rows(locale,x['lib'])[f'{x["name"]}({", ".join(x["args"])})']

assert set(libs) == set(ABOUT), set(libs) ^ set(ABOUT)
page = [f'# Libraries\n\n{len(libs)} libraries, {len(catalog)} functions. Write `CALL_LIB NAME;` at the top of the file. Names of parameters are in Portuguese, as in the compiler. Consult each linked contract for limits and assumptions.\n']
page += [f'- [{lib}](#{lib.lower()}): {ABOUT[lib]}' for lib in libs]
for lib in libs:
    local_contract = ROOT/'docs/en/libraries'/f'{lib}.md'
    contract_link = (f'[Contract and limits](libraries/{lib}.md)' if local_contract.exists()
                     else f'[Contract and limits (Portuguese)](../libraries/{lib}.md)')
    page += [f'\n## {lib}\n\n{ABOUT[lib]}. {contract_link}.\n', '| Function | Returns | Description |', '|---|---|---|']
    page += [f'| `{x["name"]}({", ".join(x["args"])})` | {x["ret"]} | {cell(doc_description("en", x))} |' for x in catalog if x['lib'] == lib]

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

# Generate locale references from the same versioned API and diagnostic catalogs.
# The English page remains authoritative; localized prose cannot change signatures.
locale_order = ('en', 'pt-BR', 'es-ES', 'fr-FR', 'de-DE', 'ja-JP', 'zh-CN')
language_labels = ('🇺🇸 English', '🇧🇷 Português (Brasil)', '🇪🇸 Español',
                   '🇫🇷 Français', '🇩🇪 Deutsch', '🇯🇵 日本語', '🇨🇳 简体中文')

def selector(filename):
    return ' · '.join(f'[{label}](../{target}/{filename})'
                      for target, label in zip(locale_order, language_labels))

def navigation(content, filename):
    title, rest = content.split('\n', 1)
    return title + '\n\n' + selector(filename) + '\n' + rest

for path, content in tuple(files.items()):
    files[path] = navigation(content, path.name)

localized = json.loads((ROOT/'qa/reference-locales.json').read_text())
assert set(localized) == set(locale_order[1:])
for locale, spec in localized.items():
    about = spec['about']
    assert set(about) == set(libs), (locale, set(about) ^ set(libs))
    (libtitle, intro, contract, function, returns, description, errtitle, errintro,
     edtitle, edintro, codeword, group, remedy, comptitle, compnote,
     runtitle, runnote, idword, message, *special) = spec['strings']
    # Don't call str.format because the Markdown syntax example includes braces.
    intro = intro.replace('{libs}', str(len(libs))).replace('{functions}', str(len(catalog)))
    localpage = [f'# {libtitle}\n\n{intro}\n']
    localpage += [f'- [{lib}](#{lib.lower()}): {about[lib]}' for lib in libs]
    for lib in libs:
        local_contract = ROOT/'docs'/locale/'libraries'/f'{lib}.md'
        label = contract.split(' (', 1)[0].split('（', 1)[0]
        destination = f'libraries/{lib}.md' if local_contract.exists() else f'../libraries/{lib}.md'
        localpage += [f'\n## {lib}\n\n{about[lib]}. [{label}]({destination}).\n',
                      f'| {function} | {returns} | {description} |', '|---|---|---|']
        for x in catalog:
            if x['lib'] != lib:
                continue
            desc = doc_description(locale, x)
            assert desc, (locale, x['name'])
            localpage.append(f'| `{x["name"]}({", ".join(x["args"])})` | {x["ret"]} | {cell(desc)} |')
    def localized_text(t):
        key = re.sub(r'\\(.)', r'\1', t)
        return texts['texts'][key][locale]

    localcodes = {}
    for code, category, hint in re.findall(r"code='(AKD\d+)';category='(\w+)';hint=(?:m\.includes\([^)]*\)\?|d\.token===':'\?)?'((?:\\.|[^'\\])*)'", script):
        localcodes.setdefault(code, (localized_text(category), localized_text(hint)))
    localcodes.setdefault('AKD201', tuple(special[0:2]))
    localcodes.setdefault('AKD306', tuple(special[2:4]))
    localcodes['AKD199'] = tuple(special[4:6])
    localcodes['AKD900'] = tuple(special[6:8])
    assert set(localcodes) == set(codes), locale
    localtable = dict(line.split('\t')[:2] for line in (ROOT/f'locales/{locale}.tsv').read_text().splitlines()
                      if re.match(r'[CR]\d+\t', line))
    assert set(localtable) == set(table), (locale, set(localtable) ^ set(table))
    localerrors = [f'# {errtitle}\n\n{errintro}\n\n## {edtitle}\n\n{edintro}\n',
                   f'| {codeword} | {group} | {remedy} |', '|---|---|---|']
    localerrors += [f'| {c} | {g} | {cell(h)} |' for c, (g, h) in sorted(localcodes.items())]
    for letter, title, note in [('C', comptitle, compnote), ('R', runtitle, runnote)]:
        localerrors += [f'\n## {title}\n\n{note}\n', f'| {idword} | {message} |', '|---|---|']
        localerrors += [f'| {k} | {cell(localtable[k])} |' for k in table if k[0] == letter]
    directory = ROOT/'docs'/locale
    files[directory/'libraries.md'] = navigation('\n'.join(localpage)+'\n', 'libraries.md')
    files[directory/'errors.md'] = navigation('\n'.join(localerrors)+'\n', 'errors.md')



old = [str(p.relative_to(ROOT)) for p, t in files.items() if not p.exists() or p.read_text() != t]
if '--check' in sys.argv:
    sys.exit('desatualizado, execute python3 qa/referencia.py: '+', '.join(old) if old else 0)
for p, t in files.items():
    p.write_text(t)
print(len(catalog), 'funcoes,', len(table), 'mensagens,', len(codes), 'codigos')
