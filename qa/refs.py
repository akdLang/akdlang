"""Sprint 07: REF parameters.
Expected values are derived from docs/archive/technical/SPRINT-07.md, not from the output."""


def register(case):
    def check(group, name, body, expected='', error=None, rc=0, header='', helper='', stdin=''):
        source = header + 'Int Fcc_MAIN() ::\n' + body + '\nret 0;\n::EFcc\n' + helper
        case(f'REF{group}', name, source=source, expected=None if rc == 1 else expected,
             compile_error=rc == 1, rc=rc, err=error, stdin=stdin)

    dobrar = 'VOID Fcc_DOBRAR(REF Int $VR_X) :: $VR_X=$VR_X*2; ::EFcc\n'
    trocar = 'VOID Fcc_TROCAR(REF Int $VR_A, REF Int $VR_B) :: Int $VR_T=$VR_A; $VR_A=$VR_B; $VR_B=$VR_T; ::EFcc\n'
    ponto = 'STRUCT Ponto :: Int $VR_X; Int $VR_Y; ::ESTRUCT\nSTRUCT Reta :: Ponto $VR_P; Ponto $VR_Q; Int $VR_K; ::ESTRUCT\n'
    no = 'LIVE STRUCT No :: Int $VR_V; Ponto $VR_P; No $VR_N; Str $VR_S; ::ESTRUCT\n'
    lixo = 'VOID Fcc_LIXO() :: Int $VR_I; Str $VR_S; FOR $VR_I=0; $VR_I<600; $VR_I++ :: $VR_S="a"+"b"; ::EFOR ::EFcc\n'

    # The argument itself changes, for every type.
    check(380, 'exemplo-da-proposta', 'Int $VR_A=5; Fcc_DOBRAR(REF $VR_A); Psh >> $VR_A \\L;', '10\n', helper=dobrar)
    for key, ty, first, second, show, expected in [
        ('int', 'Int', '1', '-7', '$VR_A', '-7'), ('float', 'Float', '1.0', '0.5', '$VR_A', '0.5'), ('double', 'Double', '1.0', '2.25', '$VR_A', '2.25'),
        ('bool', 'Bool', 'FALSE', 'TRUE', '$VR_A', '1'), ('byte', 'Byte', 'Byte(1)', 'Byte(255)', '$VR_A', '255'), ('char', 'Char', "'a'", "'ç'", '$VR_A', 'ç'),
        ('str', 'Str', '"a"', '"b"+"c"', '$VR_A', 'bc'), ('enum', 'Cor', 'AZUL', 'VERDE', 'Str($VR_A)', 'VERDE'),
        ('complex', 'Complex', 'Fcc_COMPLEX(1,1)', 'Fcc_COMPLEX(3,4)', 'Fcc_CABS($VR_A)', '5'), ('bigint', 'BigInt', 'Fcc_BIGINT("1")', 'Fcc_BIGFACT(20)', '$VR_A', '2432902008176640000'),
        ('bigrat', 'BigRat', 'Fcc_BIGRAT("1/2")', 'Fcc_BIGRAT("2/6")', '$VR_A', '1/3')]:
        # The neighbours of the argument in the frame keep their values.
        check(380, 'tipo-'+key, f'Int $VR_I=3; {ty} $VR_A={first}; Int $VR_J=4; Fcc_F(REF $VR_A); Psh >> {show} >> " " >> $VR_I >> $VR_J;', expected+' 34',
              header='CALL_LIB AKCOMPLEX; CALL_LIB AKMAG;\nENUM Cor :: AZUL, VERDE ::EENUM\n', helper=f'VOID Fcc_F(REF {ty} $VR_X) :: $VR_X={second}; ::EFcc\n')
    check(380, 'tipo-matrix', 'Matrix $VT_A[1][2]={{1,2}}; Fcc_F(REF $VT_A); Psh >> Fcc_ROWS($VT_A) >> $VT_A[2][0];', '37', header='CALL_LIB AKTRIX;\n',
          helper='VOID Fcc_F(REF Matrix $VT_X) :: Matrix $VT_N[3][1]; $VT_X=$VT_N; $VT_X[2][0]=6; $VT_X[2][0]++; ::EFcc\n')
    check(380, 'tipo-vector', 'Vector $VT_A[1]={1}; Fcc_F(REF $VT_A); Psh >> Fcc_LEN($VT_A) >> $VT_A[1];', '25', header='CALL_LIB AKTRIX;\n', helper='VOID Fcc_F(REF Vector $VT_X) :: Vector $VT_N[2]={4,5}; $VT_X=$VT_N; ::EFcc\n')
    check(380, 'tipo-file', 'File $VR_A; Fcc_F(REF $VR_A); Psh >> ($VR_A==NULL); Fcc_CLOSE($VR_A);', '0', header='CALL_LIB AKFILE;\n', helper='VOID Fcc_F(REF File $VR_X) :: $VR_X=Fcc_OPEN("ref.txt","w"); ::EFcc\n')
    check(380, 'alias', 'Idade $VR_A=4; Int $VR_B=5; Fcc_F(REF $VR_A); Fcc_F(REF $VR_B); Psh >> $VR_A >> $VR_B;', '56', header='DEFINITION Idade = Int;\n', helper='VOID Fcc_F(REF Idade $VR_X) :: $VR_X++; ::EFcc\n')
    check(380, 'operadores', 'Int $VR_A=5; Fcc_F(REF $VR_A); Psh >> $VR_A;', '8', helper='VOID Fcc_F(REF Int $VR_X) :: $VR_X++; $VR_X+=4; $VR_X*=2; $VR_X%=12; $VR_X--; $VR_X=-$VR_X; $VR_X-=-15; ::EFcc\n')
    check(380, 'leitura-da-entrada', 'Int $VR_A; Char $VR_C; Fcc_F(REF $VR_A, REF $VR_C); Psh >> $VR_A >> $VR_C;', '42z', helper='VOID Fcc_F(REF Int $VR_X, REF Char $VR_Y) :: Scn << $VR_Y << $VR_X; ::EFcc\n', stdin='z42')
    check(380, 'leitura-de-linha', 'Str $VR_A; Psh >> Fcc_F(REF $VR_A) >> $VR_A;', '1linha', header='CALL_LIB AKFILE;\n',
          helper='Int Fcc_F(REF Str $VR_X) :: File $VR_F=Fcc_OPEN("ref.txt","w"); Fcc_WRITE($VR_F,"linha"); Fcc_CLOSE($VR_F); $VR_F=Fcc_OPEN("ref.txt","r"); Int $VR_R=Fcc_READLINE($VR_F,$VR_X); Fcc_CLOSE($VR_F); ret $VR_R; ::EFcc\n')
    check(380, 'laco-pela-referencia', 'Int $VR_A; Int $VR_S; Fcc_F(REF $VR_A, REF $VR_S); Psh >> $VR_A >> " " >> $VR_S;', '5 10', helper='VOID Fcc_F(REF Int $VR_I, REF Int $VR_S) :: FOR $VR_I=0; $VR_I<5; $VR_I++ :: $VR_S+=$VR_I; ::EFOR ::EFcc\n')
    check(380, 'sem-ref-continua-copia', 'Int $VR_A=5; Fcc_F($VR_A); Psh >> $VR_A;', '5', helper='VOID Fcc_F(Int $VR_X) :: $VR_X=9; ::EFcc\n')

    # Fields and elements.
    check(381, 'elemento-da-pilha', 'Int $VR_A[3]={1,2,3}; Fcc_DOBRAR(REF $VR_A[1]); Psh >> $VR_A[0] >> $VR_A[1] >> $VR_A[2];', '143', helper=dobrar)
    check(381, 'elemento-do-heap', 'Int $VR_N=3; Int $VR_A[$VR_N]={1,2,3}; Fcc_DOBRAR(REF $VR_A[2]); Psh >> $VR_A[0] >> $VR_A[1] >> $VR_A[2];', '126', helper=dobrar)
    check(381, 'elemento-2d', 'Int $VR_A[2][2]={{1,2},{3,4}}; Fcc_TROCAR(REF $VR_A[0][1], REF $VR_A[1][0]); Psh >> $VR_A[0][0] >> $VR_A[0][1] >> $VR_A[1][0] >> $VR_A[1][1];', '1324', helper=trocar)
    check(381, 'elemento-de-parametro', 'Int $VR_A[2]={3,4}; Fcc_G($VR_A); Psh >> $VR_A[0] >> $VR_A[1];', '38', helper=dobrar+'VOID Fcc_G(Int $VR_V[]) :: Fcc_DOBRAR(REF $VR_V[1]); ::EFcc\n')
    check(381, 'indice-avaliado-uma-vez', 'Int $VR_I; Int $VR_A[3]={1,2,3}; Fcc_DOBRAR(REF $VR_A[Fcc_PROX(REF $VR_I)]); Psh >> $VR_I >> $VR_A[0] >> $VR_A[1] >> $VR_A[2];', '1143', helper=dobrar+'Int Fcc_PROX(REF Int $VR_X) :: $VR_X++; ret $VR_X; ::EFcc\n')
    check(381, 'indice-fora', 'Int $VR_A[3];\nFcc_DOBRAR(REF $VR_A[3]);', '', 'case.akdl:3: indice de array fora dos limites', 2, helper=dobrar)
    check(381, 'array-nao-criado', 'Int $VR_N=2; IF 0 :: Int $VR_A[$VR_N]; ::EIF Fcc_DOBRAR(REF $VR_A[0]);', '', 'array nao inicializado', 2, helper=dobrar)
    check(381, 'campo', 'Ponto $VR_P; $VR_P.$VR_X=1; $VR_P.$VR_Y=2; Fcc_TROCAR(REF $VR_P.$VR_X, REF $VR_P.$VR_Y); Psh >> $VR_P.$VR_X >> $VR_P.$VR_Y;', '21', header=ponto, helper=trocar)
    check(381, 'campo-aninhado', 'Reta $VR_R; $VR_R.$VR_Q.$VR_Y=4; Fcc_DOBRAR(REF $VR_R.$VR_Q.$VR_Y); Psh >> $VR_R.$VR_P.$VR_Y >> $VR_R.$VR_Q.$VR_X >> $VR_R.$VR_Q.$VR_Y >> $VR_R.$VR_K;', '0080', header=ponto, helper=dobrar)
    check(381, 'struct-inteira', 'Reta $VR_R; $VR_R.$VR_K=7; Fcc_F(REF $VR_R.$VR_Q); Psh >> $VR_R.$VR_P.$VR_X >> $VR_R.$VR_Q.$VR_X >> $VR_R.$VR_Q.$VR_Y >> $VR_R.$VR_K;', '0897', header=ponto,
          helper='VOID Fcc_F(REF Ponto $VR_P) :: Ponto $VR_N; $VR_N.$VR_X=8; $VR_P=$VR_N; $VR_N.$VR_X=1; $VR_P.$VR_Y=9; ::EFcc\n')
    check(381, 'struct-lida-e-copiada', 'Ponto $VR_P; $VR_P.$VR_X=3; Psh >> Fcc_F(REF $VR_P) >> $VR_P.$VR_X;', '43', header=ponto,
          helper='Int Fcc_F(REF Ponto $VR_P) :: Ponto $VR_C=$VR_P; $VR_C.$VR_X=4; ret $VR_C.$VR_X+Fcc_V($VR_P); ::EFcc\nInt Fcc_V(Ponto $VR_P) :: $VR_P.$VR_X=99; ret 0; ::EFcc\n')
    check(381, 'struct-retornada-por-valor', 'Ponto $VR_P; $VR_P.$VR_X=3; Ponto $VR_C=Fcc_F(REF $VR_P); $VR_C.$VR_X=5; Psh >> $VR_P.$VR_X >> $VR_C.$VR_X >> $VR_C.$VR_Y;', '356', header=ponto, helper='Ponto Fcc_F(REF Ponto $VR_P) :: $VR_P.$VR_Y=6; ret $VR_P; ::EFcc\n')
    check(381, 'campo-de-live', 'No $VR_N; $VR_N.$VR_V=4; $VR_N.$VR_P.$VR_Y=5; Fcc_DOBRAR(REF $VR_N.$VR_V); Fcc_DOBRAR(REF $VR_N.$VR_P.$VR_Y); Psh >> $VR_N.$VR_V >> $VR_N.$VR_P.$VR_X >> $VR_N.$VR_P.$VR_Y;', '8010', header=ponto+no, helper=dobrar)
    check(381, 'live-inteira', 'No $VR_N; $VR_N.$VR_V=4; Fcc_F(REF $VR_N); Psh >> $VR_N.$VR_V >> $VR_N.$VR_N.$VR_V;', '14', header=ponto+no, helper='VOID Fcc_F(REF No $VR_X) :: No $VR_M; $VR_M.$VR_V=1; $VR_M.$VR_N=$VR_X; $VR_X=$VR_M; ::EFcc\n')
    check(381, 'live-recebe-null', 'No $VR_N; Fcc_F(REF $VR_N); Psh >> ($VR_N==NULL);', '1', header=ponto+no, helper='VOID Fcc_F(REF No $VR_X) :: $VR_X=NULL; ::EFcc\n')
    check(381, 'campo-de-live-null', 'No $VR_N=NULL;\nFcc_DOBRAR(REF $VR_N.$VR_V);', '', 'case.akdl:6: acesso a campo de LIVE STRUCT NULL: $VR_V', 2, header=ponto+no, helper=dobrar)
    check(381, 'vector-em-campo', 'Caixa $VR_C; Vector $VT_A[1]={3}; $VR_C.$VT_V=$VT_A; Fcc_F(REF $VR_C.$VT_V); Psh >> $VR_C.$VT_V[0] >> $VT_A[0];', '93', header='LIVE STRUCT Caixa :: Vector $VT_V; ::ESTRUCT\n', helper='VOID Fcc_F(REF Vector $VT_X) :: Vector $VT_N[1]={9}; $VT_X=$VT_N; ::EFcc\n')

    # Calls. A reference can be passed on, and lasts for the call only.
    check(382, 'repasse', 'Int $VR_A=3; Fcc_G(REF $VR_A); Psh >> $VR_A;', '13', helper=dobrar+'VOID Fcc_G(REF Int $VR_X) :: Fcc_DOBRAR(REF $VR_X); Fcc_DOBRAR(REF $VR_X); $VR_X++; ::EFcc\n')
    check(382, 'repasse-de-campo', 'Reta $VR_R; $VR_R.$VR_Q.$VR_Y=3; Fcc_G(REF $VR_R); Psh >> $VR_R.$VR_Q.$VR_Y >> $VR_R.$VR_Q.$VR_X;', '60', header=ponto, helper=dobrar+'VOID Fcc_G(REF Reta $VR_X) :: Fcc_H(REF $VR_X.$VR_Q); ::EFcc\nVOID Fcc_H(REF Ponto $VR_X) :: Fcc_DOBRAR(REF $VR_X.$VR_Y); ::EFcc\n')
    check(382, 'repasse-por-valor', 'Int $VR_A=3; Fcc_G(REF $VR_A); Psh >> $VR_A;', '3', helper='VOID Fcc_G(REF Int $VR_X) :: Fcc_V($VR_X); ::EFcc\nVOID Fcc_V(Int $VR_X) :: $VR_X=9; ::EFcc\n')
    check(382, 'recursao', 'Int $VR_A; Fcc_G(REF $VR_A,1000); Psh >> $VR_A;', '500500', helper='VOID Fcc_G(REF Int $VR_X, Int $VR_N) :: IF $VR_N==0 :: ret; ::EIF $VR_X+=$VR_N; Fcc_G(REF $VR_X,$VR_N-1); ::EFcc\n')
    check(382, 'mesma-variavel-duas-vezes', 'Int $VR_A=3; Fcc_F(REF $VR_A, REF $VR_A); Psh >> $VR_A;', '14', helper='VOID Fcc_F(REF Int $VR_X, REF Int $VR_Y) :: $VR_X=$VR_X+4; $VR_Y=$VR_Y*2; ::EFcc\n')
    check(382, 'troca', 'Int $VR_A=1; Int $VR_B=2; Fcc_TROCAR(REF $VR_A, REF $VR_B); Psh >> $VR_A >> $VR_B;', '21', helper=trocar)
    check(382, 'argumentos-misturados', 'Int $VR_A=1; Ponto $VR_P; $VR_P.$VR_X=2; Int $VR_V[2]={3,4}; Double $VR_D=0.5; Fcc_F(5, REF $VR_A, $VR_P, REF $VR_P, $VR_V, REF $VR_D, 6); Psh >> $VR_A >> " " >> $VR_P.$VR_X >> " " >> $VR_V[1] >> " " >> $VR_D;', '11 12 40 6.5', header=ponto,
          helper='VOID Fcc_F(Int $VR_I, REF Int $VR_A, Ponto $VR_C, REF Ponto $VR_P, Int $VR_V[], REF Double $VR_D, Int $VR_J) :: $VR_A=$VR_I+$VR_J; $VR_C.$VR_X=10; $VR_P.$VR_X=$VR_P.$VR_X+$VR_C.$VR_X; $VR_V[1]=$VR_V[1]*10; $VR_D+=$VR_J; ::EFcc\n')
    check(382, 'ordem-dos-argumentos', 'Int $VR_A=1; Psh >> Fcc_F($VR_A, REF $VR_A, Fcc_G(REF $VR_A), $VR_A);', '1557', helper='Int Fcc_G(REF Int $VR_X) :: $VR_X=5; ret 5; ::EFcc\nInt Fcc_F(Int $VR_A, REF Int $VR_B, Int $VR_C, Int $VR_D) :: Int $VR_R=$VR_A*1000+$VR_B*100+$VR_C*10+$VR_D; ret $VR_R+2; ::EFcc\n')
    check(382, 'na-expressao', 'Int $VR_A=1; Psh >> 10*Fcc_F(REF $VR_A)+$VR_A;', '22', helper='Int Fcc_F(REF Int $VR_X) :: $VR_X++; ret $VR_X; ::EFcc\n')
    check(382, 'na-condicao', 'Int $VR_A=3; Int $VR_N; WHILE Fcc_F(REF $VR_A)>0 :: $VR_N++; ::EWHILE Psh >> $VR_A >> $VR_N;', '02', helper='Int Fcc_F(REF Int $VR_X) :: $VR_X--; ret $VR_X; ::EFcc\n')

    # The collector sees the target through the address, even when the call
    # drops the last other reference.
    check(383, 'str-sobrevive', 'Str $VR_A="x"+"y"; Fcc_F(REF $VR_A); Fcc_LIXO(); Psh >> $VR_A;', 'xyz', helper=lixo+'VOID Fcc_F(REF Str $VR_X) :: Fcc_LIXO(); $VR_X=$VR_X+"z"; Fcc_LIXO(); ::EFcc\n')
    check(383, 'instancia-solta', 'No $VR_N; $VR_N.$VR_V=4; Psh >> Fcc_F(REF $VR_N, REF $VR_N.$VR_V);', '51', header=ponto+no, helper=lixo+'Int Fcc_F(REF No $VR_N, REF Int $VR_V) :: $VR_N=NULL; Fcc_LIXO(); $VR_V++; Fcc_LIXO(); ret $VR_V*10+($VR_N==NULL); ::EFcc\n')
    check(383, 'instancia-trocada-no-argumento', 'No $VR_N; $VR_N.$VR_V=4; Psh >> Fcc_F(REF $VR_N.$VR_V, Fcc_G(REF $VR_N)) >> $VR_N.$VR_V;', '570', header=ponto+no, helper=lixo+'Int Fcc_G(REF No $VR_X) :: No $VR_M; $VR_X=$VR_M; Fcc_LIXO(); ret 7; ::EFcc\nInt Fcc_F(REF Int $VR_V, Int $VR_K) :: Fcc_LIXO(); $VR_V++; ret $VR_V*10+$VR_K; ::EFcc\n')
    check(383, 'str-em-instancia', 'No $VR_N; Fcc_F(REF $VR_N.$VR_S); Fcc_LIXO(); Psh >> $VR_N.$VR_S;', 'xy', header=ponto+no, helper=lixo+'VOID Fcc_F(REF Str $VR_X) :: $VR_X="x"+"y"; ::EFcc\n')
    check(383, 'array-do-heap', 'Int $VR_N=1000; Int $VR_A[$VR_N]; Fcc_F(REF $VR_A[999]); Fcc_LIXO(); Psh >> $VR_A[999] >> $VR_A[998];', '30', helper=lixo+'VOID Fcc_F(REF Int $VR_X) :: Fcc_LIXO(); $VR_X=3; ::EFcc\n')
    # A lost sample follows the value through the reference, and only the value.
    libs = 'CALL_LIB AKMATH; CALL_LIB AKSOLVER; CALL_LIB AKFLUX; CALL_LIB AKTRIX;\nSTRUCT P :: Double $VR_A; Double $VR_B; ::ESTRUCT\nSTRUCT R :: Int $VR_K; P $VR_P; ::ESTRUCT\nLIVE STRUCT L :: Int $VR_K; P $VR_P; Double $VR_D; ::ESTRUCT\n'
    for key, body, bad in [
        ('variavel', 'Double $VR_A; Fcc_P(REF $VR_A,LOSS); ret $VR_A;', True), ('outra-variavel', 'Double $VR_A; Double $VR_B; Fcc_P(REF $VR_A,LOSS); ret $VR_B;', False),
        ('sobrescrita', 'Double $VR_A=LOSS; Fcc_P(REF $VR_A,0); ret $VR_A;', False), ('lida', 'Double $VR_A=LOSS; ret Fcc_L(REF $VR_A);', True), ('lida-sem-perda', 'Double $VR_B=LOSS; Double $VR_A; ret Fcc_L(REF $VR_A);', False),
        ('composta', 'Double $VR_A=LOSS; Fcc_C(REF $VR_A); ret $VR_A;', True), ('repasse', 'Double $VR_A; Fcc_PP(REF $VR_A,LOSS); ret $VR_A;', True),
        ('elemento-da-pilha', 'Double $VR_A[2]; Fcc_P(REF $VR_A[1],LOSS); ret $VR_A[1];', True), ('elemento-da-pilha-outro', 'Double $VR_A[2]; Fcc_P(REF $VR_A[1],LOSS); ret $VR_A[0];', False),
        ('elemento-do-heap', 'Double $VR_A[2][2]; Fcc_P(REF $VR_A[1][0],LOSS); ret $VR_A[1][0];', True), ('elemento-do-heap-outro', 'Double $VR_A[2][2]; Fcc_P(REF $VR_A[1][0],LOSS); ret $VR_A[0][1]+$VR_A[1][1];', False),
        ('campo', 'R $VR_R; Fcc_P(REF $VR_R.$VR_P.$VR_B,LOSS); ret $VR_R.$VR_P.$VR_B;', True), ('campo-outro', 'R $VR_R; Fcc_P(REF $VR_R.$VR_P.$VR_B,LOSS); ret $VR_R.$VR_P.$VR_A;', False),
        ('campo-de-live', 'L $VR_U; Fcc_P(REF $VR_U.$VR_P.$VR_B,LOSS); ret $VR_U.$VR_P.$VR_B;', True), ('campo-de-live-outro', 'L $VR_U; Fcc_P(REF $VR_U.$VR_P.$VR_B,LOSS); ret $VR_U.$VR_P.$VR_A+$VR_U.$VR_D;', False),
        ('campo-pela-referencia', 'R $VR_R; Fcc_RB(REF $VR_R,LOSS); ret $VR_R.$VR_P.$VR_B;', True), ('campo-pela-referencia-outro', 'R $VR_R; Fcc_RB(REF $VR_R,LOSS); ret $VR_R.$VR_P.$VR_A;', False),
        ('live-pela-referencia', 'L $VR_U; Fcc_LD(REF $VR_U,LOSS); ret $VR_U.$VR_D;', True), ('live-pela-referencia-outro', 'L $VR_U; Fcc_LD(REF $VR_U,LOSS); ret $VR_U.$VR_P.$VR_B;', False),
        ('struct-escrita', 'R $VR_R; Fcc_PS(REF $VR_R.$VR_P,LOSS); ret $VR_R.$VR_P.$VR_B;', True), ('struct-escrita-outro', 'R $VR_R; Fcc_PS(REF $VR_R.$VR_P,LOSS); ret $VR_R.$VR_P.$VR_A;', False),
        ('struct-lida', 'R $VR_R; $VR_R.$VR_P.$VR_B=LOSS; P $VR_C=Fcc_RP(REF $VR_R); ret $VR_C.$VR_B;', True), ('struct-lida-outro', 'R $VR_R; $VR_R.$VR_P.$VR_B=LOSS; P $VR_C=Fcc_RP(REF $VR_R); ret $VR_C.$VR_A;', False),
        ('matrix', 'Vector $VT_V[2]; Fcc_VT(REF $VT_V,LOSS); ret $VT_V[1];', True), ('matrix-outro', 'Vector $VT_V[2]; Fcc_VT(REF $VT_V,LOSS); ret $VT_V[0];', False),
        ('ordem-dos-argumentos', 'Double $VR_A; Double $VR_B; Fcc_M(LOSS,REF $VR_A,0,REF $VR_B); ret $VR_B;', True), ('ordem-dos-argumentos-outro', 'Double $VR_A; Double $VR_B; Fcc_M(LOSS,REF $VR_A,0,REF $VR_B); ret $VR_A;', False)]:
        check(383, 'marca-'+key, 'Psh >> Fcc_NEWTON("Fcc_F",0,1e-8,10);', '' if bad else '0', 'underflow' if bad else None, 2 if bad else 0, header=libs,
              helper='Double Fcc_IN(Double $VR_T) :: ret 1e300*Fcc_EXP($VR_T-800.0)+1e-120; ::EFcc\n'
                     'VOID Fcc_P(REF Double $VR_X, Double $VR_Y) :: $VR_X=$VR_Y; ::EFcc\nVOID Fcc_PP(REF Double $VR_X, Double $VR_Y) :: Fcc_P(REF $VR_X,$VR_Y); ::EFcc\n'
                     'Double Fcc_L(REF Double $VR_X) :: ret $VR_X; ::EFcc\nVOID Fcc_C(REF Double $VR_X) :: $VR_X*=1; $VR_X++; $VR_X--; ::EFcc\n'
                     'VOID Fcc_RB(REF R $VR_X, Double $VR_Y) :: Fcc_P(REF $VR_X.$VR_P.$VR_B,$VR_Y); ::EFcc\nVOID Fcc_LD(REF L $VR_X, Double $VR_Y) :: $VR_X.$VR_D=$VR_Y; ::EFcc\n'
                     'VOID Fcc_PS(REF P $VR_X, Double $VR_Y) :: P $VR_L; $VR_L.$VR_B=$VR_Y; $VR_X=$VR_L; ::EFcc\nP Fcc_RP(REF R $VR_X) :: ret $VR_X.$VR_P; ::EFcc\n'
                     'VOID Fcc_VT(REF Vector $VT_X, Double $VR_Y) :: $VT_X[1]=$VR_Y; ::EFcc\n'
                     'VOID Fcc_M(Double $VR_A, REF Double $VR_X, Double $VR_B, REF Double $VR_Y) :: $VR_X=$VR_B; $VR_Y=$VR_A; ::EFcc\n'
                     'Double Fcc_F(Double $VR_X) :: '+body.replace('LOSS', 'Fcc_DERIV("Fcc_IN",0,0.25)')+' ::EFcc')

    # Rejected by the compiler.
    need, only, target = 'parametro REF exige REF tambem na chamada', 'REF apenas em parametro e no argumento correspondente', 'REF requer variavel, campo ou elemento de array, sem expressao'
    for key, body, message in [
        ('sem-ref-na-chamada', 'Int $VR_A; Fcc_DOBRAR($VR_A);', need), ('literal-sem-ref', 'Fcc_DOBRAR(5);', need),
        ('literal', 'Fcc_DOBRAR(REF 5);', target), ('texto', 'Fcc_DOBRAR(REF "$VR_A");', target), ('null', 'Fcc_DOBRAR(REF NULL);', target),
        ('chamada', 'Fcc_DOBRAR(REF Int("1"));', target), ('parenteses', 'Int $VR_A; Fcc_DOBRAR(REF ($VR_A));', target), ('negativo', 'Int $VR_A; Fcc_DOBRAR(REF -$VR_A);', target),
        ('expressao', 'Int $VR_A; Fcc_DOBRAR(REF $VR_A+1);', target), ('aritmetica', 'Int $VR_A[2]; Fcc_DOBRAR(REF $VR_A[0]+1);', target), ('incremento', 'Int $VR_A; Fcc_DOBRAR(REF $VR_A++);', target),
        ('ref-repetido', 'Int $VR_A; Fcc_DOBRAR(REF REF $VR_A);', target),
        ('const', 'CONST Int $VR_K=5; Fcc_DOBRAR(REF $VR_K);', 'CONST nao pode ser alterada'), ('nao-declarada', 'Fcc_DOBRAR(REF $VR_A);', 'variavel nao declarada'),
        ('outro-tipo', 'Double $VR_A; Fcc_DOBRAR(REF $VR_A);', 'esperado Int, recebido Double'), ('byte-para-int', 'Byte $VR_A; Fcc_DOBRAR(REF $VR_A);', 'esperado Int, recebido Byte'),
        ('elemento-de-outro-tipo', 'Float $VR_A[2]; Fcc_DOBRAR(REF $VR_A[0]);', 'esperado Int, recebido Float'),
        ('array-inteiro', 'Int $VR_A[2]; Fcc_DOBRAR(REF $VR_A);', 'REF requer elemento do array'), ('indice-a-mais', 'Int $VR_A[2]; Fcc_DOBRAR(REF $VR_A[0][0]);', 'indice a mais'), ('indice-em-escalar', 'Int $VR_A; Fcc_DOBRAR(REF $VR_A[0]);', 'variavel nao e array'),
        ('variavel-local', 'Int $VR_A; REF Int $VR_B=$VR_A;', only), ('na-expressao', 'Int $VR_A; Int $VR_B=REF $VR_A;', only), ('no-retorno', 'Int $VR_A; ret REF $VR_A;', only), ('const-ref', 'CONST REF Int $VR_A=1;', only)]:
        check(384, key, body, error=message, rc=1, helper=dobrar)
    check(384, 'ref-para-valor', 'Int $VR_A; Fcc_F(REF $VR_A);', error='REF na chamada exige parametro REF', rc=1, helper='VOID Fcc_F(Int $VR_X) :: ::EFcc\n')
    check(384, 'ref-para-array', 'Int $VR_A[2]; Fcc_F(REF $VR_A);', error='REF na chamada exige parametro REF', rc=1, helper='VOID Fcc_F(Int $VR_X[]) :: ::EFcc\n')
    check(384, 'ref-em-biblioteca', 'Double $VR_A; Psh >> Fcc_SQRT(REF $VR_A);', error=only, rc=1, header='CALL_LIB AKMATH;\n')
    check(384, 'elemento-de-matrix', 'Matrix $VT_A[2][2]; Fcc_F(REF $VT_A[0][0]);', error='REF nao aceita elemento de Matrix ou Vector', rc=1, helper='VOID Fcc_F(REF Double $VR_X) :: ::EFcc\n')
    check(384, 'outra-struct', 'Reta $VR_R; Fcc_F(REF $VR_R);', error='esperado Ponto, recebido Reta', rc=1, header=ponto, helper='VOID Fcc_F(REF Ponto $VR_X) :: ::EFcc\n')
    check(384, 'alias-no-diagnostico', 'Double $VR_A; Fcc_F(REF $VR_A);', error='esperado Idade (Int), recebido Double', rc=1, header='DEFINITION Idade = Int;\n', helper='VOID Fcc_F(REF Idade $VR_X) :: ::EFcc\n')
    for key, code, message in [
        ('parametro-array', 'VOID Fcc_F(REF Int $VR_X[]) :: ::EFcc\n', 'REF nao se aplica a array'), ('parametro-void', 'VOID Fcc_F(REF VOID $VR_X) :: ::EFcc\n', 'VOID apenas como retorno'), ('parametro-ref-ref', 'VOID Fcc_F(REF REF Int $VR_X) :: ::EFcc\n', only),
        ('parametro-depois-do-tipo', 'VOID Fcc_F(Int REF $VR_X) :: ::EFcc\n', 'identificador esperado: $VR_'), ('tipo-de-retorno', 'REF Int Fcc_F(REF Int $VR_X) :: ret $VR_X; ::EFcc\n', only)]:
        check(384, key, '', error=message, rc=1, helper=code)
    check(384, 'campo', '', error=only, rc=1, header='STRUCT S :: REF Int $VR_A; ::ESTRUCT\n')
    check(384, 'nome-reservado', '', error='nome de DEFINITION invalido ou reservado: REF', rc=1, header='DEFINITION REF = Int;\n')
    check(384, 'callback', 'Psh >> Fcc_NEWTON("Fcc_F",0,1e-8,10);', error='requer nome literal de funcao Double(Double)', rc=1, header='CALL_LIB AKSOLVER;\n', helper='Double Fcc_F(REF Double $VR_X) :: ret $VR_X; ::EFcc\n')
