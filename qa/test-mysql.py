#!/usr/bin/env python3
"""Runs the AKDB cases of the suite on Oracle's own MySQL, in a container.
Usage: test-mysql.py COMPILER [IMAGE]. The suite itself uses MariaDB."""
import concurrent.futures as cf
import os
import pathlib
import subprocess
import sys
import tempfile

compiler = os.path.abspath(sys.argv[1])
os.environ['AKD_MYSQL_IMAGEM'] = image = sys.argv[2] if len(sys.argv) > 2 else 'mysql:8.4'
os.environ['AKDLANG_LANG'] = 'C'
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent/'bibliotecas'))
import rede  # noqa: E402
import servidores  # noqa: E402

cases = []
rede.databases(lambda cat, name, body=None, **kw: cases.append((name, body, kw)))
cases = [c for c in cases if 'AKD_MYSQL' in (c[2].get('source') or c[1])]
# The same cases again under the name "mysql", which is another entry of AKDB.
same = lambda v: v.replace('Fcc_DBOPEN("mariadb"', 'Fcc_DBOPEN("mysql"') if v else v
cases += [(n + ' (mysql)', same(b), {**kw, 'source': same(kw.get('source'))}) for n, b, kw in cases]
IDENTITY = '''CALL_LIB AKDB;
CALL_LIB AKSYS;
Int Fcc_MAIN() ::
    Database $VR_D = Fcc_DBOPEN("mysql", Fcc_ENV("AKD_MYSQL"), 5000);
    IF $VR_D == NULL ::
        Psh >> Fcc_DBERR();
        ret 9;
    ::EIF
    DbResult $VR_Q = Fcc_DBQUERY($VR_D, "SELECT VERSION(), @@version_comment", NULL);
    Psh >> Fcc_DBTEXT($VR_Q, 0, 0) >> "|" >> Fcc_DBTEXT($VR_Q, 0, 1) >> "|";
    $VR_Q = Fcc_DBQUERY($VR_D, "SHOW CREATE USER CURRENT_USER()", NULL);
    Psh >> Fcc_DBTEXT($VR_Q, 0, 0);
    ret 0;
::EFcc
'''


def execute(source):
    with tempfile.TemporaryDirectory() as d:
        (pathlib.Path(d)/'p.akdl').write_text(source)
        p = subprocess.run([compiler, 'p.akdl', '-o', 'p'], cwd=d, capture_output=True, text=True)
        if p.returncode:
            return p.returncode, p.stderr
        p = subprocess.run(['./p'], cwd=d, capture_output=True, text=True, env=servidores.environment(source), timeout=30)
        return p.returncode, p.stdout if p.returncode != 2 else p.stderr


def program(body, kw):
    return kw.get('source') or kw.get('lib', '') + 'Int Fcc_MAIN() ::\n' + kw.get('extra', '') + body + '\nret 0;\n::EFcc\n'


def verify(c):
    name, body, kw = c
    code, out = execute(program(body, kw))
    good = code == kw.get('rc', 0) and (out == kw['expected'] if kw.get('expected') is not None else str(kw.get('err')) in out)
    return good, f'{"PASS" if good else "FAIL"} MYSQL {name}' + ('' if good else f'\n codigo {code}, obtido {out!r}, esperado {kw.get("expected")!r}')


code, out = execute(IDENTITY)
version, comment, user = (out.split('|', 2) + ['', ''])[:3]
print('servidor:', version, comment)
results = [(code == 0 and comment.startswith('MySQL Community Server'), 'servidor da Oracle'),
           ('caching_sha2_password' in user, 'autenticacao caching_sha2_password')]
results = [(g, f'{"PASS" if g else "FAIL"} MYSQL {t}') for g, t in results]
# In sequence: the cases share tables of the same name.
results += [verify(c) for c in cases]
print('\n'.join(t for _, t in results))
good = sum(g for g, _ in results)
print(f'RESULTADO MYSQL {good}/{len(results)}, imagem {image}')
sys.exit(good != len(results))
