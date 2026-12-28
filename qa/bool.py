"""CORE-003. Exercise only the historical types and Bool."""
import csv
import json
from pathlib import Path

DOC = Path(__file__).resolve().parents[1] / 'docs' / 'archive' / 'technical'
VALUES = dict(Int='1', Float='1.0', Double='1.0', Str='"a"', Vector='[1]={1}',
              Matrix='[1][1]={{1}}', File='NULL', BigInt='Fcc_BIGINT("1")',
              BigRat='Fcc_BIGRAT("1/2")', Complex='Fcc_COMPLEX(1,0)', Bool='TRUE')


def var(ty, suffix):
    return ('$VT_' if ty in ('Matrix', 'Vector') else '$VR_') + suffix


def observe(ty, v):
    return {'File': f'{v} == NULL', 'Str': f'{v} == "a"', 'Vector': f'{v}[0]',
            'Matrix': f'{v}[0][0]', 'Complex': f'Fcc_REAL({v})',
            'BigRat': f'Fcc_RATNUM({v})'}.get(ty, v)


def register(case):
    legacy = json.loads((DOC/'CORE-003-BOOL-LEGADO.json').read_text())
    assert len(legacy) == 20
    for row in legacy:
        case('BOOL263', row['id'], source=row['fonte'], expected=row['esperado'])

    contexts = {'atribuicao': 'BOOL264', 'argumento': 'BOOL265', 'retorno': 'BOOL266'}
    seen = set()
    with (DOC/'CORE-003-MATRIX.tsv').open() as stream:
        for name, stage, ctx, src, dst, rule, decision, _ in list(csv.reader(stream, delimiter='\t'))[1:]:
            if stage not in ('Base', 'Bool'):
                continue
            assert (ctx, src, dst) not in seen
            seen.add((ctx, src, dst))
            ok = decision == 'aceitar'
            x, y = var(src, 'X'), var(dst, 'Y')
            if src == 'NULL':
                init, x = '', 'NULL'
            else:
                init = f'{src} {x}' + ('' if src in ('Vector','Matrix') else '=') + VALUES[src] + ';'
            show = f'Psh >> ({observe(dst, y)});'
            extra = ''
            if ctx == 'atribuicao':
                body = f'{init} {dst} {y}; {y}={x}; {show}'
            elif ctx == 'argumento':
                extra = f'Int Fcc_TEST({dst} {y}) :: {show} ret 0; ::EFcc'
                body = f'{init} Fcc_TEST({x});'
            else:
                extra = f'{dst} Fcc_TEST() :: {init} ret {x}; ::EFcc'
                body = f'{dst} {y}=Fcc_TEST(); {show}'
            case(contexts[ctx], name, body, extra=extra, lib='CALL_LIB AKCOMPLEX; CALL_LIB AKMAG;',
                 compile_error=not ok, expected='1' if ok else None,
                 err=None if ok else f'esperado {dst}, recebido {src}')
    assert len(seen) == 396

    for name, body, output in [
        ('default', 'Bool $VR_B; Psh >> $VR_B;', '0'),
        ('reset', 'FOR Int $VR_I=0; $VR_I<2; $VR_I++ :: Bool $VR_B; Psh >> $VR_B; $VR_B=TRUE; ::EFOR', '00'),
        ('logic', 'Bool $VR_B=TRUE && !FALSE || FALSE; Psh >> $VR_B;', '1'),
        ('mixed', 'Bool $VR_B=1.5>TRUE; Psh >> $VR_B >> (TRUE+0.5) >> (2^TRUE);', '11.52'),
        ('strings', 'Bool $VR_B="a"=="a"; Psh >> $VR_B;', '1'),
        ('file', 'File $VR_F; Bool $VR_B=$VR_F==NULL; Psh >> $VR_B;', '1'),
        ('short', 'Bool $VR_B=FALSE && (1/0); Psh >> $VR_B >> (TRUE || (1/0));', '01'),
        ('indices', 'Matrix $VT_A[2][2]; $VT_A[TRUE][FALSE]=TRUE; Psh >> $VT_A[1][0];', '1'),
        ('promote', 'Psh >> (+TRUE) >> (-TRUE) >> (TRUE%2) >> (TRUE==2);', '1-110'),
        ('branch', 'Bool $VR_B=TRUE; IF $VR_B :: Psh >> 1; ::EIF', '1'),
    ]:
        case('BOOL267', name, body, expected=output)
    for i, op in enumerate(['<','<=','>','>=','==','!=']):
        case('BOOL267', 'comparison'+str(i), f'Bool $VR_B=1{op}2; Psh >> $VR_B;', expected='110001'[i])
    for name, value, expected in [('nan','0.0/0.0','1'), ('pos','1e308*1e308','1'),
                                  ('neg','-1e308*1e308','1'), ('zero','0.0','0'),
                                  ('minuszero','-0.0','0'), ('fraction','0.25','1')]:
        for kind, stmt in [('if','IF $VR_X :: $VR_N++; ::EIF'),
                           ('while','WHILE $VR_X :: $VR_N++; $VR_X=0; ::EWHILE'),
                           ('for','FOR $VR_N=0; $VR_X; $VR_X=0 :: $VR_N++; ::EFOR')]:
            case('BOOL268', kind+name, f'Double $VR_X={value}; Int $VR_N; {stmt} Psh >> $VR_N;', expected=expected)
    for name, body, msg in [
        ('zero', 'Bool $VR_B=0;', 'esperado Bool'), ('one','Bool $VR_B=1;', 'esperado Bool'),
        ('sum','Bool $VR_B=TRUE+TRUE;', 'esperado Bool'),
        ('scan','Bool $VR_B; Scn << $VR_B;', 'Scn requer'),
        ('inc','Bool $VR_B; $VR_B++;','incremento'), ('dec','Bool $VR_B; $VR_B--;','incremento'),
        ('array','Bool $VR_A[2];','array deve'), ('dim','Int $VR_A[TRUE];','tamanho de array'),
    ]:
        case('BOOL269', name, body, compile_error=True, err=msg)
    for name, body in [('empty',''), ('partial','IF $VR_B :: ret TRUE; ::EIF'),
                       ('loop','WHILE $VR_B :: ret TRUE; ::EWHILE')]:
        case('BOOL269', name, '', extra=f'Bool Fcc_F(Bool $VR_B) :: {body} ::EFcc',
             compile_error=True, err='retorno Bool')
    case('BOOL269','main', source='Bool Fcc_MAIN() :: ret TRUE; ::EFcc',compile_error=True,err='Int Fcc_MAIN')
    case('BOOL269','callback', 'Psh >> Fcc_NEWTON("Fcc_F",0,1e-8,10);',lib='CALL_LIB AKSOLVER;',
         extra='Bool Fcc_F(Double $VR_X) :: ret TRUE; ::EFcc',compile_error=True,err='Double(Double)')
    case('BOOL267','all_paths','Psh >> Fcc_F(0) >> Fcc_F(1) >> Fcc_F(2);', expected='010',
         extra='Bool Fcc_F(Int $VR_N) :: IF $VR_N==0 :: ret FALSE; ELSE IF $VR_N==1 :: ret TRUE; ELSE :: ret FALSE; ::EIF ::EFcc')
    for name, use, bad in [
        ('return','ret $VR_B;',True), ('control','IF $VR_B :: ret 1; ::EIF ret 0;',True),
        ('read','Int $VR_A[2]; ret $VR_A[$VR_B];',True),
        ('write','Int $VR_A[2]; $VR_A[$VR_B]=1; ret 0;',True),
        ('overwrite','$VR_B=FALSE; ret $VR_B;',False),
        ('short','ret FALSE && $VR_B;',False), ('discard','ret FALSE;',False)]:
        # Direct zero with FE_UNDERFLOW in the same sample is always rejected.
        # A nested sample isolates its flags. Only a consumed mark may escape.
        for nested in (False, True):
            value = 'Fcc_DERIV("Fcc_IN",0,0.25)' if nested else 'Fcc_EXP(-800.0)'
            reject = not nested or bad
            helper = 'Double Fcc_IN(Double $VR_T) :: ret 1e300*Fcc_EXP($VR_T-800.0); ::EFcc' if nested else ''
            case('BOOL270', ('nested_' if nested else 'direct_')+name,
                 'Psh >> Fcc_NEWTON("Fcc_F",0,1e-8,10);',
                 lib='CALL_LIB AKMATH; CALL_LIB AKSOLVER; CALL_LIB AKFLUX;',
                 extra='Bool Fcc_ID(Bool $VR_P) :: ret $VR_P; ::EFcc\n'
                       f'Double Fcc_F(Double $VR_X) :: Bool $VR_B=Fcc_ID({value}!=0); {use} ::EFcc\n'+helper,
                 expected='' if reject else '0', rc=2 if reject else 0, err='underflow' if reject else None)
