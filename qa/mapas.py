"""Map<K, V> and FOREACH: the third stage of docs/COLECOES.md. Expected values come
from that contract, or from the same operations in Python, never from the compiler."""
import random
import sys
from pathlib import Path

A = ('CLASS A ::\n PUBLIC Int $VR_N;\n PUBLIC Map<Str, A> $VR_F;\n PUBLIC A(Int $VR_X) :: this.$VR_N=$VR_X; ::EFcc\n'
     ' PUBLIC Map<Str, A> Fcc_FILHOS() :: ret this.$VR_F; ::EFcc\n PUBLIC VIRT Int Fcc_V() :: ret this.$VR_N; ::EFcc\n::ECLASS\n'
     'CLASS B EXTENDS A ::\n PUBLIC B(Int $VR_X) :: SUPER($VR_X); ::EFcc\n PUBLIC OVRD Int Fcc_V() :: ret 100+this.$VR_N; ::EFcc\n::ECLASS\n')
SHOW = 'Void Fcc_SHOW(Map<Str, Int> $VR_M) :: FOREACH Str $VR_K IN $VR_M :: Psh >> $VR_K >> $VR_M[$VR_K] >> " "; ::EFOREACH ::EFcc\n'
LAST = '$VR_L.Fcc_ADD(Fcc_N()); FOREACH A $VR_X IN $VR_L :: $VR_T+=$VR_X.$VR_M.Fcc_LEN(); ::EFOREACH $VR_X=NULL; $VR_L.Fcc_CLEAR(); '
CHANGED = 'colecao alterada durante FOREACH'
M = 'Map<Str, Int> $VR_M; '
L = 'List<Int> $VR_L; $VR_L.Fcc_ADD(1); $VR_L.Fcc_ADD(2); $VR_L.Fcc_ADD(3); '


def puts(values, name='$VR_M'):
    return ' '.join(f'{name}["{k}"]={v};' for k, v in values)


def register(case):
    def check(group, name, body, expected='', error=None, rc=0, header='', helper='', **options):
        case(f'GEN{group}', name, source=header+'Int Fcc_MAIN() ::\n'+body+'\nret 0;\n::EFcc\n'+helper,
             expected=None if rc == 1 else expected, compile_error=rc == 1, rc=rc, err=error, **options)

    def refused(name, body, error, **options):
        check(557, name, body, error=error, rc=1, **options)

    def stops(name, body, error, expected='', **options):
        check(557, name, body, expected, error=error, rc=2, **options)

    # Operations
    abc = [('b', 1), ('a', 2), ('c', 3)]
    check(554, 'vazio', M+'Psh >> $VR_M.Fcc_LEN() >> $VR_M.Fcc_HAS("a") >> $VR_M.Fcc_KEYS().Fcc_LEN() >> $VR_M.Fcc_COPY().Fcc_LEN(); Fcc_SHOW($VR_M);', '0000', helper=SHOW)
    check(554, 'ordem-de-insercao', M+puts(abc)+' Fcc_SHOW($VR_M);', 'b1 a2 c3 ', helper=SHOW)
    check(554, 'troca-mantem-o-lugar', M+puts(abc)+' $VR_M["b"]=9; Fcc_SHOW($VR_M); Psh >> $VR_M.Fcc_LEN();', 'b9 a2 c3 3', helper=SHOW)
    check(554, 'volta-no-fim', M+puts(abc)+' Psh >> $VR_M.Fcc_REMOVE("b"); $VR_M["b"]=7; Fcc_SHOW($VR_M);', '1a2 c3 b7 ', helper=SHOW)
    check(554, 'tem', M+puts(abc)+' $VR_M.Fcc_REMOVE("a"); Psh >> $VR_M.Fcc_HAS("a") >> $VR_M.Fcc_HAS("b") >> $VR_M.Fcc_HAS("") >> $VR_M.Fcc_LEN();', '0102')
    check(554, 'limpa-e-reusa', M+puts(abc)+' $VR_M.Fcc_CLEAR(); $VR_M.Fcc_CLEAR(); Psh >> $VR_M.Fcc_HAS("a") >> $VR_M.Fcc_LEN(); $VR_M["z"]=5; Fcc_SHOW($VR_M);', '00z5 ', helper=SHOW)
    check(554, 'compartilha-e-copia', M+puts(abc[:1])+' Map<Str, Int> $VR_O=$VR_M; Map<Str, Int> $VR_C=$VR_M.Fcc_COPY(); $VR_O["x"]=4; $VR_C["b"]=8; Fcc_SHOW($VR_M); Fcc_SHOW($VR_C);', 'b1 x4 b8 ', helper=SHOW)
    check(554, 'copia-sem-as-removidas', M+puts([(x, 1) for x in 'abcdefghij'])+' '+' '.join(f'$VR_M.Fcc_REMOVE("{x}");' for x in 'abcdefg')+' Map<Str, Int> $VR_C=$VR_M.Fcc_COPY(); $VR_C["a"]=2; $VR_C["k"]=3; Fcc_SHOW($VR_C); Fcc_SHOW($VR_M);', 'h1 i1 j1 a2 k3 h1 i1 j1 ', helper=SHOW)
    check(554, 'chaves', M+puts(abc)+' List<Str> $VR_K=$VR_M.Fcc_KEYS(); $VR_K.Fcc_SORT(); $VR_K.Fcc_ADD("w"); Psh >> $VR_K[0] >> $VR_K[1] >> $VR_K[2] >> $VR_M.Fcc_LEN();', 'abc3')
    check(554, 'atribuicoes', M+puts([('a', 5), ('b', 20)])+' $VR_M["b"]+=$VR_M["a"]; $VR_M["b"]-=1; $VR_M["b"]*=2; $VR_M["b"]/=3; $VR_M["b"]%=9; $VR_M["a"]++; $VR_M["a"]++; $VR_M["a"]--; Fcc_SHOW($VR_M);', 'a6 b7 ', helper=SHOW)
    check(554, 'chave-uma-vez', M+puts([('x', 2)])+' $VR_M[Fcc_T("x")]+=3; $VR_M[Fcc_T("y")]=1; Fcc_SHOW($VR_M);', '**x5 y1 ', helper=SHOW+'Str Fcc_T(Str $VR_X) :: Psh >> "*"; ret $VR_X; ::EFcc\n')
    check(554, 'chave-calculada', M+'$VR_M["a"+"b"]=1; Psh >> $VR_M["ab"] >> $VR_M.Fcc_HAS("a"+Str(\'b\'));', '11')
    check(554, 'chave-vazia-e-unicode', M+puts([('', 1), ('ação', 2), ('😀', 3)])+' Psh >> $VR_M[""] >> $VR_M["ação"] >> $VR_M["😀"];', '123')
    check(554, 'valor-muda-o-mapa', M+puts([('a', 1)])+' $VR_M["a"]=Fcc_E($VR_M); $VR_M["n"]=Fcc_E($VR_M); $VR_M["a"]+=Fcc_E($VR_M); Psh >> $VR_M["a"] >> " " >> $VR_M["n"] >> " " >> $VR_M.Fcc_LEN();', '2 1 1002',
          helper='Int Fcc_E(Map<Str, Int> $VR_X) :: Int $VR_I; FOR $VR_I=0; $VR_I<1000; $VR_I++ :: $VR_X[Str($VR_I)]=0; ::EFOR ret 1; ::EFcc\n')
    check(554, 'valor-remove-a-chave', M+puts([('a', 4), ('b', 5)])+' $VR_M["a"]=$VR_M.Fcc_REMOVE("a")*2; $VR_M["b"]+=$VR_M.Fcc_REMOVE("b"); Fcc_SHOW($VR_M);', 'a8 b10 ', helper=SHOW)
    check(554, 'laco-recria', 'Int $VR_I; FOR $VR_I=0; $VR_I<3; $VR_I++ :: Map<Int, Int> $VR_M; $VR_M[$VR_I]=1; Psh >> $VR_M.Fcc_LEN(); ::EFOR', '111')
    check(554, 'leitura-do-terminal', M+puts([('a', 1)])+' Scn << $VR_M["a"] << $VR_M["n"]; Fcc_SHOW($VR_M);', 'a7 n8 ', helper=SHOW, stdin='7 8\n')
    check(554, 'conta-palavras', M+'List<Str> $VR_P; '+' '.join(f'$VR_P.Fcc_ADD("{x}");' for x in 'o rato roeu o rato e o rei'.split())+' FOREACH Str $VR_X IN $VR_P :: IF !$VR_M.Fcc_HAS($VR_X) :: $VR_M[$VR_X]=0; ::EIF $VR_M[$VR_X]++; ::EFOREACH Fcc_SHOW($VR_M);', 'o3 rato2 roeu1 e1 rei1 ', helper=SHOW)
    check(554, 'rebate-remocoes', M+'Int $VR_I; FOR $VR_I=0; $VR_I<5000; $VR_I++ :: $VR_M[Str($VR_I)]=$VR_I; IF $VR_I>2 :: $VR_M.Fcc_REMOVE(Str($VR_I-3)); ::EIF ::EFOR Fcc_SHOW($VR_M);', '49974997 49984998 49994999 ', helper=SHOW)

    # Types of keys and values, and where a Map fits
    check(555, 'int', 'Map<Int, Str> $VR_M; $VR_M[0-1]="n"; $VR_M[9223372036854775807]="g"; $VR_M[0]="z"; Psh >> $VR_M[0-1] >> $VR_M[9223372036854775807] >> $VR_M[0] >> $VR_M.Fcc_HAS(1);', 'ngz0')
    check(555, 'char-byte-bool', "Map<Char, Byte> $VR_C; $VR_C['ç']=Byte(200); Map<Byte, Char> $VR_B; $VR_B[Byte(255)]='漢'; Map<Bool, Bool> $VR_L; $VR_L[TRUE]=FALSE; $VR_L[1==2]=TRUE; Psh >> $VR_C['ç'] >> $VR_B[Byte(255)] >> $VR_L[TRUE] >> $VR_L[FALSE];", '200漢01')
    check(555, 'enum', 'Map<Cor, Cor> $VR_M; $VR_M[AZUL]=RUBRO; $VR_M[RUBRO]=AZUL; Psh >> Str($VR_M[AZUL]) >> Str($VR_M[RUBRO]); FOREACH Cor $VR_C IN $VR_M :: Psh >> Str($VR_C); ::EFOREACH', 'RUBROAZULAZULRUBRO', header='ENUM Cor :: RUBRO, AZUL ::EENUM\n')
    check(555, 'double-float', 'Map<Str, Double> $VR_M; $VR_M["a"]=1; $VR_M["a"]/=4; Map<Str, Float> $VR_F; $VR_F["a"]=0.1; Float $VR_X=0.1; Psh >> $VR_M["a"] >> ($VR_F["a"]==$VR_X);', '0.251')
    check(555, 'objetos', 'Map<Str, A> $VR_M; $VR_M["a"]=NEW A(1); $VR_M["b"]=NEW B(2); $VR_M["a"].$VR_N+=4; $VR_M["a"].$VR_F["x"]=$VR_M["b"]; $VR_M["a"].$VR_F["x"].$VR_N++; $VR_M["n"]=NULL; Psh >> $VR_M["a"].Fcc_V() >> $VR_M["b"].Fcc_V() >> $VR_M["a"].Fcc_FILHOS().Fcc_LEN() >> ($VR_M["n"]==NULL) >> $VR_M.Fcc_REMOVE("b").Fcc_V();', '510311103', header=A)
    check(555, 'live-struct', 'Map<Int, No> $VR_M; No $VR_N; $VR_N.$VR_X=4; $VR_M[1]=$VR_N; $VR_M[1].$VR_X+=1; Psh >> $VR_N.$VR_X >> ($VR_M[1]==$VR_N);', '51', header='LIVE STRUCT No :: Int $VR_X; ::ESTRUCT\n')
    check(555, 'interface', 'Map<Str, I> $VR_M; $VR_M["c"]=NEW C(); Psh >> $VR_M["c"].Fcc_V();', '8', header='INTF I :: Int Fcc_V(); ::EINTF\nCLASS C IMPL I :: PUBLIC Int Fcc_V() :: ret 8; ::EFcc ::ECLASS\n')
    check(555, 'retorno-parametro-e-ref', 'Map<Str, Int> $VR_M=Fcc_FAZ(3); Fcc_SHOW($VR_M); Fcc_X($VR_M); Fcc_SHOW($VR_M); Fcc_R(REF $VR_M); Fcc_SHOW($VR_M); Psh >> Fcc_FAZ(2).Fcc_KEYS().Fcc_LEN();', '00 11 22 00 11 22 x5 r6 2',
          helper=SHOW+'Map<Str, Int> Fcc_FAZ(Int $VR_N) :: Map<Str, Int> $VR_M; Int $VR_I; FOR $VR_I=0; $VR_I<$VR_N; $VR_I++ :: $VR_M[Str($VR_I)]=$VR_I; ::EFOR ret $VR_M; ::EFcc\nVoid Fcc_X(Map<Str, Int> $VR_A) :: Map<Str, Int> $VR_B; $VR_A["x"]=5; $VR_A=$VR_B; ::EFcc\nVoid Fcc_R(REF Map<Str, Int> $VR_A) :: Map<Str, Int> $VR_B; $VR_B["r"]=6; $VR_A=$VR_B; ::EFcc\n')
    check(555, 'membro-static', 'X.$VR_G["a"]=1; X.$VR_G["a"]+=4; X.$VR_G["a"]++; X.$VR_A[1]=NEW A(1); X.$VR_A[1].$VR_N=7; Psh >> X.$VR_G["a"] >> X.$VR_G.Fcc_LEN() >> X.$VR_A[1].Fcc_V() >> X.Fcc_S().Fcc_LEN();', '6171',
          header=A+'CLASS X :: PUBLIC STATIC Map<Str, Int> $VR_G; PUBLIC STATIC Map<Int, A> $VR_A; PUBLIC STATIC Map<Str, Int> Fcc_S() :: ret X.$VR_G; ::EFcc ::ECLASS\n')
    check(555, 'campos', 'S $VR_S; $VR_S.$VR_M["q"]=1; S $VR_T=$VR_S; $VR_T.$VR_M["r"]=2; H $VR_H; $VR_H.$VR_S.$VR_M["k"]=3; K $VR_K=NEW K(); $VR_K.$VR_S.$VR_M["m"]=4; $VR_K.$VR_Z[1]=5; Psh >> $VR_S.$VR_M.Fcc_LEN() >> $VR_H.$VR_S.$VR_M["k"] >> $VR_K.$VR_S.$VR_M["m"] >> $VR_K.$VR_Z[1];', '2345',
          header='STRUCT S :: Int $VR_A; Map<Str, Int> $VR_M; ::ESTRUCT\nLIVE STRUCT H :: Int $VR_A; S $VR_S; ::ESTRUCT\nCLASS J :: PUBLIC Int $VR_A; PUBLIC Map<Int, Int> $VR_Z; ::ECLASS\nCLASS K EXTENDS J :: PUBLIC Int $VR_B; PUBLIC S $VR_S; ::ECLASS\n')
    check(555, 'sobrecarga-e-interface', 'I $VR_X=NEW C(); C $VR_C=NEW C(); Psh >> $VR_X.Fcc_M(2).Fcc_LEN() >> $VR_C.Fcc_L().Fcc_LEN() >> $VR_C.Fcc_L(1).Fcc_LEN();', '101',
          header='INTF I :: Map<Int, Int> Fcc_M(Int $VR_N); ::EINTF\nCLASS C IMPL I ::\n PUBLIC Map<Int, Int> Fcc_M(Int $VR_N) :: Map<Int, Int> $VR_M; $VR_M[$VR_N]=1; ret $VR_M; ::EFcc\n PUBLIC Map<Int, Int> Fcc_L() :: Map<Int, Int> $VR_M; ret $VR_M; ::EFcc\n PUBLIC Map<Int, Int> Fcc_L(Int $VR_N) :: Map<Int, Int> $VR_M; $VR_M[$VR_N]=1; ret $VR_M; ::EFcc\n::ECLASS\n')
    check(555, 'definition-e-fback', 'Precos $VR_M; $VR_M["a"]=3; Fcc_USA(Fcc_DOBRA,$VR_M); Psh >> $VR_M["a"];', '6', header='DEFINITION Precos = Map<Str, Int>;\nFBACK Void Acao(Map<Str, Int> $VR_M);\n',
          helper='Void Fcc_DOBRA(Precos $VR_M) :: $VR_M["a"]*=2; ::EFcc\nVoid Fcc_USA(Acao $VR_F, Precos $VR_M) :: $VR_F($VR_M); ::EFcc\n')
    check(555, 'classe-posterior', 'P $VR_P=NEW P(); $VR_P.$VR_M["a"]=NEW Q(); $VR_P.$VR_M["a"].$VR_X=3; Psh >> $VR_P.$VR_M["a"].$VR_X;', '3', header='CLASS P :: PUBLIC Map<Str, Q> $VR_M; ::ECLASS\nCLASS Q :: PUBLIC Int $VR_X; ::ECLASS\n')
    check(555, 'modulo', 'Map<Str, Ponto> $VR_M=Fcc_PONTOS(); Psh >> $VR_M["p"].$VR_X;', '9', header='IMPORT "m.akdl";\n', files={'m.akdl': b'CLASS Ponto :: PUBLIC Int $VR_X; ::ECLASS\nMap<Str, Ponto> Fcc_PONTOS() :: Map<Str, Ponto> $VR_M; $VR_M["p"]=NEW Ponto(); $VR_M["p"].$VR_X=9; ret $VR_M; ::EFcc\n'})
    # The words are only these where the syntax could not be another.
    check(555, 'nome-de-class', 'Map $VR_X=NEW Map(); $VR_X.$VR_N=3; Map<Int, Map> $VR_M; $VR_M[1]=$VR_X; FOREACH $VR_F=NEW FOREACH(); $VR_F.$VR_N=4; IN $VR_I=NEW IN(); $VR_I.$VR_N=5; Psh >> $VR_M[1].$VR_N >> $VR_F.$VR_N >> $VR_I.$VR_N;', '345',
          header=''.join(f'CLASS {x} :: PUBLIC Int $VR_N; ::ECLASS\n' for x in ('Map', 'FOREACH', 'IN')))
    check(555, 'nome-de-enum', 'E $VR_X=Map; FOREACH Int $VR_I IN Fcc_L() :: Psh >> $VR_I >> Int(FOREACH) >> Int(IN) >> ($VR_X==Map); ::EFOREACH', '7121', header='ENUM E :: Map, FOREACH, IN ::EENUM\n', helper='List<Int> Fcc_L() :: List<Int> $VR_L; $VR_L.Fcc_ADD(7); ret $VR_L; ::EFcc\n')
    check(555, 'nome-de-namespace', 'FOREACH::Fcc_X(); FOREACH::Map::Fcc_X();', 'xy', helper='NAMESPACE FOREACH :: Void Fcc_X() :: Psh >> "x"; ::EFcc NAMESPACE Map :: Void Fcc_X() :: Psh >> "y"; ::EFcc ::ENSPACE ::ENSPACE\n')

    # FOREACH
    check(556, 'itens', L+'FOREACH Int $VR_X IN $VR_L :: Psh >> $VR_X; ::EFOREACH Psh >> "." >> $VR_X;', '123.3')
    check(556, 'vazias', 'List<Int> $VR_L; Map<Int, Int> $VR_M; FOREACH Int $VR_X IN $VR_L :: Psh >> "x"; ::EFOREACH FOREACH Int $VR_X IN $VR_M :: Psh >> "x"; ::EFOREACH Psh >> $VR_X;', '0')
    check(556, 'mesma-variavel-em-seguida', L+'FOREACH Int $VR_X IN $VR_L :: Psh >> $VR_X; ::EFOREACH FOREACH Int $VR_X IN $VR_L :: Psh >> -$VR_X; ::EFOREACH', '123-1-2-3')
    check(556, 'aninhado', L+'FOREACH Int $VR_X IN $VR_L :: FOREACH Int $VR_Y IN $VR_L :: IF $VR_Y>$VR_X :: BREAK; ::EIF Psh >> $VR_X*$VR_Y >> " "; ::EFOREACH ::EFOREACH', '1 2 4 3 6 9 ')
    check(556, 'break-e-continue', L+'FOREACH Int $VR_X IN $VR_L :: IF $VR_X==1 :: CONTINUE; ::EIF Psh >> $VR_X; IF $VR_X==2 :: BREAK; ::EIF ::EFOREACH', '2')
    check(556, 'ret-no-meio', L+'Psh >> Fcc_P($VR_L,2) >> Fcc_P($VR_L,9);', '1-1', helper='Int Fcc_P(List<Int> $VR_L, Int $VR_Q) :: Int $VR_I=0; FOREACH Int $VR_X IN $VR_L :: IF $VR_X==$VR_Q :: ret $VR_I; ::EIF $VR_I++; ::EFOREACH ret 0-1; ::EFcc\n')
    check(556, 'converte-como-atribuicao', L+"FOREACH Double $VR_X IN $VR_L :: Psh >> $VR_X/2 >> \" \"; ::EFOREACH", '0.5 1 1.5 ')
    check(556, 'colecao-uma-vez', 'FOREACH Int $VR_X IN Fcc_L() :: Psh >> $VR_X; ::EFOREACH', '*12', helper='List<Int> Fcc_L() :: Psh >> "*"; List<Int> $VR_L; $VR_L.Fcc_ADD(1); $VR_L.Fcc_ADD(2); ret $VR_L; ::EFcc\n')
    check(556, 'variavel-e-copia', L+'FOREACH Int $VR_X IN $VR_L :: $VR_X=$VR_X*10; Psh >> $VR_X; ::EFOREACH Psh >> $VR_L[0]; $VR_L=$VR_L.Fcc_COPY();', '1020301')
    check(556, 'troca-a-variavel-da-colecao', L+'FOREACH Int $VR_X IN $VR_L :: List<Int> $VR_V; $VR_L=$VR_V; Psh >> $VR_X; ::EFOREACH Psh >> $VR_L.Fcc_LEN();', '1230')
    check(556, 'troca-itens-e-ordena', L+'FOREACH Int $VR_X IN $VR_L :: $VR_L[2]=0; $VR_L.Fcc_SORT(); Psh >> $VR_X; ::EFOREACH', '111')
    check(556, 'troca-valores', M+puts(abc)+' FOREACH Str $VR_K IN $VR_M :: $VR_M[$VR_K]*=2; ::EFOREACH Fcc_SHOW($VR_M);', 'b2 a4 c6 ', helper=SHOW)
    check(556, 'pula-removidas', M+puts(abc)+' $VR_M.Fcc_REMOVE("c"); $VR_M.Fcc_REMOVE("b"); Fcc_SHOW($VR_M);', 'a2 ', helper=SHOW)
    check(556, 'muda-e-sai', L+'FOREACH Int $VR_X IN $VR_L :: IF $VR_X==2 :: $VR_L.Fcc_REMOVE(1); BREAK; ::EIF ::EFOREACH Psh >> $VR_L.Fcc_LEN();', '2')
    check(556, 'remove-pelas-chaves', M+puts(abc)+' FOREACH Str $VR_K IN $VR_M.Fcc_KEYS() :: IF $VR_M[$VR_K]>1 :: $VR_M.Fcc_REMOVE($VR_K); ::EIF ::EFOREACH Fcc_SHOW($VR_M);', 'b1 ', helper=SHOW)
    check(556, 'objetos', 'List<A> $VR_L; $VR_L.Fcc_ADD(NEW A(1)); $VR_L.Fcc_ADD(NEW B(2)); FOREACH A $VR_X IN $VR_L :: $VR_X.$VR_N++; Psh >> $VR_X.Fcc_V() >> " "; ::EFOREACH Psh >> $VR_L[0].$VR_N;', '2 103 2', header=A)
    check(556, 'atributo-e-static', 'A $VR_X=NEW A(1); $VR_X.$VR_F["k"]=$VR_X; FOREACH Str $VR_K IN $VR_X.$VR_F :: Psh >> $VR_K; ::EFOREACH X.$VR_G.Fcc_ADD(4); FOREACH Int $VR_N IN X.$VR_G :: Psh >> $VR_N; ::EFOREACH', 'k4', header=A+'CLASS X :: PUBLIC STATIC List<Int> $VR_G; ::ECLASS\n')
    check(556, 'recursivo', 'A $VR_R=NEW A(1); $VR_R.$VR_F["a"]=NEW A(2); $VR_R.$VR_F["b"]=NEW B(3); $VR_R.$VR_F["a"].$VR_F["c"]=NEW A(4); Psh >> Fcc_S($VR_R);', '10', header=A, helper='Int Fcc_S(A $VR_X) :: Int $VR_T=$VR_X.$VR_N; FOREACH Str $VR_K IN $VR_X.$VR_F :: $VR_T+=Fcc_S($VR_X.$VR_F[$VR_K]); ::EFOREACH ret $VR_T; ::EFcc\n')
    check(556, 'try-dentro-e-fora', L+'TRY :: FOREACH Int $VR_X IN $VR_L :: TRY :: IF $VR_X==2 :: CONTINUE; ::EIF Psh >> 6/($VR_X-1); ::ETRY CATCH Error $VR_E :: Psh >> "e"; ::ECATCH IF $VR_X==3 :: THROW "fim"; ::EIF ::EFOREACH ::ETRY CATCH Error $VR_E :: Psh >> $VR_E.$VR_MESSAGE; ::ECATCH', 'e3fim')
    check(556, 'captura-a-mudanca', L+'TRY :: FOREACH Int $VR_X IN $VR_L :: $VR_L.Fcc_CLEAR(); ::EFOREACH ::ETRY CATCH Error $VR_E :: Psh >> $VR_E.$VR_CODE; ::ECATCH FOREACH Int $VR_X IN $VR_L :: Psh >> "x"; ::EFOREACH', 'R528')
    check(556, 'captura-a-chave', M+'TRY ::\n Psh >> $VR_M["nada"]; ::ETRY CATCH Error $VR_E :: Psh >> $VR_E.$VR_CODE >> $VR_E.$VR_LINE >> $VR_E.$VR_MESSAGE; ::ECATCH', 'R5263chave ausente em Map: nada')
    check(556, 'item-sem-perda-anterior', 'Psh >> Fcc_BISECTION(Fcc_F,0.5,3.0,0.000000001,100);', '0.99999999988358468', header='CALL_LIB AKSOLVER;\n', helper='Double Fcc_F(Double $VR_X) :: List<Double> $VR_L; $VR_L.Fcc_ADD(1.0); $VR_L.Fcc_ADD(0.0); Double $VR_T=0; Double $VR_Z=0; FOREACH Double $VR_K IN $VR_L :: $VR_T+=$VR_K; $VR_Z=$VR_X*1.0e-200*1.0e-200; ::EFOREACH ret $VR_X-$VR_T; ::EFcc\n')
    check(556, 'em-callback', 'Psh >> Fcc_BISECTION(Fcc_F,0.0,3.0,0.000000001,100);', '1.5', header='CALL_LIB AKSOLVER;\n', helper='Double Fcc_F(Double $VR_X) :: Map<Str, Double> $VR_M; $VR_M["x"]=$VR_X; $VR_M["y"]=0-1; $VR_M["y"]-=0.5; Double $VR_T=0; FOREACH Str $VR_K IN $VR_M :: $VR_T+=$VR_M[$VR_K]; ::EFOREACH ret $VR_T; ::EFcc\n')

    # Errors while the program runs
    for name, body in [('le', 'Psh >> $VR_M["ação"];'), ('soma', '$VR_M["ação"]+=1;'), ('incrementa', '$VR_M["ação"]++;'), ('remove', '$VR_M.Fcc_REMOVE("ação");')]:
        stops('ausente-'+name, M+'Psh >> "x";\n'+body, 'case.akdl:3: chave ausente em Map: ação', 'x')
    stops('ausente-depois-de-remover', M+'$VR_M["a"]=1; $VR_M.Fcc_REMOVE("a"); Psh >> $VR_M["a"];', 'chave ausente em Map: a\n')
    stops('valor-remove-a-lida', M+'$VR_M["a"]=1; Psh >> $VR_M["a"] >> $VR_M.Fcc_REMOVE("a") >> $VR_M["a"];', 'chave ausente em Map: a\n', '11')
    for name, ty, key, shown in [('int', 'Int', '0-9', '-9'), ('char', 'Char', "'漢'", '漢'), ('byte', 'Byte', 'Byte(7)', '7'), ('bool', 'Bool', 'TRUE', '1'), ('enum', 'Cor', 'AZUL', '1')]:
        stops('ausente-'+name, f'Map<{ty}, Int> $VR_M; Psh >> $VR_M[{key}];', f'chave ausente em Map: {shown}\n', header='ENUM Cor :: RUBRO, AZUL ::EENUM\n')
    # Cut only between characters: 252 bytes at most and three dots.
    for name, key, shown in [('255', 'a'*255, 'a'*255), ('256', 'a'*256, 'a'*252+'...'), ('dois-bytes', 'a'+'é'*200, 'a'+'é'*125+'...'), ('quatro-bytes', 'ab'+'😀'*90, 'ab'+'😀'*62+'...')]:
        stops('ausente-longa-'+name, M+f'Psh >> $VR_M["{key}"];', f'chave ausente em Map: {shown}\n')
    for name, body in [('len', 'Psh >> $VR_M.Fcc_LEN();'), ('le', 'Psh >> $VR_M["a"];'), ('grava', '$VR_M["a"]=1;'), ('tem', 'Psh >> $VR_M.Fcc_HAS("a");'), ('remove', '$VR_M.Fcc_REMOVE("a");'), ('clear', '$VR_M.Fcc_CLEAR();'),
                       ('keys', '$VR_M.Fcc_KEYS();'), ('copy', '$VR_M.Fcc_COPY();'), ('foreach', 'FOREACH Str $VR_K IN $VR_M :: ::EFOREACH')]:
        stops('nao-criado-'+name, 'IF FALSE :: Map<Str, Int> $VR_M; ::EIF\n'+body, 'case.akdl:3: Map nao inicializado')
    stops('foreach-lista-nao-criada', 'IF FALSE :: List<Int> $VR_L; ::EIF\nFOREACH Int $VR_X IN $VR_L :: ::EFOREACH', 'case.akdl:3: List nao inicializada')
    for name, change in [('add', '$VR_L.Fcc_ADD(1);'), ('insert', '$VR_L.Fcc_INSERT(0,1);'), ('remove', '$VR_L.Fcc_REMOVE(0);'), ('clear', '$VR_L.Fcc_CLEAR();'), ('mesmo-tamanho', '$VR_L.Fcc_ADD(1); $VR_L.Fcc_REMOVE(0);')]:
        stops('muda-lista-'+name, L+f'\nFOREACH Int $VR_X IN $VR_L ::\n Psh >> $VR_X; {change}\n::EFOREACH', 'case.akdl:3: '+CHANGED, '1')
    for name, change in [('novo', '$VR_M["n"]=1;'), ('remove', '$VR_M.Fcc_REMOVE("b");'), ('clear', '$VR_M.Fcc_CLEAR();'), ('mesmo-tamanho', '$VR_M["n"]=1; $VR_M.Fcc_REMOVE("n");')]:
        stops('muda-mapa-'+name, M+puts(abc)+f' FOREACH Str $VR_K IN $VR_M :: Psh >> $VR_K; {change} ::EFOREACH', CHANGED, 'b')
    stops('muda-no-ultimo', L+'FOREACH Int $VR_X IN $VR_L :: Psh >> $VR_X; IF $VR_X==3 :: $VR_L.Fcc_REMOVE(0); ::EIF ::EFOREACH', CHANGED, '123')
    stops('foreach-na-ordenacao', 'X.$VR_G.Fcc_ADD(2); X.$VR_G.Fcc_ADD(1); X.$VR_G.Fcc_SORT(Fcc_C);', 'List nao pode ser usada durante Fcc_SORT', header='CLASS X :: PUBLIC STATIC List<Int> $VR_G; ::ECLASS\n', helper='Int Fcc_C(Int $VR_X, Int $VR_Y) :: FOREACH Int $VR_Q IN X.$VR_G :: ::EFOREACH ret 0; ::EFcc\n')
    root = 'CALL_LIB AKSOLVER;\n'
    for name, body in [('gravacao', '$VR_M[1]=$VR_X*1.0e-200*1.0e-200; ret $VR_M[1]+$VR_X-1;'), ('soma', '$VR_M[1]=0; $VR_M[1]+=$VR_X*1.0e-200*1.0e-200; ret $VR_M[1]+$VR_X-1;'), ('chave', '$VR_M[Int($VR_X*1.0e-200*1.0e-200)]=1; ret $VR_M[0]+$VR_X-2;'), ('tem', 'IF $VR_M.Fcc_HAS(Int($VR_X*1.0e-200*1.0e-200)) :: ret 0; ::EIF ret $VR_X-1;')]:
        stops('underflow-'+name, 'Psh >> Fcc_BISECTION(Fcc_F,0.5,3.0,0.000000001,100);', 'AKSOLVER: underflow em dependencia numerica', header=root, helper=f'Double Fcc_F(Double $VR_X) :: Map<Int, Double> $VR_M; {body} ::EFcc\n')

    # Refused by the compiler
    pair = 'Map requer os tipos da chave e do valor: Map<Str, Int>'
    refused('sem-tipos', 'Map $VR_M;', pair)
    refused('so-a-chave', 'Map<Str> $VR_M;', pair)
    struct = 'STRUCT S :: Int $VR_A; ::ESTRUCT\n'
    for name, ty, shown in [('double', 'Double', 'Double'), ('float', 'Float', 'Float'), ('lista', 'List<Int>', 'List'), ('mapa', 'Map<Int, Int>', 'Map'), ('classe', 'A', 'A'), ('struct', 'S', 'S')]:
        refused('chave-'+name, f'Map<{ty}, Int> $VR_M;', f'Map requer chave Str, Int, Char, Byte, Bool ou ENUM, recebido {shown} ', header=A+struct)
    for name, ty, shown in [('matrix', 'Matrix', 'Matrix'), ('lista', 'List<Int>', 'List'), ('mapa', 'Map<Int, Int>', 'Map'), ('struct', 'S', 'S')]:
        refused('valor-'+name, f'Map<Str, {ty}> $VR_M;', f'Map requer valor Int, Float, Double, Bool, Byte, Char, Str, ENUM, CLASS ou LIVE STRUCT, recebido {shown} ', header=struct)
    refused('lista-de-mapas', 'List<Map<Int, Int>> $VR_L;', 'ENUM, CLASS ou LIVE STRUCT, recebido Map ')
    refused('desconhecido', 'Map<Str, Nada> $VR_M;', 'tipo esperado')
    refused('sem-fechar', 'Map<Str, Int $VR_M;', "esperado '>'")
    refused('sem-virgula', 'Map<Str Int> $VR_M;', "esperado ','")
    for name, body, message in [
            ('chave-tipo', '$VR_M[1]=1;', 'tipos incompativeis: esperado Str, recebido Int'), ('valor-tipo', '$VR_M["a"]="b";', 'tipos incompativeis: esperado Int, recebido Str'),
            ('tem-tipo', 'Psh >> $VR_M.Fcc_HAS(1);', 'tipos incompativeis: esperado Str, recebido Int'), ('remove-tipo', '$VR_M.Fcc_REMOVE(1);', 'tipos incompativeis: esperado Str, recebido Int'),
            ('outro-mapa', 'Map<Str, Str> $VR_O=$VR_M;', 'tipos incompativeis: esperado Map<Str, Str>, recebido Map<Str, Int>'), ('null', '$VR_M=NULL;', 'tipos incompativeis: esperado Map<Str, Int>, recebido NULL'),
            ('psh', 'Psh >> $VR_M;', 'Psh nao imprime Map: Map<Str, Int>'), ('igualdade', 'Psh >> ($VR_M==$VR_M);', 'operador incompativel com tipos'), ('metodo', '$VR_M.Fcc_ADD("a");', 'metodo inexistente em Map<Str, Int>: Fcc_ADD'),
            ('sort', '$VR_M.Fcc_SORT();', 'metodo inexistente em Map<Str, Int>: Fcc_SORT'), ('indice-a-mais', 'Psh >> $VR_M["a"][0];', 'indice a mais para Map<Str, Int>'), ('ref-item', 'Fcc_R(REF $VR_M["a"]);', 'REF nao aceita item de Map'),
            ('argumentos', '$VR_M.Fcc_HAS("a","b");', "esperado ')'"), ('falta-argumento', '$VR_M.Fcc_HAS();', 'expressao numerica esperada'), ('void', 'Int $VR_X=$VR_M.Fcc_CLEAR();', 'chamada Void sem valor'),
            ('for-composto', 'FOR $VR_M["a"]+=1; TRUE; $VR_M["a"]++ :: ::EFOR', 'atribuicao composta invalida na inicializacao de FOR'), ('so-o-item', '$VR_M["a"];', 'atribuicao esperada'), ('new', '$VR_M=NEW Map<Str, Int>();', 'NEW requer uma CLASS, recebido Map<Str, Int>'),
            ('foreach-tipo', 'FOREACH Int $VR_X IN $VR_M :: ::EFOREACH', 'tipos incompativeis: esperado Int, recebido Str'), ('foreach-sem-tipo', 'FOREACH $VR_X IN $VR_M :: ::EFOREACH', 'FOREACH requer Tipo $VR_NOME IN colecao'),
            ('foreach-sem-in', 'FOREACH Str $VR_X OF $VR_M :: ::EFOREACH', 'FOREACH requer Tipo $VR_NOME IN colecao'), ('foreach-vector', 'FOREACH Vector $VT_X IN $VR_M :: ::EFOREACH', 'FOREACH requer Tipo $VR_NOME IN colecao'),
            ('foreach-int', 'FOREACH Int $VR_X IN 3 :: ::EFOREACH', 'FOREACH requer List ou Map, recebido Int'), ('foreach-array', 'Int $VR_A[3]; FOREACH Int $VR_X IN $VR_A :: ::EFOREACH', 'FOREACH requer List ou Map, recebido array'),
            ('foreach-array-dinamico', 'Int $VR_N=3; Int $VR_A[$VR_N]; FOREACH Int $VR_X IN $VR_A :: ::EFOREACH', 'FOREACH requer List ou Map, recebido array'), ('foreach-fechamento', 'FOREACH Str $VR_X IN $VR_M :: ::EFOR', "esperado 'EFOREACH'"),
            ('foreach-repetida', 'Str $VR_X; FOREACH Str $VR_X IN $VR_M :: ::EFOREACH', 'variavel duplicada: $VR_X'), ('foreach-aninhada-igual', 'FOREACH Str $VR_X IN $VR_M :: FOREACH Str $VR_X IN $VR_M :: ::EFOREACH ::EFOREACH', 'variavel duplicada: $VR_X'),
            ('foreach-outro-tipo', 'FOREACH Str $VR_X IN $VR_M :: ::EFOREACH List<Int> $VR_L; FOREACH Int $VR_X IN $VR_L :: ::EFOREACH', 'variavel duplicada: $VR_X'), ('foreach-depois-declarada', 'FOREACH Str $VR_X IN $VR_M :: ::EFOREACH Str $VR_X;', 'variavel duplicada: $VR_X'),
            ('foreach-tipo-desconhecido', 'FOREACH Nada $VR_X IN $VR_M :: ::EFOREACH', 'tipo esperado'), ('foreach-dois-erros', 'FOREACH Str $VR_X IN $VR_M :: $VR_Q=1; ::EFOREACH $VR_W=1;', 'variavel nao declarada: $VR_Q')]:
        refused(name, M+body, message, helper='Void Fcc_R(REF Int $VR_X) :: ::EFcc\n')
    refused('texto-composto', 'Map<Str, Str> $VR_M; $VR_M["a"]+="a";', 'atribuicao composta requer alvo numerico')
    refused('texto-incremento', 'Map<Str, Str> $VR_M; $VR_M["a"]++;', 'incremento requer numero')
    refused('texto-scn', 'Map<Str, Str> $VR_M; Scn << $VR_M["a"];', 'Scn requer variavel numerica ou Char')
    refused('readline', 'File $VR_F; Map<Str, Str> $VR_M; Fcc_READLINE($VR_F,$VR_M["a"]);', 'item de Map nao e aceito aqui; use uma variavel', header='CALL_LIB AKFILE;\n')
    refused('foreach-nao-garante-ret', '', 'retorno List<Int> obrigatorio em todos os caminhos', helper='List<Int> Fcc_L(List<Int> $VR_L) :: FOREACH Int $VR_X IN $VR_L :: ret $VR_L; ::EFOREACH ::EFcc\n')

    # Memory
    check(558, 'so-no-mapa', 'Map<Str, A> $VR_M; Int $VR_I; FOR $VR_I=0; $VR_I<700; $VR_I++ :: A $VR_X=NEW A($VR_I); $VR_X.$VR_F["eu"]=$VR_X; $VR_M["k"+Str($VR_I)]=$VR_X; ::EFOR Int $VR_T=0; FOREACH Str $VR_K IN $VR_M :: $VR_T+=$VR_M[$VR_K].$VR_F["eu"].$VR_N; ::EFOREACH Psh >> $VR_T >> $VR_M.Fcc_HAS("k699");', '2446501', header=A)
    check(558, 'so-a-chave-e-texto', 'Map<Str, Int> $VR_M; Int $VR_I; FOR $VR_I=0; $VR_I<600; $VR_I++ :: $VR_M["c"+Str($VR_I)]=$VR_I; ::EFOR FOR $VR_I=0; $VR_I<600; $VR_I++ :: Str $VR_S="z"+Str($VR_I); ::EFOR Psh >> $VR_M["c0"] >> $VR_M["c599"];', '0599')
    check(558, 'so-o-valor-e-texto', 'Map<Int, Str> $VR_M; Int $VR_I; FOR $VR_I=0; $VR_I<600; $VR_I++ :: $VR_M[$VR_I]="v"+Str($VR_I); ::EFOR FOR $VR_I=0; $VR_I<600; $VR_I++ :: Str $VR_S="z"+Str($VR_I); ::EFOR Psh >> $VR_M[0] >> $VR_M[599];', 'v0v599')
    check(558, 'colecao-so-no-foreach', 'Int $VR_I; FOREACH Str $VR_K IN Fcc_M() :: FOR $VR_I=0; $VR_I<300; $VR_I++ :: Str $VR_S="z"+Str($VR_I); ::EFOR Psh >> $VR_K; ::EFOREACH', 'k0k1k2', helper='Map<Str, Int> Fcc_M() :: Map<Str, Int> $VR_M; Int $VR_I; FOR $VR_I=0; $VR_I<3; $VR_I++ :: $VR_M["k"+Str($VR_I)]=1; ::EFOR ret $VR_M; ::EFcc\n')
    check(558, 'mapas-abandonados', 'Int $VR_J; Int $VR_I; FOR $VR_J=0; $VR_J<60; $VR_J++ :: Map<Int, Int> $VR_M; FOR $VR_I=0; $VR_I<6000; $VR_I++ :: $VR_M[$VR_I]=1; ::EFOR ::EFOR Psh >> $VR_M.Fcc_LEN(); // AKDLANG_MEMORY=2\n', '6000')
    N = 'Map<Int, Int> $VR_M; Int $VR_I; '
    check(558, 'limite', N+'WHILE TRUE :: $VR_M[$VR_I]=1; $VR_I++; ::EWHILE // AKDLANG_MEMORY=1\n', error='limite de memoria de Map excedido', rc=2)
    check(558, 'limite-na-copia', N+'WHILE $VR_I<10000 :: $VR_M[$VR_I]=1; $VR_I++; ::EWHILE Map<Int, Int> $VR_C=$VR_M.Fcc_COPY(); // AKDLANG_MEMORY=1\n', error='limite de memoria de Map excedido', rc=2)
    # The collector runs inside the method, when only it has the new collection.
    check(558, 'coleta-dentro-de-keys', N+'List<Int> $VR_B; WHILE $VR_B.Fcc_LEN()<4096 :: $VR_B.Fcc_ADD(1); ::EWHILE WHILE $VR_I<49152 :: $VR_M[$VR_I]=$VR_I; $VR_I++; ::EWHILE List<Int> $VR_G; '+'$VR_G=$VR_B.Fcc_COPY(); '*3+'$VR_G=$VR_B; List<Int> $VR_K=$VR_M.Fcc_KEYS(); Psh >> $VR_K.Fcc_LEN() >> $VR_K[49151]; // AKDLANG_MEMORY=3\n', '4915249151')
    check(558, 'coleta-dentro-de-copy', N+'WHILE $VR_I<3000 :: $VR_M[$VR_I]=$VR_I; $VR_I++; ::EWHILE Map<Int, Int> $VR_C; '+'$VR_C=$VR_M.Fcc_COPY(); '*30+'Psh >> $VR_C.Fcc_LEN() >> $VR_C[2999]; // AKDLANG_MEMORY=1\n', '30002999')
    # 26,214 entries fit in 1 MiB: these maps cannot double.
    check(558, 'limite-reusa-lugar', N+'WHILE $VR_I<16384 :: $VR_M[$VR_I]=$VR_I; $VR_I++; ::EWHILE WHILE $VR_I<16390 :: $VR_M.Fcc_REMOVE($VR_I-16384); $VR_M[$VR_I]=$VR_I; $VR_I++; ::EWHILE Int $VR_T=0; FOREACH Int $VR_K IN $VR_M :: $VR_T+=$VR_M[$VR_K]-$VR_K+1; ::EFOREACH Psh >> $VR_M.Fcc_LEN() >> " " >> $VR_T >> $VR_M.Fcc_HAS(5) >> $VR_M.Fcc_HAS(6); // AKDLANG_MEMORY=1\n', '16384 1638401')
    check(558, 'limite-sem-lugar', N+'WHILE $VR_I<16384 :: $VR_M[$VR_I]=1; $VR_I++; ::EWHILE Psh >> $VR_M.Fcc_LEN(); $VR_M[$VR_I]=1; // AKDLANG_MEMORY=1\n', '16384', error='limite de memoria de Map excedido', rc=2)
    check(558, 'copia-justa', N+'WHILE $VR_I<28000 :: $VR_M[$VR_I]=$VR_I; $VR_I++; ::EWHILE Map<Int, Int> $VR_C=$VR_M.Fcc_COPY(); $VR_C[$VR_I]=1; Psh >> $VR_C.Fcc_LEN() >> " " >> $VR_C[27999]; // AKDLANG_MEMORY=3\n', '28001 27999')
    check(558, 'laco-solta-a-colecao', N+'Int $VR_T=0; WHILE $VR_I<6000 :: $VR_M[$VR_I]=1; $VR_I++; ::EWHILE '+'FOREACH Int $VR_K IN $VR_M.Fcc_COPY() :: $VR_T++; IF $VR_K==9 :: BREAK; ::EIF ::EFOREACH '*8+'Psh >> $VR_T; // AKDLANG_MEMORY=1\n', '80')
    check(558, 'laco-solta-o-item', 'List<A> $VR_L; Int $VR_T=0; '+LAST*8+'Psh >> $VR_T; // AKDLANG_MEMORY=1\n', '48000', header='CLASS A :: PUBLIC Map<Int, Int> $VR_M; ::ECLASS\n', helper='A Fcc_N() :: A $VR_A=NEW A(); Int $VR_I; FOR $VR_I=0; $VR_I<6000; $VR_I++ :: $VR_A.$VR_M[$VR_I]=1; ::EFOR ret $VR_A; ::EFcc\n')
    check(558, 'remover-devolve-lugar', N+'WHILE $VR_I<200000 :: $VR_M[$VR_I]=1; IF $VR_I>99 :: $VR_M.Fcc_REMOVE($VR_I-100); ::EIF $VR_I++; ::EWHILE Psh >> $VR_M.Fcc_LEN(); // AKDLANG_MEMORY=1\n', '100')
    check(558, 'laco-de-foreach-nao-acumula', L+'Int $VR_I; Int $VR_T=0; FOR $VR_I=0; $VR_I<3000; $VR_I++ :: FOREACH Int $VR_X IN $VR_L.Fcc_COPY() :: $VR_T+=$VR_X; ::EFOREACH ::EFOR Psh >> $VR_T; // AKDLANG_MEMORY=1\n', '18000')

    # The same random operations in Python
    pick = random.Random(20261231)
    kinds = {'Str': ([f'k{i}'+'é'*(i % 9) for i in range(50)], lambda x: f'"{x}"', '$VR_K'),
             'Int': ([pick.randrange(1, 2**62)*pick.choice([1, 256, 65536]) % 2**63 for _ in range(50)], str, '$VR_K'),
             'Char': (list('abcdefghijklmnopqrstuvwxyzçãé漢字😀'), lambda x: f"'{x}'", '$VR_K'),
             'E': ([f'V{i}' for i in range(20)], str, 'Str($VR_K)')}
    for kind, (keys, literal, shown) in kinds.items():
        for number in range(5):
            model, lines, out = {}, [], []
            for _ in range(200):
                key, value, op = pick.choice(keys), pick.randrange(1000), pick.random()
                k = literal(key)
                if op < .45: model[key] = value; lines.append(f'$VR_M[{k}]={value};')
                elif op < .72:
                    if key in model: out.append(f'{model.pop(key)};'); lines.append(f'Psh >> $VR_M.Fcc_REMOVE({k}) >> ";";')
                    else: out.append('R526;'); lines.append(f'TRY :: $VR_M.Fcc_REMOVE({k}); ::ETRY CATCH Error $VR_E :: Psh >> $VR_E.$VR_CODE >> ";"; ::ECATCH')
                elif op < .84: out.append(f'{int(key in model)};'); lines.append(f'Psh >> $VR_M.Fcc_HAS({k}) >> ";";')
                elif op < .85: model.clear(); lines.append('$VR_M.Fcc_CLEAR();')
                elif op < .92 and key in model: model[key] += 7; lines.append(f'$VR_M[{k}]+=7;')
                elif op < .95: lines.append('$VR_M=$VR_M.Fcc_COPY();')
                elif op < .97:
                    out.append(''.join(f'{a}={b},' for a, b in model.items())+f'{len(model)}\n')
                    lines.append(f'FOREACH {kind} $VR_K IN $VR_M :: Psh >> {shown} >> "=" >> $VR_M[$VR_K] >> ","; ::EFOREACH Psh >> $VR_M.Fcc_LEN() \\L;')
            check(559, f'{kind}-{number}', f'Map<{kind}, Int> $VR_M;\n'+'\n'.join(lines)+f'\nFOREACH {kind} $VR_K IN $VR_M.Fcc_KEYS() :: Psh >> {shown} >> ","; ::EFOREACH', ''.join(out)+''.join(f'{x},' for x in model),
                  header='ENUM E :: '+', '.join(kinds['E'][0])+' ::EENUM\n')


if __name__ == '__main__':
    folder = Path(sys.argv[1])
    folder.mkdir()

    def save(group, name, source, files=None, **_):
        if group != 'GEN559' and not files and len(source) < 2600:
            (folder/f'{group}-{name}.akdl').write_text(source, encoding='utf-8')
    register(save)
