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
    primes(case)
    integers(case)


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


MOST = 2**63-1
LEAST = '(-9223372036854775807-1)'
LISTING = 'FOR Int $VR_I=0; $VR_I<$VR_N; $VR_I++ :: Psh >> $VR_V[$VR_I] >> " "; ::EFOR'


def factors(n):
    """By trial division, for numbers whose factors but the last are small."""
    found, p = [], 2
    while p*p <= n:
        while n % p == 0:
            found.append(p)
            n //= p
        p += 1
    return found+[n]*(n > 1)


def primes(case):
    body, show, close, near, stops, rejects = forms(case, 526, 'AKMATH')

    def listed(name, call, values, size):
        body(name, f'Int $VR_V[{size}]; Int $VR_N={call}; Psh >> $VR_N >> ": "; {LISTING}', f'{len(values)}: '+''.join(f'{v} ' for v in values))

    sieve = [n for n in range(2, 2000) if all(n % p for p in range(2, math.isqrt(n)+1))]
    body('primo-ate-2000', 'Int $VR_S=0; Int $VR_Q=0; FOR Int $VR_I=-5; $VR_I<2000; $VR_I++ :: IF Fcc_ISPRIME($VR_I) :: $VR_S+=$VR_I; $VR_Q++; ::EIF ::EFOR Psh >> $VR_Q >> " " >> $VR_S;', f'{len(sieve)} {sum(sieve)}')
    # Published primes, and composites that pass the test with the first bases (OEIS A014233) or that of Fermat.
    show('primos-publicados', *[(f'Fcc_ISPRIME({n})', 1) for n in (2147483647, 2305843009213693951, 9223372036854775783, 1000000007, 1000000000000000003)])
    show('pseudoprimos', *[(f'Fcc_ISPRIME({n})', 0) for n in (561, 1681, 2047, 1373653, 25326001, 3215031751, 2152302898747, 3474749660383, 341550071728321, 3825123056546413051, 9223372036854775807)])
    show('primo-extremos', *[(f'Fcc_ISPRIME({n})', 0) for n in (LEAST, -7, 0, 1)])
    show('proximo-primo', *[(f'Fcc_NEXTPRIME({n})', p) for n, p in [(LEAST, 2), (-3, 2), (1, 2), (2, 3), (7, 11), (113, 127), (1327, 1361), (2147483646, 2147483647), (9223372036854775782, 9223372036854775783)]])
    stops('proximo-primo-overflow', 'Psh >> Fcc_NEXTPRIME(9223372036854775783);', 'overflow Int')
    for name, first, last in [('desde-negativo', -10, 30), ('extremos-inclusos', 7, 23), ('um-numero', 97, 97), ('so-dois', 2, 2), ('dois-e-tres', 2, 3), ('nenhum', 24, 28), ('par-composto', 4, 4), ('antes-de-dois', -9, 1), ('quadrado-de-primo', 1681, 1700)]:
        listed('lista-'+name, f'Fcc_PRIMES({first},{last},$VR_V)', [p for p in sieve if first <= p <= last], 20)
    listed('lista-no-fim-do-int', 'Fcc_PRIMES(9223372036854775700,9223372036854775807,$VR_V)', [9223372036854775783], 1)
    body('contagem-publicada', 'Int $VR_V[664579]; Psh >> Fcc_PRIMES(0,1000,$VR_V) >> " " >> Fcc_PRIMES(1,1000000,$VR_V) >> " " >> Fcc_PRIMES(1,10000000,$VR_V) >> " " >> $VR_V[664578];', '168 78498 664579 9999991')
    body('lista-igual-ao-teste', 'Int $VR_V[200]; FOR Int $VR_K=0; $VR_K<4; $VR_K++ :: Int $VR_A=1000000000000000000/(1+$VR_K*1000003); Int $VR_N=Fcc_PRIMES($VR_A,$VR_A+3000,$VR_V); Int $VR_J=0; FOR Int $VR_I=$VR_A; $VR_I<=$VR_A+3000; $VR_I++ :: IF Fcc_ISPRIME($VR_I) :: ASSERT $VR_V[$VR_J]==$VR_I, "primo"; $VR_J++; ::EIF ::EFOR ASSERT $VR_J==$VR_N, "quantidade"; ::EFOR Psh >> "ok";', 'ok')
    stops('lista-array-pequeno', 'Int $VR_V[3]; Fcc_PRIMES(0,10,$VR_V);', 'Fcc_PRIMES: array menor que os 4 resultados')
    stops('lista-invertida', 'Int $VR_V[3]; Fcc_PRIMES(10,0,$VR_V);', 'intervalo invalido')
    stops('lista-acima-do-limite', 'Int $VR_V[3]; Fcc_PRIMES(2,10000002,$VR_V);', 'Fcc_PRIMES aceita ate 10000000 numeros por chamada')
    stops('lista-enorme', f'Int $VR_V[3]; Fcc_PRIMES({LEAST},{MOST},$VR_V);', 'Fcc_PRIMES aceita ate 10000000 numeros por chamada')

    numbers = [1, 2, 12, 97, 360, 1024, 65536, 1000000, 999999999989, 2*3*5*7*11*13*17*19*23*29*31*37*41*43*47]
    for n in numbers:
        listed(f'fatores-{n}', f'Fcc_PRIMEFACTORS({n},$VR_V)', factors(n), 62)
    # Products of known primes, which trial division would take seconds to split.
    for name, parts in [('semiprimo', [3037000453, 3037000493]), ('quadrado-de-primo', [3037000493, 3037000493]), ('cubo-de-primo', [2097143]*3), ('maximo', [7, 7, 73, 127, 337, 92737, 649657]), ('potencia-de-dois', [2]*62), ('primo-grande', [9223372036854775783])]:
        assert math.prod(parts) <= MOST
        listed('fatores-'+name, f'Fcc_PRIMEFACTORS({math.prod(parts)},$VR_V)', parts, 62)
    for n in (1, 2, 12, 49, 97, 360, 5040):
        listed(f'divisores-{n}', f'Fcc_DIVISORS({n},$VR_V)', [k for k in range(1, n+1) if n % k == 0], 60)
    # 897612484786617600 is the Int with the most divisors (OEIS A066150).
    body('divisores-maximo', 'Int $VR_V[103680]; Int $VR_N=Fcc_DIVISORS(897612484786617600,$VR_V); FOR Int $VR_I=0; $VR_I<$VR_N; $VR_I++ :: ASSERT 897612484786617600%$VR_V[$VR_I]==0, "divide"; IF $VR_I>0 :: ASSERT $VR_V[$VR_I]>$VR_V[$VR_I-1], "ordem"; ::EIF ::EFOR Psh >> $VR_N >> " " >> $VR_V[$VR_N-1];', '103680 897612484786617600')
    for name in ('PRIMEFACTORS', 'DIVISORS', 'TOTIENT'):
        for key, n in [('zero', '0'), ('negativo', '-12'), ('minimo', LEAST)]:
            call = f'Psh >> Fcc_TOTIENT({n});' if name == 'TOTIENT' else f'Int $VR_V[9]; Fcc_{name}({n},$VR_V);'
            stops(f'{name.lower()}-{key}', call, f'Fcc_{name} requer numero maior que zero')
    stops('fatores-array-pequeno', 'Int $VR_V[2]; Fcc_PRIMEFACTORS(12,$VR_V);', 'Fcc_PRIMEFACTORS: array menor que os 3 resultados')
    stops('divisores-array-pequeno', 'Int $VR_V[5]; Fcc_DIVISORS(12,$VR_V);', 'Fcc_DIVISORS: array menor que os 6 resultados')
    body('array-de-parametro', 'Int $VR_V[8]; $VR_V[7]=5; Psh >> Fcc_USA($VR_V) >> $VR_V[0] >> $VR_V[2] >> $VR_V[3] >> $VR_V[7];', '32305', extra='Int Fcc_USA(Int $VR_A[]) :: ret Fcc_PRIMEFACTORS(12,$VR_A); ::EFcc')
    rejects('rejeita-array-de-outro-tipo', 'Double $VR_V[9]; Fcc_DIVISORS(12,$VR_V);', 'tipos incompativeis: esperado Int[], recebido Double[]')
    show('totiente', *[(f'Fcc_TOTIENT({n})', sum(math.gcd(n, k) == 1 for k in range(1, n+1))) for n in (1, 2, 9, 10, 97, 360, 1001)], ('Fcc_TOTIENT(9223372036854775783)', 9223372036854775782), ('Fcc_TOTIENT(4611686018427387904)', 2305843009213693952))


def integers(case):
    body, show, close, near, stops, rejects = forms(case, 527, 'AKMATH')
    pairs = [(48, 18), (-48, 18), (48, -18), (-48, -18), (0, 5), (5, 0), (0, 0), (17, 5), (MOST, 7), (MOST, MOST), (2**62, 2**40), (6765, 10946)]
    show('mdc', *[(f'Fcc_GCD({x},{y})', math.gcd(x, y)) for x, y in pairs], (f'Fcc_GCD({LEAST},6)', 2))
    show('mmc', *[(f'Fcc_LCM({x},{y})', math.lcm(x, y)) for x, y in [*pairs[:8], (MOST, MOST), (2**62, 2**40), (3037000493, 3037000453)]], (f'Fcc_LCM({LEAST},0)', 0))
    for name, code in [('mdc', f'Fcc_GCD({LEAST},0)'), ('mdc-minimos', f'Fcc_GCD({LEAST},{LEAST})'), ('mmc', f'Fcc_LCM({MOST},2)'), ('mmc-63-bits', 'Fcc_LCM(4611686018427387904,3)'), ('mmc-minimo', f'Fcc_LCM({LEAST},1)')]:
        stops('overflow-'+name, f'Psh >> {code};', 'overflow Int')
    body('produto-do-mdc-e-mmc', 'FOR Int $VR_A=1; $VR_A<=60; $VR_A++ :: FOR Int $VR_B=1; $VR_B<=60; $VR_B++ :: ASSERT Fcc_GCD($VR_A,$VR_B)*Fcc_LCM($VR_A,$VR_B)==$VR_A*$VR_B, "produto"; ::EFOR ::EFOR Psh >> "ok";', 'ok')
    show('paridade', *[(f'Fcc_IS{name}({n})', y) for n, even in [(8, 1), (0, 1), (-2, 1), (-3, 0), (7, 0), (MOST, 0), (LEAST, 1)] for name, y in [('EVEN', even), ('ODD', 1-even)]])
    show('perfeito', *[(f'Fcc_ISPERFECT({n})', 1) for n in (6, 28, 496, 8128, 33550336, 8589869056, 137438691328, 2305843008139952128)], *[(f'Fcc_ISPERFECT({n})', 0) for n in (LEAST, -6, 0, 1, 12, 2096128, MOST)])
    body('perfeito-pela-definicao', 'Int $VR_V[100]; FOR Int $VR_K=1; $VR_K<10000; $VR_K++ :: Int $VR_S=0; Int $VR_N=Fcc_DIVISORS($VR_K,$VR_V); FOR Int $VR_I=0; $VR_I<$VR_N-1; $VR_I++ :: $VR_S+=$VR_V[$VR_I]; ::EFOR IF $VR_S==$VR_K && $VR_K>1 :: ASSERT Fcc_ISPERFECT($VR_K), "sim"; Psh >> $VR_K >> " "; ELSE :: ASSERT !Fcc_ISPERFECT($VR_K), "nao"; ::EIF ::EFOR', '6 28 496 8128 ')
    top = 3037000499
    show('raiz-inteira', *[(f'Fcc_ISQRT({n})', math.isqrt(n)) for n in (0, 1, 2, 3, 4, 10, 99, 100, 2**52-1, 2**53+1, top**2-1, top**2, top**2+1, 3037000498**2-1, MOST)])
    show('quadrado', *[(f'Fcc_ISPERFECTSQUARE({n})', int(math.isqrt(n)**2 == n)) for n in (0, 1, 2, 49, 50, top**2-1, top**2, top**2+1, MOST)], ('Fcc_ISPERFECTSQUARE(-4)', 0), (f'Fcc_ISPERFECTSQUARE({LEAST})', 0))
    stops('raiz-de-negativo', 'Psh >> Fcc_ISQRT(-1);', 'Fcc_ISQRT requer numero nao negativo')
    show('potencia-modular', *[(f'Fcc_MODPOW({b},{e},{m})', pow(b, e, m)) for b, e, m in [(2, 10, 1000), (-2, 3, 7), (0, 0, 5), (0, 0, 1), (0, 9, 5), (5, 0, 7), (7, MOST, 1), (3, MOST, MOST), (MOST-1, MOST-1, MOST), (-MOST, 5, MOST-24), (123456789, 987654321, 1000000007)]], (f'Fcc_MODPOW({LEAST},3,10)', pow(-2**63, 3, 10)))
    for name, code in [('expoente', 'Fcc_MODPOW(2,-1,7)'), ('modulo-zero', 'Fcc_MODPOW(2,3,0)'), ('modulo-negativo', 'Fcc_MODPOW(2,3,-7)')]:
        stops('potencia-modular-'+name, f'Psh >> {code};', 'Fcc_MODPOW requer expoente nao negativo e modulo maior que zero')
    show('inverso-modular', *[(f'Fcc_MODINV({x},{m})', pow(x, -1, m)) for x, m in [(3, 11), (-3, 11), (14, 11), (1, 2), (10, 17), (2, MOST), (MOST-1, MOST), (123456789, 1000000007)]], (f'Fcc_MODINV({LEAST},7)', pow(-2**63, -1, 7)))
    for name, code, err in [('nao-coprimos', 'Fcc_MODINV(4,10)', 'numeros primos entre si'), ('zero', 'Fcc_MODINV(0,7)', 'numeros primos entre si'), ('modulo-um', 'Fcc_MODINV(3,1)', 'modulo maior que 1'), ('modulo-negativo', 'Fcc_MODINV(3,-7)', 'modulo maior que 1')]:
        stops('inverso-modular-'+name, f'Psh >> {code};', 'Fcc_MODINV requer '+err)
    body('nome-livre', 'Psh >> Fcc_GCD(4) >> Fcc_ISPRIME();', '83', extra='Int Fcc_GCD(Int $VR_X) :: ret 2*$VR_X; ::EFcc\nInt Fcc_ISPRIME() :: ret 3; ::EFcc')
    rejects('rejeita-sem-importar', 'Psh >> Fcc_GCD(4,6);', 'funcao inexistente: Fcc_GCD; importe CALL_LIB AKMATH;', header='')
    rejects('rejeita-tipo', 'Psh >> Fcc_ISPRIME("7");', 'tipos incompativeis: esperado Int, recebido Str')
    case('LIB527', 'em-metodo', 'Psh >> (Fcc_ABS(Fcc_BISECTION("Fcc_F",0.0,20.0,1e-12,200)-6.0)<1e-10);', lib='CALL_LIB AKSOLVER;\nCALL_LIB AKMATH;\n', extra='Double Fcc_F(Double $VR_X) :: Int $VR_V[4]; ret $VR_X-Fcc_GCD(48,18)*Fcc_ISQRT(3)+Fcc_PRIMEFACTORS(8,$VR_V)-3; ::EFcc\n', expected='1')
