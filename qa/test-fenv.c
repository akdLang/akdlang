// Link-time fault injection for C99 fenv error paths. Only the test binary
// wraps these symbols. Reuse the real runtime object (including gcov counters).
#include <fenv.h>
#include <stdint.h>
#include <stdlib.h>
#include <string.h>
#include <assert.h>

extern uint64_t ak_solver(uint64_t (*)(uint64_t),uint64_t,uint64_t,int64_t,unsigned,uint64_t);
extern int __real_fegetexceptflag(fexcept_t*,int);
extern int __real_fesetexceptflag(const fexcept_t*,int);
extern int __real_feclearexcept(int);
static const char *scenario;

int __wrap_fegetexceptflag(fexcept_t *p,int mask){
 if(mask==FE_ALL_EXCEPT && !strcmp(scenario,"save"))return 1;
 if(mask==FE_UNDERFLOW && !strcmp(scenario,"sample_save"))return 1;
 return __real_fegetexceptflag(p,mask);
}
int __wrap_fesetexceptflag(const fexcept_t *p,int mask){
 if(mask==FE_ALL_EXCEPT && !strcmp(scenario,"restore"))return 1;
 if(mask==FE_UNDERFLOW && !strcmp(scenario,"sample_restore"))return 1;
 return __real_fesetexceptflag(p,mask);
}
int __wrap_feclearexcept(int mask){
 if(mask==FE_UNDERFLOW && !strcmp(scenario,"sample_clear"))return 1;
 return __real_feclearexcept(mask);
}
static uint64_t exact_zero(uint64_t arg){
 assert(!fetestexcept(FE_UNDERFLOW));
 assert(feraiseexcept(FE_INVALID)==0);
 return 0;
}
int __wrap_main(int argc,char**argv){
 assert(argc==2);
 scenario=argv[1];
 assert(feclearexcept(FE_ALL_EXCEPT)==0);
 assert(feraiseexcept(FE_UNDERFLOW)==0);
 const uint64_t one=UINT64_C(0x3ff0000000000000);
 ak_solver(exact_zero,one,one,1,0,0);
 return 1;
}
