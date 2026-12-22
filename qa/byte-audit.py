"""Supplemental Byte audit. No checks are added to the official count."""
import argparse
import hashlib
import json
from pathlib import Path
import statistics
import subprocess
import tempfile
import time


def compile_program(folder, compiler, source, name):
    path = folder/'input.akdl'
    path.write_text(source)
    exe = folder/name
    subprocess.run([compiler, path, '-o', exe], check=True, stdout=subprocess.DEVNULL)
    return exe


def output(exe):
    p = subprocess.run([exe], capture_output=True, check=True, timeout=30)
    if p.stderr:
        raise RuntimeError(p.stderr)
    return p.stdout


DOMAIN = r'''Int Fcc_MAIN() ::
 FOR Int $VR_I=0; $VR_I<256; $VR_I++ ::
  Byte $VR_A=Byte($VR_I);
  Int $VR_N=$VR_A;
  Float $VR_F=$VR_A;
  Double $VR_D=$VR_A;
  Psh >> $VR_A >> " " >> $VR_N >> " " >> $VR_F >> " " >> $VR_D \L;
 ::EFOR
 ret 0;
::EFcc
'''
PAIRS = r'''Int Fcc_MAIN() ::
 FOR Int $VR_I=0; $VR_I<256; $VR_I++ ::
  Byte $VR_A=Byte($VR_I);
  FOR Int $VR_J=0; $VR_J<256; $VR_J++ ::
   Byte $VR_B=Byte($VR_J);
   Psh >> ($VR_A+$VR_B) >> " " >> ($VR_A-$VR_B) >> " " >> ($VR_A*$VR_B) >> " ";
   Psh >> ($VR_A==$VR_B) >> ($VR_A!=$VR_B) >> ($VR_A<$VR_B) >> ($VR_A<=$VR_B);
   Psh >> ($VR_A>$VR_B) >> ($VR_A>=$VR_B) >> ($VR_A && $VR_B) >> ($VR_A || $VR_B);
   IF $VR_B :: Psh >> " " >> ($VR_A/$VR_B) >> " " >> ($VR_A%$VR_B); ::EIF
   Psh >> "" \L;
  ::EFOR
 ::EFOR
 ret 0;
::EFcc
'''


def oracle(a, b):
    flags = [a == b, a != b, a < b, a <= b, a > b, a >= b, bool(a and b), bool(a or b)]
    return (f'{a+b} {a-b} {a*b} ' + ''.join(str(int(x)) for x in flags)
            + (f' {a//b} {a%b}' if b else ''))


def exhaust(tmp, compiler):
    for label, src, expected in [
        ('domain', DOMAIN, [' '.join([str(x)]*4) for x in range(256)]),
        ('pairs', PAIRS, [oracle(a,b) for a in range(256) for b in range(256)])]:
        raw = output(compile_program(tmp, compiler, src, label))
        actual = raw.decode().splitlines()
        if len(actual) != len(expected):
            raise ValueError((label,len(actual),len(expected)))
        for index, (got,want) in enumerate(zip(actual,expected)):
            if got != want:
                raise ValueError((label,index,got,want))
        print(json.dumps(dict(check=label,passed=len(actual),sha256=hashlib.sha256(raw).hexdigest())))


def bench(tmp, compiler, base):
    for label, loops, expr, expected in [
        ('sum',2000000,'$VR_B+1',256991808),
        ('call',1000000,'Fcc_ID($VR_B)',127493856),
        ('condition',2000000,'$VR_B>127',999936)]:
        executables = {}
        for kind, cc, ty, init in [('base',base,'Int','$VR_I%256'),
                                   ('current',compiler,'Int','$VR_I%256'),
                                   ('byte',compiler,'Byte','Byte($VR_I%256)')]:
            source = f'''{ty} Fcc_ID({ty} $VR_V) :: ret $VR_V; ::EFcc
Int Fcc_MAIN() ::
 Int $VR_S;
 FOR Int $VR_I=0; $VR_I<{loops}; $VR_I++ ::
  {ty} $VR_B={init};
  $VR_S=$VR_S+({expr});
 ::EFOR
 Psh >> $VR_S;
 ret 0;
::EFcc
'''
            executables[kind] = compile_program(tmp,cc,source,kind)
        times = {k:[] for k in executables}
        order = list(times)
        for trial in range(18):
            for k in order:
                start = time.perf_counter_ns()
                raw = output(executables[k])
                ms = (time.perf_counter_ns()-start)/1e6
                if int(raw) != expected:
                    raise ValueError((label,k,raw,expected))
                if trial >= 3:
                    times[k].append(ms)
            order = order[1:]+order[:1]
        print(json.dumps(dict(check=label,loops=loops,expected=expected,ms=times,
                              median={k:statistics.median(v) for k,v in times.items()},
                              sizes={k:p.stat().st_size for k,p in executables.items()})))


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('compiler',type=Path)
    parser.add_argument('--base',type=Path)
    args = parser.parse_args()
    with tempfile.TemporaryDirectory() as folder:
        exhaust(Path(folder),args.compiler.resolve())
        if args.base:
            bench(Path(folder),args.compiler.resolve(),args.base.resolve())
