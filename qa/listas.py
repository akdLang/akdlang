"""List<T>: the first stage of docs/COLECOES.md. Expected values come from that
contract, or from the same operations in Python, never from the compiler."""
import functools
import random
import sys
from pathlib import Path

A = ('CLASS A ::\n PUBLIC Int $VR_N;\n PUBLIC Str $VR_T;\n PUBLIC List<A> $VR_F;\n PUBLIC A(Int $VR_X, Str $VR_Y) :: this.$VR_N=$VR_X; this.$VR_T=$VR_Y; ::EFcc\n'
     ' PUBLIC List<A> Fcc_FILHOS() :: ret this.$VR_F; ::EFcc\n PUBLIC VIRT Int Fcc_V() :: ret this.$VR_N; ::EFcc\n'
     ' PUBLIC Int Fcc_CMP(A $VR_X, A $VR_Y) :: ret ($VR_X.$VR_N-$VR_Y.$VR_N)*this.$VR_N; ::EFcc\n'
     ' PUBLIC STATIC Int Fcc_DESCE(A $VR_X, A $VR_Y) :: ret $VR_Y.$VR_N-$VR_X.$VR_N; ::EFcc\n::ECLASS\n'
     'CLASS B EXTENDS A ::\n PUBLIC B(Int $VR_X) :: SUPER($VR_X,"b"); ::EFcc\n PUBLIC OVRD Int Fcc_V() :: ret 100+this.$VR_N; ::EFcc\n::ECLASS\n')
SHOW = 'Void Fcc_SHOW(List<Int> $VR_L) :: Int $VR_I; FOR $VR_I=0; $VR_I<$VR_L.Fcc_LEN(); $VR_I++ :: Psh >> $VR_L[$VR_I] >> " "; ::EFOR ::EFcc\n'
SHOWS = SHOW.replace('Int>', 'Str>')
SHOWA = 'Void Fcc_SHOW(List<A> $VR_L) :: Int $VR_I; FOR $VR_I=0; $VR_I<$VR_L.Fcc_LEN(); $VR_I++ :: Psh >> $VR_L[$VR_I].$VR_N >> $VR_L[$VR_I].$VR_T >> " "; ::EFOR ::EFcc\n'
BOUNDS = 'indice de List fora dos limites'


def adds(name, values):
    return ' '.join(f'{name}.Fcc_ADD({v});' for v in values)


def register(case):
    def check(group, name, body, expected='', error=None, rc=0, header='', helper='', **options):
        case(f'GEN{group}', name, source=header+'Int Fcc_MAIN() ::\n'+body+'\nret 0;\n::EFcc\n'+helper,
             expected=None if rc == 1 else expected, compile_error=rc == 1, rc=rc, err=error, **options)

    def refused(name, body, error, **options):
        check(541, name, body, error=error, rc=1, **options)

    def stops(name, body, error, expected='', **options):
        check(541, name, body, expected, error=error, rc=2, **options)

    # Operations
    L = 'List<Int> $VR_L; '
    check(538, 'vazia', L+'Psh >> $VR_L.Fcc_LEN() >> $VR_L.Fcc_FIND(0);', '0-1')
    check(538, 'acrescenta', L+adds('$VR_L', [3, 1, 2])+' Fcc_SHOW($VR_L);', '3 1 2 ', helper=SHOW)
    check(538, 'insere', L+'$VR_L.Fcc_INSERT(0,2); $VR_L.Fcc_INSERT(0,1); $VR_L.Fcc_INSERT(2,4); $VR_L.Fcc_INSERT(2,3); Fcc_SHOW($VR_L);', '1 2 3 4 ', helper=SHOW)
    check(538, 'remove', L+adds('$VR_L', range(5))+' Psh >> $VR_L.Fcc_REMOVE(4) >> $VR_L.Fcc_REMOVE(0) >> ":"; $VR_L.Fcc_REMOVE(1); Fcc_SHOW($VR_L);', '40:1 3 ', helper=SHOW)
    check(538, 'limpa-e-reusa', L+adds('$VR_L', range(9))+' $VR_L.Fcc_CLEAR(); $VR_L.Fcc_ADD(7); Fcc_SHOW($VR_L); $VR_L.Fcc_CLEAR(); $VR_L.Fcc_CLEAR(); Psh >> $VR_L.Fcc_LEN();', '7 0', helper=SHOW)
    check(538, 'procura-a-primeira', L+adds('$VR_L', [5, 6, 5])+' Psh >> $VR_L.Fcc_FIND(5) >> $VR_L.Fcc_FIND(6) >> $VR_L.Fcc_FIND(7);', '01-1')
    check(538, 'copia-independente', L+adds('$VR_L', [1, 2])+' List<Int> $VR_M=$VR_L.Fcc_COPY(); $VR_M[0]=9; $VR_M.Fcc_ADD(3); Fcc_SHOW($VR_L); Fcc_SHOW($VR_M); List<Int> $VR_V; Psh >> $VR_V.Fcc_COPY().Fcc_LEN();', '1 2 9 2 3 0', helper=SHOW)
    check(538, 'compartilha', L+'List<Int> $VR_M=$VR_L; $VR_M.Fcc_ADD(1); $VR_L.Fcc_ADD(2); Fcc_SHOW($VR_L); Fcc_SHOW($VR_M);', '1 2 1 2 ', helper=SHOW)
    check(538, 'atribuicoes', L+adds('$VR_L', [10, 20])+' $VR_L[0]=5; $VR_L[1]+=$VR_L[0]; $VR_L[1]-=1; $VR_L[1]*=2; $VR_L[1]/=3; $VR_L[1]%=9; $VR_L[0]++; $VR_L[0]++; $VR_L[0]--; Fcc_SHOW($VR_L);', '6 7 ', helper=SHOW)
    check(538, 'indice-e-expressao', L+adds('$VR_L', [1, 2, 0])+' $VR_L[$VR_L[1]]=$VR_L[$VR_L[0]]+$VR_L[0]*10; Psh >> $VR_L[2] >> -$VR_L[0]+$VR_L[1]*2;', '123')
    check(538, 'indice-uma-vez', L+adds('$VR_L', [1, 2])+' $VR_L[Fcc_T(1)]+=3; Psh >> $VR_L[1];', '*5', helper='Int Fcc_T(Int $VR_X) :: Psh >> "*"; ret $VR_X; ::EFcc\n')
    check(538, 'valor-aumenta-a-lista', L+'$VR_L.Fcc_ADD(1); $VR_L[0]=Fcc_E($VR_L); $VR_L[0]+=Fcc_E($VR_L); Psh >> $VR_L[0] >> " " >> $VR_L.Fcc_LEN();', '2 2001',
          helper='Int Fcc_E(List<Int> $VR_X) :: Int $VR_I; FOR $VR_I=0; $VR_I<1000; $VR_I++ :: $VR_X.Fcc_ADD(0); ::EFOR ret 1; ::EFcc\n')
    check(538, 'laco-recria', 'Int $VR_I; FOR $VR_I=0; $VR_I<3; $VR_I++ :: List<Int> $VR_L; $VR_L.Fcc_ADD($VR_I); Psh >> $VR_L.Fcc_LEN() >> $VR_L[0]; ::EFOR', '101112')
    check(538, 'pilha-e-fila', L+adds('$VR_L', [1, 2, 3])+' WHILE $VR_L.Fcc_LEN()>1 :: Psh >> $VR_L.Fcc_REMOVE($VR_L.Fcc_LEN()-1) >> $VR_L.Fcc_REMOVE(0); $VR_L.Fcc_ADD(9); IF $VR_L.Fcc_LEN()==2 :: $VR_L.Fcc_REMOVE(1); ::EIF ::EWHILE', '31')
    check(538, 'leitura-do-terminal', L+adds('$VR_L', [1, 2])+' Scn << $VR_L[1] << $VR_L[0]; Fcc_SHOW($VR_L);', '8 7 ', helper=SHOW, stdin='7 8\n')

    # Types of the items
    check(539, 'double', 'List<Double> $VR_L; '+adds('$VR_L', ['1.5', '2', '-0.25'])+' $VR_L[0]/=2; Psh >> $VR_L[0] >> " " >> $VR_L[1]+$VR_L[2] >> " " >> $VR_L.Fcc_FIND(2);', '0.75 1.75 1')
    check(539, 'float', 'List<Float> $VR_L; $VR_L.Fcc_ADD(0.1); Float $VR_X=0.1; Psh >> ($VR_L[0]==$VR_X) >> $VR_L.Fcc_FIND(0.1);', '10')
    check(539, 'zeros', 'List<Double> $VR_L; $VR_L.Fcc_ADD(0.0); Psh >> $VR_L.Fcc_FIND(-0.0);', '0')
    check(539, 'str', 'List<Str> $VR_L; '+adds('$VR_L', ['"ação"', '""', '"b"'])+' $VR_L[1]=$VR_L[0]+$VR_L[2]; Psh >> $VR_L[1] >> $VR_L.Fcc_FIND("a"+"ção") >> $VR_L.Fcc_FIND("");', 'açãob0-1')
    check(539, 'char-byte-bool', "List<Char> $VR_C; $VR_C.Fcc_ADD('ç'); List<Byte> $VR_B; $VR_B.Fcc_ADD(Byte(255)); List<Bool> $VR_L; $VR_L.Fcc_ADD(TRUE); Psh >> $VR_C[0] >> $VR_B[0] >> $VR_L[0] >> $VR_C.Fcc_FIND('ç');", 'ç25510')
    check(539, 'enum', 'List<Cor> $VR_L; '+adds('$VR_L', ['AZUL', 'RUBRO'])+' Psh >> Str($VR_L[0]) >> $VR_L.Fcc_FIND(RUBRO) >> ($VR_L[1]==RUBRO);', 'AZUL11', header='ENUM Cor :: RUBRO, AZUL ::EENUM\n')
    check(539, 'live-struct', 'List<No> $VR_L; No $VR_N; $VR_N.$VR_X=4; $VR_L.Fcc_ADD($VR_N); $VR_L[0].$VR_X+=1; $VR_L.Fcc_ADD(NULL); Psh >> $VR_N.$VR_X >> $VR_L.Fcc_FIND($VR_N) >> ($VR_L[1]==NULL);', '501', header='LIVE STRUCT No :: Int $VR_X; ::ESTRUCT\n')
    check(539, 'objetos', 'List<A> $VR_L; $VR_L.Fcc_ADD(NEW A(1,"a")); $VR_L.Fcc_ADD(NEW B(2)); $VR_L[0].$VR_N+=4; $VR_L[1].$VR_T="z"; A $VR_X=$VR_L[1]; Psh >> $VR_L[0].Fcc_V() >> $VR_L[1].Fcc_V() >> $VR_X.$VR_T >> $VR_L.Fcc_FIND($VR_X) >> $VR_L.Fcc_REMOVE(1).Fcc_V();', '5102z1102', header=A)
    check(539, 'interface', 'List<I> $VR_L; $VR_L.Fcc_ADD(NEW C()); Psh >> $VR_L[0].Fcc_V();', '8', header='INTF I :: Int Fcc_V(); ::EINTF\nCLASS C IMPL I :: PUBLIC Int Fcc_V() :: ret 8; ::EFcc ::ECLASS\n')
    # Where a List fits
    check(539, 'retorno-e-parametro', 'Fcc_SHOW(Fcc_FAZ(4)); Psh >> Fcc_FAZ(3).Fcc_LEN() >> Fcc_FAZ(5).Fcc_COPY().Fcc_REMOVE(4);', '0 1 2 3 34', helper=SHOW+'List<Int> Fcc_FAZ(Int $VR_N) :: List<Int> $VR_L; Int $VR_I; FOR $VR_I=0; $VR_I<$VR_N; $VR_I++ :: $VR_L.Fcc_ADD($VR_I); ::EFOR ret $VR_L; ::EFcc\n')
    check(539, 'ref-troca', L+'$VR_L.Fcc_ADD(1); Fcc_X($VR_L); Fcc_SHOW($VR_L); Fcc_R(REF $VR_L); Fcc_SHOW($VR_L);', '1 5 6 ', helper=SHOW+'Void Fcc_X(List<Int> $VR_A) :: List<Int> $VR_B; $VR_A.Fcc_ADD(5); $VR_A=$VR_B; ::EFcc\nVoid Fcc_R(REF List<Int> $VR_A) :: List<Int> $VR_B; $VR_B.Fcc_ADD(6); $VR_A=$VR_B; ::EFcc\n')
    check(539, 'atributos', 'A $VR_X=NEW A(1,"x"); A $VR_Y=NEW B(2); $VR_X.$VR_F.Fcc_ADD($VR_Y); $VR_Y.$VR_F.Fcc_ADD(NEW A(3,"w")); $VR_X.$VR_F[0].$VR_F[0].$VR_N++; Psh >> $VR_X.$VR_F[0].$VR_F[0].$VR_N >> $VR_X.Fcc_FILHOS().Fcc_LEN() >> $VR_X.$VR_F[0].Fcc_FILHOS().Fcc_REMOVE(0).Fcc_V() >> $VR_Y.$VR_F.Fcc_LEN();', '4140', header=A)
    check(539, 'membro-static', 'X.$VR_G.Fcc_ADD(1); X.$VR_G[0]+=4; X.$VR_G[0]++; X.$VR_A.Fcc_ADD(NEW A(1,"a")); X.$VR_A[0].$VR_N=6; X.$VR_A[0].$VR_F.Fcc_ADD(X.$VR_A[0]); Psh >> X.$VR_G[0] >> X.$VR_G.Fcc_LEN() >> X.$VR_A[0].$VR_F[0].$VR_N >> X.$VR_A[0].Fcc_V(); List<Int> $VR_L; X.$VR_G=$VR_L; Psh >> X.$VR_G.Fcc_LEN();', '61660',
          header=A+'CLASS X :: PUBLIC STATIC List<Int> $VR_G; PUBLIC STATIC List<A> $VR_A; ::ECLASS\n')
    check(539, 'metodos-e-interface', 'I $VR_X=NEW C(); Psh >> $VR_X.Fcc_L(2).Fcc_LEN() >> C.Fcc_S().Fcc_LEN();', '20', header='INTF I :: List<Int> Fcc_L(Int $VR_N); ::EINTF\nCLASS C IMPL I ::\n PUBLIC List<Int> Fcc_L(Int $VR_N) :: List<Int> $VR_L; WHILE $VR_L.Fcc_LEN()<$VR_N :: $VR_L.Fcc_ADD(0); ::EWHILE ret $VR_L; ::EFcc\n PUBLIC STATIC List<Str> Fcc_S() :: List<Str> $VR_L; ret $VR_L; ::EFcc\n::ECLASS\n')
    check(539, 'sobrecarga', 'C $VR_X=NEW C(); Psh >> $VR_X.Fcc_L().Fcc_LEN() >> $VR_X.Fcc_L(1).Fcc_LEN();', '01', header='CLASS C ::\n PUBLIC List<Int> Fcc_L() :: List<Int> $VR_L; ret $VR_L; ::EFcc\n PUBLIC List<Int> Fcc_L(Int $VR_N) :: List<Int> $VR_L; $VR_L.Fcc_ADD($VR_N); ret $VR_L; ::EFcc\n::ECLASS\n')
    check(539, 'campos-de-struct', 'S $VR_S; $VR_S.$VR_L.Fcc_ADD("q"); S $VR_T=$VR_S; $VR_T.$VR_L.Fcc_ADD("r"); Q $VR_Q; $VR_Q.$VR_S.$VR_L.Fcc_ADD("w"); H $VR_H; $VR_H.$VR_Q.$VR_S.$VR_L.Fcc_ADD("k"); K $VR_K=NEW K(); $VR_K.$VR_Q.$VR_S.$VR_L.Fcc_ADD("m"); Psh >> $VR_S.$VR_L.Fcc_LEN() >> $VR_Q.$VR_S.$VR_L[0] >> $VR_H.$VR_Q.$VR_S.$VR_L[0] >> $VR_K.$VR_Q.$VR_S.$VR_L[0] >> $VR_K.$VR_Z.Fcc_LEN();', '2wkm0',
          header='STRUCT S :: Int $VR_A; List<Str> $VR_L; ::ESTRUCT\nSTRUCT Q :: Int $VR_A; S $VR_S; ::ESTRUCT\nLIVE STRUCT H :: Int $VR_A; Q $VR_Q; ::ESTRUCT\nCLASS J :: PUBLIC Int $VR_A; PUBLIC List<Int> $VR_Z; ::ECLASS\nCLASS K EXTENDS J :: PUBLIC Int $VR_B; PUBLIC Q $VR_Q; ::ECLASS\n')
    check(539, 'definition', 'Nomes $VR_L; $VR_L.Fcc_ADD("a"); List<Str> $VR_M=$VR_L; Psh >> $VR_M[0];', 'a', header='DEFINITION Nomes = List<Str>;\n')
    check(539, 'fback', L+'$VR_L.Fcc_ADD(3); Fcc_USA(Fcc_DOBRA,$VR_L); Psh >> $VR_L[0];', '6', header='FBACK Void Acao(List<Int> $VR_L);\n', helper='Void Fcc_DOBRA(List<Int> $VR_L) :: $VR_L[0]*=2; ::EFcc\nVoid Fcc_USA(Acao $VR_F, List<Int> $VR_L) :: $VR_F($VR_L); ::EFcc\n')
    check(539, 'classe-posterior', 'P $VR_P=NEW P(); $VR_P.$VR_L.Fcc_ADD(NEW Q()); $VR_P.$VR_L[0].$VR_X=3; Psh >> $VR_P.$VR_L[0].$VR_X;', '3', header='CLASS P :: PUBLIC List<Q> $VR_L; ::ECLASS\nCLASS Q :: PUBLIC Int $VR_X; ::ECLASS\n')
    check(539, 'modulo', 'List<Ponto> $VR_L=Fcc_PONTOS(); Psh >> $VR_L[1].$VR_X;', '1', header='IMPORT "m.akdl";\n', files={'m.akdl': b'CLASS Ponto :: PUBLIC Int $VR_X; ::ECLASS\nList<Ponto> Fcc_PONTOS() :: List<Ponto> $VR_L; $VR_L.Fcc_ADD(NEW Ponto()); Ponto $VR_P=NEW Ponto(); $VR_P.$VR_X=1; $VR_L.Fcc_ADD($VR_P); ret $VR_L; ::EFcc\n'})
    # The word is only a type before <, so a program that has the name goes on.
    check(539, 'nome-de-class', 'List $VR_X=NEW List(); $VR_X.$VR_N=3; List<Int> $VR_L; $VR_L.Fcc_ADD(4); Psh >> $VR_X.$VR_N >> $VR_L[0];', '34', header='CLASS List :: PUBLIC Int $VR_N; ::ECLASS\n')
    check(539, 'nome-de-enum', 'E $VR_X=List; Psh >> Int($VR_X) >> ($VR_X==List);', '01', header='ENUM E :: List, Map ::EENUM\n')
    check(539, 'nomes-de-funcao', 'Psh >> Fcc_ADD(1,2) >> Fcc_SORT();', '37', helper='Int Fcc_ADD(Int $VR_A, Int $VR_B) :: ret $VR_A+$VR_B; ::EFcc\nInt Fcc_SORT() :: ret 7; ::EFcc\n')

    # Sorting
    values = [5, -3, 9, 5, 0, -7, 2**63-1, -2**63+1, 1]
    check(540, 'int', L+adds('$VR_L', values)+' $VR_L.Fcc_SORT(); Fcc_SHOW($VR_L);', ''.join(f'{x} ' for x in sorted(values)), helper=SHOW)
    words = ['b', 'a', 'ab', '', 'B', 'é', 'z', 'a', '日本', '~']
    check(540, 'str-por-codigo', 'List<Str> $VR_L; '+adds('$VR_L', [f'"{x}"' for x in words])+' $VR_L.Fcc_SORT(); Fcc_SHOW($VR_L);', ''.join(f'{x} ' for x in sorted(words)), helper=SHOWS)
    check(540, 'nan-no-fim', 'List<Double> $VR_L; Double $VR_Z=0; '+adds('$VR_L', ['$VR_Z/$VR_Z', '2', '1/$VR_Z', '$VR_Z/$VR_Z', '-1.5'])+' $VR_L.Fcc_SORT(); Psh >> $VR_L[0] >> $VR_L[1] >> ($VR_L[2]>1000) >> ($VR_L[3]!=$VR_L[3]) >> ($VR_L[4]!=$VR_L[4]);', '-1.52111')
    check(540, 'float', 'List<Float> $VR_L; '+adds('$VR_L', ['0.5', '-1', '0.25'])+' $VR_L.Fcc_SORT(); Psh >> $VR_L[0] >> $VR_L[1] >> $VR_L[2];', '-10.250.5')
    check(540, 'char-e-byte', "List<Char> $VR_L; "+adds('$VR_L', ["'ç'", "'b'", "'a'"])+" $VR_L.Fcc_SORT(); List<Byte> $VR_B; "+adds('$VR_B', ['Byte(200)', 'Byte(3)'])+' $VR_B.Fcc_SORT(); Psh >> $VR_L[0] >> $VR_L[1] >> $VR_L[2] >> $VR_B[0];', 'abç3')
    people = [(30, 'a'), (20, 'b'), (30, 'c'), (10, 'd'), (20, 'e'), (30, 'f')]
    text = lambda rows: ''.join(f'{n}{t} ' for n, t in rows)
    fill = 'List<A> $VR_L; '+adds('$VR_L', [f'NEW A({n},"{t}")' for n, t in people])
    order = 'Int Fcc_ORDEM(A $VR_X, A $VR_Y) :: ret $VR_X.$VR_N-$VR_Y.$VR_N; ::EFcc\n'
    up, down = sorted(people, key=lambda x: x[0]), sorted(people, key=lambda x: -x[0])
    check(540, 'estavel', fill+' $VR_L.Fcc_SORT(Fcc_ORDEM); Fcc_SHOW($VR_L);', text(up), header=A, helper=SHOWA+order)
    check(540, 'static', fill+' $VR_L.Fcc_SORT(A.Fcc_DESCE); Fcc_SHOW($VR_L);', text(down), header=A, helper=SHOWA)
    check(540, 'metodo-de-objeto', fill+' A $VR_D=NEW A(0-2,""); $VR_L.Fcc_SORT($VR_D.Fcc_CMP); Fcc_SHOW($VR_L);', text(down), header=A, helper=SHOWA)
    check(540, 'parametro-fback', fill+' Fcc_O($VR_L,Fcc_ORDEM); Fcc_SHOW($VR_L);', text(up), header=A+'FBACK Int Ordem(A $VR_X, A $VR_Y);\n', helper=SHOWA+order+'Void Fcc_O(List<A> $VR_L, Ordem $VR_F) :: $VR_L.Fcc_SORT($VR_F); ::EFcc\n')
    check(540, 'tudo-igual', fill+' $VR_L.Fcc_SORT(Fcc_Z); Fcc_SHOW($VR_L);', text(people), header=A, helper=SHOWA+'Int Fcc_Z(A $VR_X, A $VR_Y) :: ret 0; ::EFcc\n')
    check(540, 'enum-com-funcao', 'List<Cor> $VR_L; '+adds('$VR_L', ['AZUL', 'RUBRO'])+' $VR_L.Fcc_SORT(Fcc_C); Psh >> Str($VR_L[0]);', 'RUBRO', header='ENUM Cor :: RUBRO, AZUL ::EENUM\n', helper='Int Fcc_C(Cor $VR_X, Cor $VR_Y) :: ret Int($VR_X)-Int($VR_Y); ::EFcc\n')
    check(540, 'comparacao-aloca-e-ordena-outra', 'List<Str> $VR_L; '+adds('$VR_L', [f'"{x}"' for x in 'edcbafg'])+' $VR_L.Fcc_SORT(Fcc_C); Fcc_SHOW($VR_L);', 'g f e d c b a ', helper=SHOWS+'Int Fcc_C(Str $VR_X, Str $VR_Y) :: List<Str> $VR_M; $VR_M.Fcc_ADD($VR_X+"!"); $VR_M.Fcc_ADD($VR_Y+"!"); Int $VR_I; FOR $VR_I=0; $VR_I<20; $VR_I++ :: $VR_M.Fcc_ADD("~"+Str($VR_I)); ::EFOR $VR_M.Fcc_SORT(); IF $VR_M[0]==$VR_X+"!" :: ret 1; ::EIF ret 0-1; ::EFcc\n')
    check(540, 'em-callback', 'Psh >> Fcc_SIMPSON(Fcc_F,0.0,1.0,10);', '1', header='CALL_LIB AKFLUX;\n', helper='Double Fcc_F(Double $VR_X) :: List<Double> $VR_L; $VR_L.Fcc_ADD($VR_X); $VR_L.Fcc_ADD(0-$VR_X); $VR_L[0]*=2; $VR_L.Fcc_SORT(); $VR_L.Fcc_SORT(Fcc_G); ret $VR_L[0]; ::EFcc\nInt Fcc_G(Double $VR_A, Double $VR_B) :: IF $VR_A>$VR_B :: ret 0-1; ::EIF ret 1; ::EFcc\n')
    root = 'CALL_LIB AKSOLVER;\n'
    check(540, 'em-callback-protegido', 'Psh >> Fcc_BISECTION(Fcc_F,0.0,3.0,0.000000001,100);', '1.5', header=root, helper='Double Fcc_F(Double $VR_X) :: List<Double> $VR_L; $VR_L.Fcc_ADD($VR_X); $VR_L.Fcc_ADD(0-1.5); $VR_L.Fcc_SORT(Fcc_G); $VR_L[0]+=$VR_L[1]; ret $VR_L[0]; ::EFcc\nInt Fcc_G(Double $VR_A, Double $VR_B) :: IF $VR_A>$VR_B :: ret 0-1; ::EIF ret 1; ::EFcc\n')

    # The items are only in the list while the function allocates.
    check(540, 'comparacao-coleta-textos-calculados', 'List<Str> $VR_L; Int $VR_I; FOR $VR_I=0; $VR_I<40; $VR_I++ :: $VR_L.Fcc_ADD("item"+Str(50-$VR_I)); ::EFOR $VR_L.Fcc_SORT(Fcc_C); Fcc_SHOW($VR_L);', ''.join(f'item{50-i} ' for i in reversed(range(40))),
          helper=SHOWS+'Int Fcc_C(Str $VR_X, Str $VR_Y) :: Str $VR_S=$VR_X+"abc"+$VR_Y; ret 0-1; ::EFcc\n')

    # Errors while the program runs
    for name, body in [('le-vazia', 'Psh >> $VR_L[0];'), ('grava-vazia', '$VR_L[0]=1;'), ('le-negativo', '$VR_L.Fcc_ADD(1); Psh >> $VR_L[0-1];'), ('grava-no-fim', '$VR_L.Fcc_ADD(1); $VR_L[1]=2;'),
                       ('remove-no-fim', '$VR_L.Fcc_ADD(1); $VR_L.Fcc_REMOVE(1);'), ('remove-negativo', '$VR_L.Fcc_ADD(1); $VR_L.Fcc_REMOVE(0-1);'), ('insere-depois-do-fim', '$VR_L.Fcc_INSERT(1,1);'), ('insere-negativo', '$VR_L.Fcc_INSERT(0-1,1);')]:
        stops(name, L+'Psh >> "x";\n'+body, 'case.akdl:3: '+BOUNDS, 'x')
    stops('valor-encolhe-a-lista', L+'$VR_L.Fcc_ADD(1);\n$VR_L[0]=Fcc_E($VR_L);', BOUNDS, helper='Int Fcc_E(List<Int> $VR_X) :: $VR_X.Fcc_CLEAR(); ret 1; ::EFcc\n')
    for name, body in [('len', 'Psh >> $VR_L.Fcc_LEN();'), ('le', 'Psh >> $VR_L[0];'), ('grava', '$VR_L[0]=1;'), ('add', '$VR_L.Fcc_ADD(1);'), ('sort', '$VR_L.Fcc_SORT();'), ('copy', '$VR_L.Fcc_COPY();')]:
        stops('nao-criada-'+name, 'IF FALSE :: List<Int> $VR_L; ::EIF\n'+body, 'case.akdl:3: List nao inicializada')
    shared = 'CLASS X :: PUBLIC STATIC List<Int> $VR_G; ::ECLASS\n'
    for name, use in [('le', 'ret X.$VR_G[0];'), ('len', 'ret X.$VR_G.Fcc_LEN();'), ('grava', 'X.$VR_G[0]=1; ret 0;'), ('add', 'X.$VR_G.Fcc_ADD(1); ret 0;'), ('clear', 'X.$VR_G.Fcc_CLEAR(); ret 0;'), ('sort', 'X.$VR_G.Fcc_SORT(); ret 0;')]:
        stops('uso-na-ordenacao-'+name, 'X.$VR_G.Fcc_ADD(2); X.$VR_G.Fcc_ADD(1); X.$VR_G.Fcc_SORT(Fcc_C);', 'List nao pode ser usada durante Fcc_SORT', header=shared, helper=f'Int Fcc_C(Int $VR_X, Int $VR_Y) :: {use} ::EFcc\n')
    stops('item-null', 'List<A> $VR_L; $VR_L.Fcc_ADD(NULL);\nPsh >> $VR_L[0].$VR_N;', 'acesso a atributo de objeto NULL: $VR_N', header=A)
    tiny = 'Double Fcc_F(Double $VR_X) :: List<Double> $VR_L; $VR_L.Fcc_ADD($VR_X*1.0e-200*1.0e-200); ret $VR_L[0]+$VR_X-1; ::EFcc\n'
    stops('underflow-nao-se-perde', 'Psh >> Fcc_BISECTION(Fcc_F,0.5,3.0,0.000000001,100);', 'AKSOLVER: underflow em dependencia numerica', header=root, helper=tiny)
    stops('underflow-na-comparacao', 'Psh >> Fcc_BISECTION(Fcc_F,0.5,3.0,0.000000001,100);', 'AKSOLVER: underflow em dependencia numerica', header=root,
          helper='Double Fcc_F(Double $VR_X) :: List<Double> $VR_L; $VR_L.Fcc_ADD(1.0e-200); $VR_L.Fcc_ADD(1.0e-201); $VR_L.Fcc_SORT(Fcc_G); ret $VR_X-1; ::EFcc\nInt Fcc_G(Double $VR_A, Double $VR_B) :: ret Int($VR_A*$VR_B); ::EFcc\n')
    stops('underflow-na-gravacao', 'Psh >> Fcc_BISECTION(Fcc_F,0.5,3.0,0.000000001,100);', 'AKSOLVER: underflow em dependencia numerica', header=root,
          helper='Double Fcc_F(Double $VR_X) :: List<Double> $VR_L; $VR_L.Fcc_ADD(1); $VR_L[0]=$VR_X*1.0e-200*1.0e-200; ret $VR_L[0]+$VR_X-1; ::EFcc\n')
    # The mark stays in the field, or in the cell of the Vector or Matrix, whatever the path to it.
    header = root+'LIVE STRUCT N :: Vector $VT_V; Matrix $VT_M; Double $VR_D; ::ESTRUCT\nCLASS X :: PUBLIC STATIC List<N> $VR_G; ::ECLASS\n'
    for cell in ('$VT_V[0]', '$VT_M[0][1]', '$VR_D'):
        for name, start in (('static', 'X.$VR_G[0]'), ('local', '$VR_L[0]')):
            stops(f'underflow-na-celula-{name}-{cell[4].lower()}', 'Vector $VT_A[2]; Matrix $VT_B[1][2]; N $VR_N; $VR_N.$VT_V=$VT_A; $VR_N.$VT_M=$VT_B; X.$VR_G.Fcc_ADD($VR_N); Psh >> Fcc_BISECTION(Fcc_F,0.5,3.0,0.000000001,100);', 'AKSOLVER: underflow na amostra', header=header,
                  helper=f'Double Fcc_F(Double $VR_X) :: List<N> $VR_L=X.$VR_G; $VR_L[0].{cell}=$VR_X*1.0e-200*1.0e-200; ret {start}.{cell}+$VR_X-1; ::EFcc\n')
    # Refused by the compiler
    refused('sem-tipo', 'List $VR_L;', 'List requer o tipo dos itens: List<Int>')
    for name, ty, shown in [('matrix', 'Matrix', 'Matrix'), ('lista', 'List<Int>', 'List'), ('struct', 'S', 'S')]:
        refused('item-'+name, f'List<{ty}> $VR_L;', f'List requer Int, Float, Double, Bool, Byte, Char, Str, ENUM, CLASS ou LIVE STRUCT, recebido {shown}', header='STRUCT S :: Int $VR_A; ::ESTRUCT\n')
    refused('item-desconhecido', 'List<Nada> $VR_L;', 'tipo esperado')
    refused('sem-fechar', 'List<Int $VR_L;', "esperado '>'")
    for name, body, message in [
            ('add-tipo', '$VR_L.Fcc_ADD("a");', 'tipos incompativeis: esperado Int, recebido Str'), ('grava-tipo', '$VR_L[0]="a";', 'tipos incompativeis: esperado Int, recebido Str'),
            ('find-tipo', 'Psh >> $VR_L.Fcc_FIND("a");', 'tipos incompativeis: esperado Int, recebido Str'), ('outra-lista', 'List<Str> $VR_M=$VR_L;', 'tipos incompativeis: esperado List<Str>, recebido List<Int>'),
            ('null', '$VR_L=NULL;', 'tipos incompativeis: esperado List<Int>, recebido NULL'), ('psh', 'Psh >> $VR_L;', 'Psh nao imprime List: List<Int>'), ('igualdade', 'Psh >> ($VR_L==$VR_L);', 'operador incompativel com tipos'),
            ('metodo', '$VR_L.Fcc_NADA();', 'metodo inexistente em List<Int>: Fcc_NADA'), ('campo', 'Psh >> $VR_L.$VR_X;', 'acesso a campo requer STRUCT, recebido List<Int>'), ('void', 'Int $VR_X=$VR_L.Fcc_CLEAR();', 'chamada Void sem valor'),
            ('indice', 'Psh >> $VR_L[1.5];', 'indice deve ser Int'), ('indice-add', '$VR_L.Fcc_REMOVE("a");', 'indice deve ser Int'), ('indice-a-mais', 'Psh >> $VR_L[0][0];', 'indice a mais para List<Int>'),
            ('ref-item', 'Fcc_R(REF $VR_L[0]);', 'REF nao aceita item de List'), ('argumentos', '$VR_L.Fcc_ADD(1,2);', "esperado ')'"), ('falta-argumento', '$VR_L.Fcc_INSERT(1);', "esperado ','"),
            ('for-composto', 'FOR $VR_L[0]+=1; TRUE; $VR_L[0]++ :: ::EFOR', 'atribuicao composta invalida na inicializacao de FOR'), ('assinatura', '$VR_L.Fcc_SORT(Fcc_R);', 'assinatura incompativel com Fcc_SORT: esperado Int(Int, Int), recebido Void(REF Int)'),
            ('new', '$VR_L=NEW List<Int>();', 'NEW requer uma CLASS, recebido List<Int>')]:
        refused(name, L+body, message, helper='Void Fcc_R(REF Int $VR_X) :: ::EFcc\n')
    for name, after in [('texto', '"x"'), ('numero', '5'), ('nada', '')]:
        refused('item-seguido-de-'+name, f'{L}$VR_L[0] {after};', 'atribuicao esperada')
    refused('texto-composto', 'List<Str> $VR_L; $VR_L[0]+="a";', 'atribuicao composta requer alvo numerico')
    refused('texto-incremento', 'List<Str> $VR_L; $VR_L[0]++;', 'incremento requer numero')
    refused('texto-scn', 'List<Str> $VR_L; Scn << $VR_L[0];', 'Scn requer variavel numerica ou Char')
    refused('readline', 'File $VR_F; List<Str> $VR_L; Fcc_READLINE($VR_F,$VR_L[0]);', 'item de List nao e aceito aqui; use uma variavel', header='CALL_LIB AKFILE;\n')
    refused('ordena-objetos', 'List<A> $VR_L; $VR_L.Fcc_SORT();', 'Fcc_SORT de List<A> requer funcao de comparacao: Int Fcc_X(A, A)', header=A)
    refused('array-de-listas', 'List<Int> $VR_L[2];', 'array deve ter tipo numerico')
    refused('sem-ret', '', 'retorno List<Int> obrigatorio em todos os caminhos', helper='List<Int> Fcc_L() :: ::EFcc\n')

    # Memory
    check(542, 'mil-objetos-em-anel', 'List<A> $VR_L; Int $VR_I; FOR $VR_I=0; $VR_I<1000; $VR_I++ :: A $VR_X=NEW A($VR_I,"t"+Str($VR_I)); $VR_X.$VR_F.Fcc_ADD($VR_X); $VR_L.Fcc_ADD($VR_X); ::EFOR Psh >> $VR_L[0].$VR_T >> $VR_L[999].$VR_F[0].$VR_T;', 't0t999', header=A)
    check(542, 'live-struct-so-na-lista', 'List<No> $VR_L; Int $VR_I; FOR $VR_I=0; $VR_I<9; $VR_I++ :: No $VR_X; $VR_X.$VR_T="n"+Str($VR_I); $VR_L.Fcc_ADD($VR_X); ::EFOR $VR_X=NULL; FOR $VR_I=0; $VR_I<600; $VR_I++ :: Str $VR_S="z"+Str($VR_I); ::EFOR FOR $VR_I=0; $VR_I<9; $VR_I++ :: Psh >> $VR_L[$VR_I].$VR_T >> " "; ::EFOR', ''.join(f'n{i} ' for i in range(9)), header='LIVE STRUCT No :: Str $VR_T; ::ESTRUCT\n')
    check(542, 'listas-abandonadas', 'Int $VR_J; FOR $VR_J=0; $VR_J<60; $VR_J++ :: List<Int> $VR_L; WHILE $VR_L.Fcc_LEN()<20000 :: $VR_L.Fcc_ADD(1); ::EWHILE ::EFOR Psh >> $VR_L.Fcc_LEN(); // AKDLANG_MEMORY=2\n', '20000')
    check(542, 'quase-no-limite', L+'WHILE $VR_L.Fcc_LEN()<100000 :: $VR_L.Fcc_ADD(1); ::EWHILE Psh >> $VR_L.Fcc_LEN(); // AKDLANG_MEMORY=1\n', '100000')
    check(542, 'limite', L+'WHILE TRUE :: $VR_L.Fcc_ADD(1); ::EWHILE // AKDLANG_MEMORY=1\n', error='limite de memoria de List excedido', rc=2)
    check(542, 'limite-na-copia', L+'WHILE $VR_L.Fcc_LEN()<100000 :: $VR_L.Fcc_ADD(1); ::EWHILE List<Int> $VR_M=$VR_L.Fcc_COPY(); // AKDLANG_MEMORY=1\n', error='limite de memoria de List excedido', rc=2)

    # The same random operations in Python
    pick = random.Random(20261230)
    kinds = {'Int': lambda: (n := pick.randint(-50, 50), str(n) if n >= 0 else f'0-{-n}'), 'Str': lambda: (s := ''.join(pick.choice('abzé') for _ in range(pick.randint(0, 3))), f'"{s}"')}
    for kind, value in kinds.items():
        for number in range(6):
            model, lines, out = [], [], []
            for _ in range(120):
                op = pick.choice(['add', 'add', 'add', 'insert', 'remove', 'set', 'find', 'sort', 'reverse', 'copy', 'clear'] if len(model) < 40 else ['remove', 'sort'])
                item, literal = value()
                at = pick.randrange(len(model)) if model else 0
                if op == 'clear' and pick.random() < .7 or op in ('remove', 'set') and not model:
                    continue
                if op == 'add': model.append(item); lines.append(f'$VR_L.Fcc_ADD({literal});')
                elif op == 'insert': at = pick.randint(0, len(model)); model.insert(at, item); lines.append(f'$VR_L.Fcc_INSERT({at},{literal});')
                elif op == 'remove': out.append(f'{model.pop(at)};'); lines.append(f'Psh >> $VR_L.Fcc_REMOVE({at}) >> ";";')
                elif op == 'set': model[at] = item; lines.append(f'$VR_L[{at}]={literal};')
                elif op == 'find': out.append(f'{model.index(item) if item in model else -1};'); lines.append(f'Psh >> $VR_L.Fcc_FIND({literal}) >> ";";')
                elif op == 'sort': model.sort(key=lambda x: x.encode() if kind == 'Str' else x); lines.append('$VR_L.Fcc_SORT();')
                elif op == 'reverse':
                    size = (lambda x: len(x.encode())) if kind == 'Str' else abs
                    model.sort(key=functools.cmp_to_key(lambda x, y: size(y)-size(x))); lines.append('$VR_L.Fcc_SORT(Fcc_C);')
                elif op == 'copy': model = list(model); lines.append('$VR_L=$VR_L.Fcc_COPY();')
                else: model = []; lines.append('$VR_L.Fcc_CLEAR();')
            size = 'Fcc_STRBYTES(%s)' if kind == 'Str' else 'Fcc_ABS(%s)'
            check(543, f'{kind}-{number}', f'List<{kind}> $VR_L;\n'+'\n'.join(lines)+'\nInt $VR_I; FOR $VR_I=0; $VR_I<$VR_L.Fcc_LEN(); $VR_I++ :: Psh >> $VR_L[$VR_I] >> ","; ::EFOR', ''.join(out)+''.join(f'{x},' for x in model),
                  header='CALL_LIB AKSTR;\nCALL_LIB AKMATH;\n', helper=f'Int Fcc_C({kind} $VR_X, {kind} $VR_Y) :: ret {size % "$VR_Y"}-{size % "$VR_X"}; ::EFcc\n')


if __name__ == '__main__':
    folder = Path(sys.argv[1])
    folder.mkdir()

    def save(group, name, source, files=None, **_):
        if group != 'GEN543' and not files and len(source) < 2000:
            (folder/f'{group}-{name}.akdl').write_text(source)
    register(save)
