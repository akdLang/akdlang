/* Libraries written in C and embedded in the runtime. libs.def lists every
   function, with its signature. Each one receives the address of its first
   argument; A(i) is the word i, counted from the first. An array occupies four
   words. Results are one word. */
#include <sys/utsname.h>
#include <sys/statvfs.h>
#include <ctype.h>
#include <dirent.h>
#include <fcntl.h>
#include <stdarg.h>
#include <time.h>
#include <sys/time.h>
#include <sys/sysinfo.h>
#include <sys/utsname.h>
#include <sys/resource.h>

#define A(i) (a[-(ptrdiff_t)(i)])
#define LIB(name) static uint64_t name(const uint64_t*a)
#define INT(i) ((int64_t)A(i))
#define DBL(i) d(A(i))
#define STR(i) str(A(i))
// The descriptor of an array whose first word is i: elements, rows, columns, marks.
#define ARR(i) (&A((i)+3))

static void failf(const char*format,...){
 char text[1024];
 va_list args;va_start(args,format);vsnprintf(text,sizeof text,tr(format),args);va_end(args);
 fail(text);
}
// The reason of the last failure that depends on the environment or on data,
// not on the program. Each library has its own.
typedef struct { char text[512]; } LibError;
static void lib_error(LibError*e,const char*format,...){
 va_list args;va_start(args,format);vsnprintf(e->text,sizeof e->text,tr(format),args);va_end(args);
}
static uint64_t lib_error_text(const LibError*e){return str_copy(e->text,strlen(e->text));}

/* Objects with memory outside the collected block. The collector only calls
   release. The header counts the outside bytes, so that a program that creates
   many of them collects in time and has a limit. */
typedef struct Object { void (*release)(struct Object*); int kind; size_t bytes; } Object;
enum { OBJ_LIST=1, OBJ_JSON, OBJ_CSV, OBJ_IMAGE, OBJ_SOCKET, OBJ_HTTP, OBJ_DB, OBJ_RESULT, OBJ_QUALY };
static void object_charge(Object*o,size_t n){
 if(n>OBJECT_LIMIT-object_bytes)fail("limite de memoria de objetos de biblioteca excedido");
 o->bytes+=n;object_bytes+=n;gc_debt+=n;
 gc_pace();
}
static void object_discharge(Object*o,size_t n){o->bytes-=n;object_bytes-=n;}
static void object_release(void*p){
 Object*o=p;
 if(o->release)o->release(o);
 object_bytes-=o->bytes;
}
static void*object_new(size_t n,int kind,void(*release)(Object*)){
 Object*o=gc_alloc(n,GC_OBJECT);
 o->kind=kind;o->release=release;
 object_charge(o,n);
 return o;
}
static void*object_get(uint64_t h,int kind,const char*name){
 if(!h)failf("%s nulo ou nao inicializado",name);
 Object*o=(Object*)(uintptr_t)h;
 if(o->kind!=kind)fail("objeto de biblioteca invalido");
 return o;
}
static void*memory(size_t n){void*p=malloc(n?n:1);if(!p)fail("memoria insuficiente");return p;}
/* Memory of a library that calls functions of the program. If TRY catches an
   error of one of them, the library does not continue, and library_undo gives
   back what it borrowed. */
typedef struct Borrowed { struct Borrowed*next; List*list; double data[]; } Borrowed;
static Borrowed*borrowed;
static void*borrow(size_t n){
 Borrowed*b=memory(sizeof*b+n);
 b->next=borrowed;b->list=NULL;borrowed=b;
 return b->data;
}
static void give_back(void*p){
 Borrowed**link=&borrowed;
 while((void*)(*link)->data!=p)link=&(*link)->next;
 Borrowed*b=*link;
 *link=b->next;free(b);
}

// Text under construction, released by text_done.
typedef struct { char*p; size_t n,cap; } Text;
static char*text_room(Text*t,size_t n){
 if(n>STR_LIMIT-t->n)fail("limite de memoria Str excedido");
 if(t->n+n>t->cap){
  size_t cap=t->cap?t->cap:64;
  while(cap<t->n+n)cap*=2;
  char*p=realloc(t->p,cap);
  if(!p)fail("memoria insuficiente");
  t->p=p;t->cap=cap;
 }
 return t->p+t->n;
}
static void text_add(Text*t,const void*s,size_t n){if(n){memcpy(text_room(t,n),s,n);t->n+=n;}}
static void text_str(Text*t,const char*s){text_add(t,s,strlen(s));}
static void text_char(Text*t,char c){text_add(t,&c,1);}
static void text_scalar(Text*t,uint32_t cp){unsigned char b[4];text_add(t,b,char_encode(b,cp));}
static uint64_t text_done(Text*t){
 char*p=str_alloc(t->n+1);
 if(t->n)memcpy(p,t->p,t->n);
 p[t->n]=0;free(t->p);*t=(Text){0};
 return (uintptr_t)p;
}

// The whole file, without NUL at the end of the count. NULL and errno on error.
static char*read_all(const char*path,size_t limit,size_t*size){
 FILE*f=fopen(path,"rbe");
 if(!f)return NULL;
 struct stat st;
 if(!fstat(fileno(f),&st)&&S_ISDIR(st.st_mode)){fclose(f);errno=EISDIR;return NULL;}
 char*p=NULL;size_t n=0,cap=0;
 for(;;){
  if(n==cap){
   if(cap>=limit+1){free(p);fclose(f);errno=EFBIG;return NULL;}
   cap=cap?cap*2:65536;
   if(cap>limit+1)cap=limit+1;
   char*q=realloc(p,cap+1);
   if(!q){free(p);fclose(f);errno=ENOMEM;return NULL;}
   p=q;
  }
  size_t got=fread(p+n,1,cap-n,f);
  n+=got;
  if(!got)break;
 }
 if(ferror(f)){int e=errno;free(p);fclose(f);errno=e?e:EIO;return NULL;}
 fclose(f);
 p[n]=0;*size=n;
 return p;
}
// The destination only changes after everything was written.
static int write_all(const char*path,const void*data,size_t n){
 struct stat st;
 mode_t mode=0666;
 char*real=realpath(path,NULL); // a link keeps pointing to the same file
 const char*target=real?real:path;
 if(!stat(target,&st)){
  if(!S_ISREG(st.st_mode)){free(real);errno=S_ISDIR(st.st_mode)?EISDIR:EINVAL;return 0;}
  if(access(target,W_OK)){int e=errno;free(real);errno=e;return 0;}
  mode=st.st_mode&07777;
 }else{mode_t mask=umask(0);umask(mask);mode&=~mask;}
 size_t len=strlen(target);
 char*temp=memory(len+8);
 memcpy(temp,target,len);strcpy(temp+len,".XXXXXX");
 int fd=mkostemp(temp,O_CLOEXEC),ok=fd>=0,error=errno;
 for(size_t at=0;ok&&at<n;){
  ssize_t k=write(fd,(const char*)data+at,n-at);
  if(k<0){if(errno==EINTR)continue;ok=0;error=errno;}else at+=(size_t)k;
 }
 if(ok&&fchmod(fd,mode)){ok=0;error=errno;}
 if(fd>=0&&close(fd)&&ok){ok=0;error=errno;}
 if(ok&&rename(temp,target)){ok=0;error=errno;}
 if(!ok&&fd>=0)unlink(temp);
 free(temp);free(real);errno=error;
 return ok;
}

/* Calls a function of the program. Its arguments go on the stack, the last one
   at the lowest address. R10 has the address of clean underflow marks and DL
   returns the mark of the result. The registers that C keeps between calls are
   saved here because the collector only scans the stack. */
uint64_t lib_enter(uint64_t function,const uint64_t*args,size_t count,uint64_t*mark);
__asm__(
 ".text\n.globl lib_enter\nlib_enter:\n"
 " push %rbp\n mov %rsp,%rbp\n push %rbx\n push %r12\n push %r13\n push %r14\n push %r15\n push %rcx\n"
 " push $0\n mov %rsp,%r10\n"
 // Complemented stack address denotes an instance callback [entry, this].
 " test %rdi,%rdi\n jns 1f\n not %rdi\n push 8(%rdi)\n mov (%rdi),%rdi\n"
 "1: test %rdx,%rdx\n jz 2f\n push (%rsi)\n add $8,%rsi\n dec %rdx\n jmp 1b\n"
 "2: xor %edx,%edx\n call *%rdi\n"
 " mov -48(%rbp),%rcx\n movzbl %dl,%edx\n mov %rdx,(%rcx)\n"
 " mov -8(%rbp),%rbx\n mov -16(%rbp),%r12\n mov -24(%rbp),%r13\n mov -32(%rbp),%r14\n mov -40(%rbp),%r15\n"
 " leave\n ret\n");
static int lib_mark; // some callback of the current library call returned a mark
static int lib_tracked;
static void library_undo(const Catch*c){
 while(borrowed!=c->borrowed){
  if(borrowed->list){borrowed->list->n=borrowed->list->busy;borrowed->list->busy=0;}
  give_back(borrowed->data);
 }
 lib_tracked=c->tracked;lib_mark=c->mark;
}
void ak_try_enter(Catch*c){
 c->outer=ak_catcher;c->scope=sample_scope;c->borrowed=borrowed;c->depth=flux_depth;
 c->tracked=lib_tracked;c->mark=lib_mark;
 ak_catcher=c;
}
static uint64_t lib_call(uint64_t function,const uint64_t*args,size_t count){
 uint64_t line=ak_line,mark=0;
 const char*source=ak_source;
 int tracked=lib_tracked,marked=lib_mark;
 uint64_t result=lib_enter(function,args,count,&mark);
 ak_line=line;ak_source=source;lib_tracked=tracked;
 lib_mark=marked|(tracked&&mark); // the normal entry leaves garbage in DL
 return result;
}

static Mat*vec_new(size_t n){return mat_new(n,1);}
static double vg(const Mat*m,size_t i){return d(m->v[i]);}
static void vs(Mat*m,size_t i,double x){m->v[i]=bits(x);}
static double finite_arg(double x,const char*lib){if(!isfinite(x))failf("%s requer valores finitos",lib);return x;}
static Mat*finite_mat(uint64_t h,const char*lib){Mat*m=mat(h);for(size_t i=0;i<m->r*m->c;i++)finite_arg(d(m->v[i]),lib);return m;}
static uint64_t finite_bits(double x,const char*lib){if(!isfinite(x))failf("resultado %s nao finito",lib);return bits(x);}
static uint64_t finite_out(Mat*m,const char*lib){for(size_t i=0;i<m->r*m->c;i++)if(!isfinite(d(m->v[i])))failf("resultado %s nao finito",lib);return mh(m);}

#include "lista.c"
#include "mapa.c"
#include "akstr.c"
#include "akconvert.c"
#include "akformat.c"
#include "aktime.c"
#include "akfile.c"
#include "akjson.c"
#include "akqualy.c"
#include "akcsv.c"
#include "aksys.c"
#include "akgeomath.c"
#include "akunit.c"
#include "akphys.c"
#include "akastro.c"
#include "akopt.c"
#include "akode.c"
#include "akfft.c"
#include "aksignal.c"
#include "akpixel.c"
#include "akmath.c"
#include "akinteger.c"
#include "aksequence.c"
#include "akspecial.c"
#include "akbig.c"

typedef struct { uint64_t (*function)(const uint64_t*); const char *ret,*args; } LibEntry;
static const LibEntry lib_table[]={
#define AK(lib,name,function,ret,args,...) {function,ret,args},
#include "libs.def"
#undef AK
};
static TaggedResult lib_run(const LibEntry*f,const uint64_t*a){
 // Arrays shared with a numerical callback carry one mark per element.
 size_t at=0;
 for(const char*arg=f->args;*arg;arg++,at++)if(*arg=='i'||*arg=='d'){
  const uint64_t*x=ARR(at);
  const unsigned char*marks=(const unsigned char*)(uintptr_t)x[3];
  if(marks)for(size_t i=0;i<x[1]*x[2];i++)if(marks[i])ak_guard();
  at+=3;
 }
 int tracked=lib_tracked,marked=lib_mark;
 lib_tracked=1;lib_mark=0;
 OriginScope s;origin_begin(&s);
 volatile uint64_t value=f->function(a);
 TaggedResult out=origin_end(&s,value);
 out.marked|=(uint64_t)lib_mark;
 lib_tracked=tracked;lib_mark=marked;
 if(!out.marked)return out;
 at=0;
 for(const char*arg=f->args;*arg;arg++,at++)if(*arg=='i'||*arg=='d'){
  const uint64_t*x=ARR(at);
  if(x[3]&&*arg=='d')memset((void*)(uintptr_t)x[3],1,x[1]*x[2]);
  at+=3;
 }
 if((*f->ret=='M'||*f->ret=='V')&&value)return mark_output(out);
 return out;
}
uint64_t ak_lib(const uint64_t*a,uint64_t index){
 lib_tracked=0;
 return lib_table[index].function(a);
}
TaggedResult ak_lib_tagged(const uint64_t*a,uint64_t index){return lib_run(&lib_table[index],a);}
