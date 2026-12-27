"""Paired native AOT measurements. Pass two paths to akdlangc on Linux."""
import csv
import os
from pathlib import Path
import statistics
import subprocess
import sys
import tempfile
import time

compilers = [Path(p).resolve() for p in sys.argv[1:]]
if len(compilers) != 2:
    raise SystemExit('usage: python3 qa/benchmark-provenance.py BASE CANDIDATE')
os.sched_setaffinity(0, {min(os.sched_getaffinity(0))})
writer = csv.writer(sys.stdout,lineterminator='\n')
writer.writerow(['case','pair','version','iterations','us_per_call','elf_bytes','peak_gc_bytes'])
for name,iterations,expr in [
    ('scalar',50000,'$VR_X-1'),
    ('deriv',30000,'Fcc_DERIV("Fcc_IN",0.0,0.25)'),
    ('simpson4',20000,'Fcc_SIMPSON("Fcc_IN",0.0,1.0,4)-1'),
    ('trapezoid128',2000,'Fcc_TRAPEZOID("Fcc_IN",0.0,1.0,128)-1'),
    ('nested',15000,'Fcc_DERIV("Fcc_MID",0.0,0.25)'),
    ('isolated',5000,'Fcc_SIMPSON("Fcc_IN",0.0,1.0,32)'),
    ('vector',10000,'Fcc_DERIV("Fcc_IN",0.0,0.25)')]:
    libs='CALL_LIB AKSOLVER; '+('CALL_LIB AKFLUX;' if name!='scalar' else '')
    inner='' if name=='scalar' else 'Double Fcc_IN(Double $VR_T) :: ret 1.0; ::EFcc'
    if name=='nested':
        inner+=' Double Fcc_MID(Double $VR_T) :: ret Fcc_SIMPSON("Fcc_IN",0.0,1.0,4); ::EFcc'
    init='Double $VR_Z=0;'
    body='$VR_Z=Fcc_NEWTON("Fcc_OUT",1.0,1e-12,10);'
    outer=f'Double Fcc_OUT(Double $VR_X) :: ret {expr}; ::EFcc'
    if name=='vector':
        init+=' Vector $VT_A[1]={1};'
        body='Vector $VT_Z=Fcc_NEWTONSYSTEM("Fcc_OUT",$VT_A,1e-12,10); $VR_Z=$VT_Z[0];'
        outer=f'Vector Fcc_OUT(Vector $VT_X) :: Vector $VT_R[1]={{{expr}}}; ret $VT_R; ::EFcc'
    if name=='isolated':
        body='$VR_Z='+expr+';'
        outer=''
    source=f'''{libs}
Int Fcc_MAIN () ::
{init} Int $VR_I=0;
WHILE $VR_I<{iterations} :: {body} $VR_I++; ::EWHILE
Psh >> $VR_Z \\L;
ret 0;
::EFcc
{outer}
{inner}
'''
    with tempfile.TemporaryDirectory() as td:
        path=Path(td)/'bench.akdl'
        path.write_text(source)
        exes=[Path(td)/label for label in ('base','candidate')]
        for compiler,exe in zip(compilers,exes):
            subprocess.run([compiler,path,'-o',exe],check=True,stdout=subprocess.DEVNULL)
        times=[[],[]]
        for pair in range(-3,30):
            for index in [pair%2,1-pair%2]:
                exe=exes[index]
                start=time.perf_counter_ns()
                run=subprocess.run([exe],env=dict(os.environ,AKDLANG_GC_STATS='1'),
                                   capture_output=True,text=True,check=True)
                us=(time.perf_counter_ns()-start)/iterations/1000
                assert run.stdout=='1\n',run
                if pair>=0:
                    peak=int(run.stderr.split('peak_payload_bytes=')[1])
                    times[index].append(us)
                    writer.writerow([name,pair,exe.name,iterations,us,exe.stat().st_size,peak])
        medians=[statistics.median(x) for x in times]
        print(name,*medians,100*(medians[1]/medians[0]-1),file=sys.stderr)
