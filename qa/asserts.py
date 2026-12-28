"""Sprint 04: ASSERT. Expected values are derived from the approved rules, not
from the compiler output."""


def register(case):
    def check(group, name, body, expected='', error=None, rc=0, header='', helper='', stdin=''):
        # The body starts at line 2 when there is no header.
        source = header + 'Int Fcc_MAIN() ::\n' + body + '\nret 0;\n::EFcc\n' + helper
        case(f'ASSERT{group}', name, source=source, expected=None if rc == 1 else expected,
             compile_error=rc == 1, rc=rc, err=error, stdin=stdin)

    def fails(name, body, line, message='', expected='', **kw):
        text = 'ASSERT falhou' + (': ' + message if message else '')
        check(370, name, body, expected, f'case.akdl:{line}: {text}\n', 2, **kw)

    cor = 'ENUM Cor :: VERDE, AZUL ::EENUM\n'
    no = 'LIVE STRUCT No :: Int $VR_V; ::ESTRUCT\n'

    # Each condition is checked in ASSERT and in IF: both must agree.
    for key, setup, yes, not_, header in [
        ('int', 'Int $VR_X=-1; Int $VR_Z;', '$VR_X', '$VR_Z', ''),
        ('double', 'Double $VR_X=0.25; Double $VR_Z=-0.0;', '$VR_X', '$VR_Z', ''),
        ('float', 'Float $VR_X=0.5; Float $VR_Z;', '$VR_X', '$VR_Z', ''),
        ('bool', '', 'TRUE', 'FALSE', ''),
        ('byte', 'Byte $VR_X=Byte(255); Byte $VR_Z;', '$VR_X', '$VR_Z', ''),
        ('comparacao', 'Int $VR_X=3;', '$VR_X>=3', '$VR_X>3', ''),
        ('logica', 'Int $VR_X=3;', '$VR_X==3 && !($VR_X==4)', '$VR_X==4 || $VR_X<0', ''),
        ('str', 'Str $VR_S="a";', '$VR_S=="a"', '$VR_S!="a"', ''),
        ('char', "Char $VR_C='x';", "$VR_C=='x'", "$VR_C=='y'", ''),
        ('enum', 'Cor $VR_C=AZUL;', '$VR_C==AZUL', '$VR_C==VERDE', cor),
        ('null', 'No $VR_A;', '$VR_A!=NULL', '$VR_A==NULL', no),
        ('parenteses', 'Int $VR_X=2;', '($VR_X==2)', '($VR_X==1)', '')]:
        check(369, key, f'{setup} ASSERT {yes}; ASSERT {yes}, "nao aparece"; IF {yes} :: Psh >> "ok"; ::EIF', 'ok', header=header)
        fails('falsa-'+key, f'{setup} IF {not_} :: Psh >> "erro"; ELSE :: Psh >> "ok"; ::EIF\nASSERT {not_}, "m";\nPsh >> "depois";',
              3+header.count('\n'), 'm', 'ok', header=header)

    check(369, 'avaliada-uma-vez', 'No $VR_A; ASSERT Fcc_N($VR_A)==1, "x"; Psh >> $VR_A.$VR_V;', '1', header=no,
          helper='Int Fcc_N(No $VR_A) :: $VR_A.$VR_V++; ret $VR_A.$VR_V; ::EFcc\n')
    check(369, 'curto-circuito', 'No $VR_A=NULL; ASSERT $VR_A==NULL || $VR_A.$VR_V>0; Psh >> "ok";', 'ok', header=no)
    check(369, 'em-blocos', 'FOR Int $VR_I=0; $VR_I<3; $VR_I++ :: ASSERT $VR_I<3, "i"; IF $VR_I==1 :: ASSERT $VR_I; ::EIF Psh >> $VR_I; ::EFOR '
          'SWITCH 1 :: CASE 1 :: ASSERT 1; Psh >> "c"; ::ECASE ::ESWITCH', '012c')
    check(369, 'nao-executado', 'IF FALSE :: ASSERT FALSE, "x"; ::EIF Psh >> "ok";', 'ok')
    check(369, 'gc', 'Str $VR_S; Int $VR_I=0; WHILE $VR_I<600 :: $VR_S=$VR_S+"a"; $VR_I++; ASSERT $VR_S!=($VR_S+"b"), "gc"; ::EWHILE Psh >> $VR_I;', '600')
    check(369, 'callback', 'Psh >> Fcc_NEWTON("Fcc_F",1,1e-12,50);', '2', header='CALL_LIB AKSOLVER;\n',
          helper='Double Fcc_F(Double $VR_X) :: ASSERT $VR_X>0, "dominio"; ret $VR_X-2; ::EFcc\n')

    # Exit code, line and message.
    fails('sem-mensagem', 'ASSERT 1==2;', 2)
    fails('mensagem-vazia', 'ASSERT 0, "";', 2)
    fails('utf8', 'ASSERT 0, "ação 😀";', 2, 'ação 😀')
    fails('escapes', r'ASSERT 0, "a\t\"b\" \\ %s %n";', 2, 'a\t"b" \\ %s %n')
    fails('quebra-de-linha', r'ASSERT 0, "um\ndois";', 2, 'um\ndois')
    fails('mensagem-longa', f'ASSERT 0, "{"x"*5000}";', 2, 'x'*5000)
    fails('parece-delimitador', 'ASSERT 0, "; ::EFcc // /*";', 2, '; ::EFcc // /*')
    fails('varias-linhas', '\n\nASSERT\n 1==2\n , "m"\n ;', 4, 'm')
    fails('linha-depois-de-chamada', 'ASSERT Fcc_N(), "m";', 2, 'm', helper='\n\nInt Fcc_N() ::\n Int $VR_X=1;\n ret $VR_X-1;\n::EFcc\n')
    fails('em-funcao', 'Fcc_P(1);\nFcc_P(0);\nPsh >> "depois";', 7, 'm', '1', helper='Void Fcc_P(Int $VR_X) :: ASSERT $VR_X, "m"; Psh >> $VR_X; ::EFcc\n')
    fails('em-laco', 'Int $VR_I=0;\nWHILE 1 ::\nPsh >> $VR_I;\nASSERT $VR_I<2, "limite";\n$VR_I++;\n::EWHILE', 5, 'limite', '012')
    fails('primeira-falha', 'ASSERT 1, "a";\nASSERT 0, "b";\nASSERT 0, "c";', 3, 'b')
    fails('entrada', 'Int $VR_X; Scn << $VR_X;\nASSERT $VR_X>0, "positivo";', 3, 'positivo', stdin='-5\n')
    fails('callback', 'Psh >> Fcc_NEWTON("Fcc_F",1,1e-12,50);', 6, 'dominio', header='CALL_LIB AKSOLVER;\n',
          helper='Double Fcc_F(Double $VR_X) :: ASSERT $VR_X>5, "dominio"; ret $VR_X-2; ::EFcc\n')
    # An error while evaluating the condition is not an assertion failure.
    check(370, 'erro-na-condicao', 'ASSERT 1/0, "m";', '', 'case.akdl:2: divisao Int por zero\n', 2)

    # Rejections.
    literal, number = 'ASSERT requer mensagem em texto literal', 'condicao numerica esperada'
    for key, body, message in [
        ('condicao-str', 'ASSERT "a";', number), ('condicao-str-mensagem', 'ASSERT "a", "m";', number),
        ('condicao-char', "ASSERT 'a';", number), ('condicao-null', 'ASSERT NULL;', number),
        ('condicao-ausente', 'ASSERT;', 'expressao numerica esperada'), ('so-mensagem', 'ASSERT , "m";', 'expressao numerica esperada'),
        ('mensagem-variavel', 'Str $VR_S="m"; ASSERT 1, $VR_S;', literal), ('mensagem-const', 'CONST Str $VR_S="m"; ASSERT 1, $VR_S;', literal),
        ('mensagem-int', 'ASSERT 1, 5;', literal), ('mensagem-char', "ASSERT 1, 'm';", literal),
        ('mensagem-parenteses', 'ASSERT 1, ("m");', literal), ('mensagem-conversao', 'ASSERT 1, Str(5);', literal),
        ('mensagem-ausente', 'ASSERT 1, ;', literal), ('mensagem-concatenada', 'ASSERT 1, "a"+"b";', "esperado ';'"),
        ('mensagem-dupla', 'ASSERT 1, "a", "b";', "esperado ';'"), ('sem-virgula', 'ASSERT 1 "m";', "esperado ';'"),
        ('sem-ponto-e-virgula', 'ASSERT 1, "m"', "esperado ';'"), ('minusculas', 'assert 1;', 'instrucao nao suportada'),
        ('como-expressao', 'Int $VR_X = ASSERT 1;', 'expressao numerica esperada'), ('mensagem-nul', 'ASSERT 1, "a\0b";', 'Str nao aceita byte NUL')]:
        check(371, key, body, error=message, rc=1)
    for key, header, body, message in [
        ('condicao-enum', cor, 'ASSERT AZUL;', number), ('condicao-live', no, 'No $VR_A; ASSERT $VR_A;', number),
        ('condicao-matrix', '', 'Matrix $VT_M[1][1]; ASSERT $VT_M;', number),
        ('condicao-void', '', 'ASSERT Fcc_P();', 'chamada Void sem valor'),
        ('fora-de-funcao', 'ASSERT 1;\n', '', 'tipo esperado'), ('alias-reservado', 'DEFINITION ASSERT = Int;\n', '', 'ASSERT')]:
        check(371, key, body, error=message, rc=1, header=header, helper='Void Fcc_P() :: ret; ::EFcc\n')
    check(371, 'nao-substitui-retorno', '', error='retorno Bool obrigatorio em todos os caminhos', rc=1,
          helper='Bool Fcc_B() :: ASSERT FALSE; ::EFcc\n')
