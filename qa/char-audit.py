"""Separate full-domain UTF-8 audit and scalar throughput measurements."""
import hashlib
import json
import statistics
import subprocess
import tempfile
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def program(tmp, name, body):
    src = tmp/'source.akdl'
    src.write_text(f'Int Fcc_MAIN() ::\n{body}\nret 0;\n::EFcc\n')
    exe = tmp/name
    subprocess.run([ROOT/'akdlangc', src, '-o', exe], check=True, capture_output=True)
    return exe


def check(exe, data, want):
    start = time.perf_counter_ns()
    p = subprocess.run([exe], input=data, capture_output=True, timeout=45, check=True)
    elapsed = (time.perf_counter_ns()-start)/1e6
    if p.stderr or p.stdout != want:
        raise ValueError((exe, p.stderr, len(p.stdout)))
    return elapsed


def audit(tmp):
    scalars = ''.join(chr(u) for u in range(0x110000) if not 0xd800 <= u <= 0xdfff)
    data = scalars.encode('utf-8')
    # Compare code points in the language too, to detect cancelling codec errors.
    exe = program(tmp, 'roundtrip', '''
 Char $VR_C;
 FOR Int $VR_I=0; $VR_I<1114112; $VR_I++ ::
  IF $VR_I<55296 || $VR_I>57343 ::
   Scn << $VR_C;
   IF Int($VR_C)!=$VR_I :: ret 1; ::EIF
   Psh >> Char($VR_I);
  ::EIF
 ::EFOR''')
    check(exe, data, data)
    print(json.dumps(dict(scalars=len(scalars), bytes=len(data), sha256=hashlib.sha256(data).hexdigest())))
    # Separate scalar arithmetic from I/O: map a 0..255 value per iteration.
    variants = {'Int':'$VR_I%256','Byte':'Byte($VR_I%256)','Char':'Char($VR_I%256)'}
    programs = {}
    for ty, expr in variants.items():
        value = 'Int($VR_V)' if ty=='Char' else '$VR_V'
        programs[ty] = program(tmp,ty,f'''
 Int $VR_S;
 FOR Int $VR_I=0; $VR_I<1000000; $VR_I++ ::
  {ty} $VR_V={expr};
  $VR_S=$VR_S+{value};
 ::EFOR
 Psh >> $VR_S;''')
    order = list(programs)
    ms = {ty:[] for ty in order}
    for trial in range(18):
        for ty in order:
            elapsed = check(programs[ty],b'',b'127493856')
            if trial>=3:
                ms[ty].append(elapsed)
        order = order[1:]+order[:1]
    print(json.dumps(dict(ms=ms,median={ty:statistics.median(t) for ty,t in ms.items()})))


if __name__=='__main__':
    with tempfile.TemporaryDirectory() as tmp:
        audit(Path(tmp))
