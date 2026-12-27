"""Usage: python3 qa/benchmark-jordan.py /path/to/base/akdlangc ./akdlangc"""
import json
from fractions import Fraction as F
from pathlib import Path
from statistics import median
from subprocess import run, PIPE
import sys
from tempfile import TemporaryDirectory
from time import perf_counter_ns


def errors(n, dense, output):
    # A = (n+1)I + J, or its upper triangle. b_i = i+1.
    x = list(map(F, json.loads(output)))
    assert len(x) == n
    want = [F(0)]*n
    for i in reversed(range(n)):
        if dense:
            want[i] = (i+1-F(n*(n+1), 2*(2*n+1)))/(n+1)
        else:
            want[i] = (i+1-sum(want[i+1:]))/(n+2)
    absolute = relative = F(0)
    for i in range(n):
        terms = [v*(n+2 if i==j else 1) for j,v in enumerate(x) if dense or j>=i]
        diff = abs(sum(terms)-(i+1))
        absolute = max(absolute, diff)
        relative = max(relative, diff/(i+1+sum(map(abs,terms))))
    return list(map(float, (max(abs(u-v) for u,v in zip(x,want)), absolute, relative)))


def measure(folder, n, dense, method, count):
    lib, fn = method.split('/')
    args = '$VT_A,$VT_B' if fn in ('SOLVE','GAUSSJORDAN') else '$VT_A'
    ty = {'DET':'Double','INV':'Matrix'}.get(fn,'Vector')
    var = '$VR_D' if ty=='Double' else '$VT_X'
    show = var+'[0][0]' if ty=='Matrix' else var
    program = f'''CALL_LIB {lib};
Int Fcc_MAIN () ::
 Matrix $VT_A[{n}][{n}]; Vector $VT_B[{n}]; Int $VR_I; Int $VR_J;
 FOR $VR_I=0; $VR_I<{n}; $VR_I++ ::
  FOR $VR_J={0 if dense else '$VR_I'}; $VR_J<{n}; $VR_J++ ::
   $VT_A[$VR_I][$VR_J]=1;
  ::EFOR
  $VT_A[$VR_I][$VR_I]={n+2}; $VT_B[$VR_I]=$VR_I+1;
 ::EFOR
 {ty} {var};
 FOR $VR_I=0; $VR_I<{count}; $VR_I++ ::
  {var}=Fcc_{fn}({args});
 ::EFOR
 Psh >> {show} \\L;
 ret 0;
::EFcc
'''
    src = folder/'case.akdl'
    src.write_text(program)
    variants = ['new'] if fn=='GAUSSJORDAN' else ['base','new']
    times = {key:[] for key in variants}
    rss = folder/'rss'
    outputs = {}
    for key in variants:
        exe = folder/key
        run([sys.argv[1 if key=='base' else 2],src,'-o',exe],check=True,stdout=PIPE)
        # Warm up with one complete batch, record process peak RSS separately.
        out = run(['/usr/bin/time','-f','%M','-o',rss,exe],check=True,stdout=PIPE).stdout
        outputs[key] = dict(peak_KiB=int(rss.read_text()), output=json.loads(out))
        if ty=='Vector':
            outputs[key]['max_error_abs_res_rel_res'] = errors(n,dense,out)
    if 'base' in outputs:
        assert outputs['base']['output']==outputs['new']['output']
    for i in range(9):
        for key in variants[::1 if i%2==0 else -1]:
            start = perf_counter_ns()
            out = run([folder/key],check=True,stdout=PIPE).stdout
            times[key].append((perf_counter_ns()-start)/count/1000)
            assert json.loads(out)==outputs[key]['output']
    for key,samples in times.items():
        mid = median(samples)
        outputs[key].update(us=samples,median=mid,mad=median(abs(x-mid) for x in samples))
    print(json.dumps(dict(n=n,dense=dense,method=method,count=count,data=outputs)),flush=True)


with TemporaryDirectory() as tmp:
    for order, batch in [(10,3000),(30,400),(60,70),(90,25)]:
        for full in (False,True):
            for method in ['AKSOLVER/SOLVE','AKSOLVER/GAUSSJORDAN']:
                measure(Path(tmp),order,full,method,batch)
    for name in ['DET','INV','SOLVE']:
        measure(Path(tmp),90,True,'AKTRIX/'+name,30)
