"""Sprint 07: FBACK, functions as arguments.
Expected values are derived from docs/archive/technical/SPRINT-07.md, not from the output."""


def register(case):
    def check(group, name, body, expected='', error=None, rc=0, header='', helper='', stdin=''):
        source = header + 'Int Fcc_MAIN() ::\n' + body + '\nret 0;\n::EFcc\n' + helper
        case(f'FBK{group}', name, source=source, expected=None if rc == 1 else expected,
             compile_error=rc == 1, rc=rc, err=error, stdin=stdin)

    op = 'FBACK Int Operacao(Int $VR_A, Int $VR_B);\n'
    somar = 'Int Fcc_SOMAR(Int $VR_A, Int $VR_B) :: ret $VR_A+$VR_B; ::EFcc\nInt Fcc_SUB(Int $VR_A, Int $VR_B) :: ret $VR_A-$VR_B; ::EFcc\n'
    aplicar = 'Int Fcc_APLICAR(Operacao $VR_F, Int $VR_X, Int $VR_Y) :: ret $VR_F($VR_X,$VR_Y); ::EFcc\n'
    ponto = 'STRUCT Ponto :: Int $VR_X; Int $VR_Y; ::ESTRUCT\n'
    lixo = 'VOID Fcc_LIXO() :: Int $VR_I; Str $VR_S; FOR $VR_I=0; $VR_I<600; $VR_I++ :: $VR_S="a"+"b"; ::EFOR ::EFcc\n'

    # The function received is the one that runs.
    check(386, 'exemplo-da-proposta', 'Psh >> Fcc_APLICAR(Fcc_SOMAR,3,4) \\L;', '7\n', header=op, helper=somar+aplicar)
    check(386, 'outra-funcao', 'Psh >> Fcc_APLICAR(Fcc_SUB,3,4) >> Fcc_APLICAR(Fcc_SOMAR,3,4);', '-17', header=op, helper=somar+aplicar)
    check(386, 'declarada-antes', 'Psh >> Fcc_APLICAR(Fcc_SOMAR,3,4);', '7', header=op+somar+aplicar)
    for key, decl, use, helper, expected in [
        ('void', 'FBACK VOID T(Int $VR_A);', 'Fcc_G(Fcc_F);', 'VOID Fcc_F(Int $VR_A) :: Psh >> $VR_A; ::EFcc\nVOID Fcc_G(T $VR_F) :: $VR_F(1); $VR_F(2); ::EFcc\n', '12'),
        ('sem-parametros', 'FBACK Int T();', 'Psh >> Fcc_G(Fcc_F);', 'Int Fcc_F() :: ret 8; ::EFcc\nInt Fcc_G(T $VR_F) :: ret $VR_F()+$VR_F(); ::EFcc\n', '16'),
        ('resultado-descartado', 'FBACK Int T();', 'Fcc_G(Fcc_F);', 'Int Fcc_F() :: Psh >> "x"; ret 8; ::EFcc\nVOID Fcc_G(T $VR_F) :: $VR_F(); $VR_F(); ::EFcc\n', 'xx'),
        ('str', 'FBACK Str T(Str $VR_A);', 'Psh >> Fcc_G(Fcc_F);', 'Str Fcc_F(Str $VR_A) :: ret $VR_A+"!"; ::EFcc\nStr Fcc_G(T $VR_F) :: ret $VR_F($VR_F("oi")); ::EFcc\n', 'oi!!'),
        ('ref', 'FBACK VOID T(REF Int $VR_A);', 'Int $VR_N=5; Fcc_G(Fcc_F,REF $VR_N); Psh >> $VR_N;', 'VOID Fcc_F(REF Int $VR_A) :: $VR_A*=2; ::EFcc\nVOID Fcc_G(T $VR_F, REF Int $VR_X) :: $VR_F(REF $VR_X); $VR_F(REF $VR_X); ::EFcc\n', '20'),
        ('array', 'FBACK Int T(Int $VR_A[], Double $VR_M[][]);', 'Int $VR_V[3]={1,2,3}; Double $VR_M[2][2]; Psh >> Fcc_G(Fcc_F,$VR_V,$VR_M) >> $VR_V[0] >> $VR_M[1][1];', 'Int Fcc_F(Int $VR_A[], Double $VR_M[][]) :: $VR_A[0]=9; $VR_M[1][1]=4; ret Fcc_LEN($VR_A); ::EFcc\nInt Fcc_G(T $VR_F, Int $VR_V[], Double $VR_M[][]) :: ret $VR_F($VR_V,$VR_M); ::EFcc\n', '394'),
        ('struct', ponto+'FBACK Ponto T(Ponto $VR_P, Int $VR_K);', 'Ponto $VR_P; $VR_P.$VR_X=2; Ponto $VR_Q=Fcc_G(Fcc_F,$VR_P); Psh >> $VR_P.$VR_X >> $VR_Q.$VR_X >> $VR_Q.$VR_Y;', 'Ponto Fcc_F(Ponto $VR_P, Int $VR_K) :: $VR_P.$VR_X+=$VR_K; $VR_P.$VR_Y=7; ret $VR_P; ::EFcc\nPonto Fcc_G(T $VR_F, Ponto $VR_P) :: ret $VR_F($VR_P,3); ::EFcc\n', '257'),
        ('live-e-enum', 'LIVE STRUCT No :: Int $VR_V; ::ESTRUCT\nENUM Cor :: AZUL, VERDE ::EENUM\nFBACK Cor T(No $VR_N);', 'No $VR_N; Psh >> Str(Fcc_G(Fcc_F,$VR_N)) >> $VR_N.$VR_V;', 'Cor Fcc_F(No $VR_N) :: $VR_N.$VR_V=6; ret VERDE; ::EFcc\nCor Fcc_G(T $VR_F, No $VR_N) :: ret $VR_F($VR_N); ::EFcc\n', 'VERDE6'),
        ('conversao-do-argumento', 'FBACK Double T(Double $VR_A);', 'Psh >> Fcc_G(Fcc_F);', 'Double Fcc_F(Double $VR_A) :: ret $VR_A/2; ::EFcc\nDouble Fcc_G(T $VR_F) :: ret $VR_F(5); ::EFcc\n', '2.5'),
        ('alias', 'DEFINITION Idade = Int;\nFBACK Int T(Idade $VR_A);', 'Psh >> Fcc_G(Fcc_F);', 'Idade Fcc_F(Int $VR_A) :: ret $VR_A+1; ::EFcc\nInt Fcc_G(T $VR_F) :: ret $VR_F(4); ::EFcc\n', '5')]:
        check(386, 'tipo-'+key, use, expected, header=decl+'\n', helper=helper)

    # Calls and passing on.
    check(387, 'repasse', 'Psh >> Fcc_G(Fcc_SUB,9);', '5', header=op, helper=somar+aplicar+'Int Fcc_G(Operacao $VR_F, Int $VR_X) :: ret Fcc_APLICAR($VR_F,$VR_X,4); ::EFcc\n')
    check(387, 'repasse-entre-tipos-iguais', 'Psh >> Fcc_G(Fcc_SUB);', '5', header=op+'FBACK Int Outra(Int $VR_X, Int $VR_Y);\n', helper=somar+aplicar+'Int Fcc_G(Outra $VR_F) :: ret Fcc_APLICAR($VR_F,9,4); ::EFcc\n')
    check(387, 'duas-funcoes', 'Psh >> Fcc_G(Fcc_SOMAR,2,Fcc_SUB);', '-1', header=op, helper=somar+'Int Fcc_G(Operacao $VR_F, Int $VR_K, Operacao $VR_H) :: ret $VR_H($VR_F($VR_K,$VR_K),$VR_F($VR_K,3)); ::EFcc\n')
    check(387, 'chamadas-aninhadas', 'Psh >> Fcc_APLICAR(Fcc_SOMAR,Fcc_APLICAR(Fcc_SUB,9,4),Fcc_APLICAR(Fcc_SOMAR,1,1));', '7', header=op, helper=somar+aplicar)
    check(387, 'na-expressao', 'Psh >> Fcc_G(Fcc_SOMAR);', '1', header=op, helper=somar+'Bool Fcc_G(Operacao $VR_F) :: ret 10*$VR_F(1,2)+$VR_F(3,4)==37 && !($VR_F(0,0)); ::EFcc\n')
    check(387, 'recursao', 'Psh >> Fcc_G(Fcc_SOMAR,1000);', '500500', header=op, helper=somar+'Int Fcc_G(Operacao $VR_F, Int $VR_N) :: IF $VR_N==0 :: ret 0; ::EIF ret $VR_F($VR_N,Fcc_G($VR_F,$VR_N-1)); ::EFcc\n')
    check(387, 'fback-recebe-fback', 'Psh >> Fcc_H(Fcc_APLICAR,Fcc_SUB);', '3', header=op+'FBACK Int Usa(Operacao $VR_F, Int $VR_A, Int $VR_B);\n', helper=somar+aplicar+'Int Fcc_H(Usa $VR_U, Operacao $VR_F) :: ret $VR_U($VR_F,8,5); ::EFcc\n')
    check(387, 'fback-recebe-fback-equivalente', 'Psh >> Fcc_H(Fcc_APLICAR);', '13', header=op+'FBACK Int Outra(Int $VR_A, Int $VR_B);\nFBACK Int Usa(Outra $VR_F, Int $VR_A, Int $VR_B);\n', helper=somar+aplicar+'Int Fcc_H(Usa $VR_U) :: ret $VR_U(Fcc_SOMAR,8,5); ::EFcc\n')
    check(387, 'ordenacao', 'Int $VR_V[5]={3,1,5,2,4}; Fcc_ORDENAR($VR_V,Fcc_MENOR); Psh >> $VR_V[0] >> $VR_V[1] >> $VR_V[2] >> $VR_V[3] >> $VR_V[4]; Fcc_ORDENAR($VR_V,Fcc_MAIOR); Psh >> $VR_V[0] >> $VR_V[4];', '1234551', header='FBACK Bool Antes(Int $VR_A, Int $VR_B);\n',
          helper='Bool Fcc_MENOR(Int $VR_A, Int $VR_B) :: ret $VR_A<$VR_B; ::EFcc\nBool Fcc_MAIOR(Int $VR_A, Int $VR_B) :: ret $VR_A>$VR_B; ::EFcc\n'
                 'VOID Fcc_ORDENAR(Int $VR_V[], Antes $VR_F) :: Int $VR_I; Int $VR_J; Int $VR_T; FOR $VR_I=0; $VR_I<Fcc_LEN($VR_V); $VR_I++ :: FOR $VR_J=$VR_I+1; $VR_J<Fcc_LEN($VR_V); $VR_J++ :: IF $VR_F($VR_V[$VR_J],$VR_V[$VR_I]) :: $VR_T=$VR_V[$VR_I]; $VR_V[$VR_I]=$VR_V[$VR_J]; $VR_V[$VR_J]=$VR_T; ::EIF ::EFOR ::EFOR ::EFcc\n')
    check(387, 'erro-dentro-da-funcao', 'Psh >> Fcc_APLICAR(Fcc_DIV,1,0);', '', 'case.akdl:6: divisao Int por zero', 2, header=op, helper='Int Fcc_DIV(Int $VR_A, Int $VR_B) :: ret $VR_A/$VR_B; ::EFcc\n'+aplicar)
    check(387, 'coletor', 'Str $VR_S="x"+"y"; Psh >> Fcc_G(Fcc_F,$VR_S) >> $VR_S;', 'xyzxyzxy', header='FBACK Str T(Str $VR_A);\n', helper=lixo+'Str Fcc_F(Str $VR_A) :: Fcc_LIXO(); ret $VR_A+"z"; ::EFcc\nStr Fcc_G(T $VR_F, Str $VR_S) :: ret $VR_F($VR_S)+$VR_F($VR_S); ::EFcc\n')

    # Solvers: the name with or without quotes, and FBACK inside a callback.
    libs = 'CALL_LIB AKMATH; CALL_LIB AKSOLVER; CALL_LIB AKFLUX; CALL_LIB AKTRIX;\n'
    q = 'Double Fcc_Q(Double $VR_X) :: ret $VR_X*$VR_X-4; ::EFcc\n'
    for key, call in [('newton', 'Fcc_NEWTON(%s,3,1e-12,50)'), ('bissecao', 'Fcc_BISECTION(%s,0,3,1e-12,100)'), ('secante', 'Fcc_SECANT(%s,1,3,1e-12,50)'),
                      ('derivada', 'Fcc_DERIV(%s,1,1e-3)'), ('simpson', 'Fcc_SIMPSON(%s,0,3,100)+5'), ('trapezio', 'Fcc_TRAPEZOID(%s,0,3,3000)+5')]:
        name, quoted = call % 'Fcc_Q', call % '"Fcc_Q"'
        check(388, 'sem-aspas-'+key, f'Psh >> ({name}=={quoted}) >> (Fcc_ABS({name}-2)<1e-6);', '11', header=libs, helper=q)
    check(388, 'sem-aspas-sistema', 'Vector $VT_X[1]={3}; Vector $VT_R=Fcc_NEWTONSYSTEM(Fcc_S,$VT_X,1e-12,50); Psh >> (Fcc_ABS($VT_R[0]-2)<1e-9);', '1', header=libs, helper='Vector Fcc_S(Vector $VT_X) :: Vector $VT_Y[1]={$VT_X[0]*$VT_X[0]-4}; ret $VT_Y; ::EFcc\n')
    check(388, 'fback-dentro-do-calculo', 'Psh >> (Fcc_ABS(Fcc_NEWTON(Fcc_F,3,1e-12,50)-2)<1e-9) >> Fcc_G(Fcc_Q,3);', '15', header=libs+'FBACK Double Real(Double $VR_X);\n', helper=q+'Double Fcc_G(Real $VR_F, Double $VR_X) :: ret $VR_F($VR_X); ::EFcc\nDouble Fcc_F(Double $VR_X) :: ret Fcc_G(Fcc_Q,$VR_X); ::EFcc\n')
    types = 'STRUCT P :: Double $VR_A; Double $VR_B; ::ESTRUCT\nFBACK Double Real(Double $VR_X);\nFBACK VOID Muda(REF Double $VR_X, Double $VR_Y);\nFBACK P Faz(Double $VR_A, Double $VR_B);\nFBACK Double Dois(Real $VR_F, Double $VR_A, Double $VR_B);\n'
    for key, body, bad in [
        ('retorno', 'ret Fcc_G(Fcc_ECO,LOSS);', True), ('retorno-sem-perda', 'Double $VR_B=LOSS; ret Fcc_G(Fcc_ECO,0);', False), ('descartado', 'ret Fcc_G(Fcc_ZERO,LOSS);', False),
        ('repasse', 'ret Fcc_GG(Fcc_ECO,LOSS);', True), ('repasse-sem-perda', 'ret Fcc_GG(Fcc_ZERO,LOSS);', False),
        ('ref', 'Double $VR_A; Double $VR_B; Fcc_M(Fcc_P,REF $VR_A,LOSS); ret $VR_A;', True), ('ref-outra', 'Double $VR_A; Double $VR_B; Fcc_M(Fcc_P,REF $VR_A,LOSS); ret $VR_B;', False),
        ('struct', 'P $VR_P=Fcc_H(Fcc_PAR,LOSS); ret $VR_P.$VR_B;', True), ('struct-outro-campo', 'P $VR_P=Fcc_H(Fcc_PAR,LOSS); ret $VR_P.$VR_A;', False),
        ('argumento-seguinte', 'ret Fcc_D(Fcc_DOIS,LOSS,0);', True), ('argumento-seguinte-outro', 'ret Fcc_D(Fcc_DOIS,0,LOSS);', False)]:
        check(388, 'marca-'+key, 'Psh >> Fcc_NEWTON(Fcc_F,0,1e-8,10);', '' if bad else '0', 'underflow' if bad else None, 2 if bad else 0, header=libs+types,
              helper='Double Fcc_IN(Double $VR_T) :: ret 1e300*Fcc_EXP($VR_T-800.0)+1e-120; ::EFcc\n'
                     'Double Fcc_ECO(Double $VR_X) :: ret $VR_X; ::EFcc\nDouble Fcc_ZERO(Double $VR_X) :: ret 0; ::EFcc\n'
                     'Double Fcc_G(Real $VR_F, Double $VR_X) :: ret $VR_F($VR_X); ::EFcc\nDouble Fcc_GG(Real $VR_F, Double $VR_X) :: ret Fcc_G($VR_F,$VR_X); ::EFcc\n'
                     'VOID Fcc_P(REF Double $VR_X, Double $VR_Y) :: $VR_X=$VR_Y; ::EFcc\nVOID Fcc_M(Muda $VR_F, REF Double $VR_X, Double $VR_Y) :: $VR_F(REF $VR_X,$VR_Y); ::EFcc\n'
                     'P Fcc_PAR(Double $VR_A, Double $VR_B) :: P $VR_P; $VR_P.$VR_A=$VR_A; $VR_P.$VR_B=$VR_B; ret $VR_P; ::EFcc\nP Fcc_H(Faz $VR_F, Double $VR_X) :: ret $VR_F(0,$VR_X); ::EFcc\n'
                     'Double Fcc_DOIS(Real $VR_F, Double $VR_A, Double $VR_B) :: ret $VR_F($VR_A); ::EFcc\nDouble Fcc_D(Dois $VR_F, Double $VR_A, Double $VR_B) :: ret $VR_F(Fcc_ECO,$VR_A,$VR_B); ::EFcc\n'
                     'Double Fcc_F(Double $VR_X) :: '+body.replace('LOSS', 'Fcc_DERIV(Fcc_IN,0,0.25)')+' ::EFcc')

    # Rejected by the compiler.
    name, only, use = 'FBACK requer nome de funcao do programa ou parametro FBACK, sem parenteses', 'FBACK apenas como tipo de parametro', 'parametro FBACK so pode ser chamado ou repassado'
    for key, argument, message in [
        ('texto', '"Fcc_SOMAR"', name), ('chamada', 'Fcc_SOMAR(1,2)', name), ('parenteses', '(Fcc_SOMAR)', name), ('null', 'NULL', name), ('numero', '1', name), ('variavel', '$VR_N', name),
        ('nao-declarada', '$VR_Z', 'variavel nao declarada'), ('inexistente', 'Fcc_NADA', name), ('biblioteca', 'Fcc_SQRT', name), ('main', 'Fcc_MAIN', name), ('expressao', 'Fcc_SOMAR+1', name), ('com-ref', 'REF Fcc_SOMAR', 'REF na chamada exige parametro REF'),
        ('aridade', 'Fcc_UM', 'esperado Int(Int, Int), recebido Int(Int)'), ('tipo', 'Fcc_REAL', 'esperado Int(Int, Int), recebido Int(Int, Double)'), ('retorno', 'Fcc_NADAR', 'esperado Int(Int, Int), recebido VOID(Int, Int)'),
        ('por-referencia', 'Fcc_PREF', 'recebido Int(REF Int, Int)'), ('array', 'Fcc_PARR', 'recebido Int(Int[], Int)')]:
        check(389, 'argumento-'+key, f'Int $VR_N; Psh >> Fcc_APLICAR({argument},1,2);', error=message, rc=1, header='CALL_LIB AKMATH;\n'+op, helper=somar+aplicar+
              'Int Fcc_UM(Int $VR_A) :: ret 1; ::EFcc\nInt Fcc_REAL(Int $VR_A, Double $VR_B) :: ret 1; ::EFcc\nVOID Fcc_NADAR(Int $VR_A, Int $VR_B) :: ::EFcc\nInt Fcc_PREF(REF Int $VR_A, Int $VR_B) :: ret 1; ::EFcc\nInt Fcc_PARR(Int $VR_A[], Int $VR_B) :: ret 1; ::EFcc\n')
    for key, body, message in [
        ('guardar', 'Int $VR_N=$VR_F;', use), ('atribuir', '$VR_F=Fcc_SOMAR;', use), ('comparar', 'Psh >> ($VR_F==$VR_F);', use), ('comparar-null', 'Psh >> ($VR_F==NULL);', use), ('imprimir', 'Psh >> $VR_F;', use), ('retornar', 'ret $VR_F;', use),
        ('ler', 'Scn << $VR_F;', use), ('incrementar', '$VR_F++;', use), ('indexar', 'Psh >> $VR_F[0];', use), ('campo', 'Psh >> $VR_F.$VR_X;', use), ('ref-do-parametro', 'Fcc_R(REF $VR_F);', use), ('para-int', 'Fcc_V($VR_F);', use), ('nome-para-int', 'Fcc_V(Fcc_SOMAR);', "esperado '('"),
        ('variavel-local', 'Operacao $VR_G;', only), ('const', 'CONST Operacao $VR_G=1;', only), ('falta-argumento', 'Psh >> $VR_F(1);', "esperado ','"), ('argumento-a-mais', 'Psh >> $VR_F(1,2,3);', "esperado ')'"), ('tipo-do-argumento', 'Psh >> $VR_F(1,"a");', 'tipos incompativeis: esperado Int, recebido Str'),
        ('repasse-outra-assinatura', 'Fcc_W($VR_F);', 'esperado VOID(), recebido Int(Int, Int)'), ('void-com-valor', 'Psh >> $VR_K();', 'chamada VOID sem valor'), ('para-solver', 'Psh >> Fcc_NEWTON($VR_F,0,1e-8,10);', 'requer nome literal de funcao Double(Double)')]:
        check(389, 'uso-'+key, '', error=message, rc=1, header='CALL_LIB AKSOLVER;\n'+op+'FBACK VOID Nada();\n', helper=somar+f'Int Fcc_G(Operacao $VR_F, Nada $VR_K) :: {body} ret 0; ::EFcc\nVOID Fcc_R(REF Int $VR_X) :: ::EFcc\nVOID Fcc_V(Int $VR_X) :: ::EFcc\nVOID Fcc_W(Nada $VR_X) :: ::EFcc\n')
    for key, header, helper, message in [
        ('array', op, 'VOID Fcc_G(Operacao $VR_F[]) :: ::EFcc\n', 'array deve ter tipo numerico'), ('ref', op, 'VOID Fcc_G(REF Operacao $VR_F) :: ::EFcc\n', 'REF nao se aplica a FBACK'), ('retorno', op, 'Operacao Fcc_G() :: ::EFcc\n', only),
        ('campo', op+'STRUCT S :: Operacao $VR_F; ::ESTRUCT\n', '', only), ('campo-live', op+'LIVE STRUCT S :: Operacao $VR_F; ::ESTRUCT\n', '', only), ('alias', op+'DEFINITION X = Operacao;\n', '', only), ('retorno-de-fback', op+'FBACK Operacao X();\n', '', only),
        ('duplicado', op+op, '', 'FBACK duplicado: Operacao'), ('nome-reservado', 'FBACK Int FBACK();\n', '', 'nome de FBACK invalido ou reservado: FBACK'), ('nome-de-outro-tipo', ponto+'FBACK Int Ponto();\n', '', 'nome de FBACK invalido'), ('parametro-repetido', 'FBACK Int X(Int $VR_A, Int $VR_A);\n', '', 'parametro de FBACK repetido: $VR_A'),
        ('sem-nome-de-parametro', 'FBACK Int X(Int);\n', '', 'identificador esperado: $VR_'), ('sem-ponto-e-virgula', 'FBACK Int X()\n', '', "esperado ';'"), ('proprio-tipo', 'FBACK Int X(X $VR_F);\n', '', 'tipo esperado'),
        ('depois-das-funcoes', '', op, 'FBACK antes das funcoes'), ('biblioteca-depois', op+'CALL_LIB AKMATH;\n', '', 'CALL_LIB antes de')]:
        check(389, 'declaracao-'+key, '', error=message, rc=1, header=header, helper=helper)
    check(389, 'declaracao-dentro-de-funcao', op, error='FBACK antes das funcoes', rc=1)
