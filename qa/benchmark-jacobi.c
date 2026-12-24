// cc -std=c11 -O2 -static -fno-pie -no-pie qa/benchmark-jacobi.c -lgmp -lm -o bench
#define AK_JACOBI_TEST
#define main akdlang_runtime_entry_unused
#include "../runtime.c"
#undef main
#include <time.h>
#include <sys/resource.h>

static uintptr_t live[5];
static void collect(void){
 ak_gc_pending=1;
 ak_gc_point((uintptr_t)live);
}
static double now(void){
 struct timespec ts;
 clock_gettime(CLOCK_MONOTONIC,&ts);
 return ts.tv_sec+ts.tv_nsec*1e-9;
}
static const char*names[]={"Gauss","Gauss-Jordan","LU_total","LU_reuso","Jacobi","Gauss-Seidel"};
static void measure(int n,int slow,int method){
 // Known x=(1,...,n), A=(diag+1)I-J. J is all ones.
 int diag=slow?n:2*(n-1);
 live[0]=ak_matnew(n,n);live[1]=ak_matnew(n,1);live[2]=ak_matnew(n,1);
 Mat*a=mat(live[0]),*b=mat(live[1]);
 for(int i=0;i<n;i++){
  for(int j=0;j<n;j++)ms(a,i,j,i==j?diag:-1);
  ms(b,i,0,(diag+1)*(i+1)-n*(n+1)/2);
 }
 gc_peak=gc_bytes;
 if(method==3)live[3]=ak_luop(live[0],0,19);
 for(int trial=-1;trial<7;trial++){
  double start=now();
  if(method==2)live[3]=ak_luop(live[0],0,19);
  if(method==5)live[4]=ak_gaussseidel(live[0],live[1],live[2],bits(1e-14),10000);
  else if(method==4)live[4]=ak_jacobi(live[0],live[1],live[2],bits(1e-14),10000);
  else if(method>=2)live[4]=ak_luop(live[3],live[1],20);
  else live[4]=ak_matop(live[0],live[1],method==0?15:16);
  double us=(now()-start)*1e6;
  Mat*x=mat(live[4]);
  long double error=0,absolute=0,relative=0;
  for(int i=0;i<n;i++){
   error=fmaxl(error,fabsl(mg(x,i,0)-(i+1.L)));
   long double residual=-mg(b,i,0),scale=fabsl(residual);
   for(int j=0;j<n;j++){
    long double term=(long double)mg(a,i,j)*mg(x,j,0);
    residual+=term;scale+=fabsl(term);
   }
   absolute=fmaxl(absolute,fabsl(residual));
   relative=fmaxl(relative,fabsl(residual)/scale);
  }
  if(!isfinite(error) || error/n>1e-11L || relative>1e-12L)fail("benchmark: erro numerico");
  struct rusage u;
  getrusage(RUSAGE_SELF,&u);
  if(trial>=0)printf("%d,%s,%s,%d,%.9g,%" PRIu64 ",%.9Le,%.9Le,%.9Le,%.9Le,%zu,%zu,%ld\n",
    n,slow?"lenta":"rapida",names[method],trial+1,us,method==5?gaussseidel_updates:method==4?jacobi_updates:0,
    error,error/n,absolute,relative,gc_peak,method>=4?n*(3*sizeof(long double)+sizeof(uint8_t)):0,u.ru_maxrss);
  if(method==2)live[3]=0;
  live[4]=0;collect();
 }
 memset(live,0,sizeof live);collect();
}
int main(int argc,char**argv){
 ak_stack_top=(uintptr_t)(live+5);
 if(argc!=4)return 1;
 int n=atoi(argv[1]),slow=atoi(argv[2]),method=atoi(argv[3]);
 if((n!=10 && n!=30 && n!=60 && n!=90) || slow<0 || slow>1 || method<0 || method>5)return 1;
 measure(n,slow,method);
 gc_finish();
}
