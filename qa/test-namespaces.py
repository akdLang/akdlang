#!/usr/bin/env python3
"""Independent NS-01 gate; run in normal mode and with AKDLANG_GC_STRESS=1."""
import argparse
import json
import os
from pathlib import Path
import runpy
import subprocess
import sys
import tempfile
import xml.etree.ElementTree as ET

parser = argparse.ArgumentParser()
parser.add_argument('compiler')
parser.add_argument('--report', type=Path)
args = parser.parse_args()
compiler = str(Path(args.compiler).resolve())
env = os.environ | {'AKDLANG_LANG': 'C', 'LC_ALL': 'C'}
cases, results = [], []
def case(cat, name, **kw):
    cases.append((cat, name, kw))
runpy.run_path(str(Path(__file__).with_name('namespaces.py')))['register'](case)

def execute(command, cwd, environment=env, stdin=''):
    return subprocess.run(command, cwd=cwd, env=environment, input=stdin,
                          capture_output=True, text=True, timeout=30)
def record(name, passed, details):
    results.append({'name': name, 'passed': bool(passed), **details})
    print(('PASS' if passed else 'FAIL') + ': NS01/' + name)
    if not passed: print(json.dumps(details, ensure_ascii=False))

for cat, name, c in cases:
    with tempfile.TemporaryDirectory(prefix='akd-ns-') as td:
        directory = Path(td)
        src, exe = directory/'case.akdl', directory/'program'
        src.write_text(c['source'], encoding='utf-8')
        for filename, content in (c.get('files') or {}).items():
            dest = directory / filename
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_bytes(content)
        build = execute([compiler, str(src), '-o', str(exe)], directory)
        details = {'source': c['source'], 'files': {k:v.decode() for k,v in (c.get('files') or {}).items()},
                   'expected': c.get('expected'), 'expected_error': c.get('err'),
                   'compile_code': build.returncode, 'compile_stdout': build.stdout, 'compile_stderr': build.stderr}
        if c.get('compile_error'):
            passed = build.returncode == 1 and not exe.exists() and c['err'] in build.stderr
        elif build.returncode == 0:
            run = execute([str(exe)], directory)
            details.update(run_code=run.returncode, stdout=run.stdout, stderr=run.stderr)
            passed = run.returncode == c.get('rc', 0) and run.stdout == c['expected'] and not run.stderr
        else:
            passed = False
        record(name, passed, details)

with tempfile.TemporaryDirectory(prefix='akd-ns-diag-') as td:
    directory = Path(td)
    src = directory/'case.akdl'
    src.write_text('Int Fcc_MAIN() ::\n Psh >> MISSING::Fcc_F();\n Psh >> $VR_MISSING;\n ret 0;\n::EFcc\n')
    run = execute([compiler, '--check-all', str(src)], directory)
    diags = [json.loads(x[9:]) for x in run.stderr.splitlines() if x.startswith('AKD_DIAG ')]
    record('check-all-recovery', run.returncode == 1 and [d['line'] for d in diags] == [2,3],
           {'stderr': run.stderr, 'code': run.returncode, 'expected_lines':[2,3]})
    src.write_text('NAMESPACE STOCK ::\n Int Fcc_MAIN() :: ret 0; ::EFcc\n::ENSPACE\n')
    for lang in ('en-US','pt-BR','es-ES','fr-FR','de-DE','ja-JP','zh-CN'):
        run = execute([compiler,'--check',str(src)],directory,env|{'AKDLANG_LANG':lang})
        diag = [json.loads(x[9:]) for x in run.stderr.splitlines() if x.startswith('AKD_DIAG ')]
        record('diagnostic-'+lang,run.returncode==1 and len(diag)==1 and diag[0].get('id')=='C305' and diag[0]['line']==2 and diag[0]['token']=='Fcc_MAIN' and diag[0].get('text')!=diag[0]['message'],
               {'stderr':run.stderr,'code':run.returncode,'expected_id':'C305'})

passed = sum(r['passed'] for r in results)
print(f'NS-01: {passed}/{len(results)} checks passed; GC_STRESS={env.get("AKDLANG_GC_STRESS","0")}')
if args.report:
    args.report.mkdir(parents=True, exist_ok=True)
    (args.report/'results.json').write_text(json.dumps({'passed':passed,'total':len(results),'results':results},ensure_ascii=False,indent=2)+'\n')
    suite=ET.Element('testsuite',name='NS-01',tests=str(len(results)),failures=str(len(results)-passed))
    for result in results:
        el=ET.SubElement(suite,'testcase',classname='NS01',name=result['name'])
        if not result['passed']: ET.SubElement(el,'failure').text=json.dumps(result,ensure_ascii=False)
        ET.SubElement(el,'system-out').text=json.dumps(result,ensure_ascii=False)
    ET.ElementTree(suite).write(args.report/'junit.xml',encoding='utf-8',xml_declaration=True)
sys.exit(passed != len(results))
