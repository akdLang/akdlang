"""Objects of a CLASS (POO-02): NEW, attributes, identity, NULL and collector.
Expected values are derived from docs/archive/technical/POO-02.md, not from the compiler output.
  objects.py FOLDER   writes the programs of one file, for the simulated failures"""
from pathlib import Path
import sys


def register(case):
    def check(group, name, header, body='', expected='', error=None, rc=0, helper='', stdin='', files=None):
        # rc 1 is refused by the compiler, and rc 2 stops the program.
        case(f'CLASS{group}', name, source=header+'\nInt Fcc_MAIN() ::\n'+body+'\nret 0;\n::EFcc\n'+helper,
             expected=None if rc == 1 else expected, compile_error=rc == 1, rc=rc, err=error, stdin=stdin,
             files={path: text.encode() for path, text in (files or {}).items()})

    def rows(group, header, helper, cases):
        for key, body, out in cases:
            check(group, key, header, body, out, helper=helper)

    def at(line, message, file='case.akdl'):
        return f'/{file}: linha {line}: {message}'

    pessoa = 'CLASS Pessoa :: PUBLIC Str $VR_NOME; PUBLIC Int $VR_IDADE; ::ECLASS'
    no = 'CLASS No :: PUBLIC Int $VR_V; PUBLIC No $VR_P; PUBLIC Str $VR_S; ::ECLASS'
    cor = 'ENUM Cor :: VERMELHO, VERDE ::EENUM\n'
    casa = 'STRUCT Casa :: Str $VR_RUA; Int $VR_N; ::ESTRUCT\n'
    live = 'LIVE STRUCT Item :: Int $VR_V; ::ESTRUCT\n'
    tudo = cor+casa+live+('CLASS Tudo :: PUBLIC Int $VR_I; PUBLIC Float $VR_F; PUBLIC Double $VR_D; PUBLIC Bool $VR_B; PUBLIC Byte $VR_Y; PUBLIC Char $VR_C; '
                          'PUBLIC Str $VR_S; PUBLIC String $VR_G; PUBLIC Cor $VR_E; PUBLIC Casa $VR_K; PUBLIC Item $VR_L; PUBLIC Tudo $VR_T; ::ECLASS')
    # Enough garbage to collect in the normal mode too.
    lixo = 'VOID Fcc_LIXO() :: Int $VR_I; Str $VR_S; FOR $VR_I=0; $VR_I<600; $VR_I++ :: $VR_S="a"+"b"; ::EFOR ::EFcc\n'
    lista = ('No Fcc_LISTA(Int $VR_N) :: No $VR_L; Int $VR_I; FOR $VR_I=0; $VR_I<$VR_N; $VR_I++ :: No $VR_A=NEW No(); $VR_A.$VR_V=$VR_I; $VR_A.$VR_P=$VR_L; $VR_L=$VR_A; ::EFOR ret $VR_L; ::EFcc\n'
             'Int Fcc_SOMA(No $VR_L) :: Int $VR_T; WHILE $VR_L!=NULL :: $VR_T+=$VR_L.$VR_V; $VR_L=$VR_L.$VR_P; ::EWHILE ret $VR_T; ::EFcc\n')

    # Creation.
    check(454, 'exemplo-do-contrato', pessoa, 'Pessoa $VR_A = NEW Pessoa();\nPessoa $VR_B = $VR_A;\n$VR_B.$VR_IDADE = 30;\nPsh >> $VR_A.$VR_IDADE >> " " >> ($VR_A == $VR_B) \\L;', '30 1\n')
    check(454, 'valores-padrao', tudo, 'Tudo $VR_T=NEW Tudo(); Psh >> $VR_T.$VR_I >> $VR_T.$VR_F >> $VR_T.$VR_D >> $VR_T.$VR_B >> $VR_T.$VR_Y >> Int($VR_T.$VR_C) >> "[" >> $VR_T.$VR_S >> $VR_T.$VR_G >> "]" >> Str($VR_T.$VR_E) '
          '>> "[" >> $VR_T.$VR_K.$VR_RUA >> "]" >> $VR_T.$VR_K.$VR_N >> ($VR_T.$VR_L==NULL) >> ($VR_T.$VR_T==NULL);', '000000[]VERMELHO[]011')
    rows(454, pessoa+'\nDEFINITION Gente = Pessoa;\nVOID Fcc_V(Pessoa $VR_P) :: Psh >> $VR_P.$VR_IDADE; ::EFcc\nPessoa Fcc_NOVA() :: ret NEW Pessoa(); ::EFcc', '', [
        ('atribuicao-posterior', 'Pessoa $VR_P; $VR_P=NEW Pessoa(); $VR_P.$VR_IDADE=4; Psh >> $VR_P.$VR_IDADE;', '4'),
        ('em-argumento', 'Fcc_V(NEW Pessoa());', '0'), ('em-retorno', 'Pessoa $VR_P=Fcc_NOVA(); Psh >> ($VR_P!=NULL);', '1'),
        ('em-comparacao', 'Psh >> (NEW Pessoa()!=NULL) >> (NEW Pessoa()==NEW Pessoa());', '10'),
        ('entre-parenteses', 'Pessoa $VR_P=(NEW Pessoa()); Psh >> $VR_P.$VR_IDADE;', '0'),
        ('em-condicao', 'IF NEW Pessoa()==NULL :: Psh >> 1; ELSE :: Psh >> 2; ::EIF', '2'),
        ('por-alias', 'Gente $VR_A=NEW Gente(); Pessoa $VR_B=$VR_A; Pessoa $VR_C=NEW Gente(); Psh >> ($VR_A==$VR_B) >> ($VR_A==$VR_C);', '10'),
        ('espacos-e-comentarios', 'Pessoa $VR_P=NEW/* a */Pessoa // b\n(\n);Psh >> $VR_P.$VR_IDADE;', '0'),
        ('em-laco', 'Pessoa $VR_U; Int $VR_I; FOR $VR_I=0; $VR_I<3; $VR_I++ :: Pessoa $VR_P=NEW Pessoa(); Psh >> $VR_P.$VR_IDADE >> ($VR_P==$VR_U); $VR_P.$VR_IDADE=9; $VR_U=$VR_P; ::EFOR', '000000')])
    check(454, 'em-atributo', no, 'No $VR_A=NEW No(); $VR_A.$VR_P=NEW No(); $VR_A.$VR_P.$VR_V=6; Psh >> $VR_A.$VR_V >> $VR_A.$VR_P.$VR_V;', '06')
    check(454, 'atributo-de-classe-posterior', 'CLASS A :: PUBLIC B $VR_B; ::ECLASS\nCLASS B :: PUBLIC A $VR_A; PUBLIC Int $VR_N; ::ECLASS', 'A $VR_A=NEW A(); $VR_A.$VR_B=NEW B(); $VR_A.$VR_B.$VR_A=$VR_A; $VR_A.$VR_B.$VR_N=3; Psh >> $VR_A.$VR_B.$VR_A.$VR_B.$VR_N;', '3')
    many = ' '.join(f'PUBLIC Int $VR_F{i};' for i in range(8192))
    check(454, 'limite-8192', f'CLASS G :: {many} ::ECLASS', 'G $VR_G=NEW G(); $VR_G.$VR_F8191=5; $VR_G.$VR_F0=4; Psh >> $VR_G.$VR_F0 >> $VR_G.$VR_F1 >> $VR_G.$VR_F8191;', '405')
    check(454, 'nomes-com-new', pessoa+'\nENUM X :: NEWS, NEW_A ::EENUM', 'Int $VR_NEW=3; Psh >> $VR_NEW >> Str(NEWS) >> Fcc_NEW();', '3NEWS7', helper='Int Fcc_NEW() :: ret 7; ::EFcc\n')

    # Attributes: the operations of a variable of the same type.
    check(455, 'todos-os-tipos', tudo, 'Tudo $VR_T=NEW Tudo(); Item $VR_L; $VR_L.$VR_V=8; $VR_T.$VR_I=-5; $VR_T.$VR_F=0.5; $VR_T.$VR_D=-0.25; $VR_T.$VR_B=TRUE; $VR_T.$VR_Y=Byte(255); $VR_T.$VR_C=\'a\'; $VR_T.$VR_S="ação"; $VR_T.$VR_G="b"; $VR_T.$VR_E=VERDE; $VR_T.$VR_K.$VR_N=7; $VR_T.$VR_L=$VR_L; $VR_T.$VR_T=$VR_T; '
          'Psh >> $VR_T.$VR_I >> "|" >> $VR_T.$VR_F >> "|" >> $VR_T.$VR_D >> "|" >> $VR_T.$VR_B >> "|" >> $VR_T.$VR_Y >> "|" >> $VR_T.$VR_C >> "|" >> $VR_T.$VR_S >> $VR_T.$VR_G >> "|" >> Str($VR_T.$VR_E) >> "|" >> $VR_T.$VR_K.$VR_N >> $VR_T.$VR_L.$VR_V >> ($VR_T.$VR_T==$VR_T);', '-5|0.5|-0.25|1|255|a|açãob|VERDE|781')
    rows(455, tudo+'\nVOID Fcc_R(REF Int $VR_X, REF Str $VR_Y) :: $VR_X+=2; $VR_Y=$VR_Y+"c"; ::EFcc', '', [
        ('compostas', 'Tudo $VR_T=NEW Tudo(); $VR_T.$VR_I=7; $VR_T.$VR_I+=3; $VR_T.$VR_I-=1; $VR_T.$VR_I*=4; $VR_T.$VR_I/=5; $VR_T.$VR_I%=4; Psh >> $VR_T.$VR_I;', '3'),
        ('incremento', 'Tudo $VR_T=NEW Tudo(); $VR_T.$VR_I++; $VR_T.$VR_I++; $VR_T.$VR_D--; Psh >> $VR_T.$VR_I >> $VR_T.$VR_D;', '2-1'),
        ('conversao', 'Tudo $VR_T=NEW Tudo(); $VR_T.$VR_D=3; $VR_T.$VR_I=2.9; Psh >> $VR_T.$VR_D >> $VR_T.$VR_I;', '32'),
        ('for-e-indice', 'Tudo $VR_T=NEW Tudo(); Int $VR_A[3]={4,5,6}; FOR $VR_T.$VR_I=0; $VR_T.$VR_I<3; $VR_T.$VR_I++ :: Psh >> $VR_A[$VR_T.$VR_I]; ::EFOR', '456'),
        ('switch', 'Tudo $VR_T=NEW Tudo(); $VR_T.$VR_E=VERDE; SWITCH $VR_T.$VR_E :: CASE VERMELHO :: Psh >> 1; ::ECASE CASE VERDE :: Psh >> 2; ::ECASE ::ESWITCH', '2'),
        ('ref', 'Tudo $VR_T=NEW Tudo(); $VR_T.$VR_S="b"; Fcc_R(REF $VR_T.$VR_I, REF $VR_T.$VR_K.$VR_RUA); Fcc_R(REF $VR_T.$VR_K.$VR_N, REF $VR_T.$VR_S); Psh >> $VR_T.$VR_I >> $VR_T.$VR_K.$VR_RUA >> $VR_T.$VR_K.$VR_N >> $VR_T.$VR_S;', '2c2bc'),
        ('struct-copia', 'Tudo $VR_T=NEW Tudo(); $VR_T.$VR_K.$VR_N=1; Casa $VR_C=$VR_T.$VR_K; $VR_C.$VR_N=2; Psh >> $VR_T.$VR_K.$VR_N; $VR_T.$VR_K=$VR_C; $VR_C.$VR_N=3; Psh >> $VR_T.$VR_K.$VR_N;', '12'),
        ('live-compartilha', 'Tudo $VR_T=NEW Tudo(); Item $VR_L; $VR_T.$VR_L=$VR_L; $VR_L.$VR_V=5; Psh >> $VR_T.$VR_L.$VR_V;', '5'),
        ('vizinhos-preservados', 'Tudo $VR_T=NEW Tudo(); $VR_T.$VR_F=1; $VR_T.$VR_D=2; $VR_T.$VR_B=TRUE; Psh >> $VR_T.$VR_I >> $VR_T.$VR_F >> $VR_T.$VR_D >> $VR_T.$VR_B >> $VR_T.$VR_Y;', '01210')])
    check(455, 'scn', tudo, 'Tudo $VR_T=NEW Tudo(); Scn << $VR_T.$VR_I << $VR_T.$VR_D; Psh >> $VR_T.$VR_I >> "|" >> $VR_T.$VR_D;', '7|0.5', stdin='7 0.5')
    # The underflow mark of each attribute, with 1, 8 and 9 words before the last.
    libs = 'CALL_LIB AKMATH; CALL_LIB AKSOLVER; CALL_LIB AKFLUX;\nSTRUCT Duplo :: Double $VR_X; Double $VR_Y; ::ESTRUCT\n'
    lose = '=Fcc_DERIV("Fcc_IN",0,0.25); '
    for size in (1, 8, 9):
        obj = 'CLASS Obj ::'+''.join(f' PUBLIC Double $VR_A{i};' for i in range(size))+' ::ECLASS'
        last = f'$VR_O.$VR_A{size-1}'
        for key, body, bad in [
            ('ultimo', f'Obj $VR_O=NEW Obj(); {last}{lose}ret $VR_X+{last};', True),
            ('por-outra-variavel', f'Obj $VR_O=NEW Obj(); {last}{lose}Obj $VR_B=$VR_O; ret $VR_X+$VR_B.$VR_A{size-1};', True),
            ('outro-objeto', f'Obj $VR_B=NEW Obj(); $VR_B.$VR_A{size-1}{lose}Obj $VR_O=NEW Obj(); ret $VR_X+{last};', False),
            ('sobrescrito', f'Obj $VR_O=NEW Obj(); {last}{lose}{last}=0; ret $VR_X+{last};', False)]:
            check(455, f'underflow-{key}-de-{size}', libs+obj, 'Psh >> Fcc_NEWTON("Fcc_F",0,1e-8,10);', '' if bad else '0', 'underflow' if bad else None, 2 if bad else 0,
                  'Double Fcc_F(Double $VR_X) :: '+body+' ::EFcc\nDouble Fcc_IN(Double $VR_T) :: ret 1e300*Fcc_EXP($VR_T-800.0)+1e-120; ::EFcc\n')
    for key, read, bad in [('struct', '$VR_D.$VR_Y', True), ('struct-limpa', '$VR_D.$VR_X', False)]:
        check(455, 'underflow-'+key, libs+'CLASS Obj :: PUBLIC Int $VR_I; PUBLIC Duplo $VR_D; ::ECLASS', 'Psh >> Fcc_NEWTON("Fcc_F",0,1e-8,10);', '' if bad else '0', 'underflow' if bad else None, 2 if bad else 0,
              'Double Fcc_F(Double $VR_X) :: Obj $VR_O=NEW Obj(); $VR_O.$VR_D.$VR_Y'+lose+'Duplo $VR_D=$VR_O.$VR_D; ret $VR_X+'+read+'; ::EFcc\nDouble Fcc_IN(Double $VR_T) :: ret 1e300*Fcc_EXP($VR_T-800.0)+1e-120; ::EFcc\n')

    # Isolation between objects.
    rows(456, casa+'CLASS Dono :: PUBLIC Str $VR_NOME; PUBLIC Int $VR_IDADE; PUBLIC Casa $VR_C; PUBLIC Dono $VR_D; ::ECLASS', 'Int Fcc_R(Int $VR_N) :: Dono $VR_A=NEW Dono(); $VR_A.$VR_IDADE=$VR_N; IF $VR_N>1 :: Int $VR_I=Fcc_R($VR_N-1); ret $VR_A.$VR_IDADE*10+$VR_I%10; ::EIF ret 1; ::EFcc\n', [
        ('numeros', 'Dono $VR_A=NEW Dono(); Dono $VR_B=NEW Dono(); $VR_A.$VR_IDADE=1; $VR_B.$VR_IDADE=2; $VR_A.$VR_IDADE++; $VR_A.$VR_IDADE++; Psh >> $VR_A.$VR_IDADE >> $VR_B.$VR_IDADE;', '32'),
        ('textos', 'Dono $VR_A=NEW Dono(); Dono $VR_B=NEW Dono(); $VR_A.$VR_NOME="a"; $VR_B.$VR_NOME=$VR_A.$VR_NOME; $VR_A.$VR_NOME=$VR_A.$VR_NOME+"x"; Psh >> $VR_A.$VR_NOME >> "|" >> $VR_B.$VR_NOME;', 'ax|a'),
        ('structs', 'Dono $VR_A=NEW Dono(); Dono $VR_B=NEW Dono(); $VR_A.$VR_C.$VR_N=1; $VR_B.$VR_C=$VR_A.$VR_C; $VR_A.$VR_C.$VR_N=2; $VR_A.$VR_C.$VR_RUA="r"; Psh >> $VR_A.$VR_C.$VR_N >> $VR_B.$VR_C.$VR_N >> "[" >> $VR_B.$VR_C.$VR_RUA >> "]";', '21[]'),
        ('referencias', 'Dono $VR_A=NEW Dono(); Dono $VR_B=NEW Dono(); $VR_A.$VR_D=$VR_B; Psh >> ($VR_A.$VR_D==$VR_B) >> ($VR_B.$VR_D==NULL);', '11'),
        ('duas-variaveis-e-um-terceiro', 'Dono $VR_A=NEW Dono(); Dono $VR_B=$VR_A; Dono $VR_C=NEW Dono(); $VR_B.$VR_IDADE=5; $VR_B=$VR_C; $VR_B.$VR_IDADE=6; Psh >> $VR_A.$VR_IDADE >> $VR_C.$VR_IDADE;', '56'),
        ('por-chamada', 'Psh >> Fcc_R(3);', '31')])

    # Identity and shared references.
    helper = ('VOID Fcc_MUDA(Pessoa $VR_P) :: $VR_P.$VR_IDADE++; ::EFcc\nVOID Fcc_LOCAL(Pessoa $VR_P) :: $VR_P=NEW Pessoa(); $VR_P.$VR_IDADE=99; ::EFcc\n'
              'VOID Fcc_TROCA(REF Pessoa $VR_P) :: $VR_P=NEW Pessoa(); $VR_P.$VR_IDADE=99; ::EFcc\nPessoa Fcc_ECO(Pessoa $VR_P) :: ret $VR_P; ::EFcc\n'
              'Int Fcc_IGUAL(Pessoa $VR_P, Pessoa $VR_Q) :: ret $VR_P==$VR_Q; ::EFcc\nPessoa Fcc_USA(Acao $VR_F, Pessoa $VR_P) :: ret $VR_F($VR_P); ::EFcc\n'
              'Int Fcc_ZERA(REF Pessoa $VR_P) :: $VR_P=NEW Pessoa(); ret 7; ::EFcc\n')
    new = 'Pessoa $VR_A=NEW Pessoa(); '
    rows(457, pessoa+'\nFBACK Pessoa Acao(Pessoa $VR_P);', helper, [
        ('compartilha-nos-dois-sentidos', new+'Pessoa $VR_B=$VR_A; $VR_A.$VR_IDADE=1; Psh >> $VR_B.$VR_IDADE; $VR_B.$VR_IDADE=2; Psh >> $VR_A.$VR_IDADE;', '12'),
        ('igual-e-diferente', new+'Pessoa $VR_B=$VR_A; Pessoa $VR_C=NEW Pessoa(); Psh >> ($VR_A==$VR_B) >> ($VR_A!=$VR_B) >> ($VR_A==$VR_C) >> ($VR_A!=$VR_C);', '1001'),
        ('conteudo-igual-e-distintos', new+'Pessoa $VR_B=NEW Pessoa(); $VR_A.$VR_NOME="a"; $VR_B.$VR_NOME="a"; Psh >> ($VR_A==$VR_B) >> ($VR_A.$VR_NOME==$VR_B.$VR_NOME);', '01'),
        ('troca', new+'Pessoa $VR_B=NEW Pessoa(); $VR_A.$VR_IDADE=1; $VR_B.$VR_IDADE=2; Pessoa $VR_T=$VR_A; $VR_A=$VR_B; $VR_B=$VR_T; Psh >> $VR_A.$VR_IDADE >> $VR_B.$VR_IDADE;', '21'),
        ('autoatribuicao', new+'$VR_A.$VR_IDADE=5; $VR_A=$VR_A; Psh >> $VR_A.$VR_IDADE;', '5'),
        ('parametro-compartilha', new+'Fcc_MUDA($VR_A); Fcc_MUDA($VR_A); Psh >> $VR_A.$VR_IDADE;', '2'),
        ('parametro-e-copia-da-referencia', new+'Fcc_LOCAL($VR_A); Psh >> $VR_A.$VR_IDADE;', '0'),
        ('ref-troca-a-variavel', new+'Pessoa $VR_B=$VR_A; Fcc_TROCA(REF $VR_A); Psh >> $VR_A.$VR_IDADE >> $VR_B.$VR_IDADE >> ($VR_A==$VR_B);', '9900'),
        ('retorno-mantem-identidade', new+'Pessoa $VR_B=Fcc_ECO(Fcc_ECO($VR_A)); Psh >> ($VR_A==$VR_B) >> Fcc_IGUAL($VR_A,$VR_B) >> Fcc_IGUAL($VR_A,NEW Pessoa());', '110'),
        ('fback', new+'Psh >> (Fcc_USA(Fcc_ECO,$VR_A)==$VR_A);', '1'),
        ('retorno-descartado', new+'$VR_A.$VR_IDADE=3; Fcc_ECO($VR_A); Psh >> $VR_A.$VR_IDADE;', '3'),
        ('destino-escolhido-antes', new+'Pessoa $VR_B=$VR_A; $VR_A.$VR_IDADE=Fcc_ZERA(REF $VR_A); Psh >> $VR_A.$VR_IDADE >> $VR_B.$VR_IDADE;', '07')])
    check(457, 'em-atributo-e-variavel', no, 'No $VR_A=NEW No(); No $VR_B=NEW No(); $VR_A.$VR_P=$VR_B; $VR_B.$VR_V=4; Psh >> $VR_A.$VR_P.$VR_V >> ($VR_A.$VR_P==$VR_B) >> ($VR_A.$VR_P!=$VR_A);', '411')

    # NULL.
    rows(458, no, 'No Fcc_N() :: ret NULL; ::EFcc\nInt Fcc_VAZIO(No $VR_A) :: ret $VR_A==NULL; ::EFcc\n', [
        ('declaracao-sem-valor', 'No $VR_A; Psh >> ($VR_A==NULL) >> (NULL!=$VR_A);', '10'),
        ('declaracao-com-null', 'No $VR_A=NULL; No $VR_B; Psh >> ($VR_A==$VR_B);', '1'),
        ('atributo-comeca-null', 'No $VR_A=NEW No(); Psh >> ($VR_A.$VR_P==NULL);', '1'),
        ('laco-volta-a-null', 'Int $VR_I; FOR $VR_I=0; $VR_I<2; $VR_I++ :: No $VR_A; Psh >> ($VR_A==NULL); $VR_A=NEW No(); ::EFOR', '11'),
        ('declaracao-nao-executada', 'Int $VR_I; IF $VR_I==1 :: No $VR_A=NEW No(); ::EIF Psh >> ($VR_A==NULL);', '1'),
        ('nao-afeta-as-outras', 'No $VR_A=NEW No(); No $VR_B=$VR_A; $VR_A.$VR_V=3; $VR_A=NULL; Psh >> ($VR_A==NULL) >> $VR_B.$VR_V;', '13'),
        ('retorno-e-argumento', 'Psh >> (Fcc_N()==NULL) >> Fcc_VAZIO(NULL) >> Fcc_VAZIO(Fcc_N()) >> Fcc_VAZIO(NEW No());', '1110'),
        ('curto-circuito', 'No $VR_A; Psh >> ($VR_A!=NULL && $VR_A.$VR_V==0);', '0')])
    for key, body, name, out in [
        ('ler', 'No $VR_A;\nPsh >> $VR_A.$VR_V;', '$VR_V', ''), ('gravar', 'No $VR_A;\n$VR_A.$VR_S="x";', '$VR_S', ''),
        ('incrementar', 'No $VR_A;\n$VR_A.$VR_V++;', '$VR_V', ''), ('composta', 'No $VR_A;\n$VR_A.$VR_V+=1;', '$VR_V', ''),
        ('scn', 'No $VR_A;\nScn << $VR_A.$VR_V;', '$VR_V', ''), ('ref', 'No $VR_A;\nFcc_R(REF $VR_A.$VR_V);', '$VR_V', ''),
        ('meio-do-caminho', 'No $VR_A=NEW No();\nPsh >> $VR_A.$VR_P.$VR_V;', '$VR_V', ''), ('primeiro-do-caminho', 'No $VR_A;\nPsh >> $VR_A.$VR_P.$VR_V;', '$VR_P', ''),
        ('depois-de-null', 'No $VR_A=NEW No(); $VR_A=NULL;\nPsh >> $VR_A.$VR_V;', '$VR_V', ''),
        ('antes-do-lado-direito', 'No $VR_A;\n$VR_A.$VR_V=Fcc_I();', '$VR_V', ''), ('so-o-lado-direito', 'No $VR_A; No $VR_B=NEW No();\n$VR_B.$VR_V=Fcc_I()+$VR_A.$VR_V;', '$VR_V', 'i')]:
        check(458, 'erro-'+key, no, body, out, 'case.akdl:4: acesso a atributo de objeto NULL: '+name, 2, 'Int Fcc_I() :: Psh >> "i"; ret 1; ::EFcc\nVOID Fcc_R(REF Int $VR_X) :: ::EFcc\n', stdin='1')

    # Incompatible types and refused uses. Lines count from the header, of 5 lines.
    header = no+'\nCLASS Outro :: PUBLIC Int $VR_V; PUBLIC Outro $VR_P; PUBLIC Str $VR_S; ::ECLASS\nSTRUCT Par :: Int $VR_V; ::ESTRUCT\nLIVE STRUCT Item :: Int $VR_V; ::ESTRUCT\nDEFINITION Alias = No;'
    helper = 'No Fcc_N() :: ret NULL; ::EFcc\nVOID Fcc_V(No $VR_P) :: ::EFcc\nVOID Fcc_R(REF No $VR_P) :: ::EFcc'
    a = 'No $VR_A=NEW No(); '
    operator, types = 'operador incompativel com tipos', 'tipos incompativeis: esperado {}, recebido {}'.format
    for key, body, message in [
        ('outra-classe', a+'Outro $VR_B=$VR_A;', types('Outro', 'No')), ('new-de-outra-classe', 'No $VR_A=NEW Outro();', types('No', 'Outro')),
        ('atribuir-outra-classe', a+'$VR_A=NEW Outro();', types('No', 'Outro')), ('atributo-de-outra-classe', a+'$VR_A.$VR_P=NEW Outro();', types('No', 'Outro')),
        ('argumento-de-outra-classe', 'Fcc_V(NEW Outro());', types('No', 'Outro')), ('ref-de-outra-classe', 'Outro $VR_B; Fcc_R(REF $VR_B);', types('No', 'Outro')),
        ('live-em-classe', 'Item $VR_L; No $VR_A=$VR_L;', types('No', 'Item')), ('classe-em-live', a+'Item $VR_L=$VR_A;', types('Item', 'No')),
        ('struct-em-classe', 'Par $VR_S; No $VR_A=$VR_S;', types('No', 'Par')), ('classe-em-struct', a+'Par $VR_S=$VR_A;', types('Par', 'No')),
        ('de-int', a+'$VR_A=0;', types('No', 'Int')), ('de-str', a+'$VR_A="a";', types('No', 'Str')), ('para-int', a+'Int $VR_I=$VR_A;', types('Int', 'No')), ('null-em-int', a+'$VR_A.$VR_V=NULL;', types('Int', 'NULL')),
        ('texto-em-int', a+'$VR_A.$VR_V="a";', types('Int', 'Str')), ('por-alias', 'Alias $VR_A=NEW Outro();', types('Alias (No)', 'Outro')),
        ('compara-outra-classe', a+'Psh >> ($VR_A==NEW Outro());', operator), ('compara-live', a+'Item $VR_L; Psh >> ($VR_A==$VR_L);', operator), ('compara-int', a+'Psh >> ($VR_A==0);', operator),
        ('ordem', a+'Psh >> ($VR_A<$VR_A);', operator), ('soma', a+'Psh >> ($VR_A+1);', operator), ('condicao', a+'IF $VR_A :: ::EIF', 'condicao numerica esperada'), ('negacao', a+'Psh >> -$VR_A;', 'operador unario requer numero'),
        ('incremento', a+'$VR_A++;', 'incremento requer numero'), ('scn', a+'Scn << $VR_A;', 'Scn requer variavel numerica ou Char'), ('str', a+'Psh >> Str($VR_A);', 'recebido No'), ('switch', a+'SWITCH $VR_A :: ::ESWITCH', 'SWITCH requer Int ou Char, recebido No'),
        ('array', 'No $VR_A[2]; $VR_A[0]=1;', types('No','Int')), ('const', 'CONST No $VR_A=NULL;', 'CONST requer'), ('declaracao-multipla', 'No $VR_A, $VR_B;', "esperado ';'"),
        ('ref-com-new', 'Fcc_R(REF NEW No());', 'REF requer variavel, campo ou elemento de array, sem expressao'), ('prefixo', 'No A=NEW No();', 'identificador esperado: $VR_'), ('nao-declarada', '$VR_A=NEW No();', 'variavel nao declarada: $VR_A'),
        ('new-sozinho', 'No $VR_A=NEW;', at(7, 'NEW requer uma CLASS, recebido ;')), ('new-de-int', 'Int $VR_A=NEW Int();', at(7, 'NEW requer uma CLASS, recebido Int')), ('new-de-struct', 'Par $VR_A=NEW Par();', at(7, 'NEW requer uma CLASS, recebido Par')),
        ('new-de-live', 'Item $VR_A=NEW Item();', at(7, 'NEW requer uma CLASS, recebido Item')), ('new-de-texto', 'No $VR_A=NEW "No"();', at(7, 'NEW requer uma CLASS, recebido No')), ('new-de-nome-desconhecido', 'No $VR_A=NEW Nada();', at(7, 'NEW requer uma CLASS, recebido Nada')),
        ('new-de-new', 'No $VR_A=NEW NEW No();', at(7, 'NEW requer uma CLASS, recebido NEW')), ('new-sem-parenteses', 'No $VR_A=NEW No;', at(7, 'NEW requer parenteses: NEW No()')),
        ('new-com-argumento', 'No $VR_A=NEW No(1);', "linha 7: esperado ')' (encontrado: 1)"), ('new-em-instrucao', 'NEW Alias();', at(7, 'objeto criado por NEW precisa ser guardado: No')), ('new-em-instrucao-invalido', 'NEW Int();', at(7, 'NEW requer uma CLASS, recebido Int')),
        ('sem-new', 'No $VR_A=No();', at(7, 'nome de CLASS nao e um valor: No; use NEW para criar o objeto')),
        *[('grafia-'+word, f'No $VR_A={word} No();', at(7, f'grafia invalida: {word}; use NEW')) for word in ['new', 'New']], ('grafia-em-instrucao', 'new No();', at(7, 'grafia invalida: new; use NEW')),
        ('atributo-inexistente', a+'Psh >> $VR_A.$VR_Q;', at(7, 'atributo inexistente em No: $VR_Q')), ('atributo-inexistente-no-caminho', a+'$VR_A.$VR_P.$VR_Q=1;', at(7, 'atributo inexistente em No: $VR_Q')),
        ('atributo-do-new', 'Psh >> NEW No().$VR_V;', at(7, 'acesso a atributo requer variavel')), ('atributo-do-new-em-instrucao', 'NEW No().$VR_V=1;', at(7, 'acesso a atributo requer variavel')),
        ('atributo-do-retorno', 'Psh >> Fcc_N().$VR_V;', at(7, 'acesso a atributo requer variavel')), ('atributo-de-parenteses', a+'Psh >> ($VR_A).$VR_V;', at(7, 'acesso a atributo requer variavel')),
        ('atributo-de-atributo-int', a+'Psh >> $VR_A.$VR_V.$VR_V;', 'acesso a campo requer STRUCT, recebido Int'), ('psh', a+'Psh >> $VR_A;', at(7, 'Psh nao imprime objeto de CLASS: No')), ('psh-de-atributo', a+'Psh >> $VR_A.$VR_P;', at(7, 'Psh nao imprime objeto de CLASS: No'))]:
        check(459, key, header, body, error=message, rc=1, helper=helper)
    fields = 'campo de {}STRUCT requer Int, Float, Double, Bool, Byte, Char, Str, ENUM{}, recebido No'.format
    for key, text, message in [
        ('parametro-array', no+'\nVOID Fcc_X(No $VR_P[2]) :: ::EFcc', 'parametro array usa [] sem tamanho'), ('retorno-de-outra-classe', no+'\nCLASS B :: PUBLIC Int $VR_X; ::ECLASS\nNo Fcc_X() :: ret NEW B(); ::EFcc', types('No', 'B')),
        ('retorno-ausente', no+'\nNo Fcc_X() :: ::EFcc', 'retorno No obrigatorio em todos os caminhos'),
        ('campo-de-struct', no+'\nSTRUCT X :: No $VR_P; ::ESTRUCT', fields('', ' ou STRUCT')), ('campo-de-struct-antes-da-classe', 'STRUCT X :: No $VR_P; ::ESTRUCT\n'+no, fields('', ' ou STRUCT')),
        ('campo-de-live', no+'\nLIVE STRUCT X :: No $VR_P; ::ESTRUCT', fields('LIVE ', ', STRUCT, LIVE STRUCT, Matrix ou Vector')), ('campo-de-live-antes-da-classe', 'LIVE STRUCT X :: No $VR_P; ::ESTRUCT\n'+no, fields('LIVE ', ', STRUCT, LIVE STRUCT, Matrix ou Vector')),
        ('fback-antes-da-classe', 'FBACK No X();\n'+no, at(1, 'CLASS precisa ser declarada antes deste uso: No')), ('atributo-array-de-classe', 'CLASS A :: PUBLIC A $VR_A[2]; ::ECLASS', at(1, 'atributo de CLASS nao aceita array')),
        *[('new-reservada-em-'+kind.lower().replace(' ', '-'), text, 'nome de {} invalido ou reservado: NEW'.format('STRUCT' if 'STRUCT' in kind else kind)) for kind, text in [
            ('DEFINITION', 'DEFINITION NEW = Int;'), ('ENUM', 'ENUM NEW :: A ::EENUM'), ('valor de ENUM', 'ENUM E :: NEW ::EENUM'), ('STRUCT', 'STRUCT NEW :: Int $VR_X; ::ESTRUCT'), ('LIVE STRUCT', 'LIVE STRUCT NEW :: Int $VR_X; ::ESTRUCT'),
            ('CLASS', 'CLASS NEW :: PUBLIC Int $VR_X; ::ECLASS'), ('FBACK', 'FBACK Int NEW();')]]]:
        check(459, key, text, error=message, rc=1)

    # Collector. Each object is held only by the place that the name tells.
    fill = 'No Fcc_F(Int $VR_V) :: No $VR_A=NEW No(); $VR_A.$VR_V=$VR_V; $VR_A.$VR_S="n"+Str($VR_V); Fcc_LIXO(); ret $VR_A; ::EFcc\n'
    rows(460, no, lixo+lista+fill+'Int Fcc_DIF(No $VR_A, No $VR_B) :: Fcc_LIXO(); ret $VR_A.$VR_V*10+$VR_B.$VR_V; ::EFcc\nInt Fcc_SOLTA(REF No $VR_A) :: $VR_A=NULL; Fcc_LIXO(); ret 6; ::EFcc\n', [
        ('variavel', 'No $VR_A=Fcc_F(4); Fcc_LIXO(); Psh >> $VR_A.$VR_V >> $VR_A.$VR_S;', '4n4'),
        ('so-por-atributo', 'No $VR_A=NEW No(); $VR_A.$VR_P=Fcc_F(5); Fcc_LIXO(); Psh >> $VR_A.$VR_P.$VR_V >> $VR_A.$VR_P.$VR_S;', '5n5'),
        ('operandos', 'Psh >> (Fcc_F(1)==Fcc_F(2)) >> (Fcc_F(1)!=NULL);', '01'), ('argumentos', 'Psh >> Fcc_DIF(Fcc_F(3),Fcc_F(4));', '34'),
        ('new-como-operando', 'Psh >> (NEW No()==Fcc_F(1)) >> Fcc_DIF(NEW No(),Fcc_F(4));', '04'),
        ('destino-durante-a-chamada', 'No $VR_A=NEW No(); No $VR_B=NEW No(); $VR_B.$VR_P=$VR_A; $VR_A.$VR_V=Fcc_SOLTA(REF $VR_A); Psh >> $VR_B.$VR_P.$VR_V;', '6'),
        ('lista-de-400', 'No $VR_L=Fcc_LISTA(400); Fcc_LIXO(); Psh >> Fcc_SOMA($VR_L);', '79800'),
        ('aponta-para-si', 'No $VR_A=NEW No(); $VR_A.$VR_V=3; $VR_A.$VR_P=$VR_A; Fcc_LIXO(); Psh >> $VR_A.$VR_P.$VR_P.$VR_V;', '3'),
        ('par', 'No $VR_A=NEW No(); No $VR_B=NEW No(); $VR_B.$VR_V=2; $VR_A.$VR_P=$VR_B; $VR_B.$VR_P=$VR_A; $VR_B=NULL; Fcc_LIXO(); Psh >> $VR_A.$VR_P.$VR_V >> ($VR_A.$VR_P.$VR_P==$VR_A);', '21'),
        ('muitos-objetos', 'No $VR_A; Int $VR_I; FOR $VR_I=0; $VR_I<2000; $VR_I++ :: $VR_A=NEW No(); $VR_A.$VR_S="s"+Str($VR_I); ::EFOR Psh >> $VR_A.$VR_S;', 's1999')])
    check(460, 'com-live-e-struct', live.replace('Int $VR_V;', 'Int $VR_V; Str $VR_S;')+'STRUCT Meio :: Item $VR_L; Str $VR_S; ::ESTRUCT\nCLASS A :: PUBLIC Int $VR_N; PUBLIC Meio $VR_M; PUBLIC Item $VR_L; ::ECLASS',
          'A $VR_A=Fcc_A(); Fcc_LIXO(); Psh >> $VR_A.$VR_M.$VR_S >> $VR_A.$VR_M.$VR_L.$VR_S >> $VR_A.$VR_L.$VR_S;', 'm1i1j1',
          helper=lixo+'A Fcc_A() :: A $VR_A=NEW A(); Item $VR_I; Item $VR_J; Int $VR_N=1; $VR_I.$VR_S="i"+Str($VR_N); $VR_J.$VR_S="j"+Str($VR_N); $VR_A.$VR_M.$VR_S="m"+Str($VR_N); $VR_A.$VR_M.$VR_L=$VR_I; $VR_A.$VR_L=$VR_J; ret $VR_A; ::EFcc\n')

    # IMPORT.
    module = 'IMPORT "util.akdl";\n'
    util = no+'\nNo Fcc_NOVO(Int $VR_V) :: No $VR_A=NEW No(); $VR_A.$VR_V=$VR_V; ret $VR_A; ::EFcc\n'
    check(461, 'new-de-classe-importada', module, 'No $VR_A=NEW No(); $VR_A.$VR_V=2; $VR_A.$VR_P=Fcc_NOVO(3); Psh >> $VR_A.$VR_V >> $VR_A.$VR_P.$VR_V;', '23', files={'util.akdl': util})
    check(461, 'por-import-lib', 'IMPORT_LIB "util.akdl";\n', 'No $VR_A=Fcc_NOVO(3); Psh >> $VR_A.$VR_V;', '3', files={'util.akdl': 'LIB UTIL ::\n'+util+'::ELIB\n'})
    check(461, 'atributo-de-classe-importada', module+'CLASS Dono :: PUBLIC No $VR_N; ::ECLASS', 'Dono $VR_D=NEW Dono(); $VR_D.$VR_N=Fcc_NOVO(4); Psh >> $VR_D.$VR_N.$VR_V;', '4', files={'util.akdl': util})
    chain = {'util.akdl': 'IMPORT "c.akdl";\nNo Fcc_U() :: ret NEW No(); ::EFcc\n', 'c.akdl': no+'\n'}
    check(461, 'new-nao-importado-diretamente', module, 'Psh >> (NEW No()==NULL);', error='linha 4: No esta em c.akdl; importe "c.akdl"', rc=1, files=chain)
    check(461, 'retorno-de-classe-nao-importada', module, 'Psh >> (Fcc_U()!=NULL);', '1', files=chain)
    check(461, 'atributo-de-classe-nao-importada', module+'CLASS Dono :: PUBLIC No $VR_N; ::ECLASS', error='linha 2: No esta em c.akdl; importe "c.akdl"', rc=1, files=chain)
    check(461, 'erro-no-modulo', module, error=at(2, 'NEW requer uma CLASS, recebido Int', 'util.akdl'), rc=1, files={'util.akdl': '\nInt Fcc_U() :: ret NEW Int(); ::EFcc\n'})
    check(461, 'null-no-modulo', module, 'Psh >> Fcc_U();', '', 'util.akdl:3: acesso a atributo de objeto NULL: $VR_V', 2, files={'util.akdl': no+'\nInt Fcc_U() :: No $VR_A;\nret $VR_A.$VR_V; ::EFcc\n'})


if __name__ == '__main__':
    folder = Path(sys.argv[1])
    folder.mkdir()

    def save(group, name, source, files=None, **_):
        if not files and len(source) < 2000:
            (folder/f'{group}-{name}.akdl').write_text(source)
    register(save)
