#define AK_LU_TEST /* Count actual LU factorizations in this direct harness only. */
#define AK_JACOBI_TEST
#define AK_SYSTEM_TEST
#define main akdlang_runtime_entry_unused
#include "../runtime.c"
#undef main
#include <assert.h>
static uint64_t flux_square(uint64_t x){return bits(d(x)*d(x));}
static uint64_t solver_poly(uint64_t x){return bits(d(x)*d(x)-2);}
static uintptr_t ns_roots[3];
static uint64_t ns_circle(uint64_t h){
 // Force collection while the isolated callback input is only a native root.
 ak_gc_point((uintptr_t)ns_roots);
 double x=mg(mat(h),0,0),y=mg(mat(h),1,0);
 Mat*f=mat_new(2,1);
 ms(f,0,0,x*x+y*y-25);ms(f,1,0,x-y-1);
 return mh(f);
}
static uint64_t flag_noise(uint64_t value){
 assert(!fetestexcept(FE_UNDERFLOW));
 assert(feraiseexcept(FE_UNDERFLOW)==0);
 return bits(1);
}
static uint64_t flag_zero(uint64_t value){
 assert(!fetestexcept(FE_UNDERFLOW));
 return bits(0);
}
// TRY as the generated code does it, but an error continues at a longjmp.
#include <setjmp.h>
void ak_try(Catch*);
static jmp_buf landing;
// Below every frame in use, where the generated code would be.
static __attribute__((always_inline)) inline uintptr_t below(void){uintptr_t x;__asm__("mov %%rsp,%0":"=r"(x));return ((x-32768)&~(uintptr_t)15)+8;}
static void land(void){longjmp(landing,1);}
#define CATCHES(record,...) (setjmp(landing)?1:((record).resume=(uintptr_t)land,(record).rsp=below(),ak_try(&(record)),(void)(__VA_ARGS__),ak_catcher=(record).outer,0))
// Every register that a C caller keeps comes back: 1 when all have their values.
__attribute__((used)) Catch registers_record;
__asm__(".text\nregisters_kept:\n push %rbx\n push %rbp\n push %r12\n push %r13\n push %r14\n push %r15\n sub $8,%rsp\n"
 " mov $1,%ebx\n mov $2,%ebp\n mov $3,%r12d\n mov $4,%r13d\n mov $5,%r14d\n mov $6,%r15d\n"
 " mov $registers_record,%edi\n movq $1f,8(%rdi)\n mov %rsp,16(%rdi)\n call ak_try\n"
 " xor %ebx,%ebx\n xor %ebp,%ebp\n xor %r12d,%r12d\n xor %r13d,%r13d\n xor %r14d,%r14d\n xor %r15d,%r15d\n push %rax\n push %rax\n call ak_index\n"
 "1: xor %eax,%eax\n cmp $1,%rbx\n jne 2f\n cmp $2,%rbp\n jne 2f\n cmp $3,%r12\n jne 2f\n cmp $4,%r13\n jne 2f\n cmp $5,%r14\n jne 2f\n cmp $6,%r15\n jne 2f\n inc %eax\n"
 "2: add $8,%rsp\n pop %r15\n pop %r14\n pop %r13\n pop %r12\n pop %rbp\n pop %rbx\n ret\n");
int registers_kept(void);
static uint64_t bad_number(uint64_t x){(void)x;return ak_intop(1,0,3);}
static uint64_t nested_number(uint64_t x){return ak_flux(bad_number,x,bits(1),4,1);}
static uint64_t bad_callback(void){return ak_intop(1,0,3);} // the arguments are on the stack
static uint64_t bad_order(void){return ak_string(0,0,1)?(ak_throw((uintptr_t)"order"),0):0;}
static uint64_t bad_underflow(uint64_t x){
 (void)x;
 volatile double tiny=1e-300;tiny=tiny*tiny; // seen by the sample, and cleared by the method inside it
 return ak_solver(bad_number,bits(1),bits(1e-9),9,0,0);
}
static Catch inner;
static int lost_seen;
static uint64_t catches_inside(uint64_t x){
 jmp_buf outer;memcpy(outer,landing,sizeof outer);
 volatile uint64_t value=x;
 assert(CATCHES(inner,bad_underflow(value)));
 lost_seen=sample_scope && sample_scope->protected && ak_lost;
 feclearexcept(FE_UNDERFLOW);
 memcpy(landing,outer,sizeof outer);
 return ak_publish(bits(d(value)-2),0);
}

int main(void){
 double sec=d(ak_solver(solver_poly,bits(0),bits(2),100,2,bits(1e-12)));
 assert(fabs(sec-sqrt(2))<1e-12 && fabs(sec*sec-2)<1e-12 && !flux_depth);
 puts("PASS AKSOLVER secant");
 for(unsigned op=0;op<2;op++){
  double root=d(ak_solver(solver_poly,bits(1),bits(op?2:1e-12),100,op,bits(1e-12)));
  assert(fabs(root-sqrt(2))<1e-12 && fabs(root*root-2)<1e-12);
  assert(!flux_depth);
  puts(op?"PASS AKSOLVER bisection":"PASS AKSOLVER Newton");
 }
 assert(d(ak_flux(flux_square,bits(2),bits(0.125),0,0))==4);
 assert(d(ak_flux(flux_square,bits(0),bits(1),2,1))==1.0/3);
 assert(d(ak_flux(flux_square,bits(0),bits(1),1,2))==0.5);
 puts("PASS AKFLUX numerical kernels");
 uintptr_t roots[8]={0};ak_stack_top=(uintptr_t)(roots+8);gc_stress=1;
 roots[0]=ak_matnew(2,2);
 roots[0]=ak_mataddr(roots[0],1,1); /* only interior pointer survives */
 *(uint64_t*)roots[0]=bits(42);
 ak_gc_point((uintptr_t)roots);assert(gc_count==1&&mat_bytes>0&&d(*(uint64_t*)roots[0])==42);
 puts("PASS interior pointer retained");
 roots[1]=ak_string((uintptr_t)"a",(uintptr_t)"b",0);roots[2]=roots[1];
 roots[1]=ak_string((uintptr_t)"x",(uintptr_t)"y",0);
 ak_gc_point((uintptr_t)roots);assert(!strcmp((char*)roots[2],"ab"));
 puts("PASS string alias retained");
 roots[3]=ak_adv((uintptr_t)"2",0,32);
 roots[4]=ak_adv((uintptr_t)"1/3",0,48);
 roots[5]=ak_adv(bits(3),bits(4),0);
 ak_gc_point((uintptr_t)roots);
 for(int i=0;i<20000;i++){
  roots[6]=ak_adv(roots[3],8192,38);
  roots[7]=ak_adv(roots[4],roots[4],52);
  ak_gc_point((uintptr_t)roots);
  assert(mpz_sizeinbase(big(roots[6])->z,2)==8193);
  assert(mpq_cmp_ui(rat(roots[7])->q,1,9)==0);
  assert(gc_count==8);
 }
 puts("PASS GMP limbs reclaimed during repeated collection");
 memset(roots,0,sizeof roots);(void)ak_matnew(1,1);
 ak_gc_point((uintptr_t)roots);assert(!gc_count&&!gc_bytes&&!mat_bytes&&!str_bytes&&!adv_count);
 puts("PASS complete unreachable reclamation");
 (void)ak_adv((uintptr_t)"123",0,32);(void)ak_adv((uintptr_t)"2/7",0,48);
 gc_finish();assert(!gc_count&&!gc_cap&&!gc_bytes&&!adv_count&&gc_allocated==gc_freed);
 puts("PASS normal exit cleanup");
 // Keep both operands rooted while repeatedly allocating solution vectors.
 roots[0]=ak_matnew(2,2);roots[1]=ak_matnew(2,1);
 Mat *a=mat(roots[0]),*b=mat(roots[1]);
 ms(a,0,1,2);ms(a,1,0,1);ms(a,1,1,3);ms(b,0,0,4);ms(b,1,0,7);
 for(int i=0;i<1000;i++){
  roots[2]=ak_matop(roots[0],roots[1],15);
  ak_gc_point((uintptr_t)roots);
  Mat *x=mat(roots[2]);
  assert(mg(x,0,0)==1 && mg(x,1,0)==2 && gc_count==3);
 }
 gc_finish();assert(gc_allocated==gc_freed && !mat_bytes);
 puts("PASS Gauss pivot and GC");
 roots[0]=ak_matnew(2,2);roots[1]=ak_matnew(2,1);
 a=mat(roots[0]);b=mat(roots[1]);
 ms(a,0,1,2);ms(a,1,0,1);ms(a,1,1,3);ms(b,0,0,4);ms(b,1,0,7);
 for(int i=0;i<1000;i++){
  roots[2]=ak_matop(roots[0],roots[1],16);
  roots[3]=ak_matop(roots[0],0,17);
  assert(ak_matop(roots[0],0,18)==2);
  ak_gc_point((uintptr_t)roots);
  Mat *x=mat(roots[2]),*r=mat(roots[3]);
  assert(mg(x,0,0)==1 && mg(x,1,0)==2 && gc_count==4);
  assert(mg(r,0,0)==1 && mg(r,1,1)==1 && mg(r,0,1)==0 && mg(r,1,0)==0);
 }
 gc_finish();assert(gc_allocated==gc_freed && !mat_bytes);
 puts("PASS Jordan pivot RREF rank and GC");
 // LU: one factorization for a thousand solves with changing right-hand sides.
 memset(roots,0,sizeof roots);
 roots[0]=ak_matnew(2,2);roots[1]=ak_matnew(2,1);
 a=mat(roots[0]);b=mat(roots[1]);
 ms(a,0,1,2);ms(a,1,0,1);ms(a,1,1,3);
 roots[2]=ak_luop(roots[0],0,19);
 assert(lu_factorizations==1 && gc_objects[gc_count-1].kind==GC_LU);
 assert(gc_objects[gc_count-1].size==lu_size(2));
 assert(mat_bytes==gc_bytes && mat_bytes==lu_size(2)+2*sizeof(Mat)+6*sizeof(uint64_t));
 LuView view=lu_checked(mat(roots[2]));
 assert((uintptr_t)view.f%_Alignof(long double)==0 && *view.odd==1);
 roots[0]=0;
 for(int i=0;i<1000;i++){
  ms(b,0,0,4);ms(b,1,0,i+6);
  roots[3]=ak_luop(roots[2],roots[1],20);
  ak_gc_point((uintptr_t)roots);
  assert(gc_count==3 && mg(mat(roots[3]),0,0)==i && mg(mat(roots[3]),1,0)==2);
  assert(d(ak_luop(roots[2],0,21))==-2 && lu_factorizations==1);
 }
 roots[3]=roots[2];roots[2]=0;
 for(int i=0;i<1000;i++){
  roots[0]=ak_matop(2,0,6);
  roots[2]=ak_luop(roots[0],0,19);
  ak_gc_point((uintptr_t)roots);
  assert(d(ak_luop(roots[2],0,21))==1 && d(ak_luop(roots[3],0,21))==-2);
 }
 assert(lu_factorizations==1001);
 memset(roots,0,sizeof roots);ak_gc_pending=1;ak_gc_point((uintptr_t)roots);
 assert(!gc_count && !gc_bytes && !mat_bytes && gc_allocated==gc_freed);
 gc_finish();
 puts("PASS LU reuse identity alignment and GC");
 // A lower triangle distinguishes synchronous updates from in-place sweeps.
 roots[0]=ak_matnew(2,2);roots[1]=ak_matnew(2,1);roots[2]=ak_matnew(2,1);
 a=mat(roots[0]);b=mat(roots[1]);
 Mat *x0=mat(roots[2]);
 ms(a,0,0,1);ms(a,1,0,1);ms(a,1,1,1);
 ms(b,0,0,1);ms(b,1,0,2);
 long double scratch[6];
 Jacobi w={scratch,scratch+2,scratch+4,0};
 const char *error=jacobi_iterate(&w,a,b,x0,1e-12,1);
 assert(error && strstr(error,"MaxIter") && w.updates==1);
 assert(w.prev[0]==1 && w.prev[1]==2);
 for(int t=0;t<1000;t++){
  roots[3]=ak_jacobi(roots[0],roots[1],roots[2],bits(1e-12),2);
  assert(jacobi_updates==2 && mg(mat(roots[3]),1,0)==1);
  ak_gc_point((uintptr_t)roots);
  assert(gc_count==4 && gc_bytes==mat_bytes);
 }
 roots[4]=ak_jacobi(roots[0],roots[1],roots[3],bits(1e-12),1);
 assert(jacobi_updates==0 && roots[4]!=roots[3]);
 ms(mat(roots[3]),0,0,1+0x1p-42);
 roots[4]=ak_jacobi(roots[0],roots[1],roots[3],bits(1e-12),1);
 assert(jacobi_updates==0 && mg(mat(roots[4]),0,0)==1+0x1p-42);
 roots[0]=ak_matnew(3,3);roots[1]=ak_matnew(3,1);roots[2]=ak_matnew(3,1);
 const int example[3][4]={{10,-1,2,14},{-1,11,-1,18},{2,-1,10,30}};
 for(int i=0;i<3;i++){
  for(int j=0;j<3;j++)ms(mat(roots[0]),i,j,example[i][j]);
  ms(mat(roots[1]),i,0,example[i][3]);
 }
 roots[3]=ak_jacobi(roots[0],roots[1],roots[2],bits(1e-12),1000);
 assert(jacobi_updates==22);
 for(int i=0;i<3;i++)assert(fabs(mg(mat(roots[3]),i,0)-(i+1))<1e-12);
 memset(roots,0,sizeof roots);ak_gc_pending=1;ak_gc_point((uintptr_t)roots);
 assert(!gc_count && !mat_bytes && !gc_bytes && gc_allocated==gc_freed);
 gc_finish();
 puts("PASS Jacobi synchronous updates and GC");
 // BUG-AKSOLVER-001: distinguish the second and third complete sweeps.
 roots[0]=ak_matnew(3,3);roots[1]=ak_matnew(3,1);roots[2]=ak_matnew(3,1);
 for(int i=0;i<3;i++){
  ms(mat(roots[0]),i,i,1);
  if(i<2)ms(mat(roots[0]),i,i+1,1);
 }
 ms(mat(roots[1]),2,0,1);
 ms(mat(roots[2]),0,0,1e100);ms(mat(roots[2]),1,0,1e30);
 long double buffers[9];
 Jacobi probe={buffers,buffers+3,buffers+6,0};
 error=jacobi_iterate(&probe,mat(roots[0]),mat(roots[1]),mat(roots[2]),1e-12,2);
 assert(error && strstr(error,"MaxIter") && probe.updates==2);
 assert(probe.prev[0]==0 && probe.prev[1]==-1 && probe.prev[2]==1);
 roots[3]=ak_jacobi(roots[0],roots[1],roots[2],bits(1e-12),100);
 ak_gc_point((uintptr_t)roots);
 assert(jacobi_updates==3 && gc_count==4);
 assert(mg(mat(roots[3]),0,0)==1 && mg(mat(roots[3]),1,0)==-1 && mg(mat(roots[3]),2,0)==1);
 gc_finish();assert(!gc_bytes && !mat_bytes && gc_allocated==gc_freed);
 puts("PASS BUG001 Jacobi forced block and sweep count");
 // Gauss-Seidel: compare first sweeps and exercise the two-step history.
 memset(roots,0,sizeof roots);
 roots[0]=ak_matnew(2,2);roots[1]=ak_matnew(2,1);roots[2]=ak_matnew(2,1);
 a=mat(roots[0]);b=mat(roots[1]);x0=mat(roots[2]);
 ms(a,0,0,1);ms(a,1,0,1);ms(a,1,1,1);
 ms(b,0,0,1);ms(b,1,0,2);
 error=jacobi_iterate(&w,a,b,x0,1e-12,1);
 assert(error && w.updates==1 && w.prev[0]==1 && w.prev[1]==2);
 for(int t=0;t<1000;t++){
  roots[3]=ak_gaussseidel(roots[0],roots[1],roots[2],bits(1e-12),1);
  ak_gc_point((uintptr_t)roots);
  assert(gaussseidel_updates==1 && gc_count==4 && gc_bytes==mat_bytes);
  assert(mg(mat(roots[3]),0,0)==1 && mg(mat(roots[3]),1,0)==1);
 }
 roots[4]=ak_gaussseidel(roots[0],roots[1],roots[3],bits(1e-12),1);
 assert(!gaussseidel_updates && roots[4]!=roots[3]);
 ms(a,0,1,1);ms(a,1,0,-1);
 ms(b,0,0,0);ms(b,1,0,0);ms(x0,0,0,1);ms(x0,1,0,1);
 error=iterate_system(&w,a,b,x0,1e-12,2,SEQUENTIAL);
 assert(error && strstr(error,"oscilacao") && w.updates==2);
 assert(w.prev[0]==1 && w.prev[1]==1 && w.next[0]==-1 && w.next[1]==-1);
 gc_finish();assert(!gc_bytes && !mat_bytes && gc_allocated==gc_freed);
 puts("PASS GaussSeidel sweeps cycle and GC");
 // Compare all four partials at a non-root with the analytic Jacobian.
 ak_stack_top=(uintptr_t)(ns_roots+3);
 numerical_enter(1);
 NewtonSystem test={.n=2,.fn=ns_circle};
 long double point[]={3,2},fx[2],jac[4],scale[2],plus[2],minus[2];
 system_sample(&test,point,fx);
 system_jacobian(&test,point,fx,jac,scale,plus,minus);
 const long double want[]={6,4,1,-1};
 for(int k=0;k<4;k++)assert(fabsl(jac[k]-want[k])<1e-8L);
 assert(point[0]==3 && point[1]==2 && test.samples==5 && test.jacobians==1);
 flux_depth--;
 puts("PASS NewtonSystem analytic Jacobian");
 ns_roots[0]=ak_matnew(2,1);
 ms(mat(ns_roots[0]),0,0,3);ms(mat(ns_roots[0]),1,0,2);
 for(int i=0;i<1000;i++){
  ns_roots[1]=ak_newtonsystem(ns_circle,ns_roots[0],bits(1e-12),100);
  ak_gc_point((uintptr_t)ns_roots);
  assert(system_counts[0]==5 && system_counts[1]==26);
  assert(system_counts[2]==5 && system_counts[3]==5);
  assert(gc_count==2 && gc_bytes==mat_bytes && !flux_depth);
  assert(mg(mat(ns_roots[1]),0,0)==4 && mg(mat(ns_roots[1]),1,0)==3);
 }
 ns_roots[2]=ak_newtonsystem(ns_circle,ns_roots[1],bits(1e-12),1);
 assert(ns_roots[1]!=ns_roots[2] && !system_counts[0] && system_counts[1]==1);
 assert(!system_counts[2] && !system_counts[3]);
 gc_finish();
 assert(!gc_bytes && !mat_bytes && gc_allocated==gc_freed);
 puts("PASS NewtonSystem evaluation counts and stress");
 // BUG-AKSOLVER-002: verify both directions of isolation with real flags.
 assert(feclearexcept(FE_ALL_EXCEPT)==0);
 assert(feraiseexcept(FE_UNDERFLOW|FE_DIVBYZERO)==0);
 int initial_flags=fetestexcept(FE_ALL_EXCEPT);
 assert(d(ak_solver(flag_zero,bits(1),bits(1e-12),1,0,0))==1);
 assert(fetestexcept(FE_ALL_EXCEPT)==initial_flags);
 puts("PASS UF214 caller flags preserved");
 assert(feclearexcept(FE_ALL_EXCEPT)==0);
 assert(d(ak_flux(flag_noise,bits(0),bits(1),2,1))==1);
 assert(!fetestexcept(FE_UNDERFLOW));
 assert(d(ak_solver(flag_zero,bits(2),bits(1e-12),1,0,0))==2);
 assert(!flux_depth && flux_budget==1000000);
 puts("PASS UF214 independent samples isolated");
 // Active weights, caller flags, repeated evaluation and map lifetime.
 memset(roots,0,sizeof roots);
 ak_stack_top=(uintptr_t)(roots+8);
 roots[0]=ak_matnew(3,1);roots[1]=ak_matnew(3,1);
 Mat *ix=mat(roots[0]),*iy=mat(roots[1]);
 for(int i=0;i<3;i++){ms(ix,i,0,i);ms(iy,i,0,i-1);}
 mark_cell(iy,2,1);
 assert(feraiseexcept(FE_UNDERFLOW|FE_DIVBYZERO)==0);
 int flags=fetestexcept(FE_ALL_EXCEPT);
 size_t allocated=gc_allocated,bytes=gc_bytes;
 for(int i=0;i<1000;i++){
  ak_gc_point((uintptr_t)roots);
  TaggedResult v=ak_interplin_tagged(roots[0],roots[1],bits(.5));
  assert(!v.marked && d(v.value)==-.5);
  assert(ak_interplin_tagged(roots[0],roots[1],bits(1.5)).marked);
  assert(fetestexcept(FE_ALL_EXCEPT)==flags);
 }
 assert(gc_allocated==allocated && gc_bytes==bytes);
 assert(feclearexcept(FE_ALL_EXCEPT)==0);
 gc_finish();assert(!maps && !gc_bytes && !mat_bytes && gc_allocated==gc_freed);
 puts("PASS IL242 interpolation flags and GC");
 // Exact midpoint comparison must preserve both the mark and prior flags.
 Mat *axis=mat_new(2,1),*values=mat_new(2,1);
 ms(axis,0,0,0);ms(axis,1,0,1.3);
 ms(values,0,0,1.9);ms(values,1,0,nextafter(1.9,INFINITY));
 mark_cell(values,1,1);
 assert(feraiseexcept(FE_UNDERFLOW|FE_DIVBYZERO)==0);
 flags=fetestexcept(FE_ALL_EXCEPT);
 TaggedResult mid=ak_interplin_tagged(mh(axis),mh(values),bits(.64999999999933389));
 assert(mid.marked && mid.value==bits(1.9));
 assert(fetestexcept(FE_ALL_EXCEPT)==flags);
 assert(feclearexcept(FE_ALL_EXCEPT)==0);
 gc_finish();assert(!maps && !gc_bytes && !mat_bytes && gc_allocated==gc_freed);
 puts("PASS IL245 marked midpoint and caller flags");
 // Lagrange recovery, ties, subnormals, metadata and GC.
 memset(roots,0,sizeof roots);
 roots[0]=ak_matnew(3,1);roots[1]=ak_matnew(3,1);
 Mat *lx=mat(roots[0]),*ly=mat(roots[1]);
 for(int i=0;i<3;i++){ms(lx,i,0,2*i);ms(ly,i,0,1+i*DBL_EPSILON);}
 assert(feraiseexcept(FE_UNDERFLOW|FE_DIVBYZERO)==0);
 flags=fetestexcept(FE_ALL_EXCEPT);
 for(int i=0;i<128;i++){
  ak_gc_point((uintptr_t)roots);
  assert(ak_lagrange(roots[0],roots[1],bits(1))==bits(1));
  assert(ak_lagrange(roots[0],roots[1],bits(3))==bits(1+2*DBL_EPSILON));
  assert(fetestexcept(FE_ALL_EXCEPT)==flags);
 }
 assert(feclearexcept(FE_ALL_EXCEPT)==0);
 assert(gc_count==2);
 puts("PASS LG262 exact ties flags and GC");
 for(int i=0;i<3;i++)ms(ly,i,0,i*DBL_TRUE_MIN);
 TaggedResult tiny_lag=ak_lagrange_tagged(roots[0],roots[1],bits(.25));
 assert(tiny_lag.marked && tiny_lag.value==bits(0));
 mark_cell(ly,2,1);
 assert(!ak_lagrange_tagged(roots[0],roots[1],bits(0)).marked);
 assert(ak_lagrange_tagged(roots[0],roots[1],bits(.5)).marked);
 gc_finish();assert(!maps && !gc_bytes && !mat_bytes && gc_allocated==gc_freed);
 puts("PASS LG262 subnormal and remote marks");
 Mat *large_axis=mat_new(256,1);
 for(int i=0;i<256;i++)ms(large_axis,i,0,ldexp(1.,-1022+8*i));
 TaggedResult limited={0};
 assert(lag_exact(large_axis,large_axis,1.1,&limited)==2);
 gc_finish();assert(!gc_bytes && gc_allocated==gc_freed);
 puts("PASS LG262 precision limit cleanup");
 // Byte uses the scalar ABI and must not add GC allocations.
 size_t before_byte=gc_allocated;
 for(uint64_t octet=0;octet<=255;octet++)assert(ak_byte(octet)==octet);
 assert(before_byte==gc_allocated && !gc_bytes);
 puts("PASS BYTE284 scalar domain and GC");
 // Check every Unicode scalar in the codec, independently of libc locale.
 size_t valid_count=0;
 for(uint32_t u=0;u<=0x10ffff;u++){
  if(u>=0xd800 && u<=0xdfff) continue;
  unsigned char encoded[4];
  size_t count=char_encode(encoded,ak_char(u));
  assert(count==(u<128?1:u<2048?2:u<65536?3:4));
  uint32_t scalar;
  assert(char_decode(encoded,count,&scalar)==(int)count && scalar==u);
  valid_count++;
 }
 assert(valid_count==1112064 && before_byte==gc_allocated);
 assert(strcmp(str(ak_char_str(0x1f600)),"\xf0\x9f\x98\x80")==0);
 gc_finish();
 assert(!gc_bytes && gc_allocated==gc_freed);
 puts("PASS CHAR294 Unicode scalars round trip and Str cleanup");
 // Longest texts, exact limits and a long mantissa beyond any local buffer.
 assert(strcmp(str(ak_num_str((uint64_t)INT64_MIN,0)),"-9223372036854775808")==0);
 assert(ak_str_num(ak_num_str((uint64_t)INT64_MIN,0),0)==(uint64_t)INT64_MIN);
 assert(strcmp(str(ak_num_str(bits(-DBL_MIN),2)),"-2.2250738585072014e-308")==0);
 assert(ak_str_num(ak_num_str(bits(-DBL_MAX),2),2)==bits(-DBL_MAX));
 assert(ak_str_num(ak_num_str(bits(FLT_MAX),1),1)==bits(FLT_MAX));
 char *mantissa=str_alloc(5002);
 memset(mantissa,'0',5001);mantissa[1]='.';mantissa[0]='1';mantissa[5001]=0;
 assert(ak_str_num((uintptr_t)mantissa,2)==bits(1));
 const char names[]="A\0LONGO\0Z";
 assert(!strcmp(str(ak_enum_str(0,names)),"A") && !strcmp(str(ak_enum_str(1,names)),"LONGO") && !strcmp(str(ak_enum_str(2,names)),"Z"));
 gc_finish();
 assert(!gc_bytes && gc_allocated==gc_freed);
 puts("PASS CONV346 number text and ENUM names");
 // LIVE STRUCT with four words: Live, Str, Matrix and an Int. The descriptor
 // is unaligned, as in a generated image.
 {
 static unsigned char raw[41];
 const uint64_t layout[]={4,3,0,1,2};
 memcpy(raw+1,layout,sizeof layout);
 Live *a,*b;
#define NEW_LIVE() ((Live*)(uintptr_t)ak_live_new(raw+1))
#define COLLECT_FROM(low) (ak_gc_pending=1,ak_gc_point(low))
#define COLLECT() (ak_gc_pending=1,ak_gc_point((uintptr_t)live_roots))
 uintptr_t live_roots[2]={0};
 ak_stack_top=(uintptr_t)(live_roots+2);
 a=NEW_LIVE();b=NEW_LIVE();
 for(int i=0;i<4;i++)assert(!a->v[i]);
 a->v[0]=(uintptr_t)b;b->v[0]=(uintptr_t)a;
 b->v[1]=(uintptr_t)str_alloc(9);b->v[2]=mh(mat_new(2,2));
 b->v[3]=ak_live_new(raw+1); // an Int is not a reference
 live_roots[0]=(uintptr_t)&a->v[3];
 COLLECT();assert(gc_count==4 && b->v[0]==(uintptr_t)a);
 COLLECT();assert(gc_count==4);
 live_roots[0]=(uintptr_t)a+sizeof(Live)+35; // last mark byte
 COLLECT();assert(gc_count==4);
 live_roots[0]=(uintptr_t)a+sizeof(Live)+36; // one past the end
 COLLECT();assert(!gc_count && !gc_bytes && !str_bytes && !mat_bytes && !live_bytes);
 puts("PASS LIVE365 cycle interior roots and fields");
 gc_stress=0; // the real threshold, which grows with the survivors
 for(int i=0;i<200000;i++){
  a=NEW_LIVE();a->v[0]=live_roots[0]*(i>0);live_roots[0]=(uintptr_t)a;
  if(!i)COLLECT();else ak_gc_point((uintptr_t)live_roots);
 }
 COLLECT();assert(gc_count==200000 && gc_survivors==200000);
 live_roots[0]=0;
 COLLECT();assert(!gc_count && !live_bytes && !gc_survivors);
 gc_finish();assert(!gc_bytes && gc_allocated==gc_freed);
 puts("PASS LIVE365 long list without recursion");
 // Objects of a CLASS. The marks end at a multiple of 8, and the last byte of
 // the object is still an interior address.
 for(uint64_t words=1;words<=17;words++){
  uint64_t shape[3]={words,1,words-1};
  size_t size=8+8*words+(words+7)/8*8;
  Live*x=(Live*)(uintptr_t)ak_object_new((const unsigned char*)shape);
  assert(live_bytes==size && gc_bytes==size && size%8==0);
  for(uint64_t i=0;i<size-8;i++)assert(!((unsigned char*)x->v)[i]);
  memset((unsigned char*)(x->v+words),1,size-8-8*words); // marks are not references
  Live*y=(Live*)(uintptr_t)ak_object_new((const unsigned char*)shape);
  x->v[words-1]=(uintptr_t)y;y->v[words-1]=(uintptr_t)x;
  live_roots[0]=(uintptr_t)x+size-1;
  COLLECT();assert(gc_count==2);
  live_roots[0]=(uintptr_t)x+size;
  COLLECT();assert(!gc_count && !live_bytes);
 }
 gc_finish();assert(!gc_bytes && gc_allocated==gc_freed);
 // The sole root is the last STATIC slot. Trace the last array cell,
 // including a cycle and both layouts of numerical underflow marks.
 for(unsigned flags=2;flags<=3;flags++){
  uint64_t shape[]={1,1,0},arr[4];
  live_roots[0]=live_roots[1]=0;
  ak_array_new(3,5,(uintptr_t)live_roots,arr,flags);
  Live*x=(Live*)(uintptr_t)ak_object_new((unsigned char*)shape);
  Live*y=(Live*)(uintptr_t)ak_object_new((unsigned char*)shape);
  x->v[0]=(uintptr_t)y;y->v[0]=(uintptr_t)x;
  ((uint64_t*)arr[0])[14]=(uintptr_t)x;
  if(arr[3])memset((void*)arr[3],1,15);
  ak_static_count=8192;ak_class_statics[8191]=arr[0];
  COLLECT();assert(gc_count==3 && y->v[0]==(uintptr_t)x);
  ((uint64_t*)arr[0])[14]=0;
  COLLECT();assert(gc_count==1 && !live_bytes);
  ak_class_statics[8191]=0;ak_static_count=0;
  COLLECT();assert(!gc_count && !array_bytes && !gc_bytes);
 }
 gc_finish();assert(gc_allocated==gc_freed);
 puts("PASS CLASS463 object size marks and cycles");
 // Numeric arrays: shapes, marks and the collection before an allocation that
 // only fits after the previous array is released.
 {
 static uint64_t frame[8];
 uintptr_t low=(uintptr_t)frame;
 ak_stack_top=(uintptr_t)(frame+8);
 ak_array_new(3,5,low,frame,1);
 unsigned char*marks=(unsigned char*)(uintptr_t)frame[3];
 assert(frame[1]==3 && frame[2]==5 && ak_array_len(frame)==15 && array_bytes==135);
 for(uint64_t i=0;i<3;i++)for(uint64_t j=0;j<5;j++){
  uint64_t*x=(uint64_t*)(uintptr_t)ak_array_at(i,j,frame);
  assert(!*x && !marks[i*5+j] && x==(uint64_t*)(uintptr_t)frame[0]+i*5+j);
  *x=i*5+j;marks[i*5+j]=1;
 }
 ak_array_new(1,1,low,frame+4,0);
 assert(!frame[7] && array_bytes==143);
 COLLECT_FROM(low);assert(gc_count==2);
 frame[0]=frame[3]=0;
 COLLECT_FROM(low);assert(gc_count==1 && array_bytes==8);
 for(int i=0;i<3;i++){
  frame[4]=0;
  ak_array_new(ARRAY_LIMIT/8,1,low,frame+4,0);
  *(uint64_t*)(uintptr_t)ak_array_init(ARRAY_LIMIT/8-1,0,frame+4)=1;
  assert(gc_count==1 && array_bytes==ARRAY_LIMIT);
 }
 gc_finish();assert(!gc_bytes && !array_bytes && gc_allocated==gc_freed);
 puts("PASS ARR377 shapes marks and release before allocation");
 }
 // A List: growth, the items seen by the collector and the bytes of each list.
 {
 static uint64_t frame[4];
 const uintptr_t low=(uintptr_t)frame;
 ak_stack_top=(uintptr_t)(frame+4);
 uint64_t l=frame[0]=ak_list_new(LIST_STR,low);
 for(int i=0;i<1000;i++){char text[8];snprintf(text,sizeof text,"%d",999-i);ak_list_add(l,str_copy(text,strlen(text)),low);}
 COLLECT_FROM(low);assert(gc_count==1001 && ak_list_len(l)==1000);
 ak_list_sort(l,0,0);
 const List*x=(const List*)(uintptr_t)l;
 for(size_t i=1;i<1000;i++)assert(strcmp((char*)(uintptr_t)x->items[i-1],(char*)(uintptr_t)x->items[i])<0);
 const uint64_t c=frame[1]=ak_list_copy(l,low);
 assert(array_bytes==2*sizeof(List)+8*(x->cap+1000));
 ak_list_insert(c,0,ak_list_remove(l,999),low);
 ak_list_insert(c,1001,ak_list_remove(l,0),low);
 assert(ak_list_len(c)==1002 && ak_list_find(c,((List*)(uintptr_t)c)->items[1001])==1);
 ak_list_clear(l);ak_list_clear(l);
 COLLECT_FROM(low);assert(gc_count==1002 && array_bytes==2*sizeof(List)+8*((List*)(uintptr_t)c)->cap);
 frame[1]=0;
 COLLECT_FROM(low);assert(gc_count==1 && array_bytes==sizeof(List));
 // Numbers are not references, even when they look like one.
 l=frame[0]=ak_list_new(0,low);
 ak_list_add(l,str_copy("number",6),low);
 COLLECT_FROM(low);assert(gc_count==1);
 for(uint64_t i=0;i<9;i++)ak_list_add(l,-i*7%5,low);
 ak_list_remove(l,0);
 ak_list_sort(l,0,0);
 for(size_t i=1;i<9;i++)assert((int64_t)((List*)(uintptr_t)l)->items[i-1]<=(int64_t)((List*)(uintptr_t)l)->items[i]);
 frame[0]=0;
 // Growing near the limit first releases what nobody uses.
 for(int i=0;i<3;i++){
  l=frame[0]=ak_list_new(0,low);
  while(ak_list_len(l)<ARRAY_LIMIT/8/3*2)ak_list_add(l,1,low);
 }
 frame[0]=0;
 gc_finish();assert(!gc_bytes && !array_bytes && gc_allocated==gc_freed);
 puts("PASS GEN542 list items order and bytes");
 }
 // A Map: the hash, the entries seen by the collector and the bytes of each map.
 {
 // The same function in CPython with PYTHONHASHSEED=0: hash(b"a") and so on.
 static const struct { const char*text; uint64_t hash; } known[]={{"a",0x407448d2b89b1813},{"abcdefg",0x6db12aae9070f506},{"abcdefgh",0x3f7b849c0b8e35ea},{"abcdefghi",0xf89b34a3d11eb6e5},{"ação 😀 e mais texto",0xc9af77a5f1fc0f05}};
 for(size_t i=0;i<5;i++)assert(sip_hash((const uint64_t[2]){0},known[i].text,strlen(known[i].text))==known[i].hash);
 static uint64_t frame[8];
 const uintptr_t low=(uintptr_t)frame;
 ak_stack_top=(uintptr_t)(frame+8);
 // Key and value are references only here.
 const uint64_t m=frame[0]=ak_map_new(LIST_STR,LIST_STR,low);
 for(int i=0;i<1000;i++){
  char text[8];snprintf(text,sizeof text,"k%d",i);frame[1]=str_copy(text,strlen(text));
  text[0]='v';ak_map_put(m,frame[1],str_copy(text,strlen(text)),low);
 }
 frame[1]=0;
 COLLECT_FROM(low);assert(gc_count==2001 && ak_map_len(m)==1000);
 const Map*x=(const Map*)(uintptr_t)m;
 assert(array_bytes==sizeof(Map)+MAP_BYTES*1024 && x->cap==1024);
 // What was removed is released, and the copy has no place for it.
 for(int i=0;i<990;i++){char text[8];snprintf(text,sizeof text,"k%d",i);assert(!strcmp(str(ak_map_remove(m,(uintptr_t)text))+1,text+1));}
 COLLECT_FROM(low);assert(gc_count==21);
 const uint64_t c=frame[1]=ak_map_copy(m,low);
 assert(((const Map*)(uintptr_t)c)->cap==16 && ak_map_len(c)==10 && ak_map_has(c,(uintptr_t)"k990") && !ak_map_has(c,(uintptr_t)"k989"));
 const uint64_t keys=frame[2]=ak_map_keys(m,low);
 assert(ak_list_len(keys)==10 && !strcmp(str(((List*)(uintptr_t)keys)->items[9]),"k999"));
 frame[3]=m;frame[4]=frame[5]=0;
 for(int i=990;i<1000;i++){char text[8];snprintf(text,sizeof text,"k%d",i);assert(ak_map_each(frame+3) && !strcmp(str(frame[6]),text));}
 assert(!ak_map_each(frame+3) && !ak_map_each(frame+3));
 frame[3]=frame[4]=frame[5]=frame[6]=0;
 ak_map_clear(m);ak_map_clear(m);
 COLLECT_FROM(low);assert(gc_count==23 && array_bytes==2*sizeof(Map)+MAP_BYTES*16+sizeof(List)+8*((List*)(uintptr_t)keys)->cap);
 frame[1]=0;
 COLLECT_FROM(low);assert(gc_count==12); // the keys, still in the List
 frame[2]=0;
 COLLECT_FROM(low);assert(gc_count==1 && array_bytes==sizeof(Map));
 // Only the key, only the value, and none.
 for(int i=0;i<4;i++){
  const uint64_t n=frame[0]=ak_map_new(i&1?LIST_STR:0,i&2?LIST_STR:0,low);
  frame[1]=str_copy("key",3);ak_map_put(n,frame[1],str_copy("value",5),low);frame[1]=0;
  COLLECT_FROM(low);assert(gc_count==1u+(i&1)+(i>>1));
 }
 // Removing as much as it inserts keeps the size. The order is that of insertion.
 const uint64_t q=frame[0]=ak_map_new(0,0,low);
 for(uint64_t i=0;i<100000;i++){ak_map_put(q,i,i*3,low);if(i>=20)assert(ak_map_remove(q,i-20)==(i-20)*3);}
 assert(ak_map_len(q)==20 && ((Map*)(uintptr_t)q)->cap==32);
 // Growing near the limit first releases what nobody uses.
 const uint64_t limit=ak_memory_limit;
 ak_memory_limit=1<<20;
 for(int i=0;i<9;i++){
  const uint64_t n=frame[0]=ak_map_new(0,0,low);
  for(uint64_t k=0;((Map*)(uintptr_t)n)->cap<=ARRAY_LIMIT/MAP_BYTES/4;k++)ak_map_put(n,k,1,low);
 }
 frame[0]=0;
 for(size_t i=0;i<=ARRAY_LIMIT/sizeof(Map);i++)ak_map_new(0,0,low);
 ak_memory_limit=limit;
 gc_finish();assert(!gc_bytes && !array_bytes && gc_allocated==gc_freed);
 puts("PASS GEN558 map hash entries order and bytes");
 }
 // An error that TRY catches gives back what the interrupted functions had.
 {
 static uint64_t frame[2];
 const uintptr_t low=(uintptr_t)frame;
 ak_stack_top=(uintptr_t)(frame+2);
 Catch c,outer;
 uint64_t error[3];
 ak_line=77;
 assert(!CATCHES(c,ak_intop(4,2,3)) && !ak_catcher);
 assert(CATCHES(c,ak_intop(4,0,3)) && !ak_catcher);
 ak_caught(error);
 assert(!strcmp(str(error[0]),"divisao Int por zero") && error[1]==77 && !strcmp(str(error[2]),"R009"));
 assert(CATCHES(c,ak_live_null("$VR_X")));
 ak_caught(error);frame[0]=error[0];
 COLLECT_FROM(low);
 assert(!strcmp(str(frame[0]),"acesso a campo de LIVE STRUCT NULL: $VR_X") && str(error[2])[0]=='R');
 frame[0]=0;
 assert(CATCHES(c,ak_throw((uintptr_t)"texto")));
 ak_caught(error);assert(!strcmp(str(error[0]),"texto") && !*str(error[2]));
 assert(registers_kept() && !ak_catcher);
 // Input that is not a whole character.
 {
 char*const inputs[]={"\xff","\xe2\x82",""},*const messages[]={"UTF-8 invalido em Scn Char","UTF-8 truncado em Scn Char","EOF em Scn Char"};
 FILE*const terminal=stdin;
 for(int i=0;i<3;i++){
  char empty[1];
  stdin=*inputs[i]?fmemopen(inputs[i],strlen(inputs[i]),"r"):fmemopen(empty,1,"w+");
  assert(stdin && CATCHES(c,ak_char_input()));
  ak_caught(error);assert(!strcmp(str(error[0]),messages[i]) && str(error[2])[0]=='R');
  fclose(stdin);
 }
 stdin=terminal;
 }
 // The one outside stays.
 assert(!CATCHES(outer,({assert(CATCHES(c,ak_index()));assert(ak_catcher==&outer);})));
 // Numerical methods, one inside the other.
 const size_t matrices=mat_bytes;
 assert(CATCHES(c,ak_solver(bad_number,bits(1),bits(1e-9),9,0,0)) && !flux_depth && !sample_scope);
 assert(CATCHES(c,ak_solver(nested_number,bits(3),bits(1e-9),9,0,0)) && !flux_depth && !flux_mark[1]);
 frame[0]=mh(mat_new(1,1));ms(mat(frame[0]),0,0,1);
 assert(CATCHES(c,ak_newtonsystem(bad_number,frame[0],bits(1e-9),9)) && !flux_depth && !system_frames[0] && !system_inputs[0]);
 COLLECT_FROM(low);assert(mat_bytes==matrices+sizeof(Mat)+8);
 // The underflow of a sample is still known after an inner method failed.
 assert(d(ak_solver(catches_inside,bits(3),bits(1e-9),50,0,0))==2 && lost_seen);
 // Libraries: borrowed memory, and the list that was being sorted.
 // The first argument has the highest address, as in the native stack.
 uint64_t a[4]={50,bits(1e-9),frame[0],(uintptr_t)bad_callback};
 assert(CATCHES(c,opt_min(a+3)) && !borrowed);
 assert(CATCHES(c,opt_descent(a+3)) && !borrowed);
 uint64_t o[6]={50,bits(1e-6),bits(1),frame[0],0,(uintptr_t)bad_callback};
 assert(CATCHES(c,ode_adaptive(o+5)) && !borrowed);
 frame[1]=ak_list_new(0,low);
 for(int i=0;i<9;i++)ak_list_add(frame[1],9-i,low);
 double*kept=borrow(8); // of a library that called the function with the TRY
 lib_tracked=lib_mark=1; // of that library too
 assert(CATCHES(c,ak_list_sort(frame[1],(uintptr_t)bad_order,0)) && borrowed->data==kept);
 assert(lib_tracked==1 && lib_mark==1);
 lib_tracked=lib_mark=0;
 assert(ak_list_len(frame[1])==9 && ((List*)(uintptr_t)frame[1])->items[0]==9);
 double*second=borrow(8);
 give_back(kept);give_back(second);assert(!borrowed); // in any order
 frame[0]=frame[1]=0;
 gc_finish();assert(!gc_bytes && !array_bytes && gc_allocated==gc_freed);
 puts("PASS GEN551 errors caught by TRY");
 }
 // When a collection is asked for. The groups are only counted here.
 {
 const size_t limit=ak_memory_limit;
 #define ASKS(...) (gc_debt=gc_new=ak_gc_pending=gc_kept=str_bytes=mat_bytes=live_bytes=array_bytes=object_bytes=adv_count=gc_survivors=0,(__VA_ARGS__),gc_pace(),ak_gc_pending)
 const size_t big=1024*MIB;
 ak_memory_limit=big;
 // At least 1 MiB, and half of what survived.
 assert(!ASKS(gc_debt=MIB-1) && ASKS(gc_debt=MIB));
 assert(!ASKS(gc_kept=200*MIB,gc_debt=100*MIB-1) && ASKS(gc_kept=200*MIB,gc_debt=100*MIB));
 // Every group below its limit, and 1.8 GiB in all: the fullest one decides.
 assert(!ASKS(gc_kept=1800*MIB,str_bytes=mat_bytes=live_bytes=600*MIB,gc_debt=106*MIB-1));
 assert(ASKS(gc_kept=1800*MIB,str_bytes=mat_bytes=live_bytes=600*MIB,gc_debt=106*MIB));
 assert(ASKS(gc_kept=big,str_bytes=big-40*MIB,gc_debt=10*MIB) && !ASKS(gc_kept=big,str_bytes=big-40*MIB,gc_debt=10*MIB-1));
 assert(ASKS(gc_kept=big,mat_bytes=big-40*MIB,gc_debt=10*MIB) && !ASKS(gc_kept=big,mat_bytes=big-40*MIB,gc_debt=10*MIB-1));
 assert(ASKS(gc_kept=big,live_bytes=big-40*MIB,gc_debt=10*MIB) && !ASKS(gc_kept=big,live_bytes=big-40*MIB,gc_debt=10*MIB-1));
 // Arrays have a collection of their own.
 assert(!ASKS(gc_kept=big,array_bytes=big,gc_debt=200*MIB));
 // The objects of the libraries have four times the limit.
 assert(ASKS(gc_kept=4*big,object_bytes=4*big-40*MIB,gc_debt=10*MIB) && !ASKS(gc_kept=4*big,object_bytes=4*big-40*MIB,gc_debt=10*MIB-1));
 // As many allocations as survivors, but fewer near the limit of numbers.
 assert(!ASKS(gc_new=255) && ASKS(gc_new=256));
 assert(!ASKS(gc_survivors=100000,gc_new=99999) && ASKS(gc_survivors=100000,gc_new=100000));
 assert(ASKS(gc_survivors=100000,adv_count=ADV_MAX-1000,gc_new=500) && !ASKS(gc_survivors=100000,adv_count=ADV_MAX-1000,gc_new=499));
 // One text has up to 1 GiB, and all of them the limit of the group.
 ak_memory_limit=4*big;
 assert(STR_LIMIT==big && MAT_LIMIT==4*big && LIVE_LIMIT==4*big && ARRAY_LIMIT==4*big && OBJECT_LIMIT==16*big);
 (void)ASKS(str_bytes=big-5);
 str_alloc(10);
 (void)ASKS(0);
 gc_survivors=0;ak_gc_pending=0;str_bytes=10;ak_memory_limit=limit;
 // What survives a collection is what the next one waits for.
 static uint64_t frame[1];
 const uintptr_t low=(uintptr_t)frame;
 ak_stack_top=(uintptr_t)(frame+1);
 COLLECT_FROM(low);assert(!gc_count && !gc_kept);
 frame[0]=(uintptr_t)str_alloc(5000);
 COLLECT_FROM(low);assert(gc_count==1 && gc_kept==5000);
 object_bytes+=7000; // The bytes of the libraries count too.
 COLLECT_FROM(low);assert(gc_count==1 && gc_kept==12000);
 object_bytes-=7000;
 #undef ASKS
 gc_finish();assert(!gc_bytes && gc_allocated==gc_freed);
 puts("PASS GEN537 when a collection is asked for");
 }
 }
}
