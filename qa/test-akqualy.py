#!/usr/bin/env python3
"""AKQUALY acceptance tests: compile native programs and inspect actual reports."""
import os
import pathlib
import subprocess
import sys
import tempfile
import json
import xml.etree.ElementTree as ET

os.environ["AKDLANG_LANG"] = "C"
compiler = pathlib.Path(sys.argv[1]).resolve()
checks = 0
header = 'CALL_LIB AKQUALY;\n'
helpers = '''
Bool Fcc_PASS() :: Psh >> "T"; ret TRUE; ::EFcc
Bool Fcc_FAIL() :: Psh >> "F"; ret FALSE; ::EFcc
Bool Fcc_BEFORE() :: Psh >> "B"; ret TRUE; ::EFcc
Bool Fcc_BADBEFORE() :: Psh >> "b"; ret FALSE; ::EFcc
Bool Fcc_AFTER() :: Psh >> "A"; ret TRUE; ::EFcc
Bool Fcc_BADAFTER() :: Psh >> "a"; ret FALSE; ::EFcc
'''
init = 'Qualy $VR_Q=Fcc_SUITE("Suite");\n'

def check(condition, name):
    global checks
    if not condition:
        raise AssertionError(name)
    checks += 1
    print('PASS AKQUALY', name, flush=True)

def run(name, body, *, extra='', pre=header, rc=0, stdout=None, compile_bad=False, error=None, source=None):
    work = root / name
    work.mkdir()
    src = work / 'test.akdl'
    src.write_text(source if source is not None else pre + 'Int Fcc_MAIN() ::\n' + body + '\n::EFcc\n' + extra, encoding='utf-8')
    exe = work / 'test'
    build = subprocess.run([compiler, src, '-o', exe], cwd=work, capture_output=True, timeout=60, text=True)
    if compile_bad:
        check(build.returncode != 0 and (error is None or error in build.stderr), name + ': compiler rejects (' + build.stderr.strip().splitlines()[0] + ')')
        return work
    if build.returncode != 0:
        raise AssertionError(name + ': ' + build.stderr)
    result = subprocess.run([exe], cwd=work, capture_output=True, timeout=30, text=True)
    check(result.returncode == rc, name + ': exit ' + str(result.returncode))
    if stdout is not None:
        check(result.stdout == stdout, name + ': output ' + repr(result.stdout))
    if error:
        check(error in result.stderr, name + ': diagnostic')
    return work

with tempfile.TemporaryDirectory(prefix='akqualy-') as tmp:
    root = pathlib.Path(tmp)
    # Execute the exact published example, independently of the legacy
    # examples/bibliotecas fixture catalog. Validate both generated reports.
    example = pathlib.Path(__file__).resolve().parents[1] / 'examples/qualidade/akqualy.akdl'
    work = run('example', '', source=example.read_text(encoding='utf-8'), stdout='2/2\n')
    report = json.loads((work/'resultado.json').read_text(encoding='utf-8'))
    check((report['suite'], report['total'], report['passed'], report['failed'], report['skipped']) == ('Financeiro', 2, 2, 0, 0), 'example: JSON counters')
    xml = ET.parse(work/'junit.xml').getroot()
    check(xml.attrib['name'] == 'Financeiro' and [xml.attrib[k] for k in ('tests','failures','errors','skipped')] == ['2','0','0','0'], 'example: JUnit counters')
    run('assertions', '''
    ASSERT(Fcc_ASSERTEQUALINT(9007199254740993,9007199254740993));
    ASSERT(!Fcc_ASSERTEQUALINT(9007199254740993,9007199254740992));
    ASSERT(Fcc_ASSERTNOTEQUALINT(-1,1));
    ASSERT(!Fcc_ASSERTNOTEQUALINT(2,2));
    ASSERT(Fcc_ASSERTEQUALSTR("ação","ação"));
    ASSERT(!Fcc_ASSERTEQUALSTR("ação","acao"));
    ASSERT(Fcc_ASSERTNOTEQUALSTR("a","b"));
    ASSERT(!Fcc_ASSERTNOTEQUALSTR("a","a"));
    ASSERT(Fcc_ASSERTTRUE(TRUE));
    ASSERT(!Fcc_ASSERTTRUE(FALSE));
    ASSERT(Fcc_ASSERTFALSE(FALSE));
    ASSERT(!Fcc_ASSERTFALSE(TRUE));
    ASSERT(Fcc_ASSERTNEAR(2.0,2.125,0.125));
    ASSERT(!Fcc_ASSERTNEAR(2.0,2.125,0.0625));
    ASSERT(!Fcc_ASSERTNEAR(2.0,2.0,-1.0));
    ASSERT(Fcc_ASSERTNEAR(2.0,2.0,0.0));
    ASSERT(Fcc_ASSERTCONTAINS("ação e café","café"));
    ASSERT(!Fcc_ASSERTCONTAINS("abc","ABC"));
    ret 0;
    ''')
    run('counts', init + '''
    Qualy $VR_R=Fcc_SUITE("Outra");
    Qualy $VR_A=$VR_Q;
    ASSERT(Fcc_TESTEXIT($VR_Q)==1);
    Fcc_SKIP($VR_A,"pending","reason");
    ASSERT(Fcc_TESTEXIT($VR_Q)==1);
    ASSERT(Fcc_CHECK($VR_A,"pass",TRUE,"unused"));
    ASSERT(Fcc_TESTEXIT($VR_Q)==0);
    ASSERT(!Fcc_CHECK($VR_Q,"fail",FALSE,"expected"));
    ASSERT(Fcc_TESTCOUNT($VR_Q)==3);
    ASSERT(Fcc_TESTPASSED($VR_Q)==1);
    ASSERT(Fcc_TESTFAILED($VR_Q)==1);
    ASSERT(Fcc_TESTSKIPPED($VR_Q)==1);
    ASSERT(Fcc_TESTCOUNT($VR_R)==0);
    ASSERT(Fcc_TESTDURATION($VR_Q)==0);
    ret Fcc_TESTEXIT($VR_Q);
    ''', rc=1)
    work = run('hooks', init + '''
    ASSERT(Fcc_TESTWITH($VR_Q,"success",Fcc_BEFORE,Fcc_PASS,Fcc_AFTER));
    ASSERT(!Fcc_TESTWITH($VR_Q,"before",Fcc_BADBEFORE,Fcc_PASS,Fcc_AFTER));
    ASSERT(!Fcc_TESTWITH($VR_Q,"after",Fcc_BEFORE,Fcc_PASS,Fcc_BADAFTER));
    ASSERT(!Fcc_TESTWITH($VR_Q,"body",Fcc_BEFORE,Fcc_FAIL,Fcc_AFTER));
    ASSERT(!Fcc_TESTWITH($VR_Q,"both",Fcc_BADBEFORE,Fcc_PASS,Fcc_BADAFTER));
    ASSERT(!Fcc_TESTWITH($VR_Q,"body-after",Fcc_BEFORE,Fcc_FAIL,Fcc_BADAFTER));
    ASSERT(Fcc_REPORTJSON($VR_Q,"out.json"));
    ret Fcc_TESTEXIT($VR_Q);
    ''', extra=helpers, rc=1, stdout='BTAbABTaBFAbaBFa')
    report = json.loads((work/'out.json').read_text())
    check([x['reason'] for x in report['cases']] == ['', 'before_false','after_false','callback_false','before_and_after_false','test_and_after_false'], 'hooks: reasons')
    work = run('reports', r'''
    Qualy $VR_Q=Fcc_SUITE("A & <B> café");
    Fcc_TEST($VR_Q,"ok",Fcc_PASS);
    Fcc_CHECK($VR_Q,"erro & <x>",FALSE,"café & <produto>");
    Fcc_SKIP($VR_Q,"skip","motivo & outro");
    ASSERT(!Fcc_REPORTJSON($VR_Q,"missing/out.json"));
    ASSERT(Fcc_QUALYERR()!="");
    ASSERT(Fcc_REPORTJSON($VR_Q,"out.json"));
    ASSERT(Fcc_QUALYERR()=="");
    ASSERT(Fcc_REPORTJSON($VR_Q,"out.json"));
    ASSERT(Fcc_REPORTJUNIT($VR_Q,"out.xml"));
    ret Fcc_TESTEXIT($VR_Q);
    ''', rc=1, extra=helpers, stdout='T')
    report = json.loads((work/'out.json').read_text())
    xml = ET.parse(work/'out.xml').getroot()
    check((report['suite'],report['total'],report['passed'],report['failed'],report['skipped']) == ('A & <B> café',3,1,1,1), 'JSON counters')
    check([x['status'] for x in report['cases']] == ['passed','failed','skipped'], 'JSON statuses')
    check(report['duration_ns'] == sum(x['duration_ns'] for x in report['cases']), 'JSON duration')
    check(xml.attrib['name'] == report['suite'] and [xml.attrib[k] for k in ('tests','failures','errors','skipped')] == ['3','1','0','1'], 'JUnit suite')
    check(xml[1].attrib['name'] == 'erro & <x>' and xml[1].find('failure').attrib['message'] == 'café & <produto>' and xml[2].find('skipped').attrib['message'] == 'motivo & outro', 'JUnit escapes')
    run('forward', init + 'ASSERT(Fcc_FORWARD($VR_Q,Fcc_PASS)); ret Fcc_TESTEXIT($VR_Q);',
        pre=header+'FBACK Bool Teste();\n', extra=helpers+'Bool Fcc_FORWARD(Qualy $VR_Q, Teste $VR_F) :: ret Fcc_TEST($VR_Q,"forward",$VR_F); ::EFcc', stdout='T')
    run('duplicate', init+'Fcc_CHECK($VR_Q,"x",TRUE,""); Fcc_SKIP($VR_Q,"x","reason"); ret 0;', rc=2, error='duplicado')
    run('empty', 'Qualy $VR_Q=Fcc_SUITE(""); ret 0;', rc=2, error='texto invalido')
    run('skip-empty', init+'Fcc_SKIP($VR_Q,"case",""); ret 0;', rc=2, error='texto invalido')
    run('long-name', 'Qualy $VR_Q=Fcc_SUITE("'+'a'*257+'"); ret 0;', rc=2, error='texto invalido')
    run('long-reason', init+'Fcc_CHECK($VR_Q,"case",FALSE,"'+'a'*1025+'"); ret 0;', rc=2, error='texto invalido')
    run('bad-callback', init+'Fcc_TEST($VR_Q,"x",Fcc_WRONG); ret 0;', extra='Int Fcc_WRONG() :: ret 1; ::EFcc', compile_bad=True)
    run('no-import', 'Qualy $VR_Q=Fcc_SUITE("x"); ret 0;', pre='', compile_bad=True)
    run('capacity', init+'''
    Int $VR_I;
    FOR $VR_I=0; $VR_I<1024; $VR_I++ ::
      Fcc_TEST($VR_Q,"case"+Str($VR_I),Fcc_ALLOC);
    ::EFOR
    ASSERT(Fcc_TESTCOUNT($VR_Q)==1024);
    ASSERT(Fcc_TESTPASSED($VR_Q)==1024);
    Fcc_CHECK($VR_Q,"overflow",TRUE,"");
    ret 0;
    ''', extra='Bool Fcc_ALLOC() :: Str $VR_S="a"+"b"; ret $VR_S=="ab"; ::EFcc', rc=2, error='limite de casos')
print(f'AKQUALY: {checks}/{checks} verificações aprovadas')
