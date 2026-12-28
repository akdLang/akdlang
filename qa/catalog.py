"""Writes in qa/catalog.json the functions of libraries/*.def, which the
compiler also reads, and in docs/bibliotecas the table of each library. The
other entries stay as they are. With --check, only tells whether the files are
up to date."""
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
TYPES = dict(zip('IDSHMVCBQbycvid', 'Int Double Str File Matrix Vector Complex BigInt BigRat Bool Byte Char VOID Int[] Double[]'.split()))
TYPES |= {str(i): x for i, x in enumerate(['FBACK Double(Double)', 'FBACK Double(Double, Double)', 'FBACK Double(Vector)', 'FBACK Vector(Vector)', 'FBACK Vector(Double, Vector)', 'FBACK Bool()'], 1)}
TYPES |= {letter: name for name, letter in re.findall(r"^OBJETO\((\w+),'(.)'", (ROOT/'libraries/tipos.def').read_text(), re.M)}


def table():
    """Library, name, C function, result, arguments with names, description."""
    for file in ('libs.def', 'libs_nativas.def'):
        for lib, name, function, rest in re.findall(r'^AK\((\w+),(\w+),(\w+),(.*)\)$', (ROOT/'libraries'/file).read_text(), re.M):
            ret, args, params, description = json.loads(f'[{rest}]')
            names = [x.strip() for x in params.split(',')] if params else []
            assert len(names) == len(args), name
            yield lib, 'Fcc_'+name, function, TYPES[ret], [f'{TYPES[x]} {y}' for x, y in zip(args, names)], description


if __name__ == '__main__':
    path = ROOT/'qa/catalog.json'
    current = json.loads(path.read_text())
    rows = [dict(name=name, lib=lib, ret=ret, args=args, description=description) for lib, name, _, ret, args, description in table()]
    names = {x['name'] for x in rows}
    # The table is one block at the end, so what is before it was there before.
    wanted = [x for x in current if x['name'] not in names]+rows
    files = {path: json.dumps(wanted, ensure_ascii=False, indent=2)+'\n'}
    text = json.loads((ROOT/'qa/textos.json').read_text())['functions']
    for lib in sorted({x['lib'] for x in wanted}):
        page = ROOT/f'docs/libraries/{lib}.md'
        lines = ['| Function | Returns | Description |', '|---|---|---|']
        for x in wanted:
            if x['lib'] == lib:
                lines.append(f'| `{x["name"]}({", ".join(x["args"])})` | {x["ret"]} | {text[x["name"]]["en-US"].replace(chr(124), chr(92)+chr(124))} |')
        files[page] = re.sub(r'(?s)(<!-- funcoes -->\n).*(<!-- fim -->)', lambda m: m[1]+'\n'.join(lines)+'\n'+m[2], page.read_text())
    old = [str(p.relative_to(ROOT)) for p, text in files.items() if p.read_text() != text]
    if '--check' in sys.argv:
        sys.exit('desatualizado, execute python3 qa/catalog.py: '+', '.join(old) if old else 0)
    for file, text in files.items():
        file.write_text(text)
