// Link-time injection, restricted to the scoped operation under test.
#include <assert.h>
#include <fenv.h>
#include <stdint.h>
#include <string.h>
typedef struct { uint64_t value,marked; } TaggedResult;
extern TaggedResult ak_math_tagged(uint64_t,uint64_t,uint64_t);
extern TaggedResult ak_binary_tagged(uint64_t,uint64_t,uint64_t,uint64_t);
extern TaggedResult ak_convert_tagged(uint64_t,uint64_t,uint64_t);
extern int __real_fegetexceptflag(fexcept_t*,int);
extern int __real_feclearexcept(int);
extern int __real_fesetexceptflag(const fexcept_t*,int);
typedef uint64_t (*Callback)(uint64_t);
extern uint64_t ak_solver(Callback,uint64_t,uint64_t,int64_t,unsigned,uint64_t);
extern uint64_t ak_flux(Callback,uint64_t,uint64_t,int64_t,unsigned);
extern uint64_t ak_publish(uint64_t,uint64_t);
static const char *fault;
static uint64_t constant(uint64_t x){return 0;}
static uint64_t nested(uint64_t x){
 assert(!feraiseexcept(FE_UNDERFLOW));
 return ak_flux(constant,0,x,4,1);
}
int __wrap_fegetexceptflag(fexcept_t *p,int mask){
 if(mask==FE_UNDERFLOW && !strcmp(fault,"save"))return 1;
 return __real_fegetexceptflag(p,mask);
}
int __wrap_feclearexcept(int mask){
 if(mask==FE_UNDERFLOW && (!strcmp(fault,"clear") || !strcmp(fault,"nested")))return 1;
 return __real_feclearexcept(mask);
}
int __wrap_fesetexceptflag(const fexcept_t *p,int mask){
 if(mask==FE_UNDERFLOW && !strcmp(fault,"restore"))return 1;
 return __real_fesetexceptflag(p,mask);
}
static uint64_t raw(double x){uint64_t u;memcpy(&u,&x,8);return u;}
int __wrap_main(int argc,char **argv){
 assert(argc==2);
 fault=argv[1];
 assert(feclearexcept(FE_ALL_EXCEPT)==0);
 if(!strcmp(fault,"nested")){
  ak_solver(nested,raw(1.),raw(1.),1,0,0);
  return 1;
 }
 if(!strcmp(fault,"unscoped")){
  ak_publish(0,1);
  return 1;
 }
 int flags=FE_DIVBYZERO|FE_UNDERFLOW;
 assert(feraiseexcept(flags)==0);
 TaggedResult clean=ak_math_tagged(raw(0.),0,6);
 assert(!strcmp(fault,"isolation") && clean.value==raw(1.) && !clean.marked);
 assert(fetestexcept(flags)==flags);
 TaggedResult tiny=ak_binary_tagged(raw(1e-200),raw(1e-200),2,2);
 assert(tiny.value==raw(0.) && tiny.marked);
 assert(fetestexcept(flags)==flags);
 TaggedResult cast=ak_convert_tagged(raw(1e-60),2,1);
 assert(cast.value==raw(0.) && cast.marked);
 assert(fetestexcept(flags)==flags);
 return 0;
}
