"""AKMAG: number theory and combinatorics with BigInt. Expected values come
from the exact integers of Python, by another formula where there is one, and
from published primes and composites. Python does not use GMP."""
import math
import sys
from base import forms

LIMIT = 'limite de precisao AKMAG excedido'
MOST = 2**63-1
sys.set_int_max_str_digits(5000)  # 16384 bits have 4933 digits


def register(case):
    arithmetic(case)
    sequences(case)


def big(n):
    """A BigInt of the program, from its digits."""
    return f'Fcc_BIGINT("{n}")'


def natural(stops, *calls):
    for name, call in calls:
        stops('rejeita-negativo-'+name, f'Psh >> {call};', f'{call.split("(")[0]} requer numero nao negativo')


def arithmetic(case):
    body, show, close, near, stops, rejects = forms(case, 534, 'AKMAG')
    top = 2**16384-1
    show('exemplos', (f'Fcc_BIGLCM({big(12)},{big(18)})', 36), (f'Fcc_BIGISPRIME({big(97)})', 2), (f'Fcc_BIGNEXTPRIME({big(7)})', 11), (f'Fcc_BIGMODPOW({big(2)},{big(10)},{big(1000)})', 24),
         (f'Fcc_BIGMODINV({big(3)},{big(11)})', 4), (f'Fcc_BIGSQRT({big(10)})', 3))

    pairs = [(0, 0), (0, 5), (7, 0), (1, 1), (-4, 6), (4, -6), (-4, -6), (21, 6), (2**64, 2**65), (10**30, 6**40), (3**200, 5**150), (MOST, MOST-1)]
    show('lcm', *[(f'Fcc_BIGLCM({big(x)},{big(y)})', math.lcm(x, y)) for x, y in pairs])
    show('lcm-no-limite', (f'Fcc_BIGLCM({big(top)},{big(-top)})', top), (f'Fcc_BIGLCM({big(2**8191)},{big(2**8192-1)})', 2**8191*(2**8192-1)))
    stops('lcm-acima-do-limite', f'Psh >> Fcc_BIGLCM({big(top)},{big(2)});', LIMIT)
    # Bits that add up to one more than the limit, with a product that fits or not.
    show('lcm-na-fronteira', (f'Fcc_BIGLCM({big(2**8192)},{big(2**8191+1)})', 2**8192*(2**8191+1)))
    stops('lcm-logo-acima', f'Psh >> Fcc_BIGLCM({big(2**8193-1)},{big(2**8192-1)});', LIMIT)

    small = [n for n in range(-3, 200)]
    prime = lambda n: n > 1 and all(n % d for d in range(2, math.isqrt(n)+1))
    body('primo-pequenos', ''.join(f'Psh >> Fcc_BIGISPRIME({big(n)});' for n in small), ''.join('2' if prime(n) else '0' for n in small))
    show('primo-comprovado-ate-64-bits', *[(f'Fcc_BIGISPRIME({big(n)})', 2) for n in (MOST-24, 2**63+29, 2**64-59)], *[(f'Fcc_BIGISPRIME({big(n)})', 0) for n in (MOST, 2**64-1, 2**64-57)])
    # Mersenne primes, and the primes after 2^64 and 10^100, all published.
    show('primo-provavel', *[(f'Fcc_BIGISPRIME({big(n)})', 1) for n in (2**64+13, 2**89-1, 2**127-1, 2**521-1, 2**2203-1, 10**100+267)])
    # Carmichael numbers, strong pseudoprimes to the first bases, squares and products of large primes.
    composites = [561, 1105, 1729, 3215031751, 341550071728321, 3825123056546413051, 318665857834031151167461, 3317044064679887385961981, (2**89-1)**2, (2**89-1)*(2**127-1), 2**67-1, 2**128+1, 2**1024+1, top, 2**16383]
    show('composto', *[(f'Fcc_BIGISPRIME({big(n)})', 0) for n in composites])
    show('negativo-nao-e-primo', *[(f'Fcc_BIGISPRIME({big(-n)})', 0) for n in (2, 97, 2**64+13, 2**127-1)])

    show('proximo-primo', *[(f'Fcc_BIGNEXTPRIME({big(n)})', p) for n, p in [(0, 2), (1, 2), (2, 3), (3, 5), (13, 17), (113, 127), (1327, 1361), (-5, 2), (-2**80, 2), (2**63, 2**63+29), (2**64-59, 2**64+13), (2**64, 2**64+13), (10**100, 10**100+267), (2**127-2, 2**127-1)]])
    body('proximo-primo-sem-pular', 'BigInt $VR_P=Fcc_BIGINT("0"); Int $VR_N=0; FOR Int $VR_I=2; $VR_I<=2000; $VR_I++ :: BigInt $VR_X=Fcc_BIGCOMBINATION($VR_I,1); IF Fcc_BIGISPRIME($VR_X)>0 :: $VR_P=Fcc_BIGNEXTPRIME($VR_P); ASSERT Fcc_BIGCMP($VR_P,$VR_X)==0, "primo"; $VR_N++; ::EIF ::EFOR Psh >> $VR_N;', '303')

    triples = [(2, 0, 7), (0, 0, 7), (0, 5, 7), (5, 3, 1), (0, 0, 1), (-2, 3, 7), (-2, 4, 7), (7, 10**40, 10**9+7), (3, 2**200, 2**127-1), (10**50, 10**20, 10**30+57), (2, 2**127-2, 2**127-1), (6, 100, 2**100), (12345, 67890, 2**64)]
    show('potencia-modular', *[(f'Fcc_BIGMODPOW({big(b)},{big(e)},{big(m)})', pow(b, e, m)) for b, e, m in triples])
    show('potencia-modular-no-limite', (f'Fcc_BIGMODPOW({big(top-1)},{big(3)},{big(top)})', pow(top-1, 3, top)), (f'Fcc_BIGMODPOW({big(3)},{big(top)},{big(1000003)})', pow(3, top, 1000003)))
    for name, e, m in [('expoente-negativo', -1, 7), ('modulo-zero', 2, 0), ('modulo-negativo', 2, -7)]:
        stops('potencia-rejeita-'+name, f'Psh >> Fcc_BIGMODPOW({big(2)},{big(e)},{big(m)});', 'Fcc_BIGMODPOW requer expoente nao negativo e modulo maior que zero')

    show('inverso-modular', *[(f'Fcc_BIGMODINV({big(n)},{big(m)})', pow(n, -1, m)) for n, m in [(1, 2), (10, 11), (-3, 11), (14, 11), (3, 10**40), (2**100, 2**127-1), (10**60, 10**9+7), (top-1, top)]])
    for name, n, m, text in [('modulo-um', 3, 1, 'modulo maior que 1'), ('modulo-zero', 3, 0, 'modulo maior que 1'), ('modulo-negativo', 3, -11, 'modulo maior que 1'), ('fator-comum', 6, 9, 'numeros primos entre si'), ('zero', 0, 7, 'numeros primos entre si'), ('multiplo', 22, 11, 'numeros primos entre si')]:
        stops('inverso-rejeita-'+name, f'Psh >> Fcc_BIGMODINV({big(n)},{big(m)});', 'Fcc_BIGMODINV requer '+text)

    roots = [0, 1, 2, 3, 4, 8, 9, 15, 16, 17, MOST, 10**40, 10**40-1, 10**40+1, 10**41, top]
    show('raiz', *[(f'Fcc_BIGSQRT({big(n)})', math.isqrt(n)) for n in roots])
    natural(stops, ('raiz', f'Fcc_BIGSQRT({big(-1)})'))

    body('nome-livre', 'Psh >> Fcc_BIGSQRT(4) >> Fcc_BIGLCM();', '83', extra='Int Fcc_BIGSQRT(Int $VR_X) :: ret 2*$VR_X; ::EFcc\nInt Fcc_BIGLCM() :: ret 3; ::EFcc')
    rejects('rejeita-sem-importar', 'Psh >> Fcc_BIGSQRT(4);', 'funcao inexistente: Fcc_BIGSQRT; importe CALL_LIB AKMAG;', header='')
    rejects('rejeita-tipo', 'Psh >> Fcc_BIGISPRIME(97);', 'tipos incompativeis: esperado BigInt, recebido Int')
    stops('rejeita-nulo', 'BigInt $VR_X; Psh >> Fcc_BIGISPRIME($VR_X);', 'BigInt nao inicializado')


def sequences(case):
    body, show, close, near, stops, rejects = forms(case, 535, 'AKMAG')
    show('exemplos', ('Fcc_BIGFIBONACCI(100)', 354224848179261915075), ('Fcc_BIGCOMBINATION(10,3)', 120), ('Fcc_BIGPERMUTATION(10,3)', 720), ('Fcc_BIGCATALAN(4)', 14))

    terms = [0, 1]
    while len(terms) <= 23602:
        terms.append(terms[-1]+terms[-2])
    assert terms[23601].bit_length() == 16384 and terms[23602].bit_length() == 16385
    show('fibonacci', *[(f'Fcc_BIGFIBONACCI({n})', terms[n]) for n in [*range(13), 92, 93, 94, 1000, 10000]])
    show('fibonacci-ultimo', ('Fcc_BIGFIBONACCI(23601)', terms[23601]))
    # The recurrence of the program itself, with sums of BigInt.
    body('fibonacci-recorrencia', 'BigInt $VR_A=Fcc_BIGINT("0"); BigInt $VR_B=Fcc_BIGINT("1"); FOR Int $VR_I=0; $VR_I<=500; $VR_I++ :: ASSERT Fcc_BIGCMP(Fcc_BIGFIBONACCI($VR_I),$VR_A)==0, "termo"; BigInt $VR_C=Fcc_BIGADD($VR_A,$VR_B); $VR_A=$VR_B; $VR_B=$VR_C; ::EFOR Psh >> "ok";', 'ok')

    catalan = lambda n: math.comb(2*n, n)-math.comb(2*n, n+1)
    assert catalan(8202).bit_length() <= 16384 < catalan(8203).bit_length()
    show('catalan', *[(f'Fcc_BIGCATALAN({n})', catalan(n)) for n in [*range(12), 35, 36, 100, 1000]])
    show('catalan-ultimo', ('Fcc_BIGCATALAN(8202)', catalan(8202)))

    chosen = [(0, 0), (1, 0), (1, 1), (5, 5), (5, 4), (66, 33), (67, 33), (100, 50), (1000, 3), (1000, 997), (10**18, 2), (MOST, 0), (MOST, 1), (MOST, MOST), (MOST, MOST-1), (MOST, 5), (16000, 8000)]
    show('combinacao', *[(f'Fcc_BIGCOMBINATION({n},{k})', math.comb(n, min(k, n-k))) for n, k in chosen])
    body('combinacao-triangulo-de-pascal', 'FOR Int $VR_N=1; $VR_N<=60; $VR_N++ :: FOR Int $VR_K=1; $VR_K<$VR_N; $VR_K++ :: ASSERT Fcc_BIGCMP(Fcc_BIGCOMBINATION($VR_N,$VR_K),Fcc_BIGADD(Fcc_BIGCOMBINATION($VR_N-1,$VR_K-1),Fcc_BIGCOMBINATION($VR_N-1,$VR_K)))==0, "pascal"; ::EFOR ::EFOR Psh >> "ok";', 'ok')
    ordered = [(0, 0), (1, 0), (1, 1), (5, 5), (5, 4), (20, 20), (21, 21), (100, 40), (1000, 100), (10**18, 3), (MOST, 0), (MOST, 1), (MOST, 260)]
    show('permutacao', *[(f'Fcc_BIGPERMUTATION({n},{k})', math.perm(n, k)) for n, k in ordered])
    show('permutacao-e-fatorial', *[(f'Fcc_BIGCMP(Fcc_BIGPERMUTATION({n},{n}),Fcc_BIGFACT({n}))', 0) for n in (0, 1, 50, 1000)])

    # The last value that fits and the first that does not.
    most = max(n for n in range(16380, 16420) if math.comb(n, n//2).bit_length() <= 16384)
    show('combinacao-ultima', (f'Fcc_BIGCOMBINATION({most},{most//2})', math.comb(most, most//2)))
    last = max(n for n in range(1700, 1800) if math.factorial(n).bit_length() <= 16384)
    show('permutacao-ultima', (f'Fcc_BIGPERMUTATION({last},{last})', math.factorial(last)))
    # Far above the limit, the program must stop at once and without memory.
    for name, call in [('fibonacci', 'Fcc_BIGFIBONACCI(23602)'), ('fibonacci-enorme', f'Fcc_BIGFIBONACCI({MOST})'), ('catalan', 'Fcc_BIGCATALAN(8203)'), ('catalan-enorme', f'Fcc_BIGCATALAN({MOST})'),
                       ('combinacao', f'Fcc_BIGCOMBINATION({most+1},{(most+1)//2})'), ('combinacao-enorme', f'Fcc_BIGCOMBINATION({MOST},{MOST//2})'),
                       ('permutacao', f'Fcc_BIGPERMUTATION({last+1},{last+1})'), ('permutacao-enorme', f'Fcc_BIGPERMUTATION({MOST},{MOST})')]:
        stops('limite-'+name, f'Psh >> {call};', LIMIT)
    natural(stops, ('fibonacci', 'Fcc_BIGFIBONACCI(-1)'), ('catalan', f'Fcc_BIGCATALAN(-{MOST}-1)'))
    for name in ('COMBINATION', 'PERMUTATION'):
        for what, n, k in [('k-maior', 3, 4), ('k-negativo', 3, -1), ('n-negativo', -3, 0)]:
            stops(f'{name.lower()}-rejeita-{what}', f'Psh >> Fcc_BIG{name}({n},{k});', 'combinatoria requer 0 <= k <= n')
    body('muitos-objetos', 'BigInt $VR_X; FOR Int $VR_I=0; $VR_I<9000; $VR_I++ :: $VR_X=Fcc_BIGCATALAN($VR_I%50); ::EFOR Psh >> $VR_X;', str(catalan(8999 % 50)))
    body('nome-livre', 'Psh >> Fcc_BIGCATALAN(4) >> Fcc_BIGFIBONACCI();', '83', extra='Int Fcc_BIGCATALAN(Int $VR_X) :: ret 2*$VR_X; ::EFcc\nInt Fcc_BIGFIBONACCI() :: ret 3; ::EFcc')
    rejects('rejeita-sem-importar', 'Psh >> Fcc_BIGCATALAN(4);', 'funcao inexistente: Fcc_BIGCATALAN; importe CALL_LIB AKMAG;', header='')
    rejects('rejeita-tipo', 'Psh >> Fcc_BIGFIBONACCI("5");', 'tipos incompativeis: esperado Int, recebido Str')
    # Inside a method, the tracked entry of the program calls the library.
    case('LIB535', 'em-metodo', 'Psh >> (Fcc_ABS(Fcc_BISECTION("Fcc_F",0.0,20.0,1e-12,200)-6.5)<1e-10);', lib='CALL_LIB AKSOLVER;\nCALL_LIB AKMATH;\nCALL_LIB AKMAG;\n', extra='Double Fcc_F(Double $VR_X) :: ret $VR_X-6.5+Fcc_BIGCMP(Fcc_BIGFIBONACCI(10),Fcc_BIGINT("55")); ::EFcc\n', expected='1')
