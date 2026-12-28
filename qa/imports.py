"""Sprint 08: IMPORT and dependencies between files.
Expected values are derived from docs/archive/technical/SPRINT-08.md, not from the output."""


def register(case):
    def check(group, name, source, files=None, expected='', error=None, rc=0, links=None):
        case(f'IMP{group}', name, source=source, expected=None if rc == 1 else expected,
             compile_error=rc == 1, rc=rc, err=error, links=links,
             files={key: text if isinstance(text, bytes) else text.encode() for key, text in (files or {}).items()})

    def main(body, header='IMPORT "util.akdl";\n'):
        return header + 'Int Fcc_MAIN() ::\n' + body + '\nret 0;\n::EFcc\n'

    def f(name, value, header=''):
        return f'{header}Int Fcc_{name}() :: ret {value}; ::EFcc\n'

    util = {'util.akdl': f('U', 7)}
    use = 'Psh >> Fcc_U();'

    # Rule 1, and the place and spelling of IMPORT.
    check(392, 'mesma-pasta', main(use), util, '7')
    check(392, 'subpasta', main(use, 'IMPORT "lib/util.akdl";\n'), {'lib/util.akdl': f('U', 7)}, '7')
    check(392, 'relativo-ao-modulo', main(use, 'IMPORT "lib/util.akdl";\n'),
          {'lib/util.akdl': f('U', 'Fcc_V()+1', 'IMPORT "outro.akdl";\n'), 'lib/outro.akdl': f('V', 1), 'outro.akdl': f('V', 100)}, '2')
    check(392, 'pasta-acima', main(use, 'IMPORT "lib/util.akdl";\n'),
          {'lib/util.akdl': f('U', 'Fcc_V()+1', 'IMPORT "../outro.akdl";\n'), 'outro.akdl': f('V', 100), 'lib/outro.akdl': f('V', 1)}, '101')
    check(392, 'nao-relativo-ao-principal', main(use, 'IMPORT "lib/util.akdl";\n'),
          {'lib/util.akdl': f('U', 1, 'IMPORT "outro.akdl";\n'), 'outro.akdl': f('V', 1)}, error='lib/util.akdl: linha 1: arquivo importado inexistente: outro.akdl', rc=1)
    check(392, 'nome-com-espaco-e-acento', main(use, 'IMPORT "minha função.akdl";\n'), {'minha função.akdl': f('U', 7)}, '7')
    check(392, 'antes-de-call-lib', main('Psh >> Fcc_U()+Int(Fcc_SQRT(4));', 'IMPORT "util.akdl";\nCALL_LIB AKMATH;\n'), util, '9')
    check(392, 'depois-de-call-lib', main('Psh >> Fcc_U()+Int(Fcc_SQRT(4));', 'CALL_LIB AKMATH;\nIMPORT "util.akdl";\n'), util, '9')
    check(392, 'entre-comentarios', main(use, '// IMPORT "nada.akdl";\n/* IMPORT "nada.akdl"; */ IMPORT /* x */ "util.akdl" ;\n'), util, '7')
    check(392, 'modulo-vazio', main('Psh >> 3;'), {'util.akdl': ''}, '3')
    path = 'IMPORT requer caminho relativo entre aspas'
    for key, header, message in [
        ('caminho-absoluto', 'IMPORT "/tmp/util.akdl";\n', path), ('caminho-vazio', 'IMPORT "";\n', path), ('sem-aspas', 'IMPORT util;\n', path), ('char', "IMPORT 'u';\n", path), ('sem-caminho', 'IMPORT;\n', path),
        ('sem-ponto-e-virgula', 'IMPORT "util.akdl"\n', "esperado ';'"), ('dois-caminhos', 'IMPORT "util.akdl", "b.akdl";\n', "esperado ';'"),
        ('depois-de-tipo', 'DEFINITION Idade = Int;\nIMPORT "util.akdl";\n', 'linha 2: IMPORT antes de DEFINITION'), ('depois-de-funcao', f('A', 1)+'IMPORT "util.akdl";\n', 'linha 2: IMPORT antes das funcoes')]:
        check(392, 'rejeita-'+key, main('', header), util, error=message, rc=1)
    check(392, 'rejeita-dentro-de-funcao', main('IMPORT "util.akdl";', ''), util, error='linha 2: IMPORT antes das funcoes', rc=1)

    # Rule 2.
    shared = 'ENUM Cor :: AZUL, VERDE ::EENUM\n'+f('D', 5)
    check(393, 'diamante', main('Psh >> Fcc_B()+Fcc_C();', 'IMPORT "b.akdl";\nIMPORT "c.akdl";\n'),
          {'b.akdl': f('B', 'Fcc_D()*10', 'IMPORT "d.akdl";\n'), 'c.akdl': f('C', 'Fcc_D()+1', 'IMPORT "d.akdl";\n'), 'd.akdl': shared}, '56')
    check(393, 'diamante-e-direto', main('Psh >> Fcc_B()+Fcc_D() >> Str(VERDE);', 'IMPORT "b.akdl";\nIMPORT "d.akdl";\n'),
          {'b.akdl': f('B', 'Fcc_D()*10', 'IMPORT "d.akdl";\n'), 'd.akdl': shared}, '55VERDE')
    check(393, 'mesmo-tipo-pelos-dois-lados', main('Psh >> Fcc_C(Fcc_B());', 'IMPORT "b.akdl";\nIMPORT "c.akdl";\n'),
          {'b.akdl': 'IMPORT "d.akdl";\nCor Fcc_B() :: ret VERDE; ::EFcc\n', 'c.akdl': 'IMPORT "d.akdl";\nInt Fcc_C(Cor $VR_C) :: IF $VR_C==VERDE :: ret 1; ::EIF ret 0; ::EFcc\n', 'd.akdl': shared}, '1')
    check(393, 'repetido-no-mesmo-arquivo', main(use, 'IMPORT "util.akdl";\nIMPORT "util.akdl";\n'), util, '7')
    check(393, 'caminhos-diferentes', main(use, 'IMPORT "util.akdl";\nIMPORT "./util.akdl";\nIMPORT "lib/../util.akdl";\n'), {**util, 'lib/x.akdl': ''}, '7')
    check(393, 'link-simbolico', main(use, 'IMPORT "util.akdl";\nIMPORT "atalho.akdl";\n'), util, '7', links={'atalho.akdl': 'util.akdl'})
    check(393, 'link-usa-a-pasta-do-original', main(use, 'IMPORT "atalho.akdl";\n'),
          {'lib/util.akdl': f('U', 'Fcc_V()', 'IMPORT "outro.akdl";\n'), 'lib/outro.akdl': f('V', 8)}, '8', links={'atalho.akdl': 'lib/util.akdl'})
    check(393, 'rejeita-copia', main(use, 'IMPORT "util.akdl";\nIMPORT "copia.akdl";\n'), {**util, 'copia.akdl': f('U', 7)},
          error='nome repetido entre modulos: Fcc_U em util.akdl:1 e copia.akdl:1', rc=1)

    # Rule 3.
    circle = 'importacao circular: '
    check(394, 'cadeia-sem-ciclo', main('Psh >> Fcc_A();', 'IMPORT "a.akdl";\n'),
          {'a.akdl': f('A', 'Fcc_B()+1', 'IMPORT "b.akdl";\n'), 'b.akdl': f('B', 'Fcc_C()+1', 'IMPORT "c.akdl";\n'), 'c.akdl': f('C', 1)}, '3')
    check(394, 'dois-arquivos', main('', 'IMPORT "a.akdl";\n'), {'a.akdl': '\nIMPORT "b.akdl";\n', 'b.akdl': '\n\nIMPORT "a.akdl";\n'},
          error='b.akdl: linha 3: '+circle+'a.akdl -> b.akdl -> a.akdl', rc=1)
    check(394, 'tres-arquivos', main('', 'IMPORT "a.akdl";\n'), {'a.akdl': 'IMPORT "b.akdl";\n', 'b.akdl': 'IMPORT "lib/c.akdl";\n', 'lib/c.akdl': 'IMPORT "../a.akdl";\n'},
          error=circle+'a.akdl -> b.akdl -> lib/c.akdl -> a.akdl', rc=1)
    check(394, 'com-o-principal', main('', 'IMPORT "a.akdl";\n'), {'a.akdl': 'IMPORT "case.akdl";\n'}, error=circle+'case.akdl -> a.akdl -> case.akdl', rc=1)
    check(394, 'proprio-arquivo', main('', 'IMPORT "case.akdl";\n'), error='erro: linha 1: '+circle+'case.akdl -> case.akdl', rc=1)
    check(394, 'por-link', main('', 'IMPORT "a.akdl";\n'), {'a.akdl': 'IMPORT "atalho.akdl";\n'}, error=circle+'a.akdl -> a.akdl', rc=1, links={'atalho.akdl': 'a.akdl'})

    # Rule 4. The type is irrelevant: the program has one namespace.
    twice = 'nome repetido entre modulos: '
    kinds = {'definition': 'DEFINITION Nome = Int;\n', 'enum': 'ENUM Nome :: N ::EENUM\n', 'valor-de-enum': 'ENUM Outro :: Nome ::EENUM\n',
             'struct': 'STRUCT Nome :: Int $VR_X; ::ESTRUCT\n', 'live-struct': 'LIVE STRUCT Nome :: Int $VR_X; ::ESTRUCT\n', 'fback': 'FBACK Int Nome();\n'}
    for key, text in kinds.items():
        check(395, 'modulo-e-principal-'+key, main('', 'IMPORT "util.akdl";\n'+text), {'util.akdl': '\n'+kinds['definition']}, error=f'erro: linha 2: {twice}Nome em util.akdl:2 e case.akdl:2', rc=1)
        check(395, 'modulo-anterior-'+key, main('', 'IMPORT "util.akdl";\nDEFINITION Nome = Int;\n'), {'util.akdl': text}, error=f'{twice}Nome em util.akdl:1 e case.akdl:2', rc=1)
    check(395, 'funcao-no-principal', main('', 'IMPORT "util.akdl";\n'+f('U', 1)), util, error=f'erro: linha 2: {twice}Fcc_U em util.akdl:1 e case.akdl:2', rc=1)
    check(395, 'funcao-entre-modulos', main('', 'IMPORT "a.akdl";\nIMPORT "lib/b.akdl";\n'), {'a.akdl': f('U', 1), 'lib/b.akdl': '\n\n'+f('U', 1)},
          error=f'lib/b.akdl: linha 3: {twice}Fcc_U em a.akdl:1 e lib/b.akdl:3', rc=1)
    check(395, 'modulo-nao-visivel', main('', 'IMPORT "util.akdl";\n'+f('V', 1)), {'util.akdl': 'IMPORT "outro.akdl";\n', 'outro.akdl': f('V', 1)}, error=twice+'Fcc_V em outro.akdl:1 e case.akdl:2', rc=1)
    check(395, 'mesma-variavel-e-campo', main('Int $VR_A=1; P $VR_P; $VR_P.$VR_A=3; Psh >> $VR_A >> Fcc_U() >> $VR_P.$VR_A;', 'IMPORT "util.akdl";\nSTRUCT P :: Int $VR_A; ::ESTRUCT\n'),
          {'util.akdl': 'STRUCT Q :: Int $VR_A; ::ESTRUCT\nInt Fcc_U() :: Int $VR_A=2; ret $VR_A; ::EFcc\n'}, '123')
    check(395, 'maiusculas-diferentes', main('Psh >> Fcc_u() >> Fcc_U();', 'IMPORT "util.akdl";\n'+f('u', 1)), util, '17')
    check(395, 'repetido-no-mesmo-modulo', main(''), {'util.akdl': f('U', 1)*2}, error='util.akdl: linha 2: funcao duplicada ou reservada', rc=1)

    # Rules 5 and 6.
    check(396, 'main-so-no-principal', main(use), util, '7')
    check(396, 'rejeita-main-no-modulo', main(''), {'util.akdl': f('U', 1)+f('MAIN', 0)}, error='util.akdl: linha 2: arquivo importado nao pode ter Fcc_MAIN', rc=1)
    check(396, 'rejeita-main-no-modulo-indireto', main(''), {'util.akdl': 'IMPORT "b.akdl";\n', 'b.akdl': f('MAIN', 0)}, error='b.akdl: linha 1: arquivo importado nao pode ter Fcc_MAIN', rc=1)
    check(396, 'rejeita-main-so-no-modulo', 'IMPORT "util.akdl";\n', {'util.akdl': f('MAIN', 0)}, error='util.akdl: linha 1: arquivo importado nao pode ter Fcc_MAIN', rc=1)
    check(396, 'rejeita-programa-sem-main', 'IMPORT "util.akdl";\n', util, error='erro: linha 2: Int Fcc_MAIN sem argumentos obrigatoria', rc=1)
    check(396, 'rejeita-inexistente', main('', '\n\nIMPORT "nada.akdl";\n'), error='erro: linha 3: arquivo importado inexistente: nada.akdl', rc=1)
    check(396, 'rejeita-inexistente-no-modulo', main(''), {'util.akdl': '\nIMPORT "nada.akdl";\n'}, error='util.akdl: linha 2: arquivo importado inexistente: nada.akdl', rc=1)
    check(396, 'rejeita-link-quebrado', main(''), error='linha 1: arquivo importado inexistente: util.akdl', rc=1, links={'util.akdl': 'nada.akdl'})
    check(396, 'rejeita-pasta', main('', '\nIMPORT "lib";\n'), {'lib/x.akdl': ''}, error='erro: linha 2: arquivo importado ilegivel: lib', rc=1)
    check(396, 'rejeita-link-em-ciclo', main(''), error='linha 1: arquivo importado ilegivel: util.akdl', rc=1, links={'util.akdl': 'util.akdl'})
    check(396, 'rejeita-arquivo-como-pasta', main('', 'IMPORT "util.akdl/x.akdl";\n'), util, error='linha 1: arquivo importado ilegivel: util.akdl/x.akdl', rc=1)

    # Rule 7. AKD_RUNTIME has the file and the line.
    for key, text, message in [
        ('lexico', '\n\n@\n', 'util.akdl: linha 3: caractere nao reconhecido'), ('sintatico', 'Int Fcc_U() ::\n ret 1\n::EFcc\n', "util.akdl: linha 2: esperado ';'"),
        ('semantico', 'Int Fcc_U() ::\n\n ret $VR_X;\n::EFcc\n', 'util.akdl: linha 3: variavel nao declarada: $VR_X'), ('tipo', 'Int Fcc_U() ::\n ret "a";\n::EFcc\n', 'util.akdl: linha 2: tipos incompativeis'),
        ('biblioteca', 'CALL_LIB NADA;\n', 'util.akdl: linha 1: biblioteca desconhecida'), ('fim-de-arquivo', 'Int Fcc_U() ::\n ret 1;\n', "util.akdl: linha 3: esperado '::'")]:
        check(397, 'compilacao-'+key, main(''), {'util.akdl': text}, error=message, rc=1)
    check(397, 'compilacao-no-principal', main('\n$VR_X=1;'), util, error='erro: linha 4: variavel nao declarada: $VR_X', rc=1)
    div = {'util.akdl': 'Int Fcc_DIV(Int $VR_A, Int $VR_B) ::\n\n ret $VR_A/$VR_B;\n::EFcc\n'}
    zero = ': divisao Int por zero'
    check(397, 'execucao-no-modulo', main('Psh >> Fcc_DIV(6,3);\nPsh >> Fcc_DIV(1,0);'), div, '2', '/util.akdl:3'+zero, 2)
    check(397, 'execucao-no-modulo-indireto', main('Psh >> Fcc_U();', 'IMPORT "lib/b.akdl";\n'), {'lib/b.akdl': f('U', 'Fcc_DIV(1,0)', 'IMPORT "../util.akdl";\n\n'), **div}, '', '/util.akdl:3'+zero, 2)
    check(397, 'execucao-no-principal', main('Psh >> 1/0;'), div, '', '/case.akdl:3'+zero, 2)
    check(397, 'execucao-depois-do-modulo', main('Psh >> 1/(Fcc_DIV(6,3)-2);'), div, '', '/case.akdl:3'+zero, 2)
    check(397, 'execucao-antes-do-modulo', main('Psh >> Fcc_DIV(1/0,1);'), div, '', '/case.akdl:3'+zero, 2)
    check(397, 'execucao-entre-modulos', main('Psh >> Fcc_U();', 'IMPORT "b.akdl";\n'), {'b.akdl': 'IMPORT "util.akdl";\nInt Fcc_U() ::\n Int $VR_X=Fcc_DIV(6,3);\n ret 1/($VR_X-2);\n::EFcc\n', **div}, '', '/b.akdl:4'+zero, 2)
    check(397, 'execucao-assert', main('Fcc_U(0);'), {'util.akdl': 'VOID Fcc_U(Int $VR_X) ::\n ASSERT $VR_X, "positivo";\n::EFcc\n'}, '', '/util.akdl:2: ', 2)
    solver = 'CALL_LIB AKSOLVER;\nCALL_LIB AKFLUX;\nIMPORT "util.akdl";\n'
    root = {'util.akdl': 'Double Fcc_Q(Double $VR_X) :: ret $VR_X*$VR_X-4; ::EFcc\nDouble Fcc_K(Double $VR_X) :: ret 1; ::EFcc\nDouble Fcc_Z(Double $VR_X) ::\n ret 1/(Int($VR_X)-Int($VR_X));\n::EFcc\n'}
    check(397, 'execucao-calculo-depois-do-callback', main('\nPsh >> Fcc_NEWTON(Fcc_K,3,1e-12,50);', solver), root, '', '/case.akdl:6: ', 2)
    check(397, 'execucao-integral-depois-do-callback', main('\nPsh >> Fcc_SIMPSON(Fcc_Q,0,1e200,2);', solver), root, '', '/case.akdl:6: ', 2)
    check(397, 'execucao-dentro-do-callback', main('Psh >> Fcc_NEWTON(Fcc_Z,3,1e-12,50);', solver), root, '', '/util.akdl:4'+zero, 2)

    # Each file has its own CALL_LIB, and sees only what it imports.
    lib = 'CALL_LIB AKMATH;\n'
    raiz = {'util.akdl': 'CALL_LIB AKMATH;\nInt Fcc_U() :: ret Int(Fcc_SQRT(9)); ::EFcc\n'}
    needs = 'funcao inexistente: Fcc_SQRT; importe CALL_LIB AKMATH;'
    check(398, 'biblioteca-so-no-modulo', main(use), raiz, '3')
    check(398, 'biblioteca-nao-chega-a-quem-importa', main('Psh >> Fcc_SQRT(9);'), raiz, error='erro: linha 3: '+needs, rc=1)
    check(398, 'biblioteca-nao-chega-ao-modulo', main(use, lib+'IMPORT "util.akdl";\n'), {'util.akdl': 'Int Fcc_U() :: ret Int(Fcc_SQRT(9)); ::EFcc\n'}, error='util.akdl: linha 1: '+needs, rc=1)
    check(398, 'biblioteca-volta-depois-do-import', main('Psh >> Fcc_SQRT(9) >> Fcc_U();', lib+'IMPORT "util.akdl";\n'), util, '37')
    singular = 'Matrix $VT_A[2][2]={{1,1},{1,1}}; Vector $VT_B[2]={1,2}; Vector $VT_X=Fcc_SOLVE($VT_A,$VT_B);'
    check(398, 'solve-do-modulo-nao-muda', main('Fcc_U();', 'CALL_LIB AKTRIX;\nIMPORT "util.akdl";\n'), {'util.akdl': f'CALL_LIB AKSOLVER;\nVOID Fcc_U() ::\n {singular}\n::EFcc\n'}, '', '/util.akdl:3: AKSOLVER: matriz singular, sistema incompativel', 2)
    own = 'Double Fcc_SQRT(Double $VR_X) :: ret 42; ::EFcc\n'
    clash = 'nome importado conflita com CALL_LIB deste arquivo: '
    check(398, 'funcao-com-nome-de-biblioteca', main('Psh >> Fcc_SQRT(9);'), {'util.akdl': own}, '42')
    check(398, 'rejeita-conflito-de-funcao', main('Psh >> Fcc_SQRT(9);', lib+'IMPORT "util.akdl";\n'), {'util.akdl': '\n'+own}, error=f'erro: linha 2: {clash}Fcc_SQRT em util.akdl:2', rc=1)
    check(398, 'rejeita-conflito-de-valor', main('', lib+'IMPORT "util.akdl";\n'), {'util.akdl': 'ENUM Letra :: E, F ::EENUM\n'}, error=f'{clash}E em util.akdl:1', rc=1)
    check(398, 'rejeita-conflito-com-biblioteca-depois', main('', 'IMPORT "util.akdl";\n'+lib), {'util.akdl': own}, error=f'erro: linha 1: {clash}Fcc_SQRT', rc=1)
    check(398, 'sem-conflito-se-nao-importa', main('Psh >> Fcc_U() >> Fcc_SQRT(9);', lib+'IMPORT "util.akdl";\n'), {'util.akdl': 'IMPORT "b.akdl";\nInt Fcc_U() :: ret Int(Fcc_SQRT(9)); ::EFcc\n', 'b.akdl': own}, '423')
    check(398, 'fcc-len-de-modulo-nao-visivel', main('Int $VR_A[3]; Psh >> Fcc_LEN($VR_A) >> Fcc_U();'), {'util.akdl': f('U', 'Fcc_LEN()', 'IMPORT "b.akdl";\n'), 'b.akdl': f('LEN', 9)}, '39')
    chain = {'util.akdl': 'IMPORT "c.akdl";\nP Fcc_U() :: P $VR_P; $VR_P.$VR_X=4; ret $VR_P; ::EFcc\nCor Fcc_COR() :: ret VERDE; ::EFcc\nVOID Fcc_G(Acao $VR_F) :: $VR_F(); ::EFcc\nInt Fcc_P(P $VR_P) :: ret $VR_P.$VR_X; ::EFcc\nVOID Fcc_R(REF Int $VR_N) :: ::EFcc\n',
             'c.akdl': 'STRUCT P :: Int $VR_X; ::ESTRUCT\nENUM Cor :: AZUL, VERDE ::EENUM\nFBACK VOID Acao();\nDEFINITION Idade = Int;\nInt Fcc_C() :: ret 5; ::EFcc\nVOID Fcc_V() :: ::EFcc\nDouble Fcc_D(Double $VR_X) :: ret 1; ::EFcc\nVector Fcc_S(Vector $VT_X) :: ret $VT_X; ::EFcc\n'}
    hint = ' esta em c.akdl; importe "c.akdl"'
    for key, body, name in [
        ('funcao', 'Psh >> Fcc_C();', 'Fcc_C'), ('procedimento', 'Fcc_V();', 'Fcc_V'), ('funcao-como-argumento', 'Fcc_G(Fcc_V);', 'Fcc_V'), ('struct', 'P $VR_P;', 'P'), ('definition', 'Idade $VR_I;', 'Idade'),
        ('valor-de-enum', 'Psh >> (Fcc_COR()==VERDE);', 'VERDE'), ('valor-em-case', 'SWITCH Fcc_COR() :: CASE VERDE :: ::ECASE ::ESWITCH', 'VERDE'), ('valor-em-const', 'CONST Tom $VR_K=VERDE;', 'VERDE'),
        ('callback', 'Psh >> Fcc_NEWTON("Fcc_D",0,1e-9,9);', 'Fcc_D'), ('callback-de-sistema', 'Vector $VT_X[1]; $VT_X=Fcc_NEWTONSYSTEM(Fcc_S,$VT_X,1e-9,9);', 'Fcc_S')]:
        check(398, 'rejeita-indireto-'+key, main(body, 'CALL_LIB AKSOLVER;\nIMPORT "util.akdl";\nIMPORT "tom.akdl";\n'), {**chain, 'tom.akdl': 'IMPORT "c.akdl";\nDEFINITION Tom = Cor;\n'}, error='linha 5: '+name+hint, rc=1)
    check(398, 'valor-de-tipo-nao-importado', main('Psh >> Fcc_P(Fcc_U()) >> Str(Fcc_COR());'), chain, '4VERDE')
    check(398, 'importa-direto', main('P $VR_P=Fcc_U(); Psh >> $VR_P.$VR_X >> Fcc_C(); Fcc_G(Fcc_V);', 'IMPORT "util.akdl";\nIMPORT "c.akdl";\n'), chain, '45')
    check(398, 'rejeita-caminho-a-partir-do-modulo', main('', 'IMPORT "lib/a.akdl";\nIMPORT "b.akdl";\n'), {'lib/a.akdl': f('A', 'Fcc_B()'), 'b.akdl': f('B', 1)}, error='lib/a.akdl: linha 1: Fcc_B esta em b.akdl; importe "../b.akdl"', rc=1)
    check(398, 'rejeita-nome-de-quem-importa', main(use, 'IMPORT "util.akdl";\n'+f('A', 1)), {'util.akdl': f('U', 'Fcc_A()')}, error='util.akdl: linha 1: Fcc_A esta em case.akdl, que importa este arquivo', rc=1)
    for key, decl in kinds.items():
        if key != 'valor-de-enum':
            check(398, 'rejeita-tipo-de-irmao-'+key, main('', 'IMPORT "a.akdl";\nIMPORT "b.akdl";\n'), {'a.akdl': 'Int Fcc_A(Nome $VR_X) :: ret 1; ::EFcc\n', 'b.akdl': decl}, error='a.akdl: linha 1: Nome esta em b.akdl; importe "b.akdl"', rc=1)
    check(398, 'rejeita-definition-de-tipo-de-irmao', main('', 'IMPORT "a.akdl";\nIMPORT "b.akdl";\n'), {'a.akdl': 'DEFINITION X = Nome;\n', 'b.akdl': kinds['struct']}, error='a.akdl: linha 1: Nome esta em b.akdl; importe "b.akdl"', rc=1)
    check(398, 'rejeita-tipo-inexistente', main('', 'IMPORT "util.akdl";\nInt Fcc_A(Nada $VR_X) :: ret 1; ::EFcc\n'), util, error='erro: linha 2: tipo esperado', rc=1)

    # Every declaration at the top of a file crosses.
    for key, decl, body, expected in [
        ('funcao', f('X', 6), 'Psh >> Fcc_X();', '6'), ('procedimento', 'VOID Fcc_X() :: Psh >> "oi"; ::EFcc\n', 'Fcc_X();', 'oi'),
        ('ref-e-array', 'VOID Fcc_X(REF Int $VR_A, Int $VR_V[]) :: $VR_A=3; $VR_V[1]=4; ::EFcc\n', 'Int $VR_A; Int $VR_V[2]; Fcc_X(REF $VR_A,$VR_V); Psh >> $VR_A >> $VR_V[1];', '34'),
        ('enum', kinds['enum'].replace('N :', 'N, M :'), 'Nome $VR_E=M; CONST Nome $VR_K=N; SWITCH $VR_E :: CASE N :: Psh >> "n"; ::ECASE CASE M :: Psh >> Str($VR_E) >> Str($VR_K); ::ECASE ::ESWITCH', 'MN'),
        ('struct', kinds['struct'], 'Nome $VR_S; $VR_S.$VR_X=8; Psh >> $VR_S.$VR_X;', '8'), ('live-struct', 'LIVE STRUCT Nome :: Int $VR_X; Nome $VR_P; ::ESTRUCT\n', 'Nome $VR_S; Nome $VR_T; $VR_S.$VR_P=$VR_T; $VR_T.$VR_X=8; Psh >> $VR_S.$VR_P.$VR_X;', '8'),
        ('fback', 'FBACK Int Nome(Int $VR_X);\nInt Fcc_AP(Nome $VR_F) :: ret $VR_F(4); ::EFcc\nInt Fcc_DOBRO(Int $VR_X) :: ret 2*$VR_X; ::EFcc\n', 'Psh >> Fcc_AP(Fcc_DOBRO) >> Fcc_AP(Fcc_TRIPLO);', '812'),
        ('definition', kinds['definition'], 'Nome $VR_I=9; Psh >> $VR_I;', '9')]:
        check(399, key, main(body)+'Int Fcc_TRIPLO(Int $VR_X) :: ret 3*$VR_X; ::EFcc\n', {'util.akdl': decl}, expected)
    check(399, 'tipos-sobre-tipos-importados', main('Caixa $VR_C; $VR_C.$VR_N.$VR_X=5; $VR_C.$VR_T=B; Tom $VR_T=$VR_C.$VR_T; Psh >> $VR_C.$VR_N.$VR_X >> Str($VR_T);', 'IMPORT "util.akdl";\nSTRUCT Caixa :: Nome $VR_N; Cor $VR_T; ::ESTRUCT\nDEFINITION Tom = Cor;\n'), {'util.akdl': kinds['struct']+'ENUM Cor :: A, B ::EENUM\n'}, '5B')
    check(399, 'live-com-coletor', main('No $VR_N=Fcc_LISTA(400); Int $VR_S; WHILE $VR_N!=NULL :: $VR_S+=$VR_N.$VR_V; $VR_N=$VR_N.$VR_P; ::EWHILE Psh >> $VR_S;'),
          {'util.akdl': 'LIVE STRUCT No :: Int $VR_V; No $VR_P; Str $VR_S; ::ESTRUCT\nNo Fcc_LISTA(Int $VR_N) :: No $VR_L=NULL; Int $VR_I; FOR $VR_I=1; $VR_I<=$VR_N; $VR_I++ :: No $VR_X; $VR_X.$VR_V=$VR_I; $VR_X.$VR_S="a"+"b"; $VR_X.$VR_P=$VR_L; $VR_L=$VR_X; ::EFOR ret $VR_L; ::EFcc\n'}, '80200')
    check(399, 'callbacks', main('Psh >> (Fcc_ABS(Fcc_NEWTON(Fcc_Q,3,1e-12,50)-2)<1e-9) >> (Fcc_ABS(Fcc_DERIV("Fcc_Q",1,1e-3)-2)<1e-6);', 'CALL_LIB AKMATH;\n'+solver), root, '11')
    check(399, 'rejeita-variavel-de-outro-arquivo', main('Psh >> $VR_L;'), {'util.akdl': 'Int Fcc_U() :: Int $VR_L=1; ret $VR_L; ::EFcc\n'}, error='erro: linha 3: variavel nao declarada: $VR_L', rc=1)

    # IMPORT is reserved, as decided for this sprint.
    for key, decl, kind in [('definition', 'DEFINITION IMPORT = Int;\n', 'DEFINITION'), ('enum', 'ENUM IMPORT :: A ::EENUM\n', 'ENUM'), ('valor-de-enum', 'ENUM X :: IMPORT ::EENUM\n', 'valor de ENUM'),
                            ('struct', 'STRUCT IMPORT :: Int $VR_X; ::ESTRUCT\n', 'STRUCT'), ('live-struct', 'LIVE STRUCT IMPORT :: Int $VR_X; ::ESTRUCT\n', 'STRUCT'), ('fback', 'FBACK Int IMPORT();\n', 'FBACK')]:
        check(400, 'reservada-'+key, main('', decl), error=f'nome de {kind} invalido ou reservado: IMPORT', rc=1)
    check(400, 'nomes-parecidos', main('Import $VR_IMPORT=1; Psh >> $VR_IMPORT >> Fcc_IMPORT();', 'DEFINITION Import = Int;\n'+f('IMPORT', 2)), expected='12')
    check(400, 'um-arquivo-sem-caminho-na-mensagem', main('$VR_X=1;', ''), error='akdLang: erro: linha 2: variavel nao declarada: $VR_X (encontrado: $VR_X)\n', rc=1)
