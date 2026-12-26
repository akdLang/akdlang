"""Sprint 02: block comments, CONST and ENUM. Expected values are derived from
the approved rules, not from the compiler output."""


def register(case):
    def check(group, name, body, expected='', error=None, rc=0, header='', helper='', stdin='', files=None):
        source = header + 'Int Fcc_MAIN() ::\n' + body + '\nret 0;\n::EFcc\n' + helper
        case(f'CENUM{group}', name, source=source, expected=None if rc == 1 else expected,
             compile_error=rc == 1, rc=rc, err=error, stdin=stdin, files=files)

    # Block comments are whitespace, end at the first */ and keep line numbers.
    for key, body, out in [
        ('entre-tokens', 'Int/**/$VR_I/* a */=/***/4/*/ b */; Psh >> $VR_I;', '4'),
        ('varias-linhas', '/* Psh >> 1;\n * Psh >> 2;\n */ Psh >> 3;', '3'),
        ('nao-aninha', '/* a /* b */ Psh >> 5;', '5'),
        ('dentro-de-linha', '// /* aberto\nPsh >> 6;', '6'),
        ('linha-dentro', '/* // */ Psh >> 7;', '7'),
        ('aspas-dentro', '/* " \' \\ ação 😀 $ # */ Psh >> 8;', '8'),
        ('dentro-de-texto', 'Psh >> "/* texto */";', '/* texto */'),
        ('operadores', 'Int $VR_I=12; $VR_I /=/* / */3; Psh >> $VR_I/2*3;', '6')]:
        check(329, key, body, out)
    check(329, 'fora-de-funcao', 'Psh >> 1;', '1', header='/* a */ CALL_LIB AKMATH; /*\n*/ DEFINITION N = Int; /* b */\n', helper='/* fim */')
    check(329, 'linha-do-erro', '/*\n\n*/ Psh >> 1/0;', error='case.akdl:4: divisao Int por zero', rc=2)
    for key, body, message in [
        ('sem-fechamento', 'Psh >> 1; /* aberto', 'linha 2: comentario sem fechamento'),
        ('barra-reutilizada', '/*/ Psh >> 1;', 'comentario sem fechamento'),
        ('fechamento-solto', '/* a /* b */ */ Psh >> 1;', 'instrucao nao suportada')]:
        check(329, key, body, error=message, rc=1)

    # CONST: each accepted type, sign, base and limit.
    big = 2**63-1
    for key, ty, literal, out in [
        ('int', 'Int', '10', '10'), ('int-negativo', 'Int', '-10', '-10'), ('int-positivo', 'Int', '+3', '3'),
        ('int-hex', 'Int', '-0x1F', '-31'), ('int-max', 'Int', str(big), str(big)),
        ('int-min-literal', 'Int', str(-big), str(-big)),
        ('double', 'Double', '-2.5e-1', '-0.25'), ('double-de-int', 'Double', '-4', '-4'),
        ('float', 'Float', '0.5', '0.5'), ('bool', 'Bool', 'TRUE', '1'), ('char', 'Char', "'é'", 'é'),
        ('str', 'Str', '"a\\tb"', 'a\tb'), ('alias', 'Metros', '1.5', '1.5')]:
        check(330, key, f'CONST {ty} $VR_K = {literal}; Psh >> $VR_K;', out, header='DEFINITION Metros = Double;\n')
    # 0.1 rounded to binary32 is above the Double 0.1.
    check(330, 'float-arredonda', 'CONST Float $VR_K = 0.1; Double $VR_D = $VR_K; Psh >> ($VR_D > 0.1);', '1')
    for key, body, out in [
        ('expressao', 'CONST Int $VR_K=3; Int $VR_I=$VR_K*2; $VR_I+=$VR_K; Psh >> $VR_I >> -$VR_K >> $VR_K^2;', '9-39'),
        ('laco', 'CONST Int $VR_K=3; Int $VR_I; FOR $VR_I=0; $VR_I<$VR_K; $VR_I++ :: CONST Int $VR_D=2; Psh >> $VR_I*$VR_D; ::EFOR', '024'),
        ('indice', 'CONST Int $VR_K=1; Int $VR_A[2]={4,5}; Psh >> $VR_A[$VR_K];', '5'),
        ('ramo-nao-executado', 'IF 0 :: CONST Int $VR_K=7; ::EIF Psh >> $VR_K;', '7'),
        ('argumento-por-valor', 'CONST Int $VR_K=3; Psh >> Fcc_INC($VR_K) >> $VR_K;', '43'),
        ('escopo-por-funcao', 'CONST Int $VR_X=9; Psh >> Fcc_INC(1) >> $VR_X;', '29'),
        ('case-int', 'CONST Int $VR_K=-4; Int $VR_N=-4; SWITCH $VR_N :: CASE 1, $VR_K :: Psh >> "k"; ::ECASE DEFAULT :: Psh >> "d"; ::ECASE ::ESWITCH', 'k'),
        ('case-char', "CONST Char $VR_K='é'; SWITCH 'é' :: CASE $VR_K :: Psh >> 1; ::ECASE DEFAULT :: Psh >> 0; ::ECASE ::ESWITCH", '1'),
        ('case-ramo-nao-executado', 'IF 0 :: CONST Int $VR_K=7; ::EIF SWITCH $VR_K :: CASE $VR_K :: Psh >> 1; ::ECASE DEFAULT :: Psh >> 0; ::ECASE ::ESWITCH', '1')]:
        check(330, key, body, out, helper='Int Fcc_INC(Int $VR_X) :: $VR_X++; ret $VR_X; ::EFcc')
    # Newton compiles its callback a second time with provenance metadata.
    check(330, 'callback', 'Psh >> Fcc_FLOOR(Fcc_NEWTON("Fcc_F",3,1e-10,50)+0.5);', '2', header='CALL_LIB AKMATH; CALL_LIB AKSOLVER;\nENUM Op :: SOMA, SUB ::EENUM\n',
          helper='Double Fcc_F(Double $VR_X) :: CONST Double $VR_K=4; CONST Op $VR_O=SUB; IF $VR_O==SUB :: ret $VR_X*$VR_X-$VR_K; ::EIF ret 1; ::EFcc')

    # ENUM: a type of its own, compared only by identity.
    cor = 'ENUM Cor ::\n    VERMELHO, VERDE, AZUL\n::EENUM\n'
    dia = 'ENUM Dia :: SEG ::EENUM\n'
    name = ('Str Fcc_NOME(Cor $VR_C) :: SWITCH $VR_C :: CASE VERMELHO :: ret "r"; ::ECASE CASE VERDE :: ret "g"; ::ECASE '
            'CASE AZUL :: ret "b"; ::ECASE ::ESWITCH ret "?"; ::EFcc\n'
            'Cor Fcc_PROX(Cor $VR_C) :: SWITCH $VR_C :: CASE VERMELHO :: ret VERDE; ::ECASE CASE VERDE :: ret AZUL; ::ECASE '
            'DEFAULT :: ret VERMELHO; ::ECASE ::ESWITCH ::EFcc')
    for key, body, out in [
        ('atribuicao', 'Cor $VR_C = VERDE; Psh >> Fcc_NOME($VR_C); $VR_C = AZUL; Psh >> Fcc_NOME($VR_C);', 'gb'),
        ('valor-inicial', 'Cor $VR_C; Psh >> ($VR_C==VERMELHO) >> Fcc_NOME($VR_C);', '1r'),
        ('igualdade', 'Cor $VR_C = VERDE; Psh >> ($VR_C==VERDE) >> ($VR_C==AZUL) >> ($VR_C!=VERDE) >> (VERDE!=AZUL);', '1001'),
        ('retorno', 'Psh >> Fcc_NOME(Fcc_PROX(VERMELHO)) >> Fcc_NOME(Fcc_PROX(Fcc_PROX(Fcc_PROX(VERDE))));', 'gg'),
        ('const', 'CONST Cor $VR_K = AZUL; Psh >> Fcc_NOME($VR_K) >> ($VR_K==AZUL);', 'b1'),
        ('laco', 'Cor $VR_C; DO :: Psh >> Fcc_NOME($VR_C); $VR_C=Fcc_PROX($VR_C); ::EDO WHILE $VR_C!=VERMELHO;', 'rgb')]:
        check(331, key, body, out, header=cor, helper=name)
    check(331, 'dois-tipos', 'Dia $VR_D=SEG; Cor $VR_C=AZUL; Psh >> ($VR_D==SEG) >> ($VR_C==AZUL);', '11', header=dia+cor)
    check(331, 'alias', 'Tom $VR_T=VERDE; Cor $VR_C=$VR_T; Psh >> ($VR_C==VERDE);', '1', header='DEFINITION N = Int;\n'+cor+'DEFINITION Tom = Cor;\n'+dia)
    check(331, 'nomes-pi-e-sem-math', 'L $VR_L=E; Psh >> ($VR_L==PI);', '0', header='ENUM L :: PI, E ::EENUM\n')
    check(331, 'muitos-valores', 'G $VR_G=V299; SWITCH $VR_G :: CASE V0 :: Psh >> 0; ::ECASE CASE V298, V299 :: Psh >> 1; ::ECASE ::ESWITCH', '1',
          header='ENUM G :: '+', '.join(f'V{i}' for i in range(300))+' ::EENUM\n')

    # SWITCH over ENUM.
    select = 'SWITCH $VR_C :: CASE VERMELHO, $VR_K :: Psh >> "a"; ::ECASE CASE VERDE :: Psh >> "b"; ::ECASE%s ::ESWITCH Psh >> ".";'
    for value, out in [('VERMELHO', 'a.'), ('VERDE', 'b.'), ('AZUL', 'a.')]:
        check(332, value, f'CONST Cor $VR_K=AZUL; Cor $VR_C={value}; '+select % '', out, header=cor)
    check(332, 'default', 'CONST Cor $VR_K=VERMELHO; Cor $VR_C=AZUL; '+select.replace('VERMELHO, ', '') % ' DEFAULT :: Psh >> "z"; ::ECASE', 'z.', header=cor)
    check(332, 'sem-correspondencia', 'SWITCH AZUL :: CASE VERDE :: Psh >> 1; ::ECASE ::ESWITCH Psh >> 2;', '2', header=cor)
    check(332, 'break-continue', 'Cor $VR_C; Int $VR_I=0; WHILE 1 :: $VR_I++; SWITCH $VR_C :: CASE VERMELHO :: $VR_C=VERDE; CONTINUE; ::ECASE '
          'CASE VERDE :: BREAK; ::ECASE ::ESWITCH ::EWHILE Psh >> $VR_I;', '2', header=cor)

    # Compile-time rejection: CONST.
    const = 'CONST Int $VR_K=1; '
    changed = 'CONST nao pode ser alterada: $VR_K'
    for key, body, message in [
        ('atribuicao', const+'$VR_K=2;', changed), ('mesmo-valor', const+'$VR_K=1;', changed),
        ('composta', const+'$VR_K+=1;', changed), ('incremento', const+'$VR_K++;', changed), ('decremento', const+'$VR_K--;', changed),
        ('for', const+'FOR $VR_K=0; $VR_K<2; $VR_K++ :: ::EFOR', changed), ('scn', const+'Scn << $VR_K;', changed),
        ('redeclarada', const+'Int $VR_K=2;', 'variavel duplicada: $VR_K'),
        ('sem-valor', 'CONST Int $VR_K;', "esperado '='"), ('array', 'CONST Int $VR_K[2]={1,2};', "esperado '='"),
        ('indexada', const+'Psh >> $VR_K[0];', 'variavel nao e array'),
        ('expressao', 'CONST Int $VR_K=1+1;', 'CONST exige valor literal, sem expressao'),
        ('potencia', 'CONST Int $VR_K=-2^2;', 'CONST exige valor literal, sem expressao'),
        ('variavel', 'Int $VR_I=1; CONST Int $VR_K=$VR_I;', 'CONST exige valor literal Int'),
        ('outra-const', const+'CONST Int $VR_J=$VR_K;', 'CONST exige valor literal Int'),
        ('parenteses', 'CONST Int $VR_K=(1);', 'CONST exige valor literal Int'),
        ('chamada', 'CONST Char $VR_K=Char(65);', 'CONST exige valor literal Char'),
        ('sinal-duplo', 'CONST Int $VR_K=--1;', 'CONST exige valor literal Int'),
        ('overflow', 'CONST Int $VR_K=9223372036854775808;', 'inteiro fora do intervalo'),
        ('double-em-int', 'CONST Int $VR_K=1.0;', 'CONST exige valor literal Int'),
        ('bool-em-int', 'CONST Int $VR_K=TRUE;', 'CONST exige valor literal Int'),
        ('int-em-bool', 'CONST Bool $VR_K=1;', 'CONST exige valor literal Bool'),
        ('char-em-str', "CONST Str $VR_K='a';", 'CONST exige valor literal Str'),
        ('str-em-char', 'CONST Char $VR_K="a";', 'CONST exige valor literal Char'),
        ('byte', 'CONST Byte $VR_K=1;', 'CONST requer Int, Float, Double, Bool, Char, Str ou ENUM, recebido Byte'),
        ('vector', 'CONST Vector $VT_K[1]={1};', 'recebido Vector'),
        ('sem-tipo', 'CONST $VR_K=1;', 'tipo esperado'), ('sem-ponto', 'CONST Int $VR_K=1 Psh >> 1;', "esperado ';'"),
        ('case-variavel', 'Int $VR_K=1; SWITCH 1 :: CASE $VR_K :: ::ECASE ::ESWITCH', 'CASE requer constante Int'),
        ('case-outro-tipo', 'CONST Double $VR_K=1; SWITCH 1 :: CASE $VR_K :: ::ECASE ::ESWITCH', 'CASE requer constante Int'),
        ('case-sinal', const+'SWITCH 1 :: CASE -$VR_K :: ::ECASE ::ESWITCH', 'CASE requer constante Int'),
        ('case-repetida', const+'SWITCH 1 :: CASE 1 :: ::ECASE CASE $VR_K :: ::ECASE ::ESWITCH', 'constante CASE repetida')]:
        check(333, 'const-'+key, body, error=message, rc=1)
    check(333, 'const-readline', 'CONST Str $VR_K="a"; File $VR_F=Fcc_OPEN("a","r"); Fcc_READLINE($VR_F,$VR_K);', error=changed, rc=1, header='CALL_LIB AKFILE;\n')
    check(333, 'const-global', '', error='CONST apenas dentro de funcao', rc=1, header='CONST Int $VR_K=1;\n')
    check(333, 'const-outra-funcao', const, error='variavel nao declarada: $VR_K', rc=1, helper='Int Fcc_F() :: ret $VR_K; ::EFcc')

    # Compile-time rejection: ENUM type rules.
    for key, body, message in [
        ('para-int', 'Int $VR_I=VERDE;', 'tipos incompativeis: esperado Int, recebido Cor'),
        ('de-int', 'Cor $VR_C=1;', 'tipos incompativeis: esperado Cor, recebido Int'),
        ('outro-enum', 'Cor $VR_C=SEG;', 'tipos incompativeis: esperado Cor, recebido Dia'),
        ('argumento', 'Fcc_ECO(1);', 'tipos incompativeis: esperado Cor, recebido Int'),
        ('soma', 'Psh >> VERDE+1;', 'operador incompativel com tipos'), ('ordem', 'Psh >> (VERDE<AZUL);', 'operador incompativel com tipos'),
        ('igual-int', 'Psh >> (VERDE==1);', 'operador incompativel com tipos'),
        ('igual-outro-enum', 'Psh >> (VERDE==SEG);', 'operador incompativel com tipos'),
        ('negacao', 'Psh >> -VERDE;', 'operador unario requer numero'), ('condicao', 'IF VERDE :: ::EIF', 'condicao numerica esperada'),
        ('composta', 'Cor $VR_C; $VR_C+=1;', 'atribuicao composta requer alvo numerico'),
        ('incremento', 'Cor $VR_C; $VR_C++;', 'incremento requer numero'),
        ('indice', 'Int $VR_A[3]; Psh >> $VR_A[VERDE];', 'indice deve ser Int'), ('array', 'Cor $VR_C[2];', 'array deve ter tipo numerico'),
        ('psh', 'Psh >> VERDE;', 'Psh nao imprime ENUM: Cor'), ('scn', 'Cor $VR_C; Scn << $VR_C;', 'Scn requer variavel numerica ou Char'),
        ('valor-inexistente', 'Cor $VR_C=ROXO;', 'encontrado: ROXO'), ('atribui-valor', 'VERDE=AZUL;', 'instrucao nao suportada'),
        ('const-int', 'CONST Cor $VR_K=1;', 'CONST exige valor literal Cor'), ('const-outro', 'CONST Cor $VR_K=SEG;', 'CONST exige valor literal Cor'),
        ('case-int', 'SWITCH VERDE :: CASE 1 :: ::ECASE ::ESWITCH', 'CASE requer valor de ENUM Cor'),
        ('case-outro', 'SWITCH VERDE :: CASE SEG :: ::ECASE ::ESWITCH', 'CASE requer valor de ENUM Cor'),
        ('case-em-int', 'SWITCH 1 :: CASE VERDE :: ::ECASE ::ESWITCH', 'CASE requer constante Int'),
        ('case-repetido', 'SWITCH VERDE :: CASE AZUL, AZUL :: ::ECASE ::ESWITCH', 'constante CASE repetida'),
        ('dentro-de-funcao', 'ENUM X :: A ::EENUM', 'ENUM antes das funcoes')]:
        check(334, key, body, error=message, rc=1, header=cor+dia, helper='Cor Fcc_ECO(Cor $VR_C) :: ret $VR_C; ::EFcc')
    check(334, 'retorno-obrigatorio', '', error='retorno Cor obrigatorio em todos os caminhos', rc=1, header=cor, helper='Cor Fcc_F() :: IF 1 :: ret AZUL; ::EIF ::EFcc')

    # Compile-time rejection: ENUM declaration and names.
    for key, header, message in [
        ('repetido-no-enum', 'ENUM X :: A, A ::EENUM', 'valor de ENUM repetido: A'),
        ('repetido-entre-enums', 'ENUM X :: A ::EENUM ENUM Y :: B, A ::EENUM', 'valor de ENUM repetido: A'),
        ('enum-duplicado', 'ENUM X :: A ::EENUM ENUM X :: B ::EENUM', 'ENUM duplicado: X'),
        ('valor-igual-ao-tipo', 'ENUM X :: X ::EENUM', 'nome de valor de ENUM invalido ou reservado: X'),
        ('valor-igual-a-alias', 'DEFINITION N = Int; ENUM X :: N ::EENUM', 'nome de valor de ENUM invalido ou reservado: N'),
        ('alias-igual-a-valor', 'ENUM X :: A ::EENUM DEFINITION A = Int;', 'nome de DEFINITION invalido ou reservado: A'),
        ('tipo-igual-a-valor', 'ENUM X :: A ::EENUM ENUM A :: B ::EENUM', 'nome de ENUM invalido ou reservado: A'),
        ('tipo-nativo', 'ENUM Int :: A ::EENUM', 'nome de ENUM invalido ou reservado: Int'),
        ('valor-reservado', 'ENUM X :: TRUE ::EENUM', 'nome de valor de ENUM invalido ou reservado: TRUE'),
        ('valor-math', 'CALL_LIB AKMATH; ENUM X :: PI ::EENUM', 'nome de valor de ENUM invalido ou reservado: PI'),
        ('valor-minusculo', 'ENUM X :: verde ::EENUM', 'nome de valor de ENUM invalido ou reservado: verde'),
        ('vazio', 'ENUM X :: ::EENUM', 'nome de valor de ENUM invalido'), ('virgula-final', 'ENUM X :: A, ::EENUM', 'nome de valor de ENUM invalido'),
        ('valor-explicito', 'ENUM X :: A = 1 ::EENUM', "esperado '::'"), ('sem-eenum', 'ENUM X :: A ::ENUM', "esperado 'EENUM'"),
        ('biblioteca-depois', 'ENUM X :: A ::EENUM CALL_LIB AKMATH;', 'CALL_LIB antes de DEFINITION e ENUM'),
        ('depois-de-funcao', 'Int Fcc_F() :: ret 0; ::EFcc ENUM X :: A ::EENUM', 'ENUM antes das funcoes'),
        *[('reservada-'+word, f'DEFINITION {word} = Int;', 'nome de DEFINITION invalido ou reservado: '+word) for word in ['CONST', 'ENUM', 'EENUM']]]:
        check(335, key, '', error=message, rc=1, header=header+'\n')
