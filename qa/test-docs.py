#!/usr/bin/env python3
"""Compiles and runs localized documentation programs and checks links.
Usage: test-docs.py COMPILER"""
import os
import json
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


LOCALES = ('en', 'pt-BR', 'es-ES', 'fr-FR', 'de-DE', 'ja-JP', 'zh-CN')
# The entire public manual has the same filenames, navigation and example code.
MANUAL = ('README.md', 'akmath-logarithms.md', 'cli.md', 'debugging.md',
          'errors.md', 'first-steps.md', 'install.md', 'language.md',
          'languages.md', 'libraries.md', 'licensing.md', 'limitations.md',
          'objects.md')
example_pattern = r'```akdlang\n(.*?)```\n(?:```output\n(.*?)```)?'
full_akdl_pattern = r'```akdl\n(.*?)```\n```output\n(.*?)```'
fences = r'(?m)^```[^\n]*\n[\s\S]*?^```[ \t]*$'
LANGUAGE_LABELS = ('🇺🇸 English', '🇧🇷 Português (Brasil)', '🇪🇸 Español',
                   '🇫🇷 Français', '🇩🇪 Deutsch', '🇯🇵 日本語', '🇨🇳 简体中文')
for filename in MANUAL:
    english = ROOT/'docs/en'/filename
    canonical_fences = re.findall(fences, english.read_text())
    for locale in LOCALES:
        page = ROOT/'docs'/locale/filename
        selector = ' · '.join(
            f'[{label}](../{target}/{filename})'
            for target, label in zip(LOCALES, LANGUAGE_LABELS)
        )
        check(f'{locale}/{filename} language navigation',
              page.is_file() and selector in page.read_text().splitlines())
        check(f'{locale}/{filename} code block parity',
              page.is_file() and re.findall(fences, page.read_text()) == canonical_fences)

catalog = json.loads((ROOT/'qa/catalog.json').read_text())
libraries = sorted({x['lib'] for x in catalog})
contract_names = [f'{lib}.md' for lib in libraries] + ['README.md']
def contract_path(locale, filename):
    return ROOT/'docs'/('libraries' if locale == 'pt-BR' else locale+'/libraries')/filename

contract_pages = []
for filename in contract_names:
    canonical = contract_path('pt-BR', filename)
    canonical_fences = re.findall(fences, canonical.read_text())
    for locale in LOCALES:
        page = contract_path(locale, filename)
        selector = ' · '.join(f'[{label}]({os.path.relpath(contract_path(target, filename), page.parent)})'
                              for target, label in zip(LOCALES, LANGUAGE_LABELS))
        check(f'{locale}/libraries/{filename} language navigation',
              page.is_file() and selector in page.read_text().splitlines())
        check(f'{locale}/libraries/{filename} code block parity',
              page.is_file() and re.findall(fences, page.read_text()) == canonical_fences)
        contract_pages.append(page)

for page in sorted(set(contract_pages + [p for locale in LOCALES for p in (ROOT/'docs'/locale).glob('*.md')])):
    text = page.read_text()
    for i, (source, expected) in enumerate(re.findall(example_pattern, text, re.S) + re.findall(full_akdl_pattern, text, re.S), 1):
        with tempfile.TemporaryDirectory() as d:
            (Path(d)/'p.akdl').write_text(source)
            p = subprocess.run([compiler, 'exec', 'p.akdl'], cwd=d, capture_output=True, text=True)
            check(f'{page.parent.name}/{page.name} program {i}', (p.returncode, p.stdout) == (0, expected), f'{p.returncode} {p.stdout!r} {p.stderr}\n esperado {expected!r}')
    bad = []
    for link in re.findall(r'\]\(([^)#\s]*(?:#[^)]*)?)\)', re.sub(r'(?s)```.*?```|`[^`\n]*`', '', text)):
        file, _, anchor = link.partition('#')
        if '://' in link:
            continue
        target = (page.parent/file).resolve() if file else page
        if not target.exists() or anchor and anchor not in anchors(target):
            bad.append(link)
    check(f'{page.parent.name}/{page.name} links', not bad, ', '.join(bad))
# Worked-example coverage is separate from API contract coverage.
coverage = json.loads((ROOT/'qa/function-example-coverage.json').read_text())['functions']
check('worked-example matrix matches API registry',
      [(x['library'], x['name']) for x in coverage] ==
      [(x['lib'], x['name']) for x in catalog])
for lib in libraries:
    names = [x['name'] for x in coverage
             if x['library'] == lib and x['worked_example'] == 'written']
    if not names:
        continue
    for locale in LOCALES:
        path = contract_path(locale, lib+'.md')
        text = path.read_text()
        sections = re.split(r'(?m)^### (Fcc_\w+)[ \t]*$', text)
        documented = {}
        for i in range(1, len(sections), 2):
            name, section = sections[i:i+2]
            examples = re.findall(example_pattern, section, re.S)
            if examples and examples[0][1]:
                documented[name] = examples
        check(f'{locale}/{lib} worked examples',
              set(documented) >= set(names)
              and all(len(documented[n]) == 1 and re.search(r'\b'+re.escape(n)+r'\(', documented[n][0][0])
                      for n in names if n in documented),
              str(sorted(set(names)-set(documented))))

check('paginas geradas em dia', subprocess.run([sys.executable, ROOT/'qa/referencia.py', '--check']).returncode == 0)
print(f'RESULTADO DOCS {sum(results)}/{len(results)}')
sys.exit(not all(results))
