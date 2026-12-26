"""Sprint 03: DO/WHILE, SWITCH/CASE, BREAK and CONTINUE. Expected values are
derived from the approved rules, not from the compiler output."""


def register(case):
    def check(group, name, body, expected='', error=None, rc=0, header='', helper='', stdin=''):
        source = header + 'Int Fcc_MAIN() ::\n' + body + '\nret 0;\n::EFcc\n' + helper
        case(f'CTRL{group}', name, source=source, expected=None if rc == 1 else expected,
             compile_error=rc == 1, rc=rc, err=error, stdin=stdin)

    # DO: the body always runs once, the condition is evaluated after it.
    for start, out in [(0, '012'), (2, '2'), (9, '9')]:
        check(324, f'inicio-{start}', f'Int $VR_I={start}; DO :: Psh >> $VR_I; $VR_I++; ::EDO WHILE $VR_I<3;', out)
    for key, body, out in [
        ('aninhado', 'Int $VR_I=0; DO :: Int $VR_J=0; DO :: Psh >> $VR_I*10+$VR_J >> " "; $VR_J++; ::EDO WHILE $VR_J<2; $VR_I++; ::EDO WHILE $VR_I<2;', '0 1 10 11 '),
        ('vazio', 'Int $VR_N=1; DO :: ::EDO WHILE $VR_N!=1; Psh >> $VR_N;', '1'),
        ('condicao-double', 'Double $VR_X=1.0; DO :: $VR_X-=0.25; ::EDO WHILE $VR_X; Psh >> $VR_X;', '0'),
        ('while-interno', 'Int $VR_I=0; DO :: WHILE $VR_I<2 :: $VR_I++; ::EWHILE Psh >> $VR_I; $VR_I++; ::EDO WHILE $VR_I<4;', '23')]:
        check(324, key, body, out)
    check(324, 'gc', 'Int $VR_I=0; Str $VR_S; DO :: $VR_S=$VR_S+"ab"; $VR_I++; ::EDO WHILE $VR_I<600; '
          'Int $VR_K=0; Str $VR_T; DO :: $VR_T=$VR_T+"ab"; $VR_K++; ::EDO WHILE $VR_T!=$VR_S; Psh >> $VR_K;', '600')
    check(324, 'retorno', 'Psh >> Fcc_F();', '1', helper='Bool Fcc_F() :: DO :: ret TRUE; ::EDO WHILE TRUE; ::EFcc')

    # SWITCH: a table with single, grouped, negative and boundary constants.
    big = 2**63-1
    table = {1: 'a', 2: 'b', 3: 'b', -4: 'c', big: 'd', 16: 'e', 5: 'e'}
    select = ('SWITCH $VR_N :: CASE 1 :: Psh >> "a"; ::ECASE CASE 2, 3 :: Psh >> "b"; ::ECASE '
              f'CASE -4 :: Psh >> "c"; ::ECASE CASE {big} :: Psh >> "d"; ::ECASE '
              'CASE 0x10, +0b101 :: Psh >> "e"; ::ECASE%s ::ESWITCH Psh >> ".";')
    for value in [1, 2, 3, -4, big, 16, 5, 0, 4, -big]:
        head = f'Int $VR_N={value}; '
        check(325, f'int-{value}', head+select % ' DEFAULT :: Psh >> "z"; ::ECASE', table.get(value, 'z')+'.')
    check(325, 'sem-default', 'Int $VR_N=99; '+select % '', '.')
    chars = "SWITCH $VR_C :: CASE 'a', 'é' :: Psh >> 1; ::ECASE CASE '\\n' :: Psh >> 2; ::ECASE CASE '😀' :: Psh >> 3; ::ECASE DEFAULT :: Psh >> 0; ::ECASE ::ESWITCH"
    for i, (text, out) in enumerate([("'a'", 1), ("'é'", 1), ("'\\n'", 2), ("'😀'", 3), ("'A'", 0)]):
        check(325, f'char-{i}', f'Char $VR_C={text}; '+chars, str(out))
    for key, body, out in [
        ('avalia-uma-vez', 'SWITCH Fcc_G() :: CASE 1 :: Psh >> "x"; ::ECASE CASE 2 :: Psh >> "y"; ::ECASE CASE 7 :: Psh >> "w"; ::ECASE ::ESWITCH', 'g'+'w'),
        ('corpo-altera-valor', 'Int $VR_N=1; SWITCH $VR_N :: CASE 1 :: $VR_N=2; ::ECASE CASE 2 :: $VR_N=3; ::ECASE DEFAULT :: $VR_N=4; ::ECASE ::ESWITCH Psh >> $VR_N;', '2'),
        ('corpo-vazio', 'SWITCH 1 :: CASE 1 :: ::ECASE DEFAULT :: Psh >> "z"; ::ECASE ::ESWITCH Psh >> "f";', 'f'),
        ('aninhado', 'Int $VR_A=1; SWITCH $VR_A+1 :: CASE 2 :: SWITCH $VR_A :: CASE 2 :: Psh >> "n"; ::ECASE CASE 1 :: Psh >> "s"; ::ECASE ::ESWITCH Psh >> "t"; ::ECASE DEFAULT :: Psh >> "z"; ::ECASE ::ESWITCH', 'st')]:
        check(325, key, body, out, helper='Int Fcc_G() :: Psh >> "g"; ret 7; ::EFcc')
    check(325, 'alias', 'Cor $VR_C=2; SWITCH $VR_C :: CASE 2 :: Psh >> "ok"; ::ECASE ::ESWITCH', 'ok', header='DEFINITION Cor = Int;\n')
    check(325, 'retorno', 'Psh >> Fcc_F(1) >> Fcc_F(2);', '10',
          helper='Bool Fcc_F(Int $VR_N) :: SWITCH $VR_N :: CASE 1 :: ret TRUE; ::ECASE DEFAULT :: ret FALSE; ::ECASE ::ESWITCH ::EFcc')
    # Newton compiles its callback a second time with provenance metadata.
    check(325, 'callback', 'Psh >> Fcc_FLOOR(Fcc_NEWTON("Fcc_F",3,1e-10,50)+0.5);', '2', header='CALL_LIB AKMATH; CALL_LIB AKSOLVER;\n',
          helper='Double Fcc_F(Double $VR_X) :: Int $VR_I=0; DO :: $VR_I++; SWITCH $VR_I :: CASE 1 :: CONTINUE; ::ECASE CASE 2 :: BREAK; ::ECASE ::ESWITCH ret 1; ::EDO WHILE $VR_I<9; ret $VR_X*$VR_X-4; ::EFcc')

    # BREAK and CONTINUE target the innermost loop of each kind.
    guard = 'IF $VR_I==2 :: %s; ::EIF Psh >> $VR_I;'
    loops = {
        'for': 'Int $VR_I; FOR $VR_I=0; $VR_I<5; $VR_I++ :: %s ::EFOR',
        'while': 'Int $VR_I=-1; WHILE $VR_I<4 :: $VR_I++; %s ::EWHILE',
        'do': 'Int $VR_I=-1; DO :: $VR_I++; %s ::EDO WHILE $VR_I<4;'}
    for kind, loop in loops.items():
        check(326, 'break-'+kind, loop % (guard % 'BREAK')+' Psh >> "|" >> $VR_I;', '01|2')
        check(326, 'continue-'+kind, loop % (guard % 'CONTINUE'), '0134')
        inside = 'SWITCH $VR_I :: CASE 2 :: %s; ::ECASE DEFAULT :: Psh >> $VR_I; ::ECASE ::ESWITCH Psh >> ",";'
        check(326, 'switch-break-'+kind, loop % (inside % 'BREAK')+' Psh >> "|";', '0,1,|')
        check(326, 'switch-continue-'+kind, loop % (inside % 'CONTINUE')+' Psh >> "|";', '0,1,3,4,|')
        nested = 'Int $VR_J; FOR $VR_J=0; $VR_J<3; $VR_J++ :: IF $VR_J==1 :: %s; ::EIF Psh >> $VR_J; ::EFOR'
        check(326, 'interno-break-'+kind, loop % (nested % 'BREAK'), '00000')
        check(326, 'interno-continue-'+kind, loop % (nested % 'CONTINUE'), '0202020202')
    check(326, 'externo-apos-interno', 'Int $VR_I=0; WHILE 1 :: DO :: BREAK; ::EDO WHILE 1; $VR_I++; IF $VR_I==3 :: BREAK; ::EIF ::EWHILE Psh >> $VR_I;', '3')
    check(326, 'do-continue-condicao', 'DO :: Psh >> "x"; CONTINUE; Psh >> "n"; ::EDO WHILE 0; Psh >> "f";', 'xf')
    check(326, 'erro-linha', 'DO ::\n$VR_I=1;\n::EDO WHILE\n1/$VR_I;'.replace('$VR_I=1;', 'Int $VR_I=0;'),
          error='case.akdl:4: divisao Int por zero', rc=2)

    # Compile-time rejection.
    sw = 'SWITCH %s :: %s ::ESWITCH'
    one = 'CASE %s :: ::ECASE'
    for key, body, message in [
        ('break-fora', 'BREAK;', 'BREAK fora de laco'),
        ('continue-fora', 'CONTINUE;', 'CONTINUE fora de laco'),
        ('break-switch-fora', sw % ('1', 'CASE 1 :: BREAK; ::ECASE'), 'BREAK fora de laco'),
        ('break-apos-laco', 'WHILE 0 :: ::EWHILE BREAK;', 'BREAK fora de laco'),
        ('break-sem-ponto', 'WHILE 1 :: BREAK ::EWHILE', "esperado ';'"),
        ('do-sem-ponto', 'DO :: ::EDO WHILE 0', "esperado ';'"),
        ('do-sem-while', 'DO :: ::EDO 0;', "esperado 'WHILE'"),
        ('do-fechamento', 'DO :: ::EWHILE', "esperado 'EDO'"),
        ('do-condicao-str', 'DO :: ::EDO WHILE "a";', 'condicao numerica esperada'),
        *[('switch-'+ty, decl+sw % (value, one % '1'), 'SWITCH requer Int ou Char, recebido '+ty)
          for ty, decl, value in [('Double', '', '1.0'), ('Bool', '', 'TRUE'), ('Str', '', '"a"'),
                                  ('Byte', '', 'Byte(1)'), ('NULL', '', 'NULL')]],
        ('case-char-em-int', sw % ('1', one % "'a'"), 'CASE requer constante Int'),
        ('case-int-em-char', sw % ("'a'", one % '97'), 'CASE requer constante Char'),
        ('case-double', sw % ('1', one % '1.0'), 'CASE requer constante Int'),
        ('case-bool', sw % ('1', one % 'TRUE'), 'CASE requer constante Int'),
        ('case-str', sw % ('1', one % '"1"'), 'CASE requer constante Int'),
        ('case-variavel', 'Int $VR_N=1; '+sw % ('1', one % '$VR_N'), 'CASE requer constante Int'),
        ('case-expressao', sw % ('1', one % '1+1'), "esperado '::'"),
        ('case-overflow', sw % ('1', one % '9223372036854775808'), 'inteiro fora do intervalo'),
        ('repetida', sw % ('1', one % '1'+' '+one % '1'), 'constante CASE repetida'),
        ('repetida-lista', sw % ('1', one % '1, 1'), 'constante CASE repetida'),
        ('repetida-base', sw % ('1', one % '10'+' '+one % '0xA'), 'constante CASE repetida'),
        ('repetida-char', sw % ("'a'", one % "'a'"+' '+one % "'a'"), 'constante CASE repetida'),
        ('default-antes', sw % ('1', 'DEFAULT :: ::ECASE '+one % '1'), 'DEFAULT deve ser unico e vir por ultimo'),
        ('default-duplo', sw % ('1', 'DEFAULT :: ::ECASE DEFAULT :: ::ECASE'), 'DEFAULT deve ser unico e vir por ultimo'),
        ('instrucao-solta', sw % ('1', 'Psh >> 1;'), 'esperado CASE, DEFAULT ou ::ESWITCH'),
        ('sem-ecase', sw % ('1', 'CASE 1 :: Psh >> 1; CASE 2 :: ::ECASE'), 'instrucao nao suportada'),
        ('sem-eswitch', 'SWITCH 1 :: '+one % '1'+' ::EWHILE', "esperado 'ESWITCH'"),
        ('case-fora', 'CASE 1 :: ::ECASE', 'instrucao nao suportada')]:
        check(327, key, body, error=message, rc=1)
    for key, body in [
        ('retorno-sem-default', 'SWITCH 1 :: CASE 1 :: ret TRUE; ::ECASE ::ESWITCH'),
        ('retorno-default-parcial', 'SWITCH 1 :: CASE 1 :: ::ECASE DEFAULT :: ret TRUE; ::ECASE ::ESWITCH'),
        ('retorno-do-break', 'DO :: IF 1 :: BREAK; ::EIF ret TRUE; ::EDO WHILE 0;')]:
        check(327, key, 'ret 0;', error='retorno Bool obrigatorio', rc=1, helper='Bool Fcc_F() :: '+body+' ::EFcc')
    for word in ['DO', 'SWITCH', 'CASE', 'DEFAULT', 'BREAK', 'CONTINUE']:
        check(327, 'reservada-'+word, 'ret 0;', error='nome de DEFINITION invalido ou reservado: '+word, rc=1, header=f'DEFINITION {word} = Int;\n')
