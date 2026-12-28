"""AKGEOMATH, AKUNIT, AKPHYS, AKASTRO, AKOPT and AKODE. Oracles: independent
formulas in Python, exact solutions and examples published by Meeus
(Astronomical Algorithms) and Vallado (Fundamentals of Astrodynamics)."""
import itertools
import math
import random
from fractions import Fraction
from base import forms, text

pi = math.pi


def vector(name, values):
    return f'Vector $VT_{name}[{len(values)}] = {{' + ','.join(repr(float(x)) for x in values) + '}; '


def matrix(name, rows):
    return f'Matrix $VT_{name}[{len(rows)}][{len(rows[0])}] = {{' + ','.join('{' + ','.join(repr(float(x)) for x in r) + '}' for r in rows) + '}; '


def register(case):
    geometry(case)
    units(case)
    physics(case)
    astronomy(case)
    optimization(case)
    equations(case)


def geometry(case):
    body, show, close, near, stops, rejects = forms(case, 427, 'AKGEOMATH AKMATH AKTRIX')
    P = lambda *v: f'Fcc_POINT{len(v)}(' + ','.join(repr(float(x)) for x in v) + ')'
    at = lambda expr, want, tol=1e-14: [(f'$VT_R[{i}]', float(w), tol * max(1, abs(w))) for i, w in enumerate(want)]

    def vec(name, expr, want, tol=1e-14, setup=''):
        near(name, *at(expr, want, tol), setup=setup + f'Vector $VT_R[1]; $VT_R={expr}; ')
    near('medidas-planas', ('Fcc_DEG2RAD(180)', pi, 0), ('Fcc_RAD2DEG(PI/6)', 30.0, 1e-14), ('Fcc_WRAPANGLE(7)', 7-2*pi, 1e-15), ('Fcc_WRAPANGLE(-PI)', -pi, 0), ('Fcc_CIRCLEAREA(2)', 4*pi, 1e-14), ('Fcc_CIRCLELENGTH(2)', 4*pi, 1e-14), ('Fcc_SECTORAREA(2,PI/2)', pi, 1e-15), ('Fcc_ELLIPSEAREA(2,3)', 6*pi, 1e-14), ('Fcc_TRAPAREA(5,3,2)', 8.0, 0), ('Fcc_HERON(3,4,5)', 6.0, 0), ('Fcc_HERON(1,2,3)', 0.0, 0), ('Fcc_HERON(100000,99999.9999979,0.0000029)', 0.10000000000000001, 1e-7),
         (f'Fcc_TRIANGLEAREA({P(0,0)},{P(4,0)},{P(1,3)})', 6.0, 0), (f'Fcc_TRIANGLEAREA({P(1,0,0)},{P(0,1,0)},{P(0,0,1)})', math.sqrt(3)/2, 1e-15))
    near('solidos', ('Fcc_SPHEREAREA(3)', 36*pi, 1e-13), ('Fcc_SPHEREVOLUME(3)', 36*pi, 1e-13), ('Fcc_CYLINDERAREA(2,5)', 28*pi, 1e-13), ('Fcc_CYLINDERVOLUME(2,5)', 20*pi, 1e-13), ('Fcc_CONEAREA(3,4)', 24*pi, 1e-13), ('Fcc_CONEVOLUME(3,4)', 12*pi, 1e-13), ('Fcc_BOXAREA(1,2,3)', 22.0, 0), ('Fcc_BOXVOLUME(2,3,4)', 24.0, 0), ('Fcc_PYRAMIDVOLUME(9,4)', 12.0, 0), ('Fcc_TORUSVOLUME(3,1)', 6*pi*pi, 1e-13), (f'Fcc_TETRAVOLUME({P(0,0,0)},{P(1,0,0)},{P(0,2,0)},{P(0,0,3)})', 1.0, 0))
    near('distancias-e-angulos', (f'Fcc_DISTANCE({P(1,2)},{P(4,6)})', 5.0, 0), (f'Fcc_DISTANCE({P(1e200,0,0)},{P(0,1e200,0)})', math.sqrt(2)*1e200, 1e185), (f'Fcc_ANGLEBETWEEN({P(1,0)},{P(1,1)})', pi/4, 1e-15), (f'Fcc_ANGLEBETWEEN({P(1,0,0)},{P(1,1e-9,0)})', 1e-9, 1e-24), (f'Fcc_ANGLEBETWEEN({P(1,0)},{P(-2,0)})', pi, 0), (f'Fcc_LINEDIST({P(0,5)},{P(0,0)},{P(1,1)})', 5/math.sqrt(2), 1e-15), (f'Fcc_SEGMENTDIST({P(-3,4)},{P(0,0)},{P(9,0)})', 5.0, 0), (f'Fcc_SEGMENTDIST({P(3,4)},{P(0,0)},{P(9,0)})', 4.0, 0), (f'Fcc_SEGMENTDIST({P(3,4)},{P(0,0)},{P(0,0)})', 5.0, 0))
    vec('plano', f'Fcc_PLANE({P(1,0,0)},{P(0,1,0)},{P(0,0,1)})', [1/math.sqrt(3)]*4)
    near('distancia-ao-plano', (f'Fcc_PLANEDIST({P(1,1,1)},Fcc_PLANE({P(1,0,0)},{P(0,1,0)},{P(0,0,1)}))', 2/math.sqrt(3), 1e-15))
    vec('reta-e-plano', f'Fcc_LINEPLANE({P(0,0,5)},{P(1,1,4)},Fcc_PLANE({P(0,0,0)},{P(1,0,0)},{P(0,1,0)}))', [5, 5, 0])
    vec('retas', f'Fcc_LINECROSS({P(0,0)},{P(2,2)},{P(0,4)},{P(4,0)})', [2, 2])
    vec('ponto-medio', f'Fcc_MIDPOINT({P(1,2,3)},{P(3,6,-3)})', [2, 4, 0])
    show('segmentos', *[(f'Fcc_SEGMENTCROSS({P(*a)},{P(*b)},{P(*c)},{P(*d)})', v) for a, b, c, d, v in [((0, 0), (2, 2), (0, 2), (2, 0), 1), ((0, 0), (1, 1), (2, 2), (3, 3), 0), ((0, 0), (2, 0), (1, 0), (3, 0), 1), ((0, 0), (2, 0), (1, 0), (1, 5), 1), ((0, 0), (2, 0), (3, -1), (3, 1), 0)]], (f'Fcc_PARALLEL({P(1,2)},{P(-2,-4)})', 1), (f'Fcc_PARALLEL({P(1,2)},{P(2,1)})', 0))
    show('encontros-com-circunferencia', *[(f'Fcc_CIRCLEHITS({P(-5,y)},{P(5,y)},{P(0,0)},2)', v) for y, v in [(0, 2), (2, 1), (3, 0)]], (f'Fcc_CIRCLEHITS({P(-5,0,0)},{P(5,0,0)},{P(0,0,0)},2)', 2))
    near('pontos-na-circunferencia', ('$VT_M[0][0]', -4.0, 1e-14), ('$VT_M[0][1]', 3.0, 0), ('$VT_M[1][0]', 4.0, 1e-14), setup=f'Matrix $VT_M[1][1]; $VT_M=Fcc_LINECIRCLE({P(-9,3)},{P(9,3)},{P(0,0)},5); ')
    rng = random.Random(27)
    for i in range(5):
        n = rng.randrange(3, 12); angles = sorted(rng.uniform(0, 2*pi) for _ in range(n)); pts = [(3+rng.uniform(1, 5)*math.cos(t), -2+rng.uniform(1, 5)*math.sin(t)) for t in angles]
        F = [(Fraction(x), Fraction(y)) for x, y in pts]; cr = [(F[j][0]*F[(j+1) % n][1]-F[(j+1) % n][0]*F[j][1]) for j in range(n)]; area = sum(cr)/2
        cx, cy = [float(sum((F[j][k]+F[(j+1) % n][k])*cr[j] for j in range(n))/(6*area)) for k in (0, 1)]
        near(f'poligono-{i}', ('Fcc_POLYGONAREA($VT_P)', float(abs(area)), 1e-13), ('Fcc_POLYGONLENGTH($VT_P)', sum(math.dist(pts[j], pts[(j+1) % n]) for j in range(n)), 1e-13), ('$VT_C[0]', cx, 1e-12), ('$VT_C[1]', cy, 1e-12), setup=matrix('P', pts)+'Vector $VT_C[1]; $VT_C=Fcc_POLYGONCENTER($VT_P); ')
    shape = [(0, 0), (4, 0), (4, 4), (2, 1), (0, 4)]
    show('ponto-no-poligono', *[(f'Fcc_INPOLYGON($VT_P,{P(*p)})', v) for p, v in [((1, 1), 1), ((2, 3), 0), ((2, 1), 1), ((4, 2), 1), ((5, 0), 0), ((-1, 0), 0), ((0, 4), 1), ((2, .5), 1)]], setup=matrix('P', shape))
    vec('polares', 'Fcc_POLAR2CART(2,PI/6)', [math.sqrt(3), 1]); vec('para-polares', 'Fcc_CART2POLAR(-1,-1)', [math.sqrt(2), -3*pi/4])
    vec('esfericas', 'Fcc_SPHERE2CART(2,PI/3,PI/4)', [2*math.sin(pi/3)*math.cos(pi/4), 2*math.sin(pi/3)*math.sin(pi/4), 1]); vec('para-esfericas', 'Fcc_CART2SPHERE(1,1,-1)', [math.sqrt(3), math.acos(-1/math.sqrt(3)), pi/4])
    vec('cilindricas', 'Fcc_CYL2CART(2,PI/2,7)', [0, 2, 7]); vec('para-cilindricas', 'Fcc_CART2CYL(3,4,5)', [5, math.atan2(4, 3), 5])

    def turn(axis, t):  # Rodrigues on the basis vectors
        n = math.hypot(*axis); u = [x/n for x in axis]
        def go(v):
            c = [u[1]*v[2]-u[2]*v[1], u[2]*v[0]-u[0]*v[2], u[0]*v[1]-u[1]*v[0]]; k = sum(a*b for a, b in zip(u, v))
            return [v[i]*math.cos(t)+c[i]*math.sin(t)+u[i]*k*(1-math.cos(t)) for i in range(3)]
        return go
    p = (0.3, -2.0, 5.0)
    for name, expr, axis, t in [('x', 'Fcc_ROTX(0.7)', (1, 0, 0), .7), ('y', 'Fcc_ROTY(-1.2)', (0, 1, 0), -1.2), ('z', 'Fcc_ROTZ(3)', (0, 0, 1), 3), ('eixo', f'Fcc_ROTAXIS({P(1,2,-2)},0.9)', (1, 2, -2), .9)]:
        vec('rotacao-'+name, f'Fcc_TRANSFORM({expr},{P(*p)})', turn(axis, t)(p))
    vec('quaternion', f'Fcc_QUATROTATE(Fcc_QUATAXIS({P(1,2,-2)},0.9),{P(*p)})', turn((1, 2, -2), .9)(p))
    vec('quaternions-compostos', f'Fcc_QUATROTATE(Fcc_QUATMUL(Fcc_QUATAXIS({P(1,0,0)},0.5),Fcc_QUATAXIS({P(0,1,0)},1.5)),{P(*p)})', turn((1, 0, 0), .5)(turn((0, 1, 0), 1.5)(p)))
    vec('euler', f'Fcc_TRANSFORM(Fcc_ROTEULER(0.3,0.4,0.5),{P(*p)})', turn((0, 0, 1), .3)(turn((0, 1, 0), .4)(turn((1, 0, 0), .5)(p))))
    vec('plano-girado', f'Fcc_TRANSFORM(Fcc_ROT2(PI/2),{P(3,1)})', [-1, 3])
    vec('afim-composta', f'Fcc_TRANSFORM(Fcc_MATMUL(Fcc_AFFINE(Fcc_ROTZ(PI/2),{P(1,2,3)}),Fcc_AFFINE(Fcc_SCALEMATRIX(2,3,4),{P(0,0,1)})),{P(1,1,1)})', [-2, 4, 8])
    near('rotacao-ortogonal', ('Fcc_DET(Fcc_ROTAXIS($VT_U,2.5))', 1.0, 1e-15), setup=vector('U', [3, -1, 2]))
    for name, code, err in [('dimensoes', f'Fcc_DISTANCE({P(1,2)},{P(1,2,3)});', 'pontos de dimensoes diferentes'), ('paralelas', f'Fcc_LINECROSS({P(0,0)},{P(1,1)},{P(0,1)},{P(1,2)});', 'retas paralelas'), ('reta-no-plano', f'Fcc_LINEPLANE({P(0,0,1)},{P(1,0,1)},Fcc_PLANE({P(0,0,0)},{P(1,0,0)},{P(0,1,0)}));', 'reta paralela ao plano'), ('alinhados', f'Fcc_PLANE({P(0,0,0)},{P(1,1,1)},{P(2,2,2)});', 'pontos alinhados'), ('direcao-nula', f'Fcc_ANGLEBETWEEN({P(0,0)},{P(1,1)});', 'direcao nula'), ('sem-encontro', f'Fcc_LINECIRCLE({P(-9,9)},{P(9,9)},{P(0,0)},5);', 'a reta nao encontra'), ('raio', 'Fcc_CIRCLEAREA(-1);', 'raio negativo'), ('lados', 'Fcc_HERON(1,2,4);', 'lados nao formam um triangulo'), ('poligono', matrix('P', [(0, 0), (1, 1)])+'Fcc_POLYGONAREA($VT_P);', 'poligono requer Matrix'), ('sem-area', matrix('P', [(0, 0), (1, 1), (2, 2)])+'Fcc_POLYGONCENTER($VT_P);', 'poligono sem area'), ('infinito', 'Fcc_SPHEREVOLUME(1e200);', 'resultado AKGEOMATH nao finito'), ('nan', 'Fcc_CIRCLEAREA(0.0/0.0);', 'AKGEOMATH requer valores finitos'), ('transformacao', f'Fcc_TRANSFORM(Fcc_ROT2(1),{P(1,2,3)});', 'dimensoes da transformacao')]:
        stops('rejeita-'+name, code, err)


def units(case):
    body, show, close, near, stops, rejects = forms(case, 428, 'AKUNIT')
    exact = [(1, 'mi', 'km', 1.609344), (100, 'km/h', 'm/s', 100/3.6), (1, 'kWh', 'J', 3.6e6), (1, 'atm', 'mmHg', 101325/133.322387415), (1, 'lbf', 'N', 4.4482216152605), (1, 'psi', 'Pa', 4.4482216152605/0.0254**2), (1, 'au', 'km', 149597870.7), (1, 'pc', 'ly', 149597870700*648000/pi/9460730472580800), (1, 'kpc', 'Mpc', 1e-3), (1, 'kg*m^2/s^2', 'erg', 1e7), (1, 'cal', 'eV', 4.184/1.602176634e-19), (90, 'deg', 'rad', pi/2), (1, 'arcsec', 'deg', 1/3600), (1, 'yr', 'd', 365.25), (1, 'gal', 'L', 3.785411784), (72, 'kn', 'km/h', 133.344), (1, 'hp', 'W', 745.69987158227022), (1, 'mL', 'cm^3', 1), (1, 'g/cm^3', 'kg/m^3', 1000), (3, 'min', 'ms', 180000), (1, 'µm', 'nm', 1000), (5, 'm/s/s', 'km/h/s', 18), (1, 'm^-1', 'cm^-1', .01), (1, 'dam', 'm', 10), (1, 'daL', 'L', 10), (1, 'Msun', 'Mearth', 332946.05), (60, 'rpm', 'rev/s', 1)]
    near('conversoes', *[(f'Fcc_UNITCONVERT({v},"{a}","{b}")', w, abs(w)*(1e-7 if a == 'Msun' else 4e-15)) for v, a, b, w in exact])
    near('temperaturas', *[(f'Fcc_UNITCONVERT({v},"{a}","{b}")', w, 1e-12) for v, a, b, w in [(100, 'degC', 'degF', 212.), (-40, 'degF', 'degC', -40.), (0, 'K', 'degC', -273.15), (25, 'degC', 'K', 298.15), (491.67, 'degR', 'degC', 0.), (0, 'mK', 'K', 0.)]])
    show('dimensoes', *[(f'Fcc_UNITDIMENSION("{u}")', d) for u, d in [('N', 'm*kg*s^-2'), ('m/m', '1'), ('ohm', 'm^2*kg*s^-3*A^-2'), ('V*A/W', '1'), ('1/s', 's^-1'), ('km^2', 'm^2')]], *[(f'Fcc_UNITCOMPATIBLE("{a}","{b}")', v) for a, b, v in [('N*m', 'J', 1), ('N', 'J', 0), ('Hz', '1/s', 1), ('F*V', 'C', 1), ('Wb', 'V*s', 1), ('T', 't', 0), ('cd', 'd', 0), ('min', 'h', 1)]])
    bad = ['', 'x', 'm/', '*m', 'm**s', 'm^', 'm^0', 'm^99', 'kmi', 'm s', 'degC/s', 'degC^2', '2m', 'm^1.5']
    show('invalidas', *[(f'Fcc_UNITVALID("{u}")', 0) for u in bad], ('Fcc_UNITVALID("kg*m")', 1), ('Fcc_UNITFACTOR("km")', 1000))
    body('motivo', 'Fcc_UNITVALID("kmx"); Psh >> Fcc_UNITERR();', 'unidade desconhecida: kmx')
    for name, code, err in [('incompativel', 'Fcc_UNITCONVERT(1,"m","s");', 'm e s medem grandezas diferentes'), ('desconhecida', 'Fcc_UNITCONVERT(1,"m","zz");', 'unidade desconhecida: zz'), ('zero-absoluto', 'Fcc_UNITCONVERT(-300,"degC","K");', 'temperatura abaixo do zero absoluto'), ('nan', 'Fcc_UNITCONVERT(0.0/0.0,"m","m");', 'AKUNIT requer valores finitos'), ('overflow', 'Fcc_UNITCONVERT(1e300,"Ym","ym");', 'resultado AKUNIT nao finito')]:
        stops('rejeita-'+name, code, err)


def physics(case):
    body, show, close, near, stops, rejects = forms(case, 429, 'AKPHYS')
    G, h, k, e, NA, eps, mu, c, R = 6.67430e-11, 6.62607015e-34, 1.380649e-23, 1.602176634e-19, 6.02214076e23, 8.8541878188e-12, 1.25663706127e-6, 299792458., 8.31446261815324
    rel = lambda expr, want, tol=4e-15: (expr, float(want), abs(want)*tol)
    near('constantes', *[rel(f'Fcc_PHYSCONST("{n}")', v, 0) for n, v in [('G', G), ('h', h), ('k', k), ('e', e), ('NA', NA), ('eps0', eps), ('mu0', mu), ('c', c)]])
    # Relations between constants that CODATA publishes separately.
    K = lambda n: f'Fcc_PHYSCONST("{n}")'
    near('constantes-coerentes', rel(f'{K("NA")}*{K("k")}', R), rel(f'{K("NA")}*{K("e")}/{K("F")}', 1), rel(f'{K("h")}/(2*PI*{K("hbar")})', 1), rel(f'{K("eps0")}*{K("mu0")}*{K("c")}*{K("c")}', 1, 1e-9), rel(f'{K("e")}*{K("e")}/(2*{K("eps0")}*{K("h")}*{K("c")}*{K("alpha")})', 1, 1e-9), rel(f'2*PI*PI*PI*PI*PI*Fcc_POW({K("k")},4)/(15*Fcc_POW({K("h")},3)*{K("c")}*{K("c")}*{K("sigma")})', 1, 1e-14), rel(f'{K("me")}*{K("c")}*{K("alpha")}*{K("alpha")}/(2*{K("h")}*{K("Rinf")})', 1, 1e-9), rel(f'{K("u")}*{K("NA")}*1000', 1, 1e-8), rel(f'{K("a0")}*2*PI*{K("me")}*{K("c")}*{K("alpha")}/{K("h")}', 1, 1e-9), rel(f'{K("wien")}*4.965114231744276*{K("k")}/({K("h")}*{K("c")})', 1, 1e-14))
    near('cinematica', rel('Fcc_POSITIONAT(10,5,-2,3)', 16), rel('Fcc_VELOCITYAT(5,-2,3)', -1), rel('Fcc_TORRICELLI(3,2,4)', 5), rel('Fcc_LAUNCHRANGE(20,PI/4,10)', 40), rel('Fcc_LAUNCHHEIGHT(20,PI/6,10)', 5, 1e-14), rel('Fcc_LAUNCHTIME(20,PI/6,10)', 2, 1e-14), rel('$VT_P[0]', 10*math.sqrt(3), 1e-14), rel('$VT_P[1]', 5, 1e-14), setup='Vector $VT_P[1]; $VT_P=Fcc_LAUNCHAT(20,PI/6,10,1); ')
    near('dinamica', rel('Fcc_FORCE(2,9.8)', 19.6), rel('Fcc_FRICTION(0.3,50)', 15), rel('Fcc_INCLINE(PI/6,0,10)', 5), ('Fcc_INCLINE(0.1,1,10)', 0., 0), rel('Fcc_INCLINE(PI/4,0.5,10)', 10*(math.sqrt(2)/4), 1e-14), rel('Fcc_MOMENTUM(3,-4)', -12), rel('Fcc_SPRINGFORCE(100,0.2)', -20), rel('Fcc_DRAG(1.2,-10,0.5,2)', -60), rel('Fcc_TERMINALSPEED(80,9.8,1.2,1,0.7)', math.sqrt(1568/.84)), rel('Fcc_INELASTIC(1,3,2,0)', 1), rel('$VT_V[0]', 1/3, 1e-14), rel('$VT_V[1]', 7/3, 1e-14), setup='Vector $VT_V[1]; $VT_V=Fcc_ELASTIC(1,3,2,1); ')
    near('energia-e-gravitacao', rel('Fcc_KINETIC(2,3)', 9), rel('Fcc_POTENTIAL(2,10,5)', 100), rel('Fcc_SPRINGENERGY(100,0.2)', 2), rel('Fcc_MASSENERGY(1)', c*c), rel('Fcc_WORK(10,5,PI/3)', 25, 1e-14), rel('Fcc_POWER(100,4)', 25), rel('Fcc_GRAVITY(5.972e24,7.348e22,3.844e8)', G*5.972e24*7.348e22/3.844e8**2), rel('Fcc_GRAVFIELD(5.972e24,6.371e6)', G*5.972e24/6.371e6**2), rel('Fcc_GRAVENERGY(5,6,7)', -G*30/7), rel('Fcc_CENTRIPETAL(10,5)', 20), rel('Fcc_ANGULARSPEED(2)', pi), rel('Fcc_SPRINGPERIOD(1,4)', pi), rel('Fcc_PENDULUMPERIOD(9.8,9.8)', 2*pi))
    near('fluidos-e-termodinamica', rel('Fcc_HYDROSTATIC(101325,1000,9.8,10)', 199325), rel('Fcc_BUOYANCY(1000,0.02,9.8)', 196), rel('Fcc_IDEALGAS(1,273.15,0.022413969545)', 101325, 1e-10), rel('Fcc_HEAT(2,4186,10)', 83720), rel('Fcc_EXPANSION(2,1.2e-5,50)', 2.0012), rel('Fcc_CARNOT(500,300)', .4), rel('Fcc_CONDUCTION(0.8,10,20,0.1)', 1600), rel('Fcc_RADIATION(1,1,5772)', 5.670374419e-8*5772**4, 1e-9), rel('Fcc_GASSPEED(300,0.028)', math.sqrt(3*R*300/.028)), rel('Fcc_ADIABATIC(100000,1,0.5,1.4)', 1e5*2**1.4), rel('Fcc_ISOTHERMALWORK(2,300,1,3)', 2*R*300*math.log(3)), rel('Fcc_ENTROPY(1000,250)', 4))
    near('eletromagnetismo', rel('Fcc_COULOMB(1e-6,2e-6,0.1)', 2e-12/(4*pi*eps*.01)), rel('Fcc_ELECTRICFIELD(-1e-9,0.5)', -1e-9/(4*pi*eps*.25)), rel('Fcc_ELECTRICPOTENTIAL(1e-9,0.5)', 1e-9/(4*pi*eps*.5)), rel('Fcc_OHM(10,2)', 20), rel('Fcc_JOULE(10,2)', 40), rel('Fcc_RSERIES($VT_R)', 11), rel('Fcc_RPARALLEL($VT_R)', 1), rel('Fcc_CAPENERGY(2e-6,100)', .01), rel('Fcc_PLATECAP(2,0.01,0.001)', 20*eps), rel('Fcc_CAPCHARGE(1000,0.001,10,1)', 10*(1-math.exp(-1))), rel('Fcc_WIREFIELD(10,0.05)', mu*10/(.1*pi)), rel('Fcc_SOLENOIDFIELD(1000,2)', 2000*mu), rel('Fcc_FARADAY(100,0.02,0.1)', -20), rel('Fcc_PHOTON(5e14)', h*5e14), rel('Fcc_WAVELENGTH(340,170)', 2), rel(f'Fcc_LORENTZFACTOR({.6*c!r})', 1.25, 1e-14), ('$VT_F[0]', 2., 0), ('$VT_F[1]', -6., 0), ('$VT_F[2]', 0., 0), setup=vector('R', [2, 3, 6])+vector('E', [1, 0, 0])+vector('V', [3, 0, 0])+vector('B', [0, 0, 1])+'Vector $VT_F[1]; $VT_F=Fcc_LORENTZ(2,$VT_E,$VT_V,$VT_B); ')
    near('limites-numericos', ('Fcc_CAPCHARGE(1000,1,1,1e-9)', 1e-12, 1e-24), ('Fcc_RPARALLEL($VT_R)', 0., 0), setup=vector('R', [5, 0]))
    for name, code, err in [('constante', 'Fcc_PHYSCONST("x");', 'constante desconhecida: x'), ('massa', 'Fcc_KINETIC(-1,2);', 'massa negativa'), ('distancia', 'Fcc_GRAVITY(1,1,0);', 'distancia'), ('parada', 'Fcc_TORRICELLI(1,-10,10);', 'o movel para antes'), ('carnot', 'Fcc_CARNOT(300,500);', 'temperaturas absolutas invalidas'), ('luz', 'Fcc_LORENTZFACTOR(3e8);', 'velocidade abaixo da luz'), ('nan', 'Fcc_FORCE(1,0.0/0.0);', 'AKPHYS requer valores finitos'), ('overflow', 'Fcc_KINETIC(1,1e200);', 'resultado AKPHYS nao finito'), ('resistencia', vector('R', [1, -1])+'Fcc_RSERIES($VT_R);', 'resistencia negativa')]:
        stops('rejeita-'+name, code, err)


def astronomy(case):
    body, show, close, near, stops, rejects = forms(case, 430, 'AKASTRO AKGEOMATH')
    G, c, sun, earth = 6.67430e-11, 299792458., 1.32712440041279419e20, 3.98600435507e14
    rel = lambda expr, want, tol=1e-14: (expr, float(want), abs(want)*tol)
    deg = pi/180

    def vec(name, expr, want, tol, setup=''):
        near(name, *[(f'$VT_R[{i}]', float(w), tol if not isinstance(tol, list) else tol[i]) for i, w in enumerate(want)], setup=setup+f'Vector $VT_R[1]; $VT_R={expr}; ')
    # Published: masses and periods of the NASA fact sheets, with their digits.
    near('corpos', rel('Fcc_BODYMASS("terra")', 5.972e24, 1e-3), rel('Fcc_BODYMASS("sol")', 1.9884e30, 1e-4), rel('Fcc_BODYMASS("lua")', 7.346e22, 1e-3), rel('Fcc_BODYMASS("jupiter")', 1.8985e27, 1e-3), rel('Fcc_BODYRADIUS("marte")', 3.3895e6, 0), *[rel(f'Fcc_ORBITPERIOD(Fcc_BODYAXIS("{b}"),Fcc_BODYGM("sol"))/86400', d, 2e-3) for b, d in [('mercurio', 87.969), ('venus', 224.701), ('terra', 365.256), ('marte', 686.980), ('jupiter', 4332.589), ('saturno', 10759.22), ('urano', 30685.4), ('netuno', 60189)]], rel('Fcc_ESCAPESPEED(Fcc_BODYRADIUS("terra"),Fcc_BODYGM("terra"))', 11186, 1e-4), rel('Fcc_ESCAPESPEED(Fcc_BODYRADIUS("lua"),Fcc_BODYGM("lua"))', 2376, 1e-3))
    near('distancias', rel('Fcc_PARALLAX(0.1)', 10), rel('Fcc_MAGDIST(-1.46,1.42)', 10**(1-2.88/5)), rel('Fcc_ABSMAG(-26.74,4.84813681109536e-6)', -26.74-5*(math.log10(math.pi/648000)-1), 1e-13), rel('Fcc_REDSHIFTSPEED(1)', .6*c), rel('Fcc_REDSHIFTSPEED(1e-10)', c*1e-10, 1e-6), rel('Fcc_SCHWARZSCHILD(1.9884e30)', 2*G*1.9884e30/c/c))
    near('orbitas', rel('Fcc_ORBITAXIS(86164.0905,398600441800000)', 42164172, 1e-6), rel('Fcc_ORBITPERIOD(7000000,398600441800000)', 2*pi*math.sqrt(7e6**3/398600441800000)), rel('Fcc_ORBITSPEED(7000000,398600441800000)', math.sqrt(398600441800000/7e6)), rel('Fcc_VISVIVA(7000000,8000000,398600441800000)', math.sqrt(398600441800000*(2/7e6-1/8e6))), rel('Fcc_VISVIVA(7000000,-8000000,398600441800000)', math.sqrt(398600441800000*(2/7e6+1/8e6))), rel('Fcc_PERIAPSIS(10,0.2)', 8), rel('Fcc_APOAPSIS(10,0.2)', 12), rel('Fcc_ORBITRADIUS(10,0.2,PI)', 12), rel('Fcc_SYNODIC(365.256,686.98)', 779.94, 1e-4), rel('Fcc_HILL(1.496e11,0.0167,5.972e24,1.989e30)', 1.4714e9, 1e-3), rel('Fcc_ROCHE(6371,5513,3346)', 6371*(2*5513/3346)**(1/3)))
    # Vallado, example 6-1: Hohmann from 191.34411 km to 35781.34857 km.
    r1, r2 = (6378.137+191.34411)*1e3, (6378.137+35781.34857)*1e3
    vec('hohmann-vallado-6-1', f'Fcc_HOHMANN({r1!r},{r2!r},398600441500000)', [2457.038, 1478.187, 315.4*60], [.01, .01, 1.5])
    # Meeus 30.a and the case of R. W. Sinnott, close to a parabola.
    kepler = lambda M, e: (lambda E: E)(solve(lambda E: E-e*math.sin(E)-M))
    near('kepler', ('Fcc_KEPLER(PI/36,0.1)', 5.554589*deg, 1e-8), ('Fcc_KEPLER(0.2,0.99)', 1.066997365282, 1e-12), *[(f'Fcc_KEPLER({M!r},{e!r})', kepler(M, e), 4e-15) for M, e in itertools.product([1e-8, .01, 1., 3.1, pi], [0., .5, .9])], ('Fcc_KEPLER(-0.2,0.99)', -1.066997365282, 1e-12), ('Fcc_KEPLER(100,0)', 100., 1e-13), ('Fcc_KEPLER(1e-6,0.9999999)', solve(lambda E: E-.9999999*math.sin(E)-1e-6), 1e-9))
    near('anomalias', ('Fcc_TRUEANOMALY(1,0.5)', 2*math.atan(math.sqrt(3)*math.tan(.5)), 1e-15), ('Fcc_TRUEANOMALY(10,0)', 10., 1e-14), ('Fcc_MEANANOMALY(30,8)', 1.5*pi, 1e-14))
    # Vallado, example 2-5.
    vec('elementos-vallado-2-5', 'Fcc_ORBITELEMENTS($VT_S,398600441800000)', [36127343, .832853, 87.870*deg, 227.898*deg, 53.38*deg, 92.335*deg], [100, 1e-6, 1e-4, 1e-4, 1e-4, 1e-4], vector('S', [6524834, 6862875, 6448296, 4901.327, 5533.756, -1976.341]))
    rng = random.Random(30)
    for i in range(4):
        el = [rng.uniform(7e6, 4e7), rng.uniform(.01, .9), rng.uniform(.1, 3), rng.uniform(.1, 6), rng.uniform(.1, 6), rng.uniform(.1, 6)]
        vec(f'elementos-ida-e-volta-{i}', 'Fcc_ORBITELEMENTS(Fcc_ORBITSTATE($VT_E,398600441800000),398600441800000)', el, [el[0]*1e-13]+[1e-12]*5, vector('E', el))
    vec('orbita-circular-equatorial', 'Fcc_ORBITELEMENTS($VT_S,1)', [1, 0, 0, 0, 0, pi/2], 1e-15, vector('S', [0, 1, 0, -1, 0, 0]))
    vec('orbita-retrograda', 'Fcc_ORBITSTATE($VT_E,1)', [1, 0, 0, 0, -1, 0], 1e-15, vector('E', [1, 0, pi, 0, 0, 0]))
    # Meeus 12.b (sidereal time), 13.a (ecliptic) and 13.b (horizon).
    near('tempo', ('Fcc_JULIANDATE(946728000)', 2451545., 0), ('Fcc_JULIANDATE(0)', 2440587.5, 0), ('Fcc_SIDEREAL(2446896.30625,0)', 128.7378734*deg, 1e-8), ('Fcc_SIDEREAL(2446895.5,0)', 197.693195*deg, 2e-8), ('Fcc_HMS2RAD(6,30,0)', 6.5*pi/12, 1e-15), ('Fcc_DMS2RAD(-0.0,30,0)', -.5*deg, 1e-17), ('Fcc_DMS2RAD(23,26,21.448)', 23.4392911111*deg, 1e-12))
    vec('ecliptica-meeus-13a', f'Fcc_EQ2ECL({116.328942*deg!r},{28.026183*deg!r})', [113.215630*deg, 6.684170*deg], 2e-8)
    vec('ecliptica-inversa', f'Fcc_ECL2EQ({113.215630*deg!r},{6.684170*deg!r})', [116.328942*deg, 28.026183*deg], 2e-8)
    vec('horizonte-meeus-13b', f'Fcc_EQ2HOR({347.3193375*deg!r},{-6.719892*deg!r},{38.92138889*deg!r},{(347.3193375+64.352133)*deg!r})', [248.0337*deg, 15.1249*deg], 1e-6)
    vec('horizonte-inverso', 'Fcc_HOR2EQ($VT_H[0],$VT_H[1],0.7,5)', [1.2, -.4], 1e-14, 'Vector $VT_H[1]; $VT_H=Fcc_EQ2HOR(1.2,-0.4,0.7,5); ')
    # Definition of the galactic frame in J2000: pole and centre.
    near('galactica', ('$VT_P[1]', pi/2, 2e-7), ('$VT_C[0]', 266.40499*deg, 2e-7), ('$VT_C[1]', -28.93617*deg, 2e-7), ('$VT_I[0]', 2., 1e-14), ('$VT_I[1]', .5, 1e-14), setup=f'Vector $VT_P[1]; $VT_P=Fcc_EQ2GAL({192.85948*deg!r},{27.12825*deg!r}); Vector $VT_C[1]; $VT_C=Fcc_GAL2EQ(0,0); Vector $VT_G[1]; $VT_G=Fcc_EQ2GAL(2,0.5); Vector $VT_I[1]; $VT_I=Fcc_GAL2EQ($VT_G[0],$VT_G[1]); ')
    # Meeus 17.a: Arcturus and Spica.
    near('separacao', (f'Fcc_SKYDIST({213.9154*deg!r},{19.1825*deg!r},{201.2983*deg!r},{-11.1614*deg!r})', 32.7930*deg, 1e-6), ('Fcc_SKYDIST(1,0.5,1,0.500000001)', 1e-9, 2e-16), ('Fcc_SKYDIST(0,0,PI,0)', pi, 0))
    for name, code, err in [('corpo', 'Fcc_BODYGM("plutao");', 'corpo desconhecido: plutao'), ('sol', 'Fcc_BODYAXIS("sol");', 'o Sol nao tem orbita'), ('raio', 'Fcc_ORBITSPEED(0,1);', 'valores positivos obrigatorios'), ('excentricidade', 'Fcc_KEPLER(1,1);', 'excentricidade entre 0 e 1'), ('fora-da-orbita', 'Fcc_VISVIVA(3,1,1);', 'raio fora da orbita'), ('hiperbole', vector('S', [1, 0, 0, 0, 2, 0])+'Fcc_ORBITELEMENTS($VT_S,1);', 'orbita eliptica obrigatoria'), ('radial', vector('S', [1, 0, 0, .1, 0, 0])+'Fcc_ORBITELEMENTS($VT_S,1);', 'estado orbital degenerado'), ('declinacao', 'Fcc_EQ2GAL(0,2);', 'latitude ou declinacao fora'), ('minutos', 'Fcc_HMS2RAD(1,60,0);', 'hora, minuto ou segundo invalido'), ('nan', 'Fcc_JULIANDATE(0.0/0.0);', 'AKASTRO requer valores finitos')]:
        stops('rejeita-'+name, code, err)


def solve(f, lo=-10., hi=10.):
    while True:
        mid = (lo+hi)/2
        if mid in (lo, hi):
            return mid
        if f(mid) > 0: hi = mid
        else: lo = mid


def function(name, expr, args='Double $VR_X', ret='Double', before=''):
    return f'{ret} Fcc_{name}({args}) :: {before} ret {expr}; ::EFcc\n'


def optimization(case):
    body, show, close, near, stops, rejects = forms(case, 431, 'AKOPT AKMATH')
    one = function('F', '($VR_X-2)*($VR_X-2)+3')
    done = ('Fcc_OPTCONVERGED()', 1., 0)
    near('intervalo', ('Fcc_MINIMIZE1(Fcc_F,-10,10,1e-9,200)', 2., 5e-8), done, ('Fcc_OPTVALUE()', 3., 1e-14), ('Fcc_GOLDEN(Fcc_F,-10,10,1e-9,200)', 2., 1e-7), done, ('Fcc_MAXIMIZE1(Fcc_G,0,PI,1e-9,200)', pi/2, 5e-8), ('Fcc_OPTVALUE()', 1., 1e-15), ('Fcc_MINIMIZE1(Fcc_H,1,5,1e-9,200)', 1., 1e-7), extra=one+function('G', 'Fcc_SIN($VR_X)')+function('H', '$VR_X'))
    near('brent-mais-rapido-que-secao-aurea', ('$VR_A<$VR_B', 1., 0), extra=one, setup='Fcc_MINIMIZE1(Fcc_F,-10,10,1e-7,200); Int $VR_A=Fcc_OPTITER(); Fcc_GOLDEN(Fcc_F,-10,10,1e-7,200); Int $VR_B=Fcc_OPTITER(); ')
    rosen = function('R', '100*($VT_X[1]-$VT_X[0]*$VT_X[0])^2+(1-$VT_X[0])^2', 'Vector $VT_X')
    grad = function('D', '$VT_G', 'Vector $VT_X', 'Vector', 'Vector $VT_G[2]; $VT_G[0]=-400*$VT_X[0]*($VT_X[1]-$VT_X[0]*$VT_X[0])-2*(1-$VT_X[0]); $VT_G[1]=200*($VT_X[1]-$VT_X[0]*$VT_X[0]);')
    start = vector('S', [-1.2, 1])+'Vector $VT_R[1]; '
    for name, call, tol in [('nelder-mead', 'Fcc_MINIMIZE(Fcc_R,$VT_S,1e-10,2000)', 1e-7), ('bfgs-numerico', 'Fcc_GRADMIN(Fcc_R,$VT_S,1e-6,500)', 1e-5), ('bfgs-com-gradiente', 'Fcc_GRADMINWITH(Fcc_R,Fcc_D,$VT_S,1e-9,500)', 1e-9)]:
        near('rosenbrock-'+name, ('$VT_R[0]', 1., tol), ('$VT_R[1]', 1., 2*tol), done, ('Fcc_OPTVALUE()', 0., tol*tol*100), setup=start+f'$VT_R={call}; ', extra=rosen+grad)
    # Exact minimum of a quadratic form: A x = b with a known x.
    x = [1, -2, 3, .5]; n = 4
    quad = function('Q', '$VR_S', 'Vector $VT_X', before='Double $VR_S=0; ' + ''.join(f'$VR_S=$VR_S+{i+1}*($VT_X[{i}]-({v}))^2;' for i, v in enumerate(x)) + f'$VR_S=$VR_S+($VT_X[0]+$VT_X[1]-({x[0]+x[1]}))^2;')
    for name, call, tol in [('nelder-mead', 'Fcc_MINIMIZE(Fcc_Q,$VT_S,1e-10,5000)', 1e-6), ('bfgs', 'Fcc_GRADMIN(Fcc_Q,$VT_S,1e-7,500)', 1e-6)]:
        near('quadratica-'+name, *[(f'$VT_R[{i}]', float(v), tol) for i, v in enumerate(x)], done, setup=vector('S', [0]*n)+f'Vector $VT_R[1]; $VT_R={call}; ', extra=quad)
    near('maximo', ('$VT_R[0]', 1., 1e-5), ('$VT_R[1]', -2., 1e-5), ('Fcc_OPTVALUE()', 7., 1e-10), setup=vector('S', [0, 0])+'Vector $VT_R[1]; $VT_R=Fcc_MAXIMIZE(Fcc_M,$VT_S,1e-10,1000); ', extra=function('M', '7-($VT_X[0]-1)^2-($VT_X[1]+2)^2', 'Vector $VT_X'))
    near('gradiente', ('$VT_R[0]', -215.6, 1e-6), ('$VT_R[1]', -88., 1e-7), setup=start+'$VT_R=Fcc_GRADIENT(Fcc_R,$VT_S); ', extra=rosen)
    body('nao-convergencia', start+'$VT_R=Fcc_MINIMIZE(Fcc_R,$VT_S,1e-12,5); Psh >> Fcc_OPTCONVERGED() >> Fcc_OPTITER() >> Fcc_OPTSTATUS() \\L; $VT_R=Fcc_GRADMIN(Fcc_R,$VT_S,1e-12,3); Psh >> Fcc_OPTCONVERGED() >> Fcc_OPTITER() >> Fcc_OPTSTATUS() \\L; Fcc_GOLDEN(Fcc_F,-10,10,1e-12,4); Psh >> Fcc_OPTCONVERGED() >> Fcc_OPTITER() \\L; Psh >> Fcc_OPTSTATUS();', '05limite de iteracoes atingido\n03limite de iteracoes atingido\n04\nlimite de iteracoes atingido', extra=rosen+one)
    near('precisao-esgotada', ('Fcc_OPTCONVERGED()', 0., 0), ('$VT_R[0]', 0., 1e-2), setup=vector('S', [3])+'Vector $VT_R[1]; $VT_R=Fcc_GRADMIN(Fcc_A,$VT_S,1e-9,200); ', extra=function('A', '$VT_X[0]/2+Fcc_ABS($VT_X[0])', 'Vector $VT_X'))
    near('ponto-inicial-preservado', ('$VT_S[0]', -1.2, 0), ('$VT_S[1]', 1., 0), setup=start+'$VT_R=Fcc_MINIMIZE(Fcc_W,$VT_S,1e-6,50); ', extra=function('W', '$VT_X[0]', 'Vector $VT_X', before='$VT_X[0]=5; '))
    case('LIB431', 'fback', source='CALL_LIB AKOPT;\nCALL_LIB AKMATH;\nFBACK Double Alvo(Double $VR_X);\n'+one+'Double Fcc_BUSCA(Alvo $VR_F) :: ret Fcc_MINIMIZE1($VR_F,-10,10,1e-9,200); ::EFcc\nInt Fcc_MAIN() :: Psh >> (Fcc_ABS(Fcc_BUSCA(Fcc_F)-2)<5e-8); ret 0; ::EFcc\n', expected='1')
    for name, code, err in [('intervalo', 'Fcc_MINIMIZE1(Fcc_F,1,1,1e-6,10);', 'intervalo crescente obrigatorio'), ('tolerancia', 'Fcc_MINIMIZE1(Fcc_F,0,1,0,10);', 'tolerancia positiva finita'), ('limite', 'Fcc_MINIMIZE1(Fcc_F,0,1,1e-6,0);', 'limite de iteracoes entre'), ('nao-finito', 'Fcc_MINIMIZE1(Fcc_N,0,1,1e-6,10);', 'a funcao devolveu valor nao finito'), ('dimensao', vector('S', [0, 0])+'Fcc_GRADMINWITH(Fcc_R,Fcc_E,$VT_S,1e-6,10);', 'gradiente com dimensao diferente')]:
        stops('rejeita-'+name, code, err, extra=one+rosen+function('N', '1/($VR_X-$VR_X)')+function('E', '$VT_G', 'Vector $VT_X', 'Vector', 'Vector $VT_G[1];'))


def equations(case):
    body, show, close, near, stops, rejects = forms(case, 432, 'AKODE AKMATH AKTRIX')
    two = 'Double $VR_T, Double $VR_Y'; sys = 'Double $VR_T, Vector $VT_Y'
    decay = function('F', '-2*$VR_Y', two)
    def fixed(method, f, t, y, t1, n):  # the reference steps, in Python
        h = (t1-t)/n
        for i in range(n):
            s = t+i*h; k1 = f(s, y)
            if method == 'EULER': y += h*k1
            elif method == 'HEUN': y += h/2*(k1+f(s+h, y+h*k1))
            else: k2 = f(s+h/2, y+h/2*k1); k3 = f(s+h/2, y+h/2*k2); k4 = f(s+h, y+h*k3); y += h/6*(k1+2*k2+2*k3+k4)
        return y
    f = lambda t, y: t-y*y
    near('passos-de-referencia', *[(f'Fcc_ODE{m}(Fcc_P,0,1,2,{n})', fixed(m, f, 0., 1., 2., n), 1e-14) for m in ['EULER', 'HEUN', 'RK4'] for n in [1, 7, 100]], ('Fcc_ODERK4(Fcc_P,2,1,0.5,30)', fixed('RK4', f, 2., 1., .5, 30), 1e-13), extra=function('P', '$VR_T-$VR_Y*$VR_Y', two))
    want = math.exp(-2)
    near('ordem-de-convergencia', *[(f'(Fcc_ODE{m}(Fcc_F,0,1,1,40)-{want!r})/(Fcc_ODE{m}(Fcc_F,0,1,1,80)-{want!r})', 2.**p, .1*2**p) for m, p in [('EULER', 1), ('HEUN', 2), ('RK4', 4)]], extra=decay)
    osc = function('O', '$VT_D', sys, 'Vector', 'Vector $VT_D[2]; $VT_D[0]=$VT_Y[1]; $VT_D[1]=-$VT_Y[0];')
    init = vector('Y', [1, 0])+'Vector $VT_R[1]; '
    for name, call, tol in [('ODERK4SYS', '1000', 1e-10), ('ODEHEUNSYS', '4000', 1e-5), ('ODEEULERSYS', '100000', 1e-3)]:
        near('oscilador-'+name.lower(), ('$VT_R[0]', math.cos(5), tol), ('$VT_R[1]', -math.sin(5), tol), ('$VT_Y[0]', 1., 0), ('Fcc_ODESTEPS()', float(call), 0), setup=init+f'$VT_R=Fcc_{name}(Fcc_O,0,$VT_Y,5,{call}); ', extra=osc)
    near('oscilador-adaptativo', ('$VT_R[0]', math.cos(5), 1e-8), ('$VT_R[1]', -math.sin(5), 1e-8), ('Fcc_ODESTEPS()>5 && Fcc_ODESTEPS()<200', 1., 0), setup=init+'$VT_R=Fcc_ODEADAPT(Fcc_O,0,$VT_Y,5,1e-9,1000); ', extra=osc)
    near('adaptativo-para-tras', ('$VT_R[0]', math.cos(3), 1e-8), setup=init+'$VT_R=Fcc_ODEADAPT(Fcc_O,0,$VT_Y,-3,1e-10,2000); ', extra=osc)
    near('trajetoria', ('Fcc_ROWS($VT_M)', 101., 0), ('Fcc_COLS($VT_M)', 3., 0), ('$VT_M[0][1]', 1., 0), ('$VT_M[50][0]', .5, 1e-15), ('$VT_M[50][1]', math.cos(.5), 1e-10), ('$VT_M[100][0]', 1., 0), ('$VT_M[100][2]', -math.sin(1), 1e-10), setup=init+'Matrix $VT_M[1][1]; $VT_M=Fcc_ODEPATH(Fcc_O,0,$VT_Y,1,100); ', extra=osc)
    near('intervalo-nulo', ('Fcc_ODERK4(Fcc_F,1,3,1,5)', 3., 0), extra=decay)
    case('LIB432', 'fback', source='CALL_LIB AKODE;\nFBACK Double Taxa(Double $VR_T, Double $VR_Y);\n'+decay+'Double Fcc_USA(Taxa $VR_F) :: ret Fcc_ODERK4($VR_F,0,1,1,10); ::EFcc\nInt Fcc_MAIN() :: Psh >> Fcc_USA(Fcc_F); ret 0; ::EFcc\n', number=fixed('RK4', lambda t, y: -2*y, 0., 1., 1., 10))
    near('coleta-durante-a-solucao', ('$VT_R[0]', math.cos(5), 1e-9), setup=init+'$VT_R=Fcc_ODERK4SYS(Fcc_O,0,$VT_Y,5,500); ', extra=function('O', '$VT_D', sys, 'Vector', 'Matrix $VT_A[40][40]; $VT_A=Fcc_IDENTITY(40); Vector $VT_D[2]; $VT_D[0]=$VT_Y[1]*$VT_A[7][7]; $VT_D[1]=-$VT_Y[0];'))
    grow = function('G', '$VR_Y*$VR_Y', two)
    for name, code, err in [('passos', 'Fcc_ODEEULER(Fcc_F,0,1,1,0);', 'quantidade de passos entre'), ('passo-minimo', 'Fcc_ODEEULER(Fcc_F,1e16,1,10000000000000002,1000);', 'passo menor que a precisao de T'), ('explosao', 'Fcc_ODERK4(Fcc_G,0,1e100,100,10);', 'nao finito'), ('dimensao', vector('Y', [1])+'Fcc_ODERK4SYS(Fcc_O,0,$VT_Y,1,1);', 'dimensao diferente do estado'), ('tolerancia', vector('Y', [1, 0])+'Fcc_ODEADAPT(Fcc_O,0,$VT_Y,1,0,10);', 'tolerancia entre 1e-14 e 1'), ('limite', vector('Y', [1, 0])+'Fcc_ODEADAPT(Fcc_O,0,$VT_Y,1000,1e-10,20);', 'limite de passos atingido'), ('singular', vector('Y', [1])+'Fcc_ODEADAPT(Fcc_S,0,$VT_Y,2,1e-8,100000);', 'AKODE: '), ('nan', 'Fcc_ODERK4(Fcc_F,0,0.0/0.0,1,10);', 'AKODE requer valores finitos')]:
        stops('rejeita-'+name, code, err, extra=decay+grow+function('O', '$VT_D', sys, 'Vector', 'Vector $VT_D[2]; $VT_D[0]=$VT_Y[0];')+function('S', '$VT_D', sys, 'Vector', 'Vector $VT_D[1]; $VT_D[0]=$VT_Y[0]*$VT_Y[0];'))
