from pathlib import Path
variants=['base','pr','final','solver']
from time import perf_counter_ns
from statistics import median
import subprocess as sp,json
def compile(tag,body):
 src='CALL_LIB AKTRIX;\nInt Fcc_MAIN () ::\n'+body+'\nret 0;\n::EFcc\n'
 Path(tag+'.akd').write_text(src)
 for rev in variants:
  source=tag+'.akd'
  if rev=='solver':
   if tag in ('DET','INV'):continue
   source='solver/'+source
   Path(source).write_text(src.replace('AKTRIX','AKSOLVER'))
  sp.run(['./'+('final' if rev=='solver' else rev)+'/akadec',source,'-o',rev+'/'+tag],stdout=sp.DEVNULL,check=True)
def run(rev,tag):
 return sp.run(['./'+rev+'/'+tag],capture_output=True,text=True)
for tag,diag in [('zero',1),('ulp',1+2**-52),('below',1+2**-48),('above',1+2**-47),('safe',1+2**-30),('tiny',1e-300)]:
 a,b=('{{1,1},{1,'+str(diag)+'}}','{0,'+str(1-diag)+'}') if tag!='tiny' else ('{{1e-300,0},{0,1e-300}}','{1e-300,-1e-300}')
 compile(tag,'Matrix $VT_A[2][2]='+a+'; Vector $VT_B[2]='+b+'; Psh >> Fcc_SOLVE($VT_A,$VT_B) \\L;')
 for rev in variants:
  r=run(rev,tag);print(tag,diag,rev,r.returncode,(r.stdout or r.stderr).splitlines()[0],flush=True)
for op in ['DET','INV','SOLVE']:
 call={'DET':'Double $VR_D=Fcc_DET($VT_A);','INV':'Matrix $VT_M=Fcc_INV($VT_A);','SOLVE':'Vector $VT_X=Fcc_SOLVE($VT_A,$VT_B);'}[op]
 compile(op,'''Matrix $VT_A[90][90]; Vector $VT_B[90]; Int $VR_I; Int $VR_J;
 FOR $VR_I=0; $VR_I<90; $VR_I++ ::
 FOR $VR_J=0; $VR_J<90; $VR_J++ :: $VT_A[$VR_I][$VR_J]=1; ::EFOR
 $VT_A[$VR_I][$VR_I]=92; $VT_B[$VR_I]=181;
 ::EFOR
 FOR $VR_I=0; $VR_I<100; $VR_I++ :: '''+call+' ::EFOR')
 group=variants if op=='SOLVE' else variants[:3]
 times={rev:[] for rev in group}
 for i in range(12):
  for rev in (group[i%len(group):]+group[:i%len(group)]):
   start=perf_counter_ns();r=run(rev,op);elapsed=perf_counter_ns()-start
   assert r.returncode==0,r.stderr
   if i:times[rev].append(round(elapsed/100000,3))
 print(op,json.dumps(times),{key:median(v) for key,v in times.items()},flush=True)
