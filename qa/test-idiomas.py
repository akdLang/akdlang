#!/usr/bin/env python3
"""The seven languages and the commands for the user: catalogs, choice of the
language and its order, messages of the compiler, of the programs and of the
libraries, exec, and the proof that the language never changes a program.
  test-idiomas.py COMPILER"""
import json, os, pathlib, re, signal, subprocess, sys, tempfile, time
from concurrent.futures import ThreadPoolExecutor

ROOT = pathlib.Path(__file__).resolve().parent.parent
COMPILER = os.path.realpath(sys.argv[1])
LANGUAGES = ['en-US', 'pt-BR', 'es-ES', 'fr-FR', 'de-DE', 'ja-JP', 'zh-CN']
temporary = tempfile.TemporaryDirectory(prefix='akd-idiomas-')
TMP = pathlib.Path(temporary.name)
# No configuration of who runs the tests may take part.
BASE = {k: v for k, v in os.environ.items() if k not in ('AKDLANG_LANG', 'XDG_CONFIG_HOME')}
BASE.update(HOME=str(TMP/'pessoal'), LC_ALL='C')
failures = checks = 0


def catalog(name):
    return dict(line.split('\t', 1) for line in (ROOT/f'locales/{name}.tsv').read_text(encoding='utf-8').splitlines())


REFERENCE = catalog('mensagens')
TEXTS = {code: catalog(code) for code in LANGUAGES}
IDS = {(k[0], v): k for k, v in REFERENCE.items()}


def run(*words, env={}, cwd=TMP, text=b''):
    p = subprocess.run([str(w) for w in words], input=text, cwd=cwd, env={**BASE, **env}, capture_output=True, timeout=60)
    return p.returncode, p.stdout.decode('utf-8'), p.stderr.decode('utf-8')


def compiler(*words, **kw):
    return run(COMPILER, *words, **kw)


def check(name, got, want):
    global failures, checks
    checks += 1
    if got != want:
        failures += 1
        print(f'FAIL {name}\n obtido   {got!r}\n esperado {want!r}')


def group(name, before=[0, 0]):
    if failures == before[0]:
        print(f'PASS IDIOMAS {name} ({checks - before[1]} verificacoes)')
    before[:] = failures, checks


def write(name, text):
    p = TMP/name
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(text, encoding='utf-8')
    return p


def main(body, before='', after=''):
    return f'{before}Int Fcc_MAIN() ::\n{body}\n ret 0;\n::EFcc\n{after}'


# Catalogs
rc, out, err = run(sys.executable, ROOT/'locales/gerar.py', '--check')
check('catalogos', (rc, out, err), (0, f'{len(REFERENCE)} mensagens em 7 idiomas\n', ''))
harness, settings = TMP/'escolha', TMP/'geral/config'
rc, out, err = run('cc', '-std=gnu11', '-O1', '-Wall', '-Wextra', '-Werror', f'-DAK_GLOBAL_CONFIG="{settings}"', ROOT/'qa/test-idiomas.c', '-o', harness)
check('compilar escolha', (rc, out, err), (0, '', ''))
check('busca nos catalogos', run(harness), (0, f'{len(REFERENCE)}\n', ''))
for code in LANGUAGES[1:]:
    same = [k for k in REFERENCE if TEXTS[code][k] == TEXTS['en-US'][k] and re.search('[a-z]{4}', re.sub(r'AK\w+|Fcc_\w+|\{\d\}|%\S+', '', TEXTS[code][k]))]
    check(f'{code} sem textos por traduzir', len(same) < 25, True)
for code, script in [('ja-JP', '[\u3040-\u30ff\u4e00-\u9fff]'), ('zh-CN', '[\u4e00-\u9fff]')]:
    check(f'{code} na propria escrita', [k for k, v in TEXTS[code].items() if not re.search(script, v) and re.search('[a-z]{4}', v) and not re.search('^(akdLang|SQLite|MongoDB)', v)], [])
group('catalogos')


# The order: --lang, the user, the installation, English
def chosen(**env):
    rc, out, err = run(harness, 'language', env=env)
    return LANGUAGES[int(out)] if int(out) >= 0 else out.strip()


user = TMP/'pessoal/.config/akdlang/config'
check('sem configuracao', chosen(), 'en-US')
check('sistema em outro idioma nao muda', chosen(LANG='pt_BR.UTF-8', LC_ALL='ja_JP.UTF-8', LANGUAGE='fr'), 'en-US')
write('geral/config', '# akdLang\nlanguage=fr-FR\n')
check('instalacao', chosen(), 'fr-FR')
write('pessoal/.config/akdlang/config', 'language=de-DE\n')
check('usuario antes da instalacao', chosen(), 'de-DE')
check('--lang antes do usuario', chosen(AKDLANG_LANG='ja_JP'), 'ja-JP')
check('valor desconhecido e ignorado', chosen(AKDLANG_LANG='xx'), 'de-DE')
check('XDG_CONFIG_HOME', chosen(XDG_CONFIG_HOME=str(TMP/'vazia')), 'fr-FR')
check('XDG_CONFIG_HOME relativo e ignorado', chosen(XDG_CONFIG_HOME='vazia'), 'de-DE')
for text, expected in [('language=xx-XX\n', 'fr-FR'), ('', 'fr-FR'), ('outra=1\r\nlanguage=zh_cn\r\n', 'zh-CN'), ('language=es-ES', 'es-ES'), ('\n\nlanguage=pt-BR\nlanguage=fr-FR\n', 'pt-BR'), ('#language=pt-BR\n', 'fr-FR')]:
    write('pessoal/.config/akdlang/config', text)
    check(f'arquivo {text!r}', chosen(), expected)
user.unlink()
settings.unlink()
check('sem HOME', chosen(HOME=''), 'en-US')
check('HOME relativo', chosen(HOME='x'), 'en-US')
group('ordem da escolha')

# config
installed = pathlib.Path('/etc/akdlang/config').exists()
if not installed:
    check('get sem configuracao', compiler('config', 'get', 'language'), (0, 'en-US\n', ''))
check('reset sem arquivo', compiler('config', 'reset', 'language'), (0, '', ''))
check('nada foi criado', user.exists(), False)
for code in LANGUAGES:
    check(f'set {code}', compiler('config', 'set', 'language', code.replace('-', '_').lower()), (0, '', ''))
    check(f'get {code}', compiler('config', 'get', 'language'), (0, code + '\n', ''))
    check(f'erro em {code}', compiler('--check'), (2, '', TEXTS[code][next(k for k, v in REFERENCE.items() if v.startswith('Uso: '))] + '\n'))
user.write_text('cor=azul\nlanguage=pt-BR\nfim', encoding='utf-8')
check('set conserva o resto', (compiler('config', 'set', 'language', 'de-DE')[0], user.read_text()), (0, 'cor=azul\nfim\nlanguage=de-DE\n'))
codes = ' '.join(LANGUAGES)
check('idioma invalido', compiler('config', 'set', 'language', 'pt-PT'), (2, '', f'akdLang: Fehler: unbekannte Sprache: pt-PT; möglich sind: {codes}\n'))
check('invalido nao grava', user.read_text(), 'cor=azul\nfim\nlanguage=de-DE\n')
check('--lang nao grava', (compiler('--lang', 'ja-JP', 'config', 'get', 'language')[1], user.read_text()), ('de-DE\n', 'cor=azul\nfim\nlanguage=de-DE\n'))
check('reset', (compiler('config', 'reset', 'language')[0], user.read_text()), (0, 'cor=azul\nfim\n'))
for words in [['config'], ['config', 'set'], ['config', 'get', 'cor'], ['config', 'set', 'language'], ['config', 'apaga', 'language'], ['config', 'get', 'language', 'x']]:
    check(' '.join(words), compiler(*words, env={'AKDLANG_LANG': 'en-US'})[::2], (2, TEXTS['en-US'][next(k for k, v in REFERENCE.items() if v.startswith('Uso: '))] + '\n'))
check('sem pasta pessoal', compiler('config', 'set', 'language', 'en-US', env={'HOME': ''}), (1, '', 'akdLang: error: unknown home folder: set HOME\n'))
write('ocupado', '')
check('sem poder gravar', compiler('config', 'set', 'language', 'en-US', env={'HOME': str(TMP/'ocupado')}), (1, '', f'akdLang: error: could not write the configuration: {TMP}/ocupado/.config/akdlang/config\n'))
check('sem sobras', sorted(p.name for p in user.parent.iterdir()), ['config'])
user.unlink()
group('config')

# Commands
for code in LANGUAGES:
    T = TEXTS[code]
    say = lambda source, part='C': T[IDS[part, source]]
    for words in (['--lang', code], [f'--lang={code}'], ['--lang', code.replace('-', '_')]):
        rc, out, err = compiler(*words, '--help')
        check(f'ajuda {words}', (rc, err, say('Comandos:') in out, all(n in out for n in LANGUAGES + ['日本語', 'Português (Brasil)', 'exec', '--check', '--libs'])), (0, '', True, True))
    rc, out, err = compiler('--lang', code, '--libs')
    check(f'bibliotecas {code}', (rc, err, len(out.splitlines()), say('matrizes e vetores') in out, say('estatística') in out), (0, '', 31, True, True))
    check(f'versao {code}', compiler('--lang', code, '--version'), (0, 'akdLang SE 1.0.0-alpha.2\nStandard Edition\nAcademic Knowledge Development Language\nTarget: x86_64-linux\n', ''))
    check(f'extensao legada {code}', compiler('--lang', code, 'exec', 'legado.akd'), (2, '', say('akdLang: erro: {0}').format(T['C241'].format('legado.akd'))+'\n'))
check('--lang sem valor', compiler('--lang')[0], 2)
check('--lang invalido', compiler('--lang', 'xx', '--version'), (2, '', f'akdLang: error: unknown language: xx; accepted: {codes}\n'))
check('--lang= vazio', compiler('--lang=', '--version')[0], 2)
check('--lang so', compiler('--lang', 'en-US')[0], 2)
group('ajuda, bibliotecas e versao')


# Messages of the compiler
SOURCES = [
    (main(' Psh >> $VR_NADA;'), 'variavel nao declarada: {0}', ['$VR_NADA']),
    (main(' Int $VR_A="x";'), 'tipos incompativeis: esperado {0}, recebido {1}', ['Int', 'Str']),
    (main(' Psh >> 1.5 % 2;'), 'operador % requer Int', []),
    (main(' Psh >> Fcc_SIN(1.0);'), 'funcao inexistente: {0}; importe CALL_LIB {1};', ['Fcc_SIN', 'AKMATH']),
    (main(' Psh >> "ação;'), 'string sem fechamento', []),
    (main(' BREAK;'), '{0} fora de laco', ['BREAK']),
]
for code in ['C', *LANGUAGES]:
    for source, message, arguments in SOURCES:
        p = write(f'erro/{code}.akdl', source)
        texts = {k: v for k, v in REFERENCE.items()} if code == 'C' else TEXTS[code]
        want = texts[IDS['C', message]]
        for i, x in enumerate(arguments):
            want = want.replace(f'{{{i}}}', x)
        rc, out, err = compiler(p, '-o', p.with_suffix(''), env={'AKDLANG_LANG': code})
        line = texts['C001'].split('{1}')[0].replace('{0}', '2')
        check(f'{code}: {message}', (rc, out, line in err, want in err, p.with_suffix('').exists()), (1, '', True, True, False))
        rc, out, err = compiler('--check', p, env={'AKDLANG_LANG': code})
        item = next(json.loads(x[9:]) for x in err.splitlines() if x.startswith('AKD_DIAG '))
        reference = message
        for i, x in enumerate(arguments):
            reference = reference.replace(f'{{{i}}}', x)
        check(f'{code}: dados do editor', (item['line'], item['message'], item.get('id'), item.get('text')), (2, reference, None if code == 'C' else IDS['C', message], None if code == 'C' else want))
group('erros do compilador')

# Messages of the programs and of the libraries. The program has one binary.
PROGRAMS = [
    # The name of the library and of the method stays, and the rest is translated.
    *[(name.lower(), main(f' Matrix $VT_A[2][2]={{{{1,3}},{{3,1}}}};\n Vector $VT_B[2]={{1,1}};\n Vector $VT_X[2]={{0,0}};\n $VT_X=Fcc_{name}($VT_A,$VT_B,$VT_X,1e-9,3);', 'CALL_LIB AKSOLVER;\n'),
       'sem convergencia em MaxIter', [f'AKSOLVER: {method} '], '') for name, method in (('JACOBI', 'Jacobi'), ('GAUSSSEIDEL', 'Gauss-Seidel'))],
    ('divisao', main(' Int $VR_Z=0;\n Psh >> 1/$VR_Z;'), 'divisao Int por zero', [], ''),
    ('array', main(' Int $VR_A[2]={1,2}; Int $VR_I=5;\n Psh >> $VR_A[$VR_I];'), 'indice de array fora dos limites', [], ''),
    ('entrada', main(' Int $VR_I;\n Scn << $VR_I;'), 'entrada Int invalida', [], ''),
    ('json', main(' Json $VR_J=Fcc_JSONPARSE("[1,");\n Psh >> Fcc_JSONINT(Fcc_JSONPARSE("\\"x\\""));', 'CALL_LIB AKJSON;\n'), None, [], ''),
    ('matriz', main(' Matrix $VT_M[2][2]={{1,2},{2,4}};\n Psh >> Fcc_INV($VT_M);', 'CALL_LIB AKTRIX;\n'), 'matriz singular', [], ''),
    ('unidade', main(' Psh >> Fcc_UNITCONVERT(1.0,"abc","m");', 'CALL_LIB AKUNIT;\n'), None, ['AKUNIT: ', 'abc'], ''),
    ('regex', main(' Psh >> Fcc_REGEXFIND("(","a",0);', 'CALL_LIB AKREGEX;\n'), None, [], ''),
    ('assert', main(' ASSERT 1==2, "soma de João: 日本";'), None, ['João: 日本'], ''),
]
binaries = {}
for name, source, message, kept, _ in PROGRAMS:
    p = write(f'programas/{name}.akdl', source)
    images = set()
    for code in ['C', *LANGUAGES]:
        rc, out, err = compiler('--lang', code, p, '-o', p.with_suffix('')) if code != 'C' else compiler(p, '-o', p.with_suffix(''), env={'AKDLANG_LANG': 'C'})
        check(f'{name}: compilar em {code}', (rc, err), (0, ''))
        if rc == 0:
            images.add(p.with_suffix('').read_bytes())
    check(f'{name}: mesmo programa nos 7 idiomas', len(images), 1)
    if rc:
        continue
    seen = set()
    for code in ['C', *LANGUAGES]:
        rc, out, err = run(p.with_suffix(''), env={'AKDLANG_LANG': code}, text=b'abc\n')
        want = '' if message is None else REFERENCE[IDS['R', message]] if code == 'C' else TEXTS[code][IDS['R', message]]
        check(f'{name}: {code}', (rc, out, want in err, [k for k in kept if k not in err]), (2, '', True, []))
        seen.add(err)
    check(f'{name}: um texto por idioma', len(seen) >= (6 if name == 'matriz' else 7), True)
# The text of a trigger of the user, which only looks like one of a library.
p = write('programas/gatilho.akdl', main(''' Database $VR_D=Fcc_DBOPEN("sqlite",":memory:",1000);
 Fcc_DBEXEC($VR_D,"CREATE TABLE T(N INTEGER)",NULL);
 Fcc_DBEXEC($VR_D,"CREATE TRIGGER G BEFORE INSERT ON T BEGIN SELECT RAISE(ABORT,'AK-7 recusado'); END",NULL);
 Psh >> Fcc_DBEXEC($VR_D,"INSERT INTO T VALUES(1)",NULL) >> Fcc_DBERR();''', 'CALL_LIB AKDB;\n'))
for code in LANGUAGES:
    check(f'texto do banco intacto em {code}', compiler('--lang', code, 'exec', p), (0, '-1AK-7 recusado', ''))
program = TMP/'programas/divisao'
wanted = lambda code: f"akdLang runtime: {TEXTS[code][IDS['R', 'divisao Int por zero']]}\n"
compiler('config', 'set', 'language', 'ja-JP')
check('programa usa a escolha do usuario', run(program)[2].startswith(wanted('ja-JP')), True)
check('programa recusa valor desconhecido', run(program, env={'AKDLANG_LANG': 'xx'})[2].startswith(wanted('ja-JP')), True)
write('outra/akdlang/config', '\n# nota\r\nlanguage=zh_CN')
check('programa em XDG_CONFIG_HOME', run(program, env={'XDG_CONFIG_HOME': str(TMP/'outra')})[2].startswith(wanted('zh-CN')), True)
write('outra/akdlang/config', 'cor=azul\n')
if not installed:
    check('configuracao sem idioma', run(program, env={'XDG_CONFIG_HOME': str(TMP/'outra')})[2].startswith(wanted('en-US')), True)
    check('programa sem pasta pessoal', run(program, env={'HOME': ''})[2].startswith(wanted('en-US')), True)
user.unlink()
group('erros dos programas')

# The same results in every language
EXAMPLES = [p for p in sorted((ROOT/'examples').glob('*.akdl')) + sorted((ROOT/'examples/libraries').glob('*.akdl')) if not re.search(r'Fcc_(ENV|NOW|CLOCK|RAND|UNIFORM|NORMAL|PID|MONOTONIC|HTTP|NET|DBOPEN)\w*|\bLIB\b|native/', p.read_text(encoding='utf-8'))]


def same(p):
    images, results = set(), set()
    for code in LANGUAGES:
        d = TMP/'iguais'/p.stem/code
        d.mkdir(parents=True)
        rc, out, err = compiler('--lang', code, p, '-o', d/'programa')
        if rc:
            return p.name, f'{code}: {err}'
        images.add((d/'programa').read_bytes())
        results.add(run(d/'programa', env={'AKDLANG_LANG': code}, cwd=d, text=b'2\n3\n4\n5\n6\n')[:2])
    return p.name, (len(images), len(results))


with ThreadPoolExecutor(os.cpu_count()) as pool:
    for name, got in pool.map(same, EXAMPLES):
        check(f'{name} igual nos 7 idiomas', got, (1, 1))
check('exemplos comparados', len(EXAMPLES) > 20, True)
group('mesmos resultados nos 7 idiomas')

# exec, output without -o and codes
scratch = TMP/'temporaria'
scratch.mkdir()
E = {'TMPDIR': str(scratch), 'AKDLANG_LANG': 'en-US'}
p = write('exec/prog.akdl', 'CALL_LIB AKSYS;\nInt Fcc_MAIN() ::\n Int $VR_I;\n Scn << $VR_I;\n Psh >> "n=" >> $VR_I >> " args=" >> Fcc_ARGCOUNT() \\L;\n ret $VR_I;\n::EFcc\n')
before = sorted(x.name for x in p.parent.iterdir())
for value in (0, 1, 7, 255):
    rc, out, err = compiler('exec', p, 'a', 'b c', env=E, text=f'{value}\n'.encode())
    check(f'exec codigo {value}', (rc, out.startswith(f'n={value} args='), err), (value, True, ''))
check('exec argumentos', compiler('exec', p, 'a', 'b c', env=E, text=b'0\n')[1] != compiler('exec', p, env=E, text=b'0\n')[1], True)
check('exec erro do programa', compiler('--lang', 'de-DE', 'exec', p, env=E, text=b'x\n'), (2, '', f'akdLang runtime: ungültige Int-Eingabe\nAKD_RUNTIME {p}:4: ungültige Int-Eingabe\n'))
bad = write('exec/ruim.akdl', main(' Psh >> $VR_X;'))
check('exec erro de compilacao', compiler('exec', bad, env=E)[0], 1)
check('exec arquivo inexistente', compiler('exec', 'nada.akdl', env=E), (1, '', 'akdLang: error: could not open the source file\n'))
check('exec sem arquivo', compiler('exec', env=E)[0], 2)
check('exec sem poder criar pasta', compiler('exec', p, env={**E, 'TMPDIR': '/proc'}), (1, '', 'akdLang: error: could not create a temporary folder\n'))
check('exec sem pasta temporaria', compiler('exec', p, env={**E, 'TMPDIR': str(TMP/'nada')}, text=b'3\n')[0], 3)
signal.signal(signal.SIGHUP, signal.SIG_DFL)  # nohup ignores it, and programs inherit that
loop = write('exec/laco.akdl', main(' Psh >> "pronto" \\L;\n WHILE (1) ::\n ::EWHILE'))
for number in (signal.SIGTERM, signal.SIGHUP, signal.SIGKILL):
    q = subprocess.Popen([COMPILER, 'exec', loop], stdout=subprocess.PIPE, env={**BASE, **E})
    child = None
    for _ in range(400):  # until the program itself is running
        found = subprocess.run(['pgrep', '-P', str(q.pid)], capture_output=True, text=True).stdout.split()
        if found and os.path.basename(os.path.realpath(f'/proc/{found[0]}/exe')) == 'laco':
            child = int(found[0])
            break
        time.sleep(.01)
    # A request to end is passed on. Another signal goes to the program itself.
    os.kill(child if number == signal.SIGKILL else q.pid, number)
    check(f'exec sinal {number}', q.wait(timeout=20), 128 + number)
    q.stdout.close()
check('exec nao deixa arquivos', (list(scratch.iterdir()), sorted(x.name for x in p.parent.iterdir() if x.name not in ('ruim.akdl', 'laco.akdl'))), ([], before))
d = TMP/'saida'
d.mkdir()
check('sem -o', compiler(p, cwd=d, env={'AKDLANG_LANG': 'en-US'}), (0, 'akdLang: compiled to prog\n', ''))
check('sem -o grava na pasta atual', [x.name for x in d.iterdir()], ['prog'])
check('--check aprovado', compiler('--check', p), (0, '', ''))
check('--check-all aprovado', compiler('--check-all', p), (0, '', ''))
check('arquivo inexistente', compiler('--check', 'nada.akdl', env=E), (1, '', 'akdLang: error: could not open the source file\n'))
check('comando desconhecido', compiler('--nada', env=E)[0], 2)
check('sem argumentos', compiler(env=E)[0], 2)
group('exec e codigos de saida')

# CLASS: each message in each language, with the file and the line
CLASSES = [
    ('\nDEFINITION X = P;\nCLASS P :: PUBLIC Int $VR_A; ::ECLASS', 2, 'CLASS precisa ser declarada antes deste uso: {0}', ['P']),
    ('CLASS P ::\n STATIC Int $VR_A;\n::ECLASS', 2, '{0} ainda nao e aceito nesta versao', ['STATIC']),
    ('\nPUBLIC Int $VR_A;', 2, '{0} apenas no inicio de um membro de CLASS', ['PUBLIC']),
    ('\nClass P ::\n PUBLIC Int $VR_A;\n::ECLASS', 2, 'grafia invalida: {0}; use {1}', ['Class', 'CLASS']),
    ('CLASS P ::\n PUBLIC File $VR_A;\n::ECLASS', 2, 'atributo de CLASS requer Int, Float, Double, Bool, Byte, Char, Str, Matrix, Vector, Complex, BigInt, BigRat, ENUM, STRUCT, LIVE STRUCT ou CLASS, recebido {0}', ['File']),
    ('CLASS P :: PUBLIC Int $VR_A;\n PUBLIC Int $VR_A;\n::ECLASS', 2, 'atributo de CLASS repetido: {0}', ['$VR_A']),
    ('CLASS P ::\n PUBLIC Int $VR_A[2];\n::ECLASS', 2, 'atributo de CLASS nao aceita array', []),
    ('CLASS P ::\n PUBLIC Int $VR_A = 1;\n::ECLASS', 2, 'atributo de CLASS nao aceita valor inicial', []),
    ('CLASS P ::'+''.join(f' PUBLIC Int $VR_A{i};' for i in range(8192))+'\n PUBLIC Int $VR_Z;\n::ECLASS', 2, 'limite de 8192 atributos por CLASS excedido', []),
    ('CLASS P :: PUBLIC Int $VR_A; ::ECLASS\nCLASS P :: PUBLIC Int $VR_A; ::ECLASS', 2, 'CLASS duplicada: {0}', ['P']),
    ('\nCLASS P ::\n PUBLIC Int $VR_A;', 2, 'CLASS sem fechamento: {0}; esperado ::ECLASS', ['P']),
    ('CLASS P :: PUBLIC P() :: ::EFcc\n PUBLIC P() :: ::EFcc\n::ECLASS', 2, 'CLASS aceita um so construtor: {0}', ['P']),
    ('CLASS P ::\n Void Fcc_A() :: ::EFcc\n::ECLASS', 2, 'metodo de CLASS exige PUBLIC, PRIVATE ou PROTECTED: {0}', ['Fcc_A']),
    ('CLASS P ::\n Int $VR_A;\n::ECLASS', 2, 'atributo de CLASS exige PUBLIC, PRIVATE ou PROTECTED', []),
    ('CLASS P ::\n STRUCT Q :: Int $VR_A; ::ESTRUCT\n::ECLASS', 2, 'declaracao dentro de CLASS nao e aceita: {0}', ['STRUCT']),
    ('\nCLASS P ::\n::ECLASS', 2, 'CLASS exige ao menos um atributo, metodo ou construtor', []),
]
check('todas as mensagens de CLASS', {IDS['C', m] for _, _, m, _ in CLASSES}, {f'C{n}' for n in [243, *range(245, 253), 255, 257, 259, 268, 270, 272, 274]})
def check_class_messages(cases):
    for i, (header, line, message, arguments) in enumerate(cases):
        p = write(f'classes/{i}.akdl', header+'\n'+main(''))
        for code in LANGUAGES:
            text = TEXTS[code][IDS['C', message]]
            for n, x in enumerate(arguments):
                text = text.replace(f'{{{n}}}', x)
            where = f'{p}: ' + TEXTS[code]['C001'].replace('{0}', str(line)).replace('{1}', text)
            rc, out, err = compiler(p, '-o', p.with_suffix(''), env={'AKDLANG_LANG': code})
            check(f'{code}: {message}', (rc, out, where in err, p.with_suffix('').exists()), (1, '', True, False))
check_class_messages(CLASSES)
check('exemplo de CLASS nos 7 idiomas', same(ROOT/'examples/oop/pessoa.akdl')[1], (1, 1))
check('exemplo de CLASS', compiler('exec', ROOT/'examples/oop/pessoa.akdl')[:2], (0, 'Rua das Flores, 20, TARDE\n'))
group('erros de CLASS')
check_class_messages([
    ('CLASS P ::\n PRIVATE P() :: ::EFcc ::ECLASS', 2, 'construtor de CLASS exige PUBLIC', []),
    ('CLASS P :: PUBLIC VIRT Void Fcc_A() :: ::EFcc ::ECLASS\nCLASS Q EXTENDS P :: PROTECTED OVRD Void Fcc_A() :: ::EFcc ::ECLASS', 2, 'OVRD nao pode reduzir visibilidade: {0}', ['Fcc_A']),
    ('CLASS P :: PRIVATE Int $VR_X; ::ECLASS\nVoid Fcc_A(P $VR_P) :: Psh >> $VR_P.$VR_X; ::EFcc', 2, 'acesso negado a membro {0}: {1}.{2}', ['PRIVATE', 'P', '$VR_X']),
])
group('encapsulamento')

# Objects: the messages of NEW and of the attributes, and those of the runtime
OBJECTS = [
    ('Psh >> P;', 'nome de CLASS nao e um valor: {0}; use NEW para criar o objeto', ['P']),
    ('P $VR_P = NEW P(); $VR_P.$VR_B = 1;', 'atributo inexistente em {0}: {1}', ['P', '$VR_B']),
    ('Psh >> NEW P().$VR_A;', 'acesso a atributo requer variavel', []),
    ('P $VR_P = NEW Int();', 'NEW requer uma CLASS, recebido {0}', ['Int']),
    ('P $VR_P = NEW P;', 'NEW requer parenteses: NEW {0}()', ['P']),
    ('Int $VR_I; $VR_I.Fcc_X();', 'chamada de metodo requer objeto de CLASS, recebido {0}', ['Int']),
    ('Psh >> NEW P();', 'Psh nao imprime objeto de CLASS: {0}', ['P']),
    ('NEW P();', 'objeto criado por NEW precisa ser guardado: {0}', ['P']),
]
check('todas as mensagens de objetos', {IDS['C', m] for _, m, _ in OBJECTS}, {f'C{n}' for n in [258, *range(260, 264), 265, 266, 277]})
many = ' '.join(f'PUBLIC Int $VR_F{i};' for i in range(8191))
for i, (body, message, arguments) in enumerate(OBJECTS):
    p = write(f'objetos/{i}.akdl', 'CLASS P :: PUBLIC Int $VR_A; ::ECLASS\n'+main(body))
    line = 1+next(n for n, x in enumerate(p.read_text().splitlines()) if body in x)
    for code in LANGUAGES:
        text = TEXTS[code][IDS['C', message]]
        for n, x in enumerate(arguments):
            text = text.replace(f'{{{n}}}', x)
        where = f'{p}: ' + TEXTS[code]['C001'].replace('{0}', str(line)).replace('{1}', text)
        rc, out, err = compiler(p, '-o', p.with_suffix(''), env={'AKDLANG_LANG': code})
        check(f'{code}: {message}', (rc, out, where in err, p.with_suffix('').exists()), (1, '', True, False))
for name, source, message, argument in [
        ('nulo', 'CLASS P :: PUBLIC Int $VR_A; ::ECLASS\n'+main('P $VR_P; Psh >> $VR_P.$VR_A;'), 'acesso a atributo de objeto NULL: %.255s', '$VR_A'),
        ('limite', f'CLASS G :: {many} PUBLIC G $VR_P; ::ECLASS\n'+main('G $VR_L; WHILE TRUE :: G $VR_A = NEW G(); $VR_A.$VR_P = $VR_L; $VR_L = $VR_A; ::EWHILE'), 'limite de memoria de objetos excedido', '')]:
    p = write(f'objetos/{name}.akdl', source)
    for code in LANGUAGES:
        rc, out, err = compiler('exec', p, env={'AKDLANG_LANG': code, 'AKDLANG_MEMORY': '64'})
        check(f'{code}: {message}', (rc, out, TEXTS[code][IDS['R', message]].replace('%.255s', argument) in err), (2, '', True))
check('exemplo de objetos nos 7 idiomas', same(ROOT/'examples/oop/objetos.akdl')[1], (1, 1))
check('exemplo de objetos', compiler('exec', ROOT/'examples/oop/objetos.akdl')[:2], (0, '30 0 1 0\nBia e Ana\n1\n'))
group('erros de objetos')

# Methods: the messages of methods, this and constructors
METHODS = [
    ('CLASS P ::\n PUBLIC Void P() :: ::EFcc\n::ECLASS', '', 2, 'construtor de CLASS nao tem retorno: {0}', ['P']),
    ('CLASS P ::\n PUBLIC Int Fcc_MAIN() :: ret 0; ::EFcc\n::ECLASS', '', 2, 'Fcc_MAIN nao pode ser metodo de CLASS', []),
    ('CLASS P :: PUBLIC Int Fcc_A() :: ret 0; ::EFcc\n PUBLIC Int Fcc_A() :: ret 0; ::EFcc\n::ECLASS', '', 2, 'metodo de CLASS repetido: {0}', ['Fcc_A']),
    ('CLASS P ::\n PUBLIC Void Fcc_A() :: this = NULL; ::EFcc\n::ECLASS', '', 2, 'this nao pode ser alterado', []),
    ('', 'Psh >> this;', None, 'this apenas em metodo ou construtor de CLASS', []),
    ('', 'Fcc_F($VR_P.Fcc_A());', None, 'FBACK requer metodo sem parenteses: {0}', ['Fcc_A']),
    ('', '$VR_P.Fcc_X();', None, 'metodo inexistente em {0}: {1}', ['P', 'Fcc_X']),
    ('', 'Psh >> ($VR_P).Fcc_A();', None, 'chamada de metodo requer variavel ou this', []),
]
check('todas as mensagens de metodos', {IDS['C', m] for _, _, _, m, _ in METHODS}, {f'C{n}' for n in [267, 269, 271, 273, 275, 276, 278, 279]})
for i, (header, body, line, message, arguments) in enumerate(METHODS):
    header = header or 'FBACK Int Acao();\nCLASS P :: PUBLIC Int Fcc_A() :: ret 0; ::EFcc ::ECLASS\nVoid Fcc_F(Acao $VR_F) :: ::EFcc'
    p = write(f'metodos/{i}.akdl', header+'\n'+main('P $VR_P = NEW P();\n'+body))
    line = line or 1+next(n for n, x in enumerate(p.read_text().splitlines()) if body in x)
    for code in LANGUAGES:
        text = TEXTS[code][IDS['C', message]]
        for n, x in enumerate(arguments):
            text = text.replace(f'{{{n}}}', x)
        where = f'{p}: ' + TEXTS[code]['C001'].replace('{0}', str(line)).replace('{1}', text)
        rc, out, err = compiler(p, '-o', p.with_suffix(''), env={'AKDLANG_LANG': code})
        check(f'{code}: {message}', (rc, out, where in err, p.with_suffix('').exists()), (1, '', True, False))
p = write('metodos/nulo.akdl', 'CLASS P :: PUBLIC Void Fcc_A() :: ::EFcc ::ECLASS\n'+main('P $VR_P; $VR_P.Fcc_A();'))
for code in LANGUAGES:
    rc, out, err = compiler('exec', p, env={'AKDLANG_LANG': code})
    check(f'{code}: metodo de NULL', (rc, out, TEXTS[code][IDS['R', 'chamada de metodo em objeto NULL: %.255s']].replace('%.255s', 'Fcc_A') in err), (2, '', True))
check('exemplo de metodos nos 7 idiomas', same(ROOT/'examples/oop/metodos.akdl')[1], (1, 1))
check('exemplo de metodos', compiler('exec', ROOT/'examples/oop/metodos.akdl')[:2], (0, '1 0\nAna: 70\nBia: 50\n'))
group('erros de metodos')

# Inheritance: the messages of EXTENDS and SUPER
PARENT = 'CLASS P :: PUBLIC Int $VR_N; PUBLIC P(Int $VR_X) :: ::EFcc PUBLIC Void Fcc_A() :: ::EFcc ::ECLASS\n'
INHERITANCE = [
    ('\nCLASS Q EXTENDS Int :: ::ECLASS', 2, 'EXTENDS requer uma CLASS, recebido {0}', ['Int']),
    ('\nCLASS Q EXTENDS P :: ::ECLASS\n'+PARENT, 2, 'CLASS base precisa ser declarada antes: {0}', ['P']),
    (PARENT+'CLASS Q EXTENDS P, P :: ::ECLASS', 2, 'CLASS aceita uma so base: {0}', ['Q']),
    (PARENT+'CLASS Q EXTENDS P ::\n PUBLIC Int $VR_N;\n::ECLASS', 3, 'atributo ja existe na base {0}: {1}', ['P', '$VR_N']),
    (PARENT+'CLASS Q EXTENDS P ::\n PUBLIC Void Fcc_A() :: ::EFcc\n::ECLASS', 3, 'metodo ja existe na base {0}: {1}', ['P', 'Fcc_A']),
    ('CLASS Q ::\n PUBLIC Q() :: SUPER(); ::EFcc\n::ECLASS', 2, 'SUPER apenas em construtor de CLASS com EXTENDS', []),
    (PARENT+'CLASS Q EXTENDS P ::\n PUBLIC Q() :: SUPER(1);\n SUPER(1); ::EFcc\n::ECLASS', 4, 'SUPER precisa ser a primeira instrucao do construtor', []),
    (PARENT+'CLASS Q EXTENDS P :: ::ECLASS', 2, 'construtor da base {0} exige argumentos: use SUPER(...) no construtor de {1}', ['P', 'Q']),
    ('CLASS Q ::\n EXTENDS P;\n::ECLASS', 2, 'EXTENDS apenas depois do nome de uma CLASS', []),
]
check('todas as mensagens de heranca', {IDS['C', m] for _, _, m, _ in INHERITANCE}, {f'C{n}' for n in range(280, 289)})
for i, (header, line, message, arguments) in enumerate(INHERITANCE):
    p = write(f'heranca/{i}.akdl', header+'\n'+main(''))
    for code in LANGUAGES:
        text = TEXTS[code][IDS['C', message]]
        for n, x in enumerate(arguments):
            text = text.replace(f'{{{n}}}', x)
        where = f'{p}: ' + TEXTS[code]['C001'].replace('{0}', str(line)).replace('{1}', text)
        rc, out, err = compiler(p, '-o', p.with_suffix(''), env={'AKDLANG_LANG': code})
        check(f'{code}: {message}', (rc, out, where in err, p.with_suffix('').exists()), (1, '', True, False))
check('exemplo de heranca nos 7 idiomas', same(ROOT/'examples/oop/heranca.akdl')[1], (1, 1))
check('exemplo de heranca', compiler('exec', ROOT/'examples/oop/heranca.akdl')[:2], (0, 'Ana: 150\nBia: 20\n200 1\n'))
group('erros de heranca')

# Polymorphism: the messages of VIRT, OVRD, ABSTRACT, FINAL and SUPER.Fcc_
ABSTRACT = 'ABSTRACT CLASS P :: PUBLIC ABSTRACT Int Fcc_A(); PUBLIC VIRT Int Fcc_V() :: ret 1; ::EFcc ::ECLASS\n'
DERIVED = ABSTRACT+'CLASS Q EXTENDS P :: PUBLIC OVRD FINAL Int Fcc_A() :: ret 1; ::EFcc\n PUBLIC '
BODY = ' :: ret 1; ::EFcc\n::ECLASS'
POLYMORPHISM = [
    (DERIVED+'Int Fcc_V()'+BODY, 3, 'metodo {0} ja existe na base {1}: {2}; use OVRD', ['VIRT', 'P', 'Fcc_V']),
    (DERIVED+'OVRD Int Fcc_X()'+BODY, 3, 'OVRD sem metodo VIRT ou ABSTRACT na base: {0}', ['Fcc_X']),
    (DERIVED+'OVRD Str Fcc_V()'+BODY, 3, 'assinatura de OVRD diferente da base {0}: {1}', ['P', 'Fcc_V']),
    (DERIVED+'Int $VR_X;\n::ECLASS\nCLASS R EXTENDS Q ::\n PUBLIC OVRD Int Fcc_A()'+BODY, 6, 'metodo FINAL na classe {0}: {1}', ['Q', 'Fcc_A']),
    ('FINAL CLASS P :: PUBLIC Int $VR_X; ::ECLASS\nCLASS Q EXTENDS P :: ::ECLASS', 2, 'CLASS FINAL nao aceita EXTENDS: {0}', ['P']),
    (ABSTRACT+'P Fcc_F() :: ret NEW P(); ::EFcc', 2, 'CLASS ABSTRACT nao aceita NEW: {0}', ['P']),
    (ABSTRACT+'CLASS Q EXTENDS P :: ::ECLASS', 2, 'CLASS {0} precisa de OVRD para o metodo ABSTRACT de {1}: {2}', ['Q', 'P', 'Fcc_A']),
    ('CLASS P ::\n PUBLIC ABSTRACT Int Fcc_A();\n::ECLASS', 2, 'metodo ABSTRACT exige ABSTRACT CLASS: {0}', ['Fcc_A']),
    ('ABSTRACT CLASS P ::\n PUBLIC ABSTRACT Int Fcc_A()'+BODY, 2, 'metodo ABSTRACT nao tem corpo: {0}', ['Fcc_A']),
    ('CLASS P ::\n PUBLIC VIRT Int $VR_X;\n::ECLASS', 2, '{0} apenas em metodo de CLASS', ['VIRT']),
    ('\nFINAL Int Fcc_F() :: ret 1; ::EFcc', 2, '{0} apenas em CLASS ou metodo de CLASS', ['FINAL']),
    ('CLASS P ::\n PUBLIC FINAL Int Fcc_X()'+BODY, 2, 'FINAL em metodo exige OVRD: {0}', ['Fcc_X']),
    (DERIVED+'VIRT OVRD Int Fcc_V()'+BODY, 3, 'combinacao invalida de modificadores: {0}', ['VIRT OVRD']),
    (DERIVED+'Int Fcc_X() :: ret SUPER.Fcc_A(); ::EFcc\n::ECLASS', 3, 'metodo ABSTRACT nao pode ser chamado com SUPER: {0}', ['Fcc_A']),
    ('CLASS P ::\n PUBLIC Int Fcc_X() :: ret SUPER.Fcc_X(); ::EFcc\n::ECLASS', 2, 'SUPER.Fcc_ apenas em CLASS com EXTENDS', []),
    (DERIVED+'Int Fcc_X() :: ret SUPER.$VR_X; ::EFcc\n::ECLASS', 3, 'SUPER nao da acesso a atributo; use this', []),
]
check('todas as mensagens de polimorfismo', {IDS['C', m] for _, _, m, _ in POLYMORPHISM}, {f'C{n}' for n in range(289, 305)})
for i, (header, line, message, arguments) in enumerate(POLYMORPHISM):
    p = write(f'polimorfismo/{i}.akdl', header+'\n'+main(''))
    for code in LANGUAGES:
        text = TEXTS[code][IDS['C', message]]
        for n, x in enumerate(arguments):
            text = text.replace(f'{{{n}}}', x)
        where = f'{p}: ' + TEXTS[code]['C001'].replace('{0}', str(line)).replace('{1}', text)
        rc, out, err = compiler(p, '-o', p.with_suffix(''), env={'AKDLANG_LANG': code})
        check(f'{code}: {message}', (rc, out, where in err, p.with_suffix('').exists()), (1, '', True, False))
check('exemplo de polimorfismo nos 7 idiomas', same(ROOT/'examples/oop/polimorfismo.akdl')[1], (1, 1))
check('exemplo de polimorfismo', compiler('exec', ROOT/'examples/oop/polimorfismo.akdl')[:2], (0, 'retangulo: 6\nquadrado, um retangulo: 16\nforma: 3.1415926535897931\n7.1415926535897931\n'))
group('erros de polimorfismo')

# What CATCH receives is in the language of the user, with the same code in all.
# The text of THROW stays as written, even when it is also a message.
p = write('programas/captura.akdl', main(''' Int $VR_Z=0; Str $VR_S;
 TRY :: $VR_Z=1/$VR_Z; ::ETRY CATCH Error $VR_E :: Psh >> $VR_E.$VR_MESSAGE >> "|" >> $VR_E.$VR_CODE \\L; ::ECATCH
 TRY :: THROW "divisao Int por zero"; ::ETRY CATCH Error $VR_E :: Psh >> $VR_E.$VR_MESSAGE >> "|" >> $VR_E.$VR_CODE \\L; ::ECATCH
 THROW "divisao Int por zero";'''))
for code in LANGUAGES:
    rc, out, err = compiler('--lang', code, 'exec', p)
    check(f'erro capturado em {code}', (rc, out, err.split('\n')[0]), (2, f"{TEXTS[code][IDS['R', 'divisao Int por zero']]}|{IDS['R', 'divisao Int por zero']}\ndivisao Int por zero|\n", 'akdLang runtime: divisao Int por zero'))
group('erros capturados por TRY')

# The key keeps its text in every language.
p = write('programas/mapa.akdl', main(' Map<Str, Int> $VR_M; Psh >> $VR_M["ação"];'))
for code in LANGUAGES:
    rc, out, err = compiler('--lang', code, 'exec', p)
    check(f'chave ausente em {code}', (rc, out, err.split('\n')[0]), (2, '', 'akdLang runtime: '+TEXTS[code][IDS['R', 'chave ausente em Map: %.255s']].replace('%.255s', 'ação')))
group('chave ausente em Map')
print(f'{checks - failures}/{checks} verificacoes de idiomas e comando')
sys.exit(failures != 0)
