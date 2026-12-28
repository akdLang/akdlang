"""AKSTR, AKCONVERT, AKFORMAT, AKTIME and the new functions of AKFILE."""
import calendar
import datetime
from base import forms, text

UTC = datetime.timezone.utc


def register(case):
    body, show, close, near, stops, rejects = forms(case, 415, 'AKSTR')
    mixed = 'ação 😀!'
    show('tamanhos', (f'Fcc_STRLEN({text(mixed)})', len(mixed)), (f'Fcc_STRBYTES({text(mixed)})', len(mixed.encode())), ('Fcc_STRLEN("")', 0))
    show('partes', *[(f'Fcc_SUBSTR({text(mixed)},{i},{n})', mixed[i:i+n]) for i, n in [(0, 4), (2, 3), (5, 1), (7, 5), (3, 0), (4, 100)]], ('Fcc_STRAT("ação",2)', 'ã'))
    sample = 'banana maçã banana'
    show('busca', *[(f'Fcc_STRFIND({text(sample)},{text(x)},{i})', sample.find(x, i)) for x, i in [('ana', 0), ('ana', 2), ('maçã', 0), ('ban', 1), ('zz', 0), ('', 5)]],
         *[(f'Fcc_STRRFIND({text(sample)},{text(x)})', sample.rfind(x)) for x in ['ana', 'banana', 'ç', 'zz']], ('Fcc_STRCOUNT("aaaaa","aa")', 'aaaaa'.count('aa')))
    show('substituicao', ('Fcc_STRREPLACE("a-b-c","-","--")', 'a--b--c'), ('Fcc_STRREPLACE("aaa","aa","b")', 'ba'), ('Fcc_STRREPLACE("ação","ã","")', 'aço'), ('Fcc_STRREPLACE("abc","x","y")', 'abc'))
    letters = 'aÁçÇéñöþÿßµ ŀłńšŽſ αβςώΆ абвёЁїњ ạẾ ≠ 123'
    greek_final = letters.upper().replace('SS', 'ß')  # one scalar to one scalar
    show('maiusculas-e-minusculas', (f'Fcc_UPPER({text(letters)})', greek_final), ('Fcc_LOWER("AÁÇÑÖÞŸŁŠŽΑΒΩΆАБВЁЇẠẾ×")', 'AÁÇÑÖÞŸŁŠŽΑΒΩΆАБВЁЇẠẾ×'.lower()))
    show('espacos', ('"["+Fcc_TRIM(" \\t x y\\n ")+"]"', '[x y]'), ('"["+Fcc_LTRIM("  x ")+"]"', '[x ]'), ('"["+Fcc_RTRIM("  x ")+"]"', '[  x]'), ('"["+Fcc_TRIM("\u00a0\u3000ação\u2003")+"]"', '[ação]'), ('"["+Fcc_TRIM("   ")+"]"', '[]'))
    body('divisao-e-juncao', 'StrList $VR_L=Fcc_SPLIT("a,,ção,",","); Psh >> Fcc_LISTLEN($VR_L) >> Fcc_JOIN($VR_L,"|"); Fcc_LISTSET($VR_L,1,"b"); Fcc_LISTADD($VR_L,"fim"); Psh >> Fcc_JOIN($VR_L,"") >> Fcc_LISTGET($VR_L,2) >> Fcc_JOIN(Fcc_SPLIT("ção",""),"-") >> Fcc_LISTLEN(Fcc_SPLIT("",",")) >> Fcc_LISTLEN(Fcc_SPLIT("",""));', '4a||ção|abçãofimçãoç-ã-o10')
    show('comparacao', ('Fcc_STRCMP("a","b")', -1), ('Fcc_STRCMP("b","a")', 1), ('Fcc_STRCMP("a","a")', 0), ('Fcc_STRCMP("a","ab")', -1), ('Fcc_STRCMP("Z","a")', -1), ('Fcc_STRCMP("z","é")', -1),
         ('Fcc_STRICMP("AÇÃO","ação")', 0), ('Fcc_STRICMP("ab","ABC")', -1), ('Fcc_STRICMP("b","A")', 1), ('Fcc_STRICMP("ΣΑΣ","σας")', 0), ('Fcc_STARTSWITH("ação","aç")', 1), ('Fcc_STARTSWITH("a","ab")', 0), ('Fcc_ENDSWITH("ação","ão")', 1), ('Fcc_ENDSWITH("o","ao")', 0))
    show('repete-e-inverte', ('Fcc_STRREPEAT("ão",3)', 'ãoãoão'), ('Fcc_STRREPEAT("a",0)+"."', '.'), ('Fcc_STRREVERSE("ação 😀")', '😀 oãça'), ('Fcc_STRCAT("a","ção")', 'ação'))
    # AKFILE is needed for the invalid bytes: no literal can hold them.
    cases_header = 'CALL_LIB AKSTR;\nCALL_LIB AKFILE;\n'
    broken = b'a\xffb'
    case('LIB415', 'utf8-invalido-e-detectado', 'File $VR_F=Fcc_OPEN("x.txt","r"); Str $VR_S=Fcc_READ($VR_F); Psh >> Fcc_STRVALID($VR_S) >> Fcc_STRBYTES($VR_S) >> Fcc_STRVALID("ação");', lib=cases_header, expected='031', files={'x.txt': broken})
    stops_file = lambda name, code: case('LIB415', name, 'File $VR_F=Fcc_OPEN("x.txt","r"); Str $VR_S=Fcc_READ($VR_F); ' + code, lib=cases_header, expected='', rc=2, err='texto UTF-8 invalido', files={'x.txt': broken})
    for name, code in [('tamanho', 'Fcc_STRLEN($VR_S);'), ('maiusculas', 'Fcc_UPPER($VR_S);'), ('busca', 'Fcc_STRFIND($VR_S,"b",0);')]:
        stops_file('rejeita-utf8-invalido-'+name, code)
    for name, code, err in [
        ('posicao-negativa', 'Fcc_SUBSTR("abc",-1,1);', 'posicao de texto fora dos limites'), ('posicao-depois-do-fim', 'Fcc_SUBSTR("abc",4,1);', 'posicao de texto fora dos limites'),
        ('quantidade-negativa', 'Fcc_SUBSTR("abc",0,-1);', 'quantidade de caracteres negativa'), ('caractere-no-fim', 'Fcc_STRAT("abc",3);', 'posicao de texto fora dos limites'),
        ('procurado-vazio', 'Fcc_STRREPLACE("abc","","x");', 'texto procurado vazio'), ('contagem-vazia', 'Fcc_STRCOUNT("abc","");', 'texto procurado vazio'),
        ('repeticao-negativa', 'Fcc_STRREPEAT("a",-1);', 'quantidade de repeticoes negativa'), ('repeticao-enorme', 'Fcc_STRREPEAT("abcd",9000000000000000000);', 'limite de memoria Str excedido'),
        ('lista-nula', 'StrList $VR_L; Fcc_LISTLEN($VR_L);', 'StrList nulo ou nao inicializado'), ('indice-da-lista', 'Fcc_LISTGET(Fcc_LISTNEW(),0);', 'indice StrList fora dos limites')]:
        stops('rejeita-'+name, code, err)
    body('coleta-de-listas', 'Int $VR_I; StrList $VR_K=Fcc_LISTNEW(); FOR $VR_I=0; $VR_I<3000; $VR_I++ :: StrList $VR_L=Fcc_SPLIT(Fcc_STRREPEAT("ab,",400),","); Fcc_LISTADD($VR_K,Fcc_LISTGET($VR_L,$VR_I%400)); ::EFOR Psh >> Fcc_LISTLEN($VR_K) >> Fcc_LISTGET($VR_K,2999);', '3000ab')
    case('LIB415', 'lista-em-live-struct-e-funcao', source='CALL_LIB AKSTR;\nLIVE STRUCT No :: StrList $VR_L; ::ESTRUCT\nStrList Fcc_FAZ(Str $VR_S) :: ret Fcc_SPLIT($VR_S," "); ::EFcc\nVoid Fcc_POE(REF StrList $VR_L) :: Fcc_LISTADD($VR_L,"novo"); ::EFcc\nInt Fcc_MAIN() ::\n No $VR_N; $VR_N.$VR_L=Fcc_FAZ("a b"); Fcc_POE(REF $VR_N.$VR_L); Int $VR_I; FOR $VR_I=0; $VR_I<600; $VR_I++ :: Str $VR_S=Fcc_STRREPEAT("x",3000); ::EFOR Psh >> Fcc_JOIN($VR_N.$VR_L,",") >> ($VR_N.$VR_L==NULL) >> ($VR_N.$VR_L!=NULL); ret 0; ::EFcc\n', expected='a,b,novo01')
    call = 'chamada Void sem valor: use como instrucao'
    rejects('rejeita-sem-importar', 'Psh >> Fcc_STRLEN("a");', 'funcao inexistente: Fcc_STRLEN; importe CALL_LIB AKSTR;', header='')
    rejects('rejeita-tipo-sem-importar', 'StrList $VR_L;', 'instrucao nao suportada', header='')
    rejects('rejeita-argumento', 'Psh >> Fcc_STRLEN(1);', 'tipos incompativeis: esperado Str, recebido Int')
    rejects('rejeita-falta-argumento', 'Psh >> Fcc_STRCAT("a");', "esperado ','")
    rejects('rejeita-void-em-expressao', 'Psh >> Fcc_LISTADD(Fcc_LISTNEW(),"a");', call)
    rejects('rejeita-imprimir-lista', 'Psh >> Fcc_LISTNEW();', 'Psh nao imprime objeto de biblioteca: StrList')
    rejects('rejeita-funcao-repetida', '', 'funcao duplicada ou reservada', extra='Int Fcc_STRLEN() :: ret 1; ::EFcc')
    case('LIB415', 'nome-livre-sem-importar', 'Psh >> Fcc_STRLEN();', extra='Int Fcc_STRLEN() :: ret 7; ::EFcc', expected='7')
    case('LIB415', 'nome-de-tipo-livre-sem-importar', source='ENUM Json :: SIM, NAO ::EENUM\nInt Fcc_MAIN() :: Json $VR_J=NAO; Psh >> Str($VR_J); ret 0; ::EFcc\n', expected='NAO')

    body, show, close, near, stops, rejects = forms(case, 416, 'AKCONVERT')
    big, low = 2**63-1, -2**63
    show('texto-para-int', ('Fcc_PARSEINT("ff",16)', 255), ('Fcc_PARSEINT("0xFF",16)', 255), ('Fcc_PARSEINT("-0b101",2)', -5), ('Fcc_PARSEINT("+0o17",8)', 15), ('Fcc_PARSEINT("zz",36)', 35*36+35), ('Fcc_PARSEINT("0",10)', 0), (f'Fcc_PARSEINT("{big}",10)', big), (f'Fcc_PARSEINT("{low}",10)', low), ('Fcc_PARSEINT("-8000000000000000",16)', low))
    show('validacao-de-int', *[(f'Fcc_CANINT({text(s)},{b})', v) for s, b, v in [('12', 10, 1), ('', 10, 0), ('-', 10, 0), ('0x', 16, 0), ('0x1', 10, 0), ('12', 2, 0), (' 1', 10, 0), ('1 ', 10, 0), (str(big+1), 10, 0), (str(low-1), 10, 0), ('1.0', 10, 0), ('1'*200, 10, 0), ('--1', 10, 0)]])
    show('int-para-base', ('Fcc_TOBASE(-255,16)', '-FF'), (f'Fcc_TOBASE(-{big}-1,2)', '-1'+'0'*63), ('Fcc_TOBASE(35,36)', 'Z'), ('Fcc_TOBASE(0,2)', '0'), ('Fcc_TOHEX(255,4)', '00FF'), ('Fcc_TOHEX(-1,0)', 'F'*16), ('Fcc_TOBIN(5,8)', '00000101'), ('Fcc_TOOCT(8,0)', '10'), ('Fcc_TOBIN(-1,0)', '1'*64))
    show('booleanos', *[(f'Fcc_CANBOOL("{s}")', v) for s, v in [('TRUE', 1), ('false', 1), ('0', 1), ('sim', 0), ('', 0)]], ('Fcc_PARSEBOOL("TRUE")', 1), ('Fcc_PARSEBOOL("0")', 0), ('Fcc_BOOLSTR(3>2)', 'TRUE'), ('Fcc_BOOLSTR(FALSE)', 'FALSE'))
    show('limites', ('Fcc_FITSINT(9223372036854774784.0)', 1), ('Fcc_FITSINT(9223372036854775808.0)', 0), ('Fcc_FITSINT(-9223372036854775808.0)', 1), ('Fcc_FITSINT(1.5)', 0), ('Fcc_FITSINT(0.0/0.0)', 0), ('Fcc_FITSBYTE(255)', 1), ('Fcc_FITSBYTE(-1)', 0), ('Fcc_FITSCHAR(55296)', 0), ('Fcc_FITSCHAR(128512)', 1), (f'Fcc_ISEXACT({2**53+1})', 0), (f'Fcc_ISEXACT({2**53})', 1), (f'Fcc_ISEXACT({big})', 0), ('Fcc_CLAMP(15,0,10)', 10), ('Fcc_CLAMP(-5,0,10)', 0), ('Fcc_CLAMP(5,0,10)', 5))
    show('arredondamento', ('Fcc_ROUNDINT(2.5)', 3), ('Fcc_ROUNDINT(-2.5)', -3), ('Fcc_ROUNDINT(0.49999999999999994)', 0), ('Fcc_ROUNDINT(2.4)', 2))
    show('double-e-texto', *[(f'Fcc_DOUBLESTR({x!r},0)', s) for x, s in [(0.1, '0.1'), (1/3, repr(1/3)), (1e300, '1e+300'), (100.0, '100'), (1e16, '1e+16'), (0.00001, '0.00001'), (123456.789, '123456.789')]], ('Fcc_DOUBLESTR(3.14159,3)', '3.14'), ('Fcc_DOUBLESTR(Fcc_BITSDOUBLE(1),0)', '5e-324'), *[(f'Fcc_CANDOUBLE("{s}")', v) for s, v in [('1.5', 1), ('1e400', 0), ('inf', 0), ('.5', 1), ('1e', 0), ('', 0)]])
    show('bits', ('Fcc_DOUBLEBITS(1.0)', 0x3ff0000000000000), ('Fcc_BITSDOUBLE(Fcc_DOUBLEBITS(0.1))==0.1', 1), ('Fcc_BITSDOUBLE(4607182418800017408)', 1))
    for name, code, err in [('texto', 'Fcc_PARSEINT("12x",10);', 'texto Int invalido para a base'), ('intervalo', f'Fcc_PARSEINT("{big+1}",10);', 'texto Int fora do intervalo'), ('base', 'Fcc_PARSEINT("1",37);', 'base numerica entre 2 e 36'), ('bool', 'Fcc_PARSEBOOL("sim");', 'texto Bool invalido'), ('arredondamento', 'Fcc_ROUNDINT(1e19);', 'conversao para Int fora do intervalo'), ('nan', 'Fcc_ROUNDINT(0.0/0.0);', 'conversao para Int fora do intervalo'), ('digitos', 'Fcc_TOHEX(1,65);', 'quantidade de digitos entre 0 e 64'), ('limites-invertidos', 'Fcc_CLAMP(1,3,2);', 'limites invertidos'), ('significativos', 'Fcc_DOUBLESTR(1.0,18);', 'digitos significativos entre 0 e 17')]:
        stops('rejeita-'+name, code, err)

    # Inside a numerical method, a result keeps the underflow mark of its arguments.
    def inside(name, body, call, expected='', **kw):
        case('LIB416', name, call, lib='CALL_LIB AKCONVERT;\nCALL_LIB AKSOLVER;\nCALL_LIB AKMATH;\n', extra=f'Double Fcc_F(Double $VR_X) :: ret {body}; ::EFcc\n', expected=expected, **kw)
    root = 'Psh >> (Fcc_ABS(Fcc_BISECTION("Fcc_F",0.0,2.0,1e-12,100)-1.4142135623730951)<1e-11);'
    inside('dentro-de-metodo', 'Fcc_BITSDOUBLE(Fcc_DOUBLEBITS($VR_X*$VR_X-2))', root, '1')
    inside('texto-dentro-de-metodo', 'Double(Fcc_DOUBLESTR($VR_X*$VR_X-2,17))', root, '1')
    inside('rejeita-underflow-em-metodo', 'Fcc_BITSDOUBLE(Fcc_DOUBLEBITS(Fcc_EXP(-800)))', 'Fcc_NEWTON("Fcc_F",0,1e-8,10);', err='underflow', rc=2)
    inside('zero-exato-em-metodo', 'Fcc_BITSDOUBLE(Fcc_DOUBLEBITS(0.0*$VR_X))', 'Psh >> Fcc_NEWTON("Fcc_F",0,1e-8,10);', '0')
    body, show, close, near, stops, rejects = forms(case, 417, 'AKFORMAT')
    show('casas-decimais', *[(f'Fcc_FMTFIXED({x!r},{n})', f'{x:.{n}f}') for x, n in [(3.14159, 2), (2.5, 0), (3.5, 0), (0.125, 2), (-1234.5678, 3), (1e22, 0), (1e-7, 10)]], ('Fcc_FMTFIXED(-0.001,2)', '0.00'))
    show('cientifica', *[(f'Fcc_FMTSCI({x!r},{n})', f'{x:.{n}e}') for x, n in [(12345.678, 3), (0.0, 2), (-1e-300, 0), (9.9996, 3)]])
    show('separadores', ('Fcc_FMTINT(1234567,".")', '1.234.567'), ('Fcc_FMTINT(-123,",")', '-123'), ('Fcc_FMTINT(-1000," ")', '-1 000'), (f'Fcc_FMTINT(-{2**63-1}-1,".")', '-9.223.372.036.854.775.808'), ('Fcc_FMTNUM(1234567.891,2,",",".")', '1.234.567,89'), ('Fcc_FMTNUM(-999.999,2,",",".")', '-1.000,00'), ('Fcc_FMTNUM(0.5,0,",",".")', '0'), ('Fcc_FMTNUM(1e6,1,".","")', '1000000.0'))
    show('percentual-e-monetario', ('Fcc_FMTPERCENT(0.125,1)', '12.5%'), ('Fcc_FMTPERCENT(-1.5,0)', '-150%'), ('Fcc_FMTMONEY(123456789,"R$ ",",",".")', 'R$ 1.234.567,89'), ('Fcc_FMTMONEY(-5,"$",".",",")', '-$0.05'), (f'Fcc_FMTMONEY({2**63-1},"",".","")', '92233720368547758.07'))
    show('alinhamento', ('Fcc_PADLEFT("ção",6,".")', '...ção'), ('Fcc_PADRIGHT("ção",6,"→")', 'ção→→→'), ('Fcc_CENTER("ab",7,"-")', '--ab---'), ('Fcc_PADLEFT("abc",2,"x")', 'abc'), ('Fcc_ZEROFILL(7,3)', '007'), ('Fcc_ZEROFILL(-7,3)', '-007'), ('Fcc_ZEROFILL(1234,2)', '1234'))
    for name, code, err in [('nan', 'Fcc_FMTFIXED(0.0/0.0,2);', 'AKFORMAT requer valores finitos'), ('infinito', 'Fcc_FMTPERCENT(1e307,2);', 'AKFORMAT requer valores finitos'), ('casas', 'Fcc_FMTFIXED(1.0,101);', 'casas decimais entre 0 e 100'), ('preenchimento', 'Fcc_PADLEFT("a",5,"xy");', 'preenchimento requer um caractere'), ('largura', 'Fcc_PADLEFT("a",-1,"x");', 'largura de campo invalida')]:
        stops('rejeita-'+name, code, err)

    body, show, close, near, stops, rejects = forms(case, 418, 'AKTIME')
    stamps = [(1970, 1, 1, 0, 0, 0), (2000, 2, 29, 12, 30, 45), (1969, 12, 31, 23, 59, 59), (2100, 3, 1, 0, 0, 0), (1, 1, 1, 0, 0, 0), (9999, 12, 31, 23, 59, 59), (2026, 12, 24, 15, 0, 1)]
    epoch = lambda f: calendar.timegm(datetime.datetime(*f).timetuple())
    show('data-para-instante', *[(f'Fcc_DATEUTC({",".join(map(str, f))})', epoch(f)) for f in stamps])
    show('instante-para-data', *[(f'Fcc_TIMEISO({epoch(f)})', '%04d-%02d-%02dT%02d:%02d:%02dZ' % f) for f in stamps])
    when = datetime.datetime(2024, 2, 29, 7, 8, 9, tzinfo=UTC); at = int(when.timestamp())
    show('partes', *[(f'Fcc_TIMEPART({at},"{k}",TRUE)', v) for k, v in [('year', 2024), ('month', 2), ('day', 29), ('hour', 7), ('minute', 8), ('second', 9), ('weekday', when.isoweekday() % 7), ('yearday', 60)]])
    show('formato', (f'Fcc_TIMEFORMAT({at},"%d/%m/%Y às %H:%M:%S (%j %w) %z 100%%",TRUE)', '29/02/2024 às 07:08:09 (060 4) +0000 100%'))
    show('leitura', (f'Fcc_TIMEPARSE("29/02/2024 07:08:09","%d/%m/%Y %H:%M:%S",TRUE)=={at}', 1), (f'Fcc_TIMEPARSE("2024-02-29T04:08:09-03:00","%Y-%m-%dT%H:%M:%S%z",FALSE)=={at}', 1), ('Fcc_TIMEPARSE("20240229","%Y%m%d",TRUE)', epoch((2024, 2, 29, 0, 0, 0))))
    show('validacao', *[(f'Fcc_TIMEVALID("{s}","%Y-%m-%d")', v) for s, v in [('2024-02-29', 1), ('2023-02-29', 0), ('2024-13-01', 0), ('2024-1-01', 0), ('2024-01-01x', 0), ('', 0), ('0000-01-01', 0)]], ('Fcc_TIMEVALID("10:00","%H:%M")', 0))
    show('calculos', *[(f'Fcc_ISLEAP({y})', int(calendar.isleap(y))) for y in [1900, 2000, 2023, 2024, 4]], *[(f'Fcc_DAYSINMONTH({y},{m})', calendar.monthrange(y, m)[1]) for y, m in [(2023, 2), (2024, 2), (2024, 12), (1900, 2)]],
         ('Fcc_TIMEDIFF(100,250)', -150), (f'Fcc_DAYDIFF({at},{at-7*3600-9*60})', 1), ('Fcc_DAYDIFF(-1,0)', -1), ('Fcc_TIMEISO(Fcc_ADDMONTHS(Fcc_DATEUTC(2024,1,31,5,6,7),1))', '2024-02-29T05:06:07Z'), ('Fcc_TIMEISO(Fcc_ADDMONTHS(Fcc_DATEUTC(2024,3,31,0,0,0),-13))', '2023-02-28T00:00:00Z'), ('Fcc_ADDDAYS(0,-2)', -172800))
    body('relogios', 'Int $VR_A=Fcc_MONOTONIC(); Int $VR_U=Fcc_NOW(); Int $VR_M=Fcc_NOWMS(); Fcc_SLEEP(30); Int $VR_D=Fcc_MONOTONIC()-$VR_A; Psh >> ($VR_D>=30000000) >> ($VR_U>1700000000) >> ($VR_M/1000-$VR_U<=1);', '111')
    body('fuso-local-coerente', 'Int $VR_T=Fcc_DATELOCAL(2024,6,1,12,0,0); Psh >> Fcc_TIMEPART($VR_T,"hour",FALSE) >> ($VR_T+Fcc_UTCOFFSET($VR_T)==Fcc_DATEUTC(2024,6,1,12,0,0)) >> (Fcc_TIMEPARSE("2024-06-01 12","%Y-%m-%d %H",FALSE)==$VR_T);', '1211')
    for name, code, err in [('dia', 'Fcc_DATEUTC(2023,2,29,0,0,0);', 'dia invalido para o mes'), ('mes', 'Fcc_DAYSINMONTH(2023,13);', 'mes entre 1 e 12'), ('ano', 'Fcc_ISLEAP(0);', 'ano entre 1 e 9999'), ('hora', 'Fcc_DATEUTC(2023,2,2,24,0,0);', 'hora invalida'), ('instante', 'Fcc_TIMEISO(253402300800);', 'instante fora dos anos 1 a 9999'), ('formato', 'Fcc_TIMEFORMAT(0,"%B",TRUE);', 'formato de data aceita'), ('texto', 'Fcc_TIMEPARSE("x","%Y%m%d",TRUE);', 'data invalida para o formato'), ('parte', 'Fcc_TIMEPART(0,"mes",TRUE);', 'parte de data'), ('meses', 'Fcc_ADDMONTHS(0,-30000);', 'instante fora dos anos 1 a 9999'), ('espera', 'Fcc_SLEEP(-1);', 'tempo de espera negativo')]:
        stops('rejeita-'+name, code, err)

    body, show, close, near, stops, rejects = forms(case, 419, 'AKFILE AKSTR')
    data = bytes(range(256))
    body('binario-ida-e-volta', 'File $VR_A=Fcc_FILEOPEN("a.bin","r"); File $VR_B=Fcc_FILEOPEN("b.bin","w"); Int $VR_V[100]; Int $VR_N=Fcc_READBYTES($VR_A,$VR_V); WHILE $VR_N>0 :: Psh >> Fcc_WRITEBYTES($VR_B,$VR_V,$VR_N) >> " "; $VR_N=Fcc_READBYTES($VR_A,$VR_V); ::EWHILE Psh >> $VR_N >> Fcc_CLOSE($VR_A) >> Fcc_CLOSE($VR_B);', '100 100 56 011', files={'a.bin': data}, after={'b.bin': data})
    body('posicao', 'File $VR_A=Fcc_FILEOPEN("a.bin","r+"); Int $VR_V[2]; Fcc_SEEK($VR_A,200); Fcc_READBYTES($VR_A,$VR_V); Psh >> $VR_V[1] >> " " >> Fcc_TELL($VR_A); Fcc_SEEK($VR_A,1); $VR_V[0]=7; Fcc_WRITEBYTES($VR_A,$VR_V,1); Psh >> Fcc_FLUSH($VR_A); Fcc_CLOSE($VR_A);', '201 2021', files={'a.bin': data}, after={'a.bin': b'\0\x07'+data[2:]})
    body('informacoes', 'Psh >> Fcc_FILESIZE("a.bin") >> " " >> Fcc_FILESIZE("nada") >> " " >> Fcc_FILEERR() >> " " >> Fcc_CHMOD("a.bin",256) >> Fcc_FILEMODE("a.bin") >> " " >> (Fcc_FILETIME("a.bin")>1700000000) >> Fcc_ISDIR(".") >> Fcc_ISDIR("a.bin") >> Fcc_CANREAD("a.bin") >> Fcc_CANREAD("nada");', '256 -1 No such file or directory 1256 11010', files={'a.bin': data})
    body('copia-move-renomeia', 'Psh >> Fcc_FILECOPY("a.bin","b.bin") >> Fcc_RENAME("b.bin","c.bin") >> Fcc_MKDIR("p") >> Fcc_FILEMOVE("c.bin","p/d.bin") >> Fcc_EXISTS("b.bin") >> Fcc_EXISTS("c.bin") >> Fcc_FILESIZE("p/d.bin");', '111100256', files={'a.bin': data}, after={'p/d.bin': data, 'a.bin': data})
    body('pastas', 'Psh >> Fcc_MKDIR("p") >> Fcc_MKDIR("p") >> Fcc_MKDIR("p/é") >> Fcc_RMDIR("p"); File $VR_F=Fcc_OPEN("p/a","w"); Fcc_CLOSE($VR_F); Psh >> Fcc_JOIN(Fcc_DIRLIST("p"),",") >> (Fcc_DIRLIST("nada")==NULL) >> Fcc_DELETE("p/a") >> Fcc_RMDIR("p/é") >> Fcc_RMDIR("p") >> Fcc_ISDIR("p");', '1010a,é11110')
    body('copia-para-si-preserva', 'Psh >> Fcc_FILECOPY("a.bin","a.bin") >> Fcc_FILECOPY("a.bin","./a.bin") >> Fcc_FILECOPY("nada","b.bin") >> Fcc_EXISTS("b.bin") >> Fcc_FILECOPY(".","b.bin");', '00000', files={'a.bin': data}, after={'a.bin': data})
    body('abertura-falha-sem-parar', 'Psh >> (Fcc_FILEOPEN("nada","r")==NULL) >> (Fcc_FILEOPEN(".","r")==NULL) >> " " >> Fcc_FILEERR();', '11 Is a directory')
    body('nomes-novos-nao-reservam', 'Psh >> Fcc_RENAME(2) >> Fcc_FILESIZE("a.bin");', '4256', files={'a.bin': data}, extra='Int Fcc_RENAME(Int $VR_X) :: ret 2*$VR_X; ::EFcc')
    stops('rejeita-modo', 'Fcc_FILEOPEN("a","x");', 'modo de arquivo: r, w, a, r+, w+ ou a+')
    stops('rejeita-byte', 'Int $VR_V[1]={256}; File $VR_F=Fcc_FILEOPEN("a","w"); Fcc_WRITEBYTES($VR_F,$VR_V,1);', 'Byte fora do intervalo 0..255')
    stops('rejeita-quantidade', 'Int $VR_V[1]; File $VR_F=Fcc_FILEOPEN("a","w"); Fcc_WRITEBYTES($VR_F,$VR_V,2);', 'quantidade de bytes maior que o array')
    stops('rejeita-arquivo-fechado', 'File $VR_F=Fcc_FILEOPEN("a","w"); Fcc_CLOSE($VR_F); Fcc_TELL($VR_F);', 'File nulo ou fechado')
    rejects('rejeita-array-de-outro-tipo', 'Double $VR_V[1]; File $VR_F; Fcc_READBYTES($VR_F,$VR_V);', 'tipos incompativeis: esperado Int[], recebido Double[]')
