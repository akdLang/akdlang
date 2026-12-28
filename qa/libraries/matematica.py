"""AKMATH: rounding to decimal places (TECH-009) and inverse trigonometry.
Expected values come from Python, whose rounding also uses the exact binary
value, and from exact identities."""
import math
from base import forms


def register(case):
    body, show, close, near, stops, rejects = forms(case, 445, 'AKMATH')
    points = [(33.212, 2), (33.215, 2), (2.5, 0), (3.5, 0), (-2.5, 0), (0.125, 2), (2.675, 2), (1e22, 3), (123456789.987654, 4), (-1234.5678, 3), (0.1, 20), (1e-99, 100), (2.5e-300, 100), (1.7976931348623157e308, 100)]
    show('casas-decimais', *[(f'(Fcc_ROUND({x!r},{n})=={round(x, n)!r})', 1) for x, n in points if n < 100])
    show('casas-no-limite', *[(f'(Fcc_ROUND({x!r},100)=={float(f"{x:.100f}")!r})', 1) for x, n in points if n == 100])
    show('inteiro-aceito', ('Fcc_ROUND(7,2)', 7), ('Fcc_ROUND(0,0)', 0))
    show('sem-zero-negativo', ('1.0/Fcc_ROUND(-0.001,2)>0', 1))
    show('nao-finito-passa', ('Fcc_ISNAN(Fcc_ROUND(0.0/0.0,2))', 1), ('Fcc_ISFINITE(Fcc_ROUND(1.0/0.0,2))', 0))
    case('LIB445', 'concorda-com-o-texto', 'Int $VR_I; FOR $VR_I=-2000; $VR_I<=2000; $VR_I++ :: Double $VR_X=$VR_I*0.005; ASSERT Fcc_ROUND($VR_X,2)==Double(Fcc_FMTFIXED($VR_X,2)), "texto e numero"; ::EFOR Psh >> "ok";', lib='CALL_LIB AKMATH;\nCALL_LIB AKFORMAT;\n', expected='ok')
    for name, places in [('negativas', -1), ('demais', 101)]:
        stops('rejeita-casas-'+name, f'Fcc_ROUND(1.5,{places});', 'casas decimais entre 0 e 100')
    body('nome-livre', 'Psh >> Fcc_ROUND(4) >> Fcc_ATAN();', '83', extra='Int Fcc_ROUND(Int $VR_X) :: ret 2*$VR_X; ::EFcc\nInt Fcc_ATAN() :: ret 3; ::EFcc')
    case('LIB445', 'pelo-nome-antigo-math', 'Psh >> Fcc_ROUND(1.25,1);', lib='CALL_LIB MATH;\n', number=1.2)
    rejects('rejeita-sem-importar', 'Psh >> Fcc_ROUND(1.5,1);', 'funcao inexistente: Fcc_ROUND; importe CALL_LIB AKMATH;', header='')
    rejects('rejeita-tipo', 'Psh >> Fcc_ROUND("1.5",1);', 'tipos incompativeis: esperado Double, recebido Str')

    near('inversas', *[(f'Fcc_{name}({x!r})', f(x), 1e-15) for name, f in [('ASIN', math.asin), ('ACOS', math.acos), ('ATAN', math.atan)] for x in (-1.0, -0.5, 0.0, 0.3, 1.0)], ('Fcc_ATAN(1e300)', math.pi/2, 1e-15))
    near('quadrantes', *[(f'Fcc_ATAN2({y!r},{x!r})', math.atan2(y, x), 1e-15) for y, x in [(1.0, 1.0), (1.0, -1.0), (-1.0, -1.0), (-1.0, 1.0), (0.0, -1.0), (0.0, 1.0), (2.0, 0.0), (-2.0, 0.0), (0.0, 0.0)]])
    show('fora-do-dominio', ('Fcc_ISNAN(Fcc_ASIN(1.5))', 1), ('Fcc_ISNAN(Fcc_ACOS(-1.5))', 1), ('Fcc_ISNAN(Fcc_ATAN(0.0/0.0))', 1))
    case('LIB445', 'dentro-de-metodo', 'Psh >> (Fcc_ABS(Fcc_BISECTION("Fcc_F",0.0,1.0,1e-12,100)-0.5)<1e-11);', lib='CALL_LIB AKSOLVER;\nCALL_LIB AKMATH;\n', extra='Double Fcc_F(Double $VR_X) :: ret Fcc_ASIN($VR_X)-PI/6; ::EFcc\n', expected='1')
    case('LIB445', 'rejeita-underflow-em-metodo', 'Fcc_NEWTON("Fcc_F",0,1e-8,10);', lib='CALL_LIB AKSOLVER;\nCALL_LIB AKMATH;\n', extra='Double Fcc_F(Double $VR_X) :: ret Fcc_ROUND(Fcc_EXP(-800),2); ::EFcc\n', expected='', rc=2, err='underflow')
