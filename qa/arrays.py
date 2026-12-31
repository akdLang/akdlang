"""Sprint 06: arrays with a size computed at run time and two dimensions.
Expected values are derived from docs/SPRINT-06.md, not from the output."""


def register(case):
    def check(group, name, body, expected='', error=None, rc=0, header='', helper='', stdin=''):
        # The body starts at line 2 when there is no header.
        source = header + 'Int Fcc_MAIN() ::\n' + body + '\nret 0;\n::EFcc\n' + helper
        case(f'ARR{group}', name, source=source, expected=None if rc == 1 else expected,
             compile_error=rc == 1, rc=rc, err=error, stdin=stdin)

    soma = 'Int Fcc_SOMA(Int $VR_A[]) :: Int $VR_S; Int $VR_I; FOR $VR_I=0; $VR_I<Fcc_LEN($VR_A); $VR_I++ :: $VR_S+=$VR_A[$VR_I]; ::EFOR ret $VR_S; ::EFcc\n'
    lixo = 'Void Fcc_LIXO() :: Int $VR_I; Str $VR_S; FOR $VR_I=0; $VR_I<600; $VR_I++ :: $VR_S="a"+"b"; ::EFOR ::EFcc\n'

    # Sizes. The array has the size of the expression and starts with zeros.
    check(373, 'exemplo-da-proposta', 'Int $VR_N; Scn << $VR_N; Int $VR_V[$VR_N]; Double $VR_M[3][4]; $VR_M[1][2]=5.0; Psh >> Fcc_LEN($VR_V) >> " " >> $VR_M[1][2] \\L;', '7 5\n', stdin='7')
    for key, before, size, n in [
        ('variavel', 'Int $VR_N=4;', '$VR_N', 4), ('const', 'CONST Int $VR_N=5;', '$VR_N', 5),
        ('expressao', 'Int $VR_N=4;', '$VR_N*2+1', 9), ('chamada', '', 'Fcc_TRES()', 3),
        ('hexadecimal', '', '0x10', 16), ('parenteses', '', '(6)', 6), ('conversao', '', 'Int("12")', 12),
        ('elemento', 'Int $VR_B[2]={3,8};', '$VR_B[1]', 8), ('tamanho-de-outro', 'Int $VR_B[6];', 'Fcc_LEN($VR_B)', 6),
        ('um', 'Int $VR_N=1;', '$VR_N', 1), ('literal-8192', '', '8192', 8192), ('literal-8193', '', '8193', 8193),
        ('literal-100000', '', '100000', 100000), ('variavel-100000', 'Int $VR_N=100000;', '$VR_N', 100000)]:
        check(373, 'tamanho-'+key, f'{before} Int $VR_A[{size}]; $VR_A[{n-1}]+=7; Psh >> Fcc_LEN($VR_A) >> " " >> $VR_A[0] >> " " >> $VR_A[{n-1}];',
              f'{n} {7 if n == 1 else 0} 7', helper='Int Fcc_TRES() :: ret 3; ::EFcc\n')
    check(373, 'avaliado-uma-vez', 'Int $VR_A[Fcc_T(2)][Fcc_T(3)]; Psh >> Fcc_LEN($VR_A);', '236', helper='Int Fcc_T(Int $VR_N) :: Psh >> $VR_N; ret $VR_N; ::EFcc\n')
    check(373, 'nao-muda', 'Int $VR_N=3; Int $VR_A[$VR_N]; $VR_N=50; Psh >> Fcc_LEN($VR_A); $VR_A[3]=1;', '3', 'indice de array fora dos limites', 2)
    check(373, 'laco-recria', 'Int $VR_I; FOR $VR_I=1; $VR_I<4; $VR_I++ :: Int $VR_A[$VR_I]; Psh >> $VR_A[0] >> Fcc_LEN($VR_A); $VR_A[0]=9; ::EFOR', '010203')
    for key, decl in [('zero', '$VR_A[$VR_N]'), ('negativo', '$VR_A[$VR_N-1]'), ('minimo', '$VR_A[-0x7FFFFFFFFFFFFFFF-1]'),
                      ('zero-linhas', '$VR_A[$VR_N][2]'), ('zero-colunas', '$VR_A[2][$VR_N]'), ('dois-negativos', '$VR_A[-2][-2]')]:
        check(373, 'erro-'+key, f'Int $VR_N=0; Psh >> "x";\nInt {decl};', 'x', 'case.akdl:3: tamanho de array menor que 1', 2)
    for key, decl in [('acima-do-limite', '$VR_A[8388609]'), ('maximo-int', '$VR_A[0x7FFFFFFFFFFFFFFF]'), ('produto-transborda', '$VR_A[4294967296][4294967296]'), ('colunas-enormes', '$VR_A[1][0x7FFFFFFFFFFFFFFF]')]:
        check(373, 'erro-'+key, f'\nDouble {decl}; // AKDLANG_MEMORY=64\n', '', 'case.akdl:3: limite de memoria de arrays excedido', 2)
    check(373, 'no-limite', 'Double $VR_A[8388608]; $VR_A[8388607]=2; Psh >> $VR_A[8388607];', '2')
    check(373, 'ramo-nao-executado', 'IF 0 :: Int $VR_A[2+1]; ::EIF\nPsh >> $VR_A[0];', '', 'case.akdl:3: array nao inicializado', 2)

    # Elements.
    for ty, value, shown in [('Int', '7', '7'), ('Float', '1.5', '1.5'), ('Double', '0.1', '0.10000000000000001')]:
        check(374, 'uma-dimensao-'+ty, f'Int $VR_N=3; {ty} $VR_A[$VR_N]; $VR_A[1]={value}; Psh >> $VR_A[0] >> " " >> $VR_A[1] >> " " >> $VR_A[2];', f'0 {shown} 0')
        check(374, 'duas-dimensoes-'+ty, f'{ty} $VR_A[2][3]; $VR_A[1][0]={value}; Psh >> $VR_A[0][2] >> " " >> $VR_A[1][0] >> " " >> $VR_A[1][1];', f'0 {shown} 0')
    # Every cell is distinct: row*10+column, for square and unequal shapes.
    for r, c in [(1, 1), (1, 5), (5, 1), (3, 4), (4, 3)]:
        check(374, f'posicoes-{r}x{c}', f'Int $VR_R={r}; Int $VR_A[$VR_R][{c}]; Int $VR_I; Int $VR_J; FOR $VR_I=0; $VR_I<{r}; $VR_I++ :: FOR $VR_J=0; $VR_J<{c}; $VR_J++ :: $VR_A[$VR_I][$VR_J]=$VR_I*10+$VR_J; ::EFOR ::EFOR '
              f'FOR $VR_I=0; $VR_I<{r}; $VR_I++ :: FOR $VR_J=0; $VR_J<{c}; $VR_J++ :: Psh >> $VR_A[$VR_I][$VR_J] >> ","; ::EFOR ::EFOR', ''.join(f'{i*10+j},' for i in range(r) for j in range(c)))
    for key, body, out in [
        ('composta', '$VR_A[1][1]=6; $VR_A[1][1]+=4; $VR_A[1][1]%=7; Psh >> $VR_A[1][1];', '3'),
        ('incremento', '$VR_A[0][1]++; $VR_A[0][1]++; $VR_A[1][0]--; Psh >> $VR_A[0][1] >> $VR_A[1][0];', '2-1'),
        ('conversao', '$VR_A[0][0]=2.9; Psh >> $VR_A[0][0];', '2'),
        ('indice-bool-byte', '$VR_A[TRUE][Byte(1)]=5; Psh >> $VR_A[1][1];', '5'),
        ('indice-aninhado', '$VR_A[0][0]=1; $VR_A[1][1]=8; Psh >> $VR_A[$VR_A[0][0]][$VR_A[0][0]];', '8'),
        ('ordem', '$VR_A[Fcc_T(1)][Fcc_T(0)]=Fcc_T(4); Psh >> $VR_A[1][0];', '1044'),
        ('coleta-na-atribuicao', '$VR_A[1][0]=Fcc_COLETA(); Psh >> $VR_A[1][0];', '3')]:
        check(374, key, 'Int $VR_A[2][2]; '+body, out, helper='Int Fcc_T(Int $VR_N) :: Psh >> $VR_N; ret $VR_N; ::EFcc\nInt Fcc_COLETA() :: Fcc_LIXO(); ret 3; ::EFcc\n'+lixo)
    check(374, 'scn', 'Double $VR_A[2][2]; Scn << $VR_A[1][0] << $VR_A[0][1]; Psh >> $VR_A[1][0] >> " " >> $VR_A[0][1];', '2.5 4', stdin='2.5 4')
    for key, body, out in [
        ('inicia-1d', 'Int $VR_N=4; Int $VR_A[$VR_N]={5,6}; Psh >> $VR_A[0] >> $VR_A[1] >> $VR_A[2] >> $VR_A[3];', '5600'),
        ('inicia-1d-vazio', 'Int $VR_N=2; Int $VR_A[$VR_N]={}; Psh >> $VR_A[0] >> $VR_A[1];', '00'),
        ('inicia-2d', 'Int $VR_A[2][3]={{1,2,3},{4,5,6}}; Psh >> $VR_A[0][0] >> $VR_A[0][1] >> $VR_A[0][2] >> $VR_A[1][0] >> $VR_A[1][1] >> $VR_A[1][2];', '123456'),
        ('inicia-2d-parcial', 'Int $VR_A[3][2]={{1},{},{3,4}}; Psh >> $VR_A[0][0] >> $VR_A[0][1] >> $VR_A[1][0] >> $VR_A[1][1] >> $VR_A[2][0] >> $VR_A[2][1];', '100034'),
        ('inicia-converte', 'Float $VR_A[1][2]={{1,0.1}}; Psh >> ($VR_A[0][0]==1) >> ($VR_A[0][1]==Float(0.1));', '11')]:
        check(374, key, body, out)
    for key, body in [('inicia-excede-1d', 'Int $VR_A[$VR_N]={1,2,3};'), ('inicia-excede-linhas', 'Int $VR_A[$VR_N][2]={{1},{2},{3}};'), ('inicia-excede-colunas', 'Int $VR_A[2][$VR_N]={{1,2},{1,2,3}};')]:
        check(374, key, 'Int $VR_N=2;\n'+body, '', 'case.akdl:3: inicializadores excedem tamanho do array', 2)
    for key, i in [('negativo', '-1'), ('igual-ao-tamanho', '3'), ('minimo', '-0x7FFFFFFFFFFFFFFF-1'), ('maximo', '0x7FFFFFFFFFFFFFFF')]:
        check(374, 'limite-1d-'+key, f'Int $VR_N=3; Int $VR_A[$VR_N];\nPsh >> $VR_A[{i}];', '', 'case.akdl:3: indice de array fora dos limites', 2)
        check(374, 'limite-linha-'+key, f'Int $VR_A[3][4];\n$VR_A[{i}][0]=1;', '', 'case.akdl:3: indice de array fora dos limites', 2)
        check(374, 'limite-coluna-'+key, f'Int $VR_A[4][3];\n$VR_A[0][{i}]++;', '', 'case.akdl:3: indice de array fora dos limites', 2)
    check(374, 'limite-scn', 'Int $VR_A[2][2];\nScn << $VR_A[1][2];', '', 'case.akdl:3: indice de array fora dos limites', 2, stdin='1')

    # Functions share the elements.
    dobra = 'Void Fcc_DOBRA(Int $VR_X[]) :: Int $VR_I; FOR $VR_I=0; $VR_I<Fcc_LEN($VR_X); $VR_I++ :: $VR_X[$VR_I]*=2; ::EFOR ::EFcc\n'
    for key, decl in [('dinamico', 'Int $VR_N=3; Int $VR_A[$VR_N]={1,2,3};'), ('fixo', 'Int $VR_A[3]={1,2,3};')]:
        check(375, key+'-compartilha', decl+' Fcc_DOBRA($VR_A); Psh >> $VR_A[0] >> $VR_A[1] >> $VR_A[2];', '246', helper=dobra)
        check(375, key+'-repassa', decl+' Fcc_G($VR_A); Psh >> $VR_A[2];', '12', helper=dobra+'Void Fcc_G(Int $VR_Y[]) :: Fcc_DOBRA($VR_Y); Fcc_DOBRA($VR_Y); ::EFcc\n')
        check(375, key+'-duas-vezes', decl+' Psh >> Fcc_G($VR_A,$VR_A);', '9', helper='Int Fcc_G(Int $VR_X[], Int $VR_Y[]) :: $VR_X[0]=9; ret $VR_Y[0]; ::EFcc\n')
        check(375, key+'-recursao', decl+' Fcc_R($VR_A,2); Psh >> $VR_A[0] >> $VR_A[1] >> $VR_A[2];', '012', helper='Void Fcc_R(Int $VR_X[], Int $VR_N) :: Int $VR_L[2]; Int $VR_D[$VR_N+1]; $VR_L[0]=5; $VR_D[$VR_N]=5; IF $VR_N>0 :: Fcc_R($VR_X,$VR_N-1); ::EIF $VR_X[$VR_N]=$VR_N; ::EFcc\n')
        check(375, key+'-limite', decl+' Fcc_G($VR_A);', '', 'case.akdl:6: indice de array fora dos limites', 2, helper='Void Fcc_G(Int $VR_X[]) ::\n$VR_X[3]=1; ::EFcc\n')
    check(375, 'duas-dimensoes', 'Double $VR_M[2][3]; Fcc_G($VR_M,2,3); Psh >> $VR_M[0][2] >> " " >> $VR_M[1][0] >> " " >> $VR_M[1][2];', '2 10 12',
          helper='Void Fcc_G(Double $VR_X[][], Int $VR_R, Int $VR_C) :: Int $VR_I; Int $VR_J; FOR $VR_I=0; $VR_I<$VR_R; $VR_I++ :: FOR $VR_J=0; $VR_J<$VR_C; $VR_J++ :: $VR_X[$VR_I][$VR_J]=$VR_I*10+$VR_J; ::EFOR ::EFOR ::EFcc\n')
    check(375, 'entre-outros-argumentos', 'STRUCTPAR; Int $VR_A[2]={7,8}; Double $VR_M[1+1][1]={{0.5},{1.5}}; Psh >> Fcc_G(1,$VR_A,$VR_P,$VR_M,2.5) >> $VR_P.$VR_X;'.replace('STRUCTPAR', 'Par $VR_P; $VR_P.$VR_X=3; $VR_P.$VR_Y=4'), '1 8 3 4 1.5 2.5 03',
          header='STRUCT Par :: Int $VR_X; Int $VR_Y; ::ESTRUCT\n', helper='Int Fcc_G(Int $VR_K, Int $VR_X[], Par $VR_Q, Double $VR_Y[][], Double $VR_Z) :: Psh >> $VR_K >> " " >> $VR_X[1] >> " " >> $VR_Q.$VR_X >> " " >> $VR_Q.$VR_Y >> " " >> $VR_Y[1][0] >> " " >> $VR_Z >> " "; $VR_Q.$VR_X=9; ret 0; ::EFcc\n')
    check(375, 'alias', 'Int $VR_A[2]={4,5}; Num $VR_B[1+1]={6,7}; Psh >> Fcc_G($VR_A) >> Fcc_G($VR_B);', '57', header='DEFINITION Num = Int;\n', helper='Num Fcc_G(Num $VR_X[]) :: ret $VR_X[1]; ::EFcc\n')
    check(375, 'chamada-aninhada', 'Int $VR_A[3]={1,2,3}; Int $VR_B[2+0]={4,5}; Psh >> Fcc_MAIS(Fcc_SOMA($VR_A),Fcc_SOMA($VR_B));', '15', helper=soma+'Int Fcc_MAIS(Int $VR_X, Int $VR_Y) :: ret $VR_X+$VR_Y; ::EFcc\n')
    check(375, 'dois-fixos-de-8192', 'Int $VR_A[8192]; Int $VR_B[8192]; $VR_A[8191]=4; $VR_B[0]=5; Psh >> Fcc_SOMA($VR_A) >> Fcc_SOMA($VR_B);', '45', helper=soma)
    check(375, 'nao-inicializado', 'IF 0 :: Int $VR_A[1+1]; ::EIF\nPsh >> Fcc_G($VR_A);', '', 'case.akdl:7: array nao inicializado', 2, helper='Int Fcc_G(Int $VR_X[]) ::\nret $VR_X[0]; ::EFcc\n')

    # Fcc_LEN returns the total number of elements and needs no library.
    for key, decl, n in [('fixo', 'Int $VR_A[5];', 5), ('dinamico', 'Int $VR_N=6; Float $VR_A[$VR_N];', 6), ('duas-dimensoes', 'Double $VR_A[3][4];', 12), ('duas-dinamicas', 'Int $VR_N=300; Int $VR_A[$VR_N][$VR_N];', 90000)]:
        check(376, key, decl+' Psh >> Fcc_LEN($VR_A)+1;', str(n+1))
        ty, dims = decl.split('$VR_A')[0].split()[-1], '[][]' if decl.count('[') > 1 else '[]'
        check(376, key+'-parametro', decl+' Psh >> Fcc_G($VR_A);', str(n), helper=f'Int Fcc_G({ty} $VR_X{dims}) :: ret Fcc_LEN($VR_X); ::EFcc\n')
    check(376, 'com-aktrix', 'Int $VR_A[5]; Vector $VT_V[7]; Psh >> Fcc_LEN($VR_A) >> Fcc_LEN($VT_V);', '57', header='CALL_LIB AKTRIX;\n')
    check(376, 'funcao-do-programa', 'Psh >> Fcc_LEN(4);', '8', helper='Int Fcc_LEN(Int $VR_X) :: ret $VR_X*2; ::EFcc\n')
    check(376, 'nao-inicializado', 'IF 0 :: Int $VR_A[1+1]; ::EIF\nPsh >> Fcc_LEN($VR_A);', '', 'case.akdl:3: array nao inicializado', 2)

    # Collector and numerical callbacks.
    check(377, 'sobrevive', 'Int $VR_N=300; Int $VR_A[$VR_N]; $VR_A[299]=4; Fcc_LIXO(); Psh >> $VR_A[299];', '4', helper=lixo)
    check(377, 'sobrevive-em-parametro', 'Int $VR_N=3; Int $VR_A[$VR_N][$VR_N]; Fcc_G($VR_A); Psh >> $VR_A[2][2];', '6', helper=lixo+'Void Fcc_G(Int $VR_X[][]) :: $VR_X[2][2]=6; Fcc_LIXO(); ::EFcc\n')
    check(377, 'laco-com-array-grande', 'Int $VR_I; FOR $VR_I=0; $VR_I<20; $VR_I++ :: Double $VR_A[2048][2560]; $VR_A[2047][2559]+=$VR_I; ::EFOR Psh >> $VR_A[2047][2559];', '19')
    check(377, 'funcao-libera', 'Int $VR_I; Int $VR_S; FOR $VR_I=0; $VR_I<20; $VR_I++ :: $VR_S+=Fcc_G(5000000); ::EFOR Psh >> $VR_S;', '20', helper='Int Fcc_G(Int $VR_N) :: Int $VR_X[$VR_N]; $VR_X[$VR_N-1]++; ret $VR_X[$VR_N-1]; ::EFcc\n')
    check(377, 'limite-simultaneo', 'Double $VR_A[5000000];\nDouble $VR_B[5000000]; // AKDLANG_MEMORY=64\n', '', 'case.akdl:3: limite de memoria de arrays excedido', 2)
    check(377, 'limite-separado-de-matrix', 'Double $VR_A[8388608]; Matrix $VT_M[90][90]; $VT_M[89][89]=3; Psh >> $VT_M[89][89];', '3')
    # A lost sample marks the element that holds it, and only what depends on it.
    libs = 'CALL_LIB AKMATH; CALL_LIB AKSOLVER; CALL_LIB AKFLUX;\n'
    for key, body, bad in [
        ('dinamico', 'Double $VR_A[1+1]; $VR_A[1]=LOSS; ret $VR_A[1];', True),
        ('dinamico-outro', 'Double $VR_A[1+1]; $VR_A[1]=LOSS; ret $VR_A[0];', False),
        ('duas-dimensoes', 'Double $VR_A[2][2]; $VR_A[1][0]+=LOSS; ret $VR_A[1][0];', True),
        ('duas-dimensoes-outro', 'Double $VR_A[2][2]; $VR_A[1][0]=LOSS; ret $VR_A[0][1];', False),
        ('inicializador', 'Double $VR_A[1][2]={{0,LOSS}}; ret $VR_A[0][1];', True),
        ('sobrescrito', 'Double $VR_A[1+1]; $VR_A[1]=LOSS; $VR_A[1]=0; ret $VR_A[1];', False),
        ('indice', 'Int $VR_I=LOSS; Double $VR_A[1+1]; ret $VR_A[$VR_I];', True),
        ('tamanho', 'Int $VR_N=1+LOSS; Double $VR_A[$VR_N]; ret $VR_A[0];', True),
        ('parametro-dinamico', 'Double $VR_A[1+1]; Fcc_P($VR_A,LOSS); ret $VR_A[1];', True),
        ('parametro-dinamico-outro', 'Double $VR_A[1+1]; Fcc_P($VR_A,LOSS); ret $VR_A[0];', False),
        ('parametro-fixo', 'Double $VR_A[2]; Fcc_P($VR_A,LOSS); ret $VR_A[1];', True),
        ('parametro-fixo-outro', 'Double $VR_A[2]; Fcc_P($VR_A,LOSS); ret $VR_A[0];', False),
        ('parametro-lido', 'Double $VR_A[2]; $VR_A[1]=LOSS; ret Fcc_L($VR_A);', True),
        ('laco-limpa', 'Int $VR_I; Double $VR_S; FOR $VR_I=0; $VR_I<2; $VR_I++ :: Double $VR_A[1+1]; $VR_S=$VR_A[1]; $VR_A[1]=LOSS; ::EFOR ret $VR_S;', False)]:
        check(377, 'marca-'+key, 'Psh >> Fcc_NEWTON("Fcc_F",0,1e-8,10);', '' if bad else '0', 'underflow' if bad else None, 2 if bad else 0, header=libs,
              helper='Double Fcc_IN(Double $VR_T) :: ret 1e300*Fcc_EXP($VR_T-800.0)+1e-120; ::EFcc\n'
                     'Void Fcc_P(Double $VR_X[], Double $VR_Y) :: $VR_X[1]=$VR_Y; ::EFcc\nDouble Fcc_L(Double $VR_X[]) :: ret $VR_X[1]; ::EFcc\n'
                     'Double Fcc_F(Double $VR_X) :: '+body.replace('LOSS', 'Fcc_DERIV("Fcc_IN",0,0.25)')+' ::EFcc')
    check(377, 'callback-com-arrays', 'Psh >> (Fcc_ABS(Fcc_SIMPSON("Fcc_F",0,1,1000)-Fcc_NEWTON("Fcc_H",1,1e-12,50)+1)<1e-9);', '1', header=libs,
          helper='Double Fcc_F(Double $VR_X) :: Double $VR_A[1+1]={$VR_X,1}; Double $VR_B[1][1]={{1}}; ret $VR_A[1]*$VR_B[0][0]; ::EFcc\nDouble Fcc_H(Double $VR_X) :: Double $VR_A[1][2]={{$VR_X,2}}; ret $VR_A[0][0]-$VR_A[0][1]; ::EFcc\n')

    # Rejected by the compiler.
    size, rank = 'tamanho de array deve ser Int', 'array aceita no maximo duas dimensoes'
    for key, body, message in [
        ('tamanho-double', 'Int $VR_A[2.0];', size), ('tamanho-str', 'Int $VR_A["2"];', size), ('tamanho-bool', 'Int $VR_A[2][TRUE];', size),
        ('tamanho-ausente', 'Int $VR_A[];', 'tamanho de array obrigatorio na declaracao'),
        ('tamanho-zero-hexadecimal', 'Int $VR_A[0x0];', 'tamanho de array deve ser maior que zero'), ('tamanho-zero-colunas', 'Int $VR_A[2][0];', 'tamanho de array deve ser maior que zero'),
        ('tamanho-usa-o-proprio', 'Int $VR_A[$VR_A[0]];', 'variavel nao declarada'),
        ('tres-dimensoes', 'Int $VR_A[2][2][2];', rank), ('repetida', 'Int $VR_A[1+1]; Int $VR_A[2][2];', 'variavel duplicada'),
        ('str', 'Str $VR_A[1+1];', 'array deve ter tipo numerico'), ('str-2d', 'Str $VR_A[2][2];', 'array deve ter tipo numerico'), ('bool', 'Bool $VR_A[2][2];', 'array deve ter tipo numerico'),
        ('indice-double', 'Int $VR_A[2][2]; $VR_A[0][1.5]=1;', 'indice deve ser Int'), ('falta-coluna', 'Int $VR_A[2][2]; $VR_A[0]=1;', "esperado '['"),
        ('indice-a-mais', 'Int $VR_A[1+1]; $VR_A[0][0]=1;', 'indice a mais para array Int[]'), ('indice-a-mais-fixo', 'Int $VR_A[2]; $VR_A[0][0]=1;', 'indice a mais para array Int[]'),
        ('indice-a-mais-2d', 'Int $VR_A[2][2]; Psh >> $VR_A[0][0][0];', 'indice a mais para array Int[][]'),
        ('sem-indice', 'Int $VR_A[1+1]; Psh >> $VR_A;', "esperado '['"), ('atribuir-inteiro', 'Int $VR_A[1+1]; Int $VR_B[1+1]; $VR_A=$VR_B;', "esperado '['"),
        ('inicia-excede', 'Int $VR_A[8193]={'+'1,'*8193+'1};', 'inicializadores excedem tamanho do array'),
        ('inicia-linhas', 'Int $VR_A[1][2]={{1},{2}};', 'inicializadores excedem linhas'), ('inicia-colunas', 'Int $VR_A[1][2]={{1,2,3}};', 'inicializadores excedem colunas'),
        ('inicia-sem-linhas', 'Int $VR_A[1][2]={1,2};', "esperado '{'"), ('inicia-tipo', 'Int $VR_A[1+1]={"a"};', 'tipos incompativeis'),
        ('campo', 'Int $VR_A[1+1]; Psh >> $VR_A.$VR_X;', 'acesso a campo requer STRUCT, recebido array'), ('const', 'CONST Int $VR_A[2][2]={{1}};', "esperado '='"),
        ('matrix-dinamica', 'Int $VR_N=2; Matrix $VT_M[$VR_N][2];', 'dimensao deve ser inteiro constante'),
        ('len-elemento', 'Int $VR_A[2]; Psh >> Fcc_LEN($VR_A[0]);', 'funcao inexistente: Fcc_LEN'), ('len-escalar', 'Int $VR_A; Psh >> Fcc_LEN($VR_A);', 'funcao inexistente: Fcc_LEN')]:
        check(378, key, body, error=message, rc=1)
    for key, body, parameter, message in [
        ('argumento-escalar', 'Fcc_F(1);', 'Int $VR_X[]', 'parametro requer array Int[], sem indice'),
        ('argumento-elemento', 'Int $VR_A[2]; Fcc_F($VR_A[0]);', 'Int $VR_X[]', 'parametro requer array Int[], sem indice'),
        ('argumento-linha', 'Int $VR_A[2][2]; Fcc_F($VR_A[0]);', 'Int $VR_X[]', 'parametro requer array Int[], sem indice'),
        ('argumento-nao-declarado', 'Fcc_F($VR_A);', 'Int $VR_X[]', 'variavel nao declarada'),
        ('argumento-outro-tipo', 'Int $VR_A[2]; Fcc_F($VR_A);', 'Double $VR_X[]', 'esperado Double[], recebido Int[]'),
        ('argumento-outra-dimensao', 'Int $VR_A[2]; Fcc_F($VR_A);', 'Int $VR_X[][]', 'esperado Int[][], recebido Int[]'),
        ('argumento-2d-para-1d', 'Float $VR_A[2][2]; Fcc_F($VR_A);', 'Float $VR_X[]', 'esperado Float[], recebido Float[][]'),
        ('array-para-escalar', 'Int $VR_A[2]; Fcc_F($VR_A);', 'Int $VR_X', "esperado '['"),
        ('parametro-com-tamanho', '', 'Int $VR_X[2]', 'parametro array usa [] sem tamanho'), ('parametro-3d', '', 'Int $VR_X[][][]', rank),
        ('parametro-str', '', 'Str $VR_X[]', 'array deve ter tipo numerico'), ('parametro-vector', '', 'Vector $VT_X[]', 'array deve ter tipo numerico')]:
        check(378, key, body, error=message, rc=1, helper=f'Void Fcc_F({parameter}) :: ::EFcc\n')
    check(378, 'retorno-do-tipo', '', error='identificador esperado: Fcc_', rc=1, helper='Int[] Fcc_F() :: ::EFcc\n')
    check(378, 'retorno-do-valor', '', error="esperado '['", rc=1, helper='Int Fcc_F() :: Int $VR_A[1+1]; ret $VR_A; ::EFcc\n')
    check(378, 'callback', 'Psh >> Fcc_NEWTON("Fcc_F",0,1e-8,10);', error='requer nome literal de funcao Double(Double)', rc=1, header='CALL_LIB AKSOLVER;\n', helper='Double Fcc_F(Double $VR_X[]) :: ret $VR_X[0]; ::EFcc\n')
    check(378, 'campo-de-struct', '', error='campo de STRUCT nao aceita array', rc=1, header='STRUCT S :: Int $VR_A[2][2]; ::ESTRUCT\n')
