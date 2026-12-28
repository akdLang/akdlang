"""Writes qa/textos.json, the texts of the editor, from editor.txt and
funcoes.txt. With --check, only tells what is wrong: file out of date, a
missing language, other parameters, or a text of the editor without an entry."""
import json
from pathlib import Path
import re
import sys

HERE = Path(__file__).resolve().parent
QA = HERE.parent/'qa'
CODES = ['en-US', 'pt-BR', 'es-ES', 'fr-FR', 'de-DE', 'ja-JP', 'zh-CN']


def rows(name):
    return [line.split('|') for line in (HERE/name).read_text().splitlines() if line and line[0] != '#']


problems, texts, functions = [], {}, {}
places = lambda t: sorted(set(re.findall(r'\{\d\}', t)))
seen = set()
for key, reference, *translations in rows('editor.txt'):
    line = lambda t: t.replace('\\n', '\n') if '{0}\\n' in t or t.endswith('\\n') else t
    if key in seen or len(translations) != len(CODES) or not all(translations):
        problems.append(f'{key}: repetido ou incompleto')
    problems += [f'{key} {c}: parametros' for c, t in zip(CODES, translations) if places(t) != places(reference)]
    seen.add(key)
    texts[line(reference)] = {'id': key, **{c: line(t) for c, t in zip(CODES, translations)}}
for name, *translations in rows('funcoes.txt'):
    if len(translations) != len(CODES)-1 or not all(translations):
        problems.append(f'{name}: incompleto')
    functions['Fcc_'+name] = dict(zip([c for c in CODES if c != 'pt-BR'], translations))
catalog = json.loads((QA/'catalog.json').read_text())
problems += [f'{x["name"]}: sem descricao' for x in catalog if x['name'] not in functions or not x.get('description')]
problems += [f'{n}: nao esta em catalog.json' for n in functions.keys()-{x['name'] for x in catalog}]
source = ''.join((QA/f).read_text() for f in ['diagnostics.js', 'intellisense.js', 'debugger.js'])+(HERE.parent/'vscode/extension.js').read_text()
for quote, text in re.findall(r"""\bsay\((['"`])((?:\\.|(?!\1).)*)\1""", source):
    plain = text.replace('\\n', '\n').replace("\\'", "'")
    if plain not in texts and plain.replace('\\"', '"') not in texts:
        problems.append('sem entrada em editor.txt: '+text)
# The hints and categories of explain() pass through say() in one place.
explain = re.search(r'(?s)function explain.*?function suggestedFix', (QA/'diagnostics.js').read_text())[0]
for text in re.findall(r"(?:hint=|category=|[?:])'((?:\\.|[^'\\])*)'", explain):
    plain = re.sub(r"\\(.)", r'\1', text)
    if (text[0].isupper() and ' ' in text or f"category='{text}'" in explain) and plain not in texts:
        problems.append('sem entrada em editor.txt: '+plain)
out = json.dumps({'texts': texts, 'functions': functions}, ensure_ascii=False, indent=1)+'\n'
if '--check' in sys.argv:
    if not (QA/'textos.json').exists() or (QA/'textos.json').read_text() != out:
        problems.append('desatualizado, execute python3 localization/editor.py')
else:
    (QA/'textos.json').write_text(out)
print('\n'.join(problems) or f'{len(texts)} textos e {len(functions)} funcoes em {len(CODES)} idiomas')
sys.exit(bool(problems))
