// Cross the public C ABI without the compiler's metadata return channel.
#include <assert.h>
#include <fenv.h>
#include <stdint.h>
#include <string.h>
typedef uint64_t (*Callback)(uint64_t);
extern uint64_t ak_solver(Callback,uint64_t,uint64_t,int64_t,unsigned,uint64_t);
extern uint64_t ak_flux(Callback,uint64_t,uint64_t,int64_t,unsigned);
extern uint64_t ak_matnew(uint64_t,uint64_t);
extern uint64_t ak_mataddr(uint64_t,uint64_t,uint64_t);
extern uint64_t ak_cell_store(uintptr_t,uint64_t,uint64_t);
typedef struct {uint64_t value,marked;} TaggedResult;
extern TaggedResult ak_cell_load(uintptr_t);
extern TaggedResult ak_mat_tagged(uint64_t,uint64_t,uint64_t);
extern uint64_t ak_gc_point(uintptr_t);
extern uintptr_t ak_stack_top;
extern uint64_t ak_gc_pending;

static const uint64_t one=UINT64_C(0x3ff0000000000000);
static uint64_t lost(uint64_t ignored){
 assert(!feraiseexcept(FE_UNDERFLOW));
 return 0;
}
static uint64_t opaque(uint64_t x){
 (void)ak_flux(lost,0,one,4,1);
 return 0;
}
int __wrap_main(int argc,char **argv){
 assert(argc==2);
 if(!strcmp(argv[1],"legacy")){
  ak_solver(opaque,one,one,1,0,0);
  return 1;
 }
 assert(!strcmp(argv[1],"maps"));
 assert(ak_flux(lost,0,one,4,1)==0);
 uintptr_t root=ak_matnew(2,2);
 ak_stack_top=(uintptr_t)(&root+1);
 uintptr_t cell=ak_mataddr(root,0,1);
 ak_cell_store(cell,UINT64_C(0x8000000000000000),1);
 ak_gc_pending=1;
 ak_gc_point((uintptr_t)&root);
 TaggedResult v=ak_cell_load(cell);
 assert(v.marked && v.value==UINT64_C(0x8000000000000000));
 uint64_t copy=ak_mat_tagged(root,0,5).value;
 ak_cell_store(cell,0,0);
 assert(!ak_cell_load(cell).marked && ak_cell_load(ak_mataddr(copy,1,0)).marked);
 root=0;
 ak_gc_pending=1;
 ak_gc_point((uintptr_t)&root);
 return 0;
}
