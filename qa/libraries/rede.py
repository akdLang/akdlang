"""AKREGEX, AKDB, AKNET, AKCRYPTO and AKSYS. Oracles: Python's re, hashlib, hmac,
sqlite3, published vectors and real servers on the loopback address."""
import hashlib
import hmac
import json
import os
import random
import re
from base import forms, hidden, text


def register(case):
    regex(case)
    databases(case)
    network(case)
    crypto(case)
    system(case)


def regex(case):
    body, show, close, near, stops, rejects = forms(case, 422, 'AKREGEX AKSTR')
    samples = [(r'\d+', 'a1b22ç333'), (r'(\w+)@(\w+)\.com', 'x ana@site.com e joão@casa.com'), ('a*', 'baac'), ('ç|ã', 'ação'), (r'^\s*$', ''), (r'(a)|(b)', 'b'), (r'(?i)AÇÃO', 'uma ação'), (r'\b', 'oi eu'), ('.', '😀é'), ('x', 'nada')]
    body('todas-as-ocorrencias', ' '.join(f'Psh >> Fcc_JOIN(Fcc_REGEXALL({text(p)},{text(s)}),"|") \\L;' for p, s in samples), ''.join('|'.join(m.group(0) for m in re.finditer(p, s))+'\n' for p, s in samples))
    show('procura-e-validacao', *[(f'Fcc_REGEXTEST({text(p)},{text(s)})', int(bool(re.search(p, s)))) for p, s in samples], *[(f'Fcc_REGEXMATCH({text(p)},{text(s)})', int(bool(re.fullmatch(p, s)))) for p, s in [('a|ab', 'ab'), (r'\d{4}-\d\d', '2026-12'), (r'\d{4}-\d\d', '2026-123'), (r'\d', '1\n'), ('', '')]])
    show('posicao-em-caracteres', *[(f'Fcc_REGEXFIND({text(p)},{text(s)},{i})', m.start() if (m := re.compile(p).search(s, i)) else -1) for p, s, i in [('m', 'ação mm', 0), ('m', 'ação mm', 6), ('z', 'ação', 0), ('$', 'ação', 4), ('ã', '😀ã', 0)]])
    body('grupos', 'StrList $VR_G=Fcc_REGEXGROUPS("(\\\\w)(\\\\d)?(x)?","ç9"); Int $VR_I; Psh >> Fcc_LISTLEN($VR_G); FOR $VR_I=0; $VR_I<4; $VR_I++ :: Psh >> "[" >> Fcc_LISTGET($VR_G,$VR_I) >> "]"; ::EFOR Psh >> (Fcc_REGEXGROUPS("z","a")==NULL);', '4[ç9][ç][9][]1')
    show('substituicao', ('Fcc_REGEXREPLACE("(\\\\w+) (\\\\w+)","olá mundo","$2 $1")', 'mundo olá'), ('Fcc_REGEXREPLACE("a","banana","[$0]")', 'b[a]n[a]n[a]'), ('Fcc_REGEXREPLACE("x*","ab","-")', re.sub('x*', '-', 'ab')), ('Fcc_REGEXREPLACE("a","bab","$$")', 'b$b'), ('Fcc_REGEXREPLACE("(a)|b","ab","<$1>")', '<a><>'), ('Fcc_REGEXREPLACE("z","bab","y")', 'bab'), ('Fcc_STRLEN(Fcc_REGEXREPLACE("a",Fcc_STRREPEAT("a",1000),Fcc_STRREPEAT("b",1000)))', 1000000))
    bad = ['(', '[a', '*a', 'a{2,1}', '\\', '(?<n>a)(?<n>b)', r'\C']
    show('expressao-invalida', *[(f'Fcc_REGEXVALID({text(p)})', 0) for p in bad], ('Fcc_REGEXVALID("a+")', 1))
    body('motivo-da-invalida', 'Fcc_REGEXVALID("ab("); Psh >> Fcc_REGEXERR();', 'posicao 3: missing closing parenthesis')
    body('muitas-expressoes', 'Int $VR_I; Int $VR_N=0; FOR $VR_I=0; $VR_I<200; $VR_I++ :: $VR_N=$VR_N+Fcc_REGEXMATCH(Str($VR_I%40),Str($VR_I)); ::EFOR Psh >> $VR_N;', '40')
    stops('limite-de-processamento', 'Fcc_REGEXTEST("(a+)+$",Fcc_STRREPEAT("a",40)+"b");', 'AKREGEX: limite de processamento excedido')
    stops('rejeita-uso-de-invalida', 'Fcc_REGEXTEST("(","a");', 'expressao regular invalida: posicao 1')
    stops('rejeita-grupo-inexistente', 'Fcc_REGEXREPLACE("a","a","$7");', 'AKREGEX: ')


def databases(case):
    body, show, close, near, stops, rejects = forms(case, 423, 'AKDB AKJSON AKSYS')
    opened = lambda kind, conn='":memory:"', ms=5000: f'Database $VR_D=Fcc_DBOPEN("{kind}",{conn},{ms}); IF !($VR_D!=NULL) :: Psh >> Fcc_DBERR(); ret 9; ::EIF '
    ok = lambda sql, params='NULL', want=None: f'IF !(Fcc_DBEXEC($VR_D,{text(sql)},{params}){"==" + str(want) if want is not None else ">=0"}) :: Psh >> Fcc_DBERR(); ret 9; ::EIF '
    dump = lambda sql, params='NULL': f'{{q}}=Fcc_DBQUERY($VR_D,{text(sql)},{params}); IF !({{q}}!=NULL) :: Psh >> Fcc_DBERR(); ret 9; ::EIF Psh >> Fcc_JSONSTR(Fcc_DBJSON({{q}})) \\L; '.replace('{q}', '$VR_Q')
    par = lambda v: f'Fcc_JSONPARSE({text(json.dumps(v))})'
    js = lambda v: json.dumps(v, ensure_ascii=False, separators=(',', ':'))+'\n'
    query = 'DbResult $VR_Q; '
    injection = "x'); DROP TABLE t; --"
    connections = {'sqlite': '":memory:"', 'postgresql': 'Fcc_ENV("AKD_PG")', 'mariadb': 'Fcc_ENV("AKD_MYSQL")'}
    for kind, conn in connections.items():
        mark = (lambda n: ','.join(f'${i+1}' for i in range(n))) if kind == 'postgresql' else (lambda n: ','.join('?'*n))
        one = '$1' if kind == 'postgresql' else '?'; two = '$2' if kind == 'postgresql' else '?'
        types = {'sqlite': 'a INTEGER PRIMARY KEY, b TEXT, c REAL', 'postgresql': 'a BIGINT PRIMARY KEY, b TEXT, c DOUBLE PRECISION', 'mariadb': 'a BIGINT PRIMARY KEY, b TEXT, c DOUBLE'}[kind]
        start = opened(kind, conn) + query
        def table(name): return ok(f'DROP TABLE IF EXISTS {name}') + ok(f'CREATE TABLE {name}({types}){" ENGINE=InnoDB" if kind=="mariadb" else ""}')
        insert = f'INSERT INTO %s VALUES({mark(3)})'
        rows = [[1, injection, 1.5], [2, None, -2.25e-10], [2**63-1, 'ação 😀', None]]
        want = [dict(zip('abc', r)) for r in rows]
        body(f'crud-{kind}', start+table('t1')+''.join(ok(insert % 't1', par(r), 1) for r in rows)
             + dump('SELECT a,b,c FROM t1 ORDER BY a') + ok(f'UPDATE t1 SET b={one} WHERE a>{two}', par(['novo', 1]), 2) + ok(f'DELETE FROM t1 WHERE a={one}', par([1]), 1) + dump(f'SELECT b FROM t1 WHERE b={one}', par(['novo'])) + dump('SELECT a FROM t1 WHERE a=0'),
             js(want)+js([{'b': 'novo'}]*2)+js([]))
        body(f'celulas-{kind}', start+table('t2')+ok(insert % 't2', par([7, 'x', 2.5]))+ok(insert % 't2', par([8, None, None]))
             + '$VR_Q=Fcc_DBQUERY($VR_D,"SELECT a,b,c FROM t2 ORDER BY a",NULL); Psh >> Fcc_DBROWS($VR_Q) >> Fcc_DBCOLS($VR_Q) >> Fcc_DBCOLNAME($VR_Q,1) >> Fcc_DBCOLUMN($VR_Q,"c") >> Fcc_DBCOLUMN($VR_Q,"z") >> Fcc_DBINT($VR_Q,0,0) >> Fcc_DBTEXT($VR_Q,0,1) >> Fcc_DBDOUBLE($VR_Q,0,2) >> Fcc_DBDOUBLE($VR_Q,0,0) >> Fcc_DBTEXT($VR_Q,0,0) >> Fcc_DBISNULL($VR_Q,1,1) >> Fcc_DBISNULL($VR_Q,0,1);', '23b2-17x2.57710')
        body(f'transacao-{kind}', start+table('t3')+'Psh >> Fcc_DBCOMMIT($VR_D) >> Fcc_DBBEGIN($VR_D) >> Fcc_DBBEGIN($VR_D); '+ok(insert % 't3', par([1, 'a', 0]))+'Psh >> Fcc_DBROLLBACK($VR_D); '+dump('SELECT a FROM t3')+'Psh >> Fcc_DBBEGIN($VR_D); '+ok(insert % 't3', par([2, 'b', 0]))+'Psh >> Fcc_DBCOMMIT($VR_D) >> Fcc_DBROLLBACK($VR_D) >> Fcc_DBERR(); '+dump('SELECT a FROM t3'), '0101[]\n110nenhuma transacao aberta'+js([{'a': 2}]))
        body(f'erros-{kind}', start+table('t4')+ok(insert % 't4', par([1, 'a', 0]))+f'Psh >> Fcc_DBEXEC($VR_D,"{insert % "t4"}",{par([1, "b", 0])}) >> (Fcc_DBERR()!="") >> (Fcc_DBQUERY($VR_D,"SELEC 1",NULL)==NULL) >> (Fcc_DBERR()!="") >> Fcc_DBEXEC($VR_D,"DELETE FROM t4 WHERE a={one}",NULL) >> Fcc_DBEXEC($VR_D,"DELETE FROM t4; DELETE FROM t4",NULL) >> Fcc_DBEXEC($VR_D,"",NULL); '+dump('SELECT b FROM t4'), '-1111-1-1-1'+js([{'b': 'a'}]))
        body(f'coleta-{kind}', start+table('t5')+f'Fcc_DBBEGIN($VR_D); Int $VR_I; FOR $VR_I=0; $VR_I<400; $VR_I++ :: Json $VR_P=Fcc_JSONARRAY(); Fcc_JSONPUSH($VR_P,Fcc_JSONFROMINT($VR_I)); Fcc_JSONPUSH($VR_P,Fcc_JSONFROMSTR(Str($VR_I))); Fcc_JSONPUSH($VR_P,NULL); Fcc_DBEXEC($VR_D,"{insert % "t5"}",$VR_P); $VR_Q=Fcc_DBQUERY($VR_D,"SELECT COUNT(*) FROM t5",NULL); ::EFOR Fcc_DBCOMMIT($VR_D); Psh >> Fcc_DBTEXT($VR_Q,0,0); Fcc_DBCLOSE($VR_D);', '400')
    body('tipos-postgresql', opened('postgresql', 'Fcc_ENV("AKD_PG")')+query+dump("SELECT true AS b, 1::int2 AS i, 0.1::numeric AS n, 1.5::float4 AS f, 'NaN'::float8 AS x, '\\x00ff'::bytea AS y, '{\"a\":1}'::jsonb AS j, date '2026-02-28' AS d")+'Psh >> Fcc_DBDOUBLE($VR_Q,0,2);', js([{'b': True, 'i': 1, 'n': '0.1', 'f': 1.5, 'x': 'NaN', 'y': '00ff', 'j': '{"a": 1}', 'd': '2026-02-28'}])+'0.10000000000000001')
    body('tipos-mariadb', opened('mariadb', 'Fcc_ENV("AKD_MYSQL")')+query+dump("SELECT CAST(1 AS SIGNED) AS i, CAST(18446744073709551615 AS UNSIGNED) AS u, CAST(0.1 AS DECIMAL(5,1)) AS n, 1.5e0 AS f, x'00ff' AS y, CAST('2026-02-28' AS DATE) AS d, NULL AS z"), js([{'i': 1, 'u': '18446744073709551615', 'n': '0.1', 'f': 1.5, 'y': '00ff', 'd': '2026-02-28', 'z': None}]))
    body('tipos-sqlite', opened('sqlite')+query+dump("SELECT 9223372036854775807 AS i, 0.1 AS f, x'00ff' AS y, 1e999 AS x, NULL AS z, '' AS s"), js([{'i': 2**63-1, 'f': 0.1, 'y': '00ff', 'x': 'Infinity', 'z': None, 's': ''}]))
    body('commit-apos-erro-postgresql', opened('postgresql', 'Fcc_ENV("AKD_PG")')+'Fcc_DBBEGIN($VR_D); Fcc_DBEXEC($VR_D,"SELEC",NULL); Psh >> Fcc_DBCOMMIT($VR_D) >> Fcc_DBERR() >> Fcc_DBBEGIN($VR_D);', '0transacao desfeita por erro anterior1')
    body('tempo-limite-sqlite', opened('sqlite', ms=100)+'Psh >> (Fcc_DBQUERY($VR_D,"WITH RECURSIVE t(x) AS (SELECT 1 UNION ALL SELECT x+1 FROM t) SELECT count(*) FROM t",NULL)==NULL) >> Fcc_DBERR() >> Fcc_DBROWS(Fcc_DBQUERY($VR_D,"SELECT 1",NULL));', '1tempo limite excedido1')
    body('tempo-limite-postgresql', opened('postgresql', 'Fcc_ENV("AKD_PG")', 200)+'Psh >> (Fcc_DBQUERY($VR_D,"SELECT pg_sleep(5)",NULL)==NULL) >> Fcc_DBERR();', '1ERROR:  canceling statement due to statement timeout')
    body('tempo-limite-mariadb', opened('mariadb', 'Fcc_ENV("AKD_MYSQL")', 500)+'Psh >> (Fcc_DBQUERY($VR_D,"SELECT SLEEP(5)",NULL)==NULL) >> (Fcc_DBERR()!="");', '11')
    body('arquivo-e-bloqueio-sqlite', opened('sqlite', '"b.db"', 100)+ok('CREATE TABLE t(a)')+'Database $VR_E=Fcc_DBOPEN("sqlite","b.db",100); Fcc_DBBEGIN($VR_D); '+ok('INSERT INTO t VALUES(1)')+'Psh >> Fcc_DBEXEC($VR_E,"INSERT INTO t VALUES(2)",NULL) >> Fcc_DBERR() >> Fcc_DBCOMMIT($VR_D) >> Fcc_DBEXEC($VR_E,"INSERT INTO t VALUES(2)",NULL); Fcc_DBCLOSE($VR_D); Fcc_DBCLOSE($VR_D);', '-1database is locked11')
    body('conexao-recusada', 'Psh >> (Fcc_DBOPEN("sqlite","/nao/existe.db",100)==NULL) >> Fcc_DBERR() \\L; Psh >> (Fcc_DBOPEN("mariadb","host=127.0.0.1 port=1",500)==NULL) >> (Fcc_DBOPEN("postgresql","host=127.0.0.1 port=1",500)==NULL) >> (Fcc_DBOPEN("redis","port=1",500)==NULL) >> Fcc_DBERR() \\L; Psh >> (Fcc_DBOPEN("mongodb","mongodb://127.0.0.1:1/",300)==NULL) >> (Fcc_DBOPEN("mongodb","http://x",300)==NULL) >> Fcc_DBERR();', '1unable to open database file\n111Connection refused\n11endereco MongoDB invalido: esperado mongodb://servidor:porta/banco')
    body('texto-de-conexao-invalido', ' '.join(f'Psh >> (Fcc_DBOPEN("mariadb",{text(c)},100)==NULL) >> Fcc_DBERR() \\L;' for c in ['segredo', "password='abc", 'port=x', 'senha=abc']), '1texto de conexao invalido: esperado nome=valor\n1texto de conexao invalido: aspas sem fechamento\n1porta de conexao invalida\n1opcao de conexao desconhecida; aceitas: host port user password dbname socket sslca \n')
    body('tls-mariadb', 'Str $VR_C=Fcc_ENV("AKD_MYSQL"); Database $VR_D=Fcc_DBOPEN("mariadb",$VR_C+" sslca="+Fcc_ENV("AKD_CA"),5000); IF !($VR_D!=NULL) :: Psh >> Fcc_DBERR(); ret 9; ::EIF DbResult $VR_Q=Fcc_DBQUERY($VR_D,"SHOW STATUS LIKE \'Ssl_cipher\'",NULL); Psh >> (Fcc_DBTEXT($VR_Q,0,1)!="") >> (Fcc_DBOPEN("mariadb",$VR_C+" sslca="+Fcc_ENV("AKD_CA_OUTRA"),5000)==NULL);', '11')

    redis = 'Database $VR_D=Fcc_DBOPEN("redis",Fcc_ENV("AKD_REDIS"),5000); IF !($VR_D!=NULL) :: Psh >> Fcc_DBERR(); ret 9; ::EIF '
    send = lambda *w: f'Psh >> Fcc_JSONSTR(Fcc_DBCOMMAND($VR_D,{par(list(w))})) \\L; '
    body('redis-comandos', redis+'Fcc_DBCOMMAND($VR_D,Fcc_JSONPARSE("[\\"DEL\\",\\"a\\",\\"l\\"]")); '+send('SET', 'a', 'ação "x"\r\nDEL b')+send('GET', 'a')+send('GET', 'nada')+send('RPUSH', 'l', 1, 2.5, True)+send('LRANGE', 'l', 0, -1)+send('DEL', 'a')+'Psh >> (Fcc_DBCOMMAND($VR_D,Fcc_JSONPARSE("[\\"NADA\\"]"))==NULL) >> (Fcc_DBERR()!="");', '"OK"\n"ação \\"x\\"\\r\\nDEL b"\nnull\n3\n["1","2.5","true"]\n1\n11')
    body('redis-transacao', redis+'Psh >> Fcc_DBBEGIN($VR_D); '+send('SET', 'tx', 1)+'Psh >> Fcc_DBROLLBACK($VR_D); '+send('GET', 'tx')+'Fcc_DBBEGIN($VR_D); '+send('SET', 'tx', 2)+send('INCR', 'tx')+'Psh >> Fcc_DBCOMMIT($VR_D); '+send('GET', 'tx')+send('DEL', 'tx')+'Fcc_DBBEGIN($VR_D); '+send('SET', 'tx', 'a')+send('INCR', 'tx')+'Psh >> Fcc_DBCOMMIT($VR_D); '+send('DEL', 'tx'), '1"QUEUED"\n1null\n"QUEUED"\n"QUEUED"\n1"3"\n1\n"QUEUED"\n"QUEUED"\n01\n')
    body('redis-tempo-limite', 'Database $VR_D=Fcc_DBOPEN("redis",Fcc_ENV("AKD_REDIS"),300); Psh >> (Fcc_DBCOMMAND($VR_D,Fcc_JSONPARSE("[\\"BLPOP\\",\\"vazia\\",5]"))==NULL) >> Fcc_DBERR();', '1tempo limite excedido')
    mongo = 'Database $VR_D=Fcc_DBOPEN("mongodb",Fcc_ENV("AKD_MONGO"),10000); IF !($VR_D!=NULL) :: Psh >> Fcc_DBERR(); ret 9; ::EIF Json $VR_R; '
    run = lambda doc, path=None: f'$VR_R=Fcc_DBCOMMAND($VR_D,Fcc_JSONPARSE({text(json.dumps(doc, ensure_ascii=False))})); IF !($VR_R!=NULL) :: Psh >> Fcc_DBERR(); ret 9; ::EIF ' + (f'Psh >> Fcc_JSONSTR(Fcc_JSONFIND($VR_R,"{path}")) \\L; ' if path else '')
    drop = lambda c: run({'delete': c, 'deletes': [{'q': {}, 'limit': 0}]})
    docs = [{'_id': 1, 'nome': 'Ana', 'n': 2.5, 'ok': True, 'v': None, 'l': [1, {'x': 'ç'}]}, {'_id': 2, 'nome': '{"$ne":1}', 'n': 2**40}]
    find = {'find': 'c1', 'filter': {'_id': {'$gte': 1}}, 'sort': {'_id': 1}}
    body('mongodb-crud', mongo+drop('c1')+run({'insert': 'c1', 'documents': docs}, '/n')+run(find, '/cursor/firstBatch')+run({'update': 'c1', 'updates': [{'q': {'_id': 1}, 'u': {'$set': {'n': 3}}}]}, '/nModified')+run({'find': 'c1', 'filter': {'n': 3}, 'projection': {'nome': 1}}, '/cursor/firstBatch')+run({'delete': 'c1', 'deletes': [{'q': {'_id': 1}, 'limit': 1}]}, '/n'), '2\n'+js(docs)+'1\n'+js([{'_id': 1, 'nome': 'Ana'}])+'1\n')
    body('mongodb-transacao', mongo+drop('c2')+'Psh >> Fcc_DBBEGIN($VR_D); '+run({'insert': 'c2', 'documents': [{'_id': 1}]}, '/n')+'Psh >> Fcc_DBROLLBACK($VR_D); '+run({'find': 'c2'}, '/cursor/firstBatch')+'Fcc_DBBEGIN($VR_D); '+run({'insert': 'c2', 'documents': [{'_id': 2}]}, '/n')+'Psh >> Fcc_DBCOMMIT($VR_D); '+run({'find': 'c2'}, '/cursor/firstBatch'), '11\n1[]\n1\n1[{"_id":2}]\n')
    body('mongodb-erros', mongo+drop('c3')+run({'insert': 'c3', 'documents': [{'_id': 1}]}, '/n')+f'Psh >> (Fcc_DBCOMMAND($VR_D,Fcc_JSONPARSE({text(json.dumps({"insert": "c3", "documents": [{"_id": 1}]}))}))==NULL) >> (Fcc_DBERR()!="") >> (Fcc_DBCOMMAND($VR_D,Fcc_JSONPARSE("{{\\"nada\\":1}}"))==NULL) >> Fcc_DBERR();', "1\n111no such command: 'nada'")
    body('disponibilidade', ' '.join(f'Psh >> Fcc_DBAVAILABLE("{k}");' for k in ['sqlite', 'postgresql', 'mysql', 'mariadb', 'mongodb', 'redis']), '111111')
    for name, code, err in [('banco', 'Fcc_DBOPEN("oracle","",1);', 'banco: sqlite, postgresql'), ('tempo', 'Fcc_DBOPEN("sqlite","",0);', 'tempo limite entre 1 e'), ('fechado', opened('sqlite')+'Fcc_DBCLOSE($VR_D); Fcc_DBBEGIN($VR_D);', 'conexao de banco fechada'), ('nulo', 'Database $VR_D; Fcc_DBBEGIN($VR_D);', 'Database nulo ou nao inicializado'), ('celula', opened('sqlite')+'Fcc_DBINT(Fcc_DBQUERY($VR_D,"SELECT 1",NULL),1,0);', 'celula do resultado fora dos limites'), ('celula-nula', opened('sqlite')+'Fcc_DBTEXT(Fcc_DBQUERY($VR_D,"SELECT NULL",NULL),0,0);', 'celula do resultado e NULL'), ('celula-tipo', opened('sqlite')+'Fcc_DBINT(Fcc_DBQUERY($VR_D,"SELECT \'a\'",NULL),0,0);', 'celula do resultado nao e inteira'), ('parametros', opened('sqlite')+'Fcc_DBEXEC($VR_D,"SELECT 1",Fcc_JSONOBJECT());', 'Json do tipo object, esperado array'), ('comando-sql', opened('sqlite')+'Fcc_DBCOMMAND($VR_D,Fcc_JSONOBJECT());', 'Fcc_DBCOMMAND atende MongoDB e Redis')]:
        stops('rejeita-'+name, code, err)
    case('LIB423', 'senha-incorreta-sem-vazar', 'Str $VR_C=Fcc_ENV("AKD_PG_ERRADO"); Psh >> (Fcc_DBOPEN("postgresql",$VR_C,3000)==NULL) >> (Fcc_STRFIND(Fcc_DBERR(),"authentication failed",0)>=0) >> (Fcc_STRFIND(Fcc_DBERR(),"errada",0)>=0);', lib='CALL_LIB AKDB;\nCALL_LIB AKSYS;\nCALL_LIB AKSTR;\n', expected='110')


def network(case):
    body, show, close, near, stops, rejects = forms(case, 424, 'AKNET AKJSON AKSYS AKSTR AKCONVERT')
    for name, host in [('ipv4', '127.0.0.1'), ('ipv6', '::1')]:
        shown = '[::1]' if ':' in host else host
        if name == 'ipv6' and not os.path.exists('/proc/net/if_inet6'):
            # The kernel of this machine has no IPv6: what remains is the diagnostic.
            for kind, call in [('tcp', 'Fcc_TCPLISTEN'), ('udp', 'Fcc_UDPOPEN')]:
                body(f'{kind}-ipv6', f'Psh >> ({call}("::1",0,100)==NULL) >> Fcc_NETERR();', '1Address family not supported by protocol')
            continue
        body('tcp-'+name, f'Socket $VR_S=Fcc_TCPLISTEN("{host}",0,3000); IF !($VR_S!=NULL) :: Psh >> Fcc_NETERR(); ret 9; ::EIF Int $VR_P=Fcc_NETPORT($VR_S); Socket $VR_C=Fcc_TCPCONNECT("{host}",$VR_P,3000); IF !($VR_C!=NULL) :: Psh >> Fcc_NETERR(); ret 9; ::EIF Socket $VR_A=Fcc_TCPACCEPT($VR_S); Psh >> Fcc_NETSEND($VR_C,Fcc_JSONTEXT(Fcc_JSONPARSE("\\"olá\\\\r\\\\nresto\\""))) >> Fcc_NETRECVLINE($VR_A,100) >> Fcc_NETRECV($VR_A,100) >> Fcc_NETSEND($VR_A,"😀") >> Fcc_NETRECV($VR_C,4) >> (Fcc_NETPEER($VR_C)=="{shown}:"+Str($VR_P)); Fcc_NETCLOSE($VR_A); Psh >> "[" >> Fcc_NETRECV($VR_C,10) >> "]" >> Fcc_NETEOF($VR_C) >> Fcc_NETERR();', '1oláresto1😀1[]1')
        body('udp-'+name, f'Socket $VR_A=Fcc_UDPOPEN("{host}",0,2000); Socket $VR_B=Fcc_UDPOPEN("{host}",0,200); Psh >> Fcc_UDPSEND($VR_B,"{host}",Fcc_NETPORT($VR_A),"ação") >> Fcc_UDPRECV($VR_A) >> (Fcc_NETPEER($VR_A)=="{shown}:"+Str(Fcc_NETPORT($VR_B))) >> Fcc_UDPSEND($VR_A,"{host}",Fcc_NETPORT($VR_B),"") >> "[" >> Fcc_UDPRECV($VR_B) >> "]" >> Fcc_NETERR() >> Fcc_UDPRECV($VR_B) >> Fcc_NETERR();', '1ação11[]tempo limite excedido')
    echo = 'Socket $VR_C=Fcc_TCPCONNECT("localhost",Fcc_PARSEINT(Fcc_ENV("AKD_ECO"),10),1000); IF !($VR_C!=NULL) :: Psh >> Fcc_NETERR(); ret 9; ::EIF '
    body('caractere-em-partes', echo+'Fcc_NETSEND($VR_C,"partes\\n"); Psh >> Fcc_NETRECV($VR_C,100) >> "|" >> Fcc_NETRECV($VR_C,100);', 'a|€\n')
    body('conteudo-invalido', echo+'Fcc_NETSEND($VR_C,"nul\\n"); Psh >> Fcc_NETRECV($VR_C,100) >> Fcc_NETERR(); Int $VR_B[8]; Psh >> Fcc_NETRECVBYTES($VR_C,$VR_B) >> $VR_B[0] >> $VR_B[1] >> $VR_B[2] >> Fcc_NETSEND($VR_C,"incompleto\\n") >> Fcc_NETRECV($VR_C,100) >> Fcc_NETERR();', 'os dados tem byte NUL: use Fcc_NETRECVBYTES4970981conexao encerrada no meio de um caractere')
    body('bytes', echo+'Int $VR_B[4]={0,255,98,10}; Psh >> Fcc_NETSENDBYTES($VR_C,$VR_B,4); Int $VR_R[4]; Int $VR_N=Fcc_NETRECVBYTES($VR_C,$VR_R); Psh >> $VR_N >> " " >> $VR_R[0] >> " " >> $VR_R[1] >> " " >> $VR_R[3];', '14 0 255 10')
    body('grande-volume', echo+'Str $VR_S=Fcc_STRREPEAT("x",500000)+"\\n"; Fcc_NETSEND($VR_C,$VR_S); Psh >> Fcc_STRLEN(Fcc_NETRECVLINE($VR_C,600000)); Fcc_NETSEND($VR_C,$VR_S); Psh >> Fcc_STRLEN(Fcc_NETRECVLINE($VR_C,1000)) >> Fcc_NETERR();', '5000000linha acima do limite')
    body('tempo-limite', echo+'Fcc_NETTIMEOUT($VR_C,100); Fcc_NETSEND($VR_C,"silencio\\n"); Psh >> Fcc_NETRECVLINE($VR_C,100) >> Fcc_NETERR() >> Fcc_NETEOF($VR_C); Socket $VR_S=Fcc_TCPLISTEN("127.0.0.1",0,50); Psh >> (Fcc_TCPACCEPT($VR_S)==NULL) >> Fcc_NETERR();', 'tempo limite excedido01tempo limite excedido')
    body('conexao-recusada', 'Psh >> (Fcc_TCPCONNECT("127.0.0.1",1,500)==NULL) >> Fcc_NETERR() >> (Fcc_DNSLOOKUP("nao.existe.invalid")==NULL) >> (Fcc_NETERR()!=""); Socket $VR_S=Fcc_TCPLISTEN("127.0.0.1",0,50); Psh >> (Fcc_TCPLISTEN("127.0.0.1",Fcc_NETPORT($VR_S),50)==NULL) >> Fcc_NETERR();', '1Connection refused111Address already in use')
    body('enderecos', 'StrList $VR_L=Fcc_DNSLOOKUP("127.0.0.1"); Psh >> Fcc_LISTLEN($VR_L) >> Fcc_LISTGET($VR_L,0) >> (Fcc_LISTLEN(Fcc_DNSLOOKUP("localhost"))>0) >> Fcc_LISTGET(Fcc_DNSLOOKUP("::1"),0);', '1127.0.0.11::1')
    show('validacao-de-ip', *[(f'Fcc_ISIPV4("{x}")', v) for x, v in [('1.2.3.4', 1), ('256.1.1.1', 0), ('1.2.3', 0), ('::1', 0), ('', 0)]], *[(f'Fcc_ISIPV6("{x}")', v) for x, v in [('::1', 1), ('fe80::1:2', 1), ('1.2.3.4', 0), ('::g', 0)]])
    body('conexao-encerrada-pelo-outro', echo+'Fcc_NETSEND($VR_C,"fim\\n"); Psh >> Fcc_NETRECV($VR_C,10) >> Fcc_NETEOF($VR_C); Int $VR_I; Bool $VR_K=TRUE; FOR $VR_I=0; $VR_I<50 && $VR_K; $VR_I++ :: $VR_K=Fcc_NETSEND($VR_C,Fcc_STRREPEAT("x",100000)); ::EFOR Psh >> $VR_K;', '10')

    web = 'Str $VR_U=Fcc_ENV("AKD_HTTP"); HttpResponse $VR_R; '
    for method in ['GET', 'POST', 'PUT', 'PATCH', 'DELETE']:
        sent = '' if method == 'GET' else '{"a":"ção"}'
        body('http-'+method.lower(), web+f'$VR_R=Fcc_HTTPREQUEST("{method}",$VR_U+"/echo?q="+Fcc_URLENCODE("a b&ç"),Fcc_JSONPARSE("{{\\"X-Teste\\":\\"valor\\",\\"Content-Type\\":\\"application/json\\"}}"),{text(sent)},3000); IF !($VR_R!=NULL) :: Psh >> Fcc_NETERR(); ret 9; ::EIF Psh >> Fcc_HTTPSTATUS($VR_R) >> Fcc_HTTPHEADER($VR_R,"content-type") >> "[" >> Fcc_HTTPHEADER($VR_R,"X-ECO") >> Fcc_HTTPHEADER($VR_R,"nada") >> "]" >> Fcc_JSONSTR(Fcc_HTTPJSON($VR_R));', '200application/json[sim]'+json.dumps({'method': method, 'path': '/echo?q=a%20b%26%C3%A7', 'x': 'valor', 'type': 'application/json', 'body': sent}, ensure_ascii=False, separators=(',', ':')))
    body('http-codigos', web+'$VR_R=Fcc_HTTPGET($VR_U+"/status/503",3000); Psh >> Fcc_HTTPSTATUS($VR_R) >> Fcc_HTTPBODY($VR_R) >> (Fcc_HTTPJSON($VR_R)==NULL) >> (Fcc_NETERR()!="") >> Fcc_HTTPSTATUS(Fcc_HTTPGET($VR_U+"/nada",3000)) >> Fcc_HTTPSIZE(Fcc_HTTPREQUEST("HEAD",$VR_U+"/grande",NULL,"",3000));', '503erro114040')
    body('http-redirecionamento', web+'$VR_R=Fcc_HTTPGET($VR_U+"/desvio",3000); Psh >> Fcc_HTTPSTATUS($VR_R) >> Fcc_HTTPHEADER($VR_R,"Location"); Fcc_HTTPREDIRECTS(2); $VR_R=Fcc_HTTPGET($VR_U+"/desvio",3000); Psh >> Fcc_HTTPSTATUS($VR_R) >> "[" >> Fcc_HTTPHEADER($VR_R,"Location") >> "]" >> (Fcc_HTTPGET($VR_U+"/arquivo",3000)==NULL);', '302/echo200[]1')
    body('http-limites', web+'Fcc_HTTPLIMIT(1000); Psh >> (Fcc_HTTPGET($VR_U+"/grande",3000)==NULL) >> Fcc_NETERR(); Fcc_HTTPLIMIT(400000); Psh >> Fcc_HTTPSIZE(Fcc_HTTPGET($VR_U+"/grande",3000)) >> (Fcc_HTTPGET($VR_U+"/lento",200)==NULL) >> Fcc_NETERR();', '1resposta acima do limite de 1000 bytes3000001tempo limite excedido')
    body('http-binario', web+'$VR_R=Fcc_HTTPGET($VR_U+"/binario",3000); Psh >> Fcc_HTTPSIZE($VR_R) >> Fcc_HTTPSAVE($VR_R,"b.bin") >> Fcc_HTTPSAVE($VR_R,"/nao/existe");', '25610', after={'b.bin': bytes(range(256))})
    body('http-falhas', web+' '.join(f'Psh >> (Fcc_HTTPGET({u},1000)==NULL) >> (Fcc_NETERR()!="");' for u in ['$VR_U+"/corte"', '"file:///etc/hostname"', '"ftp://127.0.0.1/"', '"http://127.0.0.1:1/"', '"http://"', '""']), '11'*6)
    body('https-certificado-valido', 'Fcc_HTTPCA(Fcc_ENV("AKD_CA")); HttpResponse $VR_R=Fcc_HTTPREQUEST("POST",Fcc_ENV("AKD_HTTPS")+"/echo",NULL,"seguro",5000); IF !($VR_R!=NULL) :: Psh >> Fcc_NETERR(); ret 9; ::EIF Psh >> Fcc_HTTPSTATUS($VR_R) >> Fcc_JSONTEXT(Fcc_JSONGET(Fcc_HTTPJSON($VR_R),"body"));', '200seguro')
    body('https-recusa-certificados', 'Str $VR_U=Fcc_ENV("AKD_HTTPS"); Psh >> (Fcc_HTTPGET($VR_U+"/echo",5000)==NULL) >> (Fcc_STRFIND(Fcc_LOWER(Fcc_NETERR()),"certificate",0)>=0); Fcc_HTTPCA(Fcc_ENV("AKD_CA_OUTRA")); Psh >> (Fcc_HTTPGET($VR_U+"/echo",5000)==NULL); Fcc_HTTPCA(Fcc_ENV("AKD_CA")); Psh >> (Fcc_HTTPGET(Fcc_ENV("AKD_HTTPS_NOME")+"/echo",5000)==NULL) >> (Fcc_STRFIND(Fcc_NETERR(),"localhost",0)>=0); Fcc_HTTPCA("/nao/existe.pem"); Psh >> (Fcc_HTTPGET($VR_U+"/echo",5000)==NULL);', '111111')
    body('coleta', web+'Int $VR_I; Int $VR_N=0; FOR $VR_I=0; $VR_I<150; $VR_I++ :: $VR_N=$VR_N+Fcc_HTTPSIZE(Fcc_HTTPGET($VR_U+"/grande",3000)); Socket $VR_S=Fcc_TCPLISTEN("127.0.0.1",0,50); ::EFOR Psh >> $VR_N;', str(150*300000))
    show('codificacao-de-url', ('Fcc_URLENCODE("")', ''), ('Fcc_URLENCODE("aZ-_.~/?=ç")', 'aZ-_.~%2F%3F%3D%C3%A7'))
    for name, code, err in [('metodo', 'Fcc_HTTPREQUEST("TRACE","http://x",NULL,"",1);', 'metodo HTTP'), ('cabecalho', 'Fcc_HTTPREQUEST("GET","http://x",Fcc_JSONPARSE("{\\"a\\":\\"b\\\\r\\\\nc: d\\"}"),"",1);', 'cabecalho HTTP invalido'), ('porta', 'Fcc_TCPCONNECT("127.0.0.1",65536,1);', 'porta fora dos limites'), ('tempo', 'Fcc_TCPCONNECT("127.0.0.1",1,0);', 'tempo limite entre'), ('fechado', 'Socket $VR_S=Fcc_TCPLISTEN("127.0.0.1",0,50); Fcc_NETCLOSE($VR_S); Fcc_NETCLOSE($VR_S); Fcc_TCPACCEPT($VR_S);', 'Socket fechado'), ('servidor-como-conexao', 'Fcc_NETSEND(Fcc_TCPLISTEN("127.0.0.1",0,50),"a");', 'operacao requer uma conexao TCP'), ('udp-como-tcp', 'Fcc_NETSEND(Fcc_UDPOPEN("127.0.0.1",0,50),"a");', 'operacao requer uma conexao TCP'), ('byte', echo+'Int $VR_B[1]={256}; Fcc_NETSENDBYTES($VR_C,$VR_B,1);', 'byte fora de 0 a 255'), ('corpo-binario', web+'Fcc_HTTPBODY(Fcc_HTTPGET($VR_U+"/binario",3000));', 'o corpo HTTP tem byte NUL')]:
        stops('rejeita-'+name, code, err)


def crypto(case):
    body, show, close, near, stops, rejects = forms(case, 425, 'AKCRYPTO')
    texts = ['', 'abc', 'abcdbcdecdefdefgefghfghighijhijkijkljklmklmnlmnomnopnopq', 'ação']
    show('resumos-fips-180', *[(f'Fcc_{n}({text(t)})', getattr(hashlib, n.lower())(t.encode()).hexdigest()) for n in ['SHA256', 'SHA512'] for t in texts], ('Fcc_SHA256("abc")', 'ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad'), ('Fcc_SHA256HEX("00FF")', hashlib.sha256(b'\0\xff').hexdigest()))
    data = bytes(range(256))*50
    body('integridade-de-arquivo', 'Psh >> Fcc_SHA256FILE("a.bin") >> "[" >> Fcc_SHA256FILE("nada") >> "]" >> Fcc_CRYPTOERR();', hashlib.sha256(data).hexdigest()+'[]nada: No such file or directory', files={'a.bin': data})
    # RFC 4231, cases 1, 2 and 6.
    mac = [('0b'*20, 'Hi There', 'b0344c61d8db38535ca8afceaf0bf12b881dc200c9833da726e9376c2e32cff7'), ('4a656665', 'what do ya want for nothing?', '5bdcc146bf60754e6a042426089575c75a003f089d2739839dec58b964ec3843'), ('aa'*131, 'Test Using Larger Than Block-Size Key - Hash Key First', '60e431591ee0b67f0d8a26aacbf5b77f8e0bc6213728c5140546040f0ee37f54')]
    show('hmac-rfc-4231', *[(f'Fcc_HMACSHA256("{k}",{text(t)})', v) for k, t, v in mac], *[(f'Fcc_HMACSHA512("{k}",{text(t)})', hmac.new(bytes.fromhex(k), t.encode(), 'sha512').hexdigest()) for k, t, _ in mac])
    # RFC 7914 (PBKDF2 and scrypt) and the first case of RFC 5869 through Python.
    show('derivacao-rfc-7914', ('Fcc_PBKDF2("passwd","73616c74",1,64)', '55ac046e56e3089fec1691c22544b605f94185216dde0465e68b9d57c20dacbc49ca9cccf179b645991664b39d77ef317c71b845b1e30bd509112041d3a19783'), ('Fcc_PBKDF2("Password","4e61436c",80000,64)', '4ddcd8f60b98be21830cee5ef22701f9641a4418d04c0414aeff08876b34ab56a1d425a1225833549adb841b51c9b3176a272bdebba1d078478f62b397f33c8d'),
         ('Fcc_SCRYPT("","",16,1,1,64)', '77d6576238657b203b19ca42c18a0497f16b4844e3074ae8dfdffa3fede21442fcd0069ded0948f8326a753a0fc81f17e8d3e0fb2e0d3628cf35e20c38d18906'), ('Fcc_SCRYPT("password","4e61436c",1024,8,16,64)', 'fdbabe1c9d3472007856e7190d01e9fe7c6ad7cbc8237830e77376634b3731622eaf30d92e22a3886ff109279d9830dac727afb94a83ee6d8360cbdfa2cc0640'))
    def hkdf(key, salt, info, n):
        prk = hmac.new(salt or bytes(32), key, 'sha256').digest(); out = last = b''; i = 1
        while len(out) < n: last = hmac.new(prk, last+info+bytes([i]), 'sha256').digest(); out += last; i += 1
        return out[:n].hex()
    assert hkdf(b'\x0b'*22, b'', b'', 42) == '8da4e775a563c18f715f802a063c5a31b8a11f5c5ee1879ec3454e5f3c738d2d9d201395faa4b61a96c8'  # RFC 5869, case 3
    show('hkdf-rfc-5869', (f'Fcc_HKDF("{"0b"*22}","","",42)', hkdf(b'\x0b'*22, b'', b'', 42)), ('Fcc_HKDF("0102","aabb","contexto",100)', hkdf(b'\1\2', b'\xaa\xbb', b'contexto', 100)))
    key = 'feffe9928665731c6d6a8f9467308308'
    # Published GCM vectors: nonce, data and tag side by side. AES-256, all zeros
    # has a NUL plaintext, so only the authentication is checked.
    zero = '00'*12+'cea7403d4d606b6e074ec5d3baf39d18'+'d0d1c8a799996bf0265b98b5d48ab919'
    empty = '00'*12+'58e2fccefa7e3061367f1d57a4e7455a'
    show('aes-gcm-vetores', (f'Fcc_AESVERIFY("{"00"*16}","{empty}","")', 1), (f'"["+Fcc_AESDECRYPT("{"00"*16}","{empty}","")+"]"', '[]'), (f'Fcc_AESVERIFY("{"00"*32}","{zero[:-1]}8","")', 0), (f'Fcc_AESVERIFY("{"00"*32}","{zero}","")', 0), ('Fcc_CRYPTOERR()', 'o conteudo tem byte NUL e nao cabe em Str'))
    body('aes-gcm-ida-e-volta', f'Str $VR_K="{key}"; Str $VR_C=Fcc_AESENCRYPT($VR_K,"segredo ação","ctx"); Str $VR_D=Fcc_AESENCRYPT($VR_K+$VR_K,"","") ; Psh >> Fcc_AESDECRYPT($VR_K,$VR_C,"ctx") >> ($VR_C!=Fcc_AESENCRYPT($VR_K,"segredo ação","ctx")) >> Fcc_AESVERIFY($VR_K+$VR_K,$VR_D,"") >> Fcc_AESVERIFY($VR_K,$VR_C,"outro") >> Fcc_AESVERIFY("{"00"*16}",$VR_C,"ctx") >> Fcc_AESVERIFY($VR_K,$VR_C+"00","ctx") >> Fcc_AESVERIFY($VR_K,"zz","") >> Fcc_CRYPTOERR();', 'segredo ação110000texto cifrado malformado')
    case('LIB425', 'aleatorio', 'Str $VR_A=Fcc_RANDOMHEX(32); Psh >> Fcc_STRLEN($VR_A) >> ($VR_A!=Fcc_RANDOMHEX(32)) >> Fcc_STRLEN(Fcc_RANDOMHEX(1024));', lib='CALL_LIB AKCRYPTO;\nCALL_LIB AKSTR;\n', expected='6412048')
    show('comparacao', ('Fcc_HASHEQUAL("abc","abc")', 1), ('Fcc_HASHEQUAL("abc","abd")', 0), ('Fcc_HASHEQUAL("abc","ab")', 0))
    for name, code, err in [('adulterado', f'Str $VR_C=Fcc_AESENCRYPT("{key}","a",""); Psh >> Fcc_AESDECRYPT("{key}",$VR_C,"x");', 'autenticacao falhou'), ('chave-curta', 'Fcc_AESENCRYPT("00","a","");', 'chave AES de 16 ou 32 bytes'), ('hexadecimal', 'Fcc_HMACSHA256("0g","a");', 'texto hexadecimal'), ('chave-vazia', 'Fcc_HMACSHA256("","a");', 'chave vazia'), ('tamanho', 'Fcc_RANDOMHEX(0);', 'quantidade de bytes entre 1 e 1024'), ('iteracoes', 'Fcc_PBKDF2("a","00",0,32);', 'iteracoes entre 1'), ('scrypt', 'Fcc_SCRYPT("a","00",3,1,1,32);', 'parametros scrypt invalidos'), ('scrypt-memoria', 'Fcc_SCRYPT("a","00",16777216,8,1,32);', 'scrypt acima de 256 MiB')]:
        stops('rejeita-'+name, code, err)


def system(case):
    body, show, close, near, stops, rejects = forms(case, 426, 'AKSYS AKSTR')
    u = os.uname()
    show('sistema', ('Fcc_OSNAME()', u.sysname), ('Fcc_OSVERSION()', u.release), ('Fcc_OSARCH()', u.machine), ('Fcc_HOSTNAME()', u.nodename), ('Fcc_CPUCOUNT()', os.sysconf('SC_NPROCESSORS_ONLN')), ('Fcc_PAGESIZE()', os.sysconf('SC_PAGESIZE')), ('Fcc_USERID()', os.getuid()))
    show('recursos', *[(e, 1) for e in ['Fcc_MEMTOTAL()>Fcc_MEMFREE()', 'Fcc_MEMFREE()>0', 'Fcc_MEMUSED()>0 && Fcc_MEMUSED()<100000000', 'Fcc_DISKFREE("/")>=0', 'Fcc_DISKFREE("/nao/existe")==-1', 'Fcc_UPTIME()>0', 'Fcc_CPUTIME()>0', 'Fcc_PID()>0 && Fcc_PID()!=Fcc_PARENTPID()']], ('Fcc_SYSERR()', 'No such file or directory'))
    body('ambiente', 'Psh >> Fcc_HASENV("PATH") >> Fcc_HASENV("AKD_NADA") >> "[" >> Fcc_ENV("AKD_NADA") >> "]" >> Fcc_SETENV("AKD_NADA","ção=1") >> Fcc_ENV("AKD_NADA");', '10[]1ção=1')
    body('pasta', 'Str $VR_D=Fcc_CWD(); Psh >> Fcc_CHDIR("sub") >> (Fcc_CWD()==$VR_D+"/sub") >> Fcc_CHDIR("nada") >> Fcc_SYSERR() >> (Fcc_PROGRAMPATH()==$VR_D+"/case");', '110No such file or directory1', files={'sub/a': b''})
    body('sem-argumentos', 'Psh >> Fcc_ARGCOUNT();', '0')
    case('LIB426', 'argumentos', 'Int $VR_I; FOR $VR_I=0; $VR_I<Fcc_ARGCOUNT(); $VR_I++ :: Psh >> "[" >> Fcc_ARG($VR_I) >> "]"; ::EFOR', lib='CALL_LIB AKSYS;\n', argv=['um', '', 'ação  2', '--x=1'], expected='[um][][ação  2][--x=1]')
    for name, code, err in [('argumento', 'Fcc_ARG(0);', 'argumento do programa fora dos limites'), ('variavel', 'Fcc_SETENV("a=b","c");', 'nome de variavel de ambiente invalido')]:
        stops('rejeita-'+name, code, err)

    def absent(group, name, lib, code, start, file, package, files=None, after=''):
        """The program reports what is missing and goes on, or stops when the function has no failure value."""
        why = f'componente do sistema ausente: {file}; instale o pacote {package}'
        stop = lib in ('AKREGEX', 'AKCRYPTO')
        hidden(case, group, name, lib, code, start if stop else start+why+after, files or file, err=f'{lib}: {why}' if stop else None)
    absent(422, 'componente-ausente', 'AKREGEX', 'Psh >> "a"; Psh >> Fcc_REGEXTEST("a","a");', 'a', 'libpcre2-8.so.0', 'libpcre2-8-0')
    hidden(case, 422, 'componente-incompativel', 'AKREGEX', 'Fcc_REGEXTEST("a","a");', '', 'libpcre2-8.so.0', err='AKREGEX: versao incompativel de libpcre2-8.so.0: falta pcre2_', stub='int nada;\n')
    absent(425, 'componente-ausente', 'AKCRYPTO', 'Fcc_SHA256("a");', '', 'libcrypto.so.3', 'libssl3t64')
    absent(424, 'componente-ausente', 'AKNET', 'Psh >> (Fcc_HTTPGET("http://127.0.0.1:1/",100)==NULL) >> Fcc_NETERR(); Socket $VR_S=Fcc_TCPLISTEN("127.0.0.1",0,100); Psh >> ($VR_S!=NULL);', '1', 'libcurl.so.4', 'libcurl4t64', 'libcurl.so.4 libcurl-gnutls.so.4', '1')
    hiredis = 'libhiredis.so.1.1.0 libhiredis.so.1 libhiredis.so.1.0.0 libhiredis.so.1.2.0 libhiredis.so.1.3.0'
    for bank, where, file, package in [('sqlite', ':memory:', 'libsqlite3.so.0', 'libsqlite3-0'), ('postgresql', 'host=127.0.0.1', 'libpq.so.5', 'libpq5'), ('mysql', 'host=127.0.0.1', 'libmariadb.so.3', 'libmariadb3'),
                                       ('mongodb', 'mongodb://127.0.0.1/a', 'libmongoc-1.0.so.0', 'libmongoc-1.0-0t64'), ('redis', 'host=127.0.0.1', 'libhiredis.so.1.1.0', 'libhiredis1.1.0')]:
        absent(423, f'componente-ausente-{bank}', 'AKDB', f'Psh >> (Fcc_DBOPEN("{bank}","{where}",100)==NULL) >> Fcc_DBERR();', '1', file, package, hiredis if bank == 'redis' else file)
