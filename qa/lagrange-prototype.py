from fractions import Fraction as F
from math import *
import random,sys,subprocess,collections
rng=random.Random(246)
cases=[]
for i in range(700):
 n=rng.randrange(3,13)
 x=sorted(rng.uniform(-1,1) for j in range(n))
 q=rng.uniform(x[0],x[-1])
 if i%3==0:q=nextafter(x[1],x[2])
 y=[ldexp(rng.uniform(-1,1),rng.randint(-1020,1000)) for j in x]
 if i%3==1:y=x
 if i%3==2:y=[rng.uniform(-2,2) for j in x]
 cases.append((x,y,q))
u=ulp(0.)
for a in (u,sys.float_info.min,1.,1e300):
 for sign in (1,-1):
  for b in [a,nextafter(a,inf),nextafter(nextafter(a,inf),inf)]:
   cases.append(([0.,2.,4.],[sign*(a+j*(b-a)) for j in range(3)],1.))
cases.extend([([-1.,1.,2.],[-1.,1.,2.],0.),([-1e308,0.,1e308],[-1e308,0.,1e308],1.),([0.,1.,2.],[0.,sys.float_info.max,sys.float_info.max],1.5)])
for n in [17,65,129,256]:
 x=list(map(float,range(n)))
 cases.append((x,[float(i%2) for i in range(n)],.25))
x=[ldexp(1.,i) for i in range(-1022,1024,8)]
cases.append((x,x,1.1))
data=''.join(str(len(x))+' '+' '.join(float.hex(v) for v in [q]+x+y)+'\n' for x,y,q in cases)
out=subprocess.check_output([sys.argv[1],'exact'],input=data,text=True)
counts=collections.Counter()
for j,((x,y,q),line) in enumerate(zip(cases,out.splitlines(),strict=True)):
 peak,fast,a,s,b,m,dt,et=line.split()
 if s=='2':
  assert j==len(cases)-1
 else:
  t=list(map(F,y));nodes=list(map(F,x))
  for k in range(1,len(t)):
   for i in range(len(t)-1,k-1,-1):
    t[i]=(t[i]-t[i-1])/(nodes[i]-nodes[i-k])
  v=t[-1]
  for i in reversed(range(len(t)-1)):v=v*(F(q)-nodes[i])+t[i]
  if abs(v)>sys.float_info.max:assert fast=='0' and s=='1'
  else:
   z=float(v)
   assert s=='0' and z.hex()==float.fromhex(b).hex(),(j,z,b)
   assert int(m)==(abs(z)<=sys.float_info.min and F(z)!=v)
   if int(fast):assert z.hex()==float.fromhex(a).hex(),(j,z,a)
 counts[fast,s]+=1
print(counts,'peak',max(int(l.split()[0]) for l in out.splitlines()))
print(*out.splitlines()[-5:],sep='\n')
open('prototype.in','w').write(data)
open('prototype.out','w').write(out)
