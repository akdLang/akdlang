"""Char contract and raw byte oracles for the native test runner."""
import csv
import json
import runpy
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def program(body, helper='', libs=''):
    return f'{libs}\nInt Fcc_MAIN() ::\n{body}\nret 0;\n::EFcc\n{helper}'


def planned(name, text, output=b'', phase='ok', stdin=b''):
    src = text.encode() if isinstance(text,str) else text
    item = dict(id=name, status='planejado', source_hex=src.hex(), stdin_hex=stdin.hex())
    try:
        item['source'] = src.decode('utf-8')
    except UnicodeDecodeError:
        item['source'] = None
    item['expected'] = dict(compile_rc=1 if phase=='compile' else 0,
                            run_rc={'ok':0,'runtime':2,'compile':None}[phase],
                            stdout_hex=output.hex() if phase!='compile' else None)
    return item


def matrix():
    helpers = runpy.run_path(str(ROOT/'qa/bool.py'))
    values = dict(helpers['VALUES'],Byte='Byte(65)',Char="'A'")
    var = helpers['var']
    with (ROOT/'docs/archive/technical/CORE-003-MATRIX.tsv').open() as f:
        rows = [r for r in csv.DictReader(f,delimiter='\t') if r['Conjunto']=='Char']
    assert len(rows)==78
    for row in rows:
        ctx, a, b = (row[k] for k in ('Contexto','Origem','Destino'))
        x, y = var(a,'X'), var(b,'Y')
        if a=='NULL':
            decl,x='','NULL'
        else:
            sep='' if a in ('Vector','Matrix') else '='
            decl=f'{a} {x}{sep}{values[a]};'
        ok = a==b=='Char'
        assert (row['Sem conversão escrita']=='aceitar')==ok
        show=f'Psh >> {y};' if ok else ''
        fn=''
        if ctx=='atribuicao':
            body=f'{decl} {b} {y}; {y}={x}; {show}'
        elif ctx=='argumento':
            body=f'{decl} Fcc_ECO({x});'
            fn=f'Int Fcc_ECO({b} {y}) :: {show} ret 0; ::EFcc'
        else:
            body=f'{b} {y}=Fcc_ECO(); {show}'
            fn=f'{b} Fcc_ECO() :: {decl} ret {x}; ::EFcc'
        yield planned(row['ID de planejamento'],program(body,fn,'CALL_LIB AKMAG; CALL_LIB AKCOMPLEX;'),
                      b'A','ok' if ok else 'compile')


def cases():
    yield from matrix()
    for n in (0,127,128,2047,2048,55295,57344,65535,65536,1114111):
        yield planned(f'roundtrip-{n}',program(f'Char $VR_C=Char({n}); Psh >> $VR_C >> Int($VR_C);'),
                      chr(n).encode('utf-8')+str(n).encode())
    for n in (-1,55296,57343,1114112):
        yield planned(f'range-{n}',program(f'Psh >> Char({n});'),phase='runtime')
    for key,lit,want in [('apostrophe',r"\'",b"'"),('slash',r'\\',b'\\'),
                         ('lf',r'\n',b'\n'),('tab',r'\t',b'\t'),('space',' ',b' '),
                         ('latin','é',b'\xc3\xa9'),('emoji','😀',b'\xf0\x9f\x98\x80')]:
        yield planned(key,program(f"Psh >> '{lit}';"),want)
    yield planned('default',program('Char $VR_C; Psh >> $VR_C;'),b'\x00')
    yield planned('nul-str',program('Psh >> Str(Char(0));'),phase='runtime')
    yield planned('str-gc',program("FOR Int $VR_I=0; $VR_I<512; $VR_I++ :: Psh >> Str('é'); ::EFOR"),b'\xc3\xa9'*512)
    yield planned('byte-vs-char',program("Psh >> Byte(65) >> Char(65) >> Byte(Int('A'));"),b'65A65')
    for op,result in [('==',0),('!=',1),('<',1),('>',0),('<=',1),('>=',0)]:
        yield planned('compare-'+op,program(f"Bool $VR_B='é'{op}'😀'; Psh >> $VR_B;"),str(result).encode())
    for k,body in [('sum',"Psh >> ('a'+1);"),('cond',"IF 'A' :: Psh >> 1; ::EIF"),
                   ('index',"Int $VR_A[2]; Psh >> $VR_A['A'];"),('float','Psh >> Char(65.0);'),
                   ('from-byte','Psh >> Char(Byte(65));'),('to-byte',"Psh >> Byte('A');"),
                   ('from-str','Psh >> Char("A");'),('from-bool','Psh >> Char(TRUE);'),
                   ('inc',"Char $VR_C='x'; $VR_C++;")]:
        yield planned(k,program(body),phase='compile')
    yield planned('missing-return',program('',"Char Fcc_BAD() :: Char $VR_C; ::EFcc"),phase='compile')
    for k,raw in [('empty',b''),('two',b'ab'),('combining',b'e\xcc\x81'),('nul',b'\0'),('physical-lf',b'\n'),
                  ('overlong',b'\xc0\x80'),('truncated',b'\xe2\x82'),('surrogate',b'\xed\xa0\x80'),
                  ('too-large',b'\xf4\x90\x80\x80'),('continuation',b'\x80')]:
        yield planned('literal-'+k,program("Psh >> 'PLACE';").encode().replace(b'PLACE',raw),phase='compile')
    for k,data,count in [('ascii',b'A',1),('space',b' A',2),('tab',b'\tX',2),('lf',b'\nZ',2),
                         ('crlf',b'\r\nX',3),('unicode','é😀'.encode(),2),('combining','e\u0301'.encode(),2),
                         ('nul',b'\0',1),('empty',b'',1),('end',b'A',2),('short',b'\xf0\x9f',1),
                         ('invalid',b'\xc0\x80',1),('continuation',b'\x80',1)]:
        error = k in ('empty','end','short','invalid','continuation')
        want = b'' if error and k!='end' else data
        yield planned('scn-'+k,program('Char $VR_C;\n'+('Scn << $VR_C; Psh >> $VR_C;\n'*count)),
                      want,phase='runtime' if error else 'ok',stdin=data)
    yield planned('scn-mixed',program('Int $VR_N; Char $VR_C; Scn << $VR_N; Scn << $VR_C; Psh >> $VR_C;'),
                  b' ',stdin=b'65 A')


    for key, data in [('surrogate',b'\xed\xa0\x80'),('out',b'\xf4\x90\x80\x80'),
                      ('bad-tail',b'\xf0\x90A'),('overlong',b'\xe0\x80\x80'),
                      ('short4',b'\xf0\x90\x80'),('prefix',b'\xc2')]:
        yield planned('scn-'+key,program('Char $VR_C; Scn << $VR_C;'),phase='runtime',stdin=data)
    for key, raw in [('forbidden',r'\L'),('backslash','\\'),('cr','\r'),('rawquote',"'")]:
        yield planned('literal-'+key,program(f"Psh >> '{raw}';"),phase='compile')
    for key, body in [('char-array','Char $VR_C[2];'),('negate',"Psh >> (!'x');"),
                      ('char-str',"Psh >> ('x'+\"y\");"),('arith',"Psh >> (-'x');"),
                      ('cast-char',"Psh >> Char('x');"),('cmp-int',"Psh >> ('A'==65);")]:
        yield planned('reject-'+key,program(body),phase='compile')
    # The conversion contract of Sprint 02 now accepts these two sources. The
    # historical IDs stay. The values come from the contract.
    yield planned('reject-str-int',program('Psh >> Str(1);'),b'1')
    yield planned('reject-int-double',program('Psh >> Int(1.5);'),b'1')
    yield planned('scn-chain',program('Char $VR_A; Char $VR_B; Scn << $VR_A << $VR_B; Psh >> $VR_B >> $VR_A;'),
                  '😀é'.encode(),stdin='é😀'.encode())
    yield planned('scn-char-int',program('Char $VR_C; Int $VR_I; Scn << $VR_C << $VR_I; Psh >> $VR_C >> $VR_I;'),
                  b'Z23',stdin=b'Z 23')
    yield planned('scn-str-nul',program('Char $VR_C; Scn << $VR_C; Psh >> Str($VR_C);'),phase='runtime',stdin=b'\0')
    yield planned('scn-bom',program('Char $VR_C; Scn << $VR_C; Psh >> Int($VR_C);'),b'65279',stdin=b'\xef\xbb\xbf')
    yield planned('str-emoji',program("Psh >> (Str('😀')+Str('A'));"),'😀A'.encode())
    yield planned('str-3',program("Psh >> Str('€');"),'€'.encode())
    yield planned('byte-range',program("Psh >> Byte(Int('😀'));"),phase='runtime')
    yield planned('scn-reset',program("FOR Int $VR_I=0; $VR_I<2; $VR_I++ :: Char $VR_C; Psh >> $VR_C; $VR_C='A'; ::EFOR"),b'\0\0')
    yield planned('quoted-string',program("""Psh >> "a'b" >> '"' >> '/';"""),b"""a'b"/""")
    for k, use, bad in [('ret','ret Int($VR_C);',True),
                        ('control',"IF $VR_C=='A' :: ret 0; ::EIF ret 0;",True),
                        ('clean'," $VR_C=Char(0); ret Int($VR_C);",False),
                        ('str',"ret Str($VR_C)!=\"A\";",True)]:
        helper=f'''Double Fcc_IN(Double $VR_T) :: ret 1e300*Fcc_EXP($VR_T-800.0)+1e-120; ::EFcc
Char Fcc_ECHO(Char $VR_C) :: ret $VR_C; ::EFcc
Double Fcc_F(Double $VR_X) :: Int $VR_N=Fcc_DERIV("Fcc_IN",0,0.25);
Char $VR_C=Fcc_ECHO(Char($VR_N+65)); {use} ::EFcc'''
        yield planned('uf-'+k,program('Psh >> Fcc_NEWTON("Fcc_F",0,1e-8,10);',helper,
                      'CALL_LIB AKFLUX; CALL_LIB AKSOLVER; CALL_LIB AKMATH;'),
                      b'' if bad else b'0',phase='runtime' if bad else 'ok')


def register(case, registry):
    rows=list(cases())
    assert len({row['id'] for row in rows})==len(rows)
    for row in rows:
        key=row['id']
        expected=row['expected']
        error=None
        if key.startswith(('atribuicao-', 'argumento-', 'retorno-')):
            group={'atribuicao':285,'argumento':286,'retorno':287}[key.split('-')[0]]
            if expected['compile_rc']:
                _,src,dst=key.split('-')
                error=f'esperado {dst}, recebido {src}'
        elif key.startswith(('roundtrip-','range-')):
            group=288
            if key.startswith('range-'):
                error='Char fora do dominio Unicode'
        elif key.startswith('literal-'):
            group=289
            error='Char'
        elif key.startswith('scn-'):
            group=290
            if key in ('scn-empty','scn-end'):
                error='EOF em Scn Char'
            elif key in ('scn-prefix','scn-short','scn-short4'):
                error='UTF-8 truncado'
            elif key=='scn-str-nul':
                error='NUL'
            elif expected['run_rc']==2:
                error='UTF-8 invalido'
        elif key.startswith('uf-'):
            group=291
            if expected['run_rc']==2:
                error='underflow'
        else:
            group=292
            error={'nul-str':'NUL','byte-range':'Byte fora','missing-return':'retorno Char'}.get(key)
        case(f'CHAR{group}',key,source=row['source'] or '',rc=expected['run_rc'],
             compile_error=bool(expected['compile_rc']),err=error)
        registry[-1].update(source_hex=row['source_hex'],stdin_hex=row['stdin_hex'],stdout_hex=expected['stdout_hex'])


if __name__=='__main__':
    for row in cases():
        print(json.dumps(row,ensure_ascii=False))
