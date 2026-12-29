"""Writes the headers with the messages of the compiler and of the runtime and
the catalog of the editor, from the texts in this folder. With --check, only
tells what is wrong: files out of date, a message of the source code that is
not here, an incomplete language or a translation with other parameters.

mensagens.tsv has the stable identifier and the reference text, as it is in
the source code. Each language has a file with the same identifiers. To add a
message, give it the next free number. An identifier is never reused.
--new lists the messages of the source code that have no identifier yet."""
import json
from pathlib import Path
import re
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
LANGUAGES = {'en-US': 'English', 'pt-BR': 'Português (Brasil)', 'es-ES': 'Español', 'fr-FR': 'Français', 'de-DE': 'Deutsch', 'ja-JP': '日本語', 'zh-CN': '简体中文'}
COMPILER = ['akdlangc.cpp', *sorted(str(p.relative_to(ROOT)) for p in (ROOT/'compiler').rglob('*')
                                     if p.suffix in ('.cpp', '.hpp'))]
PARTS = {'C': ('compilador', COMPILER), 'R': ('runtime', ['runtime.c', 'runtime_native.c', *sorted(str(p.relative_to(ROOT)) for p in (ROOT/'libraries').glob('*.c'))])}
# Literals that are not messages: other languages, formats and data.
OTHER = re.compile(r'\\n|\\t|^(?:SELECT|START|SET|AKD_|AK_|unsigned|const |host | host|lib\w+\.so|akdlangc |akdlang |akdLang SE |Standard Edition$|\.symver|INTERPLIN|Lagrange workspace|Gauss-Seidel $|Jacobi $|ASSERT falhou: $|\{"ping"|Mem\w+:)')
SINGLE = {'convergiu', 'estagnacao', 'otimização', 'estatística', 'TCP, UDP, DNS, HTTP e HTTPS'}
SPECIFIER = re.compile(r'%(\d+\$)?[-+0 #]*(?:\*|\d+)?(?:\.(?:\*|\d+))?(?:hh|h|ll|l|z|j)?([a-zA-Z%])')


def read(name):
    rows = {}
    for number, line in enumerate((HERE/f'{name}.tsv').read_text(encoding='utf-8').splitlines(), 1):
        key, tab, text = line.partition('\t')
        if not re.fullmatch(r'[A-Z]\d{3}', key) or not text or key in rows:
            raise SystemExit(f'{name}.tsv, linha {number}: identificador ou texto invalido: {line[:60]}')
        rows[key] = text
    return rows


def literals(source):
    """The text of each literal of C or C++, joining those in sequence."""
    token = re.compile(r'//[^\n]*|/\*.*?\*/|\'(?:\\.|[^\'\\])*\'|"((?:\\.|[^"\\])*)"|PRI[du]64|\s+|#[^\n]*|.', re.S)
    current = None
    for m in token.finditer(source):
        if m[1] is not None:
            current = (current or '')+m[1]
        elif m[0].startswith('PRI') and current is not None:
            current += 'l'+m[0][3]
        elif not m[0].isspace() and not m[0].startswith(('//', '/*')):
            if current:
                yield current.replace('\\"', '"').replace('\\\\', '\\')
            current = None


def found(part):
    texts = {}
    for file in PARTS[part][1]:
        for text in literals((ROOT/file).read_text(encoding='utf-8')):
            if part == 'R' and text.startswith('AK') and ': ' in text:
                text = text.split(': ', 1)[1]
            words = re.sub(r'%[\w.*]+|\{\d\}', '', text)
            if (text in SINGLE or re.search(r'\w[ :]|[ :]\w', words) and re.search(r'[a-zà-ú]{3}', words)) and not OTHER.search(text):
                texts.setdefault(text, file)
    return texts


def parameters(key, text):
    """What the program fills in: {0} in the compiler, which may be repeated,
    and %s in the runtime. %1$s and %s may both be used, never mixed."""
    if key[0] == 'C':
        return set(re.findall(r'\{\d\}', text))
    c = sorted((m[1] or f'{i}$', m[0].replace(m[1] or '', '', 1)) for i, m in enumerate((x for x in SPECIFIER.finditer(text) if x[2] != '%'), 1))
    return c


def quoted(text):
    return json.dumps(text, ensure_ascii=False).replace('%ld', '%" PRId64 "').replace('%lu', '%" PRIu64 "')


def header(part, name, base, languages):
    lines = [f'/* Written by locales/gerar.py. Do not edit. */', f'static const CatalogMessage {"compiler" if part == "C" else "runtime"}_messages[]={{']
    for key, source in sorted(((k, v) for k, v in base.items() if k[0] == part), key=lambda x: x[1].replace('%ld', '%ld').encode()):
        lines.append('{'+quoted(source)+f',"{key}",{{'+','.join(quoted(texts[key]) if key in texts else '0' for texts in languages.values())+'}},')
    return '\n'.join(lines+['};', ''])


def main():
    base = read('mensagens')
    languages = {code: read(code) for code in LANGUAGES}
    problems = []
    for part in PARTS:
        known = {v for k, v in base.items() if k[0] == part}
        used = found(part)
        if '--new' in sys.argv:
            last = max([int(k[1:]) for k in base if k[0] == part], default=0)
            for i, text in enumerate((x for x in used if x not in known), last+1):
                print(f'{part}{i:03}\t{text}')
        problems += [f'sem identificador: {text}  ({used[text]})' for text in used if text not in known]
        problems += [f'nao esta mais no codigo: {text}' for text in known if text not in used]
    if '--new' in sys.argv:
        return
    if len(set((k[0], v) for k, v in base.items())) != len(base):
        problems.append('texto repetido em mensagens.tsv')
    for code, texts in languages.items():
        problems += [f'{code}: falta {k} {base[k][:60]}' for k in base if k not in texts]
        problems += [f'{code}: {k} nao existe' for k in texts if k not in base]
        problems += [f'{code}: parametros de {k}: {base[k]} | {texts[k]}' for k in base if k in texts and parameters(k, base[k]) != parameters(k, texts[k])]
    files = {ROOT/f'locales/{name}-mensagens.h': header(part, name, base, languages) for part, (name, _) in PARTS.items()}
    if '--check' in sys.argv:
        problems += [f'desatualizado: {p.relative_to(ROOT)}' for p, text in files.items() if not p.exists() or p.read_text(encoding='utf-8') != text]
    else:
        for p, text in files.items():
            p.write_text(text, encoding='utf-8')
    print('\n'.join(problems) or f'{len(base)} mensagens em {len(languages)} idiomas')
    sys.exit(bool(problems))


if __name__ == '__main__':
    main()
