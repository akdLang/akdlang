/* Libraries that depend on a component of the system. Nothing is linked: the
   component is loaded on first use, so a program without it still runs and can
   report the absence. The declarations below repeat the public ABI of each
   component; qa/abi-nativas.c compares them with the official headers. */
#include <poll.h>
#include <signal.h>
#include <netdb.h>
#include <sys/socket.h>
#include <netinet/in.h>
#include <netinet/tcp.h>
#include <arpa/inet.h>

// names has the accepted files, separated by spaces, and package what to install.
typedef struct { const char*names,*package; void*handle; int tried; char problem[256]; } Component;
typedef struct { void**slot; const char*symbol; } Import;
#define NEED(function) {(void**)(void*)&function,#function}
static int component_load(Component*c,const Import*imports,size_t count){
 if(c->tried)return c->handle!=NULL;
 c->tried=1;
 char names[256];snprintf(names,sizeof names,"%s",c->names);
 for(char*save,*name=strtok_r(names," ",&save);name&&!c->handle;name=strtok_r(NULL," ",&save))c->handle=dlopen(name,RTLD_NOW|RTLD_LOCAL);
 if(!c->handle){snprintf(c->problem,sizeof c->problem,tr("componente do sistema ausente: %.*s; instale o pacote %s"),(int)strcspn(c->names," "),c->names,c->package);return 0;}
 for(size_t i=0;i<count;i++){
  *imports[i].slot=dlsym(c->handle,imports[i].symbol);
  if(!*imports[i].slot){
   snprintf(c->problem,sizeof c->problem,tr("versao incompativel de %.*s: falta %s"),(int)strcspn(c->names," "),c->names,imports[i].symbol);
   dlclose(c->handle);c->handle=NULL;return 0;
  }
 }
 return 1;
}
#define LOAD(component,imports) component_load(&component,imports,sizeof imports/sizeof*imports)
static void component_need(const char*lib,const Component*c){failf("%s: %s",lib,c->problem);}

static int64_t clock_ms(void){struct timespec t;clock_gettime(CLOCK_MONOTONIC,&t);return t.tv_sec*1000+t.tv_nsec/1000000;}

#include "akregex.c"
#include "akcrypto.c"
#include "akdb.c"
#include "aknet.c"
#include "akpixel-arquivos.c"

static const LibEntry native_lib_table[]={
#define AK(lib,name,function,ret,args,...) {function,ret,args},
#include "libs_nativas.def"
#undef AK
};
uint64_t ak_native_lib(const uint64_t*a,uint64_t index){
 lib_tracked=0;
 return native_lib_table[index].function(a);
}
TaggedResult ak_native_lib_tagged(const uint64_t*a,uint64_t index){return lib_run(&native_lib_table[index],a);}
