// cc -O2 -std=c11 -static qa/benchmark-interplin.c -lgmp -lm -o /tmp/bench
#define main unused_entry
#include "../runtime.c"
#undef main
#include <assert.h>
#include <time.h>

static double ns(void){
 struct timespec t;
 clock_gettime(CLOCK_MONOTONIC,&t);
 return 1e9*t.tv_sec+t.tv_nsec;
}
static __attribute__((noinline)) double reference(Mat*x,Mat*y,double q,int check){
 size_t n=x->r;
 if(check){
  assert(n>=2 && y->r==n && isfinite(q));
  for(size_t i=0;i<n;i++){
   assert(isfinite(d(x->v[i])) && isfinite(d(y->v[i])));
   assert(!i || d(x->v[i-1])<d(x->v[i]));
  }
  assert(q>=d(x->v[0]) && q<=d(x->v[n-1]));
 }
 size_t a=0,b=n-1;
 while(b-a>1){
  size_t m=(a+b)/2;
  if(q<d(x->v[m]))b=m;else a=m;
 }
 long double t=(q-d(x->v[a]))/(long double)(d(x->v[b])-d(x->v[a]));
 return d(y->v[a])+t*(d(y->v[b])-d(y->v[a]));
}
int main(void){
 int sizes[]={2,8,16,64,256,1024,4096,8192};
 int calls[]={100000,100000,100000,50000,20000,10000,5000,2000};
 puts("n,pattern,round,method,calls,ns_per_call,gc_payload,allocations");
 for(int k=0;k<8;k++){
  int n=sizes[k],count=calls[k];
  Mat*x=mat_new(n,1),*y=mat_new(n,1);
  for(int i=0;i<n;i++){ms(x,i,0,i);ms(y,i,0,2*i+1);}
  double *q=malloc(count*sizeof(double));
  for(int random=0;random<=1;random++){
   uint32_t state=20261215;
   double expected=0;
   for(int j=0;j<count;j++){
    state=1664525u*state+1013904223u;
    q[j]=(random?state:(uint32_t)j)%(n-1)+.25;
    expected+=2*q[j]+1;
   }
   for(int r=-3;r<30;r++)for(int m=0;m<3;m++){
    int method=(m+r+3)%3;
    size_t before=gc_allocated;
    double sum=0,start=ns();
    for(int j=0;j<count;j++)
     sum+=method==0?d(ak_interplin(mh(x),mh(y),bits(q[j]))):reference(x,y,q[j],method==1);
    double elapsed=ns()-start;
    assert(sum==expected && gc_allocated==before);
    if(r>=0)printf("%d,%s,%d,%s,%d,%.5f,%zu,%zu\n",n,random?"random":"seq",r,
       method==0?"AKFLUX":method==1?"C":"C-search",count,elapsed/count,gc_bytes,gc_allocated-before);
   }
  }
  free(q);
  gc_finish();
 }
}
