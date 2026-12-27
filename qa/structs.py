"""STRUCT with value semantics. Expected values are derived from the
approved rules, not from the compiler output."""


def register(case):
    def check(group, name, body, expected='', error=None, rc=0, header='', helper='', stdin='', files=None):
        source = header + 'Int Fcc_MAIN() ::\n' + body + '\nret 0;\n::EFcc\n' + helper
        case(f'STRUCT{group}', name, source=source, expected=None if rc == 1 else expected,
             compile_error=rc == 1, rc=rc, err=error, stdin=stdin, files=files)

    cor = 'ENUM Cor :: VERMELHO, VERDE, AZUL ::EENUM\n'
    aluno = 'STRUCT Aluno ::\n    Str $VR_NOME;\n    Int $VR_IDADE;\n::ESTRUCT\n'
    casa = aluno + 'STRUCT Casa :: Int $VR_N; Aluno $VR_DONO; Str $VR_RUA; ::ESTRUCT\n'
    par = 'STRUCT Par :: Double $VR_X; Double $VR_Y; ::ESTRUCT\n'

    # Fields, defaults and copy by value.
    ana = 'Aluno $VR_A; $VR_A.$VR_NOME="Ana"; $VR_A.$VR_IDADE=20; '
    show = 'Psh >> $VR_A.$VR_NOME >> $VR_A.$VR_IDADE >> $VR_B.$VR_NOME >> $VR_B.$VR_IDADE;'
    for key, body, out in [
        ('exemplo-aprovado', ana+'Aluno $VR_B = $VR_A; $VR_B.$VR_IDADE = 30; Psh >> $VR_A.$VR_IDADE;', '20'),
        ('copia-na-declaracao', ana+'Aluno $VR_B=$VR_A; $VR_B.$VR_NOME="Bia"; $VR_B.$VR_IDADE=30; '+show, 'Ana20Bia30'),
        ('copia-na-atribuicao', ana+'Aluno $VR_B; $VR_B=$VR_A; $VR_A.$VR_NOME="Bia"; $VR_A.$VR_IDADE=30; '+show, 'Bia30Ana20'),
        ('autoatribuicao', ana+'$VR_A=$VR_A; Psh >> $VR_A.$VR_NOME >> $VR_A.$VR_IDADE;', 'Ana20'),
        ('parenteses', ana+'Aluno $VR_B=($VR_A); '+show, 'Ana20Ana20'),
        ('troca', ana+'Aluno $VR_B; $VR_B.$VR_NOME="Bia"; Aluno $VR_T=$VR_A; $VR_A=$VR_B; $VR_B=$VR_T; '+show, 'Bia0Ana20'),
        ('vizinhos-preservados', 'Int $VR_P=7; Aluno $VR_A; Int $VR_Q=8; Aluno $VR_B; $VR_B.$VR_IDADE=5; $VR_A=$VR_B; Psh >> $VR_P >> $VR_A.$VR_IDADE >> $VR_Q;', '758'),
        ('redeclarada-no-laco', 'Int $VR_I; FOR $VR_I=0; $VR_I<3; $VR_I++ :: Aluno $VR_A; $VR_A.$VR_IDADE+=$VR_I; $VR_A.$VR_NOME=$VR_A.$VR_NOME+"x"; Psh >> $VR_A.$VR_IDADE >> $VR_A.$VR_NOME; ::EFOR', '0x1x2x'),
        ('nome-de-variavel-igual', 'Int $VR_IDADE=1; Aluno $VR_NOME; $VR_NOME.$VR_IDADE=2; $VR_NOME.$VR_NOME="n"; Psh >> $VR_IDADE >> $VR_NOME.$VR_IDADE >> $VR_NOME.$VR_NOME;', '12n'),
        ('espacos', ana+'Psh >> $VR_A . /* c */ $VR_IDADE;', '20')]:
        check(347, key, body, out, header=aluno)
    tudo = cor + 'STRUCT Tudo :: Int $VR_I; Float $VR_F; Double $VR_D; Bool $VR_B; Byte $VR_Y; Char $VR_C; Str $VR_S; Cor $VR_E; ::ESTRUCT\n'
    print_all = 'Psh >> $VR_T.$VR_I >> "|" >> $VR_T.$VR_F >> "|" >> $VR_T.$VR_D >> "|" >> $VR_T.$VR_B >> "|" >> $VR_T.$VR_Y >> "|" >> $VR_T.$VR_S >> "|" >> Str($VR_T.$VR_E) >> "|" >> Int($VR_T.$VR_C);'
    check(347, 'valores-padrao', 'Tudo $VR_T; '+print_all, '0|0|0|0|0||VERMELHO|0', header=tudo)
    check(347, 'todos-os-tipos', 'Tudo $VR_U; $VR_U.$VR_I=-5; $VR_U.$VR_F=0.5; $VR_U.$VR_D=-0.25; $VR_U.$VR_B=TRUE; $VR_U.$VR_Y=Byte(255); '
          "$VR_U.$VR_C='😀'; $VR_U.$VR_S=\"ação\"; $VR_U.$VR_E=AZUL; Tudo $VR_T=$VR_U; "+print_all, '-5|0.5|-0.25|1|255|ação|AZUL|128512', header=tudo)
    # 0.1 rounded to binary32 is above the Double 0.1.
    check(347, 'conversao-no-campo', 'Tudo $VR_T; $VR_T.$VR_F=0.1; $VR_T.$VR_D=3; $VR_T.$VR_I=2.9; Psh >> ($VR_T.$VR_F>0.1) >> $VR_T.$VR_D >> $VR_T.$VR_I;', '132', header=tudo)

    # Nested STRUCT, alias and size limit.
    for key, body, out in [
        ('aninhada', 'Casa $VR_C; $VR_C.$VR_N=1; $VR_C.$VR_DONO.$VR_NOME="Ana"; $VR_C.$VR_DONO.$VR_IDADE=20; $VR_C.$VR_RUA="r"; Psh >> $VR_C.$VR_N >> $VR_C.$VR_DONO.$VR_NOME >> $VR_C.$VR_DONO.$VR_IDADE >> $VR_C.$VR_RUA;', '1Ana20r'),
        ('aninhada-copia-externa', 'Casa $VR_C; $VR_C.$VR_DONO.$VR_IDADE=1; Casa $VR_D=$VR_C; $VR_D.$VR_DONO.$VR_IDADE=2; Psh >> $VR_C.$VR_DONO.$VR_IDADE >> $VR_D.$VR_DONO.$VR_IDADE;', '12'),
        ('aninhada-atribui-interna', ana+'Casa $VR_C; $VR_C.$VR_N=3; $VR_C.$VR_RUA="r"; $VR_C.$VR_DONO=$VR_A; $VR_A.$VR_IDADE=9; Psh >> $VR_C.$VR_N >> $VR_C.$VR_DONO.$VR_NOME >> $VR_C.$VR_DONO.$VR_IDADE >> $VR_C.$VR_RUA;', '3Ana20r'),
        ('aninhada-le-interna', 'Casa $VR_C; $VR_C.$VR_DONO.$VR_IDADE=4; Aluno $VR_A=$VR_C.$VR_DONO; $VR_A.$VR_IDADE++; Psh >> $VR_A.$VR_IDADE >> $VR_C.$VR_DONO.$VR_IDADE;', '54'),
        ('alias', ana+'Pessoa $VR_P=$VR_A; $VR_P.$VR_IDADE++; $VR_A=$VR_P; Psh >> $VR_A.$VR_IDADE;', '21')]:
        check(348, key, body, out, header=casa+'DEFINITION Pessoa = Aluno;\n')
    check(348, 'ordem-das-declaracoes', 'B $VR_B; $VR_B.$VR_A.$VR_C=AZUL; $VR_B.$VR_N=2; Psh >> Str($VR_B.$VR_A.$VR_C) >> $VR_B.$VR_N;', 'AZUL2',
          header='DEFINITION N = Int;\n'+cor+'DEFINITION Cor2 = Cor;\nSTRUCT A :: Cor2 $VR_C; ::ESTRUCT\n'+'STRUCT B :: A $VR_A; N $VR_N; ::ESTRUCT\n')
    fields = ' '.join(f'Int $VR_F{i};' for i in range(8192))
    check(348, 'limite-8192', 'G $VR_G; $VR_G.$VR_F8191=5; $VR_G.$VR_F0=4; G $VR_H=$VR_G; Psh >> $VR_H.$VR_F0 >> $VR_H.$VR_F1 >> $VR_H.$VR_F8191;', '405', header=f'STRUCT G :: {fields} ::ESTRUCT\n')
    check(348, 'acima-de-8192', '', error='limite de 8192 campos por STRUCT excedido', rc=1, header=f'STRUCT G :: {fields} Int $VR_Z; ::ESTRUCT\n')
    # Doubling 40 times would overflow the word count without the limit.
    double = 'STRUCT S0 :: Int $VR_A; ::ESTRUCT\n'+''.join(f'STRUCT S{i} :: S{i-1} $VR_A; S{i-1} $VR_B; ::ESTRUCT\n' for i in range(1, 41))
    check(348, 'dobro-sucessivo', '', error='limite de 8192 campos por STRUCT excedido', rc=1, header=double)
    check(348, 'memoria-local', 'G $VR_A; G $VR_B; Int $VR_I;', error='limite de memoria local excedido', rc=1, header=f'STRUCT G :: {fields} ::ESTRUCT\n')

    # Parameters and results are copies, in any argument position.
    helper = ('Aluno Fcc_NOVO(Str $VR_N, Int $VR_I) :: Aluno $VR_A; $VR_A.$VR_NOME=$VR_N; $VR_A.$VR_IDADE=$VR_I; ret $VR_A; ::EFcc\n'
              'Aluno Fcc_MAIS(Int $VR_K, Aluno $VR_A, Int $VR_J) :: $VR_A.$VR_IDADE=$VR_A.$VR_IDADE*100+$VR_K*10+$VR_J; ret $VR_A; ::EFcc\n'
              'VOID Fcc_MUDA(Aluno $VR_A) :: $VR_A.$VR_IDADE=99; $VR_A.$VR_NOME="z"; ::EFcc\n'
              'Int Fcc_DIF(Aluno $VR_A, Aluno $VR_B) :: ret $VR_A.$VR_IDADE-$VR_B.$VR_IDADE; ::EFcc\n'
              'Aluno Fcc_REC(Aluno $VR_A, Int $VR_N) :: IF $VR_N==0 :: ret $VR_A; ::EIF $VR_A.$VR_IDADE+=$VR_N; $VR_A.$VR_NOME=$VR_A.$VR_NOME+Str($VR_N); ret Fcc_REC($VR_A,$VR_N-1); ::EFcc\n'
              'Aluno Fcc_DONO(Casa $VR_C) :: ret $VR_C.$VR_DONO; ::EFcc\n'
              'Casa Fcc_CASA(Int $VR_N, Aluno $VR_A) :: Casa $VR_C; $VR_C.$VR_N=$VR_N; $VR_C.$VR_DONO=$VR_A; $VR_C.$VR_RUA="r"; ret $VR_C; ::EFcc\n'
              'Aluno Fcc_ESCOLHE(Bool $VR_B, Aluno $VR_X, Aluno $VR_Y) :: IF $VR_B :: ret $VR_X; ::EIF ret $VR_Y; ::EFcc\n')
    for key, body, out in [
        ('parametro-por-copia', ana+'Fcc_MUDA($VR_A); Psh >> $VR_A.$VR_NOME >> $VR_A.$VR_IDADE;', 'Ana20'),
        ('retorno', 'Aluno $VR_A=Fcc_NOVO("Bia",7); Psh >> $VR_A.$VR_NOME >> $VR_A.$VR_IDADE;', 'Bia7'),
        ('retorno-descartado', ana+'Fcc_NOVO("Bia",7); Psh >> $VR_A.$VR_NOME >> $VR_A.$VR_IDADE;', 'Ana20'),
        ('parametro-entre-outros', ana+'Aluno $VR_B=Fcc_MAIS(1,$VR_A,2); Psh >> $VR_B.$VR_NOME >> $VR_B.$VR_IDADE >> $VR_A.$VR_IDADE;', 'Ana201220'),
        ('dois-parametros', 'Psh >> Fcc_DIF(Fcc_NOVO("a",9),Fcc_NOVO("b",4)) >> Fcc_DIF(Fcc_NOVO("a",4),Fcc_NOVO("b",9));', '5-5'),
        ('chamadas-aninhadas', 'Aluno $VR_A=Fcc_MAIS(3,Fcc_MAIS(1,Fcc_NOVO("a",0),2),4); Psh >> $VR_A.$VR_IDADE;', '1234'),
        ('sobre-si', ana+'$VR_A=Fcc_MAIS(0,$VR_A,1); $VR_A=Fcc_MAIS(0,$VR_A,2); Psh >> $VR_A.$VR_IDADE;', '200102'),
        ('recursiva', ana+'Aluno $VR_B=Fcc_REC($VR_A,4); Psh >> $VR_B.$VR_NOME >> $VR_B.$VR_IDADE >> $VR_A.$VR_NOME;', 'Ana432130Ana'),
        ('aninhada', 'Casa $VR_C=Fcc_CASA(5,Fcc_NOVO("a",6)); Aluno $VR_A=Fcc_DONO($VR_C); Psh >> $VR_C.$VR_N >> $VR_A.$VR_NOME >> $VR_A.$VR_IDADE >> $VR_C.$VR_RUA;', '5a6r'),
        ('retorno-em-campo', 'Casa $VR_C=Fcc_CASA(5,Fcc_NOVO("a",6)); $VR_C.$VR_DONO=Fcc_NOVO("b",7); Psh >> $VR_C.$VR_N >> $VR_C.$VR_DONO.$VR_NOME >> $VR_C.$VR_DONO.$VR_IDADE >> $VR_C.$VR_RUA;', '5b7r'),
        ('campo-como-argumento', 'Casa $VR_C=Fcc_CASA(1,Fcc_NOVO("a",6)); Psh >> Fcc_DIF($VR_C.$VR_DONO,Fcc_NOVO("b",$VR_C.$VR_N));', '5'),
        ('caminhos-de-retorno', 'Aluno $VR_A=Fcc_ESCOLHE(TRUE,Fcc_NOVO("a",1),Fcc_NOVO("b",2)); Aluno $VR_B=Fcc_ESCOLHE(FALSE,Fcc_NOVO("a",1),Fcc_NOVO("b",2)); '+show, 'a1b2'),
        ('em-laco', 'Aluno $VR_A; Int $VR_I; FOR $VR_I=0; $VR_I<1000; $VR_I++ :: $VR_A=Fcc_NOVO("n"+Str($VR_I),$VR_A.$VR_IDADE+$VR_I); ::EFOR Psh >> $VR_A.$VR_NOME >> "|" >> $VR_A.$VR_IDADE;', 'n999|499500')]:
        check(349, key, body, out, header=casa, helper=helper)
    # Each result area belongs to one frame. Text reachable only from a field survives collection.
    check(349, 'coletor', 'Aluno $VR_A; Int $VR_I; FOR $VR_I=0; $VR_I<300; $VR_I++ :: $VR_A.$VR_NOME="v"+Str($VR_I); Aluno $VR_B=$VR_A; Str $VR_L="lixo"+Str($VR_I); $VR_A=Fcc_REC($VR_B,2); ::EFOR Psh >> $VR_A.$VR_NOME;', 'v29921', header=casa, helper=helper)
    check(349, 'grande', 'G $VR_G; $VR_G.$VR_F0=1; $VR_G.$VR_F2999=2; G $VR_H=Fcc_G(3,$VR_G); Psh >> $VR_H.$VR_F0 >> $VR_H.$VR_F1500 >> $VR_H.$VR_F2999 >> $VR_G.$VR_F1500;', '1320',
          header='STRUCT G :: '+' '.join(f'Int $VR_F{i};' for i in range(3000))+' ::ESTRUCT\n', helper='G Fcc_G(Int $VR_N, G $VR_G) :: $VR_G.$VR_F1500=$VR_N; ret $VR_G; ::EFcc')

    # A field accepts what a variable of its type accepts.
    header = cor + 'STRUCT T :: Int $VR_I; Double $VR_D; Char $VR_C; Str $VR_S; Cor $VR_E; Float $VR_F; ::ESTRUCT\nSTRUCT U :: T $VR_T; Int $VR_N; ::ESTRUCT\n'
    for key, body, out, stdin in [
        ('compostas', 'U $VR_U; $VR_U.$VR_T.$VR_I=7; $VR_U.$VR_T.$VR_I+=5; $VR_U.$VR_T.$VR_I-=2; $VR_U.$VR_T.$VR_I*=3; $VR_U.$VR_T.$VR_I/=4; $VR_U.$VR_T.$VR_I%=4; $VR_U.$VR_T.$VR_I^=3; Psh >> $VR_U.$VR_T.$VR_I >> $VR_U.$VR_N;', '270', ''),
        ('incremento', 'U $VR_U; $VR_U.$VR_N++; $VR_U.$VR_N++; $VR_U.$VR_T.$VR_D--; Psh >> $VR_U.$VR_N >> $VR_U.$VR_T.$VR_D;', '2-1', ''),
        ('scn', 'T $VR_T; Scn << $VR_T.$VR_C << $VR_T.$VR_I << $VR_T.$VR_D; Psh >> $VR_T.$VR_I >> "|" >> $VR_T.$VR_D >> "|" >> $VR_T.$VR_C;', '4|0.5|é', 'é4 0.5\n'),
        ('comparacao', 'T $VR_A; T $VR_B; $VR_A.$VR_S="x"; $VR_B.$VR_S="x"; $VR_A.$VR_E=VERDE; Psh >> ($VR_A.$VR_S==$VR_B.$VR_S) >> ($VR_A.$VR_I!=$VR_B.$VR_I) >> ($VR_A.$VR_E==$VR_B.$VR_E) >> ($VR_A.$VR_E==VERDE);', '1001', ''),
        ('for-e-indice', 'T $VR_T; Int $VR_A[3]={4,5,6}; FOR $VR_T.$VR_I=0; $VR_T.$VR_I<3; $VR_T.$VR_I++ :: Psh >> $VR_A[$VR_T.$VR_I]; ::EFOR', '456', ''),
        ('switch', 'T $VR_T; $VR_T.$VR_E=AZUL; SWITCH $VR_T.$VR_E :: CASE VERDE :: Psh >> 1; ::ECASE CASE AZUL :: Psh >> 2; ::ECASE ::ESWITCH', '2', ''),
        ('condicao-e-expressao', 'T $VR_T; $VR_T.$VR_I=3; IF $VR_T.$VR_I :: Psh >> -$VR_T.$VR_I^2+$VR_T.$VR_I*2; ::EIF', '-3', '')]:
        check(350, key, body, out, header=header, stdin=stdin)
    check(350, 'readline', 'T $VR_T; File $VR_F=Fcc_OPEN("a","r"); Psh >> Fcc_READLINE($VR_F,$VR_T.$VR_S) >> $VR_T.$VR_S >> $VR_T.$VR_I; Fcc_CLOSE($VR_F);', '1linha0', header='CALL_LIB AKFILE;\n'+header, files={'a': b'linha\n'})
    check(350, 'overflow', 'T $VR_T;\n$VR_T.$VR_I=9223372036854775807;\n$VR_T.$VR_I++;', error='case.akdl:7: overflow Int', rc=2, header=header)

    # Newton compiles its callback a second time, with one provenance mark per
    # word. A lost sample of Fcc_DERIV must reach the solver through every copy,
    # and only through the field that has it.
    libs = 'CALL_LIB AKMATH; CALL_LIB AKSOLVER; CALL_LIB AKFLUX;\n'
    mark = 'Par $VR_P; $VR_P.$VR_X=Fcc_DERIV("Fcc_IN",0,0.25); '
    functions = ('Par Fcc_ECO(Par $VR_P) :: ret $VR_P; ::EFcc\nPar Fcc_GIRA(Double $VR_K, Par $VR_P) :: Par $VR_Q; $VR_Q.$VR_X=$VR_P.$VR_Y; $VR_Q.$VR_Y=$VR_P.$VR_X+$VR_K; ret $VR_Q; ::EFcc\n'
                 'Double Fcc_IN(Double $VR_T) :: ret 1e300*Fcc_EXP($VR_T-800.0)+1e-120; ::EFcc\n')
    for key, body, bad in [
        ('campo', mark+'ret $VR_X+$VR_P.$VR_X;', True), ('outro-campo', mark+'ret $VR_X+$VR_P.$VR_Y;', False),
        ('copia', mark+'Par $VR_Q=$VR_P; ret $VR_X+$VR_Q.$VR_X;', True), ('copia-outro-campo', mark+'Par $VR_Q=$VR_P; ret $VR_X+$VR_Q.$VR_Y;', False),
        ('funcao', mark+'Par $VR_Q=Fcc_ECO(Fcc_ECO($VR_P)); ret $VR_X+$VR_Q.$VR_X;', True), ('funcao-outro-campo', mark+'Par $VR_Q=Fcc_ECO(Fcc_ECO($VR_P)); ret $VR_X+$VR_Q.$VR_Y;', False),
        ('troca-de-campo', mark+'Par $VR_Q=Fcc_GIRA(0,$VR_P); ret $VR_X+$VR_Q.$VR_Y;', True), ('troca-campo-limpo', mark+'Par $VR_Q=Fcc_GIRA(0,$VR_P); ret $VR_X+$VR_Q.$VR_X;', False),
        ('sobrescrita', mark+'Par $VR_Q; $VR_P=$VR_Q; ret $VR_X+$VR_P.$VR_X;', False),
        ('redeclarada', 'Int $VR_I; Double $VR_S=0; FOR $VR_I=0; $VR_I<2; $VR_I++ :: Par $VR_P; $VR_S+=$VR_P.$VR_X; $VR_P.$VR_X=Fcc_DERIV("Fcc_IN",0,0.25); ::EFOR ret $VR_X+$VR_S;', False)]:
        check(351, 'underflow-'+key, 'Psh >> Fcc_NEWTON("Fcc_F",0,1e-8,10);', '' if bad else '0', 'underflow' if bad else None, 2 if bad else 0,
              libs+par, 'Double Fcc_F(Double $VR_X) :: '+body+' ::EFcc\n'+functions)
    check(351, 'newton', 'Psh >> Fcc_FLOOR(Fcc_NEWTON("Fcc_F",3,1e-10,50)+0.5);', '2', header=libs+par,
          helper='Double Fcc_F(Double $VR_X) :: Par $VR_P; $VR_P.$VR_Y=4; $VR_P=Fcc_GIRA($VR_X*$VR_X,$VR_P); ret $VR_P.$VR_Y-$VR_P.$VR_X; ::EFcc\n'+functions)

    # Compile-time rejection: declaration and names.
    for key, header, message in [
        ('vazia', 'STRUCT X :: ::ESTRUCT', 'STRUCT exige ao menos um campo'),
        ('campo-repetido', 'STRUCT X :: Int $VR_A; Str $VR_A; ::ESTRUCT', 'campo de STRUCT repetido: $VR_A'),
        ('valor-inicial', 'STRUCT X :: Int $VR_A = 1; ::ESTRUCT', 'campo de STRUCT nao aceita valor inicial'),
        ('array', 'STRUCT X :: Int $VR_A[2]; ::ESTRUCT', 'campo de STRUCT nao aceita array'),
        *[('campo-'+ty, f'STRUCT X :: {ty} $VR_A; ::ESTRUCT', 'recebido '+ty) for ty in ['File', 'Complex', 'BigInt', 'BigRat', 'Matrix', 'Vector']],
        ('campo-alias-file', 'DEFINITION Arq = File; STRUCT X :: Arq $VR_A; ::ESTRUCT', 'recebido Arq (File)'),
        ('campo-void', 'STRUCT X :: VOID $VR_A; ::ESTRUCT', 'VOID apenas como retorno de funcao'),
        ('proprio-tipo', 'STRUCT X :: X $VR_A; ::ESTRUCT', 'campo de STRUCT requer tipo ja declarado: X'),
        ('tipo-posterior', 'STRUCT X :: Y $VR_A; ::ESTRUCT STRUCT Y :: Int $VR_A; ::ESTRUCT', 'tipo esperado'),
        ('prefixo', 'STRUCT X :: Int A; ::ESTRUCT', 'identificador esperado: $VR_'),
        ('sem-ponto', 'STRUCT X :: Int $VR_A ::ESTRUCT', "esperado ';'"),
        ('sem-estruct', 'STRUCT X :: Int $VR_A; ::EENUM', "esperado 'ESTRUCT'"),
        ('duplicada', 'STRUCT X :: Int $VR_A; ::ESTRUCT STRUCT X :: Int $VR_A; ::ESTRUCT', 'STRUCT duplicada: X'),
        ('nome-de-enum', 'ENUM X :: A ::EENUM STRUCT X :: Int $VR_A; ::ESTRUCT', 'nome de STRUCT invalido ou reservado: X'),
        ('nome-de-valor', 'ENUM X :: A ::EENUM STRUCT A :: Int $VR_A; ::ESTRUCT', 'nome de STRUCT invalido ou reservado: A'),
        ('nome-de-alias', 'DEFINITION X = Int; STRUCT X :: Int $VR_A; ::ESTRUCT', 'nome de STRUCT invalido ou reservado: X'),
        ('alias-igual', 'STRUCT X :: Int $VR_A; ::ESTRUCT DEFINITION X = Int;', 'nome de DEFINITION invalido ou reservado: X'),
        ('minuscula', 'STRUCT x :: Int $VR_A; ::ESTRUCT', 'nome de STRUCT invalido ou reservado: x'),
        ('biblioteca-depois', 'STRUCT X :: Int $VR_A; ::ESTRUCT CALL_LIB AKMATH;', 'CALL_LIB antes de DEFINITION e ENUM ou STRUCT'),
        ('depois-de-funcao', 'Int Fcc_F() :: ret 0; ::EFcc STRUCT X :: Int $VR_A; ::ESTRUCT', 'STRUCT antes das funcoes'),
        *[('reservada-'+word, f'DEFINITION {word} = Int;', 'nome de DEFINITION invalido ou reservado: '+word) for word in ['STRUCT', 'ESTRUCT', 'LIVE']]]:
        check(352, key, '', error=message, rc=1, header=header+'\n')

    # Compile-time rejection: use.
    two = aluno + 'STRUCT Outro :: Str $VR_NOME; Int $VR_IDADE; ::ESTRUCT\nDEFINITION Pessoa = Aluno;\n'
    base = 'Aluno $VR_A; '
    operator = 'operador incompativel com tipos'
    for key, body, message in [
        ('campo-inexistente', base+'$VR_A.$VR_X=1;', 'campo inexistente em Aluno: $VR_X'),
        ('campo-em-int', 'Int $VR_I; $VR_I.$VR_X=1;', 'acesso a campo requer STRUCT, recebido Int'),
        ('campo-de-campo', base+'Psh >> $VR_A.$VR_IDADE.$VR_X;', 'acesso a campo requer STRUCT, recebido Int'),
        ('campo-em-array', 'Int $VR_I[2]; Psh >> $VR_I.$VR_X;', 'acesso a campo requer STRUCT, recebido array'),
        ('campo-sem-nome', base+'Psh >> $VR_A.;', 'identificador esperado: $VR_'),
        ('campo-sem-prefixo', base+'Psh >> $VR_A.NOME;', 'identificador esperado: $VR_'),
        ('campo-na-declaracao', 'Aluno $VR_A.$VR_IDADE=1;', "esperado ';'"),
        ('campo-do-retorno', 'Psh >> Fcc_N().$VR_IDADE;', 'acesso a campo do retorno requer variavel STRUCT'),
        ('campo-de-parenteses', base+'Psh >> ($VR_A).$VR_IDADE;', 'acesso a campo requer variavel STRUCT'),
        ('outra-struct', base+'Outro $VR_O=$VR_A;', 'tipos incompativeis: esperado Outro, recebido Aluno'),
        ('de-int', base+'$VR_A=1;', 'tipos incompativeis: esperado Aluno, recebido Int'),
        ('para-int', base+'Int $VR_I=$VR_A;', 'tipos incompativeis: esperado Int, recebido Aluno'),
        ('para-campo', base+'$VR_A.$VR_IDADE="x";', 'tipos incompativeis: esperado Int, recebido Str'),
        ('argumento', 'Outro $VR_O; Fcc_ECO($VR_O);', 'tipos incompativeis: esperado Aluno, recebido Outro'),
        ('alias-no-erro', 'Pessoa $VR_P=1;', 'esperado Pessoa (Aluno), recebido Int'),
        ('null', base+'$VR_A=NULL;', 'tipos incompativeis: esperado Aluno, recebido NULL'),
        ('igual', base+'Psh >> ($VR_A==$VR_A);', operator), ('diferente', base+'Psh >> ($VR_A!=$VR_A);', operator),
        ('soma', base+'Psh >> $VR_A+$VR_A;', operator), ('negacao', base+'Psh >> -$VR_A;', 'operador unario requer numero'),
        ('condicao', base+'IF $VR_A :: ::EIF', 'condicao numerica esperada'),
        ('psh', base+'Psh >> $VR_A;', 'Psh nao imprime STRUCT: Aluno'), ('scn', base+'Scn << $VR_A;', 'Scn requer variavel numerica ou Char'),
        ('scn-str', base+'Scn << $VR_A.$VR_NOME;', 'Scn requer variavel numerica ou Char'),
        ('composta', base+'$VR_A+=1;', 'atribuicao composta requer alvo numerico'), ('incremento', base+'$VR_A++;', 'incremento requer numero'),
        ('switch', base+'SWITCH $VR_A :: ::ESWITCH', 'SWITCH requer Int ou Char, recebido Aluno'),
        ('const', 'CONST Aluno $VR_A=1;', 'CONST requer Int, Float, Double, Bool, Char, Str ou ENUM, recebido Aluno'),
        ('array', 'Aluno $VR_A[2];', 'array deve ter tipo numerico'), ('indice', base+'Psh >> $VR_A[0];', 'variavel nao e array'),
        ('str', base+'Psh >> Str($VR_A);', 'recebido Aluno'), ('int', base+'Psh >> Int($VR_A);', 'recebido Aluno'),
        ('construtor', 'Aluno $VR_A=Aluno("x",1);', 'expressao numerica esperada'),
        ('dentro-de-funcao', 'STRUCT X :: Int $VR_A; ::ESTRUCT', 'STRUCT antes das funcoes')]:
        check(353, key, body, error=message, rc=1, header=two,
              helper='Aluno Fcc_ECO(Aluno $VR_X) :: ret $VR_X; ::EFcc\nAluno Fcc_N() :: Aluno $VR_X; ret $VR_X; ::EFcc')
    check(353, 'retorno-obrigatorio', '', error='retorno Aluno obrigatorio em todos os caminhos', rc=1, header=aluno, helper='Aluno Fcc_F(Aluno $VR_A) :: IF 1 :: ret $VR_A; ::EIF ::EFcc')
    check(353, 'retorno-outro-tipo', '', error='tipos incompativeis: esperado Aluno, recebido Int', rc=1, header=aluno, helper='Aluno Fcc_F() :: ret 1; ::EFcc')
    check(353, 'callback', 'Psh >> Fcc_NEWTON("Fcc_F",0,1e-8,10);', error='requer nome literal de funcao Double(Double)', rc=1, header='CALL_LIB AKSOLVER;\n'+par, helper='Double Fcc_F(Par $VR_P) :: ret $VR_P.$VR_X; ::EFcc')
