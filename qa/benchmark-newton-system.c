// Measure the C core and an allocating vector callback in the same process.
// A fresh process per dimension/regime keeps RSS maxima independent.
#define AK_SYSTEM_TEST
#define SYSTEM_EVENT(event) event()
static void sample_start(void),sample_end(void),jac_start(void),jac_end(void);
static void solve_start(void),solve_end(void);
#define main akdlang_entry_unused
#include "../runtime.c"
#undef main
#include <time.h>
#include <sys/resource.h>

static uintptr_t roots[2];
static int slow;
static double t_sample,t_jac,t_solve,samples,jacobians,solves;
static double now(void){
 struct timespec ts;
 clock_gettime(CLOCK_MONOTONIC,&ts);
 return ts.tv_sec*1e6+ts.tv_nsec/1e3;
}
static void sample_start(void){t_sample=now();}
static void sample_end(void){samples+=now()-t_sample;}
static void jac_start(void){t_jac=now()-samples;}
static void jac_end(void){jacobians+=now()-t_jac-samples;}
static void solve_start(void){t_solve=now();}
static void solve_end(void){solves+=now()-t_solve;}
static uint64_t equations(uint64_t h){
 ak_gc_point((uintptr_t)roots);
 Mat*x=mat(h),*f=mat_new(x->r,1);
 for(size_t i=0;i<x->r;i++){
  double v=mg(x,i,0);
  ms(f,i,0,slow?(v-1)*(v-1):v*v-4);
 }
 return mh(f);
}
int main(int argc,char**argv){
 if(argc!=3)return 1;
 int n=atoi(argv[1]);slow=atoi(argv[2]);
 if(n<1 || n>90 || slow<0 || slow>1)return 1;
 ak_stack_top=(uintptr_t)(roots+2);
 roots[0]=ak_matnew(n,1);
 for(int i=0;i<n;i++)ms(mat(roots[0]),i,0,3);
 for(int rep=0;rep<=7;rep++){
  gc_peak=gc_bytes;
  samples=jacobians=solves=0;
  double start=now();
  roots[1]=ak_newtonsystem(equations,roots[0],bits(1e-12),100);
  double elapsed=now()-start;
  long double target=slow?1:2,error=0,residual[90];
  for(int i=0;i<n;i++){
   long double x=mg(mat(roots[1]),i,0);
   error=fmaxl(error,fabsl(x-target));
   residual[i]=slow?(x-1)*(x-1):(x-2)*(x+2);
   if(!isfinite(x) || fabsl(residual[i])>1e-12L || error>2e-11L)fail("benchmark: erro numerico");
  }
  size_t k=system_counts[0];
  if(system_counts[1]!=1+k*(2*n+1) || system_counts[2]!=k || system_counts[3]!=k)
   fail("benchmark: contagem incorreta");
  struct rusage r;
  getrusage(RUSAGE_SELF,&r);
  if(rep){
   printf("%d,%s,%d,%.6f,%.6f,%.6f,%.6f,%zu,%zu,%zu,%zu,%.12Le,%.12Le,%zu,%zu,%ld,\"[",
     n,slow?"dupla":"simples",rep,elapsed,samples,jacobians,solves,k,system_counts[1],
     system_counts[2],system_counts[3],error,error/target,gc_peak,system_counts[4],r.ru_maxrss);
   for(int i=0;i<n;i++)printf("%s%.12Le",i?",":"",residual[i]);
   puts("]\"");
  }
  roots[1]=0;ak_gc_pending=1;ak_gc_point((uintptr_t)roots);
 }
 gc_finish();
}
