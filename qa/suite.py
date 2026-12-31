#!/usr/bin/env python3
"""akdLang alpha.5 black-box QA. Python is required only for these tests."""
import argparse, collections, json, math, os, pathlib, random, struct, subprocess, sys, tempfile, time, xml.etree.ElementTree as ET
os.environ['AKDLANG_LANG'] = 'C'  # the tests check the reference texts
if not __debug__:
    raise SystemExit("Execute sem -O/PYTHONOPTIMIZE: os testes usam assert.")
ROOT = pathlib.Path(__file__).resolve().parents[1]
P = argparse.ArgumentParser(); P.add_argument('--compiler', default=str(ROOT/'akdlangc')); P.add_argument('--report',default=str(ROOT/'qa-results')); P.add_argument('--seed',type=int,default=20261215); args=P.parse_args()
COMPILER=str(pathlib.Path(args.compiler).resolve()); REPORT=pathlib.Path(args.report).resolve(); REPORT.mkdir(parents=True,exist_ok=True)
rng=random.Random(args.seed); results=[]; cases=[]
MIN=-(2**63); MAX=2**63-1

def program(body,lib='',extra=''):
    return lib+'\nInt Fcc_MAIN () ::\n'+body+'\nret 0;\n::EFcc\n'+extra

def expr(e): return 'Psh >> ('+e+') \\L;'
def case(cat,name,body=None,*,source=None,lib='',extra='',expected=None,number=None,rc=0,err=None,compile_error=False,stdin='',files=None,after=None,links=None,native=None,changed=None,argv=None):
    cases.append(dict(cat=cat,name=name,source=source if source is not None else program(body,lib,extra),expected=expected,number=number,rc=rc,err=err,compile_error=compile_error,stdin=stdin,files=files or {},after=after or {},links=links or {},native=native or {},changed=changed or {},**({'argv':argv} if argv else {})))

def exact(cat,name,e,val,lib=''): case(cat,name,expr(e),expected=str(val)+'\n',lib=lib)
def num(cat,name,e,val,lib='CALL_LIB MATH;'): case(cat,name,expr(e),number=val,lib=lib)
def reject(name,body,msg=None,**kw): case('compilacao negativa',name,body,compile_error=True,err=msg,**kw)
def runtime(cat,name,body,msg,**kw): case(cat,name,body,rc=2,err=msg,**kw)
# Independent Python integer oracles, including C-style signed division/remainder.
for i in range(80):
    a=rng.randint(-1000000,1000000); b=rng.choice([x for x in range(-99,100) if x]); op=rng.choice(['+','-','*','/','%','<','<=','>','>=','==','!='])
    q=abs(a)//abs(b)*(1 if a*b>=0 else -1)
    v={'/':q,'%':a-q*b}.get(op)
    if v is None: v=int(eval(f'a {op} b'))  # fixed operators, generated integers only
    exact('inteiros diferenciais',f'int_{i:03}',f'({a}) {op} ({b})',v)
for i in range(25):
    a=rng.randint(-100,100); b=rng.randint(-100,100); c=rng.randint(-100,100)
    exact('precedencia',f'preced_{i:02}',f'({a}) + ({b}) * ({c})',a+b*c)
for name,e,v in [('pot_assoc','2 ^ 3 ^ 2',512),('pot_sinal','-2 ^ 2',-4),('pot_parenteses','(-2) ^ 2',4),('pot_zero','0 ^ 0',1),('int_max',str(MAX),MAX),('int_min',f'(-{MAX} - 1)',MIN),('mod_neg','-7 % 3',-1),('div_neg','7 / -3',-2),('and_curto','0 && (1 / 0)',0),('or_curto','1 || (1 / 0)',1),('not_zero','!0',1),('not_neg','!-2',0),('bool','TRUE && !FALSE',1)]: exact('fronteiras inteiras',name,e,v)
for name,e in [('add_max',f'{MAX}+1'),('sub_min',f'(-{MAX}-1)-1'),('mul_max',f'{MAX}*2'),('neg_min',f'-(-{MAX}-1)'),('div_min',f'(-{MAX}-1)/-1'),('mod_min',f'(-{MAX}-1)%-1'),('pow_max','2^63')]: runtime('erros inteiros',name,expr(e),'overflow Int')
for op in ['/', '%']: runtime('erros inteiros','zero_'+('div' if op=='/' else 'mod'),expr('10'+op+'0'),'divisao Int por zero')
runtime('erros inteiros','inc_max',f'Int $VR_A={MAX}; $VR_A++;','overflow Int'); runtime('erros inteiros','dec_min',f'Int $VR_A=-{MAX}-1; $VR_A--;','overflow Int')
# Numeric comparisons use tight relative/absolute tolerance, not string equality.
for i in range(50):
    a=rng.uniform(-20,20); b=rng.uniform(.1,20); op=rng.choice(['+','-','*','/']); v=eval(f'a {op} b')
    num('double diferencial',f'double_{i:02}',f'({a!r}) {op} ({b!r})',v,'')
for name,fn,values in [('SQRT',math.sqrt,[0,.25,2,100,1e-200]),('SIN',math.sin,[-3,-.1,0,.5,3,100]),('COS',math.cos,[-3,0,.5,3,100]),('TAN',math.tan,[-1,0,.5,1]),('LN',math.log,[.01,1,2,100]),('LOG',math.log10,[.01,1,2,100]),('LOG10',math.log10,[.5,10]),('EXP',math.exp,[-100,-1,0,1,10]),('FLOOR',math.floor,[-2.9,-.1,0,1.9]),('CEIL',math.ceil,[-2.9,-.1,0,1.9]),('ABS',abs,[-3.5,0.,2.5])]:
    for i,x in enumerate(values): num('biblioteca MATH',f'{name}_{i}',f'Fcc_{name}({float(x)!r})',fn(x))
for i,(a,b) in enumerate([(2.,-3.),(.5,2.5),(10.,0.),(-2.,3.),(1.2,10.)]): num('biblioteca MATH',f'pow_{i}',f'Fcc_POW({a},{b})',math.pow(a,b))
for name,e,v in [('pi','PI',math.pi),('e','E',math.e),('nan','Fcc_ISNAN(Fcc_SQRT(-1.0))',1),('inf','Fcc_ISFINITE(1.0/0.0)',0),('finite','Fcc_ISFINITE(0.0)',1),('nan_cmp','Fcc_SQRT(-1.0)==Fcc_SQRT(-1.0)',0),('nan_neq','Fcc_SQRT(-1.0)!=Fcc_SQRT(-1.0)',1)]: num('biblioteca MATH',name,e,v)
for i,x in enumerate([0.1,-0.1,16777217.,1.25,-12345.125,1e-30,1e30]):
    f=struct.unpack('f',struct.pack('f',x))[0]; case('conversoes',f'float_{i}',f'Float $VR_F={x!r}; Double $VR_D=$VR_F; '+expr('$VR_D'),number=f)
for i,x in enumerate([-2.9,-.1,0.,1.9,1e8,-1e8]): case('conversoes',f'trunc_{i}',f'Int $VR_I={x!r}; '+expr('$VR_I'),expected=str(int(x))+'\n')
for i,x in enumerate(['1e30','-1e30','1.0/0.0','0.0/0.0']): runtime('conversoes',f'bad_int_{i}',f'Int $VR_I={x};','conversao para Int fora do intervalo')
# Arrays: fixed size, zero fill, writes, type conversions, limits.
for ty in ['Int','Float','Double']:
    for n in [1,2,17,8192]:
        case('arrays',f'{ty}_{n}',f'{ty} $VR_A[{n}]; $VR_A[{n-1}]=7; Psh >> $VR_A[0] >> " " >> $VR_A[{n-1}] \\L;',expected=('7 7\n' if n==1 else '0 7\n'))
    for idx in [-1,3,MAX,MIN+1]: runtime('arrays',f'{ty}_bad_{idx}',f'{ty} $VR_A[3]; '+expr(f'$VR_A[{idx}]'),'indice de array fora dos limites')
for i in range(10):
    vals=[rng.randint(-100,100) for _ in range(rng.randint(1,30))]; n=len(vals)
    case('arrays',f'soma_{i}',f'Int $VR_A[{n}]={{'+','.join(map(str,vals))+'}; Int $VR_S=0; Int $VR_I; FOR $VR_I=0; $VR_I<'+str(n)+'; $VR_I++ :: $VR_S=$VR_S+$VR_A[$VR_I]; ::EFOR '+expr('$VR_S'),expected=str(sum(vals))+'\n')
case('arrays','limite_slots','Int $VR_A[8192]; Int $VR_B[8192]; $VR_A[8191]=9; $VR_B[0]=5; '+expr('$VR_A[8191]+$VR_B[0]'),expected='14\n')
# Function/control interaction.
for n in [0,1,2,5,10,20]: case('funcoes',f'fib_{n}',expr(f'Fcc_FIB({n})'),extra='Int Fcc_FIB(Int $VR_N) :: IF $VR_N<2 :: ret $VR_N; ::EIF ret Fcc_FIB($VR_N-1)+Fcc_FIB($VR_N-2); ::EFcc',expected=str(round(((1+math.sqrt(5))/2)**n/math.sqrt(5)))+'\n')
case('funcoes','args_ordem',expr('Fcc_F(2,3,4)'),extra='Int Fcc_F(Int $VR_A, Int $VR_B, Int $VR_C) :: ret $VR_A*100+$VR_B*10+$VR_C; ::EFcc',expected='234\n')
case('funcoes','mutua',expr('Fcc_PAR(12)'),extra='Int Fcc_PAR(Int $VR_N) :: IF $VR_N==0 :: ret 1; ::EIF ret Fcc_IMPAR($VR_N-1); ::EFcc Int Fcc_IMPAR(Int $VR_N) :: IF $VR_N==0 :: ret 0; ::EIF ret Fcc_PAR($VR_N-1); ::EFcc',expected='1\n')
case('controle','for_vazio','Int $VR_I; FOR $VR_I=2; $VR_I<1; $VR_I++ :: ret 9; ::EFOR '+expr('$VR_I'),expected='2\n')
case('controle','while_vazio','WHILE 0 :: ret 9; ::EWHILE '+expr('7'),expected='7\n')
case('controle','for_aninhado','Int $VR_I; Int $VR_J; Int $VR_S=0; FOR $VR_I=0; $VR_I<4; $VR_I++ :: FOR $VR_J=0; $VR_J<3; $VR_J++ :: $VR_S=$VR_S+$VR_I*$VR_J; ::EFOR ::EFOR '+expr('$VR_S'),expected='18\n')
# Strings and I/O: byte-preservation, aliasing, EOF, isolated fixtures.
for i,(s,t) in enumerate([('',''),('ak','d'),('ação',' matemática'),('a'*300,'b'*300),('IF','::EFcc'),(' ','\t')]):
    def lit(x): return json.dumps(x,ensure_ascii=False)
    case('strings',f'concat_{i}',f'Str $VR_A={lit(s)}; Str $VR_B={lit(t)}; '+expr('$VR_A+$VR_B'),expected=s+t+'\n')
case('strings','escape','Psh >> "a\\n\\t\\\"\\\\b" \\L;',expected='a\n\t"\\b\n')
case('strings','alias','Str $VR_A="a"; Str $VR_B=$VR_A; $VR_A=$VR_A+"b"; Psh >> $VR_A >> " " >> $VR_B \\L;',expected='ab a\n')
case('strings','comparacao','Psh >> ("abc"=="ab"+"c") >> " " >> ("a"!="A") \\L;',expected='1 1\n')
for i,content in enumerate([b'',b'\n',b'a\r\nb\r\n',b'a\n\nlast',b'x'*10000,b'utf8: \xc3\xa7\n']):
    lines=content.split(b'\n'); lines=lines[:-1] if lines[-1]==b'' else lines
    out=''.join('['+s.removesuffix(b'\r').decode()+']\n' for s in lines)+'1\n'
    case('FILE',f'linhas_{i}','File $VR_H=Fcc_OPEN("input.txt","r"); Str $VR_L; WHILE Fcc_READLINE($VR_H,$VR_L) :: Psh >> "[" >> $VR_L >> "]" \\L; ::EWHILE '+expr('Fcc_EOF($VR_H)')+' Fcc_CLOSE($VR_H);',lib='CALL_LIB FILE;',files={'input.txt':content},expected=out)
for mode,original,expected in [('w',b'old',b'novo'),('a',b'old',b'oldnovo')]: case('FILE','modo_'+mode,f'File $VR_H=Fcc_OPEN("input.txt","{mode}"); '+expr('Fcc_WRITE($VR_H,"novo")')+' Fcc_CLOSE($VR_H);',lib='CALL_LIB FILE;',files={'input.txt':original},after={'input.txt':expected},expected='4\n')
case('FILE','eof_sem_consumir','File $VR_H=Fcc_OPEN("input.txt","r"); Psh >> Fcc_EOF($VR_H) >> Fcc_EOF($VR_H) >> Fcc_READ($VR_H) >> Fcc_EOF($VR_H) \\L; Fcc_CLOSE($VR_H);',lib='CALL_LIB FILE;',files={'input.txt':b'abc'},expected='00abc1\n')
case('FILE','modo_invalido',expr('Fcc_OPEN("input.txt","rb")==NULL'),lib='CALL_LIB FILE;',expected='1\n')
case('FILE','delete_ausente',expr('Fcc_DELETE("absent.txt")'),lib='CALL_LIB FILE;',expected='0\n')
case('FILE','unicode_bytes','File $VR_H=Fcc_OPEN("input.txt","w"); '+expr('Fcc_WRITE($VR_H,"ação")')+' Fcc_CLOSE($VR_H);',lib='CALL_LIB FILE;',expected='6\n',after={'input.txt':'ação'.encode()})
runtime('FILE','nul','File $VR_H=Fcc_OPEN("input.txt","r"); '+expr('Fcc_READ($VR_H)'),'byte NUL',lib='CALL_LIB FILE;',files={'input.txt':b'a\x00b'})
runtime('FILE','alias_fechado','File $VR_H=Fcc_OPEN("input.txt","r"); File $VR_B=$VR_H; Fcc_CLOSE($VR_H); Fcc_READ($VR_B);','File nulo ou fechado',lib='CALL_LIB FILE;',files={'input.txt':b'x'})
# Input: valid and invalid, error codes and diagnostic text.
for i,s in enumerate(['', 'abc','1.2','9223372036854775808','-9223372036854775809','1x','1'*255]): runtime('entrada',f'int_bad_{i}','Int $VR_I; Scn << $VR_I;','entrada',stdin=s)
for i,s in enumerate(['nan','inf','1e999','1,5','abc','']): runtime('entrada',f'double_bad_{i}','Double $VR_D; Scn << $VR_D;','entrada',stdin=s)
for i,x in enumerate([MIN,MAX,0,-7]): case('entrada',f'int_ok_{i}','Int $VR_I; Scn << $VR_I; '+expr('$VR_I'),stdin=str(x),expected=str(x)+'\n')
# Negative compiler tests (no executable allowed on failure).
for name,body,msg in [('dup_var','Int $VR_A; Int $VR_A;','variavel duplicada'),('bad_prefix','Int A;','identificador esperado'),('bad_char','@','caractere nao reconhecido'),('missing_semicolon','Int $VR_A=1','esperado'),('unterminated_str','Psh >> "abc','string sem fechamento'),('bad_escape','Psh >> "\\q";','escape de string invalido'),('bad_decimal','Psh >> 1e+;','expoente decimal invalido'),('big_int',expr(str(MAX+1)),'inteiro fora do intervalo'),('big_double',expr('1e999'),'decimal fora do intervalo'),('unknown_fn',expr('Fcc_X()'),'funcao inexistente'),('math_no_import',expr('Fcc_SQRT(4)'),'funcao inexistente'),('file_no_import',expr('Fcc_EXISTS("x")'),'funcao inexistente'),('array_zero','Int $VR_A[0];','tamanho de array'),('array_str','Str $VR_A[2];','array deve ter tipo numerico'),('array_slots','Int $VR_A[8192]; Int $VR_B[8192]; Int $VR_C;','limite de memoria local'),('array_wrong_index','Int $VR_A[2]; '+expr('$VR_A[1.0]'),'indice deve ser Int'),('str_cond','IF "a" :: ret 0; ::EIF','condicao numerica esperada'),('str_scan','Str $VR_A; Scn << $VR_A;','Scn requer variavel numerica'),('file_print','File $VR_A; '+expr('$VR_A'),'Psh nao imprime'),('null_int','Int $VR_A=NULL;','tipos incompativeis'),('array_whole','Int $VR_A[2]; '+expr('$VR_A'),'esperado')]: reject(name,body,msg)
# Rejected until Sprint 06, which accepts any Int expression as the size. Same identities, new contract.
for name,size in [('array_max','8193'),('array_expr','1+2')]: case('compilacao negativa',name,f'Int $VR_A[{size}]; '+expr('Fcc_LEN($VR_A)'),expected=f'{eval(size)}\n')
for name,src in [('no_main','Int Fcc_OTHER() :: ret 0; ::EFcc'),('main_double','Double Fcc_MAIN() :: ret 0; ::EFcc'),('main_args','Int Fcc_MAIN(Int $VR_X) :: ret 0; ::EFcc'),('unknown_lib','CALL_LIB UNKNOWN; '+program('')),('dup_fn',program('',extra='Int Fcc_MAIN() :: ret 0; ::EFcc')),('wrong_end','Int Fcc_MAIN() :: IF 1 :: ret 0; ::EFOR ::EFcc')]: case('compilacao negativa',name,source=src,compile_error=True)
# Deterministic truncation fuzzing: prefixes of a valid program, excluding full program.
base=program('Int $VR_A=3; IF $VR_A>1 :: Psh >> $VR_A \\L; ::EIF')
for i,k in enumerate(rng.sample(range(base.index('Int'),len(base.rstrip())-5),30)):
    case('fuzz truncamento',f'prefix_{i:02}',source=base[:k],compile_error=True)
# Alpha.4: independent reference results for linear algebra.
import fractions
TRIX='CALL_LIB AKTRIX;'
def ml(a): return '{'+','.join('{'+','.join(map(str,row))+'}' for row in a)+'}'
def vl(a): return '{'+','.join(map(str,a))+'}'
def md(name,a): return f'Matrix $VT_{name}[{len(a)}][{len(a[0])}]={ml(a)}; '
def vd(name,a): return f'Vector $VT_{name}[{len(a)}]={vl(a)}; '
def printmat(a): return str(a)+'\n'
def randmat(r,c): return [[rng.randint(-9,9) for _ in range(c)] for _ in range(r)]
def mm(a,b): return [[sum(x*y for x,y in zip(row,col)) for col in zip(*b)] for row in a]
def det(a):
    if len(a)==1: return a[0][0]
    return sum((-1)**i*x*det([row[:i]+row[i+1:] for row in a[1:]]) for i,x in enumerate(a[0]))
def dref(a): # well conditioned, invertible; row pivoting exercised separately
    for i,row in enumerate(a): row[i]=sum(abs(x) for j,x in enumerate(row) if j!=i)+rng.randint(2,6)
    return a
# structured matrix results use exact integer outputs, generated in Python
for i in range(60):
    r,k,c=[rng.randint(1,7) for _ in range(3)]; a=randmat(r,k); b=randmat(k,c)
    case('AKTRIX produto',f'mm_{i:03}',md('A',a)+md('B',b)+expr('Fcc_MATMUL($VT_A,$VT_B)'),lib=TRIX,expected=printmat(mm(a,b)))
for i in range(50):
    r,c=rng.randint(1,8),rng.randint(1,8); a=randmat(r,c); b=randmat(r,c); op='MATADD' if i%2==0 else 'MATSUB'; sign=1 if i%2==0 else -1
    want=[[x+sign*y for x,y in zip(ar,br)] for ar,br in zip(a,b)]
    case('AKTRIX soma subtracao',f'madd_{i:03}',md('A',a)+md('B',b)+expr(f'Fcc_{op}($VT_A,$VT_B)'),lib=TRIX,expected=printmat(want))
for i in range(35):
    r,c=rng.randint(1,9),rng.randint(1,9); a=randmat(r,c)
    case('AKTRIX transposta',f'trans_{i:03}',md('A',a)+expr('Fcc_TRANSPOSE($VT_A)'),lib=TRIX,expected=printmat([list(col) for col in zip(*a)]))
for i in range(45):
    n=rng.randint(1,5); a=dref(randmat(n,n)); want=det(a)
    case('AKTRIX determinante',f'det_{i:03}',md('A',a)+expr('Fcc_DET($VT_A)'),lib=TRIX,number=want)
for i in range(45):
    n=rng.randint(1,6); a=dref(randmat(n,n)); x=[rng.randint(-9,9) for _ in range(n)]; b=[sum(v*w for v,w in zip(row,x)) for row in a]
    # Test norm of error from independently chosen exact solution.
    body=md('A',a)+vd('B',b)+vd('EXPECT',x)+'Vector $VT_X=Fcc_SOLVE($VT_A,$VT_B); Double $VR_ERR=0; Int $VR_I; FOR $VR_I=0; $VR_I<Fcc_LEN($VT_X); $VR_I++ :: $VR_ERR=$VR_ERR+Fcc_ABS($VT_X[$VR_I]-$VT_EXPECT[$VR_I]); ::EFOR '+expr('$VR_ERR<1e-10')
    case('AKTRIX sistemas',f'solve_{i:03}',body,lib=TRIX+' CALL_LIB AKMATH;',expected='1\n')
for i in range(40):
    n=rng.randint(1,5); a=dref(randmat(n,n));
    # Exact inverse oracle via cofactors, then compare using rational reference.
    divisor=det(a); inv=[[fractions.Fraction((-1)**(r+c)*det([row[:r]+row[r+1:] for j,row in enumerate(a) if j!=c]),divisor) if n>1 else fractions.Fraction(1,a[0][0]) for c in range(n)] for r in range(n)]
    want=[[float(x) for x in row] for row in inv]
    body=md('A',a)+md('EXPECT',want)+'Matrix $VT_X=Fcc_INV($VT_A); Double $VR_ERR=0; Int $VR_I; Int $VR_J; FOR $VR_I=0; $VR_I<Fcc_ROWS($VT_X); $VR_I++ :: FOR $VR_J=0; $VR_J<Fcc_COLS($VT_X); $VR_J++ :: $VR_ERR=$VR_ERR+Fcc_ABS($VT_X[$VR_I][$VR_J]-$VT_EXPECT[$VR_I][$VR_J]); ::EFOR ::EFOR '+expr('$VR_ERR<1e-10')
    case('AKTRIX inversa',f'inv_{i:03}',body,lib=TRIX+' CALL_LIB AKMATH;',expected='1\n')
for i in range(30):
    n=rng.randint(1,20); a=[rng.randint(-99,99) for _ in range(n)]; b=[rng.randint(-99,99) for _ in range(n)]
    case('AKTRIX vetores',f'dot_{i:03}',vd('A',a)+vd('B',b)+expr('Fcc_DOT($VT_A,$VT_B)'),lib=TRIX,number=sum(x*y for x,y in zip(a,b)))
for i in range(25):
    a=[rng.randint(-20,20) for _ in range(3)]; b=[rng.randint(-20,20) for _ in range(3)]; want=[a[(j+1)%3]*b[(j+2)%3]-a[(j+2)%3]*b[(j+1)%3] for j in range(3)]
    case('AKTRIX vetores',f'cross_{i:03}',vd('A',a)+vd('B',b)+expr('Fcc_CROSS($VT_A,$VT_B)'),lib=TRIX,expected=str(want)+'\n')
for i in range(25):
    a=[rng.randint(-100,100) for _ in range(rng.randint(1,30))]
    case('AKTRIX vetores',f'norm_{i:03}',vd('A',a)+expr('Fcc_NORM($VT_A)'),lib=TRIX,number=math.sqrt(sum(x*x for x in a)))
for n in [1,2,3,5,10]:
    case('AKTRIX dimensoes',f'identity_{n}',expr(f'Fcc_IDENTITY({n})'),lib=TRIX,expected=printmat([[int(i==j) for j in range(n)] for i in range(n)]))
    a=randmat(n,n); case('AKTRIX dimensoes',f'trace_{n}',md('A',a)+expr('Fcc_TRACE($VT_A)'),lib=TRIX,number=sum(a[i][i] for i in range(n)))
for name,body,out in [
 ('index','Matrix $VT_A[2][3]={{1,2},{3}}; $VT_A[1][2]=7; Psh >> $VT_A[0][2] >> " " >> $VT_A[1][2] \\L;','0 7\n'),
 ('vector_index','Vector $VT_A[3]={1}; $VT_A[1]++; $VT_A[2]=2.5; '+expr('$VT_A'),'[1, 1, 2.5]\n'),
 ('alias','Matrix $VT_A[1][1]={{2}}; Matrix $VT_B=$VT_A; $VT_B[0][0]=4; '+expr('$VT_A'),'[[4]]\n'),
 ('dimensions','Matrix $VT_A[3][2]; Vector $VT_B[7]; Psh >> Fcc_ROWS($VT_A) >> Fcc_COLS($VT_A) >> Fcc_LEN($VT_B) \\L;','327\n'),
 ('pivot','Matrix $VT_A[2][2]={{0,2},{1,3}}; Vector $VT_B[2]={4,7}; Psh >> Fcc_DET($VT_A) >> " " >> Fcc_SOLVE($VT_A,$VT_B) \\L;','-2 [1, 2]\n'),
 ('singular_det','Matrix $VT_A[2][2]={{1,2},{2,4}}; '+expr('Fcc_DET($VT_A)'),'0\n'),
 ('max_shape','Matrix $VT_A[128][64]; $VT_A[127][63]=42; '+expr('$VT_A[127][63]'),'42\n'),
 ('norm_large','Vector $VT_A[2]={3e200,4e200}; '+expr('Fcc_NORM($VT_A)/1e200'),'5\n'),
 ('norm_zero','Vector $VT_A[3]; '+expr('Fcc_NORM($VT_A)'),'0\n'),
 ('rebind','Matrix $VT_A[1][1]; $VT_A=Fcc_IDENTITY(2); '+expr('Fcc_ROWS($VT_A)'),'2\n')]:
    case('AKTRIX integracao',name,body,lib=TRIX,expected=out)
case('AKTRIX integracao','input','Matrix $VT_A[1][2]; Scn << $VT_A[0][1]; '+expr('$VT_A'),lib=TRIX,stdin='2.25',expected='[[0, 2.25]]\n')
case('AKTRIX integracao','functions','Vector $VT_V=Fcc_F(); '+expr('Fcc_G($VT_V)'),lib=TRIX,extra='Vector Fcc_F() :: Vector $VT_V[2]={3,4}; ret $VT_V; ::EFcc Double Fcc_G(Vector $VT_X) :: ret Fcc_NORM($VT_X); ::EFcc',expected='5\n')
for name,body,msg in [
 ('mat_zero','Matrix $VT_A[0][2];','dimensao'),('mat_huge','Matrix $VT_A[100][100];','limite de 8192'),('mat_one_dim','Matrix $VT_A[2];','esperado'),('mat_too_rows','Matrix $VT_A[1][1]={{1},{2}};','excedem linhas'),('mat_too_cols','Matrix $VT_A[1][1]={{1,2}};','excedem colunas'),('vec_too_many','Vector $VT_A[1]={1,2};','excedem dimensao'),('index_decimal','Matrix $VT_A[2][2]; '+expr('$VT_A[0][1.5]'),'indice deve ser Int'),('wrong_kind','Vector $VT_A[2]; '+expr('Fcc_DET($VT_A)'),'tipos incompativeis'),('wrong_assign','Matrix $VT_A[2][2]; $VT_A=3;','tipos incompativeis'),('wrong_input','Matrix $VT_A[2][2]; Scn << $VT_A;','Scn requer variavel numerica'),('operator','Vector $VT_A[2]; '+expr('$VT_A+$VT_A'),'operador incompativel'),('missing_index','Matrix $VT_A[2][2]; '+expr('$VT_A[1]'),'esperado')]:
    case('AKTRIX compilacao negativa',name,body,lib=TRIX,compile_error=True,err=msg)
for name,body,msg in [
 ('row_negative','Matrix $VT_A[2][2]; '+expr('$VT_A[-1][0]'),'indice Matrix/Vector'),('col_high','Matrix $VT_A[2][2]; '+expr('$VT_A[0][2]'),'indice Matrix/Vector'),('vec_high','Vector $VT_A[2]; '+expr('$VT_A[2]'),'indice Matrix/Vector'),('uninit','Matrix $VT_A; '+expr('Fcc_ROWS($VT_A)'),'nao inicializado'),('add_shape','Matrix $VT_A[2][2]; Matrix $VT_B[2][3]; '+expr('Fcc_MATADD($VT_A,$VT_B)'),'dimensoes'),('mul_shape','Matrix $VT_A[2][3]; Matrix $VT_B[2][2]; '+expr('Fcc_MATMUL($VT_A,$VT_B)'),'dimensoes'),('det_rect','Matrix $VT_A[2][3]; '+expr('Fcc_DET($VT_A)'),'quadrada'),('inv_singular','Matrix $VT_A[2][2]={{1,2},{2,4}}; '+expr('Fcc_INV($VT_A)'),'singular'),('solve_singular','Matrix $VT_A[2][2]={{1,2},{2,4}}; Vector $VT_B[2]={1,2}; '+expr('Fcc_SOLVE($VT_A,$VT_B)'),'singular'),('solve_shape','Matrix $VT_A[2][2]; Vector $VT_B[3]; '+expr('Fcc_SOLVE($VT_A,$VT_B)'),'dimensoes'),('cross_shape','Vector $VT_A[2]; '+expr('Fcc_CROSS($VT_A,$VT_A)'),'3 elementos'),('dot_shape','Vector $VT_A[2]; Vector $VT_B[3]; '+expr('Fcc_DOT($VT_A,$VT_B)'),'dimensoes'),('identity_neg',expr('Fcc_IDENTITY(-1)'),'dimensao'),('identity_large',expr('Fcc_IDENTITY(91)'),'dimensao'),('det_nan','Matrix $VT_A[1][1]={{0.0/0.0}}; '+expr('Fcc_DET($VT_A)'),'valores finitos'),('result_too_large','Matrix $VT_A[128][1]; Matrix $VT_B[1][128]; '+expr('Fcc_MATMUL($VT_A,$VT_B)'),'dimensao')]:
    case('AKTRIX runtime negativo',name,body,lib=TRIX,rc=2,err=msg)
case('AKTRIX GC','memory_reuse','Matrix $VT_A; Int $VR_I=0; WHILE $VR_I<1100 :: $VT_A=Fcc_IDENTITY(90); $VR_I++; ::EWHILE '+expr('$VT_A[0][0]'),lib=TRIX,expected='1\n')
case('aliases alpha4','akmath',expr('Fcc_SQRT(144)'),lib='CALL_LIB AKMATH;',expected='12\n')
case('aliases alpha4','akfile',expr('Fcc_EXISTS("input.txt")'),lib='CALL_LIB AKFILE;',files={'input.txt':b'a'},expected='1\n')
case('aliases alpha4','double_import',expr('Fcc_ABS(-9)'),lib='CALL_LIB AKMATH; CALL_LIB MATH;',expected='9\n')
case('aliases alpha4','file_double_import',expr('Fcc_EXISTS("input.txt")'),lib='CALL_LIB AKFILE; CALL_LIB FILE;',files={'input.txt':b'a'},expected='1\n')
case('AKTRIX compilacao negativa','no_import','Matrix $VT_A[1][1]; '+expr('Fcc_DET($VT_A)'),compile_error=True,err='funcao inexistente')

# Syntax contract: typed prefixes, including parameters and indexed assignment.
for name,body,extra,msg in [
 ('matrix_vr','Matrix $VR_A[2][2];','','identificador esperado: $VT_'),
 ('vector_vr','Vector $VR_A[2];','','identificador esperado: $VT_'),
 ('matrix_vr_result','Matrix $VR_A=Fcc_IDENTITY(2);','','identificador esperado: $VT_'),
 ('vector_vr_result','Vector $VR_A;','','identificador esperado: $VT_'),
 ('scalar_vt','Double $VT_A=1;','','identificador esperado: $VR_'),
 ('str_vt','Str $VT_A;','','identificador esperado: $VR_'),
 ('matrix_lower','Matrix $VT_a[1][1];','','deve usar maiusculas'),
 ('vector_lower','Vector $VT_a[1];','','deve usar maiusculas'),
 ('matrix_param_vr','', 'Double Fcc_F(Matrix $VR_A) :: ret 0; ::EFcc','identificador esperado: $VT_'),
 ('vector_param_vr','', 'Double Fcc_F(Vector $VR_A) :: ret 0; ::EFcc','identificador esperado: $VT_'),
 ('scalar_param_vt','', 'Double Fcc_F(Double $VT_A) :: ret 0; ::EFcc','identificador esperado: $VR_'),
 ('unknown_vt',expr('$VT_A'),'','variavel nao declarada')]:
    case('conformidade sintatica',name,body,extra=extra,lib=TRIX,compile_error=True,err=msg)
case('conformidade sintatica','mixed_prefix','Matrix $VT_A[2][2]; Int $VR_I=1; $VT_A[$VR_I][0]=9; '+expr('$VT_A[$VR_I][0]'),lib=TRIX,expected='9\n')
case('conformidade sintatica','matrix_param','Matrix $VT_A[1][1]={{7}}; '+expr('Fcc_F($VT_A)'),extra='Double Fcc_F(Matrix $VT_X) :: ret $VT_X[0][0]; ::EFcc',lib=TRIX,expected='7\n')

# Alpha.5 scientific libraries: independently calculated oracles, domain errors,
# deterministic streams, integration and statistical properties.
import statistics, fractions
STAT='CALL_LIB AKSTAT;'; RAND='CALL_LIB AKRAND;'; PROB='CALL_LIB AKPROB;'
def vec(name,values):
    return f'Vector $VT_{name}[{len(values)}] = {{'+','.join(map(str,values))+'}; '
def statcase(name,values,func,want,tail=''):
    case('AKSTAT diferencial',name,vec('A',values)+expr(f'Fcc_{func}($VT_A{tail})'),lib=STAT,number=want)
for i in range(30):
    xs=[rng.randrange(-1000,1001) for _ in range(rng.randrange(2,31))]
    for f,ref in [('MEAN',statistics.mean),('MEDIAN',statistics.median),('MODE',lambda a:min(statistics.multimode(a))),('VARIANCE',statistics.pvariance),('STDDEV',statistics.pstdev),('SAMPLEVAR',statistics.variance),('SAMPLESTD',statistics.stdev),('MIN',min),('MAX',max),('SUM',sum)]: statcase(f'{f}_{i}',xs,f,ref(xs))
    p=rng.randrange(101); a=sorted(xs); q=fractions.Fraction(p*(len(a)-1),100); j=int(q); v=a[j] if j==len(a)-1 else a[j]+(q-j)*(a[j+1]-a[j]);statcase(f'percentile_{i}',xs,'PERCENTILE',float(v),f',{p}')
    ys=[rng.randrange(1,100) for _ in range(rng.randrange(2,20))]
    statcase(f'geomean_{i}',ys,'GEOMEAN',statistics.geometric_mean(ys));statcase(f'harmean_{i}',ys,'HARMEAN',statistics.harmonic_mean(ys))
for i in range(24):
    xs=list(range(1,rng.randrange(4,20))); ys=[rng.randrange(-100,101) for _ in xs]; n=len(xs)
    xbar=fractions.Fraction(sum(xs),n);ybar=fractions.Fraction(sum(ys),n)
    sxy=sum((x-xbar)*(y-ybar) for x,y in zip(xs,ys));sxx=sum((x-xbar)**2 for x in xs);syy=sum((y-ybar)**2 for y in ys)
    body=vec('A',xs)+vec('B',ys)
    case('AKSTAT bivariada',f'cov_{i}',body+expr('Fcc_COVARIANCE($VT_A,$VT_B)'),lib=STAT,number=float(sxy/n))
    case('AKSTAT bivariada',f'corr_{i}',body+expr('Fcc_CORRELATION($VT_A,$VT_B)'),lib=STAT,number=float(sxy)/math.sqrt(float(sxx*syy)))
    slope=sxy/sxx;intercept=ybar-slope*xbar
    for j,v in enumerate([slope,intercept]):case('AKSTAT bivariada',f'regression_{i}_{j}',body+'Vector $VT_R=Fcc_REGRESSION($VT_A,$VT_B); '+expr(f'$VT_R[{j}]'),lib=STAT,number=float(v))
for q in range(5):statcase(f'quartile_{q}',[4,1,3,2,5],'QUARTILE',q+1,f',{q}')
for name,x,f,v in [('singleton',[7],'VARIANCE',0),('constant',[3,3,3],'STDDEV',0),('ties',[3,2,3,2],'MODE',2),('unique',[5,2,8],'MODE',2),('large_mean',[1e308,1e308],'MEAN',1e308),('cancel',[1e100,1,-1e100],'SUM',1),('large_std',[1e308,-1e308],'STDDEV',1e308),('large_median',[1e308,1e308],'MEDIAN',1e308),('tiny_harmonic',[1e-300,1e-300],'HARMEAN',1e-300)]:statcase(name,x,f,v)
for i in range(21):exact('AKPROB combinatoria',f'fact_{i}',f'Fcc_FACTORIAL({i})',math.factorial(i),PROB)
for i in range(35):
    n=rng.randrange(0,40);k=rng.randrange(n+1); exact('AKPROB combinatoria',f'comb_{i}',f'Fcc_COMBINATION({n},{k})',math.comb(n,k),PROB)
    n=rng.randrange(0,21);k=rng.randrange(n+1); exact('AKPROB combinatoria',f'perm_{i}',f'Fcc_PERMUTATION({n},{k})',math.perm(n,k),PROB)
for i in range(40):
    n=rng.randrange(0,80);k=rng.randrange(n+1);p=rng.choice([0.,.01,.1,.25,.5,.75,.9,.99,1.]);num('AKPROB distribuicoes',f'binom_{i}',f'Fcc_BINOMIAL({n},{k},{p})',math.comb(n,k)*p**k*(1-p)**(n-k),PROB)
    lam=rng.choice([0.,.1,.5,1.,5.,10.,30.]);k=rng.randrange(30);num('AKPROB distribuicoes',f'poisson_{i}',f'Fcc_POISSON({lam},{k})',math.exp(-lam)*lam**k/math.factorial(k),PROB)
    x=rng.uniform(-10,10);mu=rng.uniform(-5,5);sigma=rng.uniform(.5,5);num('AKPROB distribuicoes',f'gauss_{i}',f'Fcc_GAUSSIAN({x!r},{mu!r},{sigma!r})',statistics.NormalDist(mu,sigma).pdf(x),PROB)
# Reproducibility and unbiased-range contract; independent Python bit-level oracle.
MASK=(1<<64)-1
def splitmix(s):
    s=(s+0x9e3779b97f4a7c15)&MASK; z=s;z=((z^(z>>30))*0xbf58476d1ce4e5b9)&MASK;z=((z^(z>>27))*0x94d049bb133111eb)&MASK;return s,z^(z>>31)
for i in range(24):
    seed=rng.randrange(-1000000,1000000);s,z=splitmix(seed&MASK);u=(z>>11)/2**53
    case('AKRAND reproducibilidade',f'u01_{i}',f'Fcc_SEED({seed}); '+expr('Fcc_RANDOM()'),lib=RAND,number=u)
    low=rng.randrange(-10000,0);high=rng.randrange(0,10000);span=high-low+1;threshold=(1<<64)%span
    while z<threshold:s,z=splitmix(s)
    case('AKRAND reproducibilidade',f'int_{i}',f'Fcc_SEED({seed}); '+expr(f'Fcc_RANDINT({low},{high})'),lib=RAND,expected=str(low+z%span)+'\n')
    case('AKRAND reproducibilidade',f'uniform_{i}',f'Fcc_SEED({seed}); '+expr('Fcc_UNIFORM(-3.0,7.0)'),lib=RAND,number=-3+10*u)
case('AKRAND propriedades','seed_reset','Fcc_SEED(42); Double $VR_A=Fcc_RANDOM(); Fcc_SEED(42); '+expr('$VR_A==Fcc_RANDOM()'),lib=RAND,expected='1\n')
case('AKRAND propriedades','range','Int $VR_I=0; Double $VR_X; Int $VR_Y; WHILE $VR_I<10000 :: $VR_X=Fcc_RANDOM(); $VR_Y=Fcc_RANDINT(-7,7); IF $VR_X<0 || $VR_X>=1 || $VR_Y < -7 || $VR_Y>7 :: ret 1; ::EIF $VR_I++; ::EWHILE',lib=RAND,expected='')
case('AKRAND propriedades','full_int64','Fcc_SEED(0); '+expr(f'Fcc_RANDINT(-{MAX}-1,{MAX})'),lib=RAND,expected=str(((splitmix(0)[1]+(1<<63))&MASK)-(1<<64) if ((splitmix(0)[1]+(1<<63))&MASK)>=1<<63 else ((splitmix(0)[1]+(1<<63))&MASK))+'\n')
case('AKRAND propriedades','normal_moments','Fcc_SEED(123); Int $VR_I=0; Double $VR_S=0; Double $VR_Q=0; Double $VR_X; WHILE $VR_I<20000 :: $VR_X=Fcc_NORMAL(4,2); $VR_S=$VR_S+$VR_X; $VR_Q=$VR_Q+($VR_X-4)^2; $VR_I++; ::EWHILE '+expr('$VR_S/20000>3.9 && $VR_S/20000<4.1 && $VR_Q/20000>3.8 && $VR_Q/20000<4.2'),lib=RAND,expected='1\n')
case('AKRAND propriedades','shuffle',vec('A',[1,2,3,4,5])+'Fcc_SEED(7); Vector $VT_B=Fcc_SHUFFLE($VT_A); Int $VR_I; Int $VR_J; Int $VR_HITS; FOR $VR_I=0;$VR_I<5;$VR_I++ :: $VR_HITS=0; FOR $VR_J=0;$VR_J<5;$VR_J++ :: IF $VT_A[$VR_I]==$VT_B[$VR_J] :: $VR_HITS++; ::EIF ::EFOR IF $VR_HITS!=1 || $VT_A[$VR_I]!=$VR_I+1 :: ret 1; ::EIF ::EFOR',lib=RAND,expected='')
for name,e,v in [('rand_equal','Fcc_RANDINT(7,7)',7),('uniform_equal','Fcc_UNIFORM(2,2)',2),('normal_zero','Fcc_NORMAL(3,0)',3)]:num('AKRAND propriedades',name,e,v,RAND)
for name,body,lib,msg in [
 ('nonfinite_stat',vec('A',['0.0/0.0']),STAT,'valores finitos'),('uninit','Vector $VT_A;',STAT,'nao inicializado'),('sum_overflow',vec('A',[1e308,1e308]),STAT,'resultado cientifico nao finito')]:
    f='SUM' if name=='sum_overflow' else 'MEAN';runtime('alpha5 erros',name,body+expr(f'Fcc_{f}($VT_A)'),msg,lib=lib)
for name,f,arg,msg in [('percentile_low','PERCENTILE',',-1','percentil'),('percentile_high','PERCENTILE',',101','percentil'),('percentile_nan','PERCENTILE',',0.0/0.0','percentil'),('quartile_low','QUARTILE',',-1','quartil'),('quartile_high','QUARTILE',',5','quartil'),('samplevar','SAMPLEVAR','','amostra'),('samplestd','SAMPLESTD','','amostra'),('geomean','GEOMEAN','','positivos'),('harmean','HARMEAN','','positivos')]:runtime('alpha5 erros',name,vec('A',[0])+expr(f'Fcc_{f}($VT_A{arg})'),msg,lib=STAT)
for name,f,ys,msg in [('cov_shape','COVARIANCE',[1],'dimensoes'),('corr_constant','CORRELATION',[3,3],'correlacao indefinida'),('reg_constant','REGRESSION',[1,2],'regressao indefinida')]:runtime('alpha5 erros',name,vec('A',[2,2])+vec('B',ys)+expr(f'Fcc_{f}($VT_A,$VT_B)'),msg,lib=STAT)
for name,e,msg,lib in [('fact_neg','Fcc_FACTORIAL(-1)','fatorial',PROB),('fact_over','Fcc_FACTORIAL(21)','overflow',PROB),('comb_invalid','Fcc_COMBINATION(2,3)','combinatoria',PROB),('comb_over','Fcc_COMBINATION(67,33)','overflow',PROB),('perm_neg','Fcc_PERMUTATION(4,-1)','combinatoria',PROB),('perm_over','Fcc_PERMUTATION(30,20)','overflow',PROB),('binom_n','Fcc_BINOMIAL(1000001,1,.5)','binomiais',PROB),('binom_k','Fcc_BINOMIAL(5,6,.5)','binomiais',PROB),('binom_p','Fcc_BINOMIAL(5,2,1.1)','binomiais',PROB),('poisson_k','Fcc_POISSON(2,-1)','Poisson',PROB),('poisson_lambda','Fcc_POISSON(-1,2)','Poisson',PROB),('gauss_sigma','Fcc_GAUSSIAN(1,0,0)','Gaussianos',PROB),('randint_range','Fcc_RANDINT(2,1)','intervalo',RAND),('uniform_range','Fcc_UNIFORM(2,1)','intervalo',RAND),('normal_sigma','Fcc_NORMAL(0,-1)','normais',RAND),('uniform_inf','Fcc_UNIFORM(0,1.0/0.0)','intervalo',RAND)]:runtime('alpha5 erros',name,expr(e),msg,lib=lib)
for name,body,lib,msg in [('stat_import',vec('A',[1])+expr('Fcc_MEAN($VT_A)'),'','funcao inexistente'),('rand_import',expr('Fcc_RANDOM()'),'','funcao inexistente'),('prob_import',expr('Fcc_FACTORIAL(2)'),'','funcao inexistente'),('stat_type',expr('Fcc_MEAN(1)'),STAT,'tipos incompativeis'),('stat_arity',vec('A',[1])+expr('Fcc_MEAN($VT_A,2)'),STAT,'esperado'),('rand_arity',expr('Fcc_RANDOM(1)'),RAND,'esperado'),('prob_type',expr('Fcc_BINOMIAL(1,1,"x")'),PROB,'tipos incompativeis')]:case('alpha5 compilacao negativa',name,body,lib=lib,compile_error=True,err=msg)
case('alpha5 compilacao negativa','reserved','',lib=STAT,extra='Double Fcc_MEAN(Vector $VT_A) :: ret 0; ::EFcc',compile_error=True,err='reservada')
case('alpha5 integracao','nested_calls',vec('A',[1,2,3])+'Fcc_SEED(0); '+expr('Fcc_BINOMIAL(Fcc_FACTORIAL(3),2,Fcc_MEAN($VT_A)/4)'),lib=STAT+RAND+PROB,number=math.comb(6,2)*.5**6)

# Runner: independent temp directory, no shell, timeout, continue on failure.
# Alpha.6: integer, Fraction, Decimal and cmath reference oracles.
import fractions, decimal, cmath
MAG='CALL_LIB AKMAG;'; CX='CALL_LIB AKCOMPLEX;'
def bi(x):return f'Fcc_BIGINT("{x}")'
def br(x):return f'Fcc_BIGRAT("{x}")'
def cx(z):return f'Fcc_COMPLEX({z.real:.17e}, {z.imag:.17e})'
for i in range(120):
    a=rng.randint(-10**180,10**180);b=rng.randint(-10**100,10**100) or 1
    q=abs(a)//abs(b)*(1 if a*b>=0 else -1)
    op,v=rng.choice([('BIGADD',a+b),('BIGSUB',a-b),('BIGMUL',a*b),('BIGQUOT',q),('BIGMOD',a-q*b),('BIGGCD',math.gcd(a,b)),('BIGCMP',(a>b)-(a<b))])
    exact('AKMAG inteiros',f'big_{i}',f'Fcc_{op}({bi(a)}, {bi(b)})',v,MAG)
for i in range(100):
    a=fractions.Fraction(rng.randint(-10**35,10**35),rng.randint(1,10**30));b=fractions.Fraction(rng.randint(1,10**35),rng.randint(1,10**30))
    op,v=rng.choice([('RATADD',a+b),('RATSUB',a-b),('RATMUL',a*b),('RATDIV',a/b)])
    exact('AKMAG racionais',f'rat_{i}',f'Fcc_{op}({br(a)}, {br(b)})',str(v),MAG)
for i in range(80):
    a=fractions.Fraction(rng.randint(-10**35,10**35),rng.randint(1,10**40));n=rng.randrange(0,100)
    with decimal.localcontext() as c:
        c.prec=220; v=(decimal.Decimal(a.numerator)/decimal.Decimal(a.denominator)).quantize(decimal.Decimal(1).scaleb(-n),rounding=decimal.ROUND_HALF_EVEN)
    if not v:v=abs(v)
    exact('AKMAG decimal',f'dec_{i}',f'Fcc_BIGDECIMAL({br(a)}, {n})',format(v,'f'),MAG)
for i in range(80):
    a=complex(rng.uniform(-3,3),rng.uniform(-3,3));b=complex(rng.uniform(-3,3),rng.uniform(-3,3));op,v=rng.choice([('CADD',a+b),('CSUB',a-b),('CMUL',a*b),('CDIV',a/b),('CSQRT',cmath.sqrt(a)),('CEXP',cmath.exp(a)),('CLOG',cmath.log(a)),('CSIN',cmath.sin(a)),('CCOS',cmath.cos(a)),('CPOW',a**b),('CONJ',a.conjugate())]);call=f'Fcc_{op}({cx(a)}'+(f', {cx(b)}' if op in ('CADD','CSUB','CMUL','CDIV','CPOW') else '')+')'
    for component,val in [('REAL',v.real),('IMAG',v.imag)]:num('AKCOMPLEX diferencial',f'cx_{i}_{component}',f'Fcc_{component}({call})',val,CX)
for n in [0,1,2,20,21,100,500,1000]:exact('AKMAG fronteiras',f'fac_{n}',f'Fcc_BIGFACT({n})',math.factorial(n),MAG)
for n in [0,1,63,256,1024,4096]:exact('AKMAG fronteiras',f'pow_{n}',f'Fcc_BIGPOW({bi(2)}, {n})',2**n,MAG)
for i,(a,n,v) in enumerate([('1/2',0,'0'),('3/2',0,'2'),('-3/2',0,'-2'),('5/2',0,'2'),('1.25',1,'1.2'),('1.35',1,'1.4'),('-1.25',1,'-1.2'),('9.995',2,'10.00'),('-.005',2,'0.00'),('0.1',4,'0.1000')]):exact('AKMAG arredondamento',f'tie_{i}',f'Fcc_BIGDECIMAL({br(a)}, {n})',v,MAG)
for i,(e,v) in enumerate([(f'Fcc_RATNUM({br("-6/8")})',-3),(f'Fcc_RATDEN({br("-6/8")})',4),(f'Fcc_RATCMP({br("2/4")},{br("1/2")})',0),(f'Fcc_RATFROM({bi(6)},{bi(-8)})','-3/4'),(f'Fcc_RATADD({br("0.1")},{br("0.2")})','3/10'),('Fcc_CABS(Fcc_COMPLEX(3,4))',5)]):exact('alpha6 exatos',f'exact_{i}',e,v,CX+'\n'+MAG)
num('AKCOMPLEX fronteiras','arg_i','Fcc_CARG(Fcc_COMPLEX(0,1))',math.pi/2,CX)
case('AKMAG GC','advanced_memory_reuse','BigInt $VR_X; Int $VR_I=0; WHILE $VR_I<8193 :: $VR_X=Fcc_BIGINT("1"); $VR_I++; ::EWHILE '+expr('$VR_X'),lib=MAG,expected='1\n')
for i,(body,msg,lib) in enumerate([(expr('Fcc_BIGINT("1e5")'),'literal BigInt',MAG),(expr('Fcc_BIGRAT("1/0")'),'divisao AKMAG por zero',MAG),(expr('Fcc_BIGRAT("1..2")'),'literal BigRat',MAG),(expr('Fcc_BIGQUOT(Fcc_BIGINT("1"),Fcc_BIGINT("0"))'),'divisao AKMAG por zero',MAG),(expr('Fcc_RATDIV(Fcc_BIGRAT("1"),Fcc_BIGRAT("0"))'),'divisao AKMAG por zero',MAG),(expr('Fcc_BIGDECIMAL(Fcc_BIGRAT("1/3"),4097)'),'casas decimais',MAG),(expr('Fcc_BIGPOW(Fcc_BIGINT("2"),16384)'),'limite de precisao',MAG),(expr('Fcc_BIGFACT(-1)'),'fatorial AKMAG',MAG),('BigInt $VR_X;\n'+expr('$VR_X'),'nao inicializado',MAG),(expr('Fcc_CDIV(Fcc_COMPLEX(1,2),Fcc_COMPLEX(0,0))'),'divisao Complex por zero',CX),(expr('Fcc_CLOG(Fcc_COMPLEX(0,0))'),'log Complex de zero',CX),(expr('Fcc_COMPLEX(1e308*1e308,0)'),'nao finito',CX),(expr('Fcc_BIGINT("'+('9'*4934)+'")'),'limite de precisao',MAG)]):runtime('alpha6 runtime',f'adv_err_{i}',body,msg,lib=lib)
for i,(body,msg,lib) in enumerate([('BigInt $VR_X = Fcc_BIGINT("2");','importe CALL_LIB AKMAG',''),('Complex $VR_X = Fcc_COMPLEX(1,2);','importe CALL_LIB AKCOMPLEX',''),('BigInt $VR_X = 2;','tipos incompativeis',MAG),('BigRat $VR_X = Fcc_BIGINT("2");','tipos incompativeis',MAG),('Complex $VT_X = Fcc_COMPLEX(1,2);','identificador esperado',CX),('BigInt $VR_A[2];','array deve ter tipo numerico',MAG)]):reject(f'adv_bad_{i}',body,msg,lib=lib)
case('alpha6 funcoes','typed_return','BigInt $VR_X = Fcc_DUP(Fcc_BIGINT("12345678901234567890"));\n'+expr('$VR_X'),lib=MAG,extra='BigInt Fcc_DUP(BigInt $VR_X) :: ret Fcc_BIGADD($VR_X,$VR_X); ::EFcc',expected='24691357802469135780\n')

flux='CALL_LIB AKFLUX; CALL_LIB AKMATH;'
def callback(body):
    return 'Double Fcc_F(Double $VR_X) :: ret '+body+'; ::EFcc'
square=callback('$VR_X*$VR_X')
for name,call,body,want in [
    ('constant','DERIV("Fcc_F",5,0.25)','7',0),
    ('central','DERIV("Fcc_F",2,0.125)','$VR_X*$VR_X',4),
    ('sin','SIMPSON("Fcc_F",0,PI,4096)','Fcc_SIN($VR_X)',2),
    ('exp','SIMPSON("Fcc_F",0,1,2048)','Fcc_EXP($VR_X)',math.e-1),
    ('reverse','SIMPSON("Fcc_F",1,0,2)','$VR_X^3',-0.25),
    ('zero','TRAPEZOID("Fcc_F",1,1,1)','1/0',0),
    ('trap','TRAPEZOID("Fcc_F",0,1,1)','$VR_X*$VR_X',0.5),
    ('step','TRAPEZOID("Fcc_F",-1,1,3)','$VR_X>0',1),
    ('limit','TRAPEZOID("Fcc_F",1,-1,1000000)','2',-4),
    ('wide','SIMPSON("Fcc_F",-1e308,1e308,2)','1e-307',20)]:
    case('AKFLUX',name,expr('Fcc_'+call),lib=flux,extra=callback(body),number=want)
for i,(call,msg) in enumerate([
    ('DERIV("Fcc_F",0,0)','passo'),('DERIV("Fcc_F",1e30,1)','passo'),
    ('DERIV("Fcc_F",1e308*1e308,1)','parametro'),
    ('SIMPSON("Fcc_F",0,1,3)','subdivisoes'),
    ('TRAPEZOID("Fcc_F",0,1,-1)','subdivisoes'),
    ('TRAPEZOID("Fcc_F",0,1,1000001)','subdivisoes'),
    ('TRAPEZOID("Fcc_F",1,1.0000000000000002,4)','malha'),
    ('SIMPSON("Fcc_F",0,1e200,2)','amostra'),
    ('TRAPEZOID("Fcc_F",0,1e110,1)','resultado'),
    ('TRAPEZOID("Fcc_F",0,1e-110,1)','resultado')]):
    runtime('AKFLUX',f'invalid_{i}',expr('Fcc_'+call),msg,lib=flux,extra=square)
for i,call in enumerate(['DERIV("Fcc_MAIN",1,1)','DERIV("Fcc_UNKNOWN",1,1)',
                         'DERIV(42,1,1)','DERIV("Fcc_F",1)','SIMPSON("Fcc_F",0,1,2.5)']):
    reject(f'flux_{i}',expr('Fcc_'+call),lib=flux,extra=square)
reject('flux_import',expr('Fcc_DERIV("Fcc_F",0,1)'),'importe CALL_LIB AKFLUX',extra=square)
runtime('AKFLUX','depth',expr('Fcc_DERIV("Fcc_F",0,1)'),'profundidade',
        lib=flux,extra=callback('Fcc_DERIV("Fcc_F",0,1)'))
runtime('AKFLUX','budget',expr('Fcc_TRAPEZOID("Fcc_F",0,1,1000)'),'limite de avaliacoes',
        lib=flux,extra=callback('Fcc_SIMPSON("Fcc_G",0,1,1000)')+' Double Fcc_G(Double $VR_X) :: ret 1; ::EFcc')
fuzzer=random.Random(args.seed)
for i in range(50):
    a,b,m,k=[fuzzer.randint(-100,100) for _ in range(4)]
    n=fuzzer.randint(1,200)
    case('AKFLUX fuzz',f'linear_{i}',expr(f'Fcc_TRAPEZOID("Fcc_F",{a},{b},{n})'),
         lib=flux,extra=callback(f'{m}*$VR_X + ({k})'),number=(b-a)*(m*(a+b)/2+k))

solver_lib='CALL_LIB AKSOLVER; CALL_LIB AKMATH; CALL_LIB AKFLUX;'
def solver_call(method,params):
    return expr(f'Fcc_{method}("Fcc_F",{params})')

for name,formula,start,interval,root in [
    ('square','$VR_X*$VR_X-2','1','0,2',math.sqrt(2)),
    ('sin','Fcc_SIN($VR_X)','3','3,4',math.pi),
    ('exp','Fcc_EXP($VR_X)-2','1','0,1',math.log(2)),
    ('log','Fcc_LN($VR_X)-1','2','1,4',math.e),
    ('descending','2-$VR_X','1','0,4',2)]:
    for method,initial in [('NEWTON',start),('BISECTION',interval),('SECANT',interval)]:
        case('AKSOLVER',method+name,solver_call(method,initial+',1e-14,100'),
             lib=solver_lib,extra=callback(formula),number=root)
for name,method,formula,params,root in [
    ('left','BISECTION','$VR_X','0,10,1e-12,1',0),
    ('right','BISECTION','$VR_X-2','0,2,1e-12,1',2),
    ('initial','NEWTON','0','1,1e-12,1',1),
    ('double','NEWTON','($VR_X-1)*($VR_X-1)','2,1e-14,100',1),
    ('huge','BISECTION','$VR_X','-1e308,1e308,1e-14,1',0),
    ('tiny','BISECTION','1e-200*$VR_X','-1,1,1e-14,1',0),
    ('max','NEWTON','$VR_X','0,1e-12,100000',0)]:
    case('AKSOLVER',name,solver_call(method,params),extra=callback(formula),lib=solver_lib,number=root)

for i,(method,formula,params,msg) in enumerate([
    ('NEWTON','1','0,1e-8,100','derivada'),
    ('NEWTON','Fcc_ABS($VR_X)^0.25','1,1e-9,100','divergencia do residuo'),
    ('NEWTON','($VR_X-1e16)+0.1','1e16,1e-30,100','estagnacao'),
    ('NEWTON','1+$VR_X*1e-12','0,1e-8,100','derivada'),
    ('NEWTON','$VR_X*$VR_X+1','0,1e-9,10','derivada'),
    ('NEWTON','Fcc_EXP($VR_X)','-1000,1e-9,10','underflow'),
    ('NEWTON','1.0/0.0','0,1e-8,10','amostra'),
    ('NEWTON','0.0/0.0','0,1e-8,10','amostra'),
    ('NEWTON','1','1e308*1e308,1e-9,1','parametro'),
    ('NEWTON','$VR_X','1.7976931348623157e308,1e-8,10','passo'),
    ('NEWTON','$VR_X','1,0,1','tolerancia'),
    ('NEWTON','$VR_X','1,0.0/0.0,1','tolerancia'),
    ('NEWTON','$VR_X','1,1e-12,0','iteracoes'),
    ('NEWTON','$VR_X*$VR_X-2','1,1e-12,1','sem convergencia'),
    ('NEWTON','$VR_X*$VR_X-2','1,1e-30,100','divergencia ciclica'),
    ('NEWTON','1/$VR_X','1e308,1e-10,100','overflow'),
    ('NEWTON','Fcc_EXP($VR_X)-100','0,1e-8,5','sem convergencia'),
    ('NEWTON','Fcc_NEWTON("Fcc_F",1,1e-8,10)','1,1e-8,10','profundidade'),
    ('BISECTION','1','1,1,1e-12,10','intervalo invalido'),
    ('BISECTION','1','2,1,1e-12,10','intervalo invalido'),
    ('BISECTION','$VR_X*$VR_X+1','-1,1,1e-8,10','troca de sinal'),
    ('BISECTION','1/$VR_X','-1,1,1e-8,10','amostra'),
    ('BISECTION','2*($VR_X>0)-1','-1,1,1e-6,100','sem convergencia'),
    ('BISECTION','$VR_X*$VR_X-2','0,2,1e-30,100','estagnacao'),
    ('BISECTION','$VR_X','0,1,-1,10','tolerancia'),
    ('BISECTION','$VR_X','0,1,1e308*1e308,10','tolerancia'),
    ('BISECTION','$VR_X','0,1,1e-8,100001','iteracoes'),
    ('BISECTION','$VR_X','0,1,1e-8,-1','iteracoes')]):
    runtime('AKSOLVER',f'bad_{i}',solver_call(method,params),msg,lib=solver_lib,extra=callback(formula))
runtime('AKSOLVER','budget',solver_call('NEWTON','1,1e-9,10'),'limite de avaliacoes',
        lib=solver_lib,extra=callback('Fcc_TRAPEZOID("Fcc_G",0,1,1000000)')+
        ' Double Fcc_G(Double $VR_X) :: ret 1; ::EFcc')
for i,call in enumerate(['Fcc_NEWTON("Fcc_MAIN",0,1,1)','Fcc_NEWTON("Fcc_F",0,1,2.5)',
                         'Fcc_BISECTION("Fcc_F",0,1,2)','Fcc_NEWTON("Fcc_F","x",1,1)']):
    reject(f'solver_type_{i}',expr(call),lib=solver_lib,extra=square)
reject('solver_import',solver_call('NEWTON','0,1,1'),'importe CALL_LIB AKSOLVER',extra=square)

for name,formula,params,root in [
    ('first','$VR_X','0,1,1e-12,1',0),
    ('second','$VR_X','1,0,1e-12,1',0),
    ('reverse','2*$VR_X-1','5,2,1e-14,1',0.5),
    ('same_sign','Fcc_EXP($VR_X)-2','1,2,1e-14,100',math.log(2)),
    ('tiny','1e-200*$VR_X','-1,1,1e-14,100000',0),
    ('wide','$VR_X','-1e308,1e308,1e-14,1',0),
    ('multiple','($VR_X-1)*($VR_X-1)','2,3,1e-14,100',1)]:
    case('AKSOLVER secant',name,solver_call('SECANT',params),
         lib=solver_lib,extra=callback(formula),number=root)
for i,(formula,params,msg) in enumerate([
    ('1','0,1,1e-12,10','denominador'),
    ('$VR_X*$VR_X','-1,1,1e-12,10','denominador'),
    ('1+1e-15*$VR_X','0,1,1e-12,10','denominador'),
    ('$VR_X','0,0,1e-12,10','estimativas iguais'),
    ('$VR_X','1,0.0/0.0,1e-12,10','parametro'),
    ('$VR_X','1e308*1e308,1,1e-12,10','parametro'),
    ('$VR_X','0,1,0,10','tolerancia'),
    ('$VR_X','0,1,1e-12,0','iteracoes'),
    ('$VR_X','0,1,1e-12,100001','iteracoes'),
    ('Fcc_LN($VR_X)','-1,2,1e-12,100','amostra'),
    ('1/$VR_X','-1,1,1e-12,100','amostra'),
    ('$VR_X*1e300+1e-100','1e-300,0,1e-12,10','underflow no passo'),
    ('1/$VR_X','1e308,1.5e308,1e-12,10','overflow'),
    ('Fcc_EXP($VR_X)','-1000,0,1e-12,10','underflow'),
    ('$VR_X*$VR_X-2','0,2,1e-12,1','sem convergencia'),
    ('($VR_X-1e16)+0.1','0,1e16,1e-12,10','estagnacao'),
    ('($VR_X-1e16)+0.1','1e16,0,1e-12,10','divergencia ciclica'),
    ('Fcc_SECANT("Fcc_F",0,1,1e-8,10)','0,1,1e-8,10','profundidade')]):
    runtime('AKSOLVER secant',f'invalid_{i}',solver_call('SECANT',params),
            msg,lib=solver_lib,extra=callback(formula))
reject('secant_import',solver_call('SECANT','0,1,1e-8,10'),'importe CALL_LIB AKSOLVER',extra=square)
reject('secant_limit',solver_call('SECANT','0,1,1e-8,2.5'),'requer Int',lib=solver_lib,extra=square)
reject('secant_arity',solver_call('SECANT','0,1,1e-8'),lib=solver_lib,extra=square)
reject('secant_callback',expr('Fcc_SECANT("Fcc_MAIN",0,1,1e-8,10)'),'Double(Double)',lib=solver_lib)

# Linear systems: prescribe x, construct b independently with rational arithmetic.
# Re-evaluate Ax-b on the printed Double vector, without calling any akdLang matrix op.
GAUSS = 'CALL_LIB AKSOLVER;'

def check_linear(data, output):
    a, b, solution = data
    got = json.loads(output)
    assert isinstance(got, list) and len(got) == len(solution), output
    assert all(math.isfinite(v) and math.isclose(v, x, rel_tol=1e-12, abs_tol=1e-14)
               for v, x in zip(got, solution)), (got, solution)
    for row, rhs in zip(a, b):
        terms = [fractions.Fraction(c)*fractions.Fraction(v) for c, v in zip(row, got)]
        residual = abs(sum(terms)-fractions.Fraction(rhs))
        scale = sum(map(abs, terms))+abs(fractions.Fraction(rhs))
        assert residual <= fractions.Fraction(1, 10**12)*scale, (residual, scale)

def linear_body(a, b):
    return md('A', a)+vd('B', b)+expr('Fcc_SOLVE($VT_A,$VT_B)')

for name, a, solution in [
    ('scalar', [[-4]], [-0.5]),
    ('third', [[3]], [1/3]),
    ('identity', [[1,0],[0,1]], [-7,3]),
    ('diagonal', [[2,0,0],[0,-4,0],[0,0,0.5]], [1,-2,3]),
    ('upper', [[2,1,3],[0,2,-1],[0,0,4]], [0,3,-1]),
    ('lower', [[2,0,0],[-3,1,0],[4,2,5]], [1,0,2]),
    ('swap_first', [[0,2],[1,3]], [1,2]),
    ('swap_later', [[4,2,1],[2,1,3],[1,3,1]], [1,-2,3]),
    ('fractional', [[0.25,-1.5],[2.5,0.5]], [-0.75,1.25]),
    ('order_six', [[5 if i==j else -1 if abs(i-j)==1 else 0 for j in range(6)]
                   for i in range(6)], [3,-1,2,4,-2,5]),
    ('small_pivot', [[1e-200,1],[1,1]], [1,2]),
    ('small_scale', [[1e-300,0],[0,-1e-300]], [1,-1]),
    ('mixed_scale', [[1e-300,0],[0,1e300]], [1,1]),
    ('large_growth', [[1e308,1e308],[1e308,-1e308]], [0.5,0.5]),
    ('near_resolvable', [[1,1],[1,1+2**-30]], [1,-1]),
    ('both_imports', [[2,1],[1,3]], [4,-1]),
    ('legacy_import', [[0,1],[1,0]], [-2,3]),
]:
    assert det([[fractions.Fraction(c) for c in row] for row in a]) != 0
    b = [float(sum(fractions.Fraction(c)*fractions.Fraction(x)
                   for c,x in zip(row, solution))) for row in a]
    imports = {'both_imports': GAUSS+' CALL_LIB AKTRIX;',
               'legacy_import': 'CALL_LIB AKTRIX;'}.get(name, GAUSS)
    case('Gauss solucao',name,linear_body(a,b),lib=imports)
    cases[-1]['linear'] = (a,b,solution)

for name,a,b,msg in [
    ('inconsistent', [[1,2],[2,4]], [1,3], 'sistema incompativel'),
    ('infinite', [[1,2],[2,4]], [1,2], 'sistema indeterminado'),
    ('free_first', [[0,1],[0,2]], [3,6], 'sistema indeterminado'),
    ('free_first_bad', [[0,1],[0,2]], [3,7], 'sistema incompativel'),
    ('null_row', [[0]], [0], 'infinitas solucoes'),
    ('null_row_bad', [[0]], [1e-300], 'sistema incompativel'),
    ('near_reject', [[1,1],[1,1.0000000000000002]], [2,2], 'pivo proximo de zero'),
    ('rectangular', [[1,2,3],[4,5,6]], [1,2], 'quadrada'),
    ('wrong_rhs', [[1,0],[0,1]], [1], 'dimensoes'),
    ('nan_a', [['0.0/0.0']], [1], 'valores finitos'),
    ('inf_b', [[1]], ['1.0/0.0'], 'valores finitos'),
    ('overflow', [[1e-300]], [1e300], 'fora do intervalo'),
    ('underflow', [[1e300]], [1e-300], 'fora do intervalo'),
    ('rounded_subnormal', [[3e23]], [1e-300], 'residuo excessivo'),
]:
    runtime('Gauss diagnostico',name,linear_body(a,b),msg,lib=GAUSS)

for name,body,msg in [
    ('empty_matrix','Matrix $VT_A[0][0];','dimensao entre'),
    ('empty_vector','Vector $VT_B[0];','dimensao entre'),
    ('non_vector','Matrix $VT_A[1][1]; '+expr('Fcc_SOLVE($VT_A,$VT_A)'),'tipos incompativeis'),
    ('non_matrix','Vector $VT_B[1]; '+expr('Fcc_SOLVE($VT_B,$VT_B)'),'tipos incompativeis'),
    ('other_trix',expr('Fcc_IDENTITY(1)'),'importe CALL_LIB AKTRIX'),
]:
    case('Gauss compilacao',name,body,lib=GAUSS,compile_error=True,err=msg)

case('Gauss memoria','reuse_inputs',
     md('A',[[0,2],[1,3]])+vd('B',[4,7])+
     'Vector $VT_X=Fcc_SOLVE($VT_A,$VT_B); $VT_X[0]=99; '+
     'Psh >> $VT_A >> $VT_B >> Fcc_SOLVE($VT_A,$VT_B) \\L;',
     lib=GAUSS,expected='[[0, 2], [1, 3]][4, 7][1, 2]\n')
case('Gauss memoria','order_90',
     'Matrix $VT_A[90][90]; Vector $VT_B[90]; Int $VR_I; '
     'FOR $VR_I=0; $VR_I<90; $VR_I++ :: $VT_A[$VR_I][$VR_I]=1; $VT_B[$VR_I]=$VR_I; ::EFOR '
     'Vector $VT_X=Fcc_SOLVE($VT_A,$VT_B); '+expr('$VT_X[89]'),
     lib=GAUSS,expected='89\n')

# A nonzero pivot in AKTRIX remains usable even below AKSOLVER's cutoff.
# Programs importing both libraries already resolved Fcc_SOLVE via AKTRIX.
for mode, imports in [('trix', TRIX), ('solver', GAUSS),
                      ('both', TRIX+' '+GAUSS), ('reverse', GAUSS+' '+TRIX)]:
    for tag, delta in [('ulp',2**-52), ('cut',2**-48), ('above',2**-47), ('tiny',None)]:
        a = [[1,1],[1,1+delta]] if delta else [[1e-300,0],[0,1e-300]]
        b = [0,-delta] if delta else [1e-300,-1e-300]
        name = mode+'_'+tag
        if mode == 'solver' and tag in ('ulp','cut'):
            runtime('Gauss compat', name, linear_body(a,b), 'pivo proximo de zero', lib=imports)
        else:
            case('Gauss compat', name, linear_body(a,b), lib=imports)
            cases[-1]['linear'] = (a,b,[1,-1])

# Reverse the rows of 91 I + J (J all ones). The row sum contribution
# of J to A*[1,...,90] is 4095. Every coefficient is nonzero.
for mode, imports in [('trix', TRIX), ('solver', GAUSS)]:
    dense = """Matrix $VT_A[90][90]; Vector $VT_B[90]; Int $VR_I; Int $VR_J;
FOR $VR_I=0; $VR_I<90; $VR_I++ ::
    FOR $VR_J=0; $VR_J<90; $VR_J++ :: $VT_A[$VR_I][$VR_J]=1; ::EFOR
    $VT_A[$VR_I][89-$VR_I]=92;
    $VT_B[$VR_I]=4095+91*(90-$VR_I);
::EFOR
"""
    case('Gauss densa', mode+'_dense90', dense+expr('Fcc_SOLVE($VT_A,$VT_B)'), lib=imports)
    cases[-1]['linear'] = ([[92 if i+j==89 else 1 for j in range(90)] for i in range(90)],
                           [4095+91*(90-i) for i in range(90)], list(range(1,91)))

# Hand-derived canonical forms. Verify the pivot columns independently,
# then compare both the first reduction and the reduction of that result.
def check_reduced(reference, output):
    rank, want, original = reference
    actual_rank, first, second, unchanged = map(json.loads, output.splitlines())
    assert actual_rank == rank and unchanged == original
    for matrix in (first, second):
        assert len(matrix) == len(want)
        pivots = []
        for i, (row, target) in enumerate(zip(matrix, want)):
            assert len(row) == len(target)
            assert all(math.isclose(x,y,abs_tol=1e-14,rel_tol=1e-12) for x,y in zip(row,target))
            if any(row):
                k = next(j for j,x in enumerate(row) if x)
                assert len(pivots)==i and (not pivots or k>pivots[-1])
                assert all(r[k]==int(j==i) for j,r in enumerate(matrix))
                pivots.append(k)
        assert len(pivots)==rank

for name,a,want in [
    ('zero', [[0,0,0],[0,0,0]], [[0,0,0],[0,0,0]]),
    ('dependent', [[1,2,3],[2,4,6]], [[1,2,3],[0,0,0]]),
    ('free', [[0,0,2,4],[0,3,6,9]], [[0,1,0,-1],[0,0,1,2]]),
    ('tall', [[0,2],[1,1],[2,4]], [[1,0],[0,1],[0,0]]),
    ('third', [[3,1]], [[1,1/3]]),
    ('near', [[1,1],[1,1+2**-52]], [[1,1],[0,0]]),
    ('resolved', [[1,1],[1,1+2**-30]], [[1,0],[0,1]]),
    ('mixed', [[1e-300,0],[0,1e300]], [[1,0],[0,1]]),
]:
    case('Jordan RREF',name,md('A',a)+'Matrix $VT_R=Fcc_RREF($VT_A); '+
         expr('Fcc_RANK($VT_A)')+expr('$VT_R')+expr('Fcc_RREF($VT_R)')+expr('$VT_A'),lib=GAUSS)
    cases[-1]['reduced'] = (sum(any(row) for row in want),want,a)

for name,a,x in [
    ('scalar', [[3]], [1/3]),
    ('identity', [[1,0],[0,1]], [2,-3]),
    ('diagonal', [[1e-300,0],[0,-1e300]], [-1,1]),
    ('upper', [[2,1,3],[0,2,-1],[0,0,4]], [0,3,-1]),
    ('swaps', [[0,0,2],[1,0,0],[0,-3,0]], [1,2,3]),
    ('fractions', [[0.25,-1.5],[2.5,0.5]], [-0.75,1.25]),
    ('overdetermined', [[1,2],[0,1],[2,4]], [3,-2]),
    ('ill_conditioned', [[1,1],[1,1+2**-30]], [1,-1]),
    ('growth', [[1e308,1e308],[1e308,-1e308]], [0.5,0.5]),
]:
    b=[float(sum(fractions.Fraction(c)*fractions.Fraction(v) for c,v in zip(row,x))) for row in a]
    case('Jordan solucao',name,md('A',a)+vd('B',b)+expr('Fcc_GAUSSJORDAN($VT_A,$VT_B)'),lib=GAUSS)
    cases[-1]['linear']=(a,b,x)

case('Jordan solucao','dense90',dense+expr('Fcc_GAUSSJORDAN($VT_A,$VT_B)'),lib=GAUSS)
cases[-1]['linear']=([[92 if i+j==89 else 1 for j in range(90)] for i in range(90)],
                     [4095+91*(90-i) for i in range(90)],list(range(1,91)))
case('Jordan solucao','compare',md('A',[[0,2],[1,3]])+vd('B',[4,7])+
     expr('Fcc_GAUSSJORDAN($VT_A,$VT_B)')+expr('Fcc_SOLVE($VT_A,$VT_B)')+expr('$VT_A')+expr('$VT_B'),
     lib=GAUSS,expected='[1, 2]\n[1, 2]\n[[0, 2], [1, 3]]\n[4, 7]\n')

for name,a,b,msg in [
    ('singular',[[1,2],[2,4]],[1,2],'indeterminado, variavel livre [1]'),
    ('inconsistent',[[1,2],[2,4]],[1,3],'incompativel'),
    ('wide',[[0,1,2],[0,0,1]],[1,2],'variavel livre [0]'),
    ('wide_last',[[1,2]],[3],'variavel livre [1]'),
    ('tall_bad',[[1],[1]],[1,2],'incompativel'),
    ('near_cut',[[1,1],[1,1+2**-52]],[2,2],'indeterminado'),
    ('length',[[1]],[1,2],'dimensoes'),
    ('inf',[[1]],['1.0/0.0'],'valores finitos'),
    ('overflow',[[1e-300]],[1e300],'fora do intervalo'),
    ('underflow',[[1e300]],[1e-300],'fora do intervalo'),
    ('residual',[[3e23]],[1e-300],'residuo excessivo'),
]:
    runtime('Jordan erro',name,md('A',a)+vd('B',b)+expr('Fcc_GAUSSJORDAN($VT_A,$VT_B)'),msg,lib=GAUSS)
for name,a,fn,msg in [
    ('nan',[['0.0/0.0']],'RANK','valores finitos'),
    ('inf_matrix',[['1.0/0.0']],'RREF','valores finitos'),
    ('rref_over',[[1e-300,1e300]],'RREF','fora do intervalo'),
    ('rref_under',[[1e300,1e-300]],'RREF','fora do intervalo'),
]:
    runtime('Jordan erro',name,md('A',a)+expr('Fcc_'+fn+'($VT_A)'),msg,lib=GAUSS)

for name,body,lib,msg in [
    ('no_import',md('A',[[1]])+expr('Fcc_RREF($VT_A)'),'','importe CALL_LIB AKSOLVER'),
    ('trix_only',md('A',[[1]])+expr('Fcc_RANK($VT_A)'),TRIX,'importe CALL_LIB AKSOLVER'),
    ('type',vd('B',[1])+expr('Fcc_RANK($VT_B)'),GAUSS,'tipos incompativeis'),
    ('rhs_type',md('A',[[1]])+expr('Fcc_GAUSSJORDAN($VT_A,$VT_A)'),GAUSS,'tipos incompativeis'),
    ('missing',md('A',[[1]])+expr('Fcc_GAUSSJORDAN($VT_A)'),GAUSS,"esperado ','"),
    ('extra',md('A',[[1]])+expr('Fcc_RREF($VT_A,$VT_A)'),GAUSS,"esperado ')'"),
    ('empty','Matrix $VT_A[0][1];'+expr('Fcc_RANK($VT_A)'),GAUSS,'dimensao entre'),
]:
    case('Jordan compilacao',name,body,lib=lib,compile_error=True,err=msg)
case('Jordan limite','oversize','Matrix $VT_A[91][91];'+expr('Fcc_RREF($VT_A)'),
     lib=GAUSS,compile_error=True,err='limite de 8192 elementos')
case('Jordan limite','maximum','Matrix $VT_A[1][8192]; $VT_A[0][8191]=2; '+
     'Matrix $VT_R=Fcc_RREF($VT_A); '+expr('$VT_R[0][8191]'),lib=GAUSS,expected='1\n')

# PA=LU is checked from the printed public matrix, independently of the
# runtime's pivot search. The expected permutation is specified per fixture.
def check_lu(data,output):
    a,perm,want_det,b,x=data
    packed,det_value,got,preserved,rhs=map(json.loads,output.splitlines())
    n=len(a)
    assert preserved==a and rhs==b
    assert len(packed)==n and all(len(row)==n+1 and all(map(math.isfinite,row)) for row in packed)
    assert [row[n] for row in packed]==perm and sorted(perm)==list(range(n))
    lower=[[int(i==j) if j>=i else packed[i][j] for j in range(n)] for i in range(n)]
    upper=[[0 if i>j else packed[i][j] for j in range(n)] for i in range(n)]
    for i in range(n):
        assert lower[i][i]==1 and upper[i][i]!=0
        for j in range(n):
            terms=[lower[i][k]*upper[k][j] for k in range(min(i,j)+1)]
            ref=a[perm[i]][j]
            assert abs(math.fsum(terms)-ref)<=1e-12*(abs(ref)+sum(map(abs,terms)))
    assert math.isclose(det_value,want_det,rel_tol=1e-12,abs_tol=0)
    check_linear((a,b,x),json.dumps(got))

def diagonal(values):
    return [[x if i==j else 0 for j in range(len(values))] for i,x in enumerate(values)]

factor='Matrix $VT_F=Fcc_LU($VT_A); '
solve='Fcc_LUSOLVE($VT_F,$VT_B)'
ludet='Fcc_LUDET($VT_F)'
lu_output=factor+expr('$VT_F')+expr(ludet)+expr(solve)+expr('$VT_A')+expr('$VT_B')
sample=[[4,2,1],[2,1,3],[1,3,1]]
for name,a,perm,x in [
    ('scalar',[[-3]],[0],[1/3]),
    ('identity',diagonal([1,1,1]),[0,1,2],[1,0,-2]),
    ('diagonal',diagonal([-2,3,0.5,4]),[0,1,2,3],[2,1,-4,3]),
    ('lower',[[4,0,0],[1,3,0],[2,-1,5]],[0,1,2],[1,2,3]),
    ('upper',[[2,1,3],[0,2,-1],[0,0,4]],[0,1,2],[0,3,-1]),
    ('swap',[[0,2],[1,3]],[1,0],[1,2]),
    ('later',sample,[0,2,1],[1,-2,3]),
    ('even',[[0,0,2],[1,0,0],[0,-3,0]],[1,2,0],[1,2,3]),
    ('fractions',[[0.25,-1.5],[2.5,0.5]],[1,0],[-0.75,1.25]),
    ('mixed',diagonal([1e-300,-1e300]),[0,1],[1,-1]),
    ('ill',[[1,1],[1,1+2**-30]],[0,1],[1,-1]),
    ('above',[[1,1],[1,1+2**-47]],[0,1],[1,-1]),
    ('hilbert',[[1/(i+j+1) for j in range(4)] for i in range(4)],[0,2,1,3],[1,1,1,1]),
]:
    b=[float(sum(fractions.Fraction(c)*fractions.Fraction(t) for c,t in zip(row,x))) for row in a]
    want=float(det([[fractions.Fraction(v) for v in row] for row in a]))
    case('LU fatores',name,md('A',a)+vd('B',b)+lu_output,lib=GAUSS)
    cases[-1]['lu']=(a,perm,want,b,x)
case('LU fatores','dense90',dense+lu_output,lib=GAUSS)
cases[-1]['lu']=([[92 if i+j==89 else 1 for j in range(90)] for i in range(90)],
                  list(reversed(range(90))),float(-181*91**89),
                  [4095+91*(90-i) for i in range(90)],list(range(1,91)))

# Exact powers of two make the partial products exceed even x87's exponent range.
for name,values,want in [
    ('intermediate_over',[2.0**1000]*18+[2.0**-1000]*18,1),
    ('intermediate_under',[2.0**-1000]*18+[2.0**1000]*18,1),
    ('smallest',['2.2250738585072014e-308/4503599627370496.0'],5e-324),
    ('largest',[1.7976931348623157e308],1.7976931348623157e308),
]:
    case('LU determinante',name,md('A',diagonal(values))+factor+expr(ludet),lib=GAUSS)
    cases[-1]['lu_det']=want
case('LU determinante','compare',md('A',sample)+factor+expr(ludet)+expr('Fcc_DET($VT_A)'),
     lib=GAUSS+TRIX,expected='-25\n-25\n')
case('LU determinante','zero_legacy',md('A',[[1,2],[2,4]])+expr('Fcc_DET($VT_A)'),
     lib=GAUSS+TRIX,expected='0\n')

prefix=md('A',sample)+vd('B',[3,9,-2])+factor
alias='Matrix $VT_G=$VT_F; '
copy='Matrix $VT_Z[3][4]; Matrix $VT_C=Fcc_MATADD($VT_F,$VT_Z); '
for name,body,expected in [
    ('reuse',vd('C',[7,6,5])+expr(solve)+expr('Fcc_LUSOLVE($VT_F,$VT_C)')+expr(ludet)+expr(solve),
     '[1, -2, 3]\n[1, 1, 1]\n-25\n[1, -2, 3]\n'),
    ('compare',expr(solve)+expr('Fcc_SOLVE($VT_A,$VT_B)')+expr('Fcc_GAUSSJORDAN($VT_A,$VT_B)'),
     '[1, -2, 3]\n'*3),
    ('alias',alias+'$VT_F=Fcc_LU(Fcc_IDENTITY(3)); '+expr('Fcc_LUDET($VT_G)')+expr(ludet),'-25\n1\n'),
    ('snapshot','$VT_A[0][0]=99; Vector $VT_X='+solve+'; $VT_X[0]=42; '+expr(solve)+expr('$VT_B'),
     '[1, -2, 3]\n[3, 9, -2]\n'),
    ('copy',copy+'$VT_C[0][0]=0; '+expr('$VT_F[0][0]')+expr(ludet),'4\n-25\n'),
    ('operations','Matrix $VT_T=Fcc_TRANSPOSE($VT_F); '+expr('Fcc_ROWS($VT_T)')+
     expr('Fcc_COLS($VT_T)')+expr('$VT_T[3][1]')+expr(solve),'4\n3\n2\n[1, -2, 3]\n'),
    ('repeat','Vector $VT_X; Int $VR_I; FOR $VR_I=0; $VR_I<1000; $VR_I++ :: $VT_X='+solve+
     '; ::EFOR '+expr('$VT_X')+expr(ludet),'[1, -2, 3]\n-25\n'),
]:
    case('LU reuso',name,prefix+body,lib=GAUSS if name=='compare' else GAUSS+TRIX,expected=expected)

for name,a,msg in [
    ('singular',[[1,2],[2,4]],'matriz singular em LU'),
    ('zero',[[0]],'matriz singular em LU'),
    ('cut',[[1,1],[1,1+2**-48]],'numericamente singular'),
    ('below',[[1,1],[1,1+2**-52]],'numericamente singular'),
    ('rect',[[1,2]],'quadrada'),
    ('nan',[['0.0/0.0']],'valores finitos'),
    ('inf',[['1.0/0.0']],'valores finitos'),
    ('public_over',[[1e308,1e308],[1e308,-1e308]],'fora do intervalo'),
    ('public_under',[[1e300,0],[1e-300,1]],'fora do intervalo'),
    ('reconstruction',[[3e23,0],[1e-300,1]],'reconstrucao LU imprecisa'),
    ('det_over',diagonal([1e300,1e300]),'fora do intervalo'),
    ('det_under',diagonal([1e-300,1e-300]),'fora do intervalo'),
]:
    runtime('LU numerico',name,md('A',a)+factor+expr(ludet),msg,lib=GAUSS)
for name,a,b,msg in [
    ('rhs_size',[[1]],[1,2],'dimensoes LU'),
    ('rhs_nan',[[1]],['0.0/0.0'],'valores finitos'),
    ('rhs_inf',[[1]],['1.0/0.0'],'valores finitos'),
    ('solve_over',[[1e-300]],[1e300],'fora do intervalo'),
    ('solve_under',[[1e300]],[1e-300],'fora do intervalo'),
    ('residual',[[3e23]],[1e-300],'residuo excessivo'),
]:
    runtime('LU numerico',name,md('A',a)+vd('B',b)+factor+expr(solve),msg,lib=GAUSS)
for name,body,msg in [
    ('forged',md('C',[[4,2,1,0],[0.25,2.5,0.75,2],[0.5,0,2.5,1]])+expr('Fcc_LUDET($VT_C)'),'fatoracao LU invalida'),
    ('copy_rejected',copy+expr('Fcc_LUSOLVE($VT_C,$VT_B)'),'fatoracao LU invalida'),
    ('mutated_alias',alias+'$VT_G[1][0]=0; '+expr(solve),'fatores LU alterados'),
    ('permutation','$VT_F[1][3]=0; '+expr(ludet),'permutacao LU alterada'),
    ('nan_factor','$VT_F[0][1]=0.0/0.0; '+expr(ludet),'fatores LU alterados'),
    ('private_read',expr('$VT_F[3][0]'),'fora dos limites'),
    ('private_write','$VT_F[2][4]=0;','fora dos limites'),
]:
    runtime('LU integridade',name,prefix+body,msg,lib=GAUSS+TRIX)

for name,body,lib,msg in [
    ('no_import',md('A',[[1]])+factor,'','importe CALL_LIB AKSOLVER'),
    ('literal_subnormal',md('A',[[5e-324]])+factor,GAUSS,'decimal fora do intervalo'),
    ('trix',md('A',[[1]])+factor,TRIX,'importe CALL_LIB AKSOLVER'),
    ('type',vd('B',[1])+expr('Fcc_LU($VT_B)'),GAUSS,'tipos incompativeis'),
    ('rhs_type',md('A',[[1]])+expr('Fcc_LUSOLVE($VT_A,$VT_A)'),GAUSS,'tipos incompativeis'),
    ('missing',md('A',[[1]])+expr('Fcc_LUSOLVE($VT_A)'),GAUSS,"esperado ','"),
    ('extra',md('A',[[1]])+expr('Fcc_LUDET($VT_A,$VT_A)'),GAUSS,"esperado ')'"),
    ('empty','Matrix $VT_A[0][0];'+factor,GAUSS,'dimensao entre'),
    ('oversize','Matrix $VT_A[91][91];'+factor,GAUSS,'limite de 8192 elementos'),
]:
    case('LU compilacao',name,body,lib=lib,compile_error=True,err=msg)

runtime('LU memoria','limit','Psh >> Fcc_REC(300); // AKDLANG_MEMORY=64\n','limite de memoria AKTRIX',
        lib=GAUSS+TRIX,extra='Int Fcc_REC(Int $VR_N) :: Matrix $VT_F=Fcc_LU(Fcc_IDENTITY(90)); '
        'IF $VR_N==0 :: ret 0; ::EIF ret Fcc_REC($VR_N-1)+$VT_F[0][0]; ::EFcc')

# Jacobi references use 80-digit direct elimination, independent of the runtime.
def jacobi_reference(a,b):
    with decimal.localcontext() as ctx:
        ctx.prec=80
        n=len(a)
        rows=[[decimal.Decimal(v) for v in row+[rhs]] for row,rhs in zip(a,b)]
        for k in range(n):
            pivot=max(range(k,n),key=lambda i: abs(rows[i][k]))
            rows[k],rows[pivot]=rows[pivot],rows[k]
            for i in range(k+1,n):
                ratio=rows[i][k]/rows[k][k]
                for j in range(k,n+1):
                    rows[i][j]-=ratio*rows[k][j]
        x=[decimal.Decimal(0)]*n
        for i in reversed(range(n)):
            x[i]=(rows[i][-1]-sum(rows[i][j]*x[j] for j in range(i+1,n)))/rows[i][i]
        return list(map(float,x))

def verify_jacobi(data,out):
    a,b,x0,tol,want=data
    x=json.loads(out)
    assert len(x)==len(want) and all(math.isfinite(v) for v in x)
    assert all(math.isclose(v,w,abs_tol=2e-11,rel_tol=2e-11) for v,w in zip(x,want)), x
    F=fractions.Fraction
    for i,(row,rhs) in enumerate(zip(a,b)):
        terms=[F(c)*F(v) for c,v in zip(row,x)]
        residual=abs(sum(terms)-F(rhs))
        scale=abs(F(rhs))+sum(map(abs,terms))
        # The independent solution, never X0 or a runtime stopping scale,
        # identifies rows whose analytic terms are all zero.
        if not rhs and all(c==0 or v==0 for c,v in zip(row,want)):
            scale=sum(abs(F(c)) for c in row)
        assert residual<=F(tol)*scale,(i,residual,scale)

def jac_body(a,b,x0,tol,limit):
    return (md('A',a)+vd('B',b)+vd('X0',x0)+
            expr(f'Fcc_JACOBI($VT_A,$VT_B,$VT_X0,{tol},{limit})'))

ja=[[10,-1,2],[-1,11,-1],[2,-1,10]]
jb=[14,18,30]
for name,goal,a,b,x0,limit in [
    ('scalar','Resolver 3x = 1 sem truncamento',[[3]],[1],[0],2),
    ('diagonal','Aceitar resultado exato na última atualização',[[2,0],[0,-4]],[1,3],[0,0],1),
    ('reference','Resolver o exemplo de referência em até 22 atualizações',ja,jb,[0,0,0],22),
    ('initial','Preservar estimativa inicial exata',ja,jb,[1,2,3],1),
    ('initial_close','Aceitar estimativa inicial de resíduo admissível',[[1]],[1],[1+2**-42],1),
    ('four','Resolver sistema de ordem quatro com sinais mistos',[[5,-1,0,1],[1,6,-1,0],[0,-1,5,1],[1,1,0,4]],[2,-2,5,7],[1,2,3,4],100),
    ('upper','Usar somente o vetor anterior em triangular superior',[[2,-1,1],[0,1,2],[0,0,1]],[3,8,3],[0,0,0],3),
    ('lower','Distinguir Jacobi de atualização em ordem sequencial',[[1,0],[1,1]],[1,2],[0,0],2),
    ('not_dominant','Aceitar convergência sem dominância diagonal estrita',[[1,2],[0.2,1]],[5,2.2],[0,0],200),
    ('slow','Manter oscilações amortecidas até a convergência',[[100,99],[99,100]],[199,199],[0,0],4000),
    ('slow_alt','Aceitar convergência lenta com sinais alternados',[[100,-99],[-99,100]],[199,-199],[1,1],4000),
    ('row_zero','Tratar uma linha de termo independente nulo',[[2,-1],[-1,2]],[0,3],[0,0],100),
    ('near_zero','Preservar componente da solução próxima de zero',[[4,1],[1,3]],[1+2**-40,3],[0,0],100),
    ('homogeneous','Aceitar aproximação geométrica de zero',[[2,-1],[-1,2]],[0,0],[1,2],100),
    ('homogeneous_alt','Aceitar decaimento com alternância de sinais',[[2,1],[1,2]],[0,0],[2,2],100),
    ('all_zero','Aceitar zero sem divisão por escala nula',[[2,1],[1,2]],[0,0],[0,0],1),
    ('block','Isolar subsistema homogêneo de um bloco não homogêneo',[[2,-1,0],[-1,2,0],[0,0,3]],[0,0,9],[1,2,0],100),
    ('tiny_block','Aceitar decaimento geométrico ao lado de solução de escala mínima',[[2,1,0],[1,2,0],[0,0,1]],[0,0,1e-300],[1,1,0],100),
    ('block_scale','Preservar a escala local do bloco homogêneo',[[2,1,0],[1,2,0],[0,0,1]],[0,0,1e200],[1,1,1e200],100),
    ('tiny','Aceitar diagonal minúscula bem escalada',[[1e-300,0],[0,-1e-300]],[1e-300,1e-300],[0,0],2),
    ('huge','Resolver sistema com coeficientes grandes',[[1e300,0],[0,-1e300]],[1e300,1e300],[0,0],2),
    ('mixed','Tratar escalas de linhas heterogêneas',[[1e-300,2e-301],[1e299,1e300]],[1.4e-300,2.1e300],[0,0],100),
    ('largest','Preservar maior Double representável',[[1]],[1.7976931348623157e308],[0],1),
]:
    want=jacobi_reference(a,b)
    case('Jacobi solucao',name,jac_body(a,b,x0,1e-12,limit),lib=GAUSS)
    cases[-1].update(jacobi=(a,b,x0,1e-12,want),goal=goal,limit=limit)

for n in [10,30,60,90]:
    # The dense fixture from Gauss has a reversed diagonal. Build a new one.
    a=[[n+2 if i==j else 1 for j in range(n)] for i in range(n)]
    b=[(n+1)*(i+1)+n*(n+1)//2 for i in range(n)]
    body=f"""Matrix $VT_A[{n}][{n}]; Vector $VT_B[{n}]; Vector $VT_X0[{n}];
Int $VR_I; Int $VR_J;
FOR $VR_I=0; $VR_I<{n}; $VR_I++ ::
 FOR $VR_J=0; $VR_J<{n}; $VR_J++ :: $VT_A[$VR_I][$VR_J]=1; ::EFOR
 $VT_A[$VR_I][$VR_I]={n+2}; $VT_B[$VR_I]={n+1}*($VR_I+1)+{n*(n+1)//2};
::EFOR
"""
    case('Jacobi densa','dense_'+str(n),body+expr('Fcc_JACOBI($VT_A,$VT_B,$VT_X0,1e-14,5000)'),lib=GAUSS)
    cases[-1].update(jacobi=(a,b,[0]*n,1e-14,list(range(1,n+1))),limit=5000,
                     goal=f'Conferir todas as {n} componentes da solução densa')

for name,goal,a,b,x0,tol,limit,msg in [
    ('last','Recusar uma atualização a menos que a referência',ja,jb,[0,0,0],1e-12,21,'MaxIter'),
    ('not_sequential','Rejeitar solução sequencial em uma única atualização',[[1,0],[1,1]],[1,2],[0,0],1e-12,1,'MaxIter'),
    ('divergent','Esgotar o limite em sistema invertível divergente',[[1,2],[2,1]],[3,3],[0,0],1e-12,30,'MaxIter'),
    ('cycle','Detectar período dois exato em matriz singular',[[1,1],[1,1]],[2,2],[0,0],1e-12,10,'oscilacao'),
    ('inconsistent','Diagnosticar ausência de convergência em sistema incompatível',[[1,1],[1,1]],[1,2],[0,0],1e-12,10,'MaxIter'),
    ('false_step','Recusar passo global pequeno com resíduo local elevado',[[1,0,0],[0,2,-1],[0,-1,2]],[1e200,1,1],[1e200,0,0],1e-12,1,'MaxIter'),
    ('false_zero','Impedir que outra escala esconda erro homogêneo',[[1,0,0],[0,2,-1],[0,-1,2]],[1e200,0,0],[1e200,1,1],1e-12,1,'MaxIter'),
    ('stagnation','Exigir resíduo do Double arredondado em 3x = 1',[[3]],[1],[0],1e-20,10,'estagnacao'),
    ('rounding','Rejeitar subnormal com resíduo excessivo',[[3e23]],[1e-300],[0],1e-12,10,'estagnacao'),
    ('zero_diag','Recusar diagonal nula sem reordenar equações',[[0,1],[1,1]],[1,2],[0,0],1e-12,10,'diagonal nula'),
    ('unsafe','Recusar diagonal insegura mesmo em triangular invertível',[[1e-20,1],[0,1]],[1,1],[0,0],1e-12,10,'insegura'),
    ('rect','Recusar matriz retangular',[[1,2]],[1],[0],1e-12,10,'quadrada'),
    ('rhs','Validar comprimento de B',[[1]],[1,2],[0],1e-12,10,'dimensoes'),
    ('start','Validar comprimento de X0',[[1]],[1],[0,0],1e-12,10,'dimensoes'),
    ('overflow','Detectar resultado maior que Double',[[1e-300]],[1e300],[0],1e-12,10,'overflow'),
    ('underflow','Detectar arredondamento destrutivo para zero',[[1e300]],[1e-300],[0],1e-12,10,'underflow'),
]:
    runtime('Jacobi diagnostico',name,jac_body(a,b,x0,tol,limit),msg,lib=GAUSS)
    cases[-1]['goal']=goal
for name,field,invalid,msg in [
    ('tol_zero',3,0,'tolerancia'),('tol_negative',3,-1,'tolerancia'),
    ('tol_nan',3,'0.0/0.0','tolerancia'),('tol_inf',3,'1.0/0.0','tolerancia'),
    ('zero_limit',4,0,'MaxIter positivo'),('negative_limit',4,-1,'MaxIter positivo'),
    ('a_nan',0,[['0.0/0.0']],'coeficientes finitos'),('a_inf',0,[['1.0/0.0']],'coeficientes finitos'),
    ('b_nan',1,['0.0/0.0'],'vetores finitos'),('b_inf',1,['1.0/0.0'],'vetores finitos'),
    ('x_nan',2,['0.0/0.0'],'vetores finitos'),('x_inf',2,['1.0/0.0'],'vetores finitos'),
]:
    params=[[[1]],[1],[0],1e-12,10]
    params[field]=invalid
    runtime('Jacobi entradas',name,jac_body(*params),msg,lib=GAUSS)
    cases[-1]['goal']=f'Recusar {["A","B","X0","Tol","MaxIter"][field]} = {invalid}'

jprefix=md('A',[[1,0],[1,1]])+vd('B',[1,2])+vd('X0',[0,0])
jargs=['$VT_A','$VT_B','$VT_X0','1e-12','2']
def jcall(args): return 'Fcc_JACOBI('+','.join(args)+')'
for name,lib,arguments,msg in [
    ('import','',jargs,'importe CALL_LIB AKSOLVER'),
    ('matrix',GAUSS,['$VT_B']+jargs[1:],'tipos incompativeis'),
    ('vector',GAUSS,[jargs[0],jargs[0]]+jargs[2:],'tipos incompativeis'),
    ('initial',GAUSS,jargs[:2]+['$VT_A']+jargs[3:],'tipos incompativeis'),
    ('tol',GAUSS,jargs[:3]+['$VT_B','2'],'tipos incompativeis'),
    ('maxiter',GAUSS,jargs[:4]+['2.5'],'Int para MaxIter'),
    ('missing',GAUSS,jargs[:-1],"esperado ','"),
    ('extra',GAUSS,jargs+['2'],"esperado ')'"),
]:
    case('Jacobi compilacao',name,jprefix+expr(jcall(arguments)),lib=lib,compile_error=True,err=msg)
    cases[-1]['goal']='Validar a rejeição de '+jcall(arguments)+(' sem importação' if not lib else '')
for name,goal,body,expected in [
    ('compare','Comparar com Gauss, Gauss-Jordan e LU',expr(jcall(jargs))+expr('Fcc_SOLVE($VT_A,$VT_B)')+
     expr('Fcc_GAUSSJORDAN($VT_A,$VT_B)')+expr('Fcc_LUSOLVE(Fcc_LU($VT_A),$VT_B)'),'[1, 1]\n'*4),
    ('reuse','Preservar A, B, X0 e resultados independentes após mil chamadas',
     'Vector $VT_X='+jcall(jargs)+'; Vector $VT_Y; Int $VR_I; FOR $VR_I=0; $VR_I<1000; $VR_I++ :: $VT_Y='+
     jcall(jargs)+'; ::EFOR $VT_X[0]=9; '+expr('$VT_Y')+expr('$VT_A')+expr('$VT_B')+expr('$VT_X0'),
     '[1, 1]\n[[1, 0], [1, 1]]\n[1, 2]\n[0, 0]\n'),
    ('initial_copy','Devolver objeto independente mesmo com estimativa inicial exata',
     'Vector $VT_Z[2]={1,1}; Vector $VT_X=Fcc_JACOBI($VT_A,$VT_B,$VT_Z,1e-12,1); $VT_X[0]=9; '+expr('$VT_Z'),'[1, 1]\n'),
]:
    case('Jacobi memoria',name,jprefix+body,lib=GAUSS,expected=expected)
    cases[-1]['goal']=goal

# BUG-AKSOLVER-001: exact triangular solutions, independent of any scale
# chosen by the runtime. The public program must respect the iteration cap.
bug_a=[[1,1,0],[0,1,1],[0,0,1]]
bug_b=[0,0,1]
bug_x=[1e100,1e30,0]
for name,goal,a,b,x0,limit,want in [
    ('reported','Reproduzir o caso reportado com limite 100',bug_a,bug_b,bug_x,100,[1,-1,1]),
    ('two','Recusar o vetor incorreto da segunda atualização',bug_a,bug_b,bug_x,2,None),
    ('three','Aceitar a solução exata na terceira atualização',bug_a,bug_b,bug_x,3,[1,-1,1]),
    ('lower','Propagar a dependência na direção inversa',[[1,0,0],[1,1,0],[0,1,1]],[1,0,0],[0,1e30,1e100],3,[1,-1,1]),
    ('scaled','Preservar a solução após reescalar as equações',[[1e-150,1e-150,0],[0,1e150,1e150],[0,0,1] ],bug_b,bug_x,3,[1,-1,1]),
    ('tiny_rhs','Preservar a solução não nula de escala muito pequena',bug_a,[0,0,1e-100],bug_x,3,[1e-100,-1e-100,1e-100]),
    ('negative','Inverter sinais e manter o limite exato',bug_a,[0,0,-1],[-1e100,-1e30,0],3,[-1,1,-1]),
    ('chain','Propagar três dependências transitivas',[[1,1,0,0],[0,1,1,0],[0,0,1,1],[0,0,0,1]],[0,0,0,2],[1e150,1e90,1e30,0],4,[-2,2,-2,2]),
]:
    body=jac_body(a,b,x0,1e-12,limit)
    if want is None:
        runtime('BUG001 triangular',name,body,'sem convergencia em MaxIter',lib=GAUSS)
    else:
        case('BUG001 triangular',name,body,lib=GAUSS)
        cases[-1]['exact_triangular']=(a,b,want)
    cases[-1].update(goal=goal,params=(a,b,x0,limit))

def verify_triangular(data,out):
    a,b,want=data
    got=json.loads(out)
    F=fractions.Fraction
    r=[sum(F(c)*F(v) for c,v in zip(row,got))-F(rhs) for row,rhs in zip(a,b)]
    assert got==want and not any(r), (got, want, list(map(float,r)))

# Noncontiguous independent zero blocks and forced rows in the same system.
for name,goal,a,b,x0,limit,want in [
    ('interleaved','Separar índices intercalados sem permutar as equações',
     [[1,0,1,0,0],[0,2,0,1,0],[0,0,1,0,1],[0,1,0,2,0],[0,0,0,0,1]],
     [0,0,0,0,1],[1e100,1,1e30,1,0],100,[1,0,-1,0,1]),
    ('extreme_decay','Reduzir bloco homogêneo com partida extrema sem mascarar o erro',
     [[2,1,0],[1,2,0],[0,0,1]],[0,0,3],[1e100,1e100,0],500,[0,0,3]),
    ('tiny_decay','Preservar decaimento relativo em bloco de amplitude diminuta',
     [[2,1,0],[1,2,0],[0,0,1]],[0,0,3],[1e-100,1e-100,0],100,[0,0,3]),
    ('pure','Controlar erro absoluto em sistema inteiramente homogêneo',
     [[2,-1],[-1,2]],[0,0],[1e100,1e100],500,[0,0]),
]:
    case('BUG001 blocos',name,jac_body(a,b,x0,1e-12,limit),lib=GAUSS)
    cases[-1].update(goal=goal,params=(a,b,x0,limit),jacobi=(a,b,x0,1e-12,want),
                     zero_bound=1e-112 if name=='tiny_decay' else 1e-12)

# Share only fixtures with identical mathematical contracts. Copy the case
# before changing its source so the original Jacobi tests still run unchanged.
def gs_fixture(c):
    name=c['name']
    if c['cat']=='Jacobi compilacao': return 170
    if c['cat']=='Jacobi solucao':
        if name in ('diagonal','upper','lower'): return 173
        if name in ('homogeneous','homogeneous_alt','all_zero','block','tiny_block','block_scale'): return 176
        if name in ('tiny','huge','mixed','largest'): return 180
        return 171
    if c['cat']=='Jacobi densa': return 174
    if c['cat']=='Jacobi diagnostico':
        if name in ('last','not_sequential','cycle'): return None
        if name in ('rect','rhs','start','zero_diag','unsafe'): return 179
        if name in ('overflow','underflow','rounding'): return 180
        if name=='inconsistent': return 181
        return 178
    if c['cat']=='Jacobi entradas': return 179
    if c['cat']=='Jacobi memoria': return 182 if name=='compare' else 183
    if c['cat']=='BUG001 triangular': return 177
    if c['cat']=='BUG001 blocos': return 176

for original in cases.copy():
    scenario=gs_fixture(original)
    if scenario is None: continue
    c=original.copy()
    c['cat']=f'GS{scenario}'
    c['source']=c['source'].replace('Fcc_JACOBI','Fcc_GAUSSSEIDEL')
    c['goal']=c['goal'].replace('Fcc_JACOBI','Fcc_GAUSSSEIDEL')
    # cond_inf=199. Request a tighter backward tolerance to keep the
    # independent 2e-11 forward-error check on these slow systems.
    if scenario==171 and c['name'] in ('slow','slow_alt'):
        a,b,x0,_,want=c['jacobi']
        c['jacobi']=(a,b,x0,1e-14,want)
        # Keep both calls in one program, tight first, without changing Jacobi.
        c['source']=program(jac_body(a,b,x0,1e-14,c['limit']).replace('Fcc_JACOBI','Fcc_GAUSSSEIDEL')
                            +expr('Fcc_GAUSSSEIDEL($VT_A,$VT_B,$VT_X0,1e-12,4000)'),GAUSS)
        c['conditioned']=True
        c['goal']='Medir erro direto e resíduo para Tol=1e-14 e 1e-12 com condição 199'
    if scenario==173 and c['name']=='lower': c['goal']='Resolver triangular inferior com limite de dois passos'
    cases.append(c)

def gs_probe(group,name,goal,a,b,x0,limit,want,method='GAUSSSEIDEL'):
    body=jac_body(a,b,x0,1e-12,limit).replace('Fcc_JACOBI','Fcc_'+method)
    if isinstance(want,str):
        runtime(group,name,body,want,lib=GAUSS)
    else:
        case(group,name,body,lib=GAUSS)
        cases[-1]['jacobi']=(a,b,x0,1e-12,want)
    cases[-1].update(goal=goal,limit=limit,params=(a,b,x0,limit))

gs_probe('GS172','sequential','Usar x[0] novo já no primeiro passo',[[1,0],[1,1]],[1,2],[0,0],1,[1,1])
gs_probe('GS177','one','Rejeitar primeiro passo do caso extremo',bug_a,bug_b,bug_x,1,'MaxIter')
gs_probe('GS178','cycle','Detectar ciclo exato antes de sobrescrever a posição',[[1,1],[-1,1]],[0,0],[1,1],2,'oscilacao')
gs_probe('GS178','damped','Aceitar alternância amortecida',[[1,1],[-0.5,1]],[2,0.5],[0,0],100,[1,1])
gs_probe('GS181','singular','Aceitar solução particular sem afirmar unicidade',[[1,1],[1,1]],[2,2],[0,0],1,[2,0])

# Exact error propagation matrices, constructed by acting on the basis.
# For sequential sweeps solve (D+L)T=-U with the independent Decimal
# reference replaced here by exact rational row elimination.
def spectral_reference(a):
    F=fractions.Fraction
    j=[[F(-v,row[i]) if k!=i else F(0) for k,v in enumerate(row)] for i,row in enumerate(a)]
    g=[]
    for i,row in enumerate(j):
        g.append([sum(row[k]*g[k][col] for k in range(i))+(row[col] if col>i else 0)
                  for col in range(3)])
    assert all(sum(j[i][k]*j[k][l]*j[l][m] for k in range(3) for l in range(3))==0
               for i in range(3) for m in range(3))
    assert all(row[0]==0 for row in g)
    assert g[1][1]+g[2][2]==F(-2,3)
    assert g[1][1]*g[2][2]-g[1][2]*g[2][1]==F(-2,3)
    # Initial error is not in the stable eigenspace of the 2x2 block.
    assert sum(g[1])!=sum(g[2])

contrast=[[1,-1,-1],[-1,1,-2],[-1,2,3]]
spectral_reference(contrast)
spd=[[1,.75,.75],[.75,1,.75],[.75,.75,1]]
for name,a,b,method,want in [
    ('nilpotent',contrast,[-1,-2,4],'JACOBI',[1,1,1]),
    ('unstable',contrast,[-1,-2,4],'GAUSSSEIDEL','MaxIter'),
    ('spd_success',spd,[2.5]*3,'GAUSSSEIDEL',[1,1,1]),
    ('spd_failure',spd,[2.5]*3,'JACOBI','MaxIter'),
]:
    gs_probe('GS175',name,'Conferir '+method+' com solução analítica [1,1,1] e espectro conhecido',
             a,b,[0]*3,200,want,method)

# New paired triangular campaign. The known solution alternates +/-1,
# so adjacent terms cancel; the only forced row is at the end of the chain.
for n in range(2,91):
    for upper in (False,True):
        for scaled in ([False,True] if n in (2,45,90) else [False]):
            edge=n-1 if upper else 0
            step=1 if upper else -1
            scale='1e-150' if scaled else '1'
            body=f"""Matrix $VT_A[{n}][{n}]; Vector $VT_B[{n}]; Vector $VT_X0[{n}];
Int $VR_I;
FOR $VR_I=0; $VR_I<{n}; $VR_I++ ::
 $VT_A[$VR_I][$VR_I]={scale}; $VT_X0[$VR_I]=1e100;
::EFOR
FOR $VR_I=0; $VR_I<{n-1}; $VR_I++ ::
 $VT_A[$VR_I+{int(not upper)}][$VR_I+{int(upper)}]={scale};
::EFOR
$VT_B[{edge}]={scale};
"""
            for method,limit in [('JACOBI',n),('GAUSSSEIDEL',n if upper else 1)]:
                body+=expr(f'Fcc_{method}($VT_A,$VT_B,$VT_X0,1e-12,{limit})')
            want=[(-1)**abs(i-edge) for i in range(n)]
            name=('upper_' if upper else 'lower_')+str(n)+('_scaled' if scaled else '')
            case('GS173',name,body,lib=GAUSS,expected=(json.dumps(want)+'\n')*2)
            cases[-1].update(goal=f'Comparar Jacobi e Gauss-Seidel em cadeia de ordem {n} com partida extrema',
                             chain=(n,step,edge,scale))


def verify_conditioned(data,out):
    # For these two matrices ||A^-1||_inf=1, so ||e||_inf <= ||r||_inf.
    # With |x*|=1 and each absolute row sum 199, the backward limit t
    # implies ||e||_inf <= 398t/(1-199t). Use exact binary rationals.
    tight,standard=out.splitlines()
    verify_jacobi(data,tight)
    a,b,_,_,want=data
    F=fractions.Fraction
    for line,tol in [(tight,1e-14),(standard,1e-12)]:
        x=list(map(F,json.loads(line)))
        assert len(x)==2
        t=F(tol)
        error=max(abs(v-F(w)) for v,w in zip(x,want))
        residual=F(0)
        for row,rhs in zip(a,b):
            terms=[v*k for v,k in zip(x,row)]
            r=abs(sum(terms)-rhs)
            assert r<=t*(abs(rhs)+sum(map(abs,terms)))
            residual=max(residual,r)
        assert error<=residual<=398*t/(1-199*t), (error,residual,tol)

# Newton systems. Expected vectors and residuals are independent of the
# numerical Jacobian, the runtime pivot policy and the stopping code.
NS='CALL_LIB AKSOLVER; CALL_LIB AKMATH; CALL_LIB AKFLUX;'
nx='$VT_X[0]'
ny='$VT_X[1]'
circle=[f'{nx}*{nx}+{ny}*{ny}-25',f'{nx}-{ny}-1']
def ns_function(formulas,prefix=''):
    statements='\n'.join(f'$VT_F[{i}]={v};' for i,v in enumerate(formulas))
    return f'Vector Fcc_SYSTEM(Vector $VT_X) ::\nVector $VT_F[{len(formulas)}];\n{prefix}\n{statements}\nret $VT_F;\n::EFcc'

def ns_case(group,name,goal,start,formulas,want,limit=100,tol='1e-12',prefix='',fn=None,extra='',eps=2e-11):
    fn=fn or ns_function(formulas,prefix)
    call=f'Fcc_NEWTONSYSTEM("Fcc_SYSTEM",$VT_X0,{tol},{limit})'
    body=vd('X0',start)+'\n'
    if isinstance(want,str):
        runtime('NS'+str(group),name,body+expr(call),want,lib=NS,extra=fn+'\n'+extra)
    else:
        body+='Vector $VT_R='+call+';\n'+expr('$VT_R')+expr('Fcc_SYSTEM($VT_R)')
        case('NS'+str(group),name,body,lib=NS,extra=fn+'\n'+extra)
        cases[-1]['system']=(want,float(tol),eps)
    cases[-1].update(goal=goal,inputs=f'X0={start}, Tol={tol}, MaxIter={limit}')

def check_system(data,out):
    want,tol,eps=data
    y,residual=map(json.loads,out.splitlines())
    assert len(y)==len(residual)==len(want)
    assert all(math.isfinite(r) and abs(r)<=tol for r in residual),residual
    assert all(math.isclose(v,w,abs_tol=eps,rel_tol=eps) for v,w in zip(y,want)),(y,want)

ns_args=['"Fcc_SYSTEM"','$VT_X0','1e-12','100']
ns_id='Vector Fcc_SYSTEM(Vector $VT_X) :: ret $VT_X; ::EFcc'
for name,index,value,fn,msg in [
    ('import',0,ns_args[0],ns_id,'importe CALL_LIB AKSOLVER'),
    ('missing',0,'"Fcc_UNKNOWN"',ns_id,'Vector(Vector)'),
    ('variable',0,'$VR_NAME',ns_id,'Vector(Vector)'),
    ('return',0,ns_args[0],'Double Fcc_SYSTEM(Vector $VT_X) :: ret 0; ::EFcc','Vector(Vector)'),
    ('arity',0,ns_args[0],'Vector Fcc_SYSTEM() :: Vector $VT_X[1]; ret $VT_X; ::EFcc','Vector(Vector)'),
    ('parameter',0,ns_args[0],'Vector Fcc_SYSTEM(Double $VR_X) :: Vector $VT_X[1]; ret $VT_X; ::EFcc','Vector(Vector)'),
    ('start',1,'1',ns_id,'tipos incompativeis'),
    ('tol_type',2,'$VT_X0',ns_id,'tipos incompativeis'),
    ('limit_type',3,'1.5',ns_id,'Int para MaxIter'),
]:
    ns_params=ns_args.copy();ns_params[index]=value
    body='Str $VR_NAME="Fcc_SYSTEM"; Vector $VT_X0[1]={1}; '+expr('Fcc_NEWTONSYSTEM('+','.join(ns_params)+')')
    case('NS186',name,body,lib='' if name=='import' else NS,extra=fn,compile_error=True,err=msg)
    cases[-1].update(goal='Validar importação, literal e tipos estáticos de '+name,inputs=body)

ns_case(187,'alias','Aceitar retorno da própria entrada intacta',[1],[],[0],fn=ns_id)
ns_case(187,'shape','Recusar dimensão de retorno incorreta',[1],[nx,nx],'dimensao incorreta')
ns_case(187,'null','Recusar callback sem retorno',[1],[],'retorno Vector invalido',fn='Vector Fcc_SYSTEM(Vector $VT_X) :: ::EFcc')
with decimal.localcontext() as ctx:
    ctx.prec=80
    root2=float(decimal.Decimal(2).sqrt())
    log2=float(decimal.Decimal(2).ln())
ns_case(188,'sqrt2','Comparar com raiz de dois em Decimal de 80 dígitos',[1],[nx+'*'+nx+'-2'],[root2])
ns_case(189,'positive','Resolver círculo e reta na raiz positiva',[3,2],circle,[4,3])
ns_case(189,'negative','Resolver círculo e reta na raiz negativa',[-2,-3],circle,[-3,-4])
ns_case(189,'exact','Aceitar ponto inicial exato',[4,3],circle,[4,3],1)
for n in (3,4):
    formulas=[f'$VT_X[{i}]*$VT_X[{i}]+$VT_X[{(i+1)%n}]-{(i+1)**2+(i+1)%n+1}' for i in range(n)]
    ns_case(190,f'poly{n}','Resolver sistema polinomial acoplado',[i+1.25 for i in range(n)],formulas,list(range(1,n+1)))
ns_case(191,'pivot','Exigir troca de linhas na Jacobiana',[0,0],[ny+'-3',nx+'+'+ny+'-7'],[4,3])
ns_case(191,'last','Aceitar atualização exata em MaxIter=1',[1],[nx],[0],1)
ns_case(192,'exp','Comparar exponencial com ln(2) de alta precisão',[0],[f'Fcc_EXP({nx})-2'],[log2])
ns_case(192,'log','Resolver logaritmo natural',[1.25],[f'Fcc_LN({nx})'],[1])
ns_case(192,'sin','Resolver seno perto de pi',[3],[f'Fcc_SIN({nx})'],[math.pi])
ns_case(193,'multiple','Aceitar raiz dupla com derivada zero',[0],[nx+'*'+nx],[0],1)
ns_case(193,'double_decay','Convergir para raiz de multiplicidade dois',[3],[f'({nx}-1)*({nx}-1)'],[1])
ns_case(193,'singular_root','Aceitar solução inicial de sistema dependente',[1,1],[nx+'-'+ny,'2*('+nx+'-'+ny+')'],[1,1],1)
ns_case(195,'asymmetric','Usar distâncias reais em torno de potência de dois',[1],[nx+'*'+nx+'-4'],[2])
ns_case(195,'largest','Recusar perturbação além de DBL_MAX',[1.7976931348623157e308],[nx],'perturbacao')
ns_case(195,'cancellation','Diagnosticar amostras indistinguíveis por cancelamento',[0],['1e100+'+nx],'sem resolucao')
ns_case(196,'extreme','Não aceitar erro unitário por influência de X0 extremo',[1e100,0],[nx,ny+'-1'],[0,1])
ns_case(196,'local_residual','Não ocultar resíduo de uma linha com componente inicial extrema',
        [1e100,3,2],[nx,'$VT_X[1]*$VT_X[1]+$VT_X[2]*$VT_X[2]-25','$VT_X[1]-$VT_X[2]-1'],'MaxIter',1)
ns_case(196,'scales','Preservar exigência absoluta em cada equação',[2,2],[f'1e8*({nx}-1)',f'1e-6*({ny}-1)'],[1,1])
ns_case(197,'tiny','Preservar raiz de escala diminuta',[0],[nx+'-1e-20'],[1e-20],tol='1e-25',eps=1e-25)
ns_case(197,'near_start','Aceitar X0 já dentro da tolerância',[1e-14],[nx],[1e-14],1,eps=0)
ns_case(198,'singular','Detectar posto deficiente e incompatibilidade',[0,0],[nx+'+'+ny+'-1',nx+'+'+ny+'-2'],'Jacobiana singular')
ns_case(198,'dependent','Recusar Jacobiana de posto incompleto fora da raiz',[0,0],[nx+'+'+ny+'-1',nx+'+'+ny+'-1'],'Jacobiana singular')
ns_case(198,'unsafe','Rejeitar pivô inseguro em derivadas quase dependentes',[0,0],
        [nx+'+'+ny,nx+'+1.000000000000001*'+ny+'+1e-25'],'Jacobiana singular',tol='1e-30')
ns_case(198,'origin','Recusar Jacobiana do círculo na origem',[0,0],circle,'Jacobiana singular')
ns_case(199,'no_real','Recusar mínimo positivo de quadrática sem raiz real',[0],[nx+'*'+nx+'+1'],'singular')
ns_case(199,'stalled','Rejeitar atualização perdida no arredondamento',[1e16],['('+nx+'-1e16)+0.1'],'estagnacao')
ns_case(199,'cycle','Detectar ciclo de Newton próximo de 0 e 1',[0],[f'{nx}*{nx}*{nx}-2*{nx}+2'],'oscilacao')
ns_case(199,'diverge','Limitar divergência de raiz quarta',[2],[f'Fcc_ABS({nx})^0.25'],'MaxIter',5)
ns_case(200,'insufficient','Recusar primeira aproximação [4.2,3.2]',[3,2],circle,'MaxIter',1)
ns_case(200,'small_step','Não aceitar passo pequeno com resíduo alto',[1e16],['('+nx+'-1e16)+2.5'],'MaxIter',1)
for label,t,limit,msg in [('zero_tol','0',1,'tolerancia'),('negative_tol','-1',1,'tolerancia'),
                          ('nan_tol','0.0/0.0',1,'tolerancia'),('inf_tol','1.0/0.0',1,'tolerancia'),
                          ('zero_limit','1e-12',0,'MaxIter'),('negative_limit','1e-12',-1,'MaxIter')]:
    ns_case(200,label,'Recusar controle inválido '+label,[1],[nx],msg,limit,t)
ns_case(201,'log_boundary','Propagar domínio inválido na perturbação negativa',[1e-9],[f'Fcc_LN({nx})'],'nao finita')
cases[-1]['context']='Jacobiana coluna 0, perturbacao -'
ns_case(201,'upper_boundary','Diagnosticar domínio inválido na segunda coluna positiva',[1,1e-9],
        [nx,f'Fcc_LN(2e-9-{ny})'],'nao finita')
cases[-1]['context']='Jacobiana coluna 1, perturbacao +'
ns_case(201,'kink','Recusar derivada centrada nula na quina',[0],[f'Fcc_ABS({nx})-1'],'singular')
for name,bad in [('nan','0.0/0.0'),('inf','1.0/0.0')]:
    ns_case(202,'input_'+name,'Recusar X0 não finito',[bad],[nx],'X0 nao finito')
    ns_case(202,'output_'+name,'Recusar componente não finita',[0],[bad],'nao finita')
ns_case(202,'range','Detectar overflow do callback',[1e200],[nx+'*'+nx],'nao finita')
ns_case(202,'lost','Não aceitar zero produzido por underflow',[-1000],[f'Fcc_EXP({nx})'],'underflow')
ns_case(202,'overflow_step','Recusar correção maior que Double',[0,0],[f'1e-305*{nx}+{ny}',ny+'-1e5'],'overflow')
ns_case(202,'underflow_step','Recusar correção arredondada para zero',[0],[f'1e200*{nx}-1e-200'],'underflow',tol='1e-210')
for n in [10,30,60,90]:
    fn=f"""Vector Fcc_SYSTEM(Vector $VT_X) ::
Vector $VT_F[{n}]; Int $VR_I;
FOR $VR_I=0; $VR_I<{n}; $VR_I++ ::
 $VT_F[$VR_I]=$VT_X[$VR_I]*$VT_X[$VR_I]-4;
::EFOR
ret $VT_F;
::EFcc"""
    ns_case(203,f'order{n}',f'Conferir todos os {n} resíduos e componentes',[3]*n,[],[2]*n,fn=fn)
ns_case(203,'oversize','Recusar ordem maior que 90',[0]*91,[],'dimensao de X0',fn=ns_id)
ns_case(204,'mutation','Detectar escrita na cópia de entrada',[1],[nx],'alterou a entrada',prefix=nx+'=0;')
ns_case(204,'alias_write','Detectar mutação indireta por alias',[1],[nx],'alterou a entrada',
        prefix='Vector $VT_ALIAS=$VT_X; $VT_ALIAS[0]=0;')
ns_case(204,'alloc','Permitir alocações temporárias e coleta na chamada',[3],[nx+'-2'],[2],prefix='Matrix $VT_A[2][2]={{1,2},{3,4}}; Vector $VT_Z[3]={0,0,0};')
inner='Vector Fcc_INNER(Vector $VT_Y) :: ret $VT_Y; ::EFcc'
ns_case(205,'nested','Proteger entrada durante resolução interna',[3],[nx+'+$VT_T[0]-2'],[2],
        prefix='Vector $VT_T=Fcc_NEWTONSYSTEM("Fcc_INNER",$VT_X,1e-12,5);',extra=inner)
ns_case(205,'scalar_nested','Usar Newton escalar dentro de callback vetorial',[1],[nx+'-$VR_ROOT'],[2],
        prefix='Double $VR_ROOT=Fcc_NEWTON("Fcc_LINEAR",1.0,1e-12,100);',
        extra='Double Fcc_LINEAR(Double $VR_X) :: ret $VR_X-2; ::EFcc')
ns_case(205,'depth','Interromper recursão antes de esgotar a pilha',[3],[],'profundidade',fn='Vector Fcc_SYSTEM(Vector $VT_X) :: ret Fcc_NEWTONSYSTEM("Fcc_SYSTEM",$VT_X,1e-12,2); ::EFcc')
ns_case(205,'budget','Compartilhar limite de amostras com AKFLUX',[1],[nx],'limite de avaliacoes',
        prefix='Double $VR_D=Fcc_SIMPSON("Fcc_SCALAR",0,1,1000000);',
        extra='Double Fcc_SCALAR(Double $VR_X) :: ret $VR_X; ::EFcc')
case('NS209','linear_compare',md('A',[[0,1],[1,1]])+vd('B',[3,7])+vd('X0',[0,0])+
     expr('Fcc_NEWTONSYSTEM("Fcc_SYSTEM",$VT_X0,1e-12,10)')+expr('Fcc_SOLVE($VT_A,$VT_B)')+
     expr('Fcc_LUSOLVE(Fcc_LU($VT_A),$VT_B)'),lib=NS,extra=ns_function([ny+'-3',nx+'+'+ny+'-7']),expected='[4, 3]\n'*3)
cases[-1].update(goal='Comparar Newton, Gauss e LU com pivotamento',inputs='A=[[0,1],[1,1]], B=[3,7], X0=[0,0], Tol=1e-12, MaxIter=10')
case('NS207','reuse',vd('X0',[3,2])+'''Vector $VT_R; Vector $VT_Y; Int $VR_I;
FOR $VR_I=0; $VR_I<1000; $VR_I++ ::
 $VT_R=Fcc_NEWTONSYSTEM("Fcc_SYSTEM",$VT_X0,1e-12,100);
::EFOR
$VT_Y=Fcc_NEWTONSYSTEM("Fcc_SYSTEM",$VT_R,1e-12,1);
$VT_Y[0]=0;
'''+expr('$VT_R')+expr('$VT_X0'),lib=NS,extra=ns_function(circle),expected='[4, 3]\n[3, 2]\n')
cases[-1].update(goal='Preservar X0 e a independência do resultado após mil resoluções',inputs='X0=[3,2], Tol=1e-12, MaxIter=100 (1000 chamadas) e 1 (cópia da raiz)')


# BUG-AKSOLVER-002: store the product before nesting. The oracle uses
# exp(-800) in Decimal, never a binary64 zero as a mathematical reference.
with decimal.localcontext() as ctx:
    ctx.prec=80
    bug2_reference=decimal.Decimal('1e300')*decimal.Decimal(-800).exp()
    assert bug2_reference>decimal.Decimal('1e-100')

def bug2_case(outer,method,phase,call):
    vector=outer=='vector'
    arg='$VT_X[0]' if vector else '$VR_X'
    bad=f'$VR_Y=1e300*Fcc_EXP({arg});'
    # During: a discarded underflow inside a valid nonzero inner sample.
    # Use a nonzero root and a nonzero function at the first sample.
    noise='Double $VR_NOISE=Fcc_EXP(-800.0);' if phase=='during' else ''
    if phase=='during' and method in ('newton','vector','secant','bisection'):
        noise='IF $VR_T==1 :: Double $VR_NOISE=Fcc_EXP(-800.0); ::EIF'
    if method=='vector':
        inner=('Vector Fcc_IN(Vector $VT_T) :: Double $VR_T=$VT_T[0]; '+noise+
               ' Vector $VT_R[1]; $VT_R[0]=$VR_T-2; ret $VT_R; ::EFcc')
    else:
        inner='Double Fcc_IN(Double $VR_T) :: '+noise+' ret $VR_T-2; ::EFcc'
    if phase=='inner_zero':
        inner=inner.replace('$VR_T-2','1e300*Fcc_EXP(-800.0)')
    statements=['Double $VR_Y=0.0;']
    if phase=='before': statements.append(bad)
    if call: statements.append(call)
    if phase=='after': statements.append(bad)
    body='\n'.join(statements)
    if vector:
        fn='Vector Fcc_OUT(Vector $VT_X) ::\n'+body+'\nVector $VT_F[1]; $VT_F[0]=$VR_Y; ret $VT_F; ::EFcc'
        main=vd('X0',[-800])+expr('Fcc_NEWTONSYSTEM("Fcc_OUT",$VT_X0,1e-100,10)')
    else:
        fn='Double Fcc_OUT(Double $VR_X) ::\n'+body+'\nret $VR_Y; ::EFcc'
        main=expr('Fcc_NEWTON("Fcc_OUT",-800,1e-100,10)')
    name=f'{outer}_{method}_{phase}'
    group={'before':'UF210','after':'UF211','during':'UF212','inner_zero':'UF213'}[phase]
    if phase=='during':
        case(group,name,main,lib=NS,extra=fn+'\n'+inner,expected='[-800]\n' if vector else '-800\n')
    else:
        vector_error=(method=='vector') if phase=='inner_zero' else vector
        msg='underflow no callback' if vector_error else 'underflow na amostra'
        runtime(group,name,main,msg,lib=NS,extra=fn+'\n'+inner)
        cases[-1]['silent_guard']=True
    cases[-1].update(inputs=f'Newton externo {outer}, X0=-800, Tol=1e-100, MaxIter=10. Chamada interna: {call or "nenhuma"}',
        goal={'before':'Preservar underflow externo antes do retorno ou chamada interna',
              'after':'Detectar underflow externo após o retorno da chamada interna',
              'during':'Aceitar zero externo exato apesar de underflow interno descartado',
              'inner_zero':'Propagar a falha de um zero interno produzido por underflow'}[phase])

for outer_kind in ('vector','scalar'):
    bug2_case(outer_kind,'control','before','')
    for method_name,statement in [
        ('vector','Vector $VT_Z[1]={1}; Vector $VT_W=Fcc_NEWTONSYSTEM("Fcc_IN",$VT_Z,1e-12,10);'),
        ('newton','Double $VR_Z=Fcc_NEWTON("Fcc_IN",1.0,1e-12,10);'),
        ('bisection','Double $VR_Z=Fcc_BISECTION("Fcc_IN",1.0,3.0,1e-12,10);'),
        ('secant','Double $VR_Z=Fcc_SECANT("Fcc_IN",1.0,3.0,1e-12,10);'),
        ('deriv','Double $VR_Z=Fcc_DERIV("Fcc_IN",1.0,0.25);'),
        ('simpson','Double $VR_Z=Fcc_SIMPSON("Fcc_IN",0.0,1.0,4);'),
        ('trapezoid','Double $VR_Z=Fcc_TRAPEZOID("Fcc_IN",0.0,1.0,4);'),
    ]:
        for timing in ('before','after','during'):
            bug2_case(outer_kind,method_name,timing,statement)
        if method_name in ('vector','newton','bisection','secant'):
            bug2_case(outer_kind,method_name,'inner_zero',statement)


# BUG-AKSOLVER-003. Independent analytical and discrete references.
with decimal.localcontext() as ctx:
    ctx.prec = 80
    D = decimal.Decimal
    g = [bug2_reference * (D(i)/4).exp() for i in range(5)]
    discrete = [(g[1]-g[0]*D('-0.25').exp())*2,
                sum(x*w for x,w in zip(g,[1,4,2,4,1]))/12,
                sum(x*w for x,w in zip(g,[1,2,2,2,1]))/8]
    assert min(discrete + [g[0], g[-1]-g[0]]) > D('1e-100')

uf_inner='ret 1e300*Fcc_EXP($VR_T-800.0);'
uf_deriv='Fcc_DERIV("Fcc_IN",0.0,0.25)'

def uf_case(group,name,body,fail,inner=uf_inner,helper='',vector=False,goal=''):
    outer=('Vector Fcc_OUT(Vector $VT_X)' if vector else 'Double Fcc_OUT(Double $VR_X)')
    main=(vd('X',[-800])+expr('Fcc_NEWTONSYSTEM("Fcc_OUT",$VT_X,1e-100,10)') if vector
          else expr('Fcc_NEWTON("Fcc_OUT",-800.0,1e-100,10)'))
    extra=f'{outer} :: {body} ::EFcc\nDouble Fcc_IN(Double $VR_T) :: {inner} ::EFcc\n{helper}'
    case(group,name,main,lib=NS+' CALL_LIB AKTRIX;',extra=extra,
         rc=2 if fail else 0,err='underflow' if fail else None,
         expected='' if fail else ('[-800]\n' if vector else '-800\n'))
    cases[-1].update(goal=goal,inputs='X0=-800 (vetorial [-800]), Tol=1e-100, MaxIter=10. '+body)

for outer in ['scalar','vector']:
    for method,flux_args in [('DERIV','0.0,0.25'),('SIMPSON','0.0,1.0,4'),('TRAPEZOID','0.0,1.0,4')]:
        for mode,inner,goal in [
            ('used',uf_inner,'Rejeitar a constante positiva arredondada a zero'),
            ('discard',uf_inner,'Aceitar zero explícito após descartar o resultado suspeito'),
            ('zero','ret 0.0;','Aceitar resultado da função identicamente nula'),
            ('noise','Double $VR_D=Fcc_EXP(-800.0); ret $VR_T-2;','Isolar underflow descartado na amostra não nula')]:
            call=f'Fcc_{method}("Fcc_IN",{flux_args})'
            discard=mode in ('discard','noise')
            prefix='Double $VR_D='+call+';' if discard else ''
            value='0.0' if discard else call
            body=prefix+(f'Vector $VT_R[1]; $VT_R[0]={value}; ret $VT_R;' if outer=='vector' else f'ret {value};')
            uf_case('UF216' if outer=='scalar' else 'UF217',f'{outer}_{method}_{mode}',
                    body,mode=='used',inner,vector=outer=='vector',goal=goal)


uf_init='Double $VR_Y='+uf_deriv+';'
for name,body,invalid in [
    ('overwrite','$VR_Y=0.0; ret $VR_Y;',False),
    ('copy','Double $VR_A=$VR_Y; $VR_Y=0.0; ret $VR_A;',True),
    ('nonzero','ret $VR_Y+1e-120;',True),
    ('left','ret 1e-120+$VR_Y;',True),
    ('conversion','Float $VR_F=$VR_Y; Int $VR_I=$VR_F; ret $VR_I;',True),
    ('native','ret Fcc_ABS($VR_Y);',True),
    ('predicate','IF $VR_Y==0 :: ret 0.0; ::EIF ret 1.0;',True),
    ('short','IF 1 || $VR_Y :: ret 0.0; ::EIF ret 1.0;',False),
    ('array_read','Double $VR_A[2]; Int $VR_I=$VR_Y; ret $VR_A[$VR_I];',True),
    ('array_write','Double $VR_A[2]; Int $VR_I=$VR_Y; $VR_A[$VR_I]=0; ret 0;',True),
    ('array_data','Double $VR_A[2]={1,$VR_Y}; ret $VR_A[1];',True),
    ('index_read','Vector $VT_A[2]; Int $VR_I=$VR_Y; ret $VT_A[$VR_I];',True),
    ('index_write','Matrix $VT_A[2][2]; Int $VR_I=$VR_Y; $VT_A[0][$VR_I]=0; ret 0;',True),
    ('alias','Vector $VT_A[2]; Vector $VT_B=$VT_A; $VT_B[1]=$VR_Y; ret $VT_A[1];',True),
    ('neighbor','Vector $VT_A[2]={0,$VR_Y}; ret $VT_A[0];',False),
    ('clean_cell','Vector $VT_A[2]={0,$VR_Y}; $VT_A[1]=0; ret $VT_A[1];',False),
    ('transpose','Matrix $VT_A[2][2]={{0,$VR_Y},{0,0}}; Matrix $VT_B=Fcc_TRANSPOSE($VT_A); ret $VT_B[1][0];',True),
    ('trace','Matrix $VT_A[2][2]={{0,$VR_Y},{0,0}}; ret Fcc_TRACE($VT_A);',False),
    ('product','Matrix $VT_A[2][2]={{0,$VR_Y},{0,0}}; Matrix $VT_B=Fcc_MATMUL($VT_A,$VT_A); ret $VT_B[0][0];',True),
    ('nested','ret Fcc_PASS(0.0,Fcc_PASS(1.0,$VR_Y));',True),
    ('ignored','ret Fcc_PASS($VR_Y,0.0);',False),
    ('recursive','ret Fcc_REC(3,$VR_Y);',True)]:
    helper='Double Fcc_PASS(Double $VR_A,Double $VR_B) :: ret $VR_B; ::EFcc' if name in ('nested','ignored') else ''
    if name=='recursive':
        helper='Double Fcc_REC(Int $VR_N,Double $VR_Z) :: IF $VR_N==0 :: ret $VR_Z; ::EIF ret Fcc_REC($VR_N-1,$VR_Z); ::EFcc'
    uf_case('UF218',name,uf_init+body,invalid,helper=helper,
            goal=('Rejeitar dependência de underflow' if invalid else 'Preservar independência do resultado')+' — '+name)

uf_case('UF219','local_zero','ret '+uf_deriv+';',True,
        inner='Double $VR_D=Fcc_EXP(-800.0); ret 0.0;',
        goal='Documentar a rejeição conservadora de zero com underflow na mesma amostra')
uf_case('UF219','local_nonzero','ret '+uf_deriv+';',False,
        inner='Double $VR_D=Fcc_EXP(-800.0); ret 1.0;',
        goal='Aceitar derivada nula de constante não nula após descarte interno')
uf_case('UF219','nested_flux','ret '+uf_deriv+';',True,
        inner='ret Fcc_SIMPSON("Fcc_BAD",0.0,1.0,4);',
        helper='Double Fcc_BAD(Double $VR_T) :: '+uf_inner+' ::EFcc',
        goal='Propagar marca entre quadratura e derivada')


uf_case('UF219','loop_reset',
        'Int $VR_I=0; WHILE $VR_I<2 :: Double $VR_A[2]; IF $VR_I==0 :: $VR_A[1]='+uf_deriv+
        '; ELSE :: ret $VR_A[1]; ::EIF $VR_I++; ::EWHILE ret 1;',False,
        goal='Zerar metadados de array local a cada declaração no laço')
for point in ['0.0','0.5','1.0']:
    uf_case('UF219','grid_'+point.replace('.','_'),'ret Fcc_SIMPSON("Fcc_IN",0.0,1.0,4);',True,
            inner='IF $VR_T=='+point+' :: '+uf_inner+' ::EIF ret 0.0;',
            goal='Preservar uma única amostra comprometida em t='+point)
for suffix,body,invalid in [
    ('scalar','ret Fcc_SHARED();',True),
    ('discard','Double $VR_Z=Fcc_SHARED(); ret 0.0;',False)]:
    case('UF220','bridge_'+suffix,'Double $VR_RAW=Fcc_SHARED(); '+expr('Fcc_NEWTON("Fcc_OUT",-800.0,1e-100,10)')+
         ' Psh >> Fcc_SHARED() \\L;',lib=NS,extra='Double Fcc_SHARED() :: ret '+uf_deriv+
         '; ::EFcc Double Fcc_OUT(Double $VR_X) :: '+body+' ::EFcc Double Fcc_IN(Double $VR_T) :: '+uf_inner+' ::EFcc',
         rc=2 if invalid else 0,expected='' if invalid else '-800\n0\n',err='underflow' if invalid else None)
    cases[-1].update(goal='Separar a entrada comum da entrada instrumentada de Fcc_SHARED',
                     inputs='X0=-800, Tol=1e-100, MaxIter=10. '+body)
for suffix,body,invalid in [
    ('pow','ret Fcc_POW(1.0+$VR_Y,2.0)-1;',True),
    ('vector_native','Vector $VT_A[2]={0,$VR_Y}; ret Fcc_NORM($VT_A);',True),
    ('add','Matrix $VT_A[1][1]={{$VR_Y}}; Matrix $VT_B=Fcc_MATADD($VT_A,$VT_A); ret $VT_B[0][0];',True),
    ('dim','Vector $VT_A[2]={0,$VR_Y}; ret Fcc_LEN($VT_A)-2;',False),
    ('lu','Matrix $VT_A[1][1]={{1+$VR_Y}}; Matrix $VT_L=Fcc_LU($VT_A); ret Fcc_LUDET($VT_L)-1;',True),
    ('newton_arg','ret Fcc_NEWTON("Fcc_IN",$VR_Y,1e-12,10);',True),
    ('inc','Int $VR_I=$VR_Y; $VR_I++; ret $VR_I-1;',True),
    ('matrix_tmp','Vector $VT_A[1]={$VR_Y}; Vector $VT_B=Fcc_VEC($VT_A); ret $VT_B[0];',True)]:
    uf_case('UF220',suffix,uf_init+body,invalid,
            helper='Vector Fcc_VEC(Vector $VT_V) :: ret $VT_V; ::EFcc' if suffix=='matrix_tmp' else '',
            goal='Verificar dependências na fronteira de função — '+suffix)


# Exercise both sides of binary native operations and maps cleared in place.
for suffix,body,invalid in [
    ('cross','Vector $VT_A[3]={0,$VR_Y,0}; Vector $VT_B[3]={0,0,$VR_Y}; Vector $VT_C=Fcc_CROSS($VT_A,$VT_B); ret $VT_C[0];',True),
    ('cross_clean','Vector $VT_A[3]={0,$VR_Y,0}; Vector $VT_B[3]; Vector $VT_C=Fcc_CROSS($VT_A,$VT_B); ret $VT_C[1];',False),
    ('dot_rhs','Vector $VT_A[2]; Vector $VT_B[2]={0,$VR_Y}; ret Fcc_DOT($VT_A,$VT_B);',True),
    ('dot_reset','Vector $VT_A[2]={0,$VR_Y}; $VT_A[1]=0; Vector $VT_B[2]; ret Fcc_DOT($VT_A,$VT_B);',False),
    ('trace_dirty','Matrix $VT_A[1][1]={{$VR_Y}}; ret Fcc_TRACE($VT_A);',True),
    ('sub_rhs','Matrix $VT_A[1][2]; Matrix $VT_B[1][2]={{0,$VR_Y}}; Matrix $VT_C=Fcc_MATSUB($VT_A,$VT_B); ret $VT_C[0][1];',True),
    ('lu_clean','Matrix $VT_A[1][1]={{1}}; Matrix $VT_L=Fcc_LU($VT_A); Vector $VT_B[1]; Vector $VT_C=Fcc_LUSOLVE($VT_L,$VT_B); ret $VT_C[0];',False),
    ('solve_rhs','Matrix $VT_A[1][1]={{1}}; Vector $VT_B[1]={$VR_Y}; Vector $VT_C=Fcc_SOLVE($VT_A,$VT_B); ret $VT_C[0];',True),
    ('matrix_owner','Matrix $VT_A[1][1]; Matrix $VT_B[1][1]={{1}}; Matrix $VT_L=Fcc_LU($VT_B); Str $VR_S="a"+"b"; $VT_A[0][0]=$VR_Y; ret $VT_A[0][0];',True),
    ('stat_dirty','Vector $VT_A[1]={$VR_Y}; ret Fcc_SUM($VT_A);',True),
    ('stat_clean','Vector $VT_A[1]; ret Fcc_SUM($VT_A);',False),
    ('stat_reset','Vector $VT_A[1]={$VR_Y}; $VT_A[0]=0; ret Fcc_SUM($VT_A);',False),
    ('complex','Complex $VR_C=Fcc_COMPLEX(0.0,$VR_Y); ret Fcc_IMAG($VR_C);',True)]:
    uf_case('UF222',suffix,uf_init+body,invalid,goal='Validar os operandos e as marcas de '+suffix)
    cases[-1]['source']='CALL_LIB AKSTAT; CALL_LIB AKCOMPLEX;\n'+cases[-1]['source']


# BUG-AKSOLVER-003: the loss occurs before the nonzero callback return.
# The earlier 80-digit discrete references exclude zero even after removing
# the constant on [0,1]. All sampled exponentials round to zero in binary64.
for origin_mode in ('direct','compensated','discard','constant'):
    for origin_vec in (False,True):
        for op,invocation in [('deriv',uf_deriv),('simpson','Fcc_SIMPSON("Fcc_IN",0.0,1.0,4)'),
                              ('trapezoid','Fcc_TRAPEZOID("Fcc_IN",0.0,1.0,4)')]:
            if op=='deriv' and origin_mode=='compensated':
                continue
            if op!='deriv' and origin_mode!='direct':
                invocation+=' - 1e-120'
            inner='ret 1e300 * Fcc_EXP($VR_T - 800.0) + 1e-120;'
            if origin_mode=='discard':
                inner='Double $VR_LOST=1e300*Fcc_EXP($VR_T-800.0); ret 1e-120;'
            if origin_mode=='constant':
                inner='ret 1e-120;'
            body=(f'Vector $VT_R[1]; $VT_R[0]={invocation}; ret $VT_R;' if origin_vec
                  else f'ret {invocation};')
            invalid=origin_mode in ('direct','compensated')
            uf_case('UF224' if origin_vec else 'UF223',origin_mode+'_'+op,body,invalid,
                    inner=inner,vector=origin_vec,
                    goal=('Rejeitar perda anterior ao deslocamento não nulo' if invalid
                          else 'Preservar a constante independente da perda')+' — '+invocation)

for label,inner,invalid in [
    ('product','ret (1e-200*1e-200)*1e300 + 1.0;',True),
    ('division','ret (1e-250/1e200)*1e300 + 1.0;',True),
    ('power','ret (1e-200 ^ 2.0)+1.0;',True),
    ('pow_function','ret Fcc_POW(1e-200,2.0)+1.0;',True),
    ('float_cast','Float $VR_F=1e-60; ret $VR_F+1.0;',True),
    ('float_product','Float $VR_F=1e-30; ret $VR_F*$VR_F+1.0;',True),
    ('inexact_subnormal','ret (1e-300/3e10)+1.0;',True),
    ('exact_subnormal','ret (2.2250738585072014e-308/2.0)+1.0;',False),
    ('exact_zero','ret (0.0*1e-300)+1.0;',False),
    ('overwrite_origin','Double $VR_Z=Fcc_EXP(-800.0); $VR_Z=1.0; ret $VR_Z;',False),
    ('two_losses','Double $VR_Z=Fcc_EXP(-800.0); ret Fcc_EXP(-900.0)+1.0;',True),
    ('prior_clean','Double $VR_Z=Fcc_EXP(-800.0); ret Fcc_EXP(0.0)+1.0;',False),
    ('prior_then_product','Double $VR_Z=Fcc_EXP(-800.0); ret 1e-200*1e-200+1.0;',True),
    ('cell','Vector $VT_A[1]={Fcc_EXP(-800.0)}; ret $VT_A[0]+1.0;',True),
    ('independent_cell','Vector $VT_A[2]={Fcc_EXP(-800.0),1.0}; ret $VT_A[1];',False),
    ('native_dot','Vector $VT_A[1]={1e-200}; ret Fcc_DOT($VT_A,$VT_A)+1.0;',True),
    ('native_matrix','Matrix $VT_A[1][1]={{1e-200}}; Matrix $VT_B=Fcc_MATMUL($VT_A,$VT_A); ret $VT_B[0][0]+1.0;',True),
    ('native_complex','Complex $VR_C=Fcc_COMPLEX(1e-200,0.0); ret Fcc_REAL(Fcc_CMUL($VR_C,$VR_C))+1.0;',True),
    ('native_stat','Vector $VT_A[2]={0,1e-200}; ret Fcc_VARIANCE($VT_A)+1.0;',True),
    ('branch_origin','IF Fcc_EXP(-800.0)==0 :: ret 1.0; ::EIF ret 2.0;',True)]:
    uf_case('UF225',label,'ret '+uf_deriv+';',invalid,inner=inner,
            goal=('Sinalizar dependência de underflow em ' if invalid else 'Aceitar resultado independente ou exato em ')+label)
    cases[-1]['source']='CALL_LIB AKCOMPLEX; CALL_LIB AKSTAT;\n'+cases[-1]['source']

for origin_vec in (False,True):
    name='vector' if origin_vec else 'scalar'
    value='1e300*Fcc_EXP(-800.0)+1e-120'
    origin_body=(f'Vector $VT_R[1]={{{value}}}; ret $VT_R;' if origin_vec else 'ret '+value+';')
    uf_case('UF226','solver_only_'+name,origin_body,True,vector=origin_vec,
            goal='Detectar perda direta em callback sem importar AKFLUX')
    cases[-1]['source']=cases[-1]['source'].replace('CALL_LIB AKFLUX;','')
    uf_case('UF226','nested_'+name,
            'Vector $VT_R[1]={'+uf_deriv+'}; ret $VT_R;' if origin_vec else 'ret '+uf_deriv+';',True,
            inner='ret Fcc_HELP(Fcc_EXP(-800.0));',
            helper='Double Fcc_HELP(Double $VR_Z) :: ret 1e300*$VR_Z+1e-120; ::EFcc',
            vector=origin_vec,goal='Preservar marca de origem entre parâmetros, retornos e AKFLUX')


# Retained, inexact subnormals must never reach a successful return,
# even when the candidate is finite or the second endpoint is an exact root.
for key,call,formula in [
    ('newton','Fcc_NEWTON("Fcc_F",0.0,1e-12,10)','$VR_X+1e-300/3e10'),
    ('secant','Fcc_SECANT("Fcc_F",0.0,1.0,1e-12,10)','$VR_X+1e-300/3e10'),
    ('second_root','Fcc_SECANT("Fcc_F",0.0,1.0,1e-12,10)','(1.0-$VR_X)*(1e-300/3e10)'),
    ('bisection','Fcc_BISECTION("Fcc_F",0.0,1.0,1e-12,10)','$VR_X+1e-300/3e10')]:
    extra='Double Fcc_F(Double $VR_X) :: ret '+formula+'; ::EFcc'
    if key=='second_root':
        extra='Double Fcc_F(Double $VR_X) :: IF $VR_X==1.0 :: ret 0.0; ::EIF ret 1e-300/3e10; ::EFcc'
    case('UF229',key,expr(call),lib='CALL_LIB AKSOLVER;',extra=extra,rc=2,expected='',err='underflow')
    cases[-1].update(goal='Não aceitar raiz com subnormal inexato pendente em '+key,inputs=call)
case('UF229','jacobian_trial',vd('X',[0,0])+expr('Fcc_NEWTONSYSTEM("Fcc_F",$VT_X,1e-100,10)'),
     lib='CALL_LIB AKSOLVER;',extra='Vector Fcc_F(Vector $VT_X) :: Vector $VT_F[2]={1e-305*$VT_X[0]+$VT_X[1],$VT_X[1]-1e-10}; ret $VT_F; ::EFcc',
     rc=2,expected='',err='underflow')
cases[-1].update(goal='Recusar passo finito com perda na Jacobiana antes de atualizar X',
                 inputs='X0=[0,0], Tol=1e-100, MaxIter=10. F=[1e-305*x+y,y-1e-10]')


# The nonzero loss occurs in a single kernel, not in its input cells.
for label,source in [
    ('determinant','Matrix $VT_A[2][2]={{1e-200,0},{0,1e-200}}; ret Fcc_DET($VT_A)+1.0;'),
    ('lu_multiplier','Matrix $VT_A[2][2]={{3000,0},{1e-305,1}}; Matrix $VT_L=Fcc_LU($VT_A); ret $VT_L[1][0]+1.0;'),
    ('lu_determinant','Matrix $VT_A[2][2]={{1e-200,0},{0,1e-110}}; Matrix $VT_L=Fcc_LU($VT_A); ret Fcc_LUDET($VT_L)+1.0;'),
    ('regression','Vector $VT_X[2]={0,1e200}; Vector $VT_Y[2]={0,1e-200}; Vector $VT_R=Fcc_REGRESSION($VT_X,$VT_Y); ret $VT_R[0]+1.0;')]:
    uf_case('UF230',label,'ret '+uf_deriv+';',True,inner=source,
            goal='Recusar perda gerada na operação nativa '+label)
    cases[-1]['source']='CALL_LIB AKSTAT;\n'+cases[-1]['source']
uf_case('UF230','quadrature_cast','ret Fcc_SIMPSON("Fcc_IN",0.0,1e-110,4)+1e-120;',True,
        inner='ret 1e-200;',goal='Detectar integral não nula subnormal arredondada em Double')
for label,call in [('newton_finite','Fcc_NEWTON("Fcc_F",0.0,1e-12,10)'),
                   ('secant_finite','Fcc_SECANT("Fcc_F",0.0,1.0,1e-12,10)')]:
    case('UF230',label,expr(call),lib='CALL_LIB AKSOLVER;',rc=2,err='underflow',expected='',
         extra='Double Fcc_F(Double $VR_X) :: IF $VR_X==0 :: ret 1e-300/3e10; ::EIF ret $VR_X; ::EFcc')
    cases[-1].update(goal='Recusar passo finito com perda somente na primeira avaliação',inputs=call)


import runpy
runpy.run_path(str(ROOT/'qa/interplin.py'))['register'](case, cases, expr)

runpy.run_path(str(ROOT/'qa/lagrange.py'))['register'](case, expr)
runpy.run_path(str(ROOT/'qa/bool.py'))['register'](case)
runpy.run_path(str(ROOT/'qa/byte.py'))['register'](case)

runpy.run_path(str(ROOT/'qa/char-plan.py'))['register'](case, cases)
runpy.run_path(str(ROOT/'qa/void.py'))['register'](case)
runpy.run_path(str(ROOT/'qa/null.py'))['register'](case)
runpy.run_path(str(ROOT/'qa/definition.py'))['register'](case)
runpy.run_path(str(ROOT/'qa/compound.py'))['register'](case)
runpy.run_path(str(ROOT/'qa/literals.py'))['register'](case)
runpy.run_path(str(ROOT/'qa/controlflow.py'))['register'](case)

# CORE-005: essential function-scope contract.
case('escopo','core005_isolamento', 'Int $VR_X=7; '+expr('Fcc_LOCAL(3)')+' '+expr('$VR_X'),extra='Int Fcc_LOCAL(Int $VR_X) :: $VR_X++; ret $VR_X; ::EFcc',expected='4\n7\n')
case('escopo','core005_reinicializacao',expr('Fcc_LOCAL()')+' '+expr('Fcc_LOCAL()'),extra='Int Fcc_LOCAL() :: Int $VR_X; $VR_X++; ret $VR_X; ::EFcc',expected='1\n1\n')
reject('core005_fora_funcao',expr('$VR_X'),'variavel nao declarada',extra='Int Fcc_LOCAL() :: Int $VR_X=1; ret $VR_X; ::EFcc')
reject('core005_parametro_duplicado',expr('Fcc_LOCAL(1)'),'variavel duplicada',extra='Int Fcc_LOCAL(Int $VR_X) :: Int $VR_X; ret $VR_X; ::EFcc')
runpy.run_path(str(ROOT/'qa/constenum.py'))['register'](case)
runpy.run_path(str(ROOT/'qa/conversions.py'))['register'](case)
runpy.run_path(str(ROOT/'qa/structs.py'))['register'](case)
runpy.run_path(str(ROOT/'qa/live.py'))['register'](case)
runpy.run_path(str(ROOT/'qa/classes.py'))['register'](case)
runpy.run_path(str(ROOT/'qa/objects.py'))['register'](case)
runpy.run_path(str(ROOT/'qa/methods.py'))['register'](case)
runpy.run_path(str(ROOT/'qa/inheritance.py'))['register'](case)
runpy.run_path(str(ROOT/'qa/polymorphism.py'))['register'](case)
runpy.run_path(str(ROOT/'qa/encapsulation.py'))['register'](case)
runpy.run_path(str(ROOT/'qa/interfaces.py'))['register'](case)
runpy.run_path(str(ROOT/'qa/object_arrays.py'))['register'](case)
runpy.run_path(str(ROOT/'qa/scientific_fields.py'))['register'](case)
runpy.run_path(str(ROOT/'qa/static_members.py'))['register'](case)
runpy.run_path(str(ROOT/'qa/type_checks.py'))['register'](case)
runpy.run_path(str(ROOT/'qa/method_extensions.py'))['register'](case)
runpy.run_path(str(ROOT/'qa/member_regressions.py'))['register'](case)
runpy.run_path(str(ROOT/'qa/metadata.py'))['register'](case)
runpy.run_path(str(ROOT/'qa/poo_application.py'))['register'](case)
runpy.run_path(str(ROOT/'qa/bound.py'))['register'](case)
runpy.run_path(str(ROOT/'qa/asserts.py'))['register'](case)
runpy.run_path(str(ROOT/'qa/arrays.py'))['register'](case)
runpy.run_path(str(ROOT/'qa/refs.py'))['register'](case)
runpy.run_path(str(ROOT/'qa/fback.py'))['register'](case)
runpy.run_path(str(ROOT/'qa/names.py'))['register'](case)
runpy.run_path(str(ROOT/'qa/imports.py'))['register'](case)
runpy.run_path(str(ROOT/'qa/libraries.py'))['register'](case)
runpy.run_path(str(ROOT/'qa/native.py'))['register'](case)
sys.path.insert(0,str(ROOT/'qa/libraries'))
import servidores
for name in ['textos','matematica','exatos','dados','rede','ciencia','sinais','exemplos']: runpy.run_path(str(ROOT/f'qa/libraries/{name}.py'))['register'](case)
runpy.run_path(str(ROOT/'qa/gerador.py'))['register'](case)
runpy.run_path(str(ROOT/'qa/memoria.py'))['register'](case)
runpy.run_path(str(ROOT/'qa/erros.py'))['register'](case)
runpy.run_path(str(ROOT/'qa/mapas.py'))['register'](case)
runpy.run_path(str(ROOT/'qa/listas.py'))['register'](case)


def shared(path,code,built={}):
    # Compiled library for IMPORT_LIB, built once per C source.
    if code not in built:
        with tempfile.TemporaryDirectory(prefix='akd-so-') as td:
            (pathlib.Path(td)/'lib.c').write_text(code)
            subprocess.run(['cc','-shared','-fPIC','-O2','lib.c','-o','lib.so'],cwd=td,check=True,capture_output=True)
            built[code]=(pathlib.Path(td)/'lib.so').read_bytes()
    path.parent.mkdir(parents=True,exist_ok=True); path.write_bytes(built[code])
def run(c):
    start=time.monotonic(); ok=False; detail=''; phase='compile'
    with tempfile.TemporaryDirectory(prefix='akd-qa-') as td:
        d=pathlib.Path(td); src=d/'case.akdl'; exe=d/'case'; src.write_bytes(bytes.fromhex(c['source_hex']) if 'source_hex' in c else c['source'].encode('utf-8'))
        for name,data in c['files'].items(): (d/name).parent.mkdir(parents=True,exist_ok=True); (d/name).write_bytes(data)
        for name,target in c['links'].items(): (d/name).symlink_to(target)
        for name,code in c['native'].items(): shared(d/name,code)
        try:
            p=subprocess.run([COMPILER,str(src),'-o',str(exe)],cwd=d,capture_output=True,timeout=8)
            stderr=p.stderr.decode(errors='replace')
            if c['compile_error']:
                assert p.returncode==1 and not exe.exists() and 'akdLang: erro:' in stderr, f'expected compiler rejection rc=1 and no binary, got rc={p.returncode}, binary={exe.exists()}, stderr={stderr!r}'
                if c['err']: assert c['err'] in stderr, f'diagnostic {stderr!r} missing {c["err"]!r}'
            else:
                assert p.returncode==0 and exe.is_file(), f'compile rc={p.returncode}: {stderr}'
                for name,code in c['changed'].items(): # None removes the library after compiling
                    if code is None: (d/name).unlink()
                    else: shared(d/name,code)
                phase='runtime'; p=subprocess.run([str(exe),*c.get('argv',[])],cwd=d,env=servidores.environment(c['source']),input=bytes.fromhex(c['stdin_hex']) if 'stdin_hex' in c else c['stdin'].encode(),capture_output=True,timeout=8)
                stderr=p.stderr.decode(errors='replace'); out=p.stdout.decode(errors='replace')
                assert p.returncode==c['rc'], f'rc {p.returncode}, expected {c["rc"]}; stderr={stderr!r}, stdout={out[:200]!r}'
                if c['err']: assert c['err'] in stderr, f'diagnostic {stderr!r} missing {c["err"]!r}'
                elif c['rc']==0: assert not stderr, f'unexpected stderr {stderr!r}'
                if c['expected'] is not None: assert out==c['expected'], f'output {out[:300]!r}, expected {c["expected"][:300]!r}'
                if 'stdout_hex' in c: assert p.stdout.hex()==c['stdout_hex'], f"stdout hex {p.stdout.hex()!r}, expected {c['stdout_hex']!r}"
                if c.get('silent_guard'): assert not out, out
                if 'context' in c: assert c['context'] in stderr,stderr
                if 'interp' in c:
                    want, lo, hi, tol = c['interp']
                    got = float(out)
                    assert lo <= got <= hi and abs(got-want) <= tol, (got, want, tol)
                if 'system' in c: check_system(c['system'],out)
                if 'exact_triangular' in c: verify_triangular(c['exact_triangular'],out)
                if c.get('conditioned'): verify_conditioned(c['jacobi'],out)
                elif 'jacobi' in c: verify_jacobi(c['jacobi'],out)
                if 'zero_bound' in c:
                    for v,w in zip(json.loads(out),c['jacobi'][-1]):
                        assert abs(v)<=c['zero_bound'] if w==0 else v==w, out
                if 'lu' in c: check_lu(c['lu'],out)
                if 'lu_det' in c: assert float(out)==c['lu_det'], out
                if "reduced" in c: check_reduced(c["reduced"],out)
                if "linear" in c: check_linear(c["linear"],out)
                if c['number'] is not None:
                    got=float(out.strip()); want=c['number']; assert math.isclose(got,want,rel_tol=2e-14,abs_tol=1e-300), f'numeric {got!r} expected {want!r}'
                for name,data in c['after'].items(): assert (d/name).read_bytes()==data, f'file mismatch: {name}'
            ok=True
        except (AssertionError,ValueError,OSError,subprocess.TimeoutExpired) as e: detail=f'{phase}: {e}'
    r=dict(category=c['cat'],name=c['name'],passed=ok,detail=detail,seconds=round(time.monotonic()-start,5)); results.append(r)
    if not ok:
        fail=REPORT/'failures'; fail.mkdir(exist_ok=True); (fail/(c['name']+'.akdl')).write_bytes(bytes.fromhex(c['source_hex']) if 'source_hex' in c else c['source'].encode()); (fail/(c['name']+'.json')).write_text(json.dumps({**r,'stdin':c['stdin'],'fixtures_hex':{k:v.hex() for k,v in c['files'].items()}},ensure_ascii=False,indent=2))
    print(('PASS' if ok else 'FAIL')+': '+c['cat']+'/'+c['name']+(' — '+detail if detail else ''),flush=True)
for c in cases: run(c)
counts=collections.Counter(r['category'] for r in results); passed=collections.Counter(r['category'] for r in results if r['passed']); fails=sum(not r['passed'] for r in results)
summary={'seed':args.seed,'total':len(results),'passed':len(results)-fails,'failed':fails,'categories':{k:{'total':v,'passed':passed[k]} for k,v in counts.items()},'results':results}; (REPORT/'results.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2))
root=ET.Element('testsuite',name='akdlang-alpha6-extended',tests=str(len(results)),failures=str(fails),time=str(sum(r['seconds'] for r in results)))
for r in results:
    el=ET.SubElement(root,'testcase',classname=r['category'],name=r['name'],time=str(r['seconds']))
    if not r['passed']: ET.SubElement(el,'failure',message=r['detail']).text=r['detail']
ET.ElementTree(root).write(REPORT/'junit.xml',encoding='utf-8',xml_declaration=True)
print('\nSUMMARY:',len(results)-fails,'/',len(results),'passed; failures:',fails)
for k,v in counts.items(): print(f'{k}: {passed[k]}/{v}')
raise SystemExit(bool(fails))
