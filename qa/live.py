"""LIVE STRUCT with reference semantics. Groups 355 to 366 are the twelve
acceptance criteria of docs/archive/technical/LIVE-STRUCT.md, in order. Expected values are
derived from the approved rules, not from the compiler output."""


def register(case):
    def check(group, name, body, expected='', error=None, rc=0, header='', helper='', stdin=''):
        source = header + 'Int Fcc_MAIN() ::\n' + body + '\nret 0;\n::EFcc\n' + helper
        case(f'LIVE{group}', name, source=source, expected=None if rc == 1 else expected,
             compile_error=rc == 1, rc=rc, err=error, stdin=stdin)

    def group(number, header, helper, rows):
        for key, body, out in rows:
            check(number, key, body, out, header=header, helper=helper)

    part = 'LIVE STRUCT Particula ::\n    Double $VR_X;\n    Double $VR_Y;\n    Double $VR_Z;\n    Double $VR_MASSA;\n::ESTRUCT\n'
    no = 'LIVE STRUCT No :: Int $VR_V; No $VR_P; Str $VR_S; ::ESTRUCT\n'
    par = 'STRUCT Par :: No $VR_N; Int $VR_K; ::ESTRUCT\n'
    cor = 'ENUM Cor :: VERMELHO, VERDE ::EENUM\n'
    astro = ('LIVE STRUCT Planeta :: Str $VR_NOME; Satelite $VR_LUA; ::ESTRUCT\n'
             'LIVE STRUCT Satelite :: Str $VR_NOME; Planeta $VR_DE; ::ESTRUCT\n')
    corpo = 'LIVE STRUCT Corpo :: Str $VR_S; Matrix $VT_M; Vector $VT_V; Corpo $VR_C; Int $VR_I; ::ESTRUCT\n'
    # Enough garbage to collect in the normal mode too.
    lixo = 'VOID Fcc_LIXO() :: Int $VR_I; Str $VR_S; FOR $VR_I=0; $VR_I<600; $VR_I++ :: $VR_S="a"+"b"; ::EFOR ::EFcc\n'
    lista = ('No Fcc_LISTA(Int $VR_N) :: No $VR_L=NULL; Int $VR_I; FOR $VR_I=0; $VR_I<$VR_N; $VR_I++ :: No $VR_A; $VR_A.$VR_V=$VR_I; $VR_A.$VR_P=$VR_L; $VR_L=$VR_A; ::EFOR ret $VR_L; ::EFcc\n'
             'Int Fcc_SOMA(No $VR_L) :: Int $VR_T; WHILE $VR_L!=NULL :: $VR_T+=$VR_L.$VR_V; $VR_L=$VR_L.$VR_P; ::EWHILE ret $VR_T; ::EFcc\n')

    # 1. Declaration and instances.
    tudo = cor + 'LIVE STRUCT Tudo :: Int $VR_I; Float $VR_F; Double $VR_D; Bool $VR_B; Byte $VR_Y; Char $VR_C; Str $VR_S; Cor $VR_E; Tudo $VR_T; ::ESTRUCT\n'
    group(355, part, '', [
        ('exemplo-da-proposta', 'Particula $VR_A; Psh >> $VR_A.$VR_X >> $VR_A.$VR_Y >> $VR_A.$VR_Z >> $VR_A.$VR_MASSA;', '0000'),
        ('declaracao-cria', 'Particula $VR_A; Psh >> ($VR_A!=NULL);', '1'),
        ('declaracao-null', 'Particula $VR_A=NULL; Psh >> ($VR_A==NULL);', '1'),
        ('declaracao-compartilha', 'Particula $VR_A; Particula $VR_B=$VR_A; Psh >> ($VR_A==$VR_B);', '1')])
    check(355, 'valores-padrao', 'Tudo $VR_T; Psh >> $VR_T.$VR_I >> $VR_T.$VR_F >> $VR_T.$VR_D >> $VR_T.$VR_B >> $VR_T.$VR_Y >> Int($VR_T.$VR_C) >> "[" >> $VR_T.$VR_S >> "]" >> Str($VR_T.$VR_E) >> ($VR_T.$VR_T==NULL);', '000000[]VERMELHO1', header=tudo)
    check(355, 'alias', 'Ponto $VR_A; $VR_A.$VR_X=2; Particula $VR_B=$VR_A; Psh >> $VR_B.$VR_X;', '2', header=part+'DEFINITION Ponto = Particula;\n')
    check(355, 'tipo-declarado-depois', 'Planeta $VR_A; Satelite $VR_B; $VR_A.$VR_LUA=$VR_B; Psh >> ($VR_A.$VR_LUA==$VR_B);', '1', header=astro)
    fields = ' '.join(f'Int $VR_F{i};' for i in range(8192))
    check(355, 'limite-8192', 'G $VR_G; $VR_G.$VR_F8191=5; $VR_G.$VR_F0=4; G $VR_H=$VR_G; Psh >> $VR_H.$VR_F0 >> $VR_H.$VR_F1 >> $VR_H.$VR_F8191;', '405', header=f'LIVE STRUCT G :: {fields} ::ESTRUCT\n')
    check(355, 'acima-de-8192', '', error='limite de 8192 campos por STRUCT excedido', rc=1, header=f'LIVE STRUCT G :: {fields} Int $VR_Z; ::ESTRUCT\n')

    # 2. Field access and update.
    check(356, 'todos-os-tipos', 'Tudo $VR_T; $VR_T.$VR_I=-5; $VR_T.$VR_F=0.5; $VR_T.$VR_D=-0.25; $VR_T.$VR_B=TRUE; $VR_T.$VR_Y=Byte(255); $VR_T.$VR_C=\'a\'; $VR_T.$VR_S="ação"; $VR_T.$VR_E=VERDE; '
          'Psh >> $VR_T.$VR_I >> "|" >> $VR_T.$VR_F >> "|" >> $VR_T.$VR_D >> "|" >> $VR_T.$VR_B >> "|" >> $VR_T.$VR_Y >> "|" >> $VR_T.$VR_C >> "|" >> $VR_T.$VR_S >> "|" >> Str($VR_T.$VR_E);', '-5|0.5|-0.25|1|255|a|ação|VERDE', header=tudo)
    group(356, tudo, '', [
        ('compostas', 'Tudo $VR_T; $VR_T.$VR_I=7; $VR_T.$VR_I+=3; $VR_T.$VR_I-=1; $VR_T.$VR_I*=4; $VR_T.$VR_I/=5; $VR_T.$VR_I%=4; Psh >> $VR_T.$VR_I;', '3'),
        ('incremento', 'Tudo $VR_T; $VR_T.$VR_I++; $VR_T.$VR_I++; $VR_T.$VR_D--; Psh >> $VR_T.$VR_I >> $VR_T.$VR_D;', '2-1'),
        ('conversao', 'Tudo $VR_T; $VR_T.$VR_D=3; $VR_T.$VR_I=2.9; Psh >> $VR_T.$VR_D >> $VR_T.$VR_I;', '32'),
        ('for-e-indice', 'Tudo $VR_T; Int $VR_A[3]={4,5,6}; FOR $VR_T.$VR_I=0; $VR_T.$VR_I<3; $VR_T.$VR_I++ :: Psh >> $VR_A[$VR_T.$VR_I]; ::EFOR', '456')])
    check(356, 'scn', 'Tudo $VR_T; Scn << $VR_T.$VR_I << $VR_T.$VR_D; Psh >> $VR_T.$VR_I >> "|" >> $VR_T.$VR_D;', '7|0.5', header=tudo, stdin='7 0.5')
    group(356, corpo, '', [
        ('matrix-compartilhada', 'Corpo $VR_A; Matrix $VT_M[2][2]={{1,2},{3,4}}; $VR_A.$VT_M=$VT_M; $VR_A.$VT_M[1][1]+=5; $VR_A.$VT_M[0][0]++; Psh >> $VT_M[0][0] >> $VT_M[0][1] >> $VT_M[1][1];', '229'),
        ('vector-compartilhado', 'Corpo $VR_A; Vector $VT_V[2]={1,2}; $VR_A.$VT_V=$VT_V; $VT_V[1]=8; Psh >> $VR_A.$VT_V[0] >> $VR_A.$VT_V[1];', '18')])

    # 3. Assignment shares the reference.
    group(357, part, '', [
        ('alterar-b-afeta-a', 'Particula $VR_A; Particula $VR_B=$VR_A; $VR_B.$VR_X=$VR_B.$VR_X+10; Psh >> $VR_A.$VR_X;', '10'),
        ('alterar-a-afeta-b', 'Particula $VR_A; Particula $VR_B=$VR_A; $VR_A.$VR_X=7; Psh >> $VR_B.$VR_X;', '7'),
        ('atribuicao-posterior', 'Particula $VR_A; Particula $VR_B; $VR_B.$VR_X=3; $VR_B=$VR_A; $VR_A.$VR_X=4; Psh >> $VR_B.$VR_X >> ($VR_A==$VR_B);', '41'),
        ('autoatribuicao', 'Particula $VR_A; $VR_A.$VR_X=5; $VR_A=$VR_A; Psh >> $VR_A.$VR_X;', '5'),
        ('parenteses', 'Particula $VR_A; Particula $VR_B=($VR_A); $VR_B.$VR_X=6; Psh >> $VR_A.$VR_X;', '6'),
        ('troca', 'Particula $VR_A; Particula $VR_B; $VR_A.$VR_X=1; $VR_B.$VR_X=2; Particula $VR_T=$VR_A; $VR_A=$VR_B; $VR_B=$VR_T; Psh >> $VR_A.$VR_X >> $VR_B.$VR_X;', '21')])
    check(357, 'copia-de-struct-compartilha', 'No $VR_N; Par $VR_A; $VR_A.$VR_N=$VR_N; $VR_A.$VR_K=1; Par $VR_B=$VR_A; $VR_B.$VR_K=2; $VR_B.$VR_N.$VR_V=9; Psh >> $VR_A.$VR_K >> $VR_A.$VR_N.$VR_V >> ($VR_A.$VR_N==$VR_B.$VR_N);', '191', header=no+par)

    # 4 and 5. Parameters and results.
    helper = ('VOID Fcc_MOVE(Double $VR_D, Particula $VR_P, Double $VR_E) :: $VR_P.$VR_X+=$VR_D; $VR_P.$VR_Y+=$VR_E; ::EFcc\n'
              'VOID Fcc_TROCA(Particula $VR_P) :: Particula $VR_N; $VR_N.$VR_X=99; $VR_P=$VR_N; ::EFcc\n'
              'VOID Fcc_REC(Particula $VR_P, Int $VR_N) :: IF $VR_N>0 :: $VR_P.$VR_X++; Fcc_REC($VR_P,$VR_N-1); ::EIF ::EFcc\n'
              'Int Fcc_IGUAL(Particula $VR_P, Particula $VR_Q) :: ret $VR_P==$VR_Q; ::EFcc\n'
              'Particula Fcc_NOVA(Double $VR_X) :: Particula $VR_P; $VR_P.$VR_X=$VR_X; ret $VR_P; ::EFcc\n'
              'Particula Fcc_ECO(Particula $VR_P) :: ret $VR_P; ::EFcc\n'
              'Particula Fcc_MAIOR(Particula $VR_P, Particula $VR_Q) :: IF $VR_P.$VR_X>$VR_Q.$VR_X :: ret $VR_P; ::EIF ret $VR_Q; ::EFcc\n')
    group(358, part, helper, [
        ('altera-a-original', 'Particula $VR_A; Fcc_MOVE(5,$VR_A,6); Fcc_MOVE(1,$VR_A,1); Psh >> $VR_A.$VR_X >> $VR_A.$VR_Y;', '67'),
        ('troca-local-da-referencia', 'Particula $VR_A; $VR_A.$VR_X=1; Fcc_TROCA($VR_A); Psh >> $VR_A.$VR_X;', '1'),
        ('recursao', 'Particula $VR_A; Fcc_REC($VR_A,50); Psh >> $VR_A.$VR_X;', '50'),
        ('mesma-instancia-duas-vezes', 'Particula $VR_A; Particula $VR_B; Psh >> Fcc_IGUAL($VR_A,$VR_A) >> Fcc_IGUAL($VR_A,$VR_B);', '10')])
    check(358, 'em-struct-por-copia', 'No $VR_N; Par $VR_A; $VR_A.$VR_N=$VR_N; Fcc_F($VR_A); Psh >> $VR_A.$VR_K >> $VR_N.$VR_V;', '08', header=no+par, helper='VOID Fcc_F(Par $VR_P) :: $VR_P.$VR_K=7; $VR_P.$VR_N.$VR_V=8; ::EFcc\n')
    group(359, part, helper, [
        ('retorna-nova', 'Particula $VR_A=Fcc_NOVA(3); Psh >> $VR_A.$VR_X;', '3'),
        ('mesma-identidade', 'Particula $VR_A; Particula $VR_B=Fcc_ECO(Fcc_ECO($VR_A)); $VR_B.$VR_X=4; Psh >> ($VR_A==$VR_B) >> $VR_A.$VR_X;', '14'),
        ('chamadas-criam-instancias', 'Psh >> (Fcc_NOVA(1)==Fcc_NOVA(1));', '0'),
        ('escolhe-entre-duas', 'Particula $VR_A=Fcc_NOVA(1); Particula $VR_B=Fcc_NOVA(2); $VR_A=Fcc_MAIOR($VR_A,$VR_B); Psh >> ($VR_A==$VR_B);', '1'),
        ('descartado', 'Particula $VR_A=Fcc_NOVA(1); Fcc_NOVA(2); Psh >> $VR_A.$VR_X;', '1'),
        ('argumento-direto', 'Psh >> Fcc_IGUAL(Fcc_NOVA(1),Fcc_NOVA(1));', '0')])

    # 6. Distinct instances.
    group(360, part, helper, [
        ('duas-declaracoes', 'Particula $VR_A; Particula $VR_B; $VR_B.$VR_X=5; Psh >> $VR_A.$VR_X >> $VR_B.$VR_X >> ($VR_A==$VR_B);', '050'),
        ('campos-iguais', 'Particula $VR_A; Particula $VR_B; $VR_A.$VR_X=1; $VR_B.$VR_X=1; Psh >> ($VR_A==$VR_B) >> ($VR_A!=$VR_B);', '01'),
        ('laco-cria-a-cada-volta', 'Particula $VR_U; Int $VR_I; FOR $VR_I=0; $VR_I<3; $VR_I++ :: Particula $VR_A; Psh >> $VR_A.$VR_X >> ($VR_A==$VR_U); $VR_A.$VR_X=9; $VR_U=$VR_A; ::EFOR', '000000'),
        ('laco-com-null', 'Int $VR_I; FOR $VR_I=0; $VR_I<2; $VR_I++ :: Particula $VR_A=NULL; Psh >> ($VR_A==NULL); $VR_A=Fcc_NOVA(1); ::EFOR', '11')])
    check(360, 'instancia-por-chamada', 'Psh >> Fcc_R(4);', '4321', header=part, helper='Int Fcc_R(Int $VR_N) :: Particula $VR_A; $VR_A.$VR_X=$VR_N; IF $VR_N>1 :: Int $VR_I=Fcc_R($VR_N-1); ret Int($VR_A.$VR_X)*Fcc_P($VR_N-1)+$VR_I; ::EIF ret 1; ::EFcc\nInt Fcc_P(Int $VR_N) :: ret 10^$VR_N; ::EFcc\n')

    # 7. NULL.
    group(361, no, 'No Fcc_N() :: ret NULL; ::EFcc\nInt Fcc_VAZIO(No $VR_A) :: ret $VR_A==NULL; ::EFcc\n', [
        ('campo-comeca-null', 'No $VR_A; Psh >> ($VR_A.$VR_P==NULL) >> ($VR_A.$VR_P!=NULL);', '10'),
        ('null-nos-dois-lados', 'No $VR_A=NULL; Psh >> (NULL==$VR_A) >> (NULL!=$VR_A);', '10'),
        ('duas-variaveis-null', 'No $VR_A=NULL; No $VR_B=NULL; Psh >> ($VR_A==$VR_B);', '1'),
        ('volta-a-null', 'No $VR_A; No $VR_B; $VR_A.$VR_P=$VR_B; $VR_A.$VR_P=NULL; $VR_B=NULL; Psh >> ($VR_A.$VR_P==NULL) >> ($VR_B==NULL);', '11'),
        ('retorno-e-argumento', 'Psh >> (Fcc_N()==NULL) >> Fcc_VAZIO(NULL) >> Fcc_VAZIO(Fcc_N());', '111'),
        ('curto-circuito', 'No $VR_A=NULL; Psh >> ($VR_A!=NULL && $VR_A.$VR_V==0);', '0')])
    for key, body, field in [
        ('ler', 'No $VR_A=NULL;\nPsh >> $VR_A.$VR_V;', '$VR_V'), ('gravar', 'No $VR_A=NULL;\n$VR_A.$VR_S="x";', '$VR_S'),
        ('incrementar', 'No $VR_A=NULL;\n$VR_A.$VR_V++;', '$VR_V'), ('campo-de-campo', 'No $VR_A;\n$VR_A.$VR_P.$VR_V=1;', '$VR_V'),
        ('scn', 'No $VR_A=NULL;\nScn << $VR_A.$VR_V;', '$VR_V')]:
        check(361, 'erro-'+key, body, error='case.akdl:4: acesso a campo de LIVE STRUCT NULL: '+field, rc=2, header=no, stdin='1')

    # 8. Collector. Every reference kind survives through a field only.
    fill = ('Corpo Fcc_CORPO(Int $VR_N) :: Corpo $VR_A; $VR_A.$VR_S="s"+Str($VR_N); Matrix $VT_M[2][2]; $VT_M[1][0]=$VR_N; $VR_A.$VT_M=$VT_M; Vector $VT_V[3]; $VT_V[2]=$VR_N+1; $VR_A.$VT_V=$VT_V; ret $VR_A; ::EFcc\n')
    see = 'Psh >> $VR_A.$VR_S >> $VR_A.$VT_M[1][0] >> $VR_A.$VT_V[2];'
    group(362, corpo, fill+lixo, [
        ('str-matrix-vector', 'Corpo $VR_A=Fcc_CORPO(4); Fcc_LIXO(); '+see, 's445'),
        ('substituidos', 'Corpo $VR_A=Fcc_CORPO(4); Corpo $VR_B=Fcc_CORPO(6); $VR_A.$VR_S=$VR_B.$VR_S; $VR_A.$VT_M=$VR_B.$VT_M; $VR_A.$VT_V=$VR_B.$VT_V; $VR_B=NULL; Fcc_LIXO(); '+see, 's667'),
        ('muitas-instancias', 'Corpo $VR_A; Int $VR_I; FOR $VR_I=0; $VR_I<400; $VR_I++ :: $VR_A=Fcc_CORPO($VR_I); ::EFOR '+see, 's399399400')])
    check(362, 'lista-de-400', 'No $VR_L=Fcc_LISTA(400); Fcc_LIXO(); Psh >> Fcc_SOMA($VR_L);', '79800', header=no, helper=lista+lixo)

    # 9. Nested and circular references.
    group(363, no+par+'LIVE STRUCT Caixa :: Int $VR_Z; Par $VR_R; ::ESTRUCT\n', lista+lixo, [
        ('aponta-para-si', 'No $VR_A; $VR_A.$VR_V=3; $VR_A.$VR_P=$VR_A; Fcc_LIXO(); Psh >> $VR_A.$VR_P.$VR_P.$VR_P.$VR_V;', '3'),
        ('par', 'No $VR_A; No $VR_B; $VR_A.$VR_V=1; $VR_B.$VR_V=2; $VR_A.$VR_P=$VR_B; $VR_B.$VR_P=$VR_A; $VR_B=NULL; Fcc_LIXO(); Psh >> $VR_A.$VR_P.$VR_V >> $VR_A.$VR_P.$VR_P.$VR_V >> ($VR_A.$VR_P.$VR_P==$VR_A);', '211'),
        ('anel', 'No $VR_L=Fcc_LISTA(300); No $VR_F=$VR_L; WHILE $VR_F.$VR_P!=NULL :: $VR_F=$VR_F.$VR_P; ::EWHILE $VR_F.$VR_P=$VR_L; $VR_L=NULL; Fcc_LIXO(); Int $VR_I; Int $VR_T; FOR $VR_I=0; $VR_I<600; $VR_I++ :: $VR_T+=$VR_F.$VR_V; $VR_F=$VR_F.$VR_P; ::EFOR Psh >> $VR_T;', '89700'),
        ('struct-interna', 'Caixa $VR_A; No $VR_N; $VR_N.$VR_V=4; $VR_A.$VR_R.$VR_N=$VR_N; $VR_A.$VR_R.$VR_K=7; Par $VR_Q=$VR_A.$VR_R; $VR_Q.$VR_K=8; $VR_Q.$VR_N.$VR_V=5; Caixa $VR_B; $VR_B.$VR_R=$VR_Q; Psh >> $VR_A.$VR_R.$VR_K >> $VR_N.$VR_V >> $VR_B.$VR_R.$VR_K >> ($VR_B.$VR_R.$VR_N==$VR_N) >> $VR_B.$VR_Z;', '75810')])
    check(363, 'dois-tipos', 'Planeta $VR_T; $VR_T.$VR_NOME="Terra"; Satelite $VR_L; $VR_L.$VR_NOME="Lua"; $VR_T.$VR_LUA=$VR_L; $VR_L.$VR_DE=$VR_T; $VR_L=NULL; Fcc_LIXO(); Psh >> $VR_T.$VR_LUA.$VR_NOME >> $VR_T.$VR_LUA.$VR_DE.$VR_NOME;', 'LuaTerra', header=astro, helper=lixo)
    check(363, 'ciclo-por-struct', 'Elo $VR_E; Anel $VR_A; $VR_A.$VR_V=6; $VR_E.$VR_A=$VR_A; $VR_A.$VR_E=$VR_E; Fcc_LIXO(); Psh >> $VR_A.$VR_E.$VR_A.$VR_E.$VR_A.$VR_V;', '6', header='STRUCT Elo :: Anel $VR_A; Int $VR_K; ::ESTRUCT\nLIVE STRUCT Anel :: Int $VR_V; Elo $VR_E; ::ESTRUCT\n', helper=lixo)

    # 10. No premature collection, with the object held only by one place.
    drop = ('Int Fcc_SOLTA(No $VR_A) :: $VR_A=NULL; Fcc_LIXO(); ret 6; ::EFcc\n'
            'No Fcc_F(Int $VR_V) :: No $VR_A; $VR_A.$VR_V=$VR_V; $VR_A.$VR_S="n"+Str($VR_V); Fcc_LIXO(); ret $VR_A; ::EFcc\n'
            'Int Fcc_DIF(No $VR_A, No $VR_B) :: Fcc_LIXO(); ret $VR_A.$VR_V*10+$VR_B.$VR_V; ::EFcc\n'
            'No Fcc_FIM(No $VR_L) :: WHILE $VR_L.$VR_P!=NULL :: $VR_L=$VR_L.$VR_P; ::EWHILE Fcc_LIXO(); ret $VR_L; ::EFcc\n')
    group(364, no, drop+lixo+lista, [
        ('operandos', 'Psh >> (Fcc_F(1)==Fcc_F(2)) >> (Fcc_F(1)!=NULL);', '01'),
        ('argumentos', 'Psh >> Fcc_DIF(Fcc_F(3),Fcc_F(4));', '34'),
        ('so-por-campo', 'No $VR_A; $VR_A.$VR_P=Fcc_F(5); Fcc_LIXO(); Psh >> $VR_A.$VR_P.$VR_V >> $VR_A.$VR_P.$VR_S;', '5n5'),
        ('fim-da-lista', 'No $VR_A=Fcc_FIM(Fcc_LISTA(50)); $VR_A.$VR_V=7; Psh >> $VR_A.$VR_V;', '7'),
        ('destino-durante-a-chamada', 'No $VR_A; No $VR_B=$VR_A; $VR_A.$VR_V=Fcc_SOLTA($VR_A); Psh >> $VR_B.$VR_V;', '6')])
    group(364, no+par, drop+lixo, [
        ('struct-local', 'Par $VR_A; $VR_A.$VR_N=Fcc_F(8); Fcc_LIXO(); Par $VR_B=$VR_A; $VR_A.$VR_N=NULL; Fcc_LIXO(); Psh >> $VR_B.$VR_N.$VR_S;', 'n8')])
    # The callback mark of a lost sample follows the field, as in STRUCT.
    libs = 'CALL_LIB AKMATH; CALL_LIB AKSOLVER; CALL_LIB AKFLUX;\n'
    duplo = 'STRUCT Duplo :: Double $VR_X; Double $VR_Y; ::ESTRUCT\nLIVE STRUCT Obj :: Double $VR_X; Double $VR_Y; Duplo $VR_D; Vector $VT_V; ::ESTRUCT\n'
    lost = 'Obj $VR_A; $VR_A.$VR_X=Fcc_DERIV("Fcc_IN",0,0.25); '
    inner = 'Obj $VR_A; $VR_A.$VR_D.$VR_Y=Fcc_DERIV("Fcc_IN",0,0.25); '
    for key, body, bad in [
        ('campo', lost+'ret $VR_X+$VR_A.$VR_X;', True), ('outro-campo', lost+'ret $VR_X+$VR_A.$VR_Y;', False),
        ('por-outra-variavel', lost+'Obj $VR_B=$VR_A; ret $VR_X+$VR_B.$VR_X;', True), ('outra-instancia', lost+'Obj $VR_B; ret $VR_X+$VR_B.$VR_X;', False),
        ('funcao', lost+'ret $VR_X+Fcc_LE($VR_A);', True), ('sobrescrita', lost+'$VR_A.$VR_X=0; ret $VR_X+$VR_A.$VR_X;', False),
        ('struct-interna', inner+'Duplo $VR_D=$VR_A.$VR_D; ret $VR_X+$VR_D.$VR_Y;', True), ('struct-interna-limpa', inner+'Duplo $VR_D=$VR_A.$VR_D; ret $VR_X+$VR_D.$VR_X;', False),
        ('struct-gravada', inner+'Obj $VR_B; $VR_B.$VR_D=$VR_A.$VR_D; ret $VR_X+$VR_B.$VR_D.$VR_Y;', True), ('struct-gravada-limpa', inner+'Obj $VR_B; $VR_B.$VR_D=$VR_A.$VR_D; ret $VR_X+$VR_B.$VR_D.$VR_X;', False),
        ('vector', 'Obj $VR_A; Vector $VT_V[2]; $VR_A.$VT_V=$VT_V; $VR_A.$VT_V[1]=Fcc_DERIV("Fcc_IN",0,0.25); ret $VR_X+$VT_V[1];', True)]:
        check(356, 'underflow-'+key, 'Psh >> Fcc_NEWTON("Fcc_F",0,1e-8,10);', '' if bad else '0', 'underflow' if bad else None, 2 if bad else 0,
              libs+duplo, 'Double Fcc_F(Double $VR_X) :: '+body+' ::EFcc\nDouble Fcc_LE(Obj $VR_A) :: ret $VR_A.$VR_X; ::EFcc\n'
              'Double Fcc_IN(Double $VR_T) :: ret 1e300*Fcc_EXP($VR_T-800.0)+1e-120; ::EFcc\n')

    # 12. STRUCT keeps its contract next to LIVE STRUCT. Criterion 11 is in
    # test-memory.py and in the sanitizer harness, which count live objects.
    aluno = 'STRUCT Aluno :: Str $VR_NOME; Int $VR_IDADE; ::ESTRUCT\n'
    check(366, 'copia-por-valor', 'Aluno $VR_A; $VR_A.$VR_IDADE=20; Aluno $VR_B=$VR_A; $VR_B.$VR_IDADE=30; Psh >> $VR_A.$VR_IDADE >> $VR_B.$VR_IDADE;', '2030', header=no+aluno)
    for key, header, body, message in [
        ('sem-campo-matrix', 'STRUCT A :: Matrix $VT_M; ::ESTRUCT\n', '', 'Str, ENUM ou STRUCT, recebido Matrix'),
        ('sem-campo-vector', 'STRUCT A :: Vector $VT_V; ::ESTRUCT\n', '', 'Str, ENUM ou STRUCT, recebido Vector'),
        ('sem-campo-proprio', 'STRUCT A :: A $VR_A; ::ESTRUCT\n', '', 'campo de STRUCT requer tipo ja declarado: A'),
        ('sem-null', aluno, 'Aluno $VR_A=NULL;', 'tipos incompativeis: esperado Aluno, recebido NULL'),
        ('sem-igualdade', aluno, 'Aluno $VR_A; Psh >> ($VR_A==$VR_A);', 'operador incompativel com tipos')]:
        check(366, key, body, error=message, rc=1, header=no+header)

    # Rejections.
    operator = 'operador incompativel com tipos'
    for key, header, message in [
        ('live-sem-struct', 'LIVE Int $VR_X;\n', "esperado 'STRUCT'"),
        ('vazia', 'LIVE STRUCT A :: ::ESTRUCT\n', 'STRUCT exige ao menos um campo'),
        ('duplicada', no+no, 'STRUCT duplicada: No'), ('nome-de-struct', 'STRUCT No :: Int $VR_X; ::ESTRUCT\n'+no, 'STRUCT duplicada: No'),
        ('nome-de-enum', 'ENUM No :: X ::EENUM\n'+no, 'nome de STRUCT invalido ou reservado: No'),
        ('campo-file', 'LIVE STRUCT A :: File $VR_F; ::ESTRUCT\n', 'STRUCT, LIVE STRUCT, Matrix ou Vector, recebido File'),
        ('campo-bigint', 'LIVE STRUCT A :: BigInt $VR_F; ::ESTRUCT\n', 'STRUCT, LIVE STRUCT, Matrix ou Vector, recebido BigInt'),
        ('campo-com-dimensao', 'LIVE STRUCT A :: Matrix $VT_M[2][2]; ::ESTRUCT\n', 'campo de STRUCT nao aceita array'),
        ('matrix-sem-prefixo', 'LIVE STRUCT A :: Matrix $VR_M; ::ESTRUCT\n', '$VT_'),
        ('campo-repetido', 'LIVE STRUCT A :: Int $VR_X; Str $VR_X; ::ESTRUCT\n', '$VR_X'),
        ('struct-declarada-depois', 'LIVE STRUCT A :: B $VR_B; ::ESTRUCT\nSTRUCT B :: Int $VR_X; ::ESTRUCT\n', 'tipo esperado')]:
        check(367, key, '', error=message, rc=1, header=header)
    check(367, 'depois-das-funcoes', '', error='LIVE STRUCT antes das funcoes', rc=1, helper=no)
    a = 'No $VR_A; '
    for key, body, message in [
        ('dentro-de-funcao', no, 'LIVE STRUCT antes das funcoes'),
        ('outro-tipo', a+'Outro $VR_B=$VR_A;', 'esperado Outro, recebido No'), ('compara-outro-tipo', a+'Outro $VR_B; Psh >> ($VR_A==$VR_B);', operator),
        ('de-int', a+'$VR_A=0;', 'esperado No, recebido Int'), ('para-int', a+'Int $VR_I=$VR_A;', 'esperado Int, recebido No'),
        ('compara-int', a+'Psh >> ($VR_A==0);', operator), ('ordem', a+'Psh >> ($VR_A<$VR_A);', operator), ('soma', a+'Psh >> ($VR_A+1);', operator),
        ('condicao', a+'IF $VR_A :: ::EIF', 'condicao numerica esperada'), ('negacao', a+'Psh >> -$VR_A;', 'operador unario requer numero'),
        ('incremento', a+'$VR_A++;', 'incremento requer numero'), ('psh', a+'Psh >> $VR_A;', 'Psh nao imprime LIVE STRUCT: No'),
        ('scn', a+'Scn << $VR_A;', 'Scn requer variavel numerica ou Char'), ('str', a+'Psh >> Str($VR_A);', 'recebido No'),
        ('array', 'No $VR_A[2];', 'array deve ter tipo numerico'), ('const', 'CONST No $VR_A=NULL;', 'CONST requer'),
        ('campo-inexistente', a+'Psh >> $VR_A.$VR_Q;', 'campo inexistente em No: $VR_Q'),
        ('campo-do-retorno', 'Psh >> Fcc_N().$VR_V;', 'acesso a campo do retorno requer variavel STRUCT'),
        ('campo-de-parenteses', a+'Psh >> ($VR_A).$VR_V;', 'acesso a campo requer variavel STRUCT')]:
        check(367, key, body, error=message, rc=1, header=no+'LIVE STRUCT Outro :: Int $VR_V; ::ESTRUCT\n', helper='No Fcc_N() :: No $VR_X; ret $VR_X; ::EFcc')
