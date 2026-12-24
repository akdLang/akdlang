/* Dynamically linked variant of the runtime, embedded only in programs that
   use a compiled library (.so). The base runtime is included unchanged. */
#include "runtime.c"
#include <dlfcn.h>
// glibc 2.38 has another fmod. This one is also in the older versions.
__asm__(".symver fmod,fmod@GLIBC_2.2.5");

// Addresses in the order that the compiler assigned to the functions.
void **ak_native_functions;
static size_t native_count;
static void *native_library;
static const char *native_name;

static void native_fail(const char *problem,const char *detail){
 char message[2048];
 snprintf(message,sizeof message,"%s %s: %s",tr(problem),native_name,detail);
 fail(message);
}

// The folder of the executable comes first, then the path used to compile.
void ak_native_open(const char *name,const char *path){
 static char self[PATH_MAX+1];
 native_name=name;
 ssize_t n=readlink("/proc/self/exe",self,PATH_MAX);
 while(n>0 && self[n-1]!='/')--n;
 if(n>0 && (size_t)n+strlen(name)<sizeof self){
  strcpy(self+n,name);
  if(access(self,F_OK)==0)path=self;
 }
 if(access(path,F_OK))native_fail("biblioteca nao encontrada",path);
 native_library=dlopen(path,RTLD_NOW|RTLD_LOCAL);
 if(!native_library)native_fail("falha ao carregar biblioteca",dlerror());
}

// The function belongs to the last library opened.
void ak_native_function(const char *symbol){
 void **grown=realloc(ak_native_functions,(native_count+1)*sizeof *grown);
 if(!grown)fail("memoria insuficiente para biblioteca");
 ak_native_functions=grown;
 void *address=dlsym(native_library,symbol);
 if(!address)native_fail("funcao ausente na biblioteca",symbol);
 grown[native_count++]=address;
}

uint64_t ak_native_str(const char *s,const char *symbol){
 if(!s){
  char message[512];
  snprintf(message,sizeof message,tr("funcao de biblioteca retornou Str nulo: %s"),symbol);
  fail(message);
 }
 return str_copy(s,strlen(s));
}

void ak_native_int(const char *symbol){
 char message[512];
 snprintf(message,sizeof message,tr("valor fora do int de 32 bits do C: %s"),symbol);
 fail(message);
}

// Inside a numerical callback, a new underflow marks the result. Libraries
// cannot call back into the program, so one scope is enough.
static OriginScope native_scope;
void ak_native_begin(void){origin_begin(&native_scope);}
TaggedResult ak_native_end(uint64_t value){return origin_end(&native_scope,value);}

#include "bibliotecas/nativas.c"
