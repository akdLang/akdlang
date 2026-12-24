/* AKOPT: minimum and maximum of functions of the program. A search that reaches
   the limit of iterations returns the best point and Fcc_OPTCONVERGED is false. */
static struct { int converged; int64_t iterations; double value; const char*status; } opt;
typedef struct { uint64_t function,gradient; double sign; size_t n; } Goal;
static uint64_t opt_status(int converged,int64_t iterations,double value,const char*status){opt.converged=converged;opt.iterations=iterations;opt.value=value;opt.status=status;return 0;}
static void opt_check(uint64_t tolerance,uint64_t limit){
 double t=d(tolerance);
 if(!(isfinite(t)&&t>0))fail("AKOPT: tolerancia positiva finita obrigatoria");
 if((int64_t)limit<1||limit>10000000)fail("AKOPT: limite de iteracoes entre 1 e 10000000");
}
static double sample1(const Goal*g,double x){
 uint64_t v=bits(x);double y=d(lib_call(g->function,&v,1));
 if(!isfinite(y))fail("AKOPT: a funcao devolveu valor nao finito");
 return g->sign*y;
}
// The program receives a copy, so it cannot change the search.
static double sample(const Goal*g,const double*x){
 Mat*m=vec_new(g->n);for(size_t i=0;i<g->n;i++)vs(m,i,x[i]);
 uint64_t h=mh(m);double y=d(lib_call(g->function,&h,1));
 if(!isfinite(y))fail("AKOPT: a funcao devolveu valor nao finito");
 return g->sign*y;
}
static double step_of(double x){double h=6.055454452393343e-6*fmax(1,fabs(x));volatile double y=x+h;return y-x;} // cube root of epsilon
static void slope(const Goal*g,double*x,double*out){
 if(g->gradient){
  Mat*m=vec_new(g->n);for(size_t i=0;i<g->n;i++)vs(m,i,x[i]);
  uint64_t h=mh(m);Mat*r=mat(lib_call(g->gradient,&h,1));
  if(r->r!=g->n||r->c!=1)fail("AKOPT: gradiente com dimensao diferente do ponto");
  for(size_t i=0;i<g->n;i++){out[i]=g->sign*vg(r,i);if(!isfinite(out[i]))fail("AKOPT: gradiente nao finito");}
  return;
 }
 for(size_t i=0;i<g->n;i++){
  double old=x[i],h=step_of(old);
  x[i]=old+h;double up=sample(g,x);
  x[i]=old-h;double down=sample(g,x);
  x[i]=old;out[i]=(up-down)/(2*h);
 }
}
static double*start_of(uint64_t h,size_t*n){
 Mat*m=finite_mat(h,"AKOPT");
 if(m->c!=1||m->r>100)fail("AKOPT: Vector inicial de 1 a 100 componentes obrigatorio");
 double*x=memory(m->r*sizeof(double));*n=m->r;
 for(size_t i=0;i<m->r;i++)x[i]=vg(m,i);
 return x;
}
static uint64_t opt_result(const double*x,size_t n){Mat*m=vec_new(n);for(size_t i=0;i<n;i++)vs(m,i,x[i]);return mh(m);}

// Brent: golden section with parabolic steps.
static uint64_t line_search(const uint64_t*a,double sign,int parabolic){
 Goal g={A(0),0,sign,1};double lo=finite_arg(DBL(1),"AKOPT"),hi=finite_arg(DBL(2),"AKOPT"),tol=DBL(3);int64_t limit=INT(4),i=0;
 opt_check(A(3),A(4));
 if(!(lo<hi))fail("AKOPT: intervalo crescente obrigatorio");
 const double gold=0.3819660112501051;
 double x=lo+gold*(hi-lo),w=x,v=x,fx=sample1(&g,x),fw=fx,fv=fx,step=0,last=0;int done=0;
 for(;i<limit;i++){
  double mid=lo+(hi-lo)/2,t=tol*fabs(x)+1e-300,t2;
  t=fmax(t,1.5e-8*fabs(x));t=fmax(t,tol*1e-3);t2=2*t;
  if(fabs(x-mid)<=t2-(hi-lo)/2){done=1;break;}
  int golden=1;
  if(parabolic&&fabs(last)>t){
   double r=(x-w)*(fx-fv),q=(x-v)*(fx-fw),p=(x-v)*q-(x-w)*r;
   q=2*(q-r);if(q>0)p=-p;else q=-q;
   double before=last;last=step;
   if(fabs(p)<fabs(q*before/2)&&p>q*(lo-x)&&p<q*(hi-x)){step=p/q;double u=x+step;if(u-lo<t2||hi-u<t2)step=copysign(t,mid-x);golden=0;}
  }
  if(golden){last=x<mid?hi-x:lo-x;step=gold*last;}
  double u=x+(fabs(step)>=t?step:copysign(t,step)),fu=sample1(&g,u);
  if(fu<=fx){if(u<x)hi=x;else lo=x;v=w;fv=fw;w=x;fw=fx;x=u;fx=fu;}
  else{if(u<x)lo=u;else hi=u;if(fu<=fw||w==x){v=w;fv=fw;w=u;fw=fu;}else if(fu<=fv||v==x||v==w){v=u;fv=fu;}}
 }
 opt_status(done,i,sign*fx,done?"convergiu":"limite de iteracoes atingido");
 return bits(x);
}
LIB(opt_min1){return line_search(a,1,1);}
LIB(opt_max1){return line_search(a,-1,1);}
LIB(opt_golden){return line_search(a,1,0);}

// Nelder-Mead with the coefficients that adapt to the dimension.
static uint64_t simplex(const uint64_t*a,double sign){
 Goal g={A(0),0,sign,0};opt_check(A(2),A(3));
 double*start=start_of(A(1),&g.n),tol=DBL(2);size_t n=g.n,m=n+1;int64_t limit=INT(3),i=0;int done=0;
 double k=(double)n,expand=n>1?1+2/k:2,contract=n>1?0.75-1/(2*k):0.5,shrink=n>1?1-1/k:0.5;
 double*p=memory((m*n+m+3*n)*sizeof(double)),*f=p+m*n,*c=f+m,*r=c+n,*e=r+n;
 for(size_t j=0;j<m;j++){memcpy(p+j*n,start,n*sizeof(double));if(j)p[j*n+j-1]+=start[j-1]?0.05*start[j-1]:0.00025;f[j]=sample(&g,p+j*n);}
 for(;i<limit;i++){
  size_t best=0,worst=0,second=0;
  for(size_t j=1;j<m;j++){if(f[j]<f[best])best=j;if(f[j]>=f[worst])worst=j;}
  second=best;
  for(size_t j=0;j<m;j++)if(j!=worst&&f[j]>f[second])second=j;
  double size=0;
  for(size_t j=0;j<m;j++)for(size_t q=0;q<n;q++)size=fmax(size,fabs(p[j*n+q]-p[best*n+q])/fmax(1,fabs(p[best*n+q])));
  if(size<=tol&&fabs(f[worst]-f[best])<=tol*fmax(1,fabs(f[best]))){done=1;break;}
  for(size_t q=0;q<n;q++){double s=0;for(size_t j=0;j<m;j++)if(j!=worst)s+=p[j*n+q]/k;c[q]=s;r[q]=2*s-p[worst*n+q];}
  double fr=sample(&g,r),fe;const double*take=NULL;
  if(fr<f[best]){for(size_t q=0;q<n;q++)e[q]=c[q]+expand*(r[q]-c[q]);fe=sample(&g,e);if(fe<fr){take=e;fr=fe;}else take=r;}
  else if(fr<f[second]||(n==1&&fr<f[worst]))take=r;
  else{
   const double*from=fr<f[worst]?r:p+worst*n;double least=fmin(fr,f[worst]);
   for(size_t q=0;q<n;q++)e[q]=c[q]+contract*(from[q]-c[q]);
   fe=sample(&g,e);
   if(fe<least){take=e;fr=fe;}
  }
  if(take){memcpy(p+worst*n,take,n*sizeof(double));f[worst]=fr;continue;}
  for(size_t j=0;j<m;j++)if(j!=best){for(size_t q=0;q<n;q++)p[j*n+q]=p[best*n+q]+shrink*(p[j*n+q]-p[best*n+q]);f[j]=sample(&g,p+j*n);}
 }
 size_t best=0;for(size_t j=1;j<m;j++)if(f[j]<f[best])best=j;
 opt_status(done,i,sign*f[best],done?"convergiu":"limite de iteracoes atingido");
 uint64_t result=opt_result(p+best*n,n);
 free(start);free(p);
 return result;
}
LIB(opt_min){return simplex(a,1);}
LIB(opt_max){return simplex(a,-1);}

// BFGS with a search that keeps the curvature positive.
static uint64_t descent(uint64_t function,uint64_t gradient,uint64_t start,uint64_t tolerance,uint64_t limit){
 Goal g={function,gradient,1,0};opt_check(tolerance,limit);
 double*x=start_of(start,&g.n),tol=d(tolerance);size_t n=g.n;int64_t i=0;
 double*h=memory((n*n+5*n)*sizeof(double)),*s=h+n*n,*y=s+n,*q=y+n,*u=q+n,*z=u+n,fx=sample(&g,x);
 const char*status="limite de iteracoes atingido";int done=0,fresh=1;
 slope(&g,x,q);
 for(;i<(int64_t)limit;i++){
  double norm=0,down=0;
  for(size_t j=0;j<n;j++)norm=fmax(norm,fabs(q[j]));
  if(norm<=tol){done=1;status="convergiu";break;}
  if(fresh)for(size_t j=0;j<n*n;j++)h[j]=j%(n+1)?0:1/fmax(1,norm);
  for(size_t j=0;j<n;j++){s[j]=0;for(size_t k=0;k<n;k++)s[j]-=h[j*n+k]*q[k];down+=s[j]*q[j];}
  if(!(down<0)){if(fresh){status="direcao de descida nao encontrada";break;}fresh=1;continue;}
  double lo=0,hi=INFINITY,t=1,fz=fx,curve=0;int found=0;
  for(int k=0;k<60;k++){
   for(size_t j=0;j<n;j++)z[j]=x[j]+t*s[j];
   fz=sample(&g,z);
   if(!(fz<=fx+1e-4*t*down)){hi=t;t=lo+(hi-lo)/2;continue;}
   slope(&g,z,u);curve=0;for(size_t j=0;j<n;j++)curve+=u[j]*s[j];
   found=1;
   if(curve<0.9*down){lo=t;t=isinf(hi)?2*t:lo+(hi-lo)/2;if(isfinite(t)&&t<1e30)continue;}
   break;
  }
  if(!found){if(fresh){status="sem reducao do valor na precisao disponivel";break;}fresh=1;continue;}
  double sy=0,yy=0;int same=1;
  // u is the slope at the last accepted point, which may not be z.
  for(size_t j=0;j<n;j++)z[j]=x[j]+(fz<=fx+1e-4*t*down?t:lo)*s[j];
  double took=fz<=fx+1e-4*t*down?t:lo;
  fz=sample(&g,z);slope(&g,z,u);
  for(size_t j=0;j<n;j++){if(z[j]!=x[j])same=0;s[j]=took*s[j];y[j]=u[j]-q[j];sy+=s[j]*y[j];yy+=y[j]*y[j];x[j]=z[j];q[j]=u[j];}
  fx=fz;
  if(same){status="sem reducao do valor na precisao disponivel";break;}
  if(!(sy>1e-300)||!(yy>0)){fresh=1;continue;}
  if(fresh)for(size_t j=0;j<n*n;j++)h[j]=j%(n+1)?0:sy/yy;
  fresh=0;
  double yhy=0;
  for(size_t j=0;j<n;j++){z[j]=0;for(size_t k=0;k<n;k++)z[j]+=h[j*n+k]*y[k];}
  for(size_t j=0;j<n;j++)yhy+=y[j]*z[j];
  for(size_t j=0;j<n;j++)for(size_t k=0;k<n;k++)h[j*n+k]+=(1+yhy/sy)*s[j]*s[k]/sy-(z[j]*s[k]+s[j]*z[k])/sy;
 }
 opt_status(done,i,fx,status);
 uint64_t result=opt_result(x,n);
 free(x);free(h);
 return result;
}
LIB(opt_descent){return descent(A(0),0,A(1),A(2),A(3));}
LIB(opt_descent_with){return descent(A(0),A(1),A(2),A(3),A(4));}
LIB(opt_gradient){
 Goal g={A(0),0,1,0};double*x=start_of(A(1),&g.n),*out=memory(g.n*sizeof(double));
 slope(&g,x,out);
 uint64_t r=opt_result(out,g.n);free(x);free(out);
 return finite_out(mat(r),"AKOPT");
}
LIB(opt_converged){(void)a;return (uint64_t)opt.converged;}
LIB(opt_iterations){(void)a;return (uint64_t)opt.iterations;}
LIB(opt_value){(void)a;return bits(opt.value);}
LIB(opt_status_text){(void)a;return text_of(opt.status?opt.status:"nenhuma busca executada");}
