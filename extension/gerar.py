"""Writes the extension: package.json and its texts, the grammar and the
modules shared with the tests. Usage: gerar.py FOLDER. The words come from the
same lists that complete the code, so nothing is written twice."""
import json
from pathlib import Path
import re
import shutil
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
QA = ROOT/'qa'
out = Path(sys.argv[1])
version = re.search(r'"(\d+\.\d+\.\d+)(?:-(\w+)\.(\d+))?"', (ROOT/'versao.h').read_text())
# The gallery has no "-alpha.1". The number of the preview goes to the patch.
number = version[1] if not version[2] else '0.9.'+str({'alpha': 100, 'beta': 200, 'rc': 300}[version[2]]+int(version[3]))
CODES = {'en-US': '', 'pt-BR': '.pt-br', 'es-ES': '.es', 'fr-FR': '.fr', 'de-DE': '.de', 'ja-JP': '.ja', 'zh-CN': '.zh-cn'}
LABELS = {line.split('|')[0]: line.split('|')[1:] for line in (HERE/'rotulos.txt').read_text().splitlines() if line and line[0] != '#'}

out.mkdir(parents=True, exist_ok=True)
(out/'syntaxes').mkdir(exist_ok=True)
(out/'snippets').mkdir(exist_ok=True)
for name in ['extension.js', 'language-configuration.json', 'README.md', 'akade-alpha.png', 'akade-file.png']:
    shutil.copy(HERE/name, out/name)
shutil.copy(ROOT/'LICENSE', out/'LICENSE')
for name in ['debugger.js', 'diagnostics.js', 'intellisense.js', 'textos.js', 'textos.json', 'catalog.json', 'snippets/akdlang.json', 'snippets/startup.json']:
    shutil.copy(QA/name, out/name)
for i, (code, suffix) in enumerate(CODES.items()):
    (out/f'package.nls{suffix}.json').write_text(json.dumps({k: v[i] for k, v in LABELS.items()}, ensure_ascii=False, indent=2)+'\n')

languages = re.findall(r"\['([\w-]+)','([^']+)','([^']+)'\]", (QA/'textos.js').read_text())
command = lambda name, icon=None: {'command': 'akdlang.'+name, 'title': f'%{name}%', 'category': 'akdLang', **({'icon': icon} if icon else {})}
package = {
    'icon': 'akade-alpha.png', 'name': 'akdlang', 'displayName': 'akdLang', 'description': '%description%', 'version': number, 'publisher': 'akdlang', 'license': 'Apache-2.0 WITH LLVM-exception',
    'preview': bool(version[2]),
    'repository': {'type': 'git', 'url': 'https://github.com/thiagoalanjs/akdlang.git'},
    'homepage': 'https://github.com/thiagoalanjs/akdlang',
    'bugs': {'url': 'https://github.com/thiagoalanjs/akdlang/issues'}, 'engines': {'vscode': '^1.85.0'}, 'categories': ['Programming Languages', 'Debuggers', 'Snippets'],
    'main': './extension.js', 'activationEvents': ['onLanguage:akdlang', 'onDebug'], 'extensionKind': ['workspace'],
    'capabilities': {'untrustedWorkspaces': {'supported': 'limited', 'description': '%untrusted%', 'restrictedConfigurations': ['akdlang.compilerPath']},
                     'virtualWorkspaces': False},
    'contributes': {
        'languages': [{'id': 'akdlang', 'aliases': ['akdLang'], 'extensions': ['.akdl'], 'icon': {'light': './akade-file.png', 'dark': './akade-file.png'}, 'configuration': './language-configuration.json'}],
        'grammars': [{'language': 'akdlang', 'scopeName': 'source.akdlang', 'path': './syntaxes/akdlang.tmLanguage.json'}],
        'snippets': [{'language': 'akdlang', 'path': './snippets/'+name} for name in ['akdlang.json', 'startup.json']],
        'breakpoints': [{'language': 'akdlang'}],
        'commands': [command('run', '$(play)'), command('build'), command('debug', '$(debug-alt)'), command('debugInput'), command('selectLanguage')],
        'menus': {'editor/title/run': [{'command': 'akdlang.'+x, 'when': 'editorLangId == akdlang', 'group': f'navigation@{i}'} for i, x in enumerate(['run', 'debug'], 1)],
                  'commandPalette': [{'command': 'akdlang.'+x, 'when': 'editorLangId == akdlang'} for x in ['run', 'build', 'debug']]
                  + [{'command': 'akdlang.debugInput', 'when': 'debugType == akdlang'}]},
        'taskDefinitions': [{'type': 'akdlang'}],
        'configuration': {'title': 'akdLang', 'properties': {
            'akdlang.language': {'type': 'string', 'scope': 'application', 'default': 'auto', 'enum': ['auto']+[x[0] for x in languages],
                                 'enumItemLabels': ['%auto%']+[f'{flag} {name}' for _, flag, name in languages], 'description': '%language%'},
            'akdlang.compilerPath': {'type': 'string', 'scope': 'machine-overridable', 'default': '', 'description': '%compilerPath%'},
            'akdlang.liveDiagnostics': {'type': 'boolean', 'default': True, 'description': '%liveDiagnostics%'}}},
        'debuggers': [{'type': 'akdlang', 'label': 'akdLang', 'languages': ['akdlang'],
                       'configurationAttributes': {'launch': {'required': ['program'], 'properties': {
                           'program': {'type': 'string', 'default': '${file}', 'description': '%program%'},
                           'stopOnEntry': {'type': 'boolean', 'default': True, 'description': '%stopOnEntry%'},
                           'modules': {'type': 'boolean', 'default': True, 'description': '%modules%'}}}},
                       'initialConfigurations': [{'type': 'akdlang', 'request': 'launch', 'name': 'Debug akdLang', 'program': '${file}', 'stopOnEntry': True}]}],
    },
}
# The owner of the project has not delivered the official icon yet. It goes in
# extension/icone.png and is then used here without other changes.
if (HERE/'icone.png').exists():
    shutil.copy(HERE/'icone.png', out/'icone.png')
    package['icon'] = 'icone.png'
    package['contributes']['languages'][0]['icon'] = {'light': './icone.png', 'dark': './icone.png'}
(out/'package.json').write_text(json.dumps(package, ensure_ascii=False, indent=2)+'\n')

script = (QA/'intellisense.js').read_text()
listed = lambda name: re.findall(r"'([^']+)'", re.search(rf'const {name}=\[(.*?)\]', script)[1])
types = sorted({'Void', *listed('types'), *(x['ret'] for x in json.loads((QA/'catalog.json').read_text()) if re.fullmatch(r'[A-Z][a-z]\w*', x['ret']))})
words = {w for x in listed('words') for w in x.replace('::', '').split()}
constants = {'TRUE', 'FALSE', 'NULL', 'PI', 'E'}
modules = {'CALL_LIB', 'IMPORT', 'IMPORT_LIB'}
storage = {'DEFINITION', 'ENUM', 'CONST', 'STRUCT', 'LIVE', 'CLASS', 'EXTENDS', 'ABSTRACT', 'FINAL', 'PUBLIC','PRIVATE','PROTECTED','STATIC','IMPL','INTF','is','as', 'VIRT', 'OVRD', 'NEW', 'SUPER', 'this', 'REF', 'FBACK', 'LIB', 'NAMESPACE'}
ends = {w for w in words if re.fullmatch(r'E(?:Fcc|[A-Z]{2,})', w) and w not in {'ENUM', 'ELSE'}}
control = words-set(types)-constants-modules-storage-ends-{'Psh', 'Scn'}
either = lambda xs: '|'.join(sorted(xs, key=lambda x: (-len(x), x)))
rule = lambda name, match: {'name': name+'.akdlang', 'match': match}
grammar = {'$schema': 'https://raw.githubusercontent.com/martinring/tmlanguage/master/tmlanguage.json', 'name': 'akdLang', 'scopeName': 'source.akdlang', 'patterns': [
    rule('comment.line.double-slash', r'//.*$'),
    {'name': 'comment.block.akdlang', 'begin': r'/\*', 'end': r'\*/'},
    {'name': 'string.quoted.double.akdlang', 'begin': '"', 'end': '"|$', 'patterns': [rule('constant.character.escape', r'\\[nLt"\\]'), rule('invalid.illegal.escape', r'\\.')]},
    rule('string.quoted.single', r"'(?:\\.|[^'\\\n])+'"),
    rule('keyword.control.block', rf'::(?:{either(ends)})\b'),
    rule('keyword.control.import', rf'\b(?:{either(modules)})\b'),
    rule('storage.type', rf'\b(?:{either(types)})\b'),
    rule('keyword.control', rf'\b(?:{either(control)})\b'),
    rule('storage.modifier', rf'\b(?:{either(storage)})\b'),
    rule('support.function.io', r'\b(?:Psh|Scn)\b'),
    rule('constant.language', rf'\b(?:{either(constants)})\b'),
    {'match': r'\b([A-Z]\w*)\s+(Fcc_\w+)(?=\s*\([^)]*\)\s*::)', 'captures': {'1': {'name': 'storage.type.akdlang'}, '2': {'name': 'entity.name.function.akdlang'}}},
    rule('support.function', r'\bFcc_\w+'),
    rule('variable.other.vector', r'\$VT_[A-Z0-9_]+'),
    rule('variable.other', r'\$VR_\w+'),
    rule('constant.numeric.hex', r'\b0[xX][0-9A-Fa-f]+\b'),
    rule('constant.numeric.binary', r'\b0[bB][01]+\b'),
    rule('constant.numeric', r'\b\d+(?:\.\d+)?(?:[eE][+-]?\d+)?\b'),
    rule('constant.character.escape.newline', r'\\L'),
    rule('punctuation.section.block', '::'),
    rule('keyword.operator', r'>>|<<|==|!=|<=|>=|&&|\|\||\+\+|--|[-+*/%]=|[-+*/%=<>!]'),
]}
(out/'syntaxes/akdlang.tmLanguage.json').write_text(json.dumps(grammar, ensure_ascii=False, indent=2)+'\n')
print(f'extensao {number} em {out}: {len(words)} palavras, {len(types)} tipos')

