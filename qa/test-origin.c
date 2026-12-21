// Opaque C callbacks cannot publish dependency metadata. The sample's
// own underflow must not disappear when it returns a nonzero constant.
#include <stdint.h>
#include <math.h>
#include <string.h>
typedef uint64_t (*Callback)(uint64_t);
extern uint64_t ak_solver(Callback,uint64_t,uint64_t,int64_t,unsigned,uint64_t);
extern uint64_t ak_flux(Callback,uint64_t,uint64_t,int64_t,unsigned);
static uint64_t inner(uint64_t t){
 double x;
 memcpy(&x,&t,8);
 double y=1e300*exp(x-800.)+1e-120;
 memcpy(&t,&y,8);
 return t;
}
static uint64_t outer(uint64_t x){
 return ak_flux(inner,0,UINT64_C(0x3fd0000000000000),0,0);
}
int __wrap_main(void){
 const uint64_t one=UINT64_C(0x3ff0000000000000);
 ak_solver(outer,one,one,1,0,0);
 return 1;
}
