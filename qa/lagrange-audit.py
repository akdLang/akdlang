"""Supplementary measurements. Usage: python3 qa/lagrange-audit.py /tmp/bench DIR"""
from decimal import Decimal as D, getcontext
from math import cos,pi,prod,ulp
from pathlib import Path
from statistics import mean
from lagrange import differential,newton
import csv,sys,subprocess

bench,folder=sys.argv[1:]
folder=Path(folder)
getcontext().prec=450


def runge(x):
    return 1/(1+25*x*x)


def series(n,kind):
    # Equally spaced integer nodes avoid perturbing the high-degree grid.
    x=list(map(float,range(n))) if kind=='uniform' else [-cos(pi*i/(n-1)) for i in range(n)]
    a=list(map(D,x))
    def f(t):
        return runge(2*t/(n-1)-1 if kind=='uniform' else t)
    y=[float(f(v)) for v in a]
    t=list(map(D,y))
    for k in range(1,n):
        for i in range(n-1,k-1,-1):
            t[i]=(t[i]-t[i-1])/(a[i]-a[i-k])
    w=[1/prod(u-v for v in a if v!=u) for u in a]
    qs=[(j+.375)/64*(x[-1]-x[0])+x[0] for j in range(64)]
    qs=[q for q in qs if q not in x]
    data=''.join(str(n)+' '+' '.join(z.hex() for z in [q]+x+y)+'\n' for q in qs)
    output=subprocess.check_output([bench,'probe'],input=data,text=True).splitlines()
    for q,res in zip(qs,output,strict=True):
        z=D(q)
        p=t[-1]
        for i in reversed(range(n-1)):
            p=p*(z-a[i])+t[i]
        terms=[u/(z-v) for u,v in zip(w,a)]
        leb=sum(map(abs,terms))/abs(sum(terms))
        peak,fast,val,status,exact,marked,dt,et=res.split()
        assert status=='0' and marked=='0', (n,kind,q,res)
        result=float.fromhex(val if fast=='1' else exact)
        assert result==float(p),(n,kind,q,result,float(p))
        yield [kind,n,q,float(p),result,float(abs(f(z)-p)),float(abs(D(result)-p)),
               float(leb),1-int(fast),int(peak),dt,et]


with (folder/'runge.csv').open('w') as file:
    writer=csv.writer(file,lineterminator='\n')
    writer.writerow('mesh n q reference result approximation_error arithmetic_error lebesgue recovery peak_gmp fast_us exact_us'.split())
    for n in (5,9,17,33,65,129,256):
        for kind in ('uniform','chebyshev'):
            rows=list(series(n,kind))
            writer.writerows(rows)
            errors=[r[5] for r in rows]
            print(n,kind,len(rows),max(errors),mean(errors),mean(e*e for e in errors)**.5,
                  max(r[6] for r in rows),max(r[7] for r in rows),sum(r[8] for r in rows),flush=True)

# SciPy is optional for the supplementary analysis and absent from the gate.
import numpy as np
from scipy.interpolate import BarycentricInterpolator
np.random.seed(246)
with (folder/'scipy.csv').open('w') as file:
    writer=csv.writer(file,lineterminator='\n')
    writer.writerow(['group','case','fraction','scipy','scipy_error_ulp'])
    for g,k,x,y,q in differential():
        if g not in (246,247,248,249,250,252,257):
            continue
        value=float(newton(x,y,q))
        actual=float(BarycentricInterpolator(x,y)(q))
        writer.writerow([g,k,value,actual,abs(actual-value)/ulp(value)])
