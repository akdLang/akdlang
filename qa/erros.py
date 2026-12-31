"""TRY, CATCH and THROW: the second stage of docs/ERROS.md. Expected values come
from that contract, or from exceptions in Python, never from the compiler."""
import random
import sys
from pathlib import Path

CODES = {text: key for key, _, text in (line.partition('\t') for line in
         (Path(__file__).resolve().parents[1]/'locales/mensagens.tsv').read_text(encoding='utf-8').splitlines()) if key[0] == 'R'}
SHOW = '::ETRY CATCH Error $VR_E :: Psh >> "<" >> $VR_E.$VR_MESSAGE >> "|" >> $VR_E.$VR_LINE >> "|" >> $VR_E.$VR_CODE >> ">"; ::ECATCH'
DIV = 'Int Fcc_DIV(Int $VR_A, Int $VR_B) :: ret $VR_A/$VR_B; ::EFcc\n'
ZERO = 'divisao Int por zero'


def register(case):
    def check(group, name, body, expected='', error=None, rc=0, header='', helper='', **options):
        case(f'GEN{group}', name, source=header+'Int Fcc_MAIN() ::\n'+body+'\nret 0;\n::EFcc\n'+helper,
             expected=None if rc == 1 else expected, compile_error=rc == 1, rc=rc, err=error, **options)

    def refused(name, body, error, **options):
        check(549, name, body, error=error, rc=1, **options)

    # Every error of the language, with its text, line and code
    def caught(name, setup, statement, message, header='', helper='', line=None, code=None, **options):
        text = f'<{message}|{line or 4+header.count(chr(10))}|{code or CODES[message]}>'
        check(545, name, f'{setup}\nTRY ::\n{statement} Psh >> "depois";\n{SHOW} Psh >> "fim";', text+'fim', header=header, helper=helper, **options)
        check(545, 'sem-try-'+name, f'{setup}\n{statement} Psh >> "depois";', error=f'akdLang runtime: {message}', rc=2, header=header, helper=helper, **options)

    P = 'STRUCT T :: Int $VR_N; ::ESTRUCT\nLIVE STRUCT No :: Int $VR_N; ::ESTRUCT\nCLASS P :: PUBLIC Int $VR_N; PUBLIC Int Fcc_M() :: ret 1; ::EFcc ::ECLASS\n'
    MAX = 'Int $VR_M=9223372036854775807; Int $VR_Z=0;'
    for name, statement in {'soma': 'Int $VR_X=$VR_M+1;', 'subtracao': 'Int $VR_X=0-$VR_M-2;', 'produto': 'Int $VR_X=$VR_M*2;', 'incremento': '$VR_M++;', 'composta': '$VR_M+=1;',
                            'negativo': 'Int $VR_X=-(-$VR_M-1);', 'quociente': 'Int $VR_X=(-$VR_M-1)/(-1);', 'potencia': 'Int $VR_X=$VR_M^2;'}.items():
        caught('overflow-'+name, MAX, statement, 'overflow Int')
    for name, statement in {'divisao': 'Int $VR_X=1/$VR_Z;', 'resto': 'Int $VR_X=1%$VR_Z;', 'composta': '$VR_M/=$VR_Z;', 'na-condicao': 'IF 1/$VR_Z==0 :: ::EIF', 'na-saida': 'Psh >> 1/$VR_Z;'}.items():
        caught('zero-'+name, MAX, statement, ZERO)
    caught('expoente', MAX, 'Int $VR_X=2^($VR_Z-1);', 'expoente Int negativo; use Double')
    caught('texto-int', 'Str $VR_S="1x";', 'Int $VR_X=Int($VR_S);', 'texto Int invalido')
    caught('texto-int-grande', 'Str $VR_S="9223372036854775808";', 'Int $VR_X=Int($VR_S);', 'texto Int fora do intervalo')
    caught('texto-double', 'Str $VR_S="";', 'Double $VR_X=Double($VR_S);', 'texto decimal invalido')
    caught('texto-double-grande', 'Str $VR_S="1e999";', 'Double $VR_X=Double($VR_S);', 'texto decimal fora do intervalo')
    caught('double-int', 'Double $VR_D=1e300;', 'Int $VR_X=Int($VR_D);', 'conversao para Int fora do intervalo')
    caught('byte', 'Int $VR_N=256;', 'Byte $VR_B=Byte($VR_N);', 'Byte fora do intervalo 0..255')
    caught('char', 'Int $VR_N=1114112;', 'Char $VR_C=Char($VR_N);', 'Char fora do dominio Unicode')
    caught('char-nul', "Char $VR_C=Char(0);", 'Str $VR_S=Str($VR_C);', 'Char NUL nao representavel em Str')
    caught('array', 'Int $VR_A[3]; Int $VR_N=3;', '$VR_A[$VR_N]=1;', 'indice de array fora dos limites')
    caught('array-calculado', 'Int $VR_N=3; Int $VR_A[$VR_N][2];', 'Psh >> $VR_A[0][$VR_N];', 'indice de array fora dos limites')
    caught('array-tamanho', 'Int $VR_N=0;', 'Int $VR_A[$VR_N];', 'tamanho de array menor que 1')
    caught('array-inicial', 'Int $VR_N=1;', 'Int $VR_A[$VR_N]={1,2};', 'inicializadores excedem tamanho do array')
    caught('array-sem-declarar', 'IF FALSE :: Int $VR_N=3; Int $VR_A[$VR_N]; ::EIF', 'Psh >> $VR_A[0];', 'array nao inicializado')
    caught('array-tamanho-sem-declarar', 'IF FALSE :: Int $VR_N=3; Int $VR_A[$VR_N]; ::EIF', 'Psh >> Fcc_LEN($VR_A);', 'array nao inicializado')
    caught('matriz', 'Matrix $VT_M[2][2]; Int $VR_N=2;', '$VT_M[$VR_N][0]=1;', 'indice Matrix/Vector fora dos limites')
    caught('vetor-nulo', 'IF FALSE :: Vector $VT_V[2]; ::EIF', 'Psh >> $VT_V[0];', 'Matrix/Vector nao inicializado')
    caught('lista', 'List<Int> $VR_L;', 'Psh >> $VR_L[0];', 'indice de List fora dos limites')
    caught('lista-grava', 'List<Int> $VR_L;', '$VR_L[0]=1;', 'indice de List fora dos limites')
    caught('lista-insere', 'List<Int> $VR_L;', '$VR_L.Fcc_INSERT(1,1);', 'indice de List fora dos limites')
    caught('lista-remove', 'List<Int> $VR_L;', '$VR_L.Fcc_REMOVE(0);', 'indice de List fora dos limites')
    caught('lista-sem-declarar', 'IF FALSE :: List<Int> $VR_L; ::EIF', '$VR_L.Fcc_ADD(1);', 'List nao inicializada')
    caught('live', 'No $VR_P=NULL;', 'Psh >> $VR_P.$VR_N;', 'acesso a campo de LIVE STRUCT NULL: $VR_N', header=P, code=CODES['acesso a campo de LIVE STRUCT NULL: %.255s'])
    caught('atributo', 'P $VR_P=NULL;', '$VR_P.$VR_N=1;', 'acesso a atributo de objeto NULL: $VR_N', header=P, code=CODES['acesso a atributo de objeto NULL: %.255s'])
    caught('metodo', 'P $VR_P=NULL;', '$VR_P.Fcc_M();', 'chamada de metodo em objeto NULL: Fcc_M', header=P, code=CODES['chamada de metodo em objeto NULL: %.255s'])
    for name, kind, data, message in (('ausente', 'Int', '', 'entrada ausente'), ('int', 'Int', 'x1', 'entrada Int invalida'), ('double', 'Double', '1..2', 'entrada decimal invalida'), ('longa', 'Int', '1'*300, 'entrada muito longa'),
                                      ('char', 'Char', '', 'EOF em Scn Char')):
        caught('entrada-'+name, f'{kind} $VR_X;', 'Scn << $VR_X;', message, stdin=data)
    check(545, 'le-de-novo', 'Int $VR_X; Bool $VR_OK=FALSE; WHILE !$VR_OK :: TRY :: Scn << $VR_X; $VR_OK=TRUE; ::ETRY CATCH Error $VR_E :: Psh >> "?"; ::ECATCH ::EWHILE Psh >> $VR_X;', '??7', stdin='a b 7')
    check(545, 'linha-dentro-da-funcao', 'TRY ::\nPsh >> Fcc_DIV(1,0);\n'+SHOW, f'<{ZERO}|7|{CODES[ZERO]}>', helper=DIV)
    check(545, 'erro-fica-na-variavel', 'TRY :: THROW "a"; '+SHOW+' $VR_E.$VR_LINE=$VR_E.$VR_LINE+1; $VR_E.$VR_MESSAGE=$VR_E.$VR_MESSAGE+"b"; Psh >> $VR_E.$VR_MESSAGE >> $VR_E.$VR_LINE;', '<a|2|>ab3')
    check(545, 'erro-inclui-arquivo', 'TRY :: Psh >> Fcc_LONGE(0); '+SHOW+' TRY :: THROW "aqui"; '+SHOW, f'<{ZERO}|3|{CODES[ZERO]}><aqui|3|>', header='IMPORT "longe.akdl";\n', files={'longe.akdl': 'Int Fcc_LONGE(Int $VR_X) ::\n\nret 1/$VR_X; ::EFcc\n'.encode()})

    # THROW
    check(546, 'texto', 'TRY :: THROW "saldo insuficiente"; '+SHOW, '<saldo insuficiente|2|>')
    check(546, 'texto-calculado', 'Str $VR_S="a"; TRY :: THROW $VR_S+Str(1)+"é"; '+SHOW, '<a1é|2|>')
    check(546, 'texto-vazio', 'Str $VR_S; TRY :: THROW ""; '+SHOW+' TRY :: THROW $VR_S; '+SHOW, '<|2|><|2|>')
    check(546, 'texto-igual-a-mensagem', f'TRY :: THROW "{ZERO}"; '+SHOW, f'<{ZERO}|2|>')
    check(546, 'texto-longo', 'Str $VR_S="0123456789"; Int $VR_I; FOR $VR_I=0; $VR_I<12; $VR_I++ :: $VR_S=$VR_S+$VR_S; ::EFOR TRY :: THROW $VR_S; ::ETRY CATCH Error $VR_E :: Psh >> Fcc_STRBYTES($VR_E.$VR_MESSAGE) >> ($VR_S==$VR_E.$VR_MESSAGE); ::ECATCH', '409601', header='CALL_LIB AKSTR;\n')
    check(546, 'fora-de-try', 'Psh >> "antes"; THROW "sem saldo";', 'antes', error='akdLang runtime: sem saldo\nAKD_RUNTIME', rc=2)
    check(546, 'dentro-de-catch', 'TRY :: THROW "a"; ::ETRY CATCH Error $VR_E :: THROW $VR_E.$VR_MESSAGE+"b"; ::ECATCH', error='akdLang runtime: ab\n', rc=2)
    check(546, 'conta-como-retorno', 'Psh >> Fcc_B(1); TRY :: Fcc_B(0); '+SHOW, '1<nao|5|>', helper='Bool Fcc_B(Int $VR_N) :: IF $VR_N :: ret TRUE; ELSE :: THROW "nao"; ::EIF ::EFcc\n')
    check(546, 'assert-nao-e-capturado', 'TRY :: ASSERT 1==2, "x"; '+SHOW, error='ASSERT falhou: x', rc=2)

    # Ways out
    check(547, 'sem-erro', 'TRY :: Psh >> 1; '+SHOW+' Psh >> 2;', '12')
    check(547, 'vazio', 'TRY :: ::ETRY CATCH Error $VR_E :: ::ECATCH TRY :: THROW "a"; ::ETRY CATCH Error $VR_E :: ::ECATCH Psh >> 1;', '1')
    check(547, 'mantem-o-que-mudou', 'Int $VR_A=1; Str $VR_S="a"; TRY :: $VR_A=2; $VR_S=$VR_S+"b"; $VR_A=1/0; $VR_A=3; '+SHOW+' Psh >> $VR_A >> $VR_S;', f'<{ZERO}|2|{CODES[ZERO]}>2ab')
    check(547, 'no-meio-da-expressao', 'Int $VR_I; Int $VR_S=0; FOR $VR_I=0; $VR_I<5; $VR_I++ :: TRY :: $VR_S=$VR_S+(10*(3+Fcc_DIV(4,$VR_I-2))); ::ETRY CATCH Error $VR_E :: $VR_S=$VR_S+1000; ::ECATCH ::EFOR Psh >> $VR_S;', str(1000+10*(3-2)+10*(3-4)+10*(3+4)+10*(3+2)), helper=DIV)
    check(547, 'ret-no-try', 'Psh >> Fcc_R(3) >> Fcc_R(0); Int $VR_Z=0; $VR_Z=1/$VR_Z;', '3-1', error=ZERO, rc=2, helper='Int Fcc_R(Int $VR_N) :: TRY :: TRY :: ret 9/$VR_N; ::ETRY CATCH Error $VR_E :: ret -1; ::ECATCH ::ETRY CATCH Error $VR_F :: ret -2; ::ECATCH ::EFcc\n')
    check(547, 'ret-sai-de-todos', 'TRY :: Fcc_R(); THROW "fora"; '+SHOW, '<fora|2|>', helper='Void Fcc_R() :: TRY :: TRY :: ret; ::ETRY CATCH Error $VR_E :: Psh >> "x"; ::ECATCH ::ETRY CATCH Error $VR_F :: Psh >> "y"; ::ECATCH ::EFcc\n')
    check(547, 'ret-struct', 'T $VR_T=Fcc_R(2); Psh >> $VR_T.$VR_A >> $VR_T.$VR_B; $VR_T=Fcc_R(0); Psh >> $VR_T.$VR_A >> $VR_T.$VR_B;', '2570', header='STRUCT T :: Int $VR_A; Double $VR_B; ::ESTRUCT\n',
          helper='T Fcc_R(Int $VR_N) :: T $VR_T; TRY :: $VR_T.$VR_A=7; $VR_T.$VR_A=4/$VR_N; $VR_T.$VR_B=5; ret $VR_T; ::ETRY CATCH Error $VR_E :: ret $VR_T; ::ECATCH ::EFcc\n')
    check(547, 'ret-do-catch', 'Psh >> Fcc_R() >> Fcc_R();', 'aa', helper='Str Fcc_R() :: TRY :: THROW "a"; ::ETRY CATCH Error $VR_E :: ret $VR_E.$VR_MESSAGE; ::ECATCH ret "b"; ::EFcc\n')
    LOOP = 'TRY :: IF $VR_I==1 :: CONTINUE; ::EIF IF $VR_I==3 :: BREAK; ::EIF Psh >> $VR_I; ::ETRY CATCH Error $VR_E :: Psh >> "x"; ::ECATCH'
    for name, body in {'for': f'FOR Int $VR_I=0; $VR_I<9; $VR_I++ :: {LOOP} ::EFOR', 'while': f'Int $VR_I=-1; WHILE $VR_I<9 :: $VR_I++; {LOOP} ::EWHILE', 'do': f'Int $VR_I=-1; DO :: $VR_I++; {LOOP} ::EDO WHILE $VR_I<9;',
                       'dois': f'FOR Int $VR_I=0; $VR_I<9; $VR_I++ :: TRY :: {LOOP} ::ETRY CATCH Error $VR_F :: Psh >> "y"; ::ECATCH ::EFOR'}.items():
        check(547, 'laco-'+name, body+' THROW "fim";', '02', error='akdLang runtime: fim', rc=2)
        check(547, 'laco-em-try-'+name, f'TRY :: {body} THROW "fim"; ::ETRY CATCH Error $VR_G :: Psh >> $VR_G.$VR_MESSAGE; ::ECATCH', '02fim')
    check(547, 'break-no-catch', 'FOR Int $VR_I=0; $VR_I<9; $VR_I++ :: TRY :: THROW Str($VR_I); ::ETRY CATCH Error $VR_E :: Psh >> $VR_E.$VR_MESSAGE; IF $VR_I<2 :: CONTINUE; ::EIF BREAK; ::ECATCH Psh >> "x"; ::EFOR THROW "fim";', '012', error='akdLang runtime: fim', rc=2)
    check(547, 'laco-dentro-do-try', 'TRY :: FOR Int $VR_I=0; $VR_I<9; $VR_I++ :: IF $VR_I==2 :: BREAK; ::EIF ::EFOR THROW "ainda"; '+SHOW, '<ainda|2|>')
    check(547, 'switch', 'FOR Int $VR_I=0; $VR_I<3; $VR_I++ :: SWITCH $VR_I :: CASE 1 :: TRY :: THROW "um"; '+SHOW+' ::ECASE DEFAULT :: Psh >> $VR_I; ::ECASE ::ESWITCH ::EFOR', '0<um|2|>2')
    check(547, 'aninhados', 'TRY :: TRY :: THROW "a"; ::ETRY CATCH Error $VR_A :: Psh >> $VR_A.$VR_MESSAGE; THROW "b"; ::ECATCH Psh >> "x"; ::ETRY CATCH Error $VR_B :: TRY :: THROW $VR_B.$VR_MESSAGE+"c"; ::ETRY CATCH Error $VR_C :: Psh >> $VR_C.$VR_MESSAGE >> $VR_B.$VR_MESSAGE; ::ECATCH ::ECATCH', 'abcb')
    check(547, 'chamada-no-inicio', 'TRY :: Fcc_X(); ::ETRY CATCH Error $VR_E :: Fcc_X(); ::ECATCH', 'x', helper='Void Fcc_X() :: Psh >> "x"; ::EFcc\n')
    check(547, 'recursao', 'TRY :: Psh >> Fcc_R(1000); '+SHOW+' Psh >> Fcc_R(-5);', '<fundo|5|>-5', helper='Int Fcc_R(Int $VR_N) :: IF $VR_N==0 :: THROW "fundo"; ::EIF IF $VR_N<0 :: ret $VR_N; ::EIF ret 1+Fcc_R($VR_N-1); ::EFcc\n')
    check(547, 'try-em-cada-nivel', 'Psh >> Fcc_R(300);', '300', helper='Int Fcc_R(Int $VR_N) :: TRY :: IF $VR_N==0 :: THROW "0"; ::EIF THROW Str(Fcc_R($VR_N-1)+1); ::ETRY CATCH Error $VR_E :: ret Int($VR_E.$VR_MESSAGE); ::ECATCH ::EFcc\n')
    check(547, 'construtor-e-metodo', 'TRY :: C $VR_C=NEW C(0); ::ETRY CATCH Error $VR_E :: Psh >> $VR_E.$VR_MESSAGE; ::ECATCH Psh >> ($VR_C==NULL); C $VR_D=NEW C(2); Psh >> $VR_D.Fcc_T() >> $VR_D.$VR_N;', 'zero1-12',
          header='CLASS C :: PUBLIC Int $VR_N; PUBLIC C(Int $VR_X) :: this.$VR_N=$VR_X; IF $VR_X==0 :: THROW "zero"; ::EIF ::EFcc PUBLIC Int Fcc_T() :: TRY :: ret this.$VR_N/0; ::ETRY CATCH Error $VR_E :: ret -1; ::ECATCH ::EFcc ::ECLASS\n')
    check(547, 'ref-e-array', 'Int $VR_N=1; Int $VR_A[2]; TRY :: Fcc_X(REF $VR_N,$VR_A); '+SHOW+' Psh >> $VR_N >> $VR_A[1];', '<x|5|>58', helper='Void Fcc_X(REF Int $VR_N, Int $VR_A[]) :: $VR_N=5; $VR_A[1]=8; THROW "x"; ::EFcc\n')

    # Names that programs already use
    for word in ('TRY', 'ETRY', 'CATCH', 'ECATCH', 'THROW', 'Error', 'FINALLY'):
        body = f'{word} $VR_T; $VR_T.$VR_N=2; Psh >> $VR_T.$VR_N;'
        check(548, 'struct-'+word, body+('' if word == 'THROW' else ' TRY :: THROW "a"; '+SHOW), '2'+('' if word == 'THROW' else '<a|3|>'), header=f'STRUCT {word} :: Int $VR_N; ::ESTRUCT\n')
        check(548, 'enum-'+word, f'C $VR_C={word}; IF $VR_C=={word} :: Psh >> 1; ::EIF SWITCH $VR_C :: CASE {word} :: Psh >> 2; ::ECASE ::ESWITCH', '12', header=f'ENUM C :: {word}, X ::EENUM\n')
        check(548, 'namespace-'+word, f'{word}::Fcc_X(); {word} :: Fcc_X();', 'xx', header='', helper=f'NAMESPACE {word} :: Void Fcc_X() :: Psh >> "x"; ::EFcc ::ENSPACE\n')
    check(548, 'namespace-e-bloco', 'TRY::Fcc_X(); TRY :: Psh >> TRY::Fcc_Y(); THROW "a"; '+SHOW, 'xy<a|2|>', helper='NAMESPACE TRY :: Void Fcc_X() :: Psh >> "x"; ::EFcc Str Fcc_Y() :: ret "y"; ::EFcc ::ENSPACE\n')
    check(548, 'classe-Error', 'Error $VR_O=NEW Error(); Psh >> $VR_O.$VR_N; TRY :: THROW "a"; '+SHOW, '7<a|3|>', header='CLASS Error :: PUBLIC Int $VR_N; PUBLIC Error() :: this.$VR_N=7; ::EFcc ::ECLASS\n')

    # Compile errors
    TRY = 'TRY :: Psh >> 1; ::ETRY '
    late = 'TRY requer CATCH Error $VR_NOME :: depois de ::ETRY'
    refused('sem-catch', TRY+'Psh >> 2;', late)
    refused('sem-tipo', TRY+'CATCH $VR_E :: ::ECATCH', late)
    refused('outro-tipo', TRY+'CATCH Str $VR_E :: ::ECATCH', late)
    refused('sem-variavel', TRY+'CATCH Error :: ::ECATCH', 'identificador esperado: $VR_')
    refused('sem-fim', 'TRY :: Psh >> 1;', "esperado 'ETRY'")
    refused('sem-fim-do-catch', TRY+'CATCH Error $VR_E :: Psh >> 1;', "esperado 'ECATCH'")
    refused('dois-catch', TRY+'CATCH Error $VR_E :: ::ECATCH CATCH Error $VR_F :: ::ECATCH', 'CATCH apenas uma vez, depois de ::ETRY')
    refused('catch-sozinho', 'CATCH Error $VR_E :: ::ECATCH', 'CATCH apenas uma vez, depois de ::ETRY')
    refused('mesma-variavel-aninhada', TRY+'CATCH Error $VR_E :: TRY :: ::ETRY CATCH Error $VR_E :: ::ECATCH ::ECATCH', 'variavel duplicada: $VR_E')
    refused('variavel-em-uso', 'Int $VR_E; '+TRY+'CATCH Error $VR_E :: ::ECATCH', 'variavel duplicada: $VR_E')
    refused('finally', TRY+'CATCH Error $VR_E :: ::ECATCH FINALLY :: ::EFINALLY', 'FINALLY ainda nao e aceito nesta versao')
    refused('finally-sem-catch', TRY+'FINALLY :: ::EFINALLY', 'FINALLY ainda nao e aceito nesta versao')
    refused('finally-sozinho', 'FINALLY :: ::EFINALLY', 'FINALLY ainda nao e aceito nesta versao')
    refused('throw-int', 'THROW 1;', 'tipos incompativeis: esperado Str, recebido Int')
    refused('throw-erro', TRY+'CATCH Error $VR_E :: THROW $VR_E; ::ECATCH', 'tipos incompativeis: esperado Str, recebido Error')
    refused('throw-sem-texto', 'THROW;', '')
    refused('throw-sem-ponto-e-virgula', 'THROW "a"', "esperado ';'")
    refused('campo-errado', TRY+'CATCH Error $VR_E :: Psh >> $VR_E.$VR_X; ::ECATCH', 'campo inexistente em Error: $VR_X')
    refused('imprime-erro', TRY+'CATCH Error $VR_E :: Psh >> $VR_E; ::ECATCH', 'Psh nao imprime STRUCT: Error')
    refused('sem-ret-no-try', '', 'retorno Bool obrigatorio em todos os caminhos', helper='Bool Fcc_B() :: TRY :: ::ETRY CATCH Error $VR_E :: ret TRUE; ::ECATCH ::EFcc\n')
    refused('sem-ret-no-catch', '', 'retorno Bool obrigatorio em todos os caminhos', helper='Bool Fcc_B() :: TRY :: ret TRUE; ::ETRY CATCH Error $VR_E :: ::ECATCH ::EFcc\n')

    # Functions of the program called by libraries
    BAD = 'Double Fcc_B(Double $VR_X) :: ret $VR_X+Int("z"); ::EFcc\nVector Fcc_BV(Vector $VT_X) :: ret Fcc_VEC(Fcc_B($VT_X[0])); ::EFcc\nVector Fcc_VEC(Double $VR_X) :: Vector $VT_V[1]={$VR_X}; ret $VT_V; ::EFcc\n' \
          'Double Fcc_T(Double $VR_X) :: TRY :: ret Fcc_B($VR_X); ::ETRY CATCH Error $VR_E :: ret $VR_X*$VR_X-2; ::ECATCH ::EFcc\n' \
          'Vector Fcc_TV(Vector $VT_X) :: ret Fcc_VEC(Fcc_T($VT_X[0])); ::EFcc\nDouble Fcc_BO(Vector $VT_X) :: ret Fcc_B($VT_X[0]); ::EFcc\nDouble Fcc_TO(Vector $VT_X) :: ret (Fcc_T($VT_X[0]))^2; ::EFcc\n' \
          'Double Fcc_BY(Double $VR_T, Double $VR_Y) :: ret Fcc_B($VR_Y); ::EFcc\nVector Fcc_BYV(Double $VR_T, Vector $VT_Y) :: ret Fcc_BV($VT_Y); ::EFcc\n' \
          'Bool Fcc_Q() :: Fcc_B(1.0); ret TRUE; ::EFcc\nDouble Fcc_N(Double $VR_X) :: ret Fcc_SIMPSON("Fcc_B",0,$VR_X,2); ::EFcc\n'
    LIBS = 'CALL_LIB AKSOLVER;\nCALL_LIB AKFLUX;\nCALL_LIB AKOPT;\nCALL_LIB AKODE;\nCALL_LIB AKSIGNAL;\nCALL_LIB AKQUALY;\n'
    V = 'Vector $VT_V[1]={1.0}; Qualy $VR_S=Fcc_SUITE("s"); '
    calls = {'newton': 'Psh >> Fcc_NEWTON("Fcc_B",1,1e-9,50);', 'bissecao': 'Psh >> Fcc_BISECTION("Fcc_B",0,2,1e-9,50);', 'sistema': '$VT_V=Fcc_NEWTONSYSTEM("Fcc_BV",$VT_V,1e-9,50);',
             'integral': 'Psh >> Fcc_SIMPSON("Fcc_B",0,1,4);', 'integral-dentro-de-newton': 'Psh >> Fcc_NEWTON("Fcc_N",1,1e-9,50);', 'minimo': 'Psh >> Fcc_MINIMIZE1(Fcc_B,0,1,1e-9,50);',
             'simplex': '$VT_V=Fcc_MINIMIZE(Fcc_BO,$VT_V,1e-9,50);', 'descida': '$VT_V=Fcc_GRADMIN(Fcc_BO,$VT_V,1e-9,50);', 'edo': 'Psh >> Fcc_ODERK4(Fcc_BY,0,1,1,10);',
             'edo-sistema': '$VT_V=Fcc_ODERK4SYS(Fcc_BYV,0,$VT_V,1,10);', 'edo-adaptativa': '$VT_V=Fcc_ODEADAPT(Fcc_BYV,0,$VT_V,1,1e-6,100);', 'sinal': '$VT_V=Fcc_SAMPLE(Fcc_B,0,10,5);',
             'qualy': 'Fcc_TEST($VR_S,"c",Fcc_Q);'}
    MARK = f'<texto Int invalido|LINE|{CODES["texto Int invalido"]}>'
    for name, call in calls.items():
        # The method works afterwards, also many times, so that nothing stays of the interrupted one.
        body = f'{V}FOR Int $VR_I=0; $VR_I<40; $VR_I++ :: TRY :: {call} Psh >> "x"; ::ETRY CATCH Error $VR_E :: $VR_N+=1; ::ECATCH ::EFOR TRY :: {call} {SHOW} Psh >> $VR_N >> ":" >> Fcc_ABS(Fcc_NEWTON("Fcc_T",1,1e-9,50)^2-2)<1e-9;'
        source = 'Int $VR_N=0; '+body
        check(550, name, source.replace('Fcc_ABS(Fcc_NEWTON("Fcc_T",1,1e-9,50)^2-2)<1e-9', '(Fcc_ABS(Fcc_NEWTON("Fcc_T",1,1e-9,50)^2-2)<1e-9)'), MARK.replace('LINE', '12')+'40:1', header='CALL_LIB AKMATH;\n'+LIBS, helper=BAD)
    ok = 'Psh >> (Fcc_ABS(%s-%s)<1e-6);'
    root = '1.4142135623730951'
    check(550, 'captura-dentro', V+' '.join(ok % x for x in (('Fcc_NEWTON("Fcc_T",1,1e-9,50)', root), ('Fcc_BISECTION("Fcc_T",0,2,1e-12,99)', root), ('Fcc_FOUNDS()', root),
          ('Fcc_SIMPSON("Fcc_T",0,3,3000)', '3'), ('Fcc_MINIMIZE1(Fcc_T,0-1,1,1e-9,99)', '0'), ('Fcc_FOUND()', root))), '111111', header='CALL_LIB AKMATH;\n'+LIBS, helper=BAD+'Double Fcc_FOUND() :: Vector $VT_V[1]={1.0}; Vector $VT_R=Fcc_MINIMIZE(Fcc_TO,$VT_V,1e-12,999); ret $VT_R[0]; ::EFcc\nDouble Fcc_FOUNDS() :: Vector $VT_V[1]={1.0}; $VT_V=Fcc_NEWTONSYSTEM("Fcc_TV",$VT_V,1e-12,50); ret $VT_V[0]; ::EFcc\n')
    SORT = 'Int Fcc_C(Int $VR_A, Int $VR_B) :: IF $VR_A==3||$VR_B==3 :: THROW "tres"; ::EIF ret $VR_A-$VR_B; ::EFcc\n'
    check(550, 'ordenacao', 'List<Int> $VR_L; $VR_L.Fcc_ADD(9); $VR_L.Fcc_ADD(1); $VR_L.Fcc_ADD(3); Int $VR_I; FOR $VR_I=0; $VR_I<50; $VR_I++ :: TRY :: $VR_L.Fcc_SORT(Fcc_C); ::ETRY CATCH Error $VR_E :: ::ECATCH ::EFOR Psh >> $VR_E.$VR_MESSAGE; FOR $VR_I=0; $VR_I<3; $VR_I++ :: Psh >> $VR_L[$VR_I]; ::EFOR $VR_L.Fcc_ADD(4); $VR_L.Fcc_SORT(); Psh >> $VR_L[0] >> $VR_L.Fcc_LEN();', 'tres91314', helper=SORT)
    check(550, 'lista-em-ordenacao', 'G.$VR_L.Fcc_ADD(2); G.$VR_L.Fcc_ADD(1); G.$VR_L.Fcc_SORT(Fcc_C); Psh >> G.$VR_S >> G.$VR_L[0] >> G.$VR_L[1];', 'List nao pode ser usada durante Fcc_SORT12', header='CLASS G :: PUBLIC STATIC Str $VR_S; PUBLIC STATIC List<Int> $VR_L; ::ECLASS\n',
          helper='Int Fcc_C(Int $VR_A, Int $VR_B) ::\nTRY :: G.$VR_L.Fcc_ADD(1); ::ETRY CATCH Error $VR_E :: G.$VR_S=$VR_E.$VR_MESSAGE; ::ECATCH ret $VR_A-$VR_B; ::EFcc\n')
    # The loss behind a caught error could not be told, so a protected function stops.
    check(550, 'underflow-em-funcao-protegida', 'TRY :: Psh >> Fcc_NEWTON("Fcc_U",1,1e-9,50); '+SHOW, error='AKSOLVER: underflow em dependencia numerica', rc=2, header=LIBS,
          helper='Double Fcc_U(Double $VR_X) :: Double $VR_P=1e-200; TRY :: $VR_P=$VR_P*$VR_P; THROW "x"; ::ETRY CATCH Error $VR_E :: ::ECATCH ret $VR_X-1; ::EFcc\n')
    check(550, 'underflow-depois-de-atravessar', 'Psh >> Fcc_NEWTON("Fcc_U",1,1e-9,50);', error='AKSOLVER: underflow em dependencia numerica', rc=2, header=LIBS,
          helper=BAD+'Double Fcc_U(Double $VR_X) :: Double $VR_P=1e-200; TRY :: $VR_P=$VR_P*$VR_P; $VR_P=Fcc_SIMPSON("Fcc_B",0.0,1.0,4); ::ETRY CATCH Error $VR_E :: ::ECATCH ret $VR_X-1; ::EFcc\n')
    # A loss from a method inside, from a library, from what they called or from an
    # earlier evaluation may be the cause of the error, and no flag tells it.
    STOP = dict(error='AKSOLVER: underflow em dependencia numerica', rc=2, header='CLASS G :: PUBLIC STATIC Double $VR_S; ::ECLASS\n')
    STOP['header'] = 'CALL_LIB AKTRIX;\n'+LIBS+STOP['header']
    LOST = BAD+'Double Fcc_W(Double $VR_X) :: ret 1e-200*1e-200*$VR_X; ::EFcc\nDouble Fcc_Z() :: ret Fcc_SIMPSON("Fcc_W",1,2,4); ::EFcc\nInt Fcc_DI(Int $VR_A, Int $VR_B) :: ret $VR_A/$VR_B; ::EFcc\n'
    def protected(name, attempt, helper='', setup='', after='$VR_X-1', **options):
        check(550, name, 'Psh >> Fcc_NEWTON("Fcc_U",3,1e-9,50);', header=options.pop('header', STOP['header']), **options,
              helper=LOST+helper+f'Double Fcc_U(Double $VR_X) :: Double $VR_P=1; {setup} TRY :: {attempt} ::ETRY CATCH Error $VR_E :: ::ECATCH ret {after}; ::EFcc\n')
    for name, attempt in {'throw': 'THROW Str(Fcc_Z());', 'divisao': '$VR_P=1/Int(Fcc_Z());', 'resto': '$VR_P=1%Int(Fcc_Z());', 'conversao': '$VR_P=Int(3.0/Fcc_Z());', 'expoente': '$VR_P=2^(Int(Fcc_Z())-1);',
                          'em-outra-funcao': '$VR_P=Fcc_DI(1,Int(Fcc_Z()));', 'biblioteca': '$VR_P=Fcc_ODERK4(Fcc_G,0,0,1,10);', 'integral': '$VR_P=Fcc_SIMPSON("Fcc_H",0,1,4);', 'metodo-direto': '$VR_P=Fcc_SIMPSON("Fcc_I",0,1,4);',
                          'metodo-que-chama-metodo': '$VR_P=Fcc_SIMPSON("Fcc_J",0,1,4);', 'ordenacao': '$VR_L.Fcc_SORT(Fcc_C);'}.items():
        protected('perda-'+name, attempt, 'Double Fcc_G(Double $VR_T, Double $VR_Y) :: IF $VR_T>0.0 :: THROW "x"; ::EIF ret Fcc_Z(); ::EFcc\nDouble Fcc_H(Double $VR_Y) :: IF $VR_Y>0.0 :: THROW "x"; ::EIF ret Fcc_Z(); ::EFcc\n'
                  'Double Fcc_I(Double $VR_Y) :: Double $VR_Q=1e-200; $VR_Q=$VR_Q*$VR_Q; ret 1/Int($VR_Q); ::EFcc\nDouble Fcc_J(Double $VR_Y) :: Double $VR_Q=Fcc_Z(); ret Fcc_SIMPSON("Fcc_B",0,1,4); ::EFcc\n'
                  'Int Fcc_C(Int $VR_A, Int $VR_B) :: IF $VR_A==3||$VR_B==3 :: THROW "x"; ::EIF ret Int(Fcc_Z()); ::EFcc\n', 'List<Int> $VR_L; $VR_L.Fcc_ADD(1); $VR_L.Fcc_ADD(2); $VR_L.Fcc_ADD(3); $VR_L.Fcc_ADD(3);', **{k: v for k, v in STOP.items() if k != 'header'})
    stop = {k: v for k, v in STOP.items() if k != 'header'}
    protected('perda-de-avaliacao-anterior', 'IF $VR_X!=3.0 :: $VR_P=1/Int(G.$VR_S); ::EIF', setup='IF $VR_X==3.0 :: G.$VR_S=Fcc_Z(); ::EIF', **stop)
    # The marks of a Vector are in its cells, so only the flag tells of this one.
    protected('perda-em-vector', '$VR_P=Fcc_ODERK4(Fcc_BY,0.0,1.0,1.0,10);', setup='Matrix $VT_M[1][1]={{1e-200}}; $VT_M=Fcc_MATMUL($VT_M,$VT_M);', **stop)
    protected('perda-antes-do-metodo', '$VR_P=Fcc_SIMPSON("Fcc_B",0.0,1.0,4);', setup='$VR_P=Fcc_Z();', **stop)
    protected('perda-antes-de-um-metodo-que-termina', '$VR_P=Fcc_SIMPSON("Fcc_T",0.0,1.0,4); THROW "x";', setup='$VR_P=Fcc_Z();', **stop)
    protected('perda-no-sistema', '$VT_V=Fcc_NEWTONSYSTEM("Fcc_S",$VT_V,1e-9,50);', setup='Vector $VT_V[2]={0.0,0.0};', **stop,
              helper='Vector Fcc_S(Vector $VT_Y) :: Vector $VT_R[2]; IF $VT_Y[1]<0.0 :: THROW "x"; ::EIF $VT_R[0]=$VT_Y[0]-1; $VT_R[1]=$VT_Y[1]*1e-306/3; ret $VT_R; ::EFcc\n')
    # And without a loss, or outside the protected function, the error is only an error.
    protected('sem-perda', '$VR_P=Fcc_SIMPSON("Fcc_H",0,1,4);', 'Double Fcc_H(Double $VR_Y) :: IF $VR_Y>0.0 :: THROW "x"; ::EIF ret 1; ::EFcc\n', expected='1')
    check(550, 'perda-sem-protecao', 'Psh >> Fcc_SIMPSON("Fcc_U",0,1,4);', '1', header=STOP['header'], helper=LOST+'Double Fcc_U(Double $VR_X) :: Double $VR_P=1e-200; TRY :: $VR_P=$VR_P*$VR_P; THROW "x"; ::ETRY CATCH Error $VR_E :: ::ECATCH ret 1; ::EFcc\n')
    check(550, 'perda-de-quem-chamou', 'Psh >> Fcc_NEWTON("Fcc_U",3,1e-9,50);', '1', header=STOP['header'],
          helper=LOST+'Double Fcc_U(Double $VR_X) :: Double $VR_P=Fcc_Z(); $VR_P=Fcc_SIMPSON("Fcc_T",0.0,1.0,4); ret $VR_X-1; ::EFcc\n')
    check(550, 'perda-na-avaliacao-ja-encerrada', 'Psh >> Fcc_NEWTON("Fcc_U",3,1e-9,50);', '1', header=STOP['header'],
          helper=LOST+'Double Fcc_U(Double $VR_X) :: IF $VR_X==3.0 :: Double $VR_P=Fcc_Z(); ::EIF TRY :: IF $VR_X!=3.0 :: THROW "x"; ::EIF ::ETRY CATCH Error $VR_E :: ::ECATCH ret $VR_X-1; ::EFcc\n')
    check(550, 'perda-com-try-fora', 'TRY :: Psh >> Fcc_NEWTON("Fcc_U",3,1e-9,50); '+SHOW, '<x|0|>'.replace('0', str(STOP['header'].count(chr(10))+5+LOST.count(chr(10)))), header=STOP['header'], helper=LOST+'Double Fcc_U(Double $VR_X) :: Double $VR_P=Fcc_Z(); THROW "x"; ::EFcc\n')
    check(550, 'throw-marcado-sem-try', 'Psh >> Fcc_NEWTON("Fcc_U",3,1e-9,50); TRY :: '+SHOW, **STOP, helper=LOST+'Double Fcc_U(Double $VR_X) :: THROW Str(Fcc_Z()); ::EFcc\n')
    check(550, 'biblioteca-abs', 'Int $VR_X=-9223372036854775807; TRY :: $VR_X=Fcc_ABS($VR_X); Psh >> $VR_X; $VR_X=Fcc_ABS(-$VR_X-1); '+SHOW, '9223372036854775807', error='overflow Int', rc=2, header='CALL_LIB AKMATH;\n')
    # The method inside changed the registers that the one outside still needs.
    check(550, 'metodo-dentro-de-metodo', ' '.join(ok % x for x in (('Fcc_NEWTON("Fcc_R",1,1e-9,50)', root), ('Fcc_SIMPSON("Fcc_R",0,3,3000)', '3'), ('Fcc_MINIMIZE1(Fcc_R,0-1,1,1e-9,99)', '0'), ('Fcc_ODERK4(Fcc_RY,0,1,1,100)', '2.718281828'))), '1111', header='CALL_LIB AKMATH;\n'+LIBS,
          helper=BAD+'Double Fcc_R(Double $VR_X) :: Vector $VT_V[1]={1.0}; TRY :: Psh >> Fcc_NEWTON("Fcc_N",1,1e-9,50); ::ETRY CATCH Error $VR_E :: ::ECATCH TRY :: $VT_V=Fcc_GRADMIN(Fcc_BO,$VT_V,1e-9,50); ::ETRY CATCH Error $VR_E :: ::ECATCH ret $VR_X*$VR_X-2; ::EFcc\n'
                 'Double Fcc_RY(Double $VR_T, Double $VR_Y) :: TRY :: Psh >> Fcc_SIMPSON("Fcc_N",0,1,4); ::ETRY CATCH Error $VR_E :: ::ECATCH ret $VR_Y; ::EFcc\n')
    # Errors of a library end the program, also inside TRY.
    for name, header, statement, error in (('aksolver', 'CALL_LIB AKSOLVER;\n', 'Psh >> Fcc_NEWTON("Fcc_K",1,1e-9,50);', 'AKSOLVER: derivada nula ou mal condicionada'), ('akjson', 'CALL_LIB AKJSON;\n', 'Json $VR_J=NULL; Psh >> Fcc_JSONTEXT($VR_J);', 'nulo ou nao inicializado'),
                                           ('akfile', 'CALL_LIB AKFILE;\n', 'File $VR_F; Psh >> Fcc_READ($VR_F);', 'File nulo ou fechado'), ('assert', '', 'ASSERT FALSE;', 'ASSERT falhou')):
        check(550, 'biblioteca-'+name, f'TRY :: {statement} {SHOW}', error=error, rc=2, header=header, helper='Double Fcc_K(Double $VR_X) :: ret 1; ::EFcc\n')

    # Memory
    check(551, 'mensagens-sobrevivem', 'List<Str> $VR_L; Int $VR_I; FOR $VR_I=0; $VR_I<700; $VR_I++ :: TRY :: THROW "m"+Str($VR_I); ::ETRY CATCH Error $VR_E :: $VR_L.Fcc_ADD($VR_E.$VR_MESSAGE); ::ECATCH ::EFOR FOR $VR_I=0; $VR_I<700; $VR_I++ :: IF $VR_L[$VR_I]!="m"+Str($VR_I) :: Psh >> "x"; ::EIF ::EFOR Psh >> $VR_E.$VR_MESSAGE;', 'm699')
    check(551, 'lixo-do-que-parou', 'Int $VR_I; FOR $VR_I=0; $VR_I<300; $VR_I++ :: TRY :: Fcc_G(); ::ETRY CATCH Error $VR_E :: ::ECATCH ::EFOR Psh >> $VR_E.$VR_MESSAGE; // AKDLANG_MEMORY=2\n', 'cheio', helper='Void Fcc_G() :: List<Int> $VR_L; WHILE $VR_L.Fcc_LEN()<20000 :: $VR_L.Fcc_ADD(1); ::EWHILE THROW "cheio"; ::EFcc\n')
    check(551, 'mensagem-com-nome-coletada', 'P $VR_P=NULL; List<Str> $VR_L; Int $VR_I; FOR $VR_I=0; $VR_I<600; $VR_I++ :: TRY :: $VR_P.$VR_N=1; ::ETRY CATCH Error $VR_E :: $VR_L.Fcc_ADD($VR_E.$VR_MESSAGE); ::ECATCH ::EFOR Psh >> $VR_L[0] >> ($VR_L[0]==$VR_L[599]);', 'acesso a atributo de objeto NULL: $VR_N1', header=P)
    check(551, 'limite-de-memoria-nao-e-capturado', 'List<Int> $VR_L; TRY :: WHILE TRUE :: $VR_L.Fcc_ADD(1); ::EWHILE '+SHOW+' // AKDLANG_MEMORY=1\n', error='limite de memoria de List excedido', rc=2)
    check(551, 'muitos-try', ' '.join(f'TRY :: Psh >> {i}; ::ETRY CATCH Error $VR_E{i} :: ::ECATCH' for i in range(200)), ''.join(map(str, range(200))))

    # Random programs, run as Python with its own exceptions
    pick = random.Random(20261231)

    class Broke(Exception):
        pass

    class Left(Exception):
        pass

    def program(depth, loop, names):
        """Pairs of source and function that adds to out, or raises."""
        lines, steps = [], []
        for _ in range(pick.randint(1, 4)):
            kind = pick.choice(['print', 'throw', 'div', 'try', 'try', 'loop', 'if', 'call', 'jump'] if depth else ['print', 'throw', 'div', 'jump'])
            n = pick.randint(0, 9)
            if kind == 'print':
                lines.append(f'Psh >> {n};'); steps.append(lambda out, n=n: out.append(str(n)))
            elif kind == 'throw' and pick.random() < .6:
                def throw(out, n=n): raise Broke(f'e{n}')
                lines.append(f'IF {n%3} :: THROW "e{n}"; ::EIF'); steps.append(lambda out, n=n, throw=throw: throw(out) if n % 3 else None)
            elif kind == 'div':
                def divide(out, n=n):
                    if n % 4 == 0: raise Broke(ZERO)
                    out.append(str(20//(n % 4)))
                lines.append(f'Psh >> 20/({n}%4);'); steps.append(divide)
            elif kind == 'try':
                name = f'$VR_E{next(names)}'
                body, run = program(depth-1, loop, names); handler, rescue = program(depth-1, loop, names)
                def attempt(out, run=run, rescue=rescue):
                    try: run(out)
                    except Broke as e:
                        out.append(f'<{e}>'); rescue(out)
                lines.append(f'TRY :: {body} ::ETRY CATCH Error {name} :: Psh >> "<" >> {name}.$VR_MESSAGE >> ">"; {handler} ::ECATCH'); steps.append(attempt)
            elif kind == 'loop':
                name = f'$VR_I{next(names)}'; times = pick.randint(1, 3)
                body, run = program(depth-1, True, names)
                def repeat(out, run=run, times=times):
                    for _ in range(times):
                        try: run(out)
                        except Left as e:
                            if e.args[0] == 'BREAK': break
                lines.append(f'FOR Int {name}=0; {name}<{times}; {name}++ :: {body} ::EFOR'); steps.append(repeat)
            elif kind == 'if':
                body, run = program(depth-1, loop, names)
                lines.append(f'IF {n%2} :: {body} ::EIF'); steps.append(lambda out, run=run, n=n: run(out) if n % 2 else None)
            elif kind == 'call':
                def called(out, n=n):
                    if n < 5: raise Broke(f'f{n}')
                    out.append(str(n+1))
                lines.append(f'Psh >> 1+Fcc_F({n});'); steps.append(called)
            elif kind == 'jump' and loop:
                word = pick.choice(['BREAK', 'CONTINUE'])
                def jump(out, word=word): raise Left(word)
                lines.append(f'IF {n%2} :: {word}; ::EIF'); steps.append(lambda out, jump=jump, n=n: jump(out) if n % 2 else None)

        def run(out):
            for step in steps:
                step(out)
        return '\n'.join(lines), run

    for number in range(60):
        body, run = program(4, False, iter(range(10000)))
        out = []
        try:
            run(out); error = None
        except Broke as e:
            error = str(e)
        check(552, f'programa-{number}', body, ''.join(out), error=error and f'akdLang runtime: {error}\n', rc=2 if error else 0,
              helper='Int Fcc_F(Int $VR_N) :: TRY :: IF $VR_N<5 :: THROW "f"+Str($VR_N); ::EIF ret $VR_N; ::ETRY CATCH Error $VR_E :: THROW $VR_E.$VR_MESSAGE; ::ECATCH ::EFcc\n')


if __name__ == '__main__':
    folder = Path(sys.argv[1])
    folder.mkdir()

    def save(group, name, source, files=None, **_):
        if group not in ('GEN545', 'GEN552') and not files and len(source) < 2600:
            (folder/f'{group}-{name}.akdl').write_text(source, encoding='utf-8')
    register(save)
