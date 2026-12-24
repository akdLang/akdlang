#!/usr/bin/env python3
"""Native GC black-box tests; no changes to akdLang syntax."""
import argparse, os, pathlib, re, resource, subprocess, tempfile
p=argparse.ArgumentParser(); p.add_argument('--compiler',default='./akdlangc'); p.add_argument('--baseline'); a=p.parse_args()
compiler=str(pathlib.Path(a.compiler).resolve()); baseline=str(pathlib.Path(a.baseline).resolve()) if a.baseline else None
libs='CALL_LIB AKTRIX;\nCALL_LIB AKMAG;\nCALL_LIB AKCOMPLEX;\nCALL_LIB AKFILE;\n'
def program(body,extra=''): return libs+'Int Fcc_MAIN () ::\n'+body+'\nret 0;\n::EFcc\n'+extra
cases=[]
def add(name,body,out,extra='',**kw): cases.append((name,program(body,extra),out,kw))
add('matrix_10000', 'Matrix $VT_A; Int $VR_I=0; WHILE $VR_I<10000 :: $VT_A=Fcc_IDENTITY(90); $VR_I++; ::EWHILE Psh >> $VT_A[89][89] \\L;', '1\n', limit=32, old='limite de memoria AKTRIX', reclaimed=9900)
add('vector_10000','Int $VR_I=0; WHILE $VR_I<10000 :: Vector $VT_V[8192]; $VT_V[8191]=9; $VR_I++; ::EWHILE Psh >> $VT_V[8191] \\L;', '9\n',limit=32,old='limite de memoria AKTRIX',reclaimed=9900)
add('bigint_100000','BigInt $VR_A=Fcc_BIGINT("0"); BigInt $VR_ONE=Fcc_BIGINT("1"); Int $VR_I=0; WHILE $VR_I<100000 :: $VR_A=Fcc_BIGADD($VR_A,$VR_ONE); $VR_I++; ::EWHILE Psh >> $VR_A \\L;', '100000\n', limit=32,old='limite de objetos',reclaimed=99000)
add('rat_25000','BigRat $VR_A=Fcc_BIGRAT("0"); BigRat $VR_B=Fcc_BIGRAT("1/3"); Int $VR_I=0; WHILE $VR_I<25000 :: $VR_A=Fcc_RATADD($VR_A,$VR_B); $VR_I++; ::EWHILE Psh >> $VR_A \\L;', '25000/3\n', limit=32,old='limite de objetos',reclaimed=24000)
add('complex_25000','Complex $VR_A=Fcc_COMPLEX(0,0); Complex $VR_B=Fcc_COMPLEX(1,2); Int $VR_I=0; WHILE $VR_I<25000 :: $VR_A=Fcc_CADD($VR_A,$VR_B); $VR_I++; ::EWHILE Psh >> $VR_A \\L;', '(25000+50000i)\n',limit=32,old='limite de objetos',reclaimed=24000)
add('string_100000','Str $VR_A; Int $VR_I=0; WHILE $VR_I<100000 :: $VR_A="'+('x'*1024)+'"+"y"; $VR_I++; ::EWHILE Psh >> ($VR_A=="'+('x'*1024)+'y") \\L;', '1\n',limit=32,old='limite de memoria Str',reclaimed=99000)
add('file_70000','File $VR_H=Fcc_OPEN("input.txt","r"); Str $VR_L; Int $VR_N=0; WHILE Fcc_READLINE($VR_H,$VR_L) :: $VR_N++; ::EWHILE Fcc_CLOSE($VR_H); Psh >> $VR_N \\L;', '70000\n', file=True,limit=32,old='limite de memoria Str',reclaimed=69000)
add('matrix_alias','Matrix $VT_A=Fcc_IDENTITY(2); Matrix $VT_B=$VT_A; $VT_A=Fcc_IDENTITY(3); $VT_B[0][1]=7; Psh >> $VT_B[0][1] >> " " >> $VT_A[0][1] \\L;', '7 0\n')
add('aliases_all','Str $VR_A="a"+"b"; Str $VR_S=$VR_A; BigInt $VR_B=Fcc_BIGINT("42"); BigInt $VR_C=$VR_B; BigRat $VR_Q=Fcc_BIGRAT("2/3"); BigRat $VR_R=$VR_Q; Complex $VR_Z=Fcc_COMPLEX(3,4); Complex $VR_W=$VR_Z; $VR_A="x"+"y"; $VR_B=Fcc_BIGINT("9"); $VR_Q=Fcc_BIGRAT("0"); $VR_Z=Fcc_COMPLEX(0,0); Psh >> $VR_S >> " " >> $VR_C >> " " >> $VR_R >> " " >> $VR_W \\L;', 'ab 42 2/3 (3+4i)\n')
add('temporary_str_argument','Psh >> Fcc_JOIN("a"+"b",Fcc_TEMP()) \\L;', 'abcd\n','Str Fcc_TEMP() :: Str $VR_X="c"+"d"; ret $VR_X; ::EFcc\nStr Fcc_JOIN(Str $VR_A,Str $VR_B) :: ret $VR_A+$VR_B; ::EFcc')
add('temporary_big_argument','Psh >> Fcc_BIGADD(Fcc_BIGINT("123"),Fcc_TEMP()) \\L;', '130\n','BigInt Fcc_TEMP() :: BigInt $VR_B=Fcc_BIGINT("7"); ret $VR_B; ::EFcc')
add('nested_assignment','Matrix $VT_A[2][2]={{1,2},{3,4}}; $VT_A[0][1]=Fcc_TEMP(); Psh >> $VT_A[0][1] \\L;', '77\n','Double Fcc_TEMP() :: Matrix $VT_B=Fcc_IDENTITY(5); ret 77; ::EFcc')
add('nested_initializer','Matrix $VT_A[2][2]={{Fcc_TEMP(),2},{3,4}}; Psh >> $VT_A[0][0] \\L;', '77\n','Double Fcc_TEMP() :: Matrix $VT_B=Fcc_IDENTITY(5); ret 77; ::EFcc')
add('recursive_return','Psh >> Fcc_REC(500) \\L;', '501\n','BigInt Fcc_REC(Int $VR_N) :: BigInt $VR_ONE=Fcc_BIGINT("1"); IF $VR_N==0 :: ret $VR_ONE; ::EIF ret Fcc_BIGADD($VR_ONE,Fcc_REC($VR_N-1)); ::EFcc')
add('loop_for','BigInt $VR_N=Fcc_BIGINT("0"); Int $VR_I; FOR $VR_I=0; $VR_I<1000; $VR_I++ :: $VR_N=Fcc_BIGADD($VR_N,Fcc_BIGINT("1")); ::EFOR Psh >> $VR_N \\L;', '1000\n')
add('live_matrix_limit','Psh >> Fcc_REC(1100);',None,'Int Fcc_REC(Int $VR_N) :: Matrix $VT_A=Fcc_IDENTITY(90); IF $VR_N==0 :: ret 0; ::EIF ret Fcc_REC($VR_N-1)+$VT_A[0][0]; ::EFcc',error='limite de memoria AKTRIX')
add('live_advanced_limit','Psh >> Fcc_REC(8200);',None,'Int Fcc_REC(Int $VR_N) :: BigInt $VR_A=Fcc_BIGINT("1"); IF $VR_N==0 :: ret 0; ::EIF ret Fcc_REC($VR_N-1)+Fcc_BIGCMP($VR_A,$VR_A); ::EFcc',error='limite de objetos')
add('decimal_temporaries','BigRat $VR_A=Fcc_BIGRAT("1/3"); Str $VR_S; Int $VR_I=0; WHILE $VR_I<10000 :: $VR_S=Fcc_BIGDECIMAL($VR_A,100); $VR_I++; ::EWHILE Psh >> ($VR_S=="0.'+('3'*100)+'") \\L;', '1\n',limit=32,reclaimed=9900)
add('gmp_large_integer_limbs','BigInt $VR_TWO=Fcc_BIGINT("2"); BigInt $VR_A; Int $VR_I=0; WHILE $VR_I<50000 :: $VR_A=Fcc_BIGPOW($VR_TWO,8192); $VR_I++; ::EWHILE Psh >> Fcc_BIGCMP($VR_A,Fcc_BIGPOW($VR_TWO,8192)) \\L;', '0\n',limit=32,reclaimed=49000)
add('gmp_large_rational_limbs','BigInt $VR_ONE=Fcc_BIGINT("1"); BigInt $VR_DEN=Fcc_BIGPOW(Fcc_BIGINT("2"),8192); BigRat $VR_A; Int $VR_I=0; WHILE $VR_I<50000 :: $VR_A=Fcc_RATFROM($VR_ONE,$VR_DEN); $VR_I++; ::EWHILE Psh >> Fcc_RATCMP($VR_A,Fcc_RATFROM($VR_ONE,$VR_DEN)) \\L;', '0\n',limit=32,reclaimed=49000)
add('no_alloc','Int $VR_A=42; Psh >> $VR_A \\L;', '42\n', noalloc=True)
libs+='CALL_LIB AKFLUX;\n'
add('flux_roots',
    'Matrix $VT_M=Fcc_IDENTITY(2); Psh >> Fcc_SIMPSON("Fcc_F",0,1,2000) >> $VT_M[0][0] \\L;',
    '11\n','Double Fcc_F(Double $VR_X) :: Matrix $VT_A=Fcc_IDENTITY(2); ret $VT_A[1][1]; ::EFcc',
    reclaimed=1000)
libs+='CALL_LIB AKSOLVER;\n'
for method,args in [('NEWTON','1,1e-9,20'),('BISECTION','0,2,1e-9,20'),('SECANT','0,2,1e-9,20')]:
    add('solver_'+method,
        'Matrix $VT_M=Fcc_IDENTITY(2); Int $VR_I=0; Double $VR_R; WHILE $VR_I<1500 :: '
        f'$VR_R=Fcc_{method}("Fcc_F",{args}); $VR_I++; ::EWHILE '
        'Psh >> $VR_R >> $VT_M[1][1] \\L;', '11\n',
        'Double Fcc_F(Double $VR_X) :: Matrix $VT_A=Fcc_IDENTITY(2); ret $VR_X-$VT_A[0][0]; ::EFcc',
        reclaimed=1000)
passed=0; failed=0; comparisons=0
with tempfile.TemporaryDirectory() as tmp:
    d=pathlib.Path(tmp); (d/'input.txt').write_bytes((b'x'*1024+b'\n')*70000)
    for name,source,out,kw in cases:
        try:
            src=d/(name+'.akd'); src.write_text(source); exe=d/'prog'
            subprocess.run([compiler,str(src),'-o',str(exe)],check=True,capture_output=True,timeout=20)
            modes=['normal'] if kw.get('error') or kw.get('limit') else ['normal','stress']
            for mode in modes:
                env=dict(os.environ,AKDLANG_GC_STATS='1',AKDLANG_GC_STRESS='1' if mode=='stress' else '0')
                def cap():
                    if kw.get('limit'): resource.setrlimit(resource.RLIMIT_AS,(kw['limit']*1024**2,)*2)
                r=subprocess.run([str(exe)],cwd=d,env=env,preexec_fn=cap,capture_output=True,text=True,timeout=30)
                if kw.get('error'): assert r.returncode==2 and kw['error'] in r.stderr,(r.returncode,r.stderr)
                else:
                    assert r.returncode==0 and r.stdout==out,(r.returncode,r.stdout,r.stderr)
                    m=re.search(r'AKD_GC cycles=(\d+) allocated=(\d+) reclaimed=(\d+) live=(\d+) payload_bytes=(\d+) peak_payload_bytes=(\d+)',r.stderr); assert m,r.stderr
                    c,al,fr,live,b,peak=map(int,m.groups()); assert al==fr+live
                    if kw.get('reclaimed'): assert fr>=kw['reclaimed'] and c>0,(fr,c)
                    if kw.get('noalloc'): assert al==fr==live==c==0
                    print(f'  {mode}: {m.group(0)}')
                passed+=1; print(f'PASS {name} [{mode}]')
            if baseline and kw.get('old'):
                subprocess.run([baseline,str(src),'-o',str(exe)],check=True,capture_output=True,timeout=20)
                r=subprocess.run([str(exe)],cwd=d,capture_output=True,text=True,timeout=30)
                assert r.returncode==2 and kw['old'] in r.stderr,(r.returncode,r.stderr)
                comparisons+=1; print(f'  alpha.6 baseline: {kw["old"]} (expected)')
        except Exception as e:
            failed+=1; print(f'FAIL {name}: {e!r}')
print(f'Memory: {passed} passed, {failed} failed; {comparisons} baseline comparisons')
raise SystemExit(bool(failed))
