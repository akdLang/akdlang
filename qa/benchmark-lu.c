// Build with -I pointing to the revision of runtime.c under measurement.
#define main akdlang_main_unused
#include <runtime.c>
#undef main
#include <time.h>
#ifdef BASELINE
#define ak_luop(x,y,op) (abort(),(uint64_t)0)
#endif

static double now(void){
 struct timespec t;
 clock_gettime(CLOCK_MONOTONIC,&t);
 return t.tv_sec+t.tv_nsec*1e-9;
}
static uintptr_t live[4];
static void collect(void){
 ak_gc_pending=1;
 ak_gc_point((uintptr_t)live);
}
static void measure(int n,int shape,int op,int count){
 // shape 0: (n+1)I + J, shape 1: upper triangle, shape 2: reversed diagonal.
 live[0]=ak_matnew(n,n);live[1]=ak_matnew(n,1);
 Mat*a=mat(live[0]),*b=mat(live[1]);
 for(int i=0;i<n;i++)for(int j=0;j<n;j++)
  ms(a,i,j,shape==2?(i+j==n-1?n+2:0):i==j?n+2:shape==0||i<j);
 // 20 = cached solve; 22 = one factorization plus count solves.
 for(int trial=-1;trial<5;trial++){
  long double error=0,absolute=0,relative=0;
  live[2]=live[3]=0;collect();
  gc_peak=gc_bytes;
  if(op==20)live[2]=ak_luop(live[0],0,19);
  double elapsed=0;
  if(op==22){
   double start=now();live[2]=ak_luop(live[0],0,19);elapsed=now()-start;
  }
  for(int t=0;t<count;t++){
   for(int i=0;i<n;i++)ms(b,i,0,t+i+1);
   double start=now();
   uint64_t result=op==20||op==22?ak_luop(live[2],live[1],20):
                   op==19?ak_luop(live[0],0,19):ak_matop(live[0],live[1],op);
   elapsed+=now()-start;
   live[3]=op==3||op==18?0:result;
   if(op==8||op==15||op==16||op==20||op==22){
    Mat*x=mat(result);
    long double tail=0;
    for(int i=n-1;i>=0;i--){
     long double expected=shape==2?(t+n-i)/(n+2.L):
      shape==1?(t+i+1-tail)/(n+2.L):
      (t+i+1-n*(t+(n+1.L)/2)/(2*n+1.L))/(n+1.L);
     tail+=expected;
     error=fmaxl(error,fabsl(mg(x,i,0)-expected));
     long double r=-mg(b,i,0),scale=-r;
     for(int j=0;j<n;j++){
      long double term=(long double)mg(a,i,j)*mg(x,j,0);
      r+=term;scale+=fabsl(term);
     }
     absolute=fmaxl(absolute,fabsl(r));relative=fmaxl(relative,fabsl(r)/scale);
    }
   }
   live[3]=0;collect();
  }
  if(trial>=0)printf("%d,%d,%d,%d,%d,%.6f,%zu,%.8Le,%.8Le,%.8Le\n",
   n,shape,op,count,trial,elapsed*1e6,gc_peak,error,absolute,relative);
 }
 live[0]=live[1]=live[2]=live[3]=0;collect();
}
int main(void){
 ak_stack_top=(uintptr_t)(live+4);
 puts("n,shape,op,count,trial,total_us,peak_gc_bytes,max_error,max_abs,max_rel");
 int sizes[]={10,30,60,90},control[]={3,4,8,15,16,17,18};
 for(int i=0;i<4;i++){
  int n=sizes[i];
  for(int j=0;j<7;j++)measure(n,0,control[j],30);
#ifndef BASELINE
  for(int s=0;s<3;s++){
   measure(n,s,19,20);
   for(int k=1;k<=1000;k*=10){
    measure(n,s,15,k);measure(n,s,16,k);
    measure(n,s,20,k);measure(n,s,22,k);
   }
   fflush(stdout);
  }
#endif
 }
 gc_finish();
}
