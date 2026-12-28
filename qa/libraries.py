"""Sprint 08: LIB, ELIB and IMPORT_LIB of .akdl files.
Expected values are derived from docs/archive/technical/SPRINT-08.md, not from the output."""


def register(case):
    def check(group, name, source, files=None, expected='', error=None, rc=0, links=None):
        case(f'LIB{group}', name, source=source, expected=None if rc == 1 else expected,
             compile_error=rc == 1, rc=rc, err=error, links=links,
             files={key: text.encode() for key, text in (files or {}).items()})

    def main(body, header='IMPORT_LIB "util.akdl";\n'):
        return header + 'Int Fcc_MAIN() ::\n' + body + '\nret 0;\n::EFcc\n'

    def f(name, value, header=''):
        return f'{header}Int Fcc_{name}() :: ret {value}; ::EFcc\n'

    def lib(body, name='UTIL', header=''):
        return f'{header}LIB {name} ::\n{body}::ELIB\n'

    use = 'Psh >> Fcc_U();'
    util = {'util.akdl': lib(f('U', 7))}

    # Structure of the file.
    finance = 'LIB FINANCEIRO ::\n\n    Double Fcc_JUROS(\n        Double $VR_CAPITAL,\n        Double $VR_TAXA\n    ) ::\n        ret $VR_CAPITAL * $VR_TAXA;\n    ::EFcc\n\n    Double Fcc_DESCONTO(\n        Double $VR_VALOR,\n        Double $VR_TAXA\n    ) ::\n        ret $VR_VALOR * (1.0 - $VR_TAXA);\n    ::EFcc\n\n::ELIB\n'
    check(402, 'exemplo-da-proposta', 'IMPORT_LIB "financeiro.akdl";\n\nInt Fcc_MAIN() ::\n\n    Psh >> Fcc_JUROS(1000.0, 0.10) \\L;\n\n    ret 0;\n\n::EFcc\n', {'financeiro.akdl': finance}, '100\n')
    check(402, 'duas-funcoes', main('Psh >> Fcc_JUROS(1000,0.5) >> " " >> Fcc_DESCONTO(100,0.25);', 'IMPORT_LIB "financeiro.akdl";\n'), {'financeiro.akdl': finance}, '500 75')
    check(402, 'vazia', main('Psh >> 3;'), {'util.akdl': lib('')}, '3')
    check(402, 'comentarios-em-volta', main(use), {'util.akdl': '// inicio\n'+lib(f('U', 7))+'/* fim */\n// ::ELIB\n'}, '7')
    check(402, 'depois-dos-imports', main(use), {'util.akdl': lib(f('U', 'Int(Fcc_SQRT(4))+Fcc_A()+Fcc_B()'), header='IMPORT "a.akdl";\nCALL_LIB AKMATH;\nIMPORT_LIB "b.akdl";\n'), 'a.akdl': f('A', 10), 'b.akdl': lib(f('B', 100), 'OUTRA')}, '112')
    single = 'LIB unica no arquivo, depois de CALL_LIB, IMPORT e IMPORT_LIB e antes de qualquer declaracao'
    for key, text, message in [
        ('declaracao-antes', 'DEFINITION X = Int;\n'+lib(''), 'linha 2: '+single), ('funcao-antes', f('U', 1)+lib(''), 'linha 2: LIB antes das funcoes'), ('aninhada', lib(lib('', 'B')), 'linha 2: '+single),
        ('segunda-lib', lib('')+lib('', 'B'), 'linha 3: nada pode vir depois de ::ELIB'), ('funcao-depois', lib('')+f('U', 1), 'linha 3: nada pode vir depois de ::ELIB'), ('import-depois', lib('')+'IMPORT "a.akdl";\n', 'linha 3: nada pode vir depois de ::ELIB'),
        ('sem-elib', 'LIB UTIL ::\n'+f('U', 1), "linha 3: esperado '::'"), ('sem-abertura', 'LIB UTIL\n'+f('U', 1)+'::ELIB\n', "linha 2: esperado '::'"), ('sem-nome', 'LIB ::\n::ELIB\n', 'linha 1: nome de LIB invalido ou reservado: ::'),
        ('elib-sem-lib', f('U', 1)+'::ELIB\n', 'linha 2: tipo esperado'),
        ('import-dentro', lib('IMPORT "a.akdl";\n'), 'linha 2: IMPORT antes de LIB'), ('import-lib-dentro', lib('IMPORT_LIB "a.akdl";\n'), 'linha 2: IMPORT_LIB antes de LIB'), ('call-lib-dentro', lib('CALL_LIB AKMATH;\n'), 'linha 2: CALL_LIB antes de LIB')]:
        check(402, 'rejeita-'+key, main(''), {'util.akdl': text}, error='util.akdl: '+message, rc=1)
    check(402, 'rejeita-lib-como-programa', '\n'+lib(f('U', 1)), error='erro: linha 2: LIB nao e um programa: use IMPORT_LIB em um arquivo com Fcc_MAIN', rc=1)
    check(402, 'rejeita-erro-dentro-de-lib-como-programa', lib(f('U', '$VR_X')), error='erro: linha 2: variavel nao declarada: $VR_X', rc=1)

    # Each command has its own kind of file.
    plain = {'util.akdl': f('U', 7)}
    check(403, 'os-dois-comandos', main('Psh >> Fcc_U()+Fcc_A();', 'IMPORT_LIB "util.akdl";\nIMPORT "a.akdl";\n'), {**util, 'a.akdl': f('A', 1)}, '8')
    check(403, 'rejeita-import-de-lib', main(use, '\nIMPORT "util.akdl";\n'), util, error='erro: linha 2: arquivo com LIB UTIL: use IMPORT_LIB "util.akdl"', rc=1)
    check(403, 'rejeita-import-lib-de-fonte', main(use, '\nIMPORT_LIB "util.akdl";\n'), plain, error='erro: linha 2: arquivo sem LIB: use IMPORT "util.akdl"', rc=1)
    check(403, 'rejeita-lib-ja-carregada', main(use, 'IMPORT_LIB "util.akdl";\nIMPORT "util.akdl";\n'), util, error='erro: linha 2: arquivo com LIB UTIL: use IMPORT_LIB', rc=1)
    check(403, 'rejeita-fonte-ja-carregada', main(use, 'IMPORT "util.akdl";\nIMPORT_LIB "util.akdl";\n'), plain, error='erro: linha 2: arquivo sem LIB: use IMPORT ', rc=1)
    for key, path in [('so', 'libfinanceiro.so'), ('so-versionada', 'lib/libfinanceiro.so.1.2')]:
        check(403, 'rejeita-'+key, main('', f'IMPORT_LIB "{path}";\n'), {path: '\x7fELF'}, error='erro: linha 1: biblioteca compilada invalida ou sem funcoes para Linux x86-64: '+path, rc=1)
    check(403, 'nome-que-so-parece-so', main(use, 'IMPORT_LIB "casos.akdl";\n'), {'casos.akdl': lib(f('U', 7))}, '7')

    # What is inside is public. What the library imports is not.
    body = 'DEFINITION Idade = Int;\nENUM Cor :: AZUL, VERDE ::EENUM\nSTRUCT P :: Int $VR_X; ::ESTRUCT\nLIVE STRUCT No :: Int $VR_V; No $VR_P; ::ESTRUCT\nFBACK Int Acao(Int $VR_X);\nInt Fcc_AP(Acao $VR_F) :: ret $VR_F(4); ::EFcc\nVOID Fcc_MUDA(REF P $VR_P) :: $VR_P.$VR_X=9; ::EFcc\n'
    for key, code, out in [('definition', 'Idade $VR_I=3; Psh >> $VR_I;', '3'), ('enum', 'Cor $VR_C=VERDE; Psh >> Str($VR_C);', 'VERDE'), ('struct-e-ref', 'P $VR_P; Fcc_MUDA(REF $VR_P); Psh >> $VR_P.$VR_X;', '9'),
                           ('live-struct', 'No $VR_A; No $VR_B; $VR_A.$VR_P=$VR_B; $VR_B.$VR_V=5; Psh >> $VR_A.$VR_P.$VR_V;', '5'), ('fback', 'Psh >> Fcc_AP(Fcc_DOBRO);', '8')]:
        check(404, key, main(code)+'Int Fcc_DOBRO(Int $VR_X) :: ret 2*$VR_X; ::EFcc\n', {'util.akdl': lib(body)}, out)
    inner = {'util.akdl': lib(f('U', 'Fcc_I()+1'), header='IMPORT "interno.akdl";\n'), 'interno.akdl': f('I', 6)}
    check(404, 'parte-interna-funciona', main(use), inner, '7')
    check(404, 'rejeita-parte-interna', main('Psh >> Fcc_I();'), inner, error='erro: linha 3: Fcc_I esta em interno.akdl; importe "interno.akdl"', rc=1)
    outer = {'util.akdl': lib(f('U', 'Fcc_B()+1'), header='IMPORT_LIB "lib/b.akdl";\n'), 'lib/b.akdl': lib(f('B', 6), 'OUTRA')}
    check(404, 'lib-usa-lib', main(use), outer, '7')
    check(404, 'rejeita-lib-indireta', main('Psh >> Fcc_B();'), outer, error='erro: linha 3: Fcc_B esta em lib/b.akdl; importe com IMPORT_LIB "lib/b.akdl"', rc=1)
    check(404, 'rejeita-nome-de-quem-importa', main(use)+f('A', 1), {'util.akdl': lib(f('U', 'Fcc_A()'))}, error='util.akdl: linha 2: Fcc_A esta em case.akdl, que importa este arquivo', rc=1)
    check(404, 'biblioteca-nativa-so-na-lib', main('Psh >> Fcc_U() >> Fcc_SQRT(4);'), {'util.akdl': lib(f('U', 'Int(Fcc_SQRT(4))'), header='CALL_LIB AKMATH;\n')}, error='funcao inexistente: Fcc_SQRT; importe CALL_LIB AKMATH;', rc=1)
    check(404, 'callback', main('Psh >> (Fcc_NEWTON(Fcc_Q,3,1e-12,50)==2);', 'CALL_LIB AKSOLVER;\nIMPORT_LIB "util.akdl";\n'), {'util.akdl': lib('Double Fcc_Q(Double $VR_X) :: ret $VR_X-2; ::EFcc\n')}, '1')

    # Names.
    twice = 'nome repetido entre modulos: '
    two = 'IMPORT_LIB "util.akdl";\nIMPORT_LIB "b.akdl";\n'
    check(405, 'duas-bibliotecas', main('Psh >> Fcc_U()+Fcc_B();', two), {**util, 'b.akdl': lib(f('B', 1), 'OUTRA')}, '8')
    check(405, 'nome-da-lib-nao-e-tipo', main('UTIL $VR_X=2; Psh >> $VR_X+Fcc_U();', 'IMPORT_LIB "util.akdl";\nDEFINITION UTIL = Int;\n'), util, '9')
    check(405, 'nome-minusculo-depois-da-inicial', main(use), {'util.akdl': lib(f('U', 7), 'Util_2')}, '7')
    check(405, 'rejeita-funcao-repetida', main('', two), {**util, 'b.akdl': lib(f('U', 1), 'OUTRA')}, error=f'b.akdl: linha 2: {twice}Fcc_U em util.akdl:2 e b.akdl:2', rc=1)
    check(405, 'rejeita-funcao-interna-repetida', main('')+f('I', 1), inner, error=twice+'Fcc_I em interno.akdl:1 e case.akdl:6', rc=1)
    check(405, 'rejeita-tipo-repetido', main('', 'IMPORT_LIB "util.akdl";\nENUM P :: A ::EENUM\n'), {'util.akdl': lib(body)}, error=twice+'P em util.akdl:4 e case.akdl:2', rc=1)
    check(405, 'rejeita-lib-repetida', main('', two), {**util, 'b.akdl': '\n'+lib('')}, error='b.akdl: linha 2: LIB repetida: UTIL em util.akdl:1 e b.akdl:2', rc=1)
    check(405, 'rejeita-conflito-com-call-lib', main('', 'CALL_LIB AKMATH;\nIMPORT_LIB "util.akdl";\n'), {'util.akdl': lib('Double Fcc_SQRT(Double $VR_X) :: ret 1; ::EFcc\n')}, error='erro: linha 2: nome importado conflita com CALL_LIB deste arquivo: Fcc_SQRT em util.akdl:2', rc=1)
    for name in ['AKMATH', 'AKTRIX', 'MATH', 'Int', 'STRUCT', 'LIB', 'util', '$VR_X', 'Fcc_X', '"UTIL"']:
        check(405, 'rejeita-nome-'+name.strip('$"')+('-texto' if '"' in name else ''), main(''), {'util.akdl': lib('', name)}, error='util.akdl: linha 1: nome de LIB invalido ou reservado: '+name.strip('"'), rc=1)

    # The same rules of IMPORT.
    check(406, 'relativo-a-lib', main(use, 'IMPORT_LIB "lib/util.akdl";\n'), {'lib/util.akdl': lib(f('U', 'Fcc_V()'), header='IMPORT "v.akdl";\n'), 'lib/v.akdl': f('V', 2), 'v.akdl': f('V', 100)}, '2')
    check(406, 'diamante', main('Psh >> Fcc_B()+Fcc_C();', 'IMPORT_LIB "b.akdl";\nIMPORT "c.akdl";\n'), {**util, 'b.akdl': lib(f('B', 'Fcc_U()*10'), 'OUTRA', 'IMPORT_LIB "util.akdl";\n'), 'c.akdl': f('C', 'Fcc_U()+1', 'IMPORT_LIB "util.akdl";\n')}, '78')
    check(406, 'repetida-e-por-link', main(use, 'IMPORT_LIB "util.akdl";\nIMPORT_LIB "./util.akdl";\nIMPORT_LIB "atalho.akdl";\n'), util, '7', links={'atalho.akdl': 'util.akdl'})
    check(406, 'rejeita-circular', main(''), {'util.akdl': lib('', header='IMPORT_LIB "b.akdl";\n'), 'b.akdl': lib('', 'OUTRA', 'IMPORT_LIB "util.akdl";\n')}, error='b.akdl: linha 1: importacao circular: util.akdl -> b.akdl -> util.akdl', rc=1)
    check(406, 'rejeita-main-na-lib', main(''), {'util.akdl': lib(f('MAIN', 0))}, error='util.akdl: linha 2: LIB nao pode ter Fcc_MAIN', rc=1)
    check(406, 'rejeita-main-na-lib-principal', lib(f('MAIN', 0)), error='erro: linha 2: LIB nao pode ter Fcc_MAIN', rc=1)
    check(406, 'rejeita-inexistente', main('', '\nIMPORT_LIB "nada.akdl";\n'), error='erro: linha 2: arquivo importado inexistente: nada.akdl', rc=1)
    check(406, 'rejeita-pasta', main('', 'IMPORT_LIB "lib";\n'), {'lib/x.akdl': ''}, error='erro: linha 1: arquivo importado ilegivel: lib', rc=1)
    for key, path in [('absoluto', '"/tmp/util.akdl"'), ('sem-aspas', 'UTIL')]:
        check(406, 'rejeita-caminho-'+key, main('', f'IMPORT_LIB {path};\n'), util, error='linha 1: IMPORT_LIB requer caminho relativo entre aspas', rc=1)
    check(406, 'erro-de-compilacao-na-lib', main(''), {'util.akdl': lib('Int Fcc_U() ::\n ret $VR_X;\n::EFcc\n')}, error='util.akdl: linha 3: variavel nao declarada: $VR_X', rc=1)
    check(406, 'erro-de-execucao-na-lib', main('Psh >> Fcc_DIV(6,3); Psh >> Fcc_DIV(1,0);'), {'util.akdl': lib('Int Fcc_DIV(Int $VR_A, Int $VR_B) ::\n ret $VR_A/$VR_B;\n::EFcc\n')}, '2', '/util.akdl:3: divisao Int por zero', 2)
    check(406, 'erro-de-execucao-depois-da-lib', main('Psh >> 1/(Fcc_U()-7);'), util, '', '/case.akdl:3: divisao Int por zero', 2)
    check(406, 'rejeita-depois-de-tipo', main('', 'DEFINITION X = Int;\nIMPORT_LIB "util.akdl";\n'), util, error='erro: linha 2: IMPORT_LIB antes de DEFINITION', rc=1)
    check(406, 'rejeita-dentro-de-funcao', main('IMPORT_LIB "util.akdl";', ''), util, error='erro: linha 2: IMPORT_LIB antes das funcoes', rc=1)

    # Reserved words.
    for word in ['LIB', 'ELIB', 'IMPORT_LIB']:
        check(407, 'reservada-definition-'+word, main('', f'DEFINITION {word} = Int;\n'), error='nome de DEFINITION invalido ou reservado: '+word, rc=1)
        check(407, 'reservada-valor-de-enum-'+word, main('', f'ENUM X :: {word} ::EENUM\n'), error='nome de valor de ENUM invalido ou reservado: '+word, rc=1)
    check(407, 'nomes-parecidos', main('Lib $VR_LIB=1; Psh >> $VR_LIB >> Fcc_LIB() >> Fcc_ELIB();', 'DEFINITION Lib = Int;\n'+f('LIB', 2)+f('ELIB', 3)), expected='123')
