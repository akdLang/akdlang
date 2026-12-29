"""AKMATH: rounding to decimal places (TECH-009) and inverse trigonometry.
Expected values come from Python, whose rounding also uses the exact binary
value, and from exact identities."""
import math
from pathlib import Path
from base import forms

REFERENCE = [line.split('\t') for line in (Path(__file__).parent/'akmath.tsv').read_text().splitlines() if line[0] != '#']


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

    elementary(case)
    hyperbolic(case)


# The smallest positive Double. A literal cannot be so small.
TINY = '(2.2250738585072014e-308/4503599627370496)'


def references(near, names):
    """Values with 60 digits, from another library, by relative distance."""
    for name in names.split():
        near('referencia-'+name.lower(), *[(f'Fcc_{name}({args})', float(value), max(abs(float(value))*1e-15, 2.3e-308)) for function, args, value in REFERENCE if function == name])


def elementary(case):
    body, show, close, near, stops, rejects = forms(case, 524, 'AKMATH')
    nan, inf = '(0.0/0.0)', '(1.0/0.0)'
    is_nan = lambda *calls: [(f'Fcc_ISNAN({x})', 1) for x in calls]
    references(near, 'CBRT NROOT LOG2 LOGBASE LOG1P EXPM1 HYPOT')
    show('raiz-cubica-exata', *[(f'(Fcc_CBRT({x**3})=={x})', 1) for x in (-8, -2, 0, 1, 3, 5, 10, 1000)])
    show('raiz-exata', *[(f'(Fcc_NROOT({float(x**n)!r},{n})=={x})', 1) for x, n in [(2, 5), (3, 4), (-2, 5), (-3, 3), (7, 1), (10, 10), (5, 2), (2, 1000)]])
    show('raiz-limites', ('Fcc_NROOT(0.0,3)', 0), (f'Fcc_ISINF(Fcc_NROOT({inf},2))', 1), (f'(Fcc_NROOT(-{inf},3)<0)', 1), ('(Fcc_NROOT(2.0,9223372036854775807)==1)', 1))
    show('raiz-fora-do-dominio', *is_nan('Fcc_NROOT(4.0,0)', 'Fcc_NROOT(4.0,-2)', 'Fcc_NROOT(-4.0,2)', f'Fcc_NROOT(-{inf},4)', f'Fcc_NROOT({nan},3)', f'Fcc_NROOT({nan},1)'))
    show('log-exato', *[(f'(Fcc_LOG2({float(2.0**k)!r})=={k})', 1) for k in (-3, 0, 1, 3, 1023)], (f'(Fcc_LOG2({TINY})==-1074)', 1), *[(f'(Fcc_LOGBASE({float(b**k)!r},{b})=={k})', 1) for b, k in [(3, 4), (10, 3), (10, 15), (5, 3), (7, 10), (2, 40), (6, 0)]])
    show('log-limites', *[(f'(Fcc_ISINF({x}) && {x}{sign}0)', 1) for x, sign in [('Fcc_LOG2(0.0)', '<'), ('Fcc_LOG1P(-1.0)', '<'), ('Fcc_LOGBASE(0.0,2.0)', '<'), ('Fcc_LOGBASE(0.0,0.5)', '>'), (f'Fcc_LOGBASE({inf},2.0)', '>'), ('Fcc_EXPM1(1000.0)', '>')]], (f'Fcc_EXPM1(-{inf})', -1))
    show('log-fora-do-dominio', *is_nan('Fcc_LOG2(-1.0)', 'Fcc_LOG1P(-1.5)', 'Fcc_LOGBASE(-1.0,2.0)', 'Fcc_LOGBASE(8.0,1.0)', 'Fcc_LOGBASE(1.0,1.0)', 'Fcc_LOGBASE(8.0,0.0)', 'Fcc_LOGBASE(8.0,-2.0)', f'Fcc_LOGBASE(8.0,{inf})', f'Fcc_LOGBASE(8.0,{nan})', f'Fcc_LOGBASE({nan},2.0)'))
    show('sinal', *[(f'Fcc_SIGN({x})', y) for x, y in [('-7', -1), ('0', 0), ('-0.0', 0), (TINY, 1), ('-'+TINY, -1), (inf, 1), ('-'+inf, -1), ('9223372036854775807', 1)]], ('Fcc_SIGN(-2.5)+10', 9))
    stops('sinal-de-nan', f'Psh >> Fcc_SIGN({nan});', 'Fcc_SIGN nao aceita NaN')
    show('truncar', *[(f'(Fcc_TRUNC({x!r})=={float(math.trunc(x))!r})', 1) for x in (-2.7, 2.7, -0.5, 0.0, 9.5, 1e300, -4503599627370495.5)], (f'Fcc_ISINF(Fcc_TRUNC({inf}))', 1), *is_nan(f'Fcc_TRUNC({nan})'))
    show('fracao', *[(f'(Fcc_FRAC({x!r})=={math.fmod(x, 1)!r})', 1) for x in (-2.75, 2.75, 0.1, -0.1, 3.0, 1e300, -4503599627370495.5)], (f'(Fcc_FRAC({TINY})=={TINY})', 1), *is_nan(f'Fcc_FRAC({inf})', f'Fcc_FRAC({nan})'))
    show('hipotenusa', ('(Fcc_HYPOT(3,4)==5)', 1), ('(Fcc_HYPOT(-5.0,12.0)==13)', 1), *[(f'(Fcc_HYPOT({3*2.0**k!r},{4*2.0**k!r})=={5*2.0**k!r})', 1) for k in (600, -600)], ('Fcc_HYPOT(0,0)', 0), (f'Fcc_ISINF(Fcc_HYPOT({inf},{nan}))', 1), ('Fcc_ISINF(Fcc_HYPOT(1.5e308,1.5e308))', 1), *is_nan(f'Fcc_HYPOT(1.0,{nan})'))
    show('infinito', *[(f'Fcc_ISINF({x})', y) for x, y in [(inf, 1), ('-'+inf, 1), (nan, 0), ('0', 0), ('1.7976931348623157e308', 0)]])
    body('nome-livre', 'Psh >> Fcc_SIGN(4) >> Fcc_TRUNC();', '83', extra='Int Fcc_SIGN(Int $VR_X) :: ret 2*$VR_X; ::EFcc\nInt Fcc_TRUNC() :: ret 3; ::EFcc')
    rejects('rejeita-sem-importar', 'Psh >> Fcc_LOG2(8.0);', 'funcao inexistente: Fcc_LOG2; importe CALL_LIB AKMATH;', header='')
    rejects('rejeita-tipo', 'Psh >> Fcc_CBRT("8");', 'tipos incompativeis: esperado Double, recebido Str')
    rejects('rejeita-ordem-ausente', 'Psh >> Fcc_NROOT(8.0);', "esperado ','")
    solver = 'CALL_LIB AKSOLVER;\nCALL_LIB AKMATH;\n'
    for name, function, root in [('cbrt', 'Fcc_CBRT($VR_X)-2.0', 8.0), ('nroot', 'Fcc_NROOT($VR_X,4)-2.0', 16.0), ('log2', 'Fcc_LOG2($VR_X)-3.0', 8.0), ('logbase', 'Fcc_LOGBASE($VR_X,3.0)-2.0', 9.0), ('log1p', 'Fcc_LOG1P($VR_X)-Fcc_LN(3.0)', 2.0), ('hypot', 'Fcc_HYPOT($VR_X,4.0)-5.0', 3.0)]:
        case('LIB524', 'em-metodo-'+name, f'Psh >> (Fcc_ABS(Fcc_BISECTION("Fcc_F",1.5,20.0,1e-12,200)-{root!r})<1e-10);', lib=solver, extra=f'Double Fcc_F(Double $VR_X) :: ret {function}; ::EFcc\n', expected='1')
    case('LIB524', 'rejeita-underflow-em-metodo', 'Fcc_NEWTON("Fcc_F",0,1e-8,10);', lib=solver, extra='Double Fcc_F(Double $VR_X) :: ret Fcc_CBRT(Fcc_EXP(-800)); ::EFcc\n', expected='', rc=2, err='underflow')


def hyperbolic(case):
    body, show, close, near, stops, rejects = forms(case, 525, 'AKMATH')
    nan, inf = '(0.0/0.0)', '(1.0/0.0)'
    references(near, 'SINH COSH TANH ASINH ACOSH ATANH')
    show('valores-exatos', *[(f'Fcc_{name}({x})', y) for name, x, y in [('SINH', 0, 0), ('COSH', 0, 1), ('TANH', 0, 0), ('ASINH', 0, 0), ('ACOSH', 1, 0), ('ATANH', 0, 0), ('TANH', 800, 1), ('TANH', -800, -1), ('TANH', inf, 1)]])
    near('identidade', *[(f'Fcc_COSH({x!r})*Fcc_COSH({x!r})-Fcc_SINH({x!r})*Fcc_SINH({x!r})', 1.0, 1e-13) for x in (-3.0, -0.1, 0.0, 1.0, 2.5)])
    near('inversas', *[(f'Fcc_{inverse}(Fcc_{name}({x!r}))', x, 1e-14) for name, inverse, points in [('SINH', 'ASINH', (-5.0, 0.25, 5.0)), ('COSH', 'ACOSH', (0.5, 5.0)), ('TANH', 'ATANH', (-1.0, 0.25, 1.0))] for x in points])
    show('simetria', *[(f'(Fcc_{name}(-{x})=={sign}Fcc_{name}({x}))', 1) for name, sign in [('SINH', '-'), ('COSH', ''), ('TANH', '-'), ('ASINH', '-'), ('ATANH', '-')] for x in (0.3, 0.9)])
    show('limites', *[(f'(Fcc_ISINF({x}) && {x}{sign}0)', 1) for x, sign in [('Fcc_SINH(1000.0)', '>'), ('Fcc_SINH(-1000.0)', '<'), ('Fcc_COSH(-1000.0)', '>'), ('Fcc_ATANH(1.0)', '>'), ('Fcc_ATANH(-1.0)', '<'), (f'Fcc_ASINH(-{inf})', '<'), (f'Fcc_ACOSH({inf})', '>')]])
    show('fora-do-dominio', *[(f'Fcc_ISNAN({x})', 1) for x in ('Fcc_ACOSH(0.999)', 'Fcc_ACOSH(-2.0)', 'Fcc_ATANH(1.001)', 'Fcc_ATANH(-2.0)', *[f'Fcc_{name}({nan})' for name in ('SINH', 'COSH', 'TANH', 'ASINH', 'ACOSH', 'ATANH')])])
    solver = 'CALL_LIB AKSOLVER;\nCALL_LIB AKMATH;\n'
    for name, inverse in [('SINH', 'ASINH'), ('COSH', 'ACOSH'), ('TANH', 'ATANH')]:
        case('LIB525', 'em-metodo-'+name.lower(), f'Psh >> (Fcc_ABS(Fcc_BISECTION("Fcc_F",0.1,2.0,1e-12,200)-1.0)<1e-10);', lib=solver, extra=f'Double Fcc_F(Double $VR_X) :: ret Fcc_{inverse}(Fcc_{name}($VR_X))-1.0; ::EFcc\n', expected='1')
    case('LIB525', 'sem-underflow-falso-em-metodo', 'Psh >> (Fcc_ABS(Fcc_BISECTION("Fcc_F",-1.0,2.0,1e-12,200)-0.5)<1e-10);', lib=solver, extra='Double Fcc_F(Double $VR_X) :: ret $VR_X-Fcc_TANH(800.0)/2+Fcc_SINH(1e-300)+Fcc_ASINH(1e-300)+Fcc_ATANH(1e-300)+Fcc_LOG1P(1e-300)+Fcc_EXPM1(-800.0)+1.0; ::EFcc\n', expected='1')
