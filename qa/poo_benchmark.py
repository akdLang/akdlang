"""Linux x86-64. Validate results and GC bounds separately from wall-time medians."""
import argparse
import os
from pathlib import Path
import re
import statistics
import subprocess
import tempfile
import time

ROOT = Path(__file__).resolve().parents[1]
HEADER = """FBACK Int Op(Int $VR_I);
CLASS A ::
 PUBLIC Int $VR_N;
 PUBLIC A $VR_LINK;
 PUBLIC Int Fcc_D(Int $VR_I) :: ret $VR_I+this.$VR_N; ::EFcc
 PUBLIC VIRT Int Fcc_V(Int $VR_I) :: ret $VR_I+this.$VR_N; ::EFcc
::ECLASS
CLASS B EXTENDS A ::
 PUBLIC OVRD Int Fcc_V(Int $VR_I) :: ret $VR_I+this.$VR_N; ::EFcc
::ECLASS
Int Fcc_D(Int $VR_I,Int $VR_N) :: ret $VR_I+$VR_N; ::EFcc
Int Fcc_CALL(Op $VR_F,Int $VR_I) :: ret $VR_F($VR_I); ::EFcc
"""
CASES = {
    'estrutural': 'Fcc_D($VR_I,1)',
    'direto': '$VR_A.Fcc_D($VR_I)',
    'virtual': '$VR_A.Fcc_V($VR_I)',
    'callback': 'Fcc_CALL($VR_A.Fcc_V,$VR_I)',
    'ciclos': '$VR_A.Fcc_V($VR_I)',
}

def measure(folder, name, expr, n, repeats):
    setup = 'A $VR_A=NEW B(); $VR_A.$VR_N=1;'
    create = '$VR_A=NEW B(); $VR_A.$VR_N=1; $VR_A.$VR_LINK=$VR_A;' if name=='ciclos' else ''
    source = folder/'bench.akdl'
    source.write_text(HEADER+f'''Int Fcc_MAIN() ::
 {setup}
 Int $VR_I; Int $VR_S=0;
 FOR $VR_I=0; $VR_I<{n}; $VR_I++ ::
  {create}
  $VR_S+={expr};
 ::EFOR
 Psh >> $VR_S;
 ret 0;
::EFcc
''')
    exe = folder/'prog'
    subprocess.run([ROOT/'akdlangc',source,'-o',exe],check=True,stdout=subprocess.PIPE,timeout=30)
    times = []
    for i in range(repeats+1):
        start = time.perf_counter_ns()
        result = subprocess.run([exe],env=dict(os.environ,AKDLANG_GC_STATS='1',AKDLANG_GC_STRESS='0'),
                                capture_output=True,text=True,check=True,timeout=120)
        times.append((time.perf_counter_ns()-start)/1e6)
        assert result.stdout==str(n*(n+1)//2), result
        stats = {k:int(v) for k,v in re.findall(r'(\w+)=(\d+)',result.stderr)}
        assert stats['allocated']==(n+1 if create else 1), stats
        assert stats['live']<=260 and stats['peak_payload_bytes']<=16384, stats
        assert stats['reclaimed']+stats['live']==stats['allocated'], stats
    print(name,round(statistics.median(times[1:]),3),'ms',result.stderr.strip())

if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--iterations',type=int,default=2000000)
    parser.add_argument('--repeats',type=int,default=5)
    args=parser.parse_args()
    if not 1<=args.iterations<=100000000 or args.repeats<1:
        parser.error('invalid sample size')
    with tempfile.TemporaryDirectory() as tmp:
        for name,expr in CASES.items():
            measure(Path(tmp),name,expr,args.iterations,args.repeats)
