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
# Parse each complete fenced block before pairing code and output. A bare
# historical akdl snippet must never consume a later example's closing fence
# or output. The previous cross-fence regex did exactly that.
fenced_block = re.compile(r'^```([^\n]*)\n(.*?)^```[ \t]*$', re.M | re.S)


def executable_examples(text):
    blocks = list(fenced_block.finditer(text))
    for i, block in enumerate(blocks):
        language, source = block.groups()
        if language not in ('akdlang', 'akdl'):
            continue
        following = blocks[i+1] if i+1 < len(blocks) else None
        expected = None
        if (following is not None and following.group(1) == 'output'
                and not text[block.end():following.start()].strip()):
            expected = following.group(2)
        # akdlang explicitly marks an executable example (possibly silent).
        # Legacy akdl snippets are executable only with adjacent output.
        if language == 'akdlang' or expected is not None:
            yield source, expected if expected is not None else ''


fixture = (
    '```akdl\nlegacy snippet\n```\n\nProse\n\n'
    '```akdlang\nfirst program\n```\n```output\nfirst result\n```\n\n'
    '```akdl\nsecond program\n```\n```output\nsecond result\n```\n\n'
    '```akdlang\nsilent program\n```\n'
)
check('fenced example parser regression',
      list(executable_examples(fixture)) ==
      [('first program\n', 'first result\n'),
       ('second program\n', 'second result\n'), ('silent program\n', '')])
fences = r'(?m)^```[^\n]*\n[\s\S]*?^```[ \t]*$'
LANGUAGE_LABELS = ('🇺🇸 English', '🇧🇷 Português (Brasil)', '🇪🇸 Español',
                   '🇫🇷 Français', '🇩🇪 Deutsch', '🇯🇵 日本語', '🇨🇳 简体中文')
# The repository landing page has equivalent localized editions; manual
# language navigation remains separate and must not skip the project overview.
root_pages = ('README.md',) + tuple(f'README.{locale}.md' for locale in LOCALES[1:])
root_selector = ' · '.join(f'[{label}]({filename})'
                           for filename, label in zip(root_pages, LANGUAGE_LABELS))
root_intro = (ROOT/'README.md').read_text().split('\n## About', 1)[0]
check('landing page generic documentation label',
      '[Documentation](docs/en/README.md)' in root_intro
      and '[Documentation (English)]' not in root_intro)
root_fences = re.findall(fences, (ROOT/'README.md').read_text())
root_headings = re.findall(r'^## .+$', (ROOT/'README.md').read_text(), re.M)
for locale, filename in zip(LOCALES, root_pages):
    page = ROOT/filename
    text = page.read_text()
    prefix = text.split('\n## ', 1)[0]
    check(f'{locale} project landing selector',
          root_selector in prefix.splitlines()
          and all((ROOT/target).is_file() for target in root_pages)
          and f'](docs/{locale}/README.md)' in prefix)
    check(f'{locale} project landing section and code parity',
          len(re.findall(r'^## .+$', text, re.M)) == len(root_headings)
          and re.findall(fences, text) == root_fences
          and '`1.414214`' in text)
    bad = []
    for link in re.findall(r'\]\(([^)#\s]*(?:#[^)]*)?)\)',
                           re.sub(r'(?s)```.*?```|`[^`\n]*`', '', text)):
        file, _, anchor = link.partition('#')
        if '://' in link:
            continue
        target = (page.parent/file).resolve() if file else page
        if not target.exists() or anchor and anchor not in anchors(target):
            bad.append(link)
    check(f'{locale} project landing links', not bad, ', '.join(bad))
    for source, _ in executable_examples(text):
        with tempfile.TemporaryDirectory() as d:
            (Path(d)/'p.akdl').write_text(source)
            p = subprocess.run([compiler, 'exec', 'p.akdl'], cwd=d,
                               capture_output=True, text=True)
            check(f'{locale} project landing program',
                  (p.returncode, p.stdout) == (0, '1.414214\n'), p.stderr)
# Public project example and application pages have locale-specific editions.
shared_selector = ' · '.join(f'[{label}]({filename})'
                             for filename, label in zip(root_pages, LANGUAGE_LABELS))
for directory in ('examples', 'applications', 'extension'):
    original = (ROOT/directory/'README.md').read_text()
    canonical_fences = re.findall(fences, original)
    for locale, filename in zip(LOCALES, root_pages):
        page = ROOT/directory/filename
        text = page.read_text()
        check(f'{locale}/{directory} public page and code parity',
              shared_selector in text.splitlines()
              and re.findall(fences, text) == canonical_fences)
        root_landing = (ROOT/filename).read_text()
        manual_landing = (ROOT/'docs'/locale/'README.md').read_text()
        check(f'{locale}/{directory} public page local navigation',
              f']({directory}/{filename})' in root_landing
              and f'](../../{directory}/{filename})' in manual_landing)
        bad = []
        for link in re.findall(r'\]\(([^)#\s]*(?:#[^)]*)?)\)',
                               re.sub(r'(?s)```.*?```|`[^`\n]*`', '', text)):
            file, _, anchor = link.partition('#')
            if '://' in link:
                continue
            target = (page.parent/file).resolve() if file else page
            if not target.exists() or anchor and anchor not in anchors(target):
                bad.append(link)
        check(f'{locale}/{directory} public page links', not bad, ', '.join(bad))
# Shared public release and ecosystem documents preserve commands and structure.
for stem in ('RELEASE-1.0.0-alpha.2', 'ECOSYSTEM'):
    filenames = (f'{stem}.md',) + tuple(f'{stem}.{locale}.md' for locale in LOCALES[1:])
    selector = ' · '.join(f'[{label}]({filename})'
                          for filename, label in zip(filenames, LANGUAGE_LABELS))
    canonical = (ROOT/'docs'/filenames[0]).read_text()
    for locale, filename, root_filename in zip(LOCALES, filenames, root_pages):
        page = ROOT/'docs'/filename
        text = page.read_text()
        check(f'{locale}/{stem} public page parity',
              selector in text.splitlines()
              and re.findall(fences, text) == re.findall(fences, canonical)
              and re.findall(r'\x60([^\x60\n]+)\x60', text) == re.findall(r'\x60([^\x60\n]+)\x60', canonical)
              and len(re.findall(r'^## .+
    local_contract = '../libraries/README.md' if locale == 'pt-BR' else 'libraries/README.md'
    required_links = ('install.md', 'first-steps.md', 'language.md', 'cli.md',
                      'libraries.md', local_contract, 'debugging.md', 'errors.md', 'languages.md',
                      'objects.md', 'limitations.md', 'licensing.md')
    check(f'{locale} landing page local navigation',
          all(f']({target})' in landing and (ROOT/'docs'/locale/target).is_file()
              for target in required_links))
    pilot = (ROOT/'docs'/locale/'akmath-logarithms.md').read_text()
    localized_contract = '../libraries/AKMATH.md' if locale == 'pt-BR' else 'libraries/AKMATH.md'
    check(f'{locale} logarithms local links',
          '](libraries.md#akmath)' in pilot and f']({localized_contract})' in pilot
          and (ROOT/'docs'/locale/localized_contract).is_file())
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
    for i, (source, expected) in enumerate(list(executable_examples(text)), 1):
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
# Numerical libraries use GitHub display math, identical across locales.
# A worked formula is required even when the code and output already agree.
math_libraries = {
    'AKMATH', 'AKMAG', 'AKCOMPLEX', 'AKPROB', 'AKSTAT', 'AKRAND',
    'AKTRIX', 'AKSOLVER', 'AKFLUX', 'AKGEOMATH', 'AKUNIT', 'AKPHYS',
    'AKASTRO', 'AKOPT', 'AKODE', 'AKFFT'
}
display_math = re.compile(r'(?ms)^\$\$[ \t]*\n(.+?)\n\$\$[ \t]*$')
for lib in libraries:
    names = [x['name'] for x in coverage
             if x['library'] == lib and x['worked_example'] == 'written']
    if not names:
        continue
    canonical = None
    canonical_math = None
    for locale in LOCALES:
        path = contract_path(locale, lib+'.md')
        text = path.read_text()
        sections = re.split(r'(?m)^### (Fcc_\w+)[ \t]*$', text)
        documented = {}
        mathematical = {}
        for i in range(1, len(sections), 2):
            name, section = sections[i:i+2]
            examples = list(executable_examples(section))
            mathematical[name] = display_math.findall(section)
            if examples and examples[0][1]:
                documented[name] = examples
        check(f'{locale}/{lib} worked examples',
              set(documented) >= set(names)
              and all(len(documented[n]) == 1 and re.search(r'\b'+re.escape(n)+r'\(', documented[n][0][0])
                      for n in names if n in documented),
              str(sorted(set(names)-set(documented))))
        selected = {n: documented.get(n) for n in names}
        math_selected = {n: mathematical.get(n, []) for n in names}
        if lib in math_libraries:
            check(f'{locale}/{lib} mathematical notation',
                  all(len(v) == 1 and v[0].strip() for v in math_selected.values()),
                  str([n for n, v in math_selected.items() if len(v) != 1 or not v[0].strip()]))
        if locale == 'en':
            canonical = selected
            canonical_math = math_selected
        else:
            check(f'{locale}/{lib} formula parity', math_selected == canonical_math,
                  str([n for n in names if math_selected[n] != canonical_math[n]]))
            check(f'{locale}/{lib} example code and output parity',
                  selected == canonical,
                  str([n for n in names if selected[n] != canonical[n]]))

check('paginas geradas em dia', subprocess.run([sys.executable, ROOT/'qa/referencia.py', '--check']).returncode == 0)
print(f'RESULTADO DOCS {sum(results)}/{len(results)}')
sys.exit(not all(results))
, text, re.M)) == len(re.findall(r'^## .+
    local_contract = '../libraries/README.md' if locale == 'pt-BR' else 'libraries/README.md'
    required_links = ('install.md', 'first-steps.md', 'language.md', 'cli.md',
                      'libraries.md', local_contract, 'debugging.md', 'errors.md', 'languages.md',
                      'objects.md', 'limitations.md', 'licensing.md')
    check(f'{locale} landing page local navigation',
          all(f']({target})' in landing and (ROOT/'docs'/locale/target).is_file()
              for target in required_links))
    pilot = (ROOT/'docs'/locale/'akmath-logarithms.md').read_text()
    localized_contract = '../libraries/AKMATH.md' if locale == 'pt-BR' else 'libraries/AKMATH.md'
    check(f'{locale} logarithms local links',
          '](libraries.md#akmath)' in pilot and f']({localized_contract})' in pilot
          and (ROOT/'docs'/locale/localized_contract).is_file())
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
    for i, (source, expected) in enumerate(list(executable_examples(text)), 1):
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
# Numerical libraries use GitHub display math, identical across locales.
# A worked formula is required even when the code and output already agree.
math_libraries = {
    'AKMATH', 'AKMAG', 'AKCOMPLEX', 'AKPROB', 'AKSTAT', 'AKRAND',
    'AKTRIX', 'AKSOLVER', 'AKFLUX', 'AKGEOMATH', 'AKUNIT', 'AKPHYS',
    'AKASTRO', 'AKOPT', 'AKODE', 'AKFFT'
}
display_math = re.compile(r'(?ms)^\$\$[ \t]*\n(.+?)\n\$\$[ \t]*$')
for lib in libraries:
    names = [x['name'] for x in coverage
             if x['library'] == lib and x['worked_example'] == 'written']
    if not names:
        continue
    canonical = None
    canonical_math = None
    for locale in LOCALES:
        path = contract_path(locale, lib+'.md')
        text = path.read_text()
        sections = re.split(r'(?m)^### (Fcc_\w+)[ \t]*$', text)
        documented = {}
        mathematical = {}
        for i in range(1, len(sections), 2):
            name, section = sections[i:i+2]
            examples = list(executable_examples(section))
            mathematical[name] = display_math.findall(section)
            if examples and examples[0][1]:
                documented[name] = examples
        check(f'{locale}/{lib} worked examples',
              set(documented) >= set(names)
              and all(len(documented[n]) == 1 and re.search(r'\b'+re.escape(n)+r'\(', documented[n][0][0])
                      for n in names if n in documented),
              str(sorted(set(names)-set(documented))))
        selected = {n: documented.get(n) for n in names}
        math_selected = {n: mathematical.get(n, []) for n in names}
        if lib in math_libraries:
            check(f'{locale}/{lib} mathematical notation',
                  all(len(v) == 1 and v[0].strip() for v in math_selected.values()),
                  str([n for n, v in math_selected.items() if len(v) != 1 or not v[0].strip()]))
        if locale == 'en':
            canonical = selected
            canonical_math = math_selected
        else:
            check(f'{locale}/{lib} formula parity', math_selected == canonical_math,
                  str([n for n in names if math_selected[n] != canonical_math[n]]))
            check(f'{locale}/{lib} example code and output parity',
                  selected == canonical,
                  str([n for n in names if selected[n] != canonical[n]]))

check('paginas geradas em dia', subprocess.run([sys.executable, ROOT/'qa/referencia.py', '--check']).returncode == 0)
print(f'RESULTADO DOCS {sum(results)}/{len(results)}')
sys.exit(not all(results))
, canonical, re.M))
              and len(re.findall(r'^\|', text, re.M)) == len(re.findall(r'^\|', canonical, re.M)))
        check(f'{locale}/{stem} local navigation',
              f'](../{filename})' in (ROOT/'docs'/locale/'README.md').read_text()
              and (stem != 'ECOSYSTEM' or f'](docs/{filename})' in (ROOT/root_filename).read_text())
        bad = []
        for link in re.findall(r'\]\(([^)#\s]*(?:#[^)]*)?)\)', text):
            file, _, anchor = link.partition('#')
            if '://' in link:
                continue
            target = (page.parent/file).resolve() if file else page
            if not target.exists() or anchor and anchor not in anchors(target):
                bad.append(link)
        check(f'{locale}/{stem} public page links', not bad, ', '.join(bad))
for locale in LOCALES:
    landing = (ROOT/'docs'/locale/'README.md').read_text()
    local_contract = '../libraries/README.md' if locale == 'pt-BR' else 'libraries/README.md'
    required_links = ('install.md', 'first-steps.md', 'language.md', 'cli.md',
                      'libraries.md', local_contract, 'debugging.md', 'errors.md', 'languages.md',
                      'objects.md', 'limitations.md', 'licensing.md')
    check(f'{locale} landing page local navigation',
          all(f']({target})' in landing and (ROOT/'docs'/locale/target).is_file()
              for target in required_links))
    pilot = (ROOT/'docs'/locale/'akmath-logarithms.md').read_text()
    localized_contract = '../libraries/AKMATH.md' if locale == 'pt-BR' else 'libraries/AKMATH.md'
    check(f'{locale} logarithms local links',
          '](libraries.md#akmath)' in pilot and f']({localized_contract})' in pilot
          and (ROOT/'docs'/locale/localized_contract).is_file())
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
    for i, (source, expected) in enumerate(list(executable_examples(text)), 1):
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
# Numerical libraries use GitHub display math, identical across locales.
# A worked formula is required even when the code and output already agree.
math_libraries = {
    'AKMATH', 'AKMAG', 'AKCOMPLEX', 'AKPROB', 'AKSTAT', 'AKRAND',
    'AKTRIX', 'AKSOLVER', 'AKFLUX', 'AKGEOMATH', 'AKUNIT', 'AKPHYS',
    'AKASTRO', 'AKOPT', 'AKODE', 'AKFFT'
}
display_math = re.compile(r'(?ms)^\$\$[ \t]*\n(.+?)\n\$\$[ \t]*$')
for lib in libraries:
    names = [x['name'] for x in coverage
             if x['library'] == lib and x['worked_example'] == 'written']
    if not names:
        continue
    canonical = None
    canonical_math = None
    for locale in LOCALES:
        path = contract_path(locale, lib+'.md')
        text = path.read_text()
        sections = re.split(r'(?m)^### (Fcc_\w+)[ \t]*$', text)
        documented = {}
        mathematical = {}
        for i in range(1, len(sections), 2):
            name, section = sections[i:i+2]
            examples = list(executable_examples(section))
            mathematical[name] = display_math.findall(section)
            if examples and examples[0][1]:
                documented[name] = examples
        check(f'{locale}/{lib} worked examples',
              set(documented) >= set(names)
              and all(len(documented[n]) == 1 and re.search(r'\b'+re.escape(n)+r'\(', documented[n][0][0])
                      for n in names if n in documented),
              str(sorted(set(names)-set(documented))))
        selected = {n: documented.get(n) for n in names}
        math_selected = {n: mathematical.get(n, []) for n in names}
        if lib in math_libraries:
            check(f'{locale}/{lib} mathematical notation',
                  all(len(v) == 1 and v[0].strip() for v in math_selected.values()),
                  str([n for n, v in math_selected.items() if len(v) != 1 or not v[0].strip()]))
        if locale == 'en':
            canonical = selected
            canonical_math = math_selected
        else:
            check(f'{locale}/{lib} formula parity', math_selected == canonical_math,
                  str([n for n in names if math_selected[n] != canonical_math[n]]))
            check(f'{locale}/{lib} example code and output parity',
                  selected == canonical,
                  str([n for n in names if selected[n] != canonical[n]]))

check('paginas geradas em dia', subprocess.run([sys.executable, ROOT/'qa/referencia.py', '--check']).returncode == 0)
print(f'RESULTADO DOCS {sum(results)}/{len(results)}')
sys.exit(not all(results))
