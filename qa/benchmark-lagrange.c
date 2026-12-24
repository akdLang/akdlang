// Standalone only. The allocation observer is never installed by akdlangc.
#define main unused_entry
#include "../runtime.c"
#undef main
#include <time.h>
#include <assert.h>
static size_t live,peak;
static void *resize(void *p,size_t old,size_t n){
 live=live-old+n;
 if(peak<live)peak=live;
 void *result=realloc(p,n);
 assert(result);
 return result;
}
static void *alloc(size_t n){return resize(NULL,0,n);}
static void release(void*p,size_t n){live-=n;free(p);}
static double now(void){
 struct timespec t;
 clock_gettime(CLOCK_MONOTONIC,&t);
 return 1e9*t.tv_sec+t.tv_nsec;
}
static void probe(int force){
 size_t n;double q;
 while(scanf("%zu%la",&n,&q)==2){
  assert(n>=3 && n<=LAG_MAX && isfinite(q));
  Mat *x=mat_new(n,1),*y=mat_new(n,1);
  for(size_t i=0;i<2*n;i++){
   double a;
   assert(scanf("%la",&a)==1 && isfinite(a));
   if(i<n)assert(a!=q && (!i || a>d(x->v[i-1])));
   (i<n?x:y)->v[i%n]=bits(a);
  }
  TaggedResult z={0};
  double a=0,start=now();
  int fast=lag_fast(x,y,q,&a);
  double dt=now()-start;
  start=now();
  int status=fast && !force?0:lag_exact(x,y,q,&z);
  double et=now()-start;
  assert(!live);
  printf("%zu %d %a %d %a %d %.2f %.2f\n",peak,fast,a,status,d(z.value),(int)z.marked,dt/1000,et/1000);
  gc_finish();peak=0;
 }
}
// Independent direct basis for the small, regular reference workloads.
static __attribute__((noinline)) double basis(Mat*x,Mat*y,double q){
 long double s=0;
 for(size_t i=0;i<x->r;i++){
  long double p=d(y->v[i]);
  for(size_t j=0;j<x->r;j++)if(i!=j)
   p*=((long double)q-d(x->v[j]))/((long double)d(x->v[i])-d(x->v[j]));
  s+=p;
 }
 return (double)s;
}
int main(int argc,char **argv){
 mp_set_memory_functions(alloc,resize,release);
 if(argc==2){probe(!strcmp(argv[1],"exact"));return 0;}
 int calls[]={100000,50000,20000,10000,5000,1000,250,50};
 puts("n,pattern,round,calls,ns_per_call,peak_gmp,vector_bytes");
 for(int k=0;k<8;k++){
  int n=2<<k;
  Mat*x=mat_new(n,1),*y=mat_new(n,1);
  for(int i=0;i<n;i++){ms(x,i,0,i);ms(y,i,0,2*i+1);}
  const char *names[]={"uniform","node","recovery","direct","irregular","near","chebyshev"};
  for(int mode=0;mode<7;mode++){
   if((mode==2 && n==2)||(mode==3 && n>32))continue;
   for(int i=0;i<n;i++){
    double z=mode==4?i*i:mode==6?-cos(acos(-1.)*i/(n-1)):i;
    ms(x,i,0,z);ms(y,i,0,mode==2?2*i-1:2*z);
   }
   double q=mode==1?0:mode==2?.5:mode==5?nextafter(.5,1.):mode==6?.25:mode==4?.25:n/2.-.25;
   // Full recovery is intentionally slower. Scale batch size, keep 30 samples.
   int count=mode==2?calls[k]/10:mode==4||mode==5||mode==6?calls[k]/5:calls[k];
   for(int round=-3;round<30;round++){
    peak=0;
    double sum=0,start=now();
    for(int j=0;j<count;j++){
     double z=mode==3?basis(x,y,q):d(ak_lagrange(mh(x),mh(y),bits(q)));
     assert(z==(mode==2?0:2*q));
     sum+=z;
    }
    double dt=now()-start;
    assert(isfinite(sum) && !live);
    if(round>=0)printf("%d,%s,%d,%d,%.4f,%zu,%zu\n",n,names[mode],round,count,dt/count,peak,gc_bytes);
   }
  }
  gc_finish();
 }
}
