#!/usr/bin/env python3
"""The compiler as a command: invalid sources at every limit of the syntax,
several errors in one request, files that cannot be read or written, and the
data left for the debugger. Every check compares the message or the result.
  test-comando.py COMPILER [FOLDER]   FOLDER keeps the sources, for test-falhas-compilador"""
import errno, json, os, pathlib, struct, subprocess, sys, tempfile, tty
os.environ['AKDLANG_LANG'] = 'C'  # the tests check the reference texts

COMPILER = os.path.realpath(sys.argv[1])
kept = pathlib.Path(sys.argv[2]).resolve() if len(sys.argv) > 2 else None
temporary = tempfile.TemporaryDirectory(prefix='akd-comando-')
ROOT = kept or pathlib.Path(temporary.name)
ROOT.mkdir(parents=True, exist_ok=True)
failures = checks = folders = 0
VERSION = 'akdLang SE 1.0.0-alpha.2\nStandard Edition\nAcademic Knowledge Development Language\nTarget: x86_64-linux\n'


def compiler(*words, text=b'', cwd=None, **kw):
    p = subprocess.run([COMPILER, *map(str, words)], input=text, cwd=cwd, capture_output=True, timeout=20, **kw)
    return p.returncode, p.stdout.decode(errors='replace'), p.stderr.decode(errors='replace')


def check(name, got, want):
    global failures, checks
    checks += 1
    if got != want:
        failures += 1
        print(f'FAIL {name}\n obtido   {got!r}\n esperado {want!r}')


def group(name, before=[0, 0]):
    if failures == before[0]:
        print(f'PASS FALHAS {name} ({checks - before[1]} verificacoes)')
    before[:] = failures, checks


def folder(source, files={}):
    """A new folder with case.akdl. The name says how the harness compiles it."""
    global folders
    folders += 1
    d = ROOT / f'{folders:04}'
    d.mkdir()
    for name, data in {'case.akdl': source, **files}.items():
        (d / name).parent.mkdir(parents=True, exist_ok=True)
        (d / name).write_bytes(data if isinstance(data, bytes) else data.encode())
    return d


def main(body, before='', after=''):
    return f'{before}Int Fcc_MAIN() ::\n{body}\nret 0;\n::EFcc\n{after}'


def reject(source, *want, files={}):
    """The only error, or the first one: (line, message, token)."""
    d = folder(source, files)
    rc, out, err = compiler('--check', d / 'case.akdl')
    items = [json.loads(line[9:]) for line in err.splitlines() if line.startswith('AKD_DIAG ')]
    check(source[-120:], (rc, out, [(x['line'], x['message'], x['token']) for x in items]), (1, '', [want]))


def bad(body, message, token, line=2, **kw):
    reject(main(body, **{k: kw.pop(k) for k in ('before', 'after') if k in kw}), line, message, token, **kw)


def several(source, *want, mode='--check-all', files={}, text=None):
    d = folder(source, files)
    data = source if text is None else text
    rc, out, err = compiler(mode, d / 'case.akdl', text=data if isinstance(data, bytes) else data.encode())
    items = [json.loads(line[9:]) for line in err.splitlines() if line.startswith('AKD_DIAG ')]
    check(source[-120:], (rc, out, [(x['line'], x['message']) for x in items]), (1, '', list(want)))
    return items


def works(source, want, files={}):
    d = folder(source, files)
    rc, out, err = compiler(d / 'case.akdl', '-o', d / 'case')
    if rc:
        return check(source[-120:], (rc, err), (0, ''))
    p = subprocess.run([d / 'case'], cwd=d, capture_output=True, timeout=20)
    check(source[-120:], (p.returncode, p.stdout.decode(errors='replace'), p.stderr.decode(errors='replace')), (0, want, ''))
    if kept:
        (d / 'case').unlink()


# ---- words of the language, up to the last byte of the file ----
CHAR_EMPTY, CHAR_CLOSE = 'literal Char vazio ou invalido', 'esperado um unico escalar e fechamento de Char'
for text, message in [("'", CHAR_EMPTY), ("''", CHAR_EMPTY), ("'\r'", CHAR_EMPTY), ("'\n'", CHAR_EMPTY), ("'\0'", CHAR_EMPTY),
                      ("'\\", 'escape Char incompleto'), ("'\\q'", 'escape Char invalido'), (b"'\xff'", 'UTF-8 invalido em Char'), (b"'\xc3", 'UTF-8 invalido em Char'),
                      ("'a", CHAR_CLOSE), ("'ab'", CHAR_CLOSE), ("'\\n", CHAR_CLOSE)]:
    reject(text, 1, message, "'")
for text, message, token in [('"', 'string sem fechamento', '"'), ('"a', 'string sem fechamento', '"a'), ('"a\\', 'string sem fechamento', '"a\\'), ('"a\n"', 'string sem fechamento', '"a'),
                             ('"\\q"', 'escape de string invalido', '\\q'), ('/*', 'comentario sem fechamento', '/*'), ('/* a *', 'comentario sem fechamento', '/*'),
                             ('0x', 'literal inteiro invalido', '0x'), ('0b2', 'literal inteiro invalido', '0b2'), ('0xF_', 'literal inteiro invalido', '0xF_'), ('0B1.0', 'literal inteiro invalido', '0B1.0'), ('0b1$', 'literal inteiro invalido', '0b1$'),
                             ('0X8000000000000000', 'literal inteiro fora do intervalo', '0X8000000000000000'), ('0x8000000000000000;', 'literal inteiro fora do intervalo', '0x8000000000000000'), ('0xFFFFFFFFFFFFFFFFG', 'literal inteiro invalido', '0xFFFFFFFFFFFFFFFFG'),
                             ('1e', 'expoente decimal invalido', '1e'), ('1E+', 'expoente decimal invalido', '1E+'), ('1.e-', 'expoente decimal invalido', '1.e-'), ('2ex', 'expoente decimal invalido', '2e'),
                             ('é', 'caractere nao reconhecido: é', 'é'), ('😀;', 'caractere nao reconhecido: 😀', '😀'), ('#', 'caractere nao reconhecido: #', '#'), ('&', 'caractere nao reconhecido: &', '&')]:
    reject(text, 1, message, token)
# A file that ends right after a complete word: the word is valid, the program is not.
for text in ['1', '12.', '.5', '1e5', '1e+5', '0', '0x1', "'a'", '"a"', 'abc', '$', '_', 'a_$1']:
    reject(text, 1, 'tipo esperado', text.strip('"') if text[0] == '"' else text)
for text in ['', '// fim', '/* fim */', ' \n ']:
    reject(text, 1 + text.count('\n'), 'Int Fcc_MAIN sem argumentos obrigatoria', '<EOF>')
works(main('Psh >> "a\\tb\\Lc\\"\\\\" >> \'\\t\' >> \'\\\'\' >> \'\\\\\' >> \'\\n\' >> 0X1f >> 0B11 >> 1.E2 >> 2e+0 >> 2.5E-1 >> .5 \\L; // é'), 'a\tb\nc"\\\t\'\\\n3131002' + '0.250.5\n')
group('palavras no fim do arquivo')

# ---- several errors in one request ----
WORD = 'caractere nao reconhecido: #'
several('#\n' * 30, *[(i, WORD) for i in range(1, 21)])
several('Psh "a\n\'ab\' #\n"\\q" #\n"x\\', (1, 'string sem fechamento'), (2, CHAR_CLOSE), (3, 'escape de string invalido'), (4, 'string sem fechamento'))
several(main('\n'.join('$VR_Q=1;' for _ in range(30))), *[(i, 'variavel nao declarada: $VR_Q') for i in range(2, 22)])
several(main(' Int $VR_A;$VR_A=1\n Psh >> 1\n $VR_A=2\n IF 1 :: Psh >> 1\n ::EIF\n foo'), (2, "esperado ';'"), (3, "esperado ';'"), (4, "esperado ';'"), (5, "esperado ';'"), (7, 'instrucao nao suportada'))
several(main(' Psh >> 1 Psh >> 2;\n IF 1 :: foo ::ELSE'), (2, "esperado ';'"), (3, 'instrucao nao suportada'), (3, "esperado 'EIF'"))
several(main(' IF 1 :: foo ELSE :: bar ::EIF\n foo'), (2, 'instrucao nao suportada'), (2, 'instrucao nao suportada'), (3, 'instrucao nao suportada'))
several('Int Fcc_MAIN() ::\n foo', (2, "esperado '::'"))
several('Int Fcc_MAIN() ::\n ;;\n ret 0; ::EFcc', (2, 'instrucao nao suportada'), (2, 'instrucao nao suportada'))
several(main('$VR_A=1;'), (2, 'variavel nao declarada: $VR_A'), mode='--check')
several('', (1, 'Int Fcc_MAIN sem argumentos obrigatoria'))
several('#', (1, WORD), mode='--check-editor')
check('texto valido no editor', compiler('--check-editor', folder('invalido') / 'case.akdl', text=main('').encode()), (0, '', ''))
check('texto sem Fcc_MAIN no editor', compiler('--check-editor', folder('') / 'case.akdl', text=b'Int Fcc_A() :: ret 1; ::EFcc'), (0, '', ''))
check('arquivo ainda sem nome', compiler('--check-editor', ROOT / 'ausente.akdl', text=main('').encode()), (0, '', ''))
LIB = 'LIB Util ::\nInt Fcc_DOIS() :: ret 2; ::EFcc\n::ELIB\n'
check('LIB no editor', compiler('--check-editor', folder('') / 'case.akdl', text=LIB.encode()), (0, '', ''))
reject(LIB, 1, 'LIB nao e um programa: use IMPORT_LIB em um arquivo com Fcc_MAIN', 'Util')
group('varios erros em uma chamada')

# ---- grammar ----
LIVES = 'LIVE STRUCT No :: Int $VR_V; No $VR_P; ::ESTRUCT\n'
P = 'STRUCT P :: Int $VR_X; ::ESTRUCT\n'
for body, message, token in [
        ('Int "x";', 'identificador esperado: $VR_', 'x'), ('Int x;', 'identificador esperado: $VR_', 'x'), ('Int $VR_;', 'identificador esperado: $VR_', '$VR_'), ('Int $VR_A$B;', 'identificador invalido', '$VR_A$B'),
        ('Matrix $VT_aB[1][1];', 'identificador $VT_ deve usar maiusculas', '$VT_aB'), ('Vector $VT_A9z[1];', 'identificador $VT_ deve usar maiusculas', '$VT_A9z'),
        ('Matrix $VT_M[2][2]; Psh >> $VT_M[1.5][0];', 'indice deve ser Int', ']'), ('Matrix $VT_M[2][2]; Psh >> $VT_M[0][1.5];', 'indice deve ser Int', ']'), ('Int $VR_A[2]; Psh >> $VR_A["a"];', 'indice deve ser Int', ']'),
        ('Int $VR_A; Psh >> $VR_A[0];', 'variavel nao e array', '['), ('Int $VR_A[2]; Psh >> $VR_A[0][0];', 'indice a mais para array Int[]', '['),
        ('Vector $VT_V[2]={1,2,3};', 'inicializadores excedem dimensao', '3'), ('Matrix $VT_M[1][1]={{1},{2}};', 'inicializadores excedem linhas', '{'), ('Matrix $VT_M[1][1]={{1,2}};', 'inicializadores excedem colunas', '2'),
        ('Vector $VT_V["2"];', 'dimensao deve ser inteiro constante', '2'), ('Vector $VT_V[1.5];', 'dimensao deve ser inteiro constante', '1.5'), ('Vector $VT_V[100000];', 'dimensao deve ser inteiro constante', '100000'), ('Vector $VT_V[0];', 'dimensao entre 1 e 8192', '0'), ('Vector $VT_V[8193];', 'dimensao entre 1 e 8192', '8193'),
        ('Psh >> -"a";', 'operador unario requer numero', ';'), ('Psh >> +"a";', 'operador unario requer numero', ';'), ('Psh >> !"a";', 'condicao numerica esperada', ';'),
        ('Psh >> 99999999999999999999;', 'inteiro fora do intervalo', ';'), ('Psh >> 1e999;', 'decimal fora do intervalo', ';'),
        ('Psh >> NULL;', 'Psh nao imprime File ou NULL', ';'), ('Str $VR_S; Scn << $VR_S;', 'Scn requer variavel numerica ou Char', ';'),
        ('Psh >> 1 "a";', "esperado ';'", 'a'), ('SWITCH 1 :: DEFAULT :: ::ECASE CASE 1 :: ::ECASE ::ESWITCH', 'DEFAULT deve ser unico e vir por ultimo', 'CASE'), ('SWITCH 1 :: DEFAULT :: ::ECASE DEFAULT :: ::ECASE ::ESWITCH', 'DEFAULT deve ser unico e vir por ultimo', 'DEFAULT'),
        ('SWITCH 1.5 :: ::ESWITCH', 'SWITCH requer Int ou Char, recebido Double (ENUM tambem e aceito)', '1.5'), ('SWITCH 1 :: foo ::ESWITCH', 'esperado CASE, DEFAULT ou ::ESWITCH', 'foo'),
        ('CONST Int $VR_K="a";', 'CONST exige valor literal Int', 'a'), ('CONST Int $VR_K=1.5;', 'CONST exige valor literal Int', '1.5'), ('CONST Bool $VR_K=1;', 'CONST exige valor literal Bool', '1'), ('CONST Char $VR_K="a";', 'CONST exige valor literal Char', 'a'), ("CONST Str $VR_K='a';", 'CONST exige valor literal Str', "'a'"), ('CONST Str $VR_K=1;', 'CONST exige valor literal Str', '1'), ('CONST Double $VR_K=TRUE;', 'CONST exige valor literal Double', 'TRUE'),
        ('Psh >> Fcc_F(1);', 'funcao inexistente: Fcc_F', 'Fcc_F'), ('Void $VR_A;', 'Void apenas como retorno de funcao', 'Void'), ('ENUM A :: B ::EENUM', 'ENUM antes das funcoes', 'ENUM'), ('LIVE STRUCT A :: ::ESTRUCT', 'LIVE STRUCT antes das funcoes', 'LIVE'), ('"a";', 'instrucao nao suportada', 'a'),
        ('CONST Int $VR_K=1+1;', 'CONST exige valor literal, sem expressao', '1'),
        ('$VR_F(1);', 'variavel nao declarada: $VR_F', '$VR_F'),
        ('Int $VR_A=1; $VR_A(1);', 'atribuicao esperada', '('),
        ('Psh >> Char(1.5);', 'Char requer Int', '1.5'),
        ('Psh >> Int(NULL);', 'Int requer Char, Float, Double, Bool, Byte, Str ou ENUM, recebido NULL', 'NULL'),
        ('Psh >> Str(NULL);', 'Str requer Char, Int, Float, Double, Bool, Byte ou ENUM, recebido NULL', 'NULL'),
        ('Psh >> Bool(NULL);', 'Bool requer Int, Float, Double ou Byte, recebido NULL', 'NULL'),
        ('Psh >> Double(NULL);', 'Double requer Int, Float, Double, Bool, Byte ou Str, recebido NULL', 'NULL'),
        ('Psh >> Bool("a");', 'Bool requer Int, Float, Double ou Byte, recebido Str', 'a'),
        ('Psh >> Bool(TRUE);', 'Bool requer Int, Float, Double ou Byte, recebido Bool', 'TRUE'),
        ("Psh >> Bool('a');", 'Bool requer Int, Float, Double ou Byte, recebido Char', "'a'"),
        ('Psh >> Int(1);', 'Int requer Char, Float, Double, Bool, Byte, Str ou ENUM, recebido Int', '1'),
        ("Psh >> Double('a');", 'Double requer Int, Float, Double, Bool, Byte ou Str, recebido Char', "'a'"),
        ('Int $VR_A[2]={1,2,3};', 'inicializadores excedem tamanho do array', '3'), ('Str $VR_A[2];', 'array deve ter tipo numerico', '2')]:
    bad(body, message, token)
for body, message, token in [
        ('P $VR_P; Psh >> Int($VR_P);', 'Int requer Char, Float, Double, Bool, Byte, Str ou ENUM, recebido P', '$VR_P'),
        ('P $VR_P; Psh >> Str($VR_P);', 'Str requer Char, Int, Float, Double, Bool, Byte ou ENUM, recebido P', '$VR_P'),
        ('P $VR_P; Psh >> Bool($VR_P);', 'Bool requer Int, Float, Double ou Byte, recebido P', '$VR_P'),
        ('P $VR_P; Psh >> Double($VR_P);', 'Double requer Int, Float, Double, Bool, Byte ou Str, recebido P', '$VR_P'),
        ('P $VR_P; $VR_P."x"=1;', 'identificador esperado: $VR_', 'x'),
        ('P $VR_P; $VR_P.x=1;', 'identificador esperado: $VR_', 'x'),
        ('P $VR_P; $VR_P.$VR_=1;', 'identificador esperado: $VR_', '$VR_'),
        ('No $VR_P; $VR_P."x"=1;', 'identificador esperado: $VR_', 'x'),
        ('No $VR_P; $VR_P.x=1;', 'identificador esperado: $VR_', 'x'),
        ('No $VR_P; $VR_P.$VR_=1;', 'identificador esperado: $VR_', '$VR_'),
        ('P $VR_P; $VR_P.$VT_X=1;', 'campo inexistente em P: $VT_X', '$VT_X')]:
    bad(body, message, token, line=4, before=LIVES + P)
for type_ in ['Int', 'Float', 'Double', 'Str', 'Char', 'Bool']:
    works(main(f'Psh >> {type_}({dict(Int="2.5", Float="2", Double="2", Str="2", Char="65", Bool="2")[type_]}) \\L;'), dict(Int='2', Float='2', Double='2', Str='2', Char='A', Bool='1')[type_] + '\n')
for source, line, message, token in [
        ('LIVE "x"\n' + main(''), 1, "esperado 'STRUCT'", 'x'), ('LIVE STRUCT "x"\n' + main(''), 1, 'nome de STRUCT invalido ou reservado: x', 'x'), ('LIVE x\n' + main(''), 1, "esperado 'STRUCT'", 'x'),
        ('STRUCT P :: "x" $VR_A; ::ESTRUCT\n' + main(''), 1, 'tipo esperado', 'x'), ('STRUCT P :: P $VR_A; ::ESTRUCT\n' + main(''), 1, 'campo de STRUCT requer tipo ja declarado: P', 'P'), ('STRUCT P :: Int $VR_A[2]; ::ESTRUCT\n' + main(''), 1, 'campo de STRUCT nao aceita array', '['), ('STRUCT P :: Int $VR_A=1; ::ESTRUCT\n' + main(''), 1, 'campo de STRUCT nao aceita valor inicial', '='),
        ('STRUCT P :: ::ESTRUCT\n' + main(''), 1, 'STRUCT exige ao menos um campo', '::'),
        ('CALL_LIB "MATH";\n' + main(''), 1, 'biblioteca desconhecida', 'MATH'), ('CALL_LIB Nada;\n' + main(''), 1, 'biblioteca desconhecida', 'Nada'), ('CALL_LIB "Nada";\n' + main(''), 1, 'biblioteca desconhecida', 'Nada'),
        ('CALL_LIB AKMATH;\nENUM MATH :: A ::EENUM\n' + main(''), 2, 'nome de ENUM invalido ou reservado: MATH', 'MATH'), ('CALL_LIB MATH;\nENUM AKMATH :: A ::EENUM\n' + main(''), 2, 'nome de ENUM invalido ou reservado: AKMATH', 'AKMATH'), ('CALL_LIB MATH;\nENUM X :: PI ::EENUM\n' + main(''), 2, 'nome de valor de ENUM invalido ou reservado: PI', 'PI'), ('CALL_LIB MATH;\nENUM X :: E ::EENUM\n' + main(''), 2, 'nome de valor de ENUM invalido ou reservado: E', 'E'),
        ('CALL_LIB FILE;\nENUM AKFILE :: A ::EENUM\n' + main(''), 2, 'nome de ENUM invalido ou reservado: AKFILE', 'AKFILE'), ('CALL_LIB AKFILE;\nENUM FILE :: A ::EENUM\n' + main(''), 2, 'nome de ENUM invalido ou reservado: FILE', 'FILE'),
        ('ENUM "A" :: B ::EENUM\n' + main(''), 1, 'nome de ENUM invalido ou reservado: A', 'A'), ('ENUM a :: B ::EENUM\n' + main(''), 1, 'nome de ENUM invalido ou reservado: a', 'a'), ('ENUM _A :: B ::EENUM\n' + main(''), 1, 'nome de ENUM invalido ou reservado: _A', '_A'), ('ENUM A$ :: B ::EENUM\n' + main(''), 1, 'nome de ENUM invalido ou reservado: A$', 'A$'), ('ENUM Fcc_A :: B ::EENUM\n' + main(''), 1, 'nome de ENUM invalido ou reservado: Fcc_A', 'Fcc_A'),
        ('CONST Int Fcc_A() :: ret 1; ::EFcc\n' + main(''), 1, 'CONST apenas dentro de funcao', 'CONST'), ('Int Fcc_() :: ret 1; ::EFcc\n' + main(''), 1, 'identificador esperado: Fcc_', 'Fcc_'), ('Int Fcc_FCC_A() :: ret 1; ::EFcc\n' + main(''), 1, 'nome de funcao nao pode repetir o prefixo Fcc_: Fcc_FCC_A', 'Fcc_FCC_A'), ('Int Fcc__efcc() :: ret 1; ::EFcc\n' + main(''), 1, 'nome de funcao nao pode repetir o prefixo Fcc_: Fcc__efcc', 'Fcc__efcc'),
        ('Int Fcc_MAIN(Int $VR_A) :: ret 0; ::EFcc', 1, 'Int Fcc_MAIN sem argumentos obrigatoria', 'Int'), ('Double Fcc_MAIN() :: ret 0; ::EFcc', 1, 'Int Fcc_MAIN sem argumentos obrigatoria', 'Double'), ('Int Fcc_A() :: ret 0; ::EFcc', 1, 'Int Fcc_MAIN sem argumentos obrigatoria', 'Int'), ('DEFINITION N = Int;\nN Fcc_MAIN() :: ret 0; ::EFcc', 2, 'Int Fcc_MAIN sem argumentos obrigatoria', 'N'),
        ('Int Fcc_A(Int $VR_A[2]) :: ret 1; ::EFcc\n' + main(''), 1, 'parametro array usa [] sem tamanho', '2'), ('Int Fcc_A(Int $VR_A[][][]) :: ret 1; ::EFcc\n' + main(''), 1, 'array aceita no maximo duas dimensoes', ')'), ('Int Fcc_A(Str $VR_A[]) :: ret 1; ::EFcc\n' + main(''), 1, 'array deve ter tipo numerico', ']'), ('Int Fcc_A(REF Int $VR_A[]) :: ret 1; ::EFcc\n' + main(''), 1, 'REF nao se aplica a array, que ja e compartilhado', '['),
        ('Int Fcc_A() = "a";\n' + main(''), 1, 'funcao de biblioteca compilada so vale dentro de LIB', '='),
        ('Int Fcc_A()', 1, "esperado '::'", '<EOF>'), ('Int Fcc_A() :: ret 1;', 1, "esperado '::'", '<EOF>'), ('Int Fcc_A() :: ret 1; ::', 1, "esperado '::'", '<EOF>'),
        ('DEFINITION N = Str;\nInt Fcc_A(N $VR_A) :: ret 1; ::EFcc\n' + main('Psh >> Fcc_A(1);'), 4, 'tipos incompativeis: esperado N (Str), recebido Int', '1')]:
    reject(source, line, message, token)
several(main('', before='Int Fcc_A() ::\n foo;\n::EFcc\n'), (2, 'instrucao nao suportada'))
group('gramatica')

# ---- the command and its files ----
usage = compiler()
check('uso', (usage[0], usage[1], usage[2][:41]), (2, '', 'Uso: akdlang arquivo.akdl -o executavel |'))
valid = folder(main('Psh >> 7 \\L;')) / 'case.akdl'
for words in [['x'], ['--check'], [valid, '-o'], [valid, '-x', 'saida'], ['--debug', valid, '-x', 'saida'], ['--outro', valid, '-o', 'saida'], ['--check', valid, 'x', 'y', 'z'], ['--version', 'x'], ['--outro', valid]]:
    check(f'uso {words}', compiler(*words), usage)
check('versao', compiler('--version'), (0, VERSION, ''))
check('ajuda oficial', 'akdlang exec prog.akdl' in compiler('--help')[1], True)

def version_on_terminal(no_colour):
    master, slave = os.openpty()
    tty.setraw(slave)
    env = dict(os.environ)
    if no_colour:
        env['NO_COLOR'] = '1'
    else:
        env.pop('NO_COLOR', None)
    try:
        p = subprocess.run([COMPILER, '--version'], stdout=slave, stderr=subprocess.PIPE, env=env, timeout=20)
        os.close(slave)
        slave = -1
        chunks = []
        while True:
            try:
                data = os.read(master, 4096)
                if not data:
                    break
                chunks.append(data)
            except OSError as e:
                if e.errno != errno.EIO:
                    raise
                break
        return p.returncode, b''.join(chunks).decode(), p.stderr.decode()
    finally:
        os.close(master)
        if slave != -1:
            os.close(slave)

check('versao terminal em cores', version_on_terminal(False), (0, '\x1b[1;38;5;93makdLang SE 1.0.0-alpha.2\x1b[0m\n\x1b[38;5;250mStandard Edition\x1b[0m\nAcademic Knowledge Development Language\nTarget: x86_64-linux\n', ''))
check('versao terminal NO_COLOR', version_on_terminal(True), (0, VERSION, ''))

legacy = valid.with_suffix('.akd')
legacy.write_bytes(valid.read_bytes())
rejected = ROOT / 'nao-criado'
for words in [[legacy], [legacy, '-o', rejected], ['exec', legacy], ['--check', legacy],
              ['--check-all', legacy], ['--check-editor', legacy], ['--debug', legacy, '-o', rejected]]:
    check(f'extensao legada: {words}', compiler(*words, text=valid.read_bytes()), (2, '', f'akdLang: erro: arquivo fonte deve usar a extensao .akdl: {legacy}\n'))
check('nenhum executavel legado', rejected.exists() or legacy.with_suffix('').exists(), False)
for suffix in ('.txt', '.AKDL', ''):
    wrong = valid.parent / ('wrong'+suffix)
    wrong.write_bytes(valid.read_bytes())
    check('extensao invalida '+suffix, compiler(wrong, '-o', rejected), (2, '', f'akdLang: erro: arquivo fonte deve usar a extensao .akdl: {wrong}\n'))
for command in ('IMPORT', 'IMPORT_LIB'):
    d_old = folder(main('', before=f'{command} "legacy.akd";\n'), {'legacy.akd': 'Int Fcc_A() :: ret 1; ::EFcc\n'})
    rc, out, err = compiler('--check', d_old/'case.akdl')
    check(f'{command} legado', (rc, out, 'arquivo fonte deve usar a extensao .akdl: legacy.akd' in err), (1, '', True))

ERROR = 'akdLang: erro: '
missing = ROOT / 'ausente.akdl'
check('fonte ausente', compiler('--check', missing), (1, '', ERROR + 'nao foi possivel abrir arquivo fonte\n'))
check('saida sobre o fonte', compiler(valid, '-o', valid.parent / '.' / 'case.akdl'), (1, '', ERROR + 'saida igual ao fonte\n'))
check('saida em pasta ausente', compiler(valid, '-o', ROOT / 'ausente' / 'a'), (1, '', ERROR + 'nao foi possivel criar executavel\n'))
if os.path.exists('/dev/full'):
    full = folder('') / 'cheio'
    full.symlink_to('/dev/full')
    check('disco cheio', compiler(valid, '-o', full), (1, '', ERROR + 'falha ao gravar ou tornar executavel\n'))
IMPORT = 'IMPORT "a.akdl";\n'
A = 'Int Fcc_A() :: ret 1; ::EFcc\n'
d = folder(main('Psh >> Fcc_A();', before=IMPORT), {'a.akdl': A})
for suffix in ['.lines', '.modules']:
    out = folder('') / 'saida'
    pathlib.Path(str(out) + suffix).mkdir()
    check('mapa ' + suffix, compiler('--debug', valid, '-o', out), (1, '', ERROR + 'falha ao gravar mapa de debug\n'))
    if os.path.exists('/dev/full'):
        out = folder('') / 'saida'
        pathlib.Path(str(out) + suffix).symlink_to('/dev/full')
        check('mapa cheio ' + suffix, compiler('--debug', d / 'case.akdl', '-o', out), (1, '', ERROR + 'falha ao gravar mapa de debug\n'))
out = folder('') / 'saida'
check('compilado', compiler(valid, '-o', out), (0, f'akdLang: compilado para {out}\n', ''))
check('executado', subprocess.run([out], capture_output=True).stdout, b'7\n')
out.unlink()
loop = folder('') / 'volta'
loop.symlink_to('volta')
check('caminho sem fim no editor', compiler('--check-editor', loop / 'a.akdl', text=main('').encode()), (0, '', ''))

check('saida sobre o importado', compiler(d / 'case.akdl', '-o', d / 'a.akdl'), (1, '', ERROR + 'saida igual a arquivo importado\n'))
check('importado intacto', (d / 'a.akdl').read_text(), A)
several(main('', before=IMPORT), (1, 'arquivo importado inexistente: a.akdl'))
several(main('', before='IMPORT "volta/a.akdl";\n'), (1, 'arquivo importado inexistente: volta/a.akdl'))
d = folder(main('', before=IMPORT))
(d / 'a.akdl').symlink_to('a.akdl')
rc, out, err = compiler('--check', d / 'case.akdl')
check('importado em volta', (rc, 'arquivo importado ilegivel: a.akdl' in err), (1, True))
(d / 'a.akdl').unlink(); (d / 'a.akdl').mkdir()
rc, out, err = compiler('--check', d / 'case.akdl')
check('importado e pasta', (rc, 'arquivo importado ilegivel: a.akdl' in err), (1, True))
for written, token in [('a.akdl', 'a.akdl'), ("'a'", "'a'"), ('""', ''), ('"/a.akdl"', '/a.akdl')]:
    for command in ['IMPORT', 'IMPORT_LIB']:
        reject(f'{command} {written};\n' + main(''), 1, command + ' requer caminho relativo entre aspas', 'a' if token == 'a.akdl' else token)
several(main('', before='IMPORT_LIB "a.akdl";\n'), (1, 'arquivo sem LIB: use IMPORT "a.akdl"'), files={'a.akdl': A})
several(main('', before='IMPORT "a.akdl";\n'), (1, 'arquivo com LIB Util: use IMPORT_LIB "a.akdl"'), files={'a.akdl': LIB})
several(main('', before='IMPORT "a.akdl";\nIMPORT "a.akdl";\nIMPORT "b.akdl";\n'), (1, 'importacao circular: a.akdl -> b.akdl -> a.akdl'), files={'a.akdl': 'IMPORT "b.akdl";\n' + A, 'b.akdl': IMPORT})
# The error is in a file reached by two paths. The editor marks the IMPORT that leads to it.
diamond = {'a.akdl': 'IMPORT "c.akdl";\nIMPORT "d.akdl";\n' + A, 'b.akdl': 'IMPORT "e.akdl";\n', 'c.akdl': 'IMPORT "f.akdl";\n', 'd.akdl': 'IMPORT "f.akdl";\n', 'f.akdl': 'Int Fcc_F() :: ret 1; ::EFcc\n', 'e.akdl': 'Int Fcc_E() ::\n ret $VR_X;\n::EFcc\n'}
for first, second, line in [('a', 'b', 2), ('b', 'a', 1)]:
    items = several(main('', before=f'IMPORT "{first}.akdl";\nIMPORT "{second}.akdl";\n'), (2, 'variavel nao declarada: $VR_X'), mode='--check-editor', files=diamond)
    check('IMPORT do erro', [x['import']['line'] for x in items], [line])
several(main('', before='IMPORT "a\\tb.akdl";\n'), (1, 'variavel nao declarada: $VR_X'), files={'a\tb.akdl': 'Int Fcc_A() :: ret $VR_X; ::EFcc\n'})
group('comando e arquivos')

# ---- compiled libraries that are not what they seem ----
def elf(symbols, *, magic=b'\x7fELF', kind=2, machine=62, type_=3, link=2, count=3, table_at=None, size=None, names=b'\0soma\0dado\0fora\0'):
    """The smallest library: header, names, symbols and three sections."""
    data = b''.join(struct.pack('<IBBHQQ', name, info, 0, section, 0, 0) for name, info, section in symbols)
    at = 64 + len(names)
    head = magic + bytes([kind, 1, 1]) + bytes(9) + struct.pack('<HHIQQQIHHHHHH', type_, machine, 1, 0, 0, at + len(data) if table_at is None else table_at, 0, 64, 0, 0, 64, count, 0)
    section = lambda t, o, n, l: struct.pack('<IIQQQQIIQQ', 0, t, 0, 0, o, n, l, 0, 0, 0)
    return head + names + data + section(0, 0, 0, 0) + section(11, at, len(data) if size is None else size, link) + section(3, 64, len(names), 0)


FUNCTION, OBJECT, IFUNC = 2, 1, 10
WRAPPER = 'IMPORT_LIB "x.so";\nLIB Util ::\nInt Fcc_SOMA() = "{}";\n::ELIB\n'
USE = main('Psh >> 1 \\L;', before='IMPORT_LIB "util.akdl";\n')


def library(data, message, symbol='soma', line=1):
    d = folder(USE, {'util.akdl': WRAPPER.format(symbol), 'x.so': data})
    rc, out, err = compiler('--check', d / 'case.akdl')
    items = [json.loads(x[9:]) for x in err.splitlines() if x.startswith('AKD_DIAG ')]
    check(message or 'biblioteca aceita', (rc, [(x['line'], x['message']) for x in items]), (1, [(line, message)]) if message else (0, []))


soma = [(1, 0x10 | FUNCTION, 7)]
library(elf(soma), None)
library(elf([(1, 0x10 | IFUNC, 7)]), None)
ABSENT = 'funcao ausente na biblioteca compilada: '
library(elf(soma + [(6, 0x10 | OBJECT, 7), (11, 0x10 | FUNCTION, 0), (9999, 0x10 | FUNCTION, 7)]), ABSENT + 'dado', 'dado', 3)
library(elf(soma + [(11, 0x10 | FUNCTION, 0)]), ABSENT + 'fora', 'fora', 3)
INVALID = 'biblioteca compilada invalida ou sem funcoes para Linux x86-64: x.so'
for data in [b'', b'\x7fELF', b'!<arch>\n' + bytes(100), elf(soma, kind=1), elf(soma, machine=183), elf(soma, type_=2), elf([]), elf([(6, 0x10 | OBJECT, 7)]),
             elf(soma, count=0), elf(soma, table_at=1 << 40), elf(soma, table_at=70), elf(soma, link=1 << 20), elf(soma)[:-100], elf(soma, size=10)]:
    library(data, INVALID)
library(elf(soma, size=1 << 40), None)  # the symbols end where the file ends
for text, message in [('int soma(', 'prototipo C invalido ou com outra quantidade de parametros: int soma('), ('int soma', ABSENT + 'int soma'), ('int soma()', None), ('int soma(void)', None), ('long soma(void)', None),
                      ('int soma(int)', 'prototipo C invalido ou com outra quantidade de parametros: int soma(int)'), ('int soma(void) x', 'prototipo C invalido ou com outra quantidade de parametros: int soma(void) x'), ('int (', 'prototipo C invalido: int ('), ('(', 'tipo C nao aceito no prototipo: ('), ('const (', 'tipo C nao aceito no prototipo: const'),
                      ('short soma(void)', 'tipo C nao aceito no prototipo: short'), ('unsigned int soma(void)', 'tipo C nao aceito no prototipo: unsigned int'), ('double soma(void)', 'prototipo C diferente da declaracao: double para Int'), ('void soma(void)', 'prototipo C diferente da declaracao: void para Int'), ('const char *soma(void)', 'prototipo C diferente da declaracao: const char * para Int')]:
    library(elf(soma), message, text, 3)
for name, message in [('x.so', 'biblioteca compilada: use IMPORT_LIB "x.so" em um arquivo com LIB'), ('x.so.1', 'biblioteca compilada: use IMPORT_LIB "x.so.1" em um arquivo com LIB')]:
    several(main('', before=f'IMPORT "{name}";\n'), (1, message), files={name: elf(soma)})
several(main('', before='IMPORT_LIB "x.so";\n'), (1, 'IMPORT_LIB de biblioteca compilada so vale em arquivo com LIB'), files={'x.so': elf(soma)})
several(main('', before='IMPORT_LIB "x.so";\n'), (1, 'biblioteca compilada inexistente: x.so'))
d = folder(USE, {'util.akdl': WRAPPER.format('soma'), 'x.so': elf(soma)})
check('saida sobre a biblioteca', compiler(d / 'case.akdl', '-o', d / 'x.so'), (1, '', ERROR + 'saida igual a arquivo importado\n'))
check('biblioteca intacta', (d / 'x.so').read_bytes(), elf(soma))
(d / 'x.so').unlink(); (d / 'x.so').mkdir()
rc, out, err = compiler('--check', d / 'case.akdl')
check('biblioteca e pasta', (rc, 'biblioteca compilada ilegivel: x.so' in err), (1, True))
group('bibliotecas compiladas invalidas')

# ---- the debugger sees every kind of variable ----
source = LIVES + P + '''ENUM Cor :: AZUL, VERDE ::EENUM
FBACK Int Conta(Int $VR_N);
Int Fcc_MAIS(Int $VR_N) :: ret $VR_N+1; ::EFcc
Int Fcc_USA(Conta $VR_F, REF Int $VR_R, REF P $VR_P, Int $VR_A[], Double $VR_B[][]) ::
 $VR_R=$VR_F($VR_P.$VR_X);
 ret $VR_A[1];
::EFcc
Int Fcc_MAIN() ::
 No $VR_L; P $VR_P; Cor $VR_C=VERDE; Int $VR_A[2]={4,5}; Double $VR_B[1][1]; Int $VR_R; Str $VR_S="é"; Json $VR_J;
 $VR_P.$VR_X=8;
 Psh >> Fcc_USA(Fcc_MAIS,REF $VR_R,REF $VR_P,$VR_A,$VR_B) >> $VR_R \\L;
 ret 0;
::EFcc
'''
d = folder('CALL_LIB AKJSON;\n' + source)
check('compilar com debug', compiler('--debug', d / 'case.akdl', '-o', d / 'case')[::2], (0, ''))
read, write = os.pipe()
gate, go = os.pipe()
os.write(go, b'go\n' * 60)
os.close(go)
p = subprocess.Popen(['/bin/sh', '-c', f'exec ./case 3<&{gate} 4>&{write}'], cwd=d, stdout=subprocess.PIPE, stderr=subprocess.PIPE, pass_fds=(gate, write))
os.close(write)
with os.fdopen(read) as stream:
    events = stream.read()
out, err = p.communicate(timeout=20)
check('debug', (p.returncode, out, err), (0, b'59\n', b''))
for line in ['$VR_L\t16\t<referencia>', '$VR_C\t15\t1', '$VR_P.$VR_X\t0\t8', '$VR_A\t0\t[2] {4, 5}', '$VR_B\t2\t[1 x 1] {0}', '$VR_R\t0\t9']:
    check('variavel ' + line, f'VAR\t{line}' in events, True)
(d / 'case').unlink()
# A path with a line break has no place in the protocol, but the program works.
d = folder(main('Psh >> Fcc_A() \\L;', before='IMPORT "a\\nb.akdl";\n'), {'a\nb.akdl': A})
check('caminho com quebra', compiler('--debug', d / 'case.akdl', '-o', d / 'case')[::2], (0, ''))
check('mapa sem o caminho', (d / 'case.modules').read_text(), '')
(d / 'case').unlink()
group('dados para o depurador')

# ---- inheritance ----
# A missing or late SUPER does not hide the other errors, and appears once.
PARENT = 'CLASS A :: PUBLIC A(Int $VR_X) :: ::EFcc ::ECLASS\n'
several(main('$VR_Z=1;', before=PARENT+'CLASS B EXTENDS A :: PUBLIC B() ::\n $VR_W=1;\n::EFcc ::ECLASS\n'),
        (2, 'construtor da base A exige argumentos: use SUPER(...) no construtor de B'), (3, 'variavel nao declarada: $VR_W'), (6, 'variavel nao declarada: $VR_Z'))
several(main('$VR_Z=1;', before=PARENT+'CLASS B EXTENDS A :: PUBLIC B() :: Int $VR_W=1;\n SUPER(1);\n::EFcc ::ECLASS\n'),
        (3, 'SUPER precisa ser a primeira instrucao do construtor'), (6, 'variavel nao declarada: $VR_Z'))
group('heranca com varios erros')

# ---- polymorphism ----
# A wrong method does not hide the errors in the bodies of the others.
VIRTUAL = 'ABSTRACT CLASS A :: PUBLIC ABSTRACT Int Fcc_Z(); PUBLIC VIRT Int Fcc_V() :: ret 1; ::EFcc ::ECLASS\n'
several(main('$VR_Z=1;\nA $VR_A=NEW A();', before=VIRTUAL+'CLASS B EXTENDS A ::\n PUBLIC OVRD Int Fcc_Z() :: ret SUPER.Fcc_Z(); ::EFcc\n PUBLIC OVRD Int Fcc_V() :: ret SUPER.$VR_X; ::EFcc\n::ECLASS\n'),
        (3, 'metodo ABSTRACT nao pode ser chamado com SUPER: Fcc_Z'), (4, 'SUPER nao da acesso a atributo; use this'), (7, 'variavel nao declarada: $VR_Z'), (8, 'CLASS ABSTRACT nao aceita NEW: A'))
group('polimorfismo com varios erros')
# The statement with an error is the first to create the object, so the labels
# of the descriptor and of its table go away with it.
VIRTUAL = 'CLASS A :: PUBLIC VIRT Int Fcc_V() :: ret 1; ::EFcc ::ECLASS\n'
CONSUMER = '\nVoid Fcc_U(Str $VR_S, A $VR_A) :: ::EFcc'
for mode in ('--check-all', '--check-editor'):
    several(main('Int $VR_X=NEW A();\nPsh >> "a";', before=VIRTUAL), (3, 'tipos incompativeis: esperado Int, recebido A'), mode=mode)
several(main('Psh >> "a";\nInt $VR_X=NEW A();', before=VIRTUAL), (4, 'tipos incompativeis: esperado Int, recebido A'))
several(main('Int $VR_X=NEW A();\nA $VR_A=NEW A(); Psh >> "a" >> $VR_A.Fcc_V();\n$VR_Z=1;', before=VIRTUAL),
        (3, 'tipos incompativeis: esperado Int, recebido A'), (5, 'variavel nao declarada: $VR_Z'))
several(main('Fcc_U("a"+"b"+"c"+"d"+"e",NEW A(),1);', before=VIRTUAL)+CONSUMER, (3, "esperado ')'"))
several(main('Int $VR_X=NEW A();\nA $VR_A=NEW A();', before=VIRTUAL.replace('VIRT ', '')), (3, 'tipos incompativeis: esperado Int, recebido A'))
group('objeto criado em instrucao com erro')
several(main('\n'.join(f'$VR_Z{i}=1;' for i in range(19)), before=PARENT+'CLASS B EXTENDS A :: PUBLIC B() :: Int $VR_W=1;\n SUPER(1);\n::EFcc ::ECLASS\n'),
        (3, 'SUPER precisa ser a primeira instrucao do construtor'), *[(6+i, f'variavel nao declarada: $VR_Z{i}') for i in range(19)])
several(main('$VR_Z=1;', before='CLASS SUPER :: PUBLIC Int $VR_N; ::ECLASS\n'+PARENT+'CLASS B EXTENDS A :: PUBLIC B() :: SUPER(1);\n Int $VR_W=SUPER(1);\n::EFcc ::ECLASS\n'),
        (4, 'SUPER precisa ser a primeira instrucao do construtor'), (7, 'variavel nao declarada: $VR_Z'))
group('SUPER atrasado no limite de erros e com classe de mesmo nome')
sys.exit(failures != 0)
