/* AKODE: initial value problems y' = f(t, y). The scalar functions and the
   systems share the same steps; a scalar is a system of one component. */
enum { ODE_EULER, ODE_HEUN, ODE_RK4 };
typedef struct { uint64_t function; int scalar; size_t n; } Flow;
static int64_t ode_steps_done,ode_steps_refused;
static void flow(const Flow*f,double t,const double*y,double*out){
 uint64_t args[2]={bits(t),0};
 if(f->scalar){args[1]=bits(y[0]);out[0]=d(lib_call(f->function,args,2));}
 else{
  Mat*m=vec_new(f->n);for(size_t i=0;i<f->n;i++)vs(m,i,y[i]);
  args[1]=mh(m);Mat*r=mat(lib_call(f->function,args,2));
  if(r->r!=f->n||r->c!=1)fail("AKODE: a funcao devolveu dimensao diferente do estado");
  for(size_t i=0;i<f->n;i++)out[i]=vg(r,i);
 }
 for(size_t i=0;i<f->n;i++)if(!isfinite(out[i]))fail("AKODE: a funcao devolveu valor nao finito");
}
static void ode_step(const Flow*f,int method,double t,double h,double*y,double*w){
 size_t n=f->n;double*k1=w,*k2=k1+n,*k3=k2+n,*k4=k3+n,*z=k4+n;
 flow(f,t,y,k1);
 if(method==ODE_EULER)for(size_t i=0;i<n;i++)y[i]+=h*k1[i];
 else if(method==ODE_HEUN){
  for(size_t i=0;i<n;i++)z[i]=y[i]+h*k1[i];
  flow(f,t+h,z,k2);
  for(size_t i=0;i<n;i++)y[i]+=h/2*(k1[i]+k2[i]);
 }else{
  for(size_t i=0;i<n;i++)z[i]=y[i]+h/2*k1[i];
  flow(f,t+h/2,z,k2);
  for(size_t i=0;i<n;i++)z[i]=y[i]+h/2*k2[i];
  flow(f,t+h/2,z,k3);
  for(size_t i=0;i<n;i++)z[i]=y[i]+h*k3[i];
  flow(f,t+h,z,k4);
  for(size_t i=0;i<n;i++)y[i]+=h/6*(k1[i]+2*k2[i]+2*k3[i]+k4[i]);
 }
 for(size_t i=0;i<n;i++)if(!isfinite(y[i]))fail("AKODE: a solucao saiu do intervalo de Double");
}
static void ode_range(double t0,double t1){finite_arg(t0,"AKODE");finite_arg(t1,"AKODE");if(!isfinite(t1-t0))fail("AKODE: intervalo fora de Double");}
static double*ode_start(uint64_t h,size_t*n){
 Mat*m=finite_mat(h,"AKODE");
 if(m->c!=1||m->r>1000)fail("AKODE: estado inicial de 1 a 1000 componentes obrigatorio");
 double*y=borrow(7*8*m->r*sizeof(double));*n=m->r;
 for(size_t i=0;i<m->r;i++)y[i]=vg(m,i);
 return y;
}
// Fixed steps. path, if present, receives t and y in each row.
static void ode_fixed(const Flow*f,int method,double t0,double t1,uint64_t steps,double*y,Mat*path){
 double h=(t1-t0)/(double)steps;
 if(t1!=t0&&(t0+h==t0||t1-h==t1))fail("AKODE: passo menor que a precisao de T");
 for(uint64_t i=0;;i++){
  if(path){vs(path,i*(f->n+1),i==steps?t1:t0+(double)i*h);for(size_t k=0;k<f->n;k++)vs(path,i*(f->n+1)+k+1,y[k]);}
  if(i==steps||t1==t0)break;
  ode_step(f,method,t0+(double)i*h,h,y,y+f->n);
 }
 ode_steps_done=(int64_t)steps;ode_steps_refused=0;
}
static uint64_t ode_count(uint64_t n){if((int64_t)n<1||n>10000000)fail("AKODE: quantidade de passos entre 1 e 10000000");return n;}
static uint64_t ode_scalar(const uint64_t*a,int method){
 Flow f={A(0),1,1};double y[6]={finite_arg(DBL(2),"AKODE")};
 ode_range(DBL(1),DBL(3));ode_fixed(&f,method,DBL(1),DBL(3),ode_count(A(4)),y,NULL);
 return bits(y[0]);
}
LIB(ode_euler){return ode_scalar(a,ODE_EULER);}
LIB(ode_heun){return ode_scalar(a,ODE_HEUN);}
LIB(ode_rk4){return ode_scalar(a,ODE_RK4);}
static uint64_t ode_system(const uint64_t*a,int method){
 Flow f={A(0),0,0};uint64_t steps=ode_count(A(4));ode_range(DBL(1),DBL(3));
 double*y=ode_start(A(2),&f.n);
 ode_fixed(&f,method,DBL(1),DBL(3),steps,y,NULL);
 uint64_t r=opt_result(y,f.n);give_back(y);
 return r;
}
LIB(ode_euler_system){return ode_system(a,ODE_EULER);}
LIB(ode_heun_system){return ode_system(a,ODE_HEUN);}
LIB(ode_rk4_system){return ode_system(a,ODE_RK4);}
LIB(ode_path){
 Flow f={A(0),0,0};uint64_t steps=ode_count(A(4));ode_range(DBL(1),DBL(3));
 if(DBL(1)==DBL(3))fail("AKODE: trajetoria requer instantes diferentes");
 double*y=ode_start(A(2),&f.n);Mat*path=mat_new(steps+1,f.n+1);
 ode_fixed(&f,ODE_RK4,DBL(1),DBL(3),steps,y,path);
 give_back(y);
 return mh(path);
}
// Dormand-Prince 5(4) with local error control relative to max(1, |y|).
LIB(ode_adaptive){
 static const double c[]={0,0.2,0.3,0.8,8.0/9,1,1};
 static const double b[7][6]={{0},{1.0/5},{3.0/40,9.0/40},{44.0/45,-56.0/15,32.0/9},{19372.0/6561,-25360.0/2187,64448.0/6561,-212.0/729},{9017.0/3168,-355.0/33,46732.0/5247,49.0/176,-5103.0/18656},{35.0/384,0,500.0/1113,125.0/192,-2187.0/6784,11.0/84}};
 static const double e[]={71.0/57600,0,-71.0/16695,71.0/1920,-17253.0/339200,22.0/525,-1.0/40};
 Flow f={A(0),0,0};double t=DBL(1),end=DBL(3),tol=DBL(4);int64_t limit=(int64_t)ode_count(A(5));ode_range(t,end);
 if(!(isfinite(tol)&&tol>=1e-14&&tol<1))fail("AKODE: tolerancia entre 1e-14 e 1 obrigatoria");
 double*y=ode_start(A(2),&f.n);size_t n=f.n;double*k=y+n,*z=k+6*n; // the seventh slope reuses z afterwards
 double*last=borrow(n*sizeof(double)),h=(end-t)/100;
 ode_steps_done=ode_steps_refused=0;
 while(t!=end){
  if(ode_steps_done+ode_steps_refused>=limit)fail("AKODE: limite de passos atingido antes do fim do intervalo");
  if(fabs(h)>=fabs(end-t))h=end-t;
  if(t+h==t)fail("AKODE: passo menor que a precisao de T; o problema pode ser rigido ou singular");
  for(int s=0;s<7;s++){
   for(size_t i=0;i<n;i++){double sum=0;for(int j=0;j<s&&j<6;j++)sum+=b[s][j]*k[(size_t)j*n+i];z[i]=y[i]+h*sum;}
   int bad=0;for(size_t i=0;i<n;i++)bad|=!isfinite(z[i]);
   if(bad)fail("AKODE: a solucao saiu do intervalo de Double");
   flow(&f,t+c[s]*h,z,s<6?k+(size_t)s*n:last);
  }
  double error=0;
  for(size_t i=0;i<n;i++){double sum=e[6]*last[i];for(int j=0;j<6;j++)sum+=e[j]*k[(size_t)j*n+i];error=fmax(error,fabs(h*sum)/(tol*fmax(1,fmax(fabs(y[i]),fabs(z[i])))));}
  if(error<=1){t=h==end-t?end:t+h;memcpy(y,z,n*sizeof(double));ode_steps_done++;}else ode_steps_refused++;
  double scale=error>0?0.9*pow(error,-0.2):5;
  h*=fmin(5,fmax(0.2,scale));
 }
 uint64_t r=opt_result(y,n);give_back(y);give_back(last);
 return r;
}
LIB(ode_steps){(void)a;return (uint64_t)ode_steps_done;}
LIB(ode_refused){(void)a;return (uint64_t)ode_steps_refused;}
