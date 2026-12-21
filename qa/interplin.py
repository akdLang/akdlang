"""Black-box interpolation cases, also loaded by the mandatory suite."""
from fractions import Fraction as F
from decimal import Decimal as D, localcontext
from math import nextafter, ulp, inf
from random import Random

LIB = 'CALL_LIB AKFLUX;'
CALL = 'Fcc_INTERPLIN($VT_X,$VT_Y,'
TINY = '2.2250738585072014e-308/4503599627370496.0'


def oracle(x, y, q):
    i = next(i for i in range(1, len(x)) if q <= x[i])
    a, b, l, r, z = map(F, (x[i-1], x[i], y[i-1], y[i], q))
    result = ((b-z)*l + (z-a)*r)/(b-a)
    with localcontext() as ctx:
        ctx.prec = 2200
        da, db, dl, dr, dz = map(D, (x[i-1], x[i], y[i-1], y[i], q))
        assert float(dl+(dr-dl)*(dz-da)/(db-da)) == float(result)
    return float(result), min(l, r), max(l, r)


def differential():
    rng = Random(20261215)
    for group in range(6):
        for k in range(100):
            x = [float(i) for i in range(8)]
            y = [rng.uniform(-10, 10) for _ in x]
            q = rng.uniform(0, 7)
            if group in (1, 2):
                x = sorted(rng.sample(range(-500 if group == 2 else 0, 501), 8))
                q = rng.uniform(x[0], x[-1])
            if group == 3:
                a = 10.0**rng.randint(-290, 290)
                b = 10.0**rng.randint(-270, 300)
                x, y, q = [-a, a], [-b, b], rng.uniform(-.95, .95)*a
            if group == 4:
                q = nextafter(float(1+k%6), inf if k%2 else -inf)
            if group == 5:
                a = 10.0**rng.randint(-200, 300)
                x, y = [0., 1.], [-a, a]
                q = nextafter(.5, 1. if k%2 else 0.)
            yield group+231, f'par_{k:03}', x, y, q


def vectors(x, y):
    return ''.join(f'Vector $VT_{key}[{len(v)}]={{'+','.join(map(str,v))+'};\n'
                   for key,v in [('X',x),('Y',y)])


def register(case, cases, expr):
    def add(group, name, body, **kw):
        case(f'IL{group}', name, body, lib=kw.pop('lib', LIB), **kw)

    for group, name, x, y, q in differential():
        want, lo, hi = oracle(x, y, q)
        add(group, name, vectors(x,y)+expr(CALL+str(q)+')'))
        cases[-1]['interp'] = [want, float(lo), float(hi), 4*ulp(want)]

    for name, x, y, q, answer in [
        ('asc',[0,10],[0,100],5,50), ('desc',[0,10],[100,0],5,50),
        ('constant',[0,10],[7,7],3,7), ('zero',[-10,10],[-100,100],0,0),
        ('piece',[0,10,20],[0,100,400],15,250),
        ('knot',[0,10,20],[0,100,400],10,100),
        ('first',[0,10,20],[0,100,400],0,0),
        ('last',[0,10,20],[0,100,400],20,400),
        ('irregular',[0,1,5],[0,2,10],3,6),
        ('decimal',[0,1],[.1,.3],.5,.2),
        ('overflow_y',[0,1],[-1e308,1e308],.5,0),
        ('overflow_x',[-1e308,1e308],[0,2],0,1),
        ('small',[1e-300,3e-300],[10,30],2e-300,20),
        ('turn',[0,1,2],[0,10,0],1.5,5),
        ('signed_node',[1,2],[-0.,7],1,-0.),
        ('exact_subnormal',[0,2],[0,'2.2250738585072014e-308'],1,2.0**-1023),
        ('last_bit',[0,2],[0,'2*'+TINY],1,2.0**-1074),
        ('left_weight',[0,1e308],[0,1e308],1e-300,1e-300),
        ('right_weight',[-1e308,0],[1e308,0],-1e-300,1e-300),
        ('lost_distance',[-1e308,1e308],[-1e308,1e308],1,1),
        ('asymmetric_zero',[0,3],[-1,2],1,0),
        ('adjacent',[1,1.0000000000000002],[4,6],1.0000000000000002,6)]:
        add(237,name,vectors(x,y)+expr(CALL+str(q)+')'),expected=f'{answer:.17g}\n')

    for name,x,y,q,msg in [
        ('single',[0],[10],0,'dois pontos'), ('size',[0,1],[1],0,'dimensoes'),
        ('repeat',[0,0],[1,2],0,'crescente'), ('reverse',[2,1],[1,2],1.5,'crescente'),
        ('unordered',[0,2,1],[0,4,1],1,'crescente'),
        ('low',[0,10],[0,100],-1,'fora do intervalo'),
        ('high',[0,10],[0,100],11,'fora do intervalo'),
        ('nan_x',[0,'0.0/0.0'],[0,1],0,'finito'),
        ('inf_y',[0,1],[1,'1.0/0.0'],0,'finito'),
        ('nan_q',[0,1],[0,1],'0.0/0.0','finito'),
        ('inf_q',[0,1],[0,1],'-1.0/0.0','finito'),
        ('duplicate_end',[0,1,1],[1,2,3],0,'crescente'),
        ('rounded_zero',[0,4],[0,TINY],1,'underflow'),
        ('inexact_subnormal',[0,2],[0,'3*'+TINY],1,'underflow')]:
        add(238,name,vectors(x,y)+expr(CALL+str(q)+')'),rc=2,err=msg,expected='')
    for name,body,lib,msg in [
        ('import',expr(CALL+'1)'),'', 'AKFLUX'),
        ('scalar',expr('Fcc_INTERPLIN(1,$VT_Y,0)'),LIB,'Vector'),
        ('arity',expr('Fcc_INTERPLIN($VT_X,$VT_Y)'),LIB,','),
        ('empty','Vector $VT_Z[0];',LIB,'dimensao'),
        ('query',expr(CALL+'$VT_X)'),LIB,'Double')]:
        add(239,name,vectors([0,1],[0,1])+body,lib=lib,compile_error=True,err=msg)

    for name, y, qs, outputs in [
        ('nodes',[3,7,9],[0,2,4],[3,7,9]),
        ('constant',[7,7,7],[.5,3],[7,7]),
        ('affine',[1,5,9],[.5,3],[2,7]),
        ('bounds',[-4,6,-2],[1,3],[1,2]),
        ('monotone',[8,4,0],[1,2,3],[6,4,2]),
        ('translation',[11,15,19],[.5,3],[12,17]),
        ('scaling',[-2,-10,-18],[.5,3],[-4,-14]),
        ('continuity',[0,2,4],[nextafter(2.,0.),2,nextafter(2.,3.)],
         [nextafter(2.,0.),2,nextafter(2.,3.)]),
        ('locality',[1,5,-1e300],[.5],[2])]:
        add(240,name,vectors([0,2,4],y)+''.join(expr(CALL+str(q)+')') for q in qs),
            expected=''.join(f'{v:.17g}\n' for v in outputs))
    add(240,'alias',vectors([0,2],[1,3])+expr('Fcc_INTERPLIN($VT_X,$VT_X,1)')+
        expr(CALL+'1)')+expr('$VT_X')+expr('$VT_Y'),expected='1\n2\n[0, 2]\n[1, 3]\n')
    add(240,'capacity','Vector $VT_X[8192]; Int $VR_I; FOR $VR_I=0; $VR_I<8192; $VR_I++ :: $VT_X[$VR_I]=$VR_I; ::EFOR '+
        expr('Fcc_INTERPLIN($VT_X,$VT_X,8190.5)'),expected='8190.5\n')
    libs = LIB+' CALL_LIB AKSOLVER; CALL_LIB AKMATH;'
    loss = 'Fcc_DERIV("Fcc_LOSS",0.0,0.25)'
    inner = 'Double Fcc_LOSS(Double $VR_T) :: ret 1e300*Fcc_EXP($VR_T-800.0)+1e-120; ::EFcc'
    for method,args in [('NEWTON','0.0'),('BISECTION','0.0,1.0'),('SECANT','0.0,1.0'),
                        ('NEWTONSYSTEM','$VT_Z'),('DERIV','0.0,0.25'),
                        ('SIMPSON','0.0,1.0,4'),('TRAPEZOID','0.0,1.0,4')]:
        vec = method=='NEWTONSYSTEM'
        flux = method in ('DERIV','SIMPSON','TRAPEZOID')
        for key,x,y,q,pre,post,bad in [
            ('clean',[0,1,2],[-1,1,3],.5,'','',False),
            ('active',[0,1,2],[loss+'-1',1,3],.5,'','',True),
            ('unused',[0,1,2],[-1,1,loss],.5,'','',False),
            ('knot',[0,1,2],[loss,0,loss],1,'','',False),
            ('discard',[0,1,2],[-1,1,3],.5,'Double $VR_A='+loss+';','',False),
            ('overwrite',[0,1,2],[loss,1,3],.5,'$VT_Y[0]=-1;','',False),
            ('axis',[0,1,loss+'+2'],[-1,1,3],.5,'','',True),
            ('query',[0,1,2],[-1,1,3],loss+'+0.5','','',True),
            ('after',[0,1,2],[-1,1,3],.5,'','+1e300*Fcc_EXP(-800.0)',True),
            ('before',[0,1,2],[-1,1,3],.5,'Double $VR_A=1e300*Fcc_EXP(-800.0);','+$VR_A',True),
            ('tiny',[0,4],[0,TINY],1,'','',True)]:
            body=vectors(x,y)+pre+'Double $VR_R='+CALL+str(q)+')'+post+';'
            if vec:
                fn='Vector Fcc_F(Vector $VT_T) :: '+body+' Vector $VT_R[1]={$VR_R}; ret $VT_R; ::EFcc'
            else:
                fn='Double Fcc_F(Double $VR_T) :: '+body+' ret $VR_R; ::EFcc'
            call=f'Fcc_{method}("Fcc_F",{args}'+(')' if flux else ',1e-12,10)')
            if flux:
                fn+=' Double Fcc_OUT(Double $VR_Q) :: ret '+call+'; ::EFcc'
                call='Fcc_NEWTON("Fcc_OUT",0.0,1e-12,10)'
            add(241,method+'_'+key,('Vector $VT_Z[1]={0};' if vec else '')+expr(call),
                lib=libs,extra=fn+' '+inner,rc=2 if bad else 0,err='underflow' if bad else None,
                expected='' if bad else ('[0]\n' if vec else '0\n'))
    add(241,'discarded_result',
        expr('Fcc_NEWTON("Fcc_F",0.0,1e-12,10)'),lib=libs,expected='0\n',
        extra='Double Fcc_F(Double $VR_T) :: '+vectors([0,4],[0,TINY])+
              'Double $VR_Z='+CALL+'1); ret 0.0; ::EFcc')
    add(241,'overwrite_result',
        expr('Fcc_NEWTON("Fcc_F",0.0,1e-12,10)'),lib=libs,expected='0\n',
        extra='Double Fcc_F(Double $VR_T) :: '+vectors([0,1],[loss,1])+
              'Double $VR_Z='+CALL+'0); $VR_Z=0.0; ret $VR_Z; ::EFcc '+inner)
    add(241,'nonzero_residual',
        expr('Fcc_NEWTON("Fcc_F",0.0,1e-12,10)'),lib=libs,expected='',rc=2,err='underflow',
        extra='Double Fcc_F(Double $VR_T) :: '+vectors([0,1],[loss,1])+
              'ret '+CALL+'0)+1e-120; ::EFcc '+inner)

    # BUG-AKFLUX-001. Test order independently of pointwise ULP tolerances.
    # Two adjacent binary64 inputs may tie, but may never reverse direction.
    for group, title, a, b, left, right, q in [
        (243, 'reported', 0., 1.3, 1.9, nextafter(1.9, inf), .64999999999933389),
        (243, 'mid_left', 0., 1.3, 1.9, nextafter(1.9, inf), nextafter(.65, 0.)),
        (243, 'mid_right', 0., 1.3, 1.9, nextafter(1.9, inf), .65),
        (244, 'odd', -1., 1., nextafter(1., inf), 1.+2*ulp(1.), 0.),
        (244, 'binade', 0., 2., nextafter(2., 0.), 2., nextafter(1., 0.)),
        (244, 'large', 0., 2., nextafter(1e308, 0.), 1e308, 1.),
        (244, 'small', 0., 2., 1e-300, nextafter(1e-300, inf), 1.),
        (244, 'opposite', -1., 1., -1e308, 1e308, .25),
        (244, 'extreme_axis', -1e308, 1e308, 1., nextafter(1., inf), 0.)]:
        for sign, prefix in [(1, 'pos'), (-1, 'neg')]:
            for rev in (False, True):
                y = [sign*left, sign*right]
                if rev:
                    y.reverse()
                inc = y[0] < y[1]
                name = title+'_'+prefix+('_up' if inc else '_down')
                q2 = nextafter(q, inf)
                # The compiler rejects subnormal literals. Build 2^-1074 exactly.
                second = TINY if q2 == ulp(0.) else repr(q2)
                body = (vectors([a,b],y)+f'Double $VR_A={CALL}{q!r});\n'
                        f'Double $VR_B={CALL}{second});\n'+expr('$VR_A')+expr('$VR_B')+
                        expr('$VR_A > $VR_B' if inc else '$VR_A < $VR_B'))
                u, v = [oracle([a,b],y,t)[0] for t in (q,q2)]
                assert u <= v if inc else u >= v
                add(group,name,body,expected=f'{u:.17g}\n{v:.17g}\n0\n')
