"""AKJSON and AKCSV. Python's json and csv modules are the oracles."""
import csv
import io
import json
import random
from base import forms, text


def register(case):
    body, show, close, near, stops, rejects = forms(case, 420, 'AKJSON')
    dump = lambda v: json.dumps(v, ensure_ascii=False, separators=(',', ':'))
    samples = [None, True, False, 0, -1, 2**63-1, -2**63, 0.5, -1.25e-7, 1e300, 1e22, 100.0, '', 'ação "x" \\ / \n\t\x01 😀', [], {}, [[], [[]], {}], {'a': 1, 'ç': [1, 2.5, None], '': {'b': False}}]
    show('ida-e-volta', *[(f'Fcc_JSONSTR(Fcc_JSONPARSE({text(json.dumps(v))}))', dump(v)) for v in samples])
    rng = random.Random(9)

    def value(depth):
        kind = rng.randrange(8 if depth else 6)
        if kind == 6: return [value(depth-1) for _ in range(rng.randrange(5))]
        if kind == 7: return {rng.choice('abcdefgh')*rng.randrange(1, 4): value(depth-1) for _ in range(rng.randrange(24))}
        return [None, rng.random() < .5, rng.randrange(-10**12, 10**12), rng.uniform(-1e6, 1e6), 10**rng.uniform(-300, 300), ''.join(rng.choice('ab"\\\n é😀\x07') for _ in range(rng.randrange(9)))][kind]
    for i in range(12):
        v = value(4); w = [v, value(3)]
        body(f'diferencial-{i:02}', 'Json $VR_J=Fcc_JSONREAD("a.json"); Psh >> Fcc_JSONSTR($VR_J) >> Fcc_JSONWRITE($VR_J,"b.json") >> Fcc_JSONEQUAL(Fcc_JSONREAD("b.json"),$VR_J);', dump(w)+'11', files={'a.json': json.dumps(w, indent=rng.choice([None, 1]), ensure_ascii=rng.random() < .5).encode()}, after={'b.json': (json.dumps(w, ensure_ascii=False, indent=2)+'\n').encode()})
    bad = ['', ' ', '{', '[', '[1,]', '[,1]', '{"a":1,}', '{a:1}', "{'a':1}", '{"a" 1}', '{"a":}', '01', '-', '+1', '1.', '.5', '1e', '1e+', 'tru', 'TRUE', 'nul', 'NaN', 'Infinity', '"abc', '"a\\x"', '"\\u12"', '"\\ud800"', '"\\ud800\\u0041"', '"\\udc00"', '"\\u0000"', '"a\nb"', '1 2', '[1] x', '[1}', '{"a":1]', '1e999', '[1 2]', '//a\n1', '\ufeff']
    show('rejeita-sintaxe', *[(f'Fcc_JSONVALID({text(x)})', 0) for x in bad])
    good = [' \n[1 , 2]\t', '"\\ud83d\\ude00"', '"\\u00e7\\/"', '-0', '1E5', '0.0e-1', '\ufeff[]', '123456789012345678901']
    show('aceita-sintaxe', *[(f'Fcc_JSONVALID({text(x)})', 1) for x in good])
    show('leituras-especiais', ('Fcc_JSONTEXT(Fcc_JSONPARSE("\\"\\\\ud83d\\\\ude00\\\\u00e7\\""))', '😀ç'), ('Fcc_JSONTYPE(Fcc_JSONPARSE("123456789012345678901"))', 'double'), ('Fcc_JSONSTR(Fcc_JSONPARSE("{\\"a\\":1,\\"b\\":2,\\"a\\":3}"))', '{"a":3,"b":2}'))
    body('erro-com-linha-e-coluna', 'Json $VR_J=Fcc_JSONPARSE("{\\n \\"ação\\": 1,\\n \\"b\\" 2}"); Psh >> ($VR_J==NULL) >> Fcc_JSONERR(); $VR_J=Fcc_JSONREAD("nada.json"); Psh >> ($VR_J==NULL) >> Fcc_JSONERR();', "1linha 3, coluna 6: esperado ':'1nada.json: No such file or directory")
    body('tipos-e-valores', 'Json $VR_J=Fcc_JSONPARSE("{\\"i\\":7,\\"d\\":1.5,\\"s\\":\\"ação\\",\\"b\\":true,\\"n\\":null,\\"a\\":[1,2]}"); Int $VR_I; FOR $VR_I=0; $VR_I<Fcc_JSONLEN($VR_J); $VR_I++ :: Str $VR_K=Fcc_JSONKEY($VR_J,$VR_I); Psh >> $VR_K >> "=" >> Fcc_JSONTYPE(Fcc_JSONGET($VR_J,$VR_K)) >> " "; ::EFOR Psh >> Fcc_JSONINT(Fcc_JSONGET($VR_J,"i")) >> Fcc_JSONDOUBLE(Fcc_JSONGET($VR_J,"d")) >> Fcc_JSONDOUBLE(Fcc_JSONGET($VR_J,"i")) >> Fcc_JSONTEXT(Fcc_JSONGET($VR_J,"s")) >> Fcc_JSONBOOL(Fcc_JSONGET($VR_J,"b")) >> Fcc_JSONISNULL(Fcc_JSONGET($VR_J,"n")) >> Fcc_JSONISNULL(Fcc_JSONGET($VR_J,"x")) >> (Fcc_JSONGET($VR_J,"x")==NULL) >> Fcc_JSONHAS($VR_J,"n") >> Fcc_JSONHAS($VR_J,"x");', 'i=int d=double s=string b=bool n=null a=array 71.57ação111110')
    body('alteracoes', 'Json $VR_O=Fcc_JSONOBJECT(); Json $VR_A=Fcc_JSONARRAY(); Fcc_JSONPUSH($VR_A,Fcc_JSONFROMINT(1)); Fcc_JSONPUSH($VR_A,Fcc_JSONFROMDOUBLE(2)); Fcc_JSONPUSH($VR_A,NULL); Fcc_JSONSET($VR_O,"a",$VR_A); Fcc_JSONPUT($VR_A,0,Fcc_JSONFROMBOOL(FALSE)); Fcc_JSONREMOVE($VR_A,1); Fcc_JSONSET($VR_O,"b",$VR_A); Fcc_JSONSET($VR_O,"c",Fcc_JSONFROMSTR("ç")); Fcc_JSONSET($VR_O,"d",$VR_O); Psh >> Fcc_JSONSTR($VR_O) >> Fcc_JSONDELETE($VR_O,"d") >> Fcc_JSONDELETE($VR_O,"z"); Fcc_JSONSET($VR_O,"a",Fcc_JSONNULL()); Psh >> Fcc_JSONSTR($VR_O);', '{"a":[1,2.0,null],"b":[false,null],"c":"ç","d":{"a":[1,2.0,null],"b":[false,null],"c":"ç"}}10{"a":null,"b":[false,null],"c":"ç"}')
    body('objeto-grande', 'Json $VR_O=Fcc_JSONOBJECT(); Int $VR_I; FOR $VR_I=0; $VR_I<5000; $VR_I++ :: Fcc_JSONSET($VR_O,Str($VR_I%2500),Fcc_JSONFROMINT($VR_I)); ::EFOR FOR $VR_I=0; $VR_I<100; $VR_I++ :: Fcc_JSONDELETE($VR_O,Str($VR_I)); ::EFOR Psh >> Fcc_JSONLEN($VR_O) >> " " >> Fcc_JSONINT(Fcc_JSONGET($VR_O,"2499")) >> Fcc_JSONHAS($VR_O,"99") >> Fcc_JSONHAS($VR_O,"100");', '2400 499901')
    pointer = {'foo': ['bar', 'baz'], '': 0, 'a/b': 1, 'c%d': 2, 'k"l': 6, 'm~n': 8, 'x': {'y': [{'z': 'fim'}]}}
    doc = 'Json $VR_J=Fcc_JSONPARSE('+text(json.dumps(pointer))+');'
    show('caminho', *[(f'Fcc_JSONSTR(Fcc_JSONFIND($VR_J,{text(p)}))', dump(v)) for p, v in [('', pointer), ('/foo', ['bar', 'baz']), ('/foo/0', 'bar'), ('/', 0), ('/a~1b', 1), ('/c%d', 2), ('/k"l', 6), ('/m~0n', 8), ('/x/y/0/z', 'fim')]], *[(f'Fcc_JSONFIND($VR_J,"{p}")==NULL', 1) for p in ['/foo/2', '/foo/-', '/foo/01', '/nada', '/x/y/z', '/foo/0/a']], setup=doc)
    show('igualdade', *[(f'Fcc_JSONEQUAL(Fcc_JSONPARSE({text(a)}),Fcc_JSONPARSE({text(b)}))', v) for a, b, v in [('{"a":1,"b":[2]}', '{"b":[2.0],"a":1}', 1), ('[1,2]', '[2,1]', 0), ('{"a":1}', '{"b":1}', 0), ('null', 'false', 0), ('"a"', '"a"', 1)]])
    body('recuo', 'Psh >> Fcc_JSONPRETTY(Fcc_JSONPARSE("{\\"a\\":[1,{}],\\"b\\":[]}"),2);', json.dumps({'a': [1, {}], 'b': []}, indent=2))
    case('LIB420', 'profundidade', 'Str $VR_S=Fcc_STRREPEAT("[",256)+Fcc_STRREPEAT("]",256); Psh >> Fcc_JSONVALID($VR_S) >> Fcc_JSONVALID("["+$VR_S+"]") >> Fcc_JSONVALID(Fcc_STRREPEAT("[",1000000));', lib='CALL_LIB AKJSON;\nCALL_LIB AKSTR;\n', expected='100')
    body('coleta', 'Int $VR_I; Json $VR_K=Fcc_JSONARRAY(); FOR $VR_I=0; $VR_I<4000; $VR_I++ :: Json $VR_J=Fcc_JSONPARSE("{\\"a\\":[1,2,3,{\\"b\\":\\"texto\\"}],\\"n\\":"+Str($VR_I)+"}"); IF $VR_I%1000==0 :: Fcc_JSONPUSH($VR_K,Fcc_JSONGET($VR_J,"n")); ::EIF ::EFOR Psh >> Fcc_JSONSTR($VR_K);', '[0,1000,2000,3000]')
    case('LIB420', 'documento-em-live-struct', source='CALL_LIB AKJSON;\nLIVE STRUCT No :: Json $VR_J; No $VR_P; ::ESTRUCT\nVOID Fcc_MUDA(REF Json $VR_J) :: $VR_J=Fcc_JSONFROMINT(5); ::EFcc\nInt Fcc_MAIN() ::\n No $VR_A; No $VR_B; $VR_A.$VR_P=$VR_B; $VR_B.$VR_J=Fcc_JSONPARSE("[1]"); $VR_B=NULL; Int $VR_I; FOR $VR_I=0; $VR_I<1000; $VR_I++ :: Json $VR_L=Fcc_JSONFROMSTR("lixo"); ::EFOR No $VR_C=$VR_A.$VR_P; Json $VR_D=$VR_C.$VR_J; Fcc_JSONPUSH($VR_D,NULL); Psh >> Fcc_JSONSTR($VR_C.$VR_J); Fcc_MUDA(REF $VR_C.$VR_J); Psh >> Fcc_JSONSTR($VR_C.$VR_J) >> Fcc_JSONSTR($VR_D); ret 0; ::EFcc\n', expected='[1,null]5[1,null]')
    for name, code, err in [('tipo', 'Fcc_JSONINT(Fcc_JSONFROMSTR("1"));', 'Json do tipo string, esperado int'), ('nulo', 'Json $VR_J; Fcc_JSONSTR($VR_J);', 'Json nulo ou nao inicializado'), ('indice', 'Fcc_JSONAT(Fcc_JSONARRAY(),0);', 'indice Json fora dos limites'), ('chave-em-array', 'Fcc_JSONGET(Fcc_JSONARRAY(),"a");', 'Json do tipo array, esperado object'), ('infinito', 'Fcc_JSONFROMDOUBLE(1.0/0.0);', 'AKJSON requer valores finitos'), ('caminho', 'Fcc_JSONFIND(Fcc_JSONOBJECT(),"a");', 'caminho Json deve ser vazio'),
                            ('profundidade-montada', 'Json $VR_J=Fcc_JSONARRAY(); Int $VR_I; FOR $VR_I=0; $VR_I<300; $VR_I++ :: Json $VR_K=Fcc_JSONARRAY(); Fcc_JSONPUSH($VR_K,$VR_J); $VR_J=$VR_K; ::EFOR', 'limite de 256 niveis de Json excedido')]:
        stops('rejeita-'+name, code, err)

    guard = 'CALL_LIB AKJSON;\nCALL_LIB AKSOLVER;\nCALL_LIB AKMATH;\n'
    case('LIB420', 'objeto-dentro-de-metodo', 'Psh >> (Fcc_ABS(Fcc_BISECTION("Fcc_F",0.0,2.0,1e-12,100)-1.4142135623730951)<1e-11);', lib=guard, extra='Double Fcc_F(Double $VR_X) :: Json $VR_J=Fcc_JSONFROMDOUBLE($VR_X*$VR_X-2); ret Fcc_JSONDOUBLE($VR_J); ::EFcc\n', expected='1')
    case('LIB420', 'rejeita-objeto-de-valor-com-underflow', 'Fcc_NEWTON("Fcc_F",0,1e-8,10);', lib=guard, extra='Double Fcc_F(Double $VR_X) :: Json $VR_J=Fcc_JSONFROMDOUBLE(Fcc_EXP(-800)); ret 1.0; ::EFcc\n', err='underflow', rc=2)
    body, show, close, near, stops, rejects = forms(case, 421, 'AKCSV')
    table = [['nome', 'valor', 'obs'], ['Ana', '1.5', 'a,b'], ['João "Zé"', '2', 'duas\nlinhas'], ['', '-3e2', ' x ']]
    def write(rows, sep=',', end='\n'):
        out = io.StringIO(); csv.writer(out, delimiter=sep, lineterminator=end).writerows(rows); return out.getvalue()
    for name, sep, end in [('virgula', ',', '\n'), ('ponto-e-virgula-crlf', ';', '\r\n'), ('tabulacao', '\t', '\n')]:
        body('ida-e-volta-'+name, f'Csv $VR_C=Fcc_CSVREAD("a.csv",{text(sep)},TRUE); Psh >> Fcc_CSVROWS($VR_C) >> Fcc_CSVCOLS($VR_C) >> Fcc_CSVHEADER($VR_C,1) >> Fcc_CSVCOLUMN($VR_C,"obs") >> Fcc_CSVCOLUMN($VR_C,"x") >> Fcc_CSVCELL($VR_C,1,0) >> Fcc_CSVCELL($VR_C,1,2) >> "[" >> Fcc_CSVCELL($VR_C,2,0) >> "]" >> Fcc_CSVWRITE($VR_C,"b.csv",",");', '33valor2-1João "Zé"duas\nlinhas[]1', files={'a.csv': write(table, sep, end).encode()}, after={'b.csv': write(table).encode()})
    rng = random.Random(5)
    for i in range(6):
        cols = rng.randrange(2, 6); rows = [[''.join(rng.choice('ab,;"\n é') for _ in range(rng.randrange(6))) for _ in range(cols)] for _ in range(rng.randrange(1, 12))]
        body(f'diferencial-{i}', 'Csv $VR_C=Fcc_CSVREAD("a.csv",",",FALSE); Int $VR_I; Int $VR_J; FOR $VR_I=0; $VR_I<Fcc_CSVROWS($VR_C); $VR_I++ :: FOR $VR_J=0; $VR_J<Fcc_CSVCOLS($VR_C); $VR_J++ :: Psh >> Fcc_CSVCELL($VR_C,$VR_I,$VR_J) >> "|"; ::EFOR ::EFOR', ''.join(x+'|' for r in rows for x in r), files={'a.csv': write(rows).encode()})
    body('criacao', 'Csv $VR_C=Fcc_CSVNEW(2); Fcc_CSVSETHEADER($VR_C,0,"x"); Fcc_CSVADDROW($VR_C); Fcc_CSVSETCELL($VR_C,0,1,"a;b"); Fcc_CSVSETCELL($VR_C,0,0,"1"); Fcc_CSVSETCELL($VR_C,0,0,"2"); Fcc_CSVADDROW($VR_C); Psh >> Fcc_CSVSTR($VR_C,";");', 'x;\n2;"a;b"\n;\n')
    body('uma-coluna-vazia', 'Csv $VR_C=Fcc_CSVNEW(1); Fcc_CSVADDROW($VR_C); Str $VR_S=Fcc_CSVSTR($VR_C,","); Psh >> $VR_S >> Fcc_CSVROWS(Fcc_CSVPARSE($VR_S,",",FALSE));', '""\n1')
    case('LIB421', 'integracao-com-akstat', 'Csv $VR_C=Fcc_CSVREAD("a.csv",",",TRUE); Vector $VT_V[1]; $VT_V=Fcc_CSVVECTOR($VR_C,Fcc_CSVCOLUMN($VR_C,"v")); Psh >> Fcc_MEAN($VT_V) >> " " >> Fcc_MAX($VT_V) >> " " >> Fcc_CSVINT($VR_C,1,0) >> " " >> Fcc_CSVDOUBLE($VR_C,1,1)/2;', lib='CALL_LIB AKCSV;\nCALL_LIB AKSTAT;\n', files={'a.csv': b'k,v\n1,2.5\n2,3.5\n3,6\n'}, expected='4 6 2 1.75')
    show('ultimo-campo-vazio', ('Fcc_CSVSTR(Fcc_CSVPARSE("a,\\nb,",",",FALSE),",")', 'a,\nb,\n'))
    broken = [('a,b\n1', 'linha 2: quantidade de colunas diferente'), ('a\n"b', 'linha 2: aspas sem fechamento'), ('a"b', 'linha 1: aspas no meio do campo'), ('"a"b', 'linha 1: texto depois das aspas'), ('', 'documento vazio'), ('a,b\n\n1,2', 'linha 2: quantidade de colunas diferente'), ('a,b\n"x\ny",2,3\n', 'linha 2: quantidade de colunas diferente')]
    body('rejeita-documentos', ' '.join(f'Psh >> (Fcc_CSVPARSE({text(x)},",",FALSE)==NULL) >> Fcc_CSVERR() \\L;' for x, _ in broken), ''.join('1'+e+'\n' for _, e in broken))
    for name, code, err in [('separador', 'Fcc_CSVPARSE("a","ab",FALSE);', 'separador CSV requer um caractere'), ('celula', 'Fcc_CSVCELL(Fcc_CSVNEW(1),0,0);', 'celula CSV fora dos limites'), ('numero', 'Fcc_CSVINT(Fcc_CSVPARSE("a",",",FALSE),0,0);', 'celula CSV nao numerica: linha 0, coluna 0'), ('colunas', 'Fcc_CSVNEW(0);', 'quantidade de colunas CSV'), ('vetor-vazio', 'Fcc_CSVVECTOR(Fcc_CSVNEW(1),0);', 'CSV sem linhas')]:
        stops('rejeita-'+name, code, err)
