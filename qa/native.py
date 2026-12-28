"""Sprint 08: IMPORT_LIB of compiled libraries (.so).
Expected values are derived from docs/archive/technical/SPRINT-08.md, not from the output."""

FINANCE = 'double juros(double capital, double taxa) { return capital * taxa; }\n'
TYPES = '''#include <stdbool.h>
#include <stdint.h>
int64_t menos(int64_t a, int64_t b) { return a - b; }
int64_t minimo(void) { return INT64_MIN; }
double metade(double x) { return x / 2; }
double infinito(void) { return 1e308 * 10; }
bool par(int64_t n) { return n % 2 == 0; }
bool nao(bool b) { return !b; }
uint8_t soma_byte(uint8_t a, uint8_t b) { return a + b; }
int64_t tamanho(const char *s) { int64_t n = 0; while (s[n]) n++; return n; }
const char *nome(int64_t n) { return n ? "a\\xc3\\xa7\\xc3\\xa3o" : ""; }
const char *nulo(void) { return 0; }
static int64_t contador;
void soma(int64_t n) { contador += n; }
int64_t total(void) { return contador; }
int dado = 5;
static int64_t escondida(void) { return 1; }
int64_t usa(void) { return escondida(); }
int64_t inteiros(int64_t a, int64_t b, int64_t c, int64_t d, int64_t e, int64_t f, int64_t g, int64_t h, int64_t i) {
  return a + 10*(b + 10*(c + 10*(d + 10*(e + 10*(f + 10*(g + 10*(h + 10*i)))))));
}
double reais(double a, double b, double c, double d, double e, double f, double g, double h, double i, double j) {
  return a - b + 10*(c - d) + 100*(e - f) + 1000*(g - h) + 10000*i + 100000*j;
}
double mistura(int64_t a, double b, bool c, double d, uint8_t e, const char *f, int64_t g, int64_t h, int64_t i, double j) {
  return a + b * 10 + c * 100 + d * 1000 + e * 10000 + (f[0] - 'a') * 1e5 + g * 1e6 + h * 1e7 + i * 1e8 + j * 1e9;
}
'''
TEXT = '''#include <stdint.h>
#include <stdlib.h>
#include <string.h>
static char texto[64];
const char *repete(const char *s, int64_t n) { texto[0] = 0; while (n-- > 0) strcat(texto, s); return texto; }
const char *primeira(const char *a, const char *b) { return strcmp(a, b) <= 0 ? a : b; }
'''


def register(case):
    def check(group, name, source, files=None, expected='', error=None, rc=0, **kw):
        case(f'LIB{group}', name, source=source, expected=None if rc == 1 else expected,
             compile_error=rc == 1, rc=rc, err=error,
             files={key: text.encode() for key, text in (files or {}).items()}, **kw)

    def main(body, header='IMPORT_LIB "util.akdl";\n', extra=''):
        return header + 'Int Fcc_MAIN() ::\n' + body + '\nret 0;\n::EFcc\n' + extra

    def lib(body, header='IMPORT_LIB "libx.so";\n', name='UTIL'):
        return f'{header}LIB {name} ::\n{body}::ELIB\n'

    def declare(ret, name, params='', symbol=None):
        items = [x for x in params.split(',') if x]
        args = ', '.join(f'{ty} $VR_P{i}' for i, ty in enumerate(items))
        return f'{ret} Fcc_{name}({args}) = "{symbol or name.lower()}";\n'

    # The calls, by type.
    finance = 'IMPORT_LIB "libfinanceiro.so";\n\nLIB FINANCEIRO ::\n    Double Fcc_JUROS(Double $VR_CAPITAL, Double $VR_TAXA) = "juros";\n::ELIB\n'
    program = 'IMPORT_LIB "financeiro.akdl";\n\nInt Fcc_MAIN() ::\n    Psh >> Fcc_JUROS(1000.0, 0.10) \\L;\n    ret 0;\n::EFcc\n'
    check(409, 'exemplo-da-proposta', program, {'financeiro.akdl': finance}, '100\n', native={'libfinanceiro.so': FINANCE})

    def call(group, name, declaration, body, expected, code=TYPES, **kw):
        check(group, name, main(body), {'util.akdl': lib(declaration)}, expected, native={'libx.so': code}, **kw)
    call(409, 'int', declare('Int', 'MENOS', 'Int,Int'), 'Psh >> Fcc_MENOS(3,-4) >> " " >> Fcc_MENOS(-1,0);', '7 -1')
    call(409, 'int-limites', declare('Int', 'MINIMO')+declare('Int', 'MENOS', 'Int,Int'), 'Psh >> Fcc_MINIMO() >> " " >> Fcc_MENOS(9223372036854775807,0);', '-9223372036854775808 9223372036854775807')
    call(409, 'double', declare('Double', 'METADE', 'Double'), 'Psh >> Fcc_METADE(-5.0);', '-2.5')
    call(409, 'double-infinito', declare('Double', 'INFINITO'), 'IF Fcc_INFINITO()>1e308 :: Psh >> "inf"; ::EIF', 'inf')
    call(409, 'conversao-do-argumento', declare('Double', 'METADE', 'Double'), 'Psh >> Fcc_METADE(5);', '2.5')
    call(409, 'bool', declare('Bool', 'PAR', 'Int')+declare('Bool', 'NAO', 'Bool'), 'Psh >> Fcc_PAR(4) >> Fcc_PAR(5) >> Fcc_NAO(FALSE) >> Fcc_NAO(TRUE); IF Fcc_PAR(256) :: Psh >> "s"; ::EIF', '1010s')
    call(409, 'bool-usa-so-o-byte-de-c', declare('Bool', 'LIXO'), 'Psh >> Fcc_LIXO();', '0', '#include <stdint.h>\nint64_t lixo(void){return 0x700;}\n')
    call(409, 'byte', declare('Byte', 'SOMA_BYTE', 'Byte,Byte'), 'Psh >> Fcc_SOMA_BYTE(Byte(200),Byte(55)) >> " " >> Fcc_SOMA_BYTE(Byte(255),Byte(1));', '255 0')
    call(409, 'str-parametro', declare('Int', 'TAMANHO', 'Str'), 'Str $VR_S; Psh >> Fcc_TAMANHO("ação") >> Fcc_TAMANHO("") >> Fcc_TAMANHO($VR_S) >> Fcc_TAMANHO("a"+"b");', '6002')
    call(409, 'str-retorno', declare('Str', 'NOME', 'Int'), 'Str $VR_S=Fcc_NOME(1); Psh >> $VR_S >> "|" >> Fcc_NOME(0) >> "|" >> $VR_S+"!";', 'ação||ação!')
    call(409, 'void-e-estado', declare('VOID', 'SOMA', 'Int')+declare('Int', 'TOTAL'), 'Fcc_SOMA(4); Fcc_SOMA(5); Psh >> Fcc_TOTAL();', '9')
    call(409, 'nove-inteiros', declare('Int', 'INTEIROS', ','.join(['Int']*9)), 'Psh >> Fcc_INTEIROS(1,2,3,4,5,6,7,8,9);', '987654321')
    call(409, 'dez-reais', declare('Double', 'REAIS', ','.join(['Double']*10)), 'Psh >> Fcc_REAIS(5,1,7,1,9,1,8,1,3,2);', '237864')
    call(409, 'dez-misturados', declare('Double', 'MISTURA', 'Int,Double,Bool,Double,Byte,Str,Int,Int,Int,Double'), 'Psh >> Int(Fcc_MISTURA(1,2,TRUE,3,Byte(4),"f",6,7,8,9));', '9876543121')
    call(409, 'sete-inteiros-impar-na-pilha', declare('Int', 'SETE', ','.join(['Int']*7)), 'Psh >> Fcc_SETE(1,1,1,1,1,1,3);', '9', '#include <stdint.h>\n#include <stdio.h>\nint64_t sete(int64_t a,int64_t b,int64_t c,int64_t d,int64_t e,int64_t f,int64_t g){char s[64];snprintf(s,sizeof s,"%f",1.5);return s[0]==\'1\'?a+b+c+d+e+f+g:0;}\n')
    call(409, 'aninhada-e-recursiva', declare('Int', 'MENOS', 'Int,Int')+'Int Fcc_F(Int $VR_N) :: IF $VR_N==0 :: ret 0; ::EIF ret Fcc_MENOS(Fcc_F($VR_N-1),-$VR_N); ::EFcc\n', 'Psh >> Fcc_MENOS(Fcc_MENOS(10,1),Fcc_MENOS(5,2)) >> " " >> Fcc_F(100);', '6 5050')
    call(409, 'dois-nomes-para-a-mesma', declare('Int', 'A', 'Int,Int', 'menos')+declare('Int', 'B', 'Int,Int', 'menos'), 'Psh >> Fcc_A(3,1) >> Fcc_B(1,3);', '2-2')
    call(409, 'com-definition', 'DEFINITION Reais = Double;\nReais Fcc_METADE(Reais $VR_X) = "metade";\n', 'Reais $VR_R=Fcc_METADE(3.0); Psh >> $VR_R;', '1.5')
    call(409, 'saida-em-ordem', declare('VOID', 'DIZ'), 'Psh >> "a"; Fcc_DIZ(); Psh >> "c";', 'abc', '#include <stdio.h>\nvoid diz(void){printf("b");}\n')
    call(409, 'variadica-sem-extras', declare('Int', 'CONTA', 'Int,Double'), 'Psh >> Fcc_CONTA(7,2.5);', '9', '#include <stdarg.h>\n#include <stdint.h>\nint64_t conta(int64_t n,...){va_list v;va_start(v,n);double d=va_arg(v,double);va_end(v);return n+(int64_t)d;}\n')

    # Where the declaration is valid.
    def reject(group, name, util, error, source=None, native=None, files=None, **kw):
        check(group, name, source or main(''), {'util.akdl': util, **(files or {})}, error=error, rc=1, native={'libx.so': TYPES} if native is None else native, **kw)
    ok = declare('Int', 'TOTAL')
    message = 'IMPORT_LIB de biblioteca compilada so vale em arquivo com LIB'
    reject(410, 'rejeita-so-em-programa', '', 'erro: linha 2: '+message, main('', '\nIMPORT_LIB "libx.so";\n'))
    reject(410, 'rejeita-so-em-fonte-importado', 'IMPORT_LIB "libx.so";\n', 'util.akdl: linha 1: '+message, main('', 'IMPORT "util.akdl";\n'))
    reject(410, 'rejeita-funcao-em-programa', '', 'erro: linha 1: funcao de biblioteca compilada so vale dentro de LIB', ok+main('', ''))
    reject(410, 'rejeita-import-de-so', '', 'erro: linha 1: biblioteca compilada: use IMPORT_LIB "libx.so" em um arquivo com LIB', main('', 'IMPORT "libx.so";\n'))
    reject(410, 'rejeita-so-dentro-da-lib', lib('IMPORT_LIB "libx.so";\n', ''), 'util.akdl: linha 2: IMPORT_LIB antes de LIB')
    reject(410, 'rejeita-lib-sem-so', lib(ok, ''), 'util.akdl: linha 2: LIB sem biblioteca compilada: falta IMPORT_LIB de um arquivo .so')
    reject(410, 'rejeita-so-de-outra-lib', lib(ok, 'IMPORT_LIB "b.akdl";\n'), 'util.akdl: linha 3: LIB sem biblioteca compilada', files={'b.akdl': lib('', name='OUTRA')})
    for key, text, error in [('sem-aspas', 'Int Fcc_TOTAL() = total;\n', 'esperado nome da funcao compilada entre aspas'), ('nome-vazio', 'Int Fcc_TOTAL() = "";\n', 'esperado nome da funcao compilada entre aspas'),
                             ('sem-ponto-e-virgula', 'Int Fcc_TOTAL() = "total"\n', "esperado ';'"), ('com-corpo', 'Int Fcc_TOTAL() = "total" :: ret 1; ::EFcc\n', "esperado ';'")]:
        reject(410, 'rejeita-'+key, lib(text), 'util.akdl: linha 3: '+error)
    reject(410, 'rejeita-nome-repetido', lib(ok+ok), 'util.akdl: linha 4: funcao duplicada ou reservada')
    reject(410, 'rejeita-parametro-repetido', lib('Int Fcc_MENOS(Int $VR_A, Int $VR_A) = "menos";\n'), 'util.akdl: linha 3: ')
    reject(410, 'rejeita-fcc-main', lib('Int Fcc_MAIN() = "total";\n'), 'util.akdl: linha 3: LIB nao pode ter Fcc_MAIN')
    reject(410, 'rejeita-argumento-a-menos', lib(declare('Int', 'MENOS', 'Int,Int')), "erro: linha 3: esperado ','", main('Psh >> Fcc_MENOS(1);'))
    reject(410, 'rejeita-argumento-de-outro-tipo', lib(declare('Int', 'MENOS', 'Int,Int')), 'erro: linha 3: ', main('Psh >> Fcc_MENOS(1,"a");'))
    accepted = 'tipo nao aceito em funcao de biblioteca compilada: '
    types = 'ENUM Cor :: AZUL ::EENUM\nSTRUCT Ponto :: Int $VR_X; ::ESTRUCT\nLIVE STRUCT No :: Int $VR_V; ::ESTRUCT\nFBACK Int Acao(Int $VR_X);\n'
    for key, param, shown in [('float', 'Float $VR_X', 'Float'), ('char', 'Char $VR_X', 'Char'), ('matrix', 'Matrix $VT_X', 'Matrix'), ('vector', 'Vector $VT_X', 'Vector'), ('ref', 'REF Int $VR_X', 'REF Int'), ('array', 'Int $VR_X[]', 'Int[]'),
                              ('enum', 'Cor $VR_X', 'Cor'), ('struct', 'Ponto $VR_X', 'Ponto'), ('live-struct', 'No $VR_X', 'No'), ('fback', 'Acao $VR_X', 'Acao')]:
        reject(410, 'rejeita-parametro-'+key, lib(types+f'VOID Fcc_F({param}) = "soma";\n'), 'util.akdl: linha 7: '+accepted+shown)
    for ty in ['Float', 'Char', 'Matrix', 'Cor', 'Ponto', 'No']:
        reject(410, 'rejeita-retorno-'+ty.lower(), lib(types+f'{ty} Fcc_F() = "total";\n'), 'util.akdl: linha 7: '+accepted+ty)

    # What the compiler checks in the library.
    reject(411, 'rejeita-inexistente', lib(ok), 'util.akdl: linha 1: biblioteca compilada inexistente: libx.so', native={})
    invalid = 'util.akdl: linha 1: biblioteca compilada invalida ou sem funcoes para Linux x86-64: libx.so'
    reject(411, 'rejeita-texto', lib(ok), invalid, native={}, files={'libx.so': 'INPUT(-lx)\n'})
    reject(411, 'rejeita-vazia', lib(ok), invalid, native={}, files={'libx.so': ''})
    reject(411, 'rejeita-elf-truncado', lib(ok), invalid, native={}, files={'libx.so': '\x7fELF\x02\x01\x01'})
    reject(411, 'rejeita-sem-funcoes', lib(ok), invalid, native={'libx.so': 'int dado = 1;\n'})
    reject(411, 'rejeita-pasta', lib(ok), 'util.akdl: linha 1: biblioteca compilada ilegivel: libx.so', native={}, files={'libx.so/a': ''})
    for key, symbol in [('ausente', 'nada'), ('static', 'escondida'), ('dado', 'dado'), ('importada', 'snprintf'), ('nome-akdlang', 'Fcc_TOTAL')]:
        reject(411, 'rejeita-funcao-'+key, lib(declare('Int', 'F', '', symbol)), 'util.akdl: linha 3: funcao ausente na biblioteca compilada: '+symbol)
    two = 'IMPORT_LIB "a.so";\nIMPORT_LIB "b.so";\n'
    one, other = '#include <stdint.h>\nint64_t um(void){return 1;}\n', '#include <stdint.h>\nint64_t dois(void){return 2;}\n'
    check(411, 'duas-na-mesma-lib', main('Psh >> Fcc_UM() >> Fcc_DOIS();'), {'util.akdl': lib(declare('Int', 'DOIS')+declare('Int', 'UM'), two)}, '12', native={'a.so': one, 'b.so': other})
    reject(411, 'rejeita-funcao-em-duas', lib(declare('Int', 'UM'), two), 'util.akdl: linha 4: funcao em mais de uma biblioteca compilada: um em a.so e b.so', native={'a.so': one, 'b.so': one+'\n'})
    reject(411, 'rejeita-mesmo-nome-de-arquivo', lib('', 'IMPORT_LIB "a/x.so";\nIMPORT_LIB "b/x.so";\n'), 'util.akdl: linha 2: bibliotecas compiladas com o mesmo nome: ', native={'a/x.so': one, 'b/x.so': other})
    pair = {'util.akdl': lib(ok), 'b.akdl': lib(declare('VOID', 'SOMA', 'Int'), name='OUTRA')}
    check(411, 'mesma-em-duas-libs', main('Fcc_SOMA(3); Psh >> Fcc_TOTAL();', 'IMPORT_LIB "util.akdl";\nIMPORT_LIB "b.akdl";\n'), pair, '3', native={'libx.so': TYPES})
    check(411, 'mesma-por-link', main('Fcc_SOMA(3); Psh >> Fcc_TOTAL();', 'IMPORT_LIB "util.akdl";\nIMPORT_LIB "b.akdl";\n'), {**pair, 'b.akdl': pair['b.akdl'].replace('libx.so', 'link.so.1')}, '3', native={'libx.so': TYPES}, links={'link.so.1': 'libx.so'})
    check(411, 'mesma-funcao-em-libs-distintas', main('Psh >> Fcc_A() >> Fcc_B();', 'IMPORT_LIB "util.akdl";\nIMPORT_LIB "b.akdl";\n'),
          {'util.akdl': lib(declare('Int', 'A', '', 'valor'), 'IMPORT_LIB "a.so";\n'), 'b.akdl': lib(declare('Int', 'B', '', 'valor'), 'IMPORT_LIB "b.so";\n', 'OUTRA')}, '12', native={'a.so': one.replace('um', 'valor'), 'b.so': other.replace('dois', 'valor')})

    # Loading the library when the program starts.
    def start(name, expected='', error=None, rc=0, path='libx.so', native=None, before='', **kw):
        check(412, name, main(before+'Psh >> Fcc_UM();'), {'util.akdl': lib(declare('Int', 'UM'), f'IMPORT_LIB "{path}";\n')}, expected, error, rc, native=native or {path: one}, **kw)
    start('ao-lado-do-programa', '1')
    start('no-caminho-da-compilacao', '1', path='nativas/x.so.1.2')
    start('pasta-do-executavel-primeiro', '9', path='nativas/x.so', changed={'x.so': one.replace('return 1', 'return 9')})
    start('movida-para-junto-do-executavel', '1', path='nativas/x.so', changed={'nativas/x.so': None, 'x.so': one})
    start('versao-nova', '7', changed={'libx.so': one.replace('return 1', 'return 7')})
    start('rejeita-ausente', '', 'akdLang runtime: biblioteca nao encontrada libx.so: ', 2, before='Psh >> "antes";', changed={'libx.so': None})
    start('rejeita-funcao-removida', '', 'akdLang runtime: funcao ausente na biblioteca libx.so: um', 2, before='Psh >> "antes";', changed={'libx.so': other})
    start('rejeita-dependencia-ausente', '', 'akdLang runtime: falha ao carregar biblioteca libx.so: ', 2, before='Psh >> "antes";', native={'libx.so': '#include <stdint.h>\nint64_t falta(void);\nint64_t um(void){return falta();}\n'})
    check(412, 'lib-sem-funcao-compilada', main('Psh >> 5;'), {'util.akdl': lib('')}, '5', native={'libx.so': TYPES})

    # Memory, callbacks and the rest of the language.
    call(413, 'str-copiado', declare('Str', 'REPETE', 'Str,Int'), 'Str $VR_A=Fcc_REPETE("ab",2); Str $VR_B=Fcc_REPETE("c",3); Psh >> $VR_A >> $VR_B;', 'ababccc', TEXT)
    call(413, 'str-devolve-argumento', declare('Str', 'PRIMEIRA', 'Str,Str'), 'Str $VR_A="x"+"y"; Str $VR_B=Fcc_PRIMEIRA($VR_A,"z"); $VR_A="w"; Psh >> $VR_B >> $VR_A;', 'xyw', TEXT)
    call(413, 'str-em-laco', declare('Str', 'REPETE', 'Str,Int'), 'Str $VR_S; Int $VR_I; FOR $VR_I=0; $VR_I<20000; $VR_I++ :: $VR_S=Fcc_REPETE("abc"+"d",10); ::EFOR Psh >> $VR_S;', 'abcd'*10, TEXT)
    check(413, 'rejeita-str-nulo', main('Psh >> Fcc_NULO();'), {'util.akdl': lib(declare('Str', 'NULO'))}, '', 'akdLang runtime: funcao de biblioteca retornou Str nulo: nulo\nAKD_RUNTIME ', 2, native={'libx.so': TYPES})
    check(413, 'fback', main('Psh >> Fcc_AP(Fcc_MENOS);'), {'util.akdl': lib('FBACK Int Conta(Int $VR_A, Int $VR_B);\nInt Fcc_AP(Conta $VR_F) :: ret $VR_F(9,4); ::EFcc\n'+declare('Int', 'MENOS', 'Int,Int'))}, '5', native={'libx.so': TYPES})
    curve = 'double quad(double x){return x*x-2;}\ndouble zero(double x){return x*0;}\ndouble mesmo(double x){return x;}\ndouble pequeno(double x){volatile double t=1e-300;return t*1e-300*(x+1);}\ndouble perdido(double x){volatile double t=1e-300;return x*x-2+t*1e-300;}\n'
    libs = 'CALL_LIB AKMATH;\nCALL_LIB AKSOLVER;\nCALL_LIB AKFLUX;\nIMPORT_LIB "util.akdl";\n'
    functions = lib(''.join(declare('Double', name, 'Double') for name in ['QUAD', 'ZERO', 'MESMO', 'PEQUENO', 'PERDIDO']))

    def numeric(name, body, expected='', error=None, rc=0, extra=''):
        check(413, name, main(body, libs, extra), {'util.akdl': functions}, expected, error, rc, native={'libx.so': curve})
    numeric('callback-direto', 'Double $VR_R=Fcc_BISECTION("Fcc_QUAD",0.0,2.0,1e-12,100); IF $VR_R>1.41421356 && $VR_R<1.41421357 :: Psh >> "ok"; ::EIF', 'ok')
    numeric('callback-indireto', 'Double $VR_R=Fcc_BISECTION("Fcc_F",0.0,2.0,1e-12,100); IF $VR_R>1.41421356 && $VR_R<1.41421357 :: Psh >> "ok"; ::EIF', 'ok', extra='Double Fcc_F(Double $VR_X) :: ret Fcc_QUAD($VR_X); ::EFcc\n')
    numeric('callback-zero-exato', 'Psh >> Fcc_NEWTON("Fcc_ZERO",0,1e-8,10);', '0')
    numeric('rejeita-underflow-na-biblioteca', 'Psh >> Fcc_NEWTON("Fcc_PEQUENO",0,1e-8,10);', '', 'underflow', 2)
    numeric('rejeita-underflow-em-resultado-nao-nulo', 'Psh >> Fcc_NEWTON("Fcc_PERDIDO",1,1e-8,10);', '', 'underflow', 2)
    numeric('rejeita-underflow-no-argumento', 'Psh >> Fcc_NEWTON("Fcc_F",0,1e-8,10);', '', 'underflow', 2, 'Double Fcc_F(Double $VR_X) :: ret Fcc_MESMO(Fcc_EXP(-800)); ::EFcc\n')
    everything = 'CALL_LIB AKTRIX;\nCALL_LIB AKFILE;\nIMPORT_LIB "util.akdl";\n'
    check(413, 'com-bibliotecas-nativas', main('Matrix $VT_A[2][2]={{4,1},{2,3}}; File $VR_F=Fcc_OPEN("libx.so","r"); Fcc_CLOSE($VR_F); Psh >> $VT_A[0][0] >> Fcc_METADE($VT_A[1][1]) >> " " >> Fcc_BIGINT("99999999999999999999");', everything+'CALL_LIB AKMAG;\n'),
          {'util.akdl': lib(declare('Double', 'METADE', 'Double'))}, '41.5 99999999999999999999', native={'libx.so': TYPES})
    check(413, 'erro-depois-da-chamada', '\n'+main('Int $VR_Z=0;\nPsh >> Fcc_MENOS(1,1) >> 1/$VR_Z;'), {'util.akdl': lib(declare('Int', 'MENOS', 'Int,Int'))}, '0', 'case.akdl:5: divisao Int por zero', 2, native={'libx.so': TYPES})

    # A C prototype in place of the name: int has 32 bits and the types are compared.
    narrow = '''#include <stdint.h>
#include <stdbool.h>
int soma(int a, int b) { return a + b; }
int32_t nega(int32_t a) { return -a; }
int64_t largo(int a, int64_t b) { return a + b; }
int nove(int a, int b, int c, int d, int e, int f, int g, int h, double x, int i) { return a - b + c - d + e - f + g * 10 + h * 100 + i * 1000 + (int)x; }
int letra(const char *s, bool maior, unsigned char passo) { return maior ? -(s[0] + passo) : s[0]; }
int sem(void) { return -7; }
int chamadas;
void conta(int n) { chamadas += n; }
'''

    def proto(name, declaration, body, expected='', error=None, rc=0):
        check(436, name, main(body), {'util.akdl': lib(declaration)}, expected, error, rc, native={'libx.so': narrow})
    soma = 'Int Fcc_SOMA(Int $VR_A, Int $VR_B) = "int soma(int a, int b)";\n'
    proto('int-negativo', soma, 'Psh >> Fcc_SOMA(-5,2) >> " " >> Fcc_SOMA(2147483647,-2147483648) >> " " >> Fcc_SOMA(-2147483648,0);', '-3 -1 -2147483648')
    proto('int32', 'Int Fcc_NEGA(Int $VR_A) = "int32_t nega(int32_t)";\n', 'Psh >> Fcc_NEGA(8);', '-8')
    proto('int-e-int64', 'Int Fcc_LARGO(Int $VR_A, Int $VR_B) = "int64_t largo(int, int64_t valor)";\n', 'Psh >> Fcc_LARGO(-1,9000000000);', '8999999999')
    proto('int-na-pilha', 'Int Fcc_NOVE('+', '.join(f'{"Double" if i == 8 else "Int"} $VR_P{i}' for i in range(10))+') = "int nove(int,int,int,int,int,int,int,int,double,int)";\n', 'Psh >> Fcc_NOVE(1,2,3,4,5,6,-7,-8,2.5,-9);', str(1-2+3-4+5-6-70-800-9000+2))
    proto('todos-os-tipos', 'Int Fcc_LETRA(Str $VR_S, Bool $VR_B, Byte $VR_P) = "int letra(const char *s, bool maior, unsigned char passo)";\n', 'Psh >> Fcc_LETRA("a",TRUE,Byte(3)) >> Fcc_LETRA("a",FALSE,Byte(3));', '-10097')
    proto('sem-parametros', 'Int Fcc_SEM() = "int sem(void)";\n', 'Psh >> Fcc_SEM();', '-7')
    proto('retorno-void', 'VOID Fcc_CONTA(Int $VR_N) = "void conta(int)";\n', 'Fcc_CONTA(3); Psh >> "ok";', 'ok')
    proto('fback', 'FBACK Int Conta(Int $VR_A, Int $VR_B);\nInt Fcc_AP(Conta $VR_F) :: ret $VR_F(-9,4); ::EFcc\n'+soma, 'Psh >> Fcc_AP(Fcc_SOMA);', '-5')
    for name, value in [('acima', '2147483648'), ('abaixo', '-2147483649'), ('longe', '4294967296')]:
        proto('rejeita-'+name, soma, f'Psh >> "a"; Fcc_SOMA(1,{value});', 'a', 'valor fora do int de 32 bits do C: soma\nAKD_RUNTIME ', 2)
    for name, text, error in [
            ('tipo', 'int soma(int, double)', 'prototipo C diferente da declaracao: double para Int'),
            ('retorno', 'double soma(int, int)', 'prototipo C diferente da declaracao: double para Int'),
            ('desconhecido', 'int soma(int, float)', 'tipo C nao aceito no prototipo: float'),
            ('sem-sinal', 'int soma(int, unsigned int)', 'tipo C nao aceito no prototipo: unsigned int'),
            ('ponteiro', 'int soma(int, int *)', 'tipo C nao aceito no prototipo: int *'),
            ('faltando', 'int soma(int)', 'prototipo C invalido ou com outra quantidade'),
            ('sobrando', 'int soma(int, int, int)', 'prototipo C invalido ou com outra quantidade'),
            ('variadica', 'int soma(int, int, ...)', 'prototipo C invalido ou com outra quantidade'),
            ('resto', 'int soma(int, int);', 'prototipo C invalido ou com outra quantidade'),
            ('aberto', 'int soma(int, int', 'prototipo C invalido ou com outra quantidade'),
            ('sem-nome', 'int (int, int)', 'prototipo C invalido: '),
            ('sem-tipo', '(int, int)', 'tipo C nao aceito no prototipo: '),
            ('ausente', 'int falta(int, int)', 'funcao ausente na biblioteca compilada: falta')]:
        proto('rejeita-prototipo-'+name, soma.replace('int soma(int a, int b)', text), 'Psh >> Fcc_SOMA(1,2);', '', error, 1)
