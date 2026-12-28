"""CORE-003 Byte. Keep the 396 previous transfers in bool.py unchanged."""
import csv
from pathlib import Path
import runpy

ROOT = Path(__file__).resolve().parents[1]


def transfers(case):
    previous = runpy.run_path(str(ROOT/'qa/bool.py'))
    values = dict(previous['VALUES'], Byte='Byte(1)')
    var, observe = previous['var'], previous['observe']
    groups = {'atribuicao':'BYTE272', 'argumento':'BYTE273', 'retorno':'BYTE274'}
    with (ROOT/'docs/archive/technical/CORE-003-MATRIX.tsv').open() as stream:
        rows = [r for r in csv.DictReader(stream, delimiter='\t') if r['Conjunto'] == 'Byte']
    expected = {(ctx, src, dst) for ctx in groups for src in [*values, 'NULL']
                for dst in values if 'Byte' in (src, dst)}
    assert len(rows) == len(expected) == 72
    for row in rows:
        ctx, src, dst = (row[k] for k in ('Contexto','Origem','Destino'))
        expected.remove((ctx, src, dst))
        ok = src == 'Byte' and dst in ('Byte','Int','Float','Double')
        assert (row['Sem conversão escrita'] == 'aceitar') == ok
        x, y = var(src,'X'), var(dst,'Y')
        if src == 'NULL':
            init, x = '', 'NULL'
        else:
            sep = '' if src in ('Vector','Matrix') else '='
            init = f'{src} {x}{sep}{values[src]};'
        show = f'Psh >> ({observe(dst,y)});'
        extra = ''
        if ctx == 'atribuicao':
            body = f'{init} {dst} {y}; {y}={x}; {show}'
        elif ctx == 'argumento':
            body = f'{init} Fcc_TEST({x});'
            extra = f'Int Fcc_TEST({dst} {y}) :: {show} ret 0; ::EFcc'
        else:
            body = f'{dst} {y}=Fcc_TEST(); {show}'
            extra = f'{dst} Fcc_TEST() :: {init} ret {x}; ::EFcc'
        case(groups[ctx], row['ID de planejamento'], body, extra=extra,
             lib='CALL_LIB AKCOMPLEX; CALL_LIB AKMAG;', compile_error=not ok,
             expected='1' if ok else None, err=None if ok else f'esperado {dst}, recebido {src}')


def register(case):
    transfers(case)
    for key, out in [('default','255\n0\n'), ('identity','128\n'), ('bool','1\n')]:
        case('BYTE275', key, source=(ROOT/f'examples/byte-{key}.akdl').read_text(), expected=out)
    for v in [-256,-1,0,1,127,128,254,255,256,257,-2**63,2**63-1]:
        src = '-9223372036854775807-1' if v == -2**63 else str(v)
        ok = 0 <= v <= 255
        case('BYTE276',str(v),f'Psh >> Byte({src});', expected=str(v) if ok else '',
             rc=0 if ok else 2, err=None if ok else 'Byte fora do intervalo 0..255')
    for key, value in [('frac','0.5'),('whole','255.0'),('nan','0.0/0.0'),
                       ('inf','1e308*1e308'),('neg_inf','-1e308*1e308'),
                       ('bool','TRUE'), ('byte','Byte(3)'),('str','"42"'),('null','NULL')]:
        case('BYTE277',key,f'Psh >> Byte({value});',compile_error=True,err='Byte requer Int')
    for key, body, msg in [
        ('float','Float $VR_X=1; Psh >> Byte($VR_X);','Byte requer Int'),
        ('implicit','Byte $VR_B=255;', 'esperado Byte, recebido Int'),
        ('inc','Byte $VR_B; $VR_B++;','incremento'),
        ('dec','Byte $VR_B; $VR_B--;','incremento'),
        ('input','Byte $VR_B; Scn << $VR_B;', 'Scn requer'),
        ('array','Byte $VR_A[2];', 'array deve'),
        ('dimension','Int $VR_A[Byte(2)];','tamanho de array'),
        ('sum','Byte $VR_B=Byte(1)+Byte(1);','esperado Byte, recebido Int'),
        ('wrong_prefix','Byte $VT_B;', '$VR_'),
        ('arity','Psh >> Byte(1,2);',"esperado ')'"),
        ('empty','Psh >> Byte();','expressao numerica'),
        ('float_mod','Psh >> Byte(1)%2.0;', 'requer Int')]:
        case('BYTE277',key,body,compile_error=True,err=msg)
    for key, body, result in [
        ('reset','FOR Int $VR_I=0; $VR_I<2; $VR_I++ :: Byte $VR_B; Psh >> $VR_B; $VR_B=Byte(4); ::EFOR','00'),
        ('copy','Byte $VR_A=Byte(255); Byte $VR_B=$VR_A; $VR_A=Byte(0); Psh >> $VR_B >> $VR_A;', '2550'),
        ('sum','Psh >> (Byte(255)+Byte(1));','256'),
        ('difference','Psh >> (Byte(0)-Byte(255));','-255'),
        ('unary','Psh >> (-Byte(1)) >> (+Byte(2));','-12'),
        ('precedence','Psh >> (Byte(2)+Byte(3)*Byte(4)^Byte(2));','50'),
        ('power_right','Psh >> (Byte(2)^Byte(3)^Byte(2));','512'),
        ('division_left','Psh >> (Byte(25)/Byte(5)/Byte(2));','2'),
        ('remainder','Psh >> (Byte(5)%2);','1'),
        ('mixed','Float $VR_F=0.5; Psh >> ($VR_F+Byte(2)) >> (Byte(3)+0.25);','2.53.25'),
        ('bool','Psh >> (TRUE+Byte(255)) >> (Byte(0)==FALSE);','2561'),
        ('logic','Bool $VR_B=!Byte(0) && Byte(255); Psh >> $VR_B;', '1'),
        ('short','Psh >> (Byte(0) && Byte(-1)) >> (Byte(2) || Byte(256));','01'),
        ('if','IF Byte(0) :: Psh >> 0; ELSE :: Psh >> 1; ::EIF','1'),
        ('while','Byte $VR_B=Byte(2); WHILE $VR_B :: Psh >> $VR_B; $VR_B=Byte($VR_B-1); ::EWHILE','21'),
        ('for','FOR Byte $VR_B=Byte(2); $VR_B; $VR_B=Byte($VR_B-1) :: Psh >> $VR_B; ::EFOR','21'),
        ('indices','Int $VR_A[256]; $VR_A[Byte(255)]=Byte(2); Psh >> $VR_A[Byte(255)];','2'),
        ('matrix','Matrix $VT_A[2][2]; $VT_A[Byte(1)][Byte(0)]=Byte(255); Psh >> $VT_A[1][0];','255'),
        ('vector','Vector $VT_V[2]={Byte(1),Byte(2)}; Psh >> $VT_V[Byte(1)];','2')]:
        case('BYTE278',key,body,expected=result)
    for key, body, msg in [
        ('dynamic','Int $VR_I=256; Psh >> Byte($VR_I);','Byte fora'),
        ('upper','Psh >> Byte(Byte(255)+1);','Byte fora'),
        ('lower','Psh >> Byte(Byte(0)-1);','Byte fora'),
        ('overflow','Psh >> (Byte(1)+9223372036854775807);','overflow Int'),
        ('underflow','Psh >> ((-9223372036854775807-1)-Byte(1));','overflow Int'),
        ('power','Psh >> (Byte(255)^Byte(8));','overflow Int'),
        ('negative_power','Psh >> (Byte(2)^(-Byte(1)));','expoente Int negativo'),
        ('div0','Psh >> (Byte(1)/Byte(0));','divisao Int por zero'),
        ('mod0','Psh >> (Byte(1)%Byte(0));','divisao Int por zero'),
        ('bounds','Int $VR_A[2]; Psh >> $VR_A[Byte(2)];','indice de array')]:
        case('BYTE279',key,body,rc=2,err=msg,expected='')
    for key, body in [('missing',''),('partial','IF $VR_N :: ret Byte(1); ::EIF'),
                      ('loop','WHILE $VR_N :: ret Byte(1); ::EWHILE')]:
        case('BYTE280',key,'',extra=f'Byte Fcc_F(Int $VR_N) :: {body} ::EFcc',
             compile_error=True,err='retorno Byte')
    case('BYTE280','main',source='Byte Fcc_MAIN() :: ret Byte(0); ::EFcc',
         compile_error=True,err='Int Fcc_MAIN')
    case('BYTE280','recursive','Psh >> Fcc_F(Fcc_F(Byte(16)));',expected='16',
         extra='Byte Fcc_F(Byte $VR_N) :: IF $VR_N==0 :: ret Byte(0); ELSE :: ret Byte(1+Fcc_F(Byte($VR_N-1))); ::EIF ::EFcc')
    case('BYTE280','once','Psh >> Byte(Fcc_F());',extra='Int Fcc_F() :: Psh >> "x"; ret 42; ::EFcc',expected='x42')
    case('BYTE280','value','Byte $VR_B=Byte(1); Psh >> Fcc_F($VR_B) >> $VR_B;',
         extra='Byte Fcc_F(Byte $VR_N) :: $VR_N=Byte(2); ret $VR_N; ::EFcc',expected='21')
    libs='CALL_LIB AKMATH; CALL_LIB AKSOLVER; CALL_LIB AKFLUX; CALL_LIB AKTRIX;'
    for key, call, want in [
        ('abs','Fcc_ABS(Byte(255))%2','1'),('native','Fcc_ROWS(Fcc_IDENTITY(Byte(2)))','2'),
        ('newton','Fcc_NEWTON("Fcc_F",Byte(0),1e-8,Byte(1))','0'),
        ('flux','Fcc_TRAPEZOID("Fcc_F",Byte(0),Byte(1),Byte(2))','0.5')]:
        case('BYTE281',key,f'Psh >> ({call});',lib=libs,
             extra='Double Fcc_F(Double $VR_X) :: ret $VR_X; ::EFcc',expected=want)
    case('BYTE281','signature','Psh >> Fcc_NEWTON("Fcc_F",0,1e-8,10);',lib=libs,
         extra='Byte Fcc_F(Double $VR_X) :: ret Byte(0); ::EFcc',compile_error=True,err='Double(Double)')
    for key, value, use, reject in [
        ('exact','0','ret $VR_B;',False),
        ('direct','Fcc_EXP(-800.0)','ret $VR_B;',True),
        ('prior','Fcc_EXP(-800.0)','Double $VR_D=Fcc_DERIV("Fcc_OK",0,0.25); ret $VR_B;',True),
        ('return',None,'ret $VR_B;',True),
        ('nonzero',None,'ret $VR_B+1;',True),
        ('control',None,'IF $VR_B :: ret 1; ::EIF ret 0;',True),
        ('read',None,'Int $VR_A[2]; ret $VR_A[$VR_B];',True),
        ('write',None,'Int $VR_A[2]; $VR_A[$VR_B]=1; ret 0;',True),
        ('clean',None,'$VR_B=Byte(0); ret $VR_B;',False),
        ('discard',None,'ret Byte(0);',False),
        ('short',None,'ret FALSE && $VR_B;',False)]:
        origin = value or 'Fcc_DERIV("Fcc_IN",0,0.25)'
        extra = f'''Double Fcc_IN(Double $VR_T) :: ret 1e300*Fcc_EXP($VR_T-800.0)+1e-120; ::EFcc
Double Fcc_OK(Double $VR_T) :: ret $VR_T; ::EFcc
Byte Fcc_PASS(Byte $VR_N) :: ret $VR_N; ::EFcc
Double Fcc_F(Double $VR_X) :: Int $VR_I={origin}; Byte $VR_B=Fcc_PASS(Byte($VR_I)); {use} ::EFcc'''
        case('BYTE282',key,'Psh >> Fcc_NEWTON("Fcc_F",0,1e-8,10);',lib=libs,extra=extra,
             expected='' if reject else '0',rc=2 if reject else 0,err='underflow' if reject else None)
