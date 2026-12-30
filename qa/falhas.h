/* Support of the failure campaign (qa/test-falhas*.c). The harness is linked
   with the same runtime object that is embedded in the programs, so it only
   sees the exported functions. Each check runs in its own process: STOPS
   requires code 2, nothing on stdout and exactly one message; WORKS requires
   every assertion, code 0 and nothing on stderr; PRINTS also compares stdout.
   fault() makes the nth next call of a function of the system fail once. */
#define _GNU_SOURCE
#include <arpa/inet.h>
#include <dirent.h>
#include <dlfcn.h>
#include <errno.h>
#include <fcntl.h>
#include <fenv.h>
#include <float.h>
#include <inttypes.h>
#include <limits.h>
#include <math.h>
#include <poll.h>
#include <pthread.h>
#include <signal.h>
#include <stdarg.h>
#include <stdint.h>
#include <stdio.h>
#include <stddef.h>
#include <stdlib.h>
#include <string.h>
#include <sys/mman.h>
#include <sys/socket.h>
#include <sys/stat.h>
#include <sys/time.h>
#include <sys/un.h>
#include <sys/wait.h>
#include <time.h>
#include <unistd.h>
#include <netinet/in.h>

typedef struct { size_t r,c; uint64_t v[]; } Mat;
typedef struct { uint64_t value,marked; } Tagged;
typedef uint64_t (*Callback)(uint64_t);
extern uint64_t ak_line,ak_gc_pending;
extern const char*ak_source;
extern uintptr_t ak_stack_top;
uint64_t ak_gc_point(uintptr_t);
uint64_t ak_matnew(uint64_t,uint64_t);
uint64_t ak_cell_store(uintptr_t,uint64_t,uint64_t);
Tagged ak_cell_load(uintptr_t);
uint64_t ak_string(uint64_t,uint64_t,uint64_t);
uint64_t ak_lib(const uint64_t*,uint64_t);
Tagged ak_lib_tagged(const uint64_t*,uint64_t);
int __real_main(void);

enum {
#define AK(lib,name,...) L_##name,
#include "../libraries/libs.def"
#undef AK
};

static uint64_t bits(double v){uint64_t x;memcpy(&x,&v,8);return x;}
static double d(uint64_t x){double v;memcpy(&v,&x,8);return v;}
#define T(s) ((uint64_t)(uintptr_t)(s))
#define TEXT(h) ((const char*)(uintptr_t)(h))
#define MAT(h) ((Mat*)(uintptr_t)(h))

// ---- failures of the system -------------------------------------------------
#define FAULTS(F) F(malloc) F(calloc) F(realloc) F(strndup) F(fopen) F(fread) F(fwrite) F(ungetc) F(ferror) F(fstat) F(write) F(fchmod) F(close) F(rename) F(fclose) F(fflush) F(fseeko) F(ftello) \
 F(access) F(stat) F(read) F(setenv) F(localtime_r) F(clock_gettime) F(gmtime_r) F(nanosleep) F(uname) F(sysinfo) F(readlink) F(getcwd) F(statvfs) F(readdir) \
 F(socket) F(connect) F(accept4) F(poll) F(recv) F(recvfrom) F(send) F(getnameinfo) F(getsockname) F(getsockopt) F(setsockopt) F(listen) F(bind) F(dlopen) F(dlsym) F(fcntl) F(getaddrinfo)
enum {
#define F(name) F_##name,
FAULTS(F)
#undef F
F_COUNT };
static struct { int after,error; } faults[F_COUNT];
#define fault(name,nth,reason) (faults[F_##name].after=(nth),faults[F_##name].error=(reason))
__attribute__((unused)) static int struck(int which){
 if(!faults[which].after||--faults[which].after)return 0;
 errno=faults[which].error;
 return 1;
}
#define WRAP(ret,name,bad,params,...) ret __real_##name params; ret __wrap_##name params; ret __wrap_##name params{return struck(F_##name)?(bad):__real_##name(__VA_ARGS__);}

// ---- checks -----------------------------------------------------------------
extern size_t ak_memory_limit;
static int checks,failures;
static uint64_t roots[64]; // the only stack that the collector sees here
static struct { int out,err; } capture;
#define CHECK(condition) do{if(!(condition)){fprintf(stderr,"%s:%d: %s\n",__FILE__,__LINE__,#condition);exit(1);}}while(0)
#define SAME(h,text) do{const char*got_=TEXT(h);if(strcmp(got_,text)){fprintf(stderr,"%s:%d: obtido \"%s\"\n",__FILE__,__LINE__,got_);exit(1);}}while(0)
#define NEAR(h,want,tol) do{double got_=d(h),want_=(want);if(!(fabs(got_-want_)<=(tol))){fprintf(stderr,"%s:%d: obtido %.17g\n",__FILE__,__LINE__,got_);exit(1);}}while(0)
static pid_t begin_check(void){
 capture.out=memfd_create("out",0);capture.err=memfd_create("err",0);
 pid_t child=fork();
 if(child<0){perror("fork");exit(1);}
 if(!child){
  dup2(capture.out,1);dup2(capture.err,2);close(capture.out);close(capture.err);
  ak_stack_top=(uintptr_t)(roots+64);
  ak_memory_limit=64UL*1024*1024; // small, so that the limits are reached soon
 }
 return child;
}
static char*take(int fd){
 off_t n=lseek(fd,0,SEEK_END);char*p=calloc((size_t)n+1,1);
 if(pread(fd,p,(size_t)n,0)!=n)exit(1);
 close(fd);return p;
}
static void end_check(pid_t child,int line,const char*file,int code,const char*out,const char*err){
 int status;while(waitpid(child,&status,0)<0&&errno==EINTR);
 char*o=take(capture.out),*e=take(capture.err);
 fflush(stdout);
 int got=WIFEXITED(status)?WEXITSTATUS(status):-WTERMSIG(status);
 checks++;
 if(got!=code||(out&&strcmp(o,out))||strcmp(e,err)){
  failures++;
  printf("FAIL %s:%d codigo %d (esperado %d)\n saida <%.300s>\n erro <%.600s>\n esperado <%.600s>\n",file,line,got,code,o,e,err);fflush(stdout);
 }
 free(o);free(e);
}
static char*message(const char*text){static char b[4096];snprintf(b,sizeof b,"akdLang runtime: %s\n",text);return b;}
#define RUN_(code,out,err,...) do{pid_t child_=begin_check();if(!child_){__VA_ARGS__;exit(0);}end_check(child_,__LINE__,__FILE__,code,out,err);}while(0)
#define STOPS(text,...) RUN_(2,"",message(text),__VA_ARGS__)
#define WORKS(...) RUN_(0,"","",__VA_ARGS__)
#define PRINTS(text,...) RUN_(0,text,"",__VA_ARGS__)
static void done(const char*name){
 static int before;
 if(failures==before)printf("PASS FALHAS %s (%d verificacoes)\n",name,checks);
 fflush(stdout);checks=0;before=failures;
}

// ---- calls of library functions, as in the compiled program -----------------
#define WORDS(...) (const uint64_t[]){0,##__VA_ARGS__}
#define COUNT(...) (sizeof WORDS(__VA_ARGS__)/8-1)
static uint64_t lib_words[20];
__attribute__((unused)) static const uint64_t*lib_args(size_t n,const uint64_t*args){
 memset(lib_words,0,sizeof lib_words);
 for(size_t i=0;i<n;i++)lib_words[19-i]=args[i];
 return lib_words+19;
}
#define CALL(name,...) ak_lib(lib_args(COUNT(__VA_ARGS__),WORDS(__VA_ARGS__)+1),L_##name)
#define TAGGED(name,...) ak_lib_tagged(lib_args(COUNT(__VA_ARGS__),WORDS(__VA_ARGS__)+1),L_##name)
#define ARRAY(p,n) 0,1,(n),T(p) // marks, columns, rows and address
__attribute__((unused)) static uint64_t matrix(size_t r,size_t c,const double*v){uint64_t h=ak_matnew(r,c);for(size_t i=0;i<r*c;i++)MAT(h)->v[i]=bits(v[i]);return h;}
#define VEC(...) matrix(sizeof (double[]){__VA_ARGS__}/8,1,(double[]){__VA_ARGS__})
#define MATRIX(r,c,...) matrix(r,c,(double[]){__VA_ARGS__})
__attribute__((unused)) static void collect(void){ak_gc_pending=1;ak_gc_point((uintptr_t)roots);}
// Functions of the program: the arguments are on the stack, the first one at the
// highest address, and DL has the mark of the result.
#define CALLBACKS \
 uint64_t(*target)(uint64_t,uint64_t);uint32_t target_mark;extern char call_one[],call_two[]; \
 __asm__(".pushsection .text\n" \
  "call_one:push %rbp;mov %rsp,%rbp;mov 16(%rbp),%rdi;and $-16,%rsp;call *target(%rip);mov target_mark(%rip),%edx;leave;ret\n" \
  "call_two:push %rbp;mov %rsp,%rbp;mov 24(%rbp),%rdi;mov 16(%rbp),%rsi;and $-16,%rsp;call *target(%rip);mov target_mark(%rip),%edx;leave;ret\n.popsection\n");
#define ONE(f) (target=(f),T(call_one))
#define TWO(f) (target=(f),T(call_two))
// A file of the test folder with this content.
__attribute__((unused)) static const char*file_with(const char*name,const void*data,size_t n){
 int fd=open(name,O_WRONLY|O_CREAT|O_TRUNC,0644);
 if(fd<0||(n&&write(fd,data,n)!=(ssize_t)n)||close(fd)){perror(name);exit(1);}
 return name;
}
#define FILE_TEXT(name,text) file_with(name,text,strlen(text))
