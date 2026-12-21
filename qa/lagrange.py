"""AKFLUX. Independent Newton divided differences over exact binary64 data."""
from decimal import Decimal, localcontext
from fractions import Fraction as F
from math import cos, pi, ldexp, inf, nextafter, ulp
from random import Random
import sys

LIB = 'CALL_LIB AKFLUX;'
CALL = 'Fcc_LAGRANGE($VT_X,$VT_Y,'
MIN = sys.float_info.min
EPS = ulp(0.0)


def literal(x):
    if isinstance(x,str):
        return x
    if 0 < abs(x) < MIN:
        return f'({int(x/EPS)}.0*(2.2250738585072014e-308/4503599627370496.0))'
    return repr(x)


def vectors(x,y):
    return ''.join(f'Vector $VT_{key}[{len(v)}]={{'+','.join(map(literal,v))+'};\n'
                   for key,v in [('X',x),('Y',y)])


def newton(x,y,q):
    nodes=list(map(F,x))
    t=list(map(F,y))
    for j in range(1,len(t)):
        for i in range(len(t)-1,j-1,-1):
            t[i]=(t[i]-t[i-1])/(nodes[i]-nodes[i-j])
    result=t[-1]
    for i in reversed(range(len(t)-1)):
        result=result*(F(q)-nodes[i])+t[i]
    return result


def differential():
    rng=Random(20261215)
    for g in range(12):
        for k in range(100):
            n=4+k%6
            x=list(range(n))
            q=rng.uniform(.1,n-1.1)
            y=[rng.uniform(-10,10) for _ in x]
            if g==0:
                q=.25+k%3
                y=[v**3-2*v+5 for v in x]
                assert newton(x,y,q)==q**3-2*q+5
            elif g in (2,4):
                x=sorted(rng.sample(range(-500 if g==4 else 0,501),n))
                q=rng.uniform(x[0],x[-1])
            elif g==3:
                x=[round(-cos(pi*i/(n-1)),14) for i in x]
                q=rng.uniform(-.99,.99)
            elif g==5:
                a=ldexp(1.,rng.randint(-990,990))
                b=ldexp(1.,rng.randint(-960,960))
                x=[v*a for v in x]
                q*=a
                y=[v*b for v in y]
            elif g==6:
                q=nextafter(float(1+k%(n-2)),inf if k%2 else -inf)
            elif g==7:
                a=ldexp(1.,k-50)
                x=[0.,a,nextafter(a,inf),2*a]
                q=a*1.25
                y=y[:4]
            elif g==8:
                a=ldexp(1.,k*10-500)
                x=[-1,0,1,2]
                y=[-3*a,-a,a,3*a]
                q=nextafter(.5,inf if k%2 else 0.)
            elif g==9:
                x=[0,2,4]
                y=[0,(k+1)*EPS,2*(k+1)*EPS]
                q=1.
            elif g==10:
                n=20+k%21
                x=list(range(n))
                y=[(-1)**i for i in x]
                q=.125+(k//21)/16
            elif g==11:
                x=[0.,1.]
                y=[rng.uniform(-1e100,1e100),rng.uniform(-1e100,1e100)]
                q=rng.random()
            yield 246+g,f'case_{k:03}',x,y,q


def register(case,expr):
    def add(g,name,body,**kw):
        case(f'LG{g}',name,body,lib=kw.pop('lib',LIB),**kw)

    for group,name,x,y,q in differential():
        exact=newton(x,y,q)
        want=float(exact)
        with localcontext() as ctx:
            ctx.prec=1100
            assert float(Decimal(exact.numerator)/Decimal(exact.denominator))==want
        call=CALL+literal(q)+')'
        body=vectors(x,y)+expr(call)
        if abs(want)<=MIN and F(want)!=exact:
            add(group,name,body,rc=2,err='underflow',expected='')
        else:
            if group==257:
                body+=expr(call.replace('LAGRANGE','INTERPLIN'))
            add(group,name,body,expected=f'{want:.17g}\n'*(2 if group==257 else 1))

    for name,x,y,q,want in [
        ('line',[0,1],[0,10],.5,5),('square',[0,1,2],[0,1,4],1.5,2.25),
        ('even',[-1,0,1],[1,0,1],.5,.25),('cube',[0,1,2,3],[0,1,8,27],1.5,3.375),
        ('constant',[0,1,2,3],[7,7,7,7],2.4,7),
        ('example',[0,10,20,30],[0,100,400,900],15,225),
        ('quartic',[-2,-1,0,1,2],[16,1,0,1,16],1.5,5.0625),
        ('irregular',[0,1,4],[0,1,16],2,4),('abs_zero',[-1,1,2],[-1,1,2],0,0),
        ('odd',[-1,0,1],[-1,0,1],.25,.25),
        ('wide',[-1e308,0,1e308],[-1,0,1],5e307,.5),
        ('tiny',[0,1e-300,2e-300],[0,1,4],1.5e-300,2.2500000000000004),
        ('wide_y',[0,1,2],[-1e308,0,1e308],.5,-5e307),
        ('nearest_even',[0,2,4],[1.,1.+ulp(1.),1.+2*ulp(1.)],1,1.),
        ('nearest_odd',[0,2,4],[1.+ulp(1.),1.+2*ulp(1.),1.+3*ulp(1.)],1,1.+2*ulp(1.)),
        ('exact_min',[0,2,4],[MIN-2*EPS,MIN+2*EPS,MIN+6*EPS],1,MIN),
        ('negative_tie',[0,2,4],[-1.,-1.-ulp(1.),-1.-2*ulp(1.)],1,-1.),
        ('overshoot',[0,1,2],[0,1,1.125],1.5,1.171875),
        ('remote',[0,1,2],[1,1,9],.5,0),
        ('extreme_shift',[-1e308,0,1e-300,1e308],[-1e308,0,1e-300,1e308],1,1)]:
        assert float(newton(x,y,q))==want,(name,float(newton(x,y,q)),want)
        add(258,name,vectors(x,y)+expr(CALL+literal(q)+')'),expected=f'{want:.17g}\n')
    for i,v in enumerate([-0.,EPS,4.]):
        add(258,'node_'+str(i),vectors([0,1,2],[-0.,EPS,4.])+expr(CALL+str(i)+')'),expected=f'{v:.17g}\n')

    for name,x,y,q,err in [
        ('one',[1],[2],1,'dois pontos'),('length',[0,1],[0,1,4],.5,'dimensoes'),
        ('repeated',[0,1,1],[0,1,2],1,'repetidos'),('same',[0,1,1],[0,1,1],0,'repetidos'),
        ('descending',[2,1,0],[4,1,0],1,'crescente'),('unordered',[0,2,1],[0,4,1],1,'crescente'),
        ('below',[0,1,2],[0,1,4],-1,'fora do intervalo'),('above',[0,1,2],[0,1,4],3,'fora do intervalo'),
        ('nan_x',[0,'0.0/0.0',2],[0,1,4],0,'finitos'),
        ('inf_y',[0,1,2],[0,'1.0/0.0',4],0,'finitos'),
        ('nan_q',[0,1,2],[0,1,4],'0.0/0.0','finito'),
        ('zeroes',[-0.,0.,1],[0,0,1],0,'repetidos'),
        ('limit',list(range(257)),[0]*257,0,'limite de pontos'),
        ('overflow',[0,1,2],[0,sys.float_info.max,sys.float_info.max],1.5,'intervalo numerico'),
        ('rounded_min',[0,2,4],[MIN,MIN+EPS,MIN+2*EPS],.5,'underflow'),
        ('lost_zero',[0,2,4],[0,EPS,2*EPS],.25,'underflow'),
        ('resource',[ldexp(1.,i) for i in range(-1022,1024,8)],
                    [ldexp(1.,i) for i in range(-1022,1024,8)],1.1,'limite de precisao')]:
        add(259,name,vectors(x,y)+expr(CALL+literal(q)+')'),rc=2,expected='',err=err)
    for name,body,lib,msg in [('import',CALL+'0)','', 'AKFLUX'),
                              ('arity','Fcc_LAGRANGE($VT_X,$VT_Y)',LIB,','),
                              ('type','Fcc_LAGRANGE(1,$VT_Y,0)',LIB,'Vector'),
                              ('query',CALL+'$VT_X)',LIB,'Double')]:
        add(259,name,vectors([0,1],[1,2])+expr(body),lib=lib,compile_error=True,err=msg)
    add(259,'empty','Vector $VT_X[0];',compile_error=True,err='dimensao')
    for name,x,y,qs in [
        ('capacity',list(range(256)),list(range(256)),[.5,128.5]),
        ('even',[-2,-1,0,1,2],[4,1,0,1,4],[-.5,.5]),
        ('odd',[-2,-1,0,1,2],[-8,-1,0,1,8],[-.5,.5]),
        ('monotone',[0,1,2,3],[0,1,4,9],[.5,nextafter(.5,1.)]),
        ('linear_combination',[0,1,2],[1,5,13],[.5,1.5]),
        ('base',[0,1,2],[0,1,4],[.5,1.5]),
        ('affine_axis',[3,5,7],[0,1,4],[4,6]),
        ('repeat',[0,1,2],[1,4,3],[.75,.75])]:
        body=vectors(x,y)+''.join(expr(CALL+literal(q)+')') for q in qs)
        add(260,name,body,expected=''.join(f'{float(newton(x,y,q)):.17g}\n' for q in qs))
    add(260,'alias',vectors([0,1,2],[3,4,5])+expr('Fcc_LAGRANGE($VT_X,$VT_X,0.25)')+
        expr(CALL+'0.5)')+expr('$VT_X')+expr('$VT_Y'),expected='0.25\n3.5\n[0, 1, 2]\n[3, 4, 5]\n')

    # Instrumented callbacks: only an exact node can ignore a remote ordinate.
    loss='Fcc_DERIV("Fcc_LOSS",0.0,0.25)'
    inner='Double Fcc_LOSS(Double $VR_T) :: ret 1e300*Fcc_EXP($VR_T-800.0)+1e-120; ::EFcc'
    for method,args in [('NEWTON','0.0'),('NEWTONSYSTEM','$VT_Z'),('BISECTION','0.0,1.0'),
                        ('SECANT','0.0,1.0'),('DERIV','0.0,0.25'),('SIMPSON','0.0,1.0,4'),
                        ('TRAPEZOID','0.0,1.0,4'),('INTERPLIN','')]:
        for key,x,y,q,pre,result,bad in [
            ('clean',[-1,1,2],[-1,1,2],0,'','$VR_P',False),
            ('remote',[-1,1,2],[-1,1,loss+'+2'],0,'','$VR_P',True),
            ('node',[0,1,2],[0,1,loss],0,'','$VR_P',False),
            ('active',[0,1,2],[loss,1,2],0,'','$VR_P',True),
            ('constant',[0,1,2],[0,0,loss],.5,'','$VR_P',True),
            ('overwrite',[0,1,2],[0,0,loss],.5,'$VT_Y[2]=0;','$VR_P',False),
            ('discard',[0,1,2],[0,0,loss],.5,'','0.0',False),
            ('axis',[0,1,loss+'+2'],[0,1,2],0,'','$VR_P',True),
            ('query',[0,1,2],[0,1,2],loss,'','$VR_P',True),
            ('small',[0,2,4],[0,EPS,2*EPS],.25,'','$VR_P+1e-120',True),
            ('two',[0,1],[0,loss],.5,'','$VR_P',True),
            ('before',[0,1,2],[0,1,2],0,'Double $VR_L=1e300*Fcc_EXP(-800.0);','$VR_P+$VR_L',True),
            ('after',[0,1,2],[0,1,2],0,'','$VR_P+1e300*Fcc_EXP(-800.0)',True)]:
            body=vectors(x,y)+pre+'Double $VR_P='+CALL+literal(q)+');'
            if method=='INTERPLIN':
                body+='Vector $VT_V[2]={'+result+',1}; Vector $VT_I[2]={0,1};'
                result='Fcc_INTERPLIN($VT_I,$VT_V,0)'
            vec=method=='NEWTONSYSTEM'
            if vec:
                fn='Vector Fcc_F(Vector $VT_T) :: '+body+' Vector $VT_R[1]={'+result+'}; ret $VT_R; ::EFcc'
            else:
                fn='Double Fcc_F(Double $VR_T) :: '+body+' ret '+result+'; ::EFcc'
            if method in ('DERIV','SIMPSON','TRAPEZOID'):
                fn+=' Double Fcc_OUT(Double $VR_Q) :: ret Fcc_'+method+'("Fcc_F",'+args+'); ::EFcc'
                call='Fcc_NEWTON("Fcc_OUT",0.0,1e-12,10)'
            elif method=='INTERPLIN':
                call='Fcc_NEWTON("Fcc_F",0.0,1e-12,10)'
            else:
                call='Fcc_'+method+'("Fcc_F",'+args+',1e-12,10)'
            add(261,method+'_'+key,('Vector $VT_Z[1]={0};' if vec else '')+expr(call),
                lib=LIB+' CALL_LIB AKSOLVER; CALL_LIB AKMATH;',extra=fn+' '+inner,
                rc=2 if bad else 0,err='underflow' if bad else None,
                expected='' if bad else ('[0]\n' if vec else '0\n'))
