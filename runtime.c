/* akdLang statically linked native runtime; built into each output ELF. */
#define _GNU_SOURCE
#include <features.h>
// With _GNU_SOURCE, glibc 2.38 replaces strtoll, scanf and others by versions
// that also accept 0b, and dynamic programs would require that glibc.
#undef __GLIBC_USE_C2X_STRTOL
#define __GLIBC_USE_C2X_STRTOL 0
#undef __GLIBC_USE_C23_STRTOL
#define __GLIBC_USE_C23_STRTOL 0
#include <stdint.h>
#include <sys/auxv.h>
#include <sys/stat.h>
#include <unistd.h>
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <float.h>
#include <fenv.h>
#include <complex.h>
#include <gmp.h>
#include <string.h>
#include <errno.h>
#include <inttypes.h>
#include <limits.h>
#include "char_utf8.h"
#include "idioma.h"
#include "locales/runtime-mensagens.h"
#define ENTRY 0x10000000UL
static double d(uint64_t x){double v;memcpy(&v,&x,8);return v;}
static uint64_t bits(double v){uint64_t x;memcpy(&x,&v,8);return x;}
uint64_t ak_line=0;
const char* ak_source=NULL;
static void system_cleanup(void);
/* The message in the language of the user. The catalog has no name of library:
   what comes before the first ": " stays, and the rest is translated. Texts
   that are not in the catalog, such as those of the system, pass unchanged. */
static const char*tr(const char*s){
 static char out[2400];
 int l=language();
 if(l<0)return s;
 const char*rest=s;
 const char*starts[]={"AK","ASSERT falhou: ","Gauss-Seidel ","Jacobi "};
 for(int i=0;;i++){
  const CatalogMessage*m=catalog_find(runtime_messages,sizeof runtime_messages/sizeof*runtime_messages,rest);
  if(m){
   if(rest==s)return catalog_text(m,l);
   snprintf(out,sizeof out,"%.*s%s",(int)(rest-s),s,catalog_text(m,l));
   return out;
  }
  if(i==0&&!strncmp(s,starts[0],2)&&strstr(s,": "))rest=strstr(s,": ")+2;
  else if(i==1&&!strncmp(rest,starts[2],13))rest+=13;
  else if(i==1&&!strncmp(rest,starts[3],7))rest+=7;
  else break;
 }
 if(!strncmp(s,starts[1],15)){
  snprintf(out,sizeof out,"%s: %s",tr("ASSERT falhou"),s+15); // the text of the program is kept
  return out;
 }
 return s;
}
static _Noreturn void stop(const char*s){system_cleanup();fprintf(stderr,"akdLang runtime: %s\n",s);if(ak_source&&ak_line)fprintf(stderr,"AKD_RUNTIME %s:%" PRIu64 ": %s\n",ak_source,ak_line,s);exit(2);}
static _Noreturn void fail(const char*s){stop(tr(s));}
static _Noreturn void language_error(const char*s);
static _Noreturn void language_error_of(const char*s,const char*part);
typedef struct { size_t r,c; uint64_t v[]; } Mat;
/* Non-moving collector, conservative for the generated akdLang frames only.
   Only LIVE STRUCT instances hold akdLang heap references, at the words that
   their descriptor lists. GMP owns its internal limbs.
   Interior roots keep a matrix alive during nested indexed assignments. */
enum { GC_STR, GC_MAT, GC_COMPLEX, GC_BIG, GC_RAT, GC_LU, GC_LIVE, GC_ARRAY, GC_REFS, GC_MARKED_REFS, GC_OBJECT, GC_LIST, GC_MAP };
// The type of the items has the numbers of the debugger. Up to ENUM, only Str
// is a reference.
enum { LIST_FLOAT=1, LIST_DOUBLE=2, LIST_STR=3, LIST_ENUM=15 };
// changes counts what changed the size, for FOREACH.
typedef struct { uint64_t*items; size_t n,cap,busy; uint64_t type,changes; } List;
typedef struct { uint64_t hash,key,value; } MapEntry;
// n entries are in use, among the first ones, of the room for cap.
typedef struct { MapEntry*entries; size_t n,used,cap; uint64_t key,value,changes; } Map;
static int item_refs(uint64_t type){return type==LIST_STR||type>LIST_ENUM;}
static void list_free(List*l);
static void map_free(Map*m);
/* Bytes that each group may have in use: Str, Matrix and Vector, arrays, and
   objects with LIVE STRUCT. The objects of the libraries have four times as
   much. AKDLANG_MEMORY changes it, in MiB. */
#define MIB ((size_t)1024*1024)
size_t ak_memory_limit=1024*MIB;
// One text has up to 1 GiB, so that its length fits in the int of the C libraries.
#define STR_LIMIT (ak_memory_limit<1024*MIB?ak_memory_limit:1024*MIB)
#define MAT_LIMIT ak_memory_limit
#define ADV_MAX 262144u
#define LIVE_LIMIT ak_memory_limit
#define ARRAY_LIMIT ak_memory_limit
#define OBJECT_LIMIT (4*ak_memory_limit)
static size_t str_bytes,mat_bytes,adv_count,live_bytes,array_bytes,object_bytes;
typedef struct { uintptr_t base; size_t size,next; unsigned kind,mark; } GcObject;
// Marked instances whose fields were not followed yet, linked by table index.
#define GC_NONE SIZE_MAX
static size_t gc_work=GC_NONE,gc_survivors;
static GcObject *gc_objects;
static size_t gc_count,gc_cap,gc_debt,gc_new,gc_bytes,gc_peak,gc_allocated,gc_freed,gc_cycles;
static int gc_stress;
static size_t gc_kept; // bytes in use after the last collection
// Explicit roots for callback arguments, including nested numerical calls.
#define NUMERICAL_DEPTH 32
static uintptr_t system_inputs[NUMERICAL_DEPTH];
uintptr_t ak_stack_top;
uint64_t ak_class_statics[8192], ak_static_count;
unsigned char ak_static_tags[8192];
uint64_t ak_gc_pending;
static void gc_destroy(GcObject *o);
/* Asks for a collection when enough was allocated since the last one: half of
   what survived, so that the work stays proportional to the allocations, but
   never more than a quarter of the room left in the fullest group, so that
   garbage alone rarely reaches a limit. Arrays collect before their own limit
   is an error, so they do not count. */
static void gc_pace(void){
 size_t full=str_bytes>mat_bytes?str_bytes:mat_bytes;
 if(full<live_bytes)full=live_bytes;
 size_t due=gc_kept/2,language=(ak_memory_limit-full)/4,library=(OBJECT_LIMIT-object_bytes)/4;
 if(due>language)due=language;
 if(due>library)due=library;
 if(due<MIB)due=MIB;
 // Wait for as many allocations as objects survived, so that building a
 // large structure does not mark all of it again every 256 allocations.
 // The numbers of AKMAG and AKCOMPLEX have a limit of their own.
 size_t fresh=gc_survivors;
 if(adv_count&&fresh>(ADV_MAX-adv_count)/2)fresh=(ADV_MAX-adv_count)/2;
 if(fresh<256)fresh=256;
 if(gc_stress||gc_new>=fresh||gc_debt>=due)ak_gc_pending=1;
}
static void *gc_alloc(size_t n,unsigned kind){
 if(gc_count==gc_cap){size_t cap=gc_cap?gc_cap*2:256;if(cap<gc_cap||cap>SIZE_MAX/sizeof(GcObject))fail("limite de metadados GC");void*p=realloc(gc_objects,cap*sizeof(GcObject));if(!p)fail("memoria GC insuficiente");gc_objects=p;gc_cap=cap;}
 void*p=calloc(1,n);if(!p)fail("memoria GC insuficiente");
 gc_objects[gc_count++]=(GcObject){(uintptr_t)p,n,GC_NONE,kind,0};
 gc_bytes+=n;if(gc_bytes>gc_peak)gc_peak=gc_bytes;gc_allocated++;gc_debt+=n;gc_new++;
 gc_pace();
 return p;
}
static int gc_compare(const void*a,const void*b){uintptr_t x=((const GcObject*)a)->base,y=((const GcObject*)b)->base;return (x>y)-(x<y);}
static void gc_mark(uintptr_t v){size_t l=0,r=gc_count;while(l<r){size_t m=l+(r-l)/2;if(gc_objects[m].base<=v)l=m+1;else r=m;}if(l){GcObject*o=&gc_objects[l-1];if(v-o->base<o->size&&!o->mark){o->mark=1;if(o->kind==GC_LIVE||o->kind==GC_REFS||o->kind==GC_MARKED_REFS||(o->kind==GC_LIST&&item_refs(((const List*)o->base)->type))||(o->kind==GC_MAP&&(item_refs(((const Map*)o->base)->key)||item_refs(((const Map*)o->base)->value)))){o->next=gc_work;gc_work=l-1;}}}}
// Layout: descriptor address, words, one underflow mark byte per word. The
// descriptor has the word count, the reference count and their positions.
// It lies in the generated image without alignment.
typedef struct { const unsigned char* type; uint64_t v[]; } Live;
static uint64_t live_type(const unsigned char* type,size_t i){uint64_t x;memcpy(&x,type+8*i,8);return x;}
// No recursion and no allocation, for any depth. Each instance enters once.
static void gc_trace(void){
 while(gc_work!=GC_NONE){
  const GcObject*o=&gc_objects[gc_work];
  gc_work=o->next;
  if(o->kind==GC_REFS||o->kind==GC_MARKED_REFS){
   const uint64_t *items=(const uint64_t*)o->base;
   size_t count=o->size/(o->kind==GC_REFS?8:9);
   for(size_t i=0;i<count;i++)gc_mark(items[i]);
   continue;
  }
  if(o->kind==GC_LIST){
   const List*l=(const List*)o->base;
   for(size_t i=0,n=l->busy?l->busy:l->n;i<n;i++)gc_mark(l->items[i]);
   continue;
  }
  if(o->kind==GC_MAP){
   const Map*m=(const Map*)o->base;
   for(size_t i=0;i<m->used;i++){
    if(item_refs(m->key))gc_mark(m->entries[i].key);
    if(item_refs(m->value))gc_mark(m->entries[i].value);
   }
   continue;
  }
  const Live*x=(const Live*)o->base;
  for(size_t i=0,n=live_type(x->type,1);i<n;i++)gc_mark(x->v[live_type(x->type,2+i)]);
 }
}
static void gc_collect(uintptr_t low){
 if(!ak_stack_top||low>ak_stack_top||((low|ak_stack_top)&7))fail("pilha GC invalida");
 qsort(gc_objects,gc_count,sizeof *gc_objects,gc_compare);
 for(size_t i=0;i<NUMERICAL_DEPTH;i++)if(system_inputs[i])gc_mark(system_inputs[i]);
 /* Scan active frames (including native AKFLUX bridges), including pushed expression operands. */
 for(uintptr_t p=low;p<ak_stack_top;p+=sizeof(uintptr_t)){uintptr_t v;memcpy(&v,(const void*)p,sizeof v);gc_mark(v);}
 for(size_t i=0;i<ak_static_count;i++)gc_mark(ak_class_statics[i]);
 gc_trace();
 size_t keep=0;for(size_t i=0;i<gc_count;i++){GcObject*o=&gc_objects[i];if(o->mark){o->mark=0;gc_objects[keep++]=*o;}else gc_destroy(o);}
 gc_count=gc_survivors=keep;gc_cycles++;gc_debt=gc_new=0;gc_kept=gc_bytes+object_bytes;ak_gc_pending=0;
}
uint64_t ak_gc_point(uintptr_t low){if(ak_gc_pending)gc_collect(low);return 0;}
static void gc_finish(void){
 const char*stats=getenv("AKDLANG_GC_STATS");if(stats&&strcmp(stats,"1")==0)
  fprintf(stderr,"AKD_GC cycles=%zu allocated=%zu reclaimed=%zu live=%zu payload_bytes=%zu peak_payload_bytes=%zu\n",gc_cycles,gc_allocated,gc_freed,gc_count,gc_bytes,gc_peak);
 for(size_t i=0;i<gc_count;i++)gc_destroy(&gc_objects[i]);free(gc_objects);gc_objects=NULL;gc_count=gc_cap=0;
}
static void adv_show(FILE*,uint64_t,uint64_t);
static void debug_number(FILE* out,uint64_t v,int ty){if(ty==0)fprintf(out,"%" PRId64,(int64_t)v);else fprintf(out,"%.17g",d(v));}
static void debug_text(FILE*out,uint64_t v){
 const unsigned char*q=(const unsigned char*)(uintptr_t)v;
 int i=0;
 fputc('"',out);
 if(q)for(;i<80&&q[i];i++){unsigned char c=q[i];if(c=='"'||c=='\\')fprintf(out,"\\%c",c);else if(c<32||c>=127)fprintf(out,"\\x%02x",c);else fputc(c,out);}
 if(q&&i==80&&q[i])fputs("...",out);
 fputc('"',out);
}
// An item of a List or of an array.
static void debug_item(FILE*out,uint64_t x,int type){
 if(type==LIST_STR)debug_text(out,x);
 else if(type==13)fprintf(out,"U+%04" PRIX64,x);
 else if(type>LIST_ENUM)fputs(x?"<referencia>":"<nulo>",out);
 else debug_number(out,x,type==LIST_FLOAT||type==LIST_DOUBLE?2:0);
}
static void debug_list(FILE*out,const List*l){
 const size_t n=l->busy?l->busy:l->n;
 fprintf(out,"[%zu] {",n);
 for(size_t i=0;i<n&&i<8;i++){
  const uint64_t x=l->items[i];
  if(i)fputs(", ",out);
  debug_item(out,x,(int)l->type);
 }
 fputs(n>8?", ...}":"}",out);
}
static void debug_map(FILE*out,const Map*m){
 fprintf(out,"[%zu] {",m->n);
 size_t shown=0;
 for(size_t i=0;i<m->used&&shown<8;i++)if(m->entries[i].hash){
  if(shown++)fputs(", ",out);
  debug_item(out,m->entries[i].key,(int)m->key);fputs(": ",out);debug_item(out,m->entries[i].value,(int)m->value);
 }
 fputs(m->n>8?", ...}":"}",out);
}
/* Native statement-boundary debugger: private pipes 3 (commands), 4 (events). */
uint64_t ak_debug_point(uint64_t line,const char* desc,uintptr_t frame){
 static FILE *cmd,*evt; static int init;
 if(!init){init=1;cmd=fdopen(3,"r");evt=fdopen(4,"w");if(!cmd||!evt)fail("debug requer adaptador akdLang no VS Code");}
 fflush(stdout);const char* nl=strchr(desc,'\n');if(!nl)fail("metadados debug invalidos");
 fprintf(evt,"STOP\t%" PRIu64 "\t%" PRIuPTR "\t%.*s\n",line,frame,(int)(nl-desc),desc);
 const char* p=nl+1;while(*p){char name[256];int off,ty,count,at,n=0;if(sscanf(p,"%255s %d %d %d %d%n",name,&off,&ty,&count,&at,&n)!=5||n<=0)break;
 uint64_t v=0;memcpy(&v,(const void*)(frame+off),8);
 if(at>=0)memcpy(&v,(const void*)((uintptr_t)v+at),8); /* REF: the slot has the address */
 fprintf(evt,"VAR\t%s\t%d\t",name,ty);
 if(count<0){ /* array descriptor: elements, rows, columns */
  uint64_t a[3];memcpy(a,(const void*)(frame+off),sizeof a);const uint64_t* x=(const uint64_t*)(uintptr_t)a[0];size_t n=a[1]*a[2];
  if(!x)fputs("<nulo>",evt);
  else if(count==-1)fprintf(evt,"[%" PRIu64 "] {",a[1]);else fprintf(evt,"[%" PRIu64 " x %" PRIu64 "] {",a[1],a[2]);
  for(size_t i=0;i<n&&i<8;i++){if(i)fputs(", ",evt);debug_item(evt,x[i],ty);}if(x)fputs(n>8?", ...}":"}",evt);}
 else if(count){fprintf(evt,"[%d] {",count);for(int i=0;i<count&&i<8;i++){uint64_t x;memcpy(&x,(const void*)(frame+off+8*i),8);if(i)fputs(", ",evt);debug_item(evt,x,ty);}fputs(count>8?", ...}":"}",evt);}
 else if(ty==13)fprintf(evt,"U+%04" PRIX64,v); /* Char */
 else if(ty==11||ty==12||ty==15)debug_number(evt,v,0); /* Bool, Byte, ENUM ordinal */
 else if(ty<=2)debug_number(evt,v,ty);
 else if(ty==3)debug_text(evt,v);
 else if(ty==20&&v)debug_list(evt,(const List*)(uintptr_t)v);
 else if(ty==21&&v)debug_map(evt,(const Map*)(uintptr_t)v);
 else if(v&&(ty==6||ty==7)){const Mat* m=(const Mat*)(uintptr_t)v;size_t n=m->r*m->c;fprintf(evt,"[%zu x %zu] {",m->r,m->c);for(size_t i=0;i<n&&i<8;i++){if(i)fputs(", ",evt);debug_number(evt,m->v[i],2);}fputs(n>8?", ...}":"}",evt);}
 else if(ty>=8&&ty<=10)adv_show(evt,v,ty);else fprintf(evt,"%s",v?"<referencia>":"<nulo>");fputc('\n',evt);p=strchr(p,'\n');if(!p)break;p++;}
 fputs("END\n",evt);if(fflush(evt))exit(2);char buf[64];if(!fgets(buf,sizeof buf,cmd))exit(0);if(strcmp(buf,"go\n"))exit(0);return 0;
}
uint64_t ak_convert(uint64_t x,uint64_t from,uint64_t to){if(from==to)return x; if(to==0){double v=d(x);if(!isfinite(v)||v>=0x1p63||v< -0x1p63)language_error("conversao para Int fora do intervalo");return (uint64_t)(int64_t)v;}double v=from==0?(double)(int64_t)x:d(x);return bits(to==1?(double)(float)v:v);}
uint64_t ak_binary(uint64_t x,uint64_t y,uint64_t op,uint64_t type){double a=d(x),b=d(y),v=0;switch(op){case 0:v=a+b;break;case 1:v=a-b;break;case 2:v=a*b;break;case 3:v=a/b;break;case 4:v=pow(a,b);break;case 5:return a==b;case 6:return a!=b;case 7:return a<b;case 8:return a<=b;case 9:return a>b;case 10:return a>=b;default:fail("operador invalido");}return bits(type==1?(double)(float)v:v);}
uint64_t ak_intop(uint64_t ux,uint64_t uy,uint64_t op){int64_t x=(int64_t)ux,y=(int64_t)uy,r=0;int bad=0;switch(op){case 0:bad=__builtin_add_overflow(x,y,&r);break;case 1:bad=__builtin_sub_overflow(x,y,&r);break;case 2:bad=__builtin_mul_overflow(x,y,&r);break;case 3:case 4:if(!y)language_error("divisao Int por zero");if(x==INT64_MIN&&y==-1)language_error("overflow Int");r=op==3?x/y:x%y;break;default:fail("operador Int invalido");}if(bad)language_error("overflow Int");return (uint64_t)r;}
uint64_t ak_ineg(uint64_t x){return ak_intop(0,x,1);}
uint64_t ak_iabs(uint64_t x){if((int64_t)x==INT64_MIN)fail("overflow Int");return (int64_t)x<0?-x:x;} // of a library
uint64_t ak_ipow(uint64_t x,uint64_t y){if((int64_t)y<0)language_error("expoente Int negativo; use Double");uint64_t r=1;while(y){if(y&1)r=ak_intop(r,x,2);y>>=1;if(y)x=ak_intop(x,x,2);}return r;}
uint64_t ak_byte(uint64_t x){
 // The unsigned comparison also rejects every negative signed Int word.
 if(x>UINT8_MAX)language_error("Byte fora do intervalo 0..255");
 return x;
}
static uint64_t live_new(const unsigned char* type,size_t n,const char* error){
 if(n>LIVE_LIMIT-live_bytes)fail(error);
 Live*x=gc_alloc(n,GC_LIVE);
 live_bytes+=n;x->type=type;
 return (uintptr_t)x;
}
uint64_t ak_live_new(const unsigned char* type){return live_new(type,sizeof(Live)+9*live_type(type,0),"limite de memoria LIVE STRUCT excedido");}
// An object of a CLASS: the same layout, with the marks completed up to a
// multiple of 8, where the block of a derived CLASS will start.
uint64_t ak_object_new(const unsigned char* type){
 size_t words=live_type(type,0);
 return live_new(type,sizeof(Live)+8*words+((words+7)&~(size_t)7),"limite de memoria de objetos excedido");
}
void ak_live_null(const char* field){language_error_of("acesso a campo de LIVE STRUCT NULL: %.255s",field);}
void ak_object_null(const char* attribute){language_error_of("acesso a atributo de objeto NULL: %.255s",attribute);}
void ak_method_null(const char* method){language_error_of("chamada de metodo em objeto NULL: %.255s",method);}
// The generated code compares the index and calls this only with a bad one.
void ak_index(void){language_error("indice de array fora dos limites");}
// Numeric array in the heap. The descriptor lives in the frame of its owner and
// is copied to each function that receives the array: elements, rows, columns
// (1 for one dimension) and, inside a numerical callback, one underflow mark
// byte per element. Elements hold no references, so the collector only needs
// the address found in the frames.
void ak_array_new(int64_t rows,int64_t cols,uintptr_t low,uint64_t* a,uint64_t marked){
 if(rows<1||cols<1)language_error("tamanho de array menor que 1");
 unsigned kind=(marked&2)?((marked&1)?GC_MARKED_REFS:GC_REFS):GC_ARRAY;
 marked&=1;
 size_t width=marked?9:8;
 if((uint64_t)rows>ARRAY_LIMIT/width/(uint64_t)cols)fail("limite de memoria de arrays excedido");
 size_t n=(size_t)rows*(size_t)cols,size=n*width;
 // A declaration in a loop has already released the array of the last pass.
 if(size>ARRAY_LIMIT-array_bytes)gc_collect(low);
 if(size>ARRAY_LIMIT-array_bytes)fail("limite de memoria de arrays excedido");
 uint64_t*p=gc_alloc(size,kind);array_bytes+=size;
 a[0]=(uintptr_t)p;a[1]=(uint64_t)rows;a[2]=(uint64_t)cols;a[3]=marked?(uintptr_t)(p+n):0;
}
static uint64_t array_at(uint64_t i,uint64_t j,const uint64_t* a,const char* error){
 if(!a[0])language_error("array nao inicializado"); // the declaration did not run
 if(i>=a[1]||j>=a[2])language_error(error);
 return a[0]+8*(i*a[2]+j);
}
uint64_t ak_array_at(uint64_t i,uint64_t j,const uint64_t* a){return array_at(i,j,a,"indice de array fora dos limites");}
uint64_t ak_array_init(uint64_t i,uint64_t j,const uint64_t* a){return array_at(i,j,a,"inicializadores excedem tamanho do array");}
uint64_t ak_array_len(const uint64_t* a){if(!a[0])language_error("array nao inicializado");return a[1]*a[2];}
// Inside a library, whose errors always end the program.
static uint64_t array_len(const uint64_t* a){if(!a[0])fail("array nao inicializado");return a[1]*a[2];}
static const char* str(uint64_t p){return p?(const char*)(uintptr_t)p:"";}
static char* str_alloc(size_t n){if(n>STR_LIMIT||n>ak_memory_limit-str_bytes)fail("limite de memoria Str excedido");char*p=gc_alloc(n,GC_STR);str_bytes+=n;return p;}
static uint64_t str_copy(const char*s,size_t n){if(memchr(s,0,n))fail("FILE contem byte NUL; apenas texto");char*p=str_alloc(n+1);memcpy(p,s,n);p[n]=0;return (uintptr_t)p;}
uint64_t ak_char(uint64_t x){
 if(!char_scalar(x))language_error("Char fora do dominio Unicode");
 return x;
}

uint64_t ak_char_str(uint64_t x){
 if(!x)language_error("Char NUL nao representavel em Str");
 unsigned char buf[4];
 size_t n=char_encode(buf,(uint32_t)x);
 return str_copy((const char*)buf,n);
}

uint64_t ak_char_print(uint64_t x){
 unsigned char buf[4];
 size_t n=char_encode(buf,(uint32_t)x);
 if(fwrite(buf,1,n,stdout)!=n)fail("falha na saida Char");
 return 0;
}

uint64_t ak_char_input(void){
 // Share stdin with numeric scanf. Never skip delimiters or read ahead.
 unsigned char buf[4];
 uint32_t cp;
 fflush(stdout);
 for(size_t i=0;i<sizeof buf;i++){
  int c=fgetc(stdin);
  if(c==EOF){
   if(ferror(stdin))fail("erro de leitura em Scn Char");
   language_error(i?"UTF-8 truncado em Scn Char":"EOF em Scn Char");
  }
  buf[i]=(unsigned char)c;
  int width=char_decode(buf,i+1,&cp);
  if(width<0)language_error("UTF-8 invalido em Scn Char");
  if(width>0)return cp;
 }
 language_error("UTF-8 invalido em Scn Char");
 return 0;
}

uint64_t ak_string(uint64_t x,uint64_t y,uint64_t op){const char*a=str(x),*b=str(y);if(op==1)return strcmp(a,b)==0;if(op==2)return strcmp(a,b)!=0;size_t n=strlen(a),m=strlen(b);if(n>STR_LIMIT||m>STR_LIMIT||n+m>=STR_LIMIT)fail("Str muito longa");char*p=str_alloc(n+m+1);memcpy(p,a,n);memcpy(p+n,b,m+1);return (uintptr_t)p;}
/* Handles are never reused, even after close. Max 256 open streams. */
static struct {uint64_t id;FILE*f;} handles[256];static uint64_t next_id=1;
static int handle(uint64_t id){if(id)for(int i=0;i<256;i++)if(handles[i].id==id&&handles[i].f)return i;fail("File nulo ou fechado");return -1;}
uint64_t ak_file(uint64_t x,uint64_t y,uint64_t op){FILE*f;int i;const char*s;struct stat st;
 switch(op){case 0:s=str(y);if(strcmp(s,"r")&&strcmp(s,"w")&&strcmp(s,"a"))return 0;for(i=0;i<256&&handles[i].f;i++);if(i==256)return 0;f=fopen(str(x),s);if(!f)return 0;handles[i].f=f;handles[i].id=next_id++;return handles[i].id;
 case 1:i=handle(x);f=handles[i].f;handles[i].f=NULL;handles[i].id=0;return fclose(f)==0;
 case 2:{f=handles[handle(x)].f;size_t n=0,cap=4096;char*p=malloc(cap);if(!p)fail("memoria insuficiente");int c;while((c=fgetc(f))!=EOF){if(n==cap){if(cap>=STR_LIMIT){free(p);fail("arquivo excede limite Str");}cap*=2;char*q=realloc(p,cap);if(!q){free(p);fail("memoria insuficiente");}p=q;}p[n++]=(char)c;}if(ferror(f)){free(p);fail("erro de leitura");}uint64_t r=str_copy(p,n);free(p);return r;}
 case 3:f=handles[handle(x)].f;s=str(y);{size_t n=strlen(s);if(fwrite(s,1,n,f)!=n||fflush(f))fail("erro de escrita FILE");return n;}
 case 4:f=handles[handle(x)].f;{int c=fgetc(f);if(c==EOF){if(ferror(f))fail("erro de leitura");return 1;}if(ungetc(c,f)==EOF)fail("erro de leitura");return 0;}
 case 5:return unlink(str(x))==0;
 case 6:return stat(str(x),&st)==0&&S_ISREG(st.st_mode);
 default:fail("operacao FILE invalida");}return 0;}
uint64_t ak_readline(uint64_t h,uint64_t* out){FILE*f=handles[handle(h)].f;size_t n=0,cap=256;char*p=malloc(cap);if(!p)fail("memoria insuficiente");int c;while((c=fgetc(f))!=EOF&&c!='\n'){if(n==cap){if(cap>=STR_LIMIT){free(p);fail("linha excede limite Str");}cap*=2;char*q=realloc(p,cap);if(!q){free(p);fail("memoria insuficiente");}p=q;}p[n++]=(char)c;}if(ferror(f)){free(p);fail("erro de leitura");}if(c==EOF&&!n){free(p);*out=0;return 0;}if(n&&p[n-1]=='\r')n--;*out=str_copy(p,n);free(p);return 1;}

uint64_t ak_truth(uint64_t x,uint64_t type){return type?d(x)!=0.0:x!=0;}
uint64_t ak_print(uint64_t x,uint64_t type){if(type==3)fputs(str(x),stdout);else if(type==0)printf("%" PRId64,(int64_t)x);else printf(type==1?"%.9g":"%.17g",d(x));return 0;}
// Same text as ak_print.
uint64_t ak_num_str(uint64_t x,uint64_t type){
 char text[32];
 int n=type==0?snprintf(text,sizeof text,"%" PRId64,(int64_t)x):snprintf(text,sizeof text,type==1?"%.9g":"%.17g",d(x));
 return str_copy(text,(size_t)n);
}
// Whole text: sign, then the decimal digits of an akdLang literal. No spaces,
// radix prefix, inf or nan, which strtod alone would accept.
static uint64_t str_num(uint64_t x,uint64_t type,void (*error)(const char*)){
 const char *s=str(x),*p=s;
 size_t digits=0;
 if(*p=='+'||*p=='-')p++;
 for(;*p>='0'&&*p<='9';p++)digits++;
 if(type){
  if(*p=='.')for(p++;*p>='0'&&*p<='9';p++)digits++;
  if(digits&&(*p=='e'||*p=='E')){
   p++;
   if(*p=='+'||*p=='-')p++;
   for(digits=0;*p>='0'&&*p<='9';p++)digits++;
  }
 }
 if(!digits||*p)error(type?"texto decimal invalido":"texto Int invalido");
 errno=0;
 uint64_t value;
 if(type)value=bits(type==1?(double)strtof(s,NULL):strtod(s,NULL));
 else value=(uint64_t)strtoll(s,NULL,10);
 if(errno)error(type?"texto decimal fora do intervalo":"texto Int fora do intervalo");
 return value;
}
uint64_t ak_str_num(uint64_t x,uint64_t type){return str_num(x,type,language_error);}
uint64_t ak_enum_str(uint64_t ordinal,const char* names){
 while(ordinal--)names+=strlen(names)+1;
 return (uintptr_t)names;
}
uint64_t ak_assert(const char*s){fail(s);return 0;}
uint64_t ak_text(const char*s,uint64_t n){if(fwrite(s,1,n,stdout)!=n)fail("erro de escrita");return 0;}
uint64_t ak_input(uint64_t type){char s[256],*end;fflush(stdout);if(scanf("%255s",s)!=1)language_error("entrada ausente");if(strlen(s)==255)language_error("entrada muito longa");errno=0;if(type==0){long long x=strtoll(s,&end,10);if(errno||end==s||*end)language_error("entrada Int invalida");return (uint64_t)x;}double x=type==1?(double)strtof(s,&end):strtod(s,&end);if(errno||end==s||*end||!isfinite(x))language_error("entrada decimal invalida");return bits(x);}
typedef uint64_t (*FluxFn)(uint64_t);
static unsigned flux_depth;
static int flux_budget;

static void numerical_enter(int solver){
 if(!flux_depth)flux_budget=1000001;
 if(++flux_depth>NUMERICAL_DEPTH)fail(solver?"AKSOLVER: profundidade excedida":"AKFLUX: profundidade excedida");
}

// Method scopes isolate pivoting, conversions and other arithmetic outside
// callbacks too. Save opaque flags, never re-raise or merge child exceptions.
typedef struct { fexcept_t flags; int active; } NumericalFlags;
static NumericalFlags numerical_flags(void){
 NumericalFlags saved;
 saved.active=fetestexcept(FE_ALL_EXCEPT);
 if(fegetexceptflag(&saved.flags,FE_ALL_EXCEPT))
  fail("AKSOLVER/AKFLUX: falha ao salvar indicadores numericos");
 return saved;
}
static uint64_t numerical_return(NumericalFlags saved,uint64_t result){
 if(saved.active!=fetestexcept(FE_ALL_EXCEPT) &&
    fesetexceptflag(&saved.flags,FE_ALL_EXCEPT))
  fail("AKSOLVER/AKFLUX: falha ao restaurar indicadores numericos");
 return result;
}

// Only FE_UNDERFLOW participates in sample validity. In the common case
// of a clear bit on entry and exit no write to the FP environment is needed.
// Each invocation owns its return channel. A nested call suspends the
// parent without merging hardware exceptions into that parent.
typedef struct SampleScope { struct SampleScope*parent; unsigned char marked, protected, published, lost; } SampleScope;
static _Thread_local SampleScope *sample_scope;
// An underflow reached the current sample, although its flag may be clear: it
// was isolated for a while, or came in a marked value, which the generated code
// tells here when the program has a TRY. A nested sample starts without it, and
// the one that waits keeps its own in the scope.
unsigned char ak_lost;
typedef struct { uint64_t value, marked; } TaggedResult;
static _Thread_local unsigned char *flux_mark[NUMERICAL_DEPTH];

// FE_UNDERFLOW is sticky. Attribute only a fresh event to this operation,
// but leave prior events visible to the callback-level zero check (BUG-002).
// Other exception flags and the rounding mode are never cleared here.
typedef struct { int prior; fexcept_t saved; } OriginScope;
static void origin_begin(OriginScope *s){
 s->prior=fetestexcept(FE_UNDERFLOW);
 if(s->prior)ak_lost=1;
 if(s->prior && (fegetexceptflag(&s->saved,FE_UNDERFLOW) ||
                 feclearexcept(FE_UNDERFLOW)))
  fail("AKSOLVER: falha ao isolar underflow da operacao");
}
static TaggedResult origin_end(OriginScope *s,uint64_t value){
 int raised=fetestexcept(FE_UNDERFLOW);
 if(s->prior && !raised && fesetexceptflag(&s->saved,FE_UNDERFLOW))
  fail("AKSOLVER: falha ao restaurar underflow da operacao");
 return (TaggedResult){value,raised!=0};
}

uint64_t ak_publish(uint64_t result,uint64_t mark){
 if(!sample_scope)fail("AKSOLVER: callback sem contexto");
 sample_scope->published=1;
 sample_scope->marked=mark!=0;
 return result;
}

static uint64_t numerical_invoke(FluxFn fn,uint64_t arg,int*underflow,int solver,int *marked){
 int prior=fetestexcept(FE_UNDERFLOW);
 fexcept_t saved;
 if(prior){
  if((underflow && fegetexceptflag(&saved,FE_UNDERFLOW)) || feclearexcept(FE_UNDERFLOW))
   fail("AKSOLVER/AKFLUX: falha ao isolar underflow");
 }
 SampleScope *parent=sample_scope, local={parent,0,solver || (parent && parent->protected),0,0};
 const unsigned char lost=ak_lost|(prior!=0);
 if(parent)parent->lost=lost;
 ak_lost=0;
 sample_scope=&local;
 uint64_t line=ak_line;
 uint64_t result=fn(arg);
 ak_line=line;
 sample_scope=parent;ak_lost=lost;
 *marked=local.marked;
 if(!underflow)return result;
 *underflow=fetestexcept(FE_UNDERFLOW);
 // A legacy C callback cannot certify independence of a nonzero result.
 if(!local.published && *underflow)*marked=1;
 if(prior!=*underflow){
  int error=prior?fesetexceptflag(&saved,FE_UNDERFLOW):feclearexcept(FE_UNDERFLOW);
  if(error)fail("AKSOLVER/AKFLUX: falha ao restaurar underflow");
 }
 return result;
}

// Only retained subnormals may reach a trial step for range diagnostics.
// The caller must reject them before accepting any root or updating x.
static long double numerical_sample(FluxFn fn,double x,int solver,int *pending){
 if(--flux_budget<0)fail(solver?"AKSOLVER: limite de avaliacoes":"AKFLUX: limite de avaliacoes");
 unsigned char *dest=solver?NULL:flux_mark[flux_depth-1];
 int underflow=0,marked;
 double y=d(numerical_invoke(fn,bits(x),solver||dest?&underflow:NULL,solver,&marked));
 if(!isfinite(y))fail(solver?"AKSOLVER: amostra nao finita":"AKFLUX: amostra nao finita");
 if(marked || (y==0 && underflow)){
  ak_lost=1; // a later sample may fail because of it
  if(pending && fpclassify(y)==FP_SUBNORMAL)*pending=1;
  else if(solver)fail("AKSOLVER: underflow na amostra");
  if(dest)*dest=1;
 }
 return y;
}

static long double central_difference(FluxFn fn,double x,double h,int *pending){
 double lo=x-h,hi=x+h;
 if(!(h>0 && isfinite(lo) && isfinite(hi) && lo<x && x<hi))
  fail(pending?"AKSOLVER: passo invalido":"AKFLUX: passo invalido");
 long double yl=numerical_sample(fn,lo,pending!=NULL,pending);
 long double yh=numerical_sample(fn,hi,pending!=NULL,pending);
 if(pending && fabsl(yh-yl)<=8*DBL_EPSILON*fmaxl(fabsl(yl),fabsl(yh)))
  fail("AKSOLVER: derivada nula ou mal condicionada");
 return (yh-yl)/((long double)hi-lo);
}

static double newton(FluxFn fn,double x,double tol,int limit,int *iterations){
 int pending=0;
 double y=numerical_sample(fn,x,1,&pending),previous=x;
 int growing=0;
 if(y==0)return x;
 for(int i=1;i<=limit;i++){
  *iterations=i;
  double h=cbrt(DBL_EPSILON)*fmax(1,fabs(x));
  long double slope=central_difference(fn,x,h,&pending);
  long double step=y/slope,candidate=(long double)x-step;
  if(!isfinite(candidate)||fabsl(candidate)>DBL_MAX)fail("AKSOLVER: divergencia por overflow");
  if(pending)fail("AKSOLVER: underflow na amostra");
  double next=(double)candidate;
  if(candidate!=0 && next==0)fail("AKSOLVER: underflow no passo");
  if(next==x){
   if(fabs(y)<=tol && fabsl(step)<=tol)return x;
   fail("AKSOLVER: estagnacao");
  }
  double value=numerical_sample(fn,next,1,NULL);
  if(value==0 || (fabs(value)<=tol && fabsl(step)<=tol))return next;
  if(next==previous)fail("AKSOLVER: divergencia ciclica");
  growing=fabs(value)>fabs(y)?growing+1:0;
  if(growing>=8)fail("AKSOLVER: divergencia do residuo");
  previous=x;x=next;y=value;
 }
 fail("AKSOLVER: sem convergencia");
 return 0;
}

static double bisect(FluxFn fn,double a,double b,double tol,int limit,int *iterations){
 if(!(a<b))fail("AKSOLVER: intervalo invalido");
 double fa=numerical_sample(fn,a,1,NULL);
 if(fa==0)return a;
 double fb=numerical_sample(fn,b,1,NULL);
 if(fb==0)return b;
 if(signbit(fa)==signbit(fb))fail("AKSOLVER: intervalo sem troca de sinal");
 for(int i=1;i<=limit;i++){
  *iterations=i;
  double mid=(double)(((long double)a+b)/2);
  if(mid==a || mid==b)fail("AKSOLVER: estagnacao da bissecao");
  double fm=numerical_sample(fn,mid,1,NULL);
  if(fm==0 || (fabs(fm)<=tol && fmaxl((long double)mid-a,(long double)b-mid)<=tol))
   return mid;
  if(signbit(fa)==signbit(fm)){a=mid;fa=fm;}else b=mid;
 }
 fail("AKSOLVER: sem convergencia");
 return 0;
}

// Keep the two latest samples. Anchor interpolation at the smaller residual
// to avoid subtracting nearly equal large coordinates unnecessarily.
static double secant(FluxFn fn,double a,double b,double tol,int limit,int *iterations){
 if(a==b)fail("AKSOLVER: estimativas iguais");
 int pending=0;
 long double fa=numerical_sample(fn,a,1,&pending);
 if(fa==0)return a;
 long double fb=numerical_sample(fn,b,1,&pending);
 if(pending && fb==0)fail("AKSOLVER: underflow na amostra");
 if(fb==0)return b;
 int growing=0;
 for(int i=1;i<=limit;i++){
  *iterations=i;
  long double delta=fb-fa;
  if(fabsl(delta)<=8*DBL_EPSILON*fmaxl(fabsl(fa),fabsl(fb)))
   fail("AKSOLVER: denominador da secante nulo ou mal condicionado");
  long double scale=((long double)b-a)/delta;
  long double candidate=fabsl(fa)<fabsl(fb)?a-fa*scale:b-fb*scale;
  if(!isfinite(candidate)||fabsl(candidate)>DBL_MAX)
   fail("AKSOLVER: divergencia por overflow");
  if(pending)fail("AKSOLVER: underflow na amostra");
  double next=(double)candidate;
  if(candidate!=0 && next==0)fail("AKSOLVER: underflow no passo");
  if(next==b){
   if(fabsl(fb)<=tol && fabsl(fb*scale)<=tol)return b;
   fail("AKSOLVER: estagnacao da secante");
  }
  if(next==a)fail("AKSOLVER: divergencia ciclica");
  long double value=numerical_sample(fn,next,1,NULL);
  if(value==0 || (fabsl(value)<=tol && fabsl(fb*scale)<=tol))return next;
  growing=fabsl(value)>fabsl(fb)?growing+1:0;
  if(growing>=8)fail("AKSOLVER: divergencia do residuo");
  a=b;fa=fb;b=next;fb=value;
 }
 fail("AKSOLVER: sem convergencia");
 return 0;
}

// SysV arguments: callback, x0/a, tolerance/b, iteration cap, method, extra tolerance.
uint64_t ak_solver(FluxFn fn,uint64_t left,uint64_t right,int64_t n,unsigned op,uint64_t extra){
 NumericalFlags saved=numerical_flags();
 double a=d(left),b=d(right),tol=op?d(extra):b;
 if(!(tol>0 && isfinite(tol)))fail("AKSOLVER: tolerancia invalida");
 if(!isfinite(a)||!isfinite(b))fail("AKSOLVER: parametro nao finito");
 if(n<1||n>100000)fail("AKSOLVER: limite de iteracoes invalido");
 numerical_enter(1);
 int before=flux_budget,iterations=0;
 double root;
 if(op==0)root=newton(fn,a,tol,(int)n,&iterations);
 else if(op==1)root=bisect(fn,a,b,tol,(int)n,&iterations);
 else root=secant(fn,a,b,tol,(int)n,&iterations);
 const char *stats=getenv("AKDLANG_SOLVER_STATS");
 if(--flux_depth==0 && stats && strcmp(stats,"1")==0)
  fprintf(stderr,"AKSOLVER iterations=%d evaluations=%d\n",iterations,before-flux_budget);
 return numerical_return(saved,bits(root));
}

TaggedResult ak_flux_tagged(FluxFn fn,uint64_t left,uint64_t right,int64_t n,unsigned op){
 NumericalFlags saved=numerical_flags();
 double a=d(left),b=d(right);
 if(!isfinite(a)||!isfinite(b))fail("AKFLUX: parametro nao finito");
 numerical_enter(0);
 unsigned char mark=0;
 flux_mark[flux_depth-1]=sample_scope && sample_scope->protected?&mark:NULL;
 // Isolate the quadrature kernel too, including its final binary64 cast.
 // Each protected callback restores the flags it saw on entry.
 if(flux_mark[flux_depth-1] && (saved.active & FE_UNDERFLOW)){
  ak_lost=1;
  if(feclearexcept(FE_UNDERFLOW))fail("AKFLUX: falha ao isolar underflow");
 }
 long double result=0;
 if(op==0){
  result=central_difference(fn,a,b,NULL);
 }else{
  if(n<1||n>1000000||(op==1 && n%2))fail("AKFLUX: subdivisoes invalidas");
  if(a!=b){
   long double h=((long double)b-a)/n,sum=0,correction=0;
   double prev=a;
   for(int64_t i=0;i<=n;i++){
    double x=i==n?b:(double)(a+i*h);
    if(i && (a<b?x<=prev:x>=prev))fail("AKFLUX: malha sem resolucao");
    prev=x;
    int weight=(i==0||i==n)?1:(op==1 && i%2?4:2);
    // Neumaier compensated summation, including cancellation near zero.
    long double term=weight*numerical_sample(fn,x,0,NULL),next=sum+term;
    correction+=fabsl(sum)>=fabsl(term)?(sum-next)+term:(term-next)+sum;
    sum=next;
   }
   result=(sum+correction)*h/(op==1?3:2);
  }
 }
 if(fabsl(result)>DBL_MAX)fail("AKFLUX: resultado fora do intervalo");
 volatile double rounded=(double)result;
 if(flux_mark[flux_depth-1] && fetestexcept(FE_UNDERFLOW))mark=1;
 flux_mark[--flux_depth]=NULL;
 if(result!=0 && rounded==0)
  fail("AKFLUX: resultado fora do intervalo");
 return (TaggedResult){numerical_return(saved,bits(rounded)),mark};
}

uint64_t ak_flux(FluxFn fn,uint64_t left,uint64_t right,int64_t n,unsigned op){
 // Legacy opaque C callers cannot distinguish a discarded result.
 TaggedResult out=ak_flux_tagged(fn,left,right,n,op);
 if(out.marked)fail("AKSOLVER: underflow na AKFLUX (ABI sem metadados)");
 return out.value;
}

uint64_t ak_math(uint64_t x,uint64_t y,uint64_t op){double a=d(x),b=d(y),v=0;switch(op){case 0:v=sqrt(a);break;case 1:v=sin(a);break;case 2:v=cos(a);break;case 3:v=tan(a);break;case 4:v=log(a);break;case 5:v=log10(a);break;case 6:v=exp(a);break;case 7:v=fabs(a);break;case 8:v=pow(a,b);break;case 9:v=floor(a);break;case 10:v=ceil(a);break;case 11:return isfinite(a)!=0;case 12:return isnan(a)!=0;default:fail("funcao matematica invalida");}return bits(v);}
static void memory_setting(void){
 const char*text=getenv("AKDLANG_MEMORY");
 if(!text||!*text)return;
 char*end;errno=0;
 unsigned long long n=strtoull(text,&end,10);
 if(!(*text>='0'&&*text<='9')||*end||errno||!n||n>1048576)fail("AKDLANG_MEMORY requer MiB entre 1 e 1048576");
 ak_memory_limit=(size_t)n*MIB;
}
int main(void){memory_setting();const char* stress=getenv("AKDLANG_GC_STRESS");gc_stress=stress&&strcmp(stress,"1")==0;int64_t (*entry)(void)=(void*)ENTRY;int rc=(int)entry();gc_finish();return rc;}

/* AKTRIX: binary64, mutable reference semantics, garbage-collected allocations. */

static Mat* mat(uint64_t h){if(!h)fail("Matrix/Vector nao inicializado");return (Mat*)(uintptr_t)h;}
static Mat* mat_new(uint64_t r,uint64_t c){
 if(!r||!c||r>8192||c>8192||r*c>8192)fail("dimensao Matrix/Vector invalida");
 size_t n=sizeof(Mat)+r*c*sizeof(uint64_t);if(n>MAT_LIMIT-mat_bytes)fail("limite de memoria AKTRIX excedido");
 Mat*m=gc_alloc(n,GC_MAT);m->r=r;m->c=c;mat_bytes+=n;return m;
}
static uint64_t mh(Mat*m){return (uintptr_t)m;}
uint64_t ak_matnew(uint64_t r,uint64_t c){return mh(mat_new(r,c));}
uint64_t ak_mataddr(uint64_t h,uint64_t i,uint64_t j){if(!h)language_error("Matrix/Vector nao inicializado");Mat*m=mat(h);if(i>=m->r||j>=m->c)language_error("indice Matrix/Vector fora dos limites");return (uintptr_t)&m->v[i*m->c+j];}
// Sparse maps own no akdLang references. A GC sweep removes the map before
// recycling the address. The payload and the private LU trailer are unchanged.
typedef struct CellMarks {
 struct CellMarks *next;
 Mat *owner;
 size_t bytes;
 unsigned char flags[];
} CellMarks;
static CellMarks *maps;
static void drop_marks(Mat *owner){
 CellMarks **link=&maps;
 while(*link){
  CellMarks *m=*link;
  if(m->owner==owner){
   *link=m->next;
   mat_bytes-=m->bytes; gc_bytes-=m->bytes;
   free(m);
   return;
  }
  link=&m->next;
 }
}
static CellMarks *marks(Mat *a){
 for(CellMarks *m=maps;m;m=m->next)if(m->owner==a)return m;
 return NULL;
}
static int flagged(CellMarks *m,size_t i){
 return m && (m->flags[i/8] & (1u<<(i%8)));
}
static void mark_cell(Mat *a,size_t i,int flag){
 CellMarks *m=marks(a);
 if(!m){
  if(!flag)return;
  size_t bytes=sizeof *m+(a->r*a->c+7)/8;
  if(bytes>MAT_LIMIT-mat_bytes)fail("limite de memoria AKTRIX excedido");
  m=calloc(1,bytes);
  if(!m)fail("memoria de metadados insuficiente");
  m->bytes=bytes;m->owner=a;m->next=maps;maps=m;
  mat_bytes+=bytes;gc_bytes+=bytes;gc_debt+=bytes;
  if(gc_peak<gc_bytes)gc_peak=gc_bytes;
  gc_pace();
 }
 unsigned char mask=1u<<(i%8);
 if(flag)m->flags[i/8]|=mask;
 else m->flags[i/8]&=~mask;
}
static int any_mark(Mat *a){
 CellMarks *m=marks(a);
 if(m)for(size_t i=0;i<(a->r*a->c+7)/8;i++)if(m->flags[i])return 1;
 return 0;
}
void ak_guard(void){fail("AKSOLVER: underflow em dependencia numerica");}
uint64_t ak_checkmat(uint64_t h){
 if(maps && any_mark(mat(h)))ak_guard();
 return h;
}
// Only generated code calls these, after ak_mataddr validated the indices.
// The caller keeps the interior pointer rooted across evaluation of the RHS.
TaggedResult ak_cell_load(uintptr_t addr){
 for(CellMarks *m=maps;m;m=m->next){
  Mat *a=m->owner;
  size_t i=(addr-(uintptr_t)a->v)/8;
  if(i<a->r*a->c)return (TaggedResult){a->v[i],!!flagged(m,i)};
 }
 return (TaggedResult){*(uint64_t*)addr,0};
}
uint64_t ak_cell_store(uintptr_t addr,uint64_t value,uint64_t tag){
 if(tag || maps){
  for(size_t k=gc_count;k--;){
   GcObject *o=&gc_objects[k];
   if(o->kind!=GC_MAT && o->kind!=GC_LU)continue;
   Mat *a=(Mat*)o->base;
   size_t i=(addr-(uintptr_t)a->v)/8;
   if(i<a->r*a->c){
    mark_cell(a,i,tag!=0);
    a->v[i]=value;
    return value;
   }
  }
  fail("AKSOLVER: celula sem proprietario");
 }
 *(uint64_t*)addr=value;
 return value;
}
static double mg(const Mat*m,size_t i,size_t j){return d(m->v[i*m->c+j]);}
static void ms(Mat*m,size_t i,size_t j,double x){m->v[i*m->c+j]=bits(x);}
static void shape(const Mat*a,const Mat*b){if(a->r!=b->r||a->c!=b->c)fail("dimensoes AKTRIX incompativeis");}
static void square(const Mat*a){if(a->r!=a->c)fail("AKTRIX requer matriz quadrada");}
uint64_t ak_matprint(uint64_t h,uint64_t ty){Mat*a=mat(h);putchar('[');for(size_t i=0;i<a->r;i++){if(i)fputs(ty==6?", ":", ",stdout);if(ty==6)putchar('[');for(size_t j=0;j<a->c;j++){if(j)fputs(", ",stdout);printf("%.17g",mg(a,i,j));}if(ty==6)putchar(']');}putchar(']');return 0;}
static double* workspace(const Mat*a){size_t n=a->r*a->c;double*p=malloc(n*sizeof(double));if(!p)fail("memoria AKTRIX insuficiente");for(size_t i=0;i<n;i++){p[i]=d(a->v[i]);if(!isfinite(p[i]))fail("AKTRIX requer valores finitos");}return p;}

static void swaprow(double*p,size_t cols,size_t i,size_t j){for(size_t k=0;k<cols;k++){double v=p[i*cols+k];p[i*cols+k]=p[j*cols+k];p[j*cols+k]=v;}}
static double finite_result(double v){if(!isfinite(v))fail("resultado AKTRIX nao finito");return v;}
static double eliminate(const Mat*a,double*b,size_t cols){square(a);size_t n=a->r;double*p=workspace(a);double det=1;int sign=1;
 for(size_t k=0;k<n;k++){size_t pivot=k;for(size_t i=k+1;i<n;i++)if(fabs(p[i*n+k])>fabs(p[pivot*n+k]))pivot=i;
  if(p[pivot*n+k]==0){free(p);if(b)fail("matriz singular");return 0;}
  if(pivot!=k){swaprow(p,n,pivot,k);if(b)swaprow(b,cols,pivot,k);sign=-sign;}
  double div=p[k*n+k];if(!b)det*=div;
  for(size_t i=k+1;i<n;i++){double f=p[i*n+k]/div;p[i*n+k]=0;for(size_t j=k+1;j<n;j++)p[i*n+j]=finite_result(p[i*n+j]-f*p[k*n+j]);if(b)for(size_t j=0;j<cols;j++)b[i*cols+j]=finite_result(b[i*cols+j]-f*b[k*cols+j]);}
 }
 if(b)for(size_t i=n;i-->0;)for(size_t j=0;j<cols;j++){double v=b[i*cols+j];for(size_t k=i+1;k<n;k++)v-=p[i*n+k]*b[k*cols+j];b[i*cols+j]=finite_result(v/p[i*n+i]);}
 free(p);return b?0:finite_result(sign*det);
}

// AKSOLVER uses extended precision and a separate rank policy.
static long double* elimination_workspace(const Mat*a){
 size_t count=a->r*a->c;
 for(size_t i=0;i<count;i++)if(!isfinite(d(a->v[i])))fail("AKTRIX requer valores finitos");
 long double*p=malloc(count*sizeof *p);
 if(!p)fail("memoria AKTRIX insuficiente");
 for(size_t i=0;i<count;i++)p[i]=d(a->v[i]);
 return p;
}
// Caller owns the work buffers. Keep the original column scales through pivoting.
static const char* solve_pivoted(size_t n,long double*p,long double*b,
                                 long double*rhs_scale,const long double*scales){
 size_t rank=0;
 // Propagate the magnitudes of the RHS terms through the same row operations.

 for(size_t i=0;i<n;i++)rhs_scale[i]=fabsl(b[i]);
 for(size_t k=0;k<n;k++){
  size_t pivot=rank;
  for(size_t i=rank+1;i<n;i++)
   if(fabsl(p[i*n+k])>fabsl(p[pivot*n+k]))pivot=i;
  long double div=p[pivot*n+k];
  if(div==0)continue; // Free variable. Later columns may still have pivots.
  long double scale=scales[k];
  if(fabsl(div)<=8*n*DBL_EPSILON*scale){
   return "AKSOLVER: matriz numericamente singular (pivo proximo de zero)";
  }
  if(pivot!=rank){
   for(size_t j=k;j<n;j++){
    long double v=p[pivot*n+j];p[pivot*n+j]=p[rank*n+j];p[rank*n+j]=v;
   }
   long double v=b[pivot];b[pivot]=b[rank];b[rank]=v;
   v=rhs_scale[pivot];rhs_scale[pivot]=rhs_scale[rank];rhs_scale[rank]=v;
  }
  for(size_t i=rank+1;i<n;i++){
   long double f=p[i*n+k]/div;
   for(size_t j=k+1;j<n;j++)p[i*n+j]-=f*p[rank*n+j];
   b[i]-=f*b[rank];
   rhs_scale[i]+=fabsl(f)*rhs_scale[rank];
  }
  rank++;
 }
 if(rank<n){
  int inconsistent=0;
  for(size_t i=rank;i<n;i++)
   if(fabsl(b[i])>8*n*LDBL_EPSILON*rhs_scale[i])inconsistent=1;
  return inconsistent?"AKSOLVER: matriz singular, sistema incompativel":
                    "AKSOLVER: matriz singular, sistema indeterminado (infinitas solucoes)";
 }
 for(size_t i=n;i-->0;){
  long double v=b[i];
  for(size_t k=i+1;k<n;k++)v-=p[i*n+k]*b[k];
  b[i]=v/p[i*n+i];
 }
 return NULL;
}

static void solve_checked(const Mat*a,long double*b){
 size_t n=a->r;
 long double*p=elimination_workspace(a),rhs_scale[n],scales[n];
 for(size_t j=0;j<n;j++){
  scales[j]=0;
  for(size_t i=0;i<n;i++)scales[j]=fmaxl(scales[j],fabsl(p[i*n+j]));
 }
 const char*error=solve_pivoted(n,p,b,rhs_scale,scales);
 free(p);
 if(error){free(b);fail(error);}
}

static void check_solution(const Mat*a,const Mat*b,long double*x){
 size_t n=a->r;
 for(size_t j=0;j<a->c;j++){
  if(!isfinite(x[j]) || fabsl(x[j])>DBL_MAX || (x[j]!=0 && (double)x[j]==0)){
   free(x);fail("AKSOLVER: solucao fora do intervalo Double");
  }
  x[j]=(double)x[j];
 }
 // Check the rounded result, not the higher precision temporary solution.
 for(size_t i=0;i<n;i++){
  long double residual=-mg(b,i,0),scale=fabsl(residual);
  for(size_t j=0;j<a->c;j++){
   long double term=mg(a,i,j)*x[j];
   residual+=term;
   scale+=fabsl(term);
  }
  if(fabsl(residual)>32*(n>a->c?n:a->c)*DBL_EPSILON*scale){
   free(x);fail("AKSOLVER: residuo excessivo");
  }
 }
}
// Gauss-Jordan works on private copies. Only coefficients select pivots.
// A missing pivot leaves a free column; later columns can still increase rank.
static uint64_t jordan(const Mat*a,const Mat*b,int op){
 size_t rows=a->r,cols=a->c,rank=0,first_free=cols;
 if(b && (b->r!=rows || b->c!=1))fail("AKSOLVER: dimensoes incompativeis");
 long double *p=elimination_workspace(a);
 long double *rhs=b?elimination_workspace(b):NULL;
 long double scale[rows];
 if(b)for(size_t i=0;i<rows;i++)scale[i]=fabsl(rhs[i]);
 size_t dim=rows>cols?rows:cols;
 for(size_t k=0;k<cols && rank<rows;k++){
  size_t pivot=rank;
  long double norm=0;
  for(size_t i=0;i<rows;i++){
   norm=fmaxl(norm,fabsl(mg(a,i,k)));
   if(i>=rank && fabsl(p[i*cols+k])>fabsl(p[pivot*cols+k]))pivot=i;
  }
  long double div=p[pivot*cols+k];
  if(fabsl(div)<=8*dim*DBL_EPSILON*norm){
   if(first_free==cols)first_free=k;
   for(size_t i=rank;i<rows;i++)p[i*cols+k]=0;
   continue;
  }
  long double *row=p+rank*cols;
  for(size_t j=k;j<cols;j++){
   long double v=p[pivot*cols+j];
   p[pivot*cols+j]=row[j];
   row[j]=v/div;
   if(!isfinite(row[j]) || (v!=0 && row[j]==0))goto range;
  }
  if(b){
   long double v=rhs[pivot],s=scale[pivot];
   rhs[pivot]=rhs[rank];scale[pivot]=scale[rank];
   rhs[rank]=v/div;scale[rank]=s/fabsl(div);
   if(!isfinite(rhs[rank]) || !isfinite(scale[rank]) || (v!=0 && rhs[rank]==0))goto range;
  }
  for(size_t i=0;i<rows;i++){
   if(i==rank)continue;
   long double *dst=p+i*cols,f=dst[k];
   if(f==0)continue;
   dst[k]=0;
   for(size_t j=k+1;j<cols;j++){
    dst[j]-=f*row[j];
    if(!isfinite(dst[j]))goto range;
   }
   if(b){
    rhs[i]-=f*rhs[rank];scale[i]+=fabsl(f)*scale[rank];
    if(!isfinite(rhs[i]) || !isfinite(scale[i]))goto range;
   }
  }
  rank++;
 }
 if(op==18){free(p);return rank;}
 if(!b){
  Mat*m=mat_new(rows,cols);
  for(size_t j=0;j<rows*cols;j++){
   if(fabsl(p[j])>DBL_MAX || (p[j]!=0 && (double)p[j]==0))goto range;
   m->v[j]=bits((double)p[j]);
  }
  free(p);return mh(m);
 }
 free(p);
 for(size_t i=rank;i<rows;i++){
  if(fabsl(rhs[i])>8*dim*DBL_EPSILON*scale[i]){
   free(rhs);fail("AKSOLVER: sistema numericamente incompativel");
  }
 }
 if(rank<cols){
  char msg[128];
  snprintf(msg,sizeof msg,tr("AKSOLVER: sistema numericamente indeterminado, variavel livre [%zu]"),
           first_free<cols?first_free:rank);
  free(rhs);fail(msg);
 }
 check_solution(a,b,rhs);
 Mat*m=mat_new(cols,1);
 for(size_t i=0;i<cols;i++)m->v[i]=bits((double)rhs[i]);
 free(rhs);return mh(m);
range:
 free(rhs);free(p);fail("AKSOLVER: Gauss-Jordan fora do intervalo numerico");
 return 0;
}

uint64_t ak_matop(uint64_t x,uint64_t y,uint64_t op){
 if(op==6){Mat*m=mat_new(x,x);for(size_t i=0;i<m->r;i++)ms(m,i,i,1);return mh(m);}
 Mat*a=mat(x),*b=NULL,*m=NULL;double v=0;
 switch(op){
 case 0:b=mat(y);if(a->c!=b->r)fail("dimensoes AKTRIX incompativeis");m=mat_new(a->r,b->c);for(size_t i=0;i<m->r;i++)for(size_t j=0;j<m->c;j++){double s=0;for(size_t k=0;k<a->c;k++)s+=mg(a,i,k)*mg(b,k,j);ms(m,i,j,s);}return mh(m);
 case 1:case 2:b=mat(y);shape(a,b);m=mat_new(a->r,a->c);for(size_t i=0;i<a->r*a->c;i++)m->v[i]=bits(op==1?d(a->v[i])+d(b->v[i]):d(a->v[i])-d(b->v[i]));return mh(m);
 case 3:return bits(eliminate(a,NULL,0));
 case 4:case 8:{square(a);size_t n=a->r,cols=op==4?n:1;if(op==8){b=mat(y);if(b->r!=n)fail("dimensoes AKTRIX incompativeis");}double*q=op==8?workspace(b):calloc(n*cols,sizeof(double));if(!q)fail("memoria AKTRIX insuficiente");if(op==4)for(size_t i=0;i<n;i++)q[i*n+i]=1;eliminate(a,q,cols);m=mat_new(n,cols);for(size_t i=0;i<n*cols;i++)m->v[i]=bits(q[i]);free(q);return mh(m);}
 case 16:case 17:case 18:return jordan(a,op==16?mat(y):NULL,op);
 case 15:{
  square(a);
  b=mat(y);
  if(b->r!=a->r || b->c!=1)fail("dimensoes AKTRIX incompativeis");
  long double*q=elimination_workspace(b);
  solve_checked(a,q);
  check_solution(a,b,q);
  m=mat_new(a->r,1);
  for(size_t i=0;i<a->r;i++)m->v[i]=bits((double)q[i]);
  free(q);return mh(m);
 }
 case 5:m=mat_new(a->c,a->r);for(size_t i=0;i<a->r;i++)for(size_t j=0;j<a->c;j++)m->v[j*m->c+i]=a->v[i*a->c+j];return mh(m);
 case 7:square(a);for(size_t i=0;i<a->r;i++)v+=mg(a,i,i);return bits(v);
 case 9:b=mat(y);shape(a,b);for(size_t i=0;i<a->r;i++)v+=mg(a,i,0)*mg(b,i,0);return bits(v);
 case 10:b=mat(y);if(a->r!=3||b->r!=3)fail("produto vetorial requer 3 elementos");m=mat_new(3,1);for(size_t i=0;i<3;i++){size_t j=(i+1)%3,k=(i+2)%3;ms(m,i,0,mg(a,j,0)*mg(b,k,0)-mg(a,k,0)*mg(b,j,0));}return mh(m);
 case 11:for(size_t i=0;i<a->r;i++)v=hypot(v,mg(a,i,0));return bits(v);
 case 12:case 14:return a->r;case 13:return a->c;
 default:fail("operacao AKTRIX invalida");}return 0;
}

/* AKSTAT / AKRAND / AKPROB. All numeric vector inputs must be finite.
   Long-double intermediates reduce avoidable overflow/cancellation on x86-64. */
static Mat* sci_vec(uint64_t h){Mat*m=mat(h);for(size_t i=0;i<m->r;i++)if(!isfinite(d(m->v[i])))fail("AKSTAT/AKRAND requer valores finitos");return m;}
static uint64_t sci_double(long double x){double y=(double)x;if(!isfinite(y))fail("resultado cientifico nao finito");return bits(y);}
static long double sci_sum(Mat*m){long double s=0,c=0;for(size_t i=0;i<m->r;i++){long double v=d(m->v[i]),t=s+v;c+=fabsl(s)>=fabsl(v)?(s-t)+v:(v-t)+s;s=t;}return s+c;}
static int sci_cmp(const void*a,const void*b){double x=*(const double*)a,y=*(const double*)b;return (x>y)-(x<y);}
static long double sci_quantile(const double*a,size_t n,long double p){long double z=p*(n-1);size_t i=(size_t)z;return i==n-1?a[i]:(long double)a[i]+(z-i)*((long double)a[i+1]-a[i]);}
static uint64_t sci_stat(uint64_t x,uint64_t y,uint64_t op){
 Mat*a=sci_vec(x),*b=NULL;size_t n=a->r;long double s=0,avg=0,ss=0,bb=0,ab=0,bavg=0;
 if(op==1||op==2||op==8||op==14){long double p=0.5L;if(op==8){double q=d(y);if(!isfinite(q)||q<0||q>100)fail("percentil fora de 0..100");p=(long double)q/100;}if(op==14){if(y>4)fail("quartil fora de 0..4");p=(long double)y/4;}double*q=workspace(a);qsort(q,n,sizeof(double),sci_cmp);long double v;
 if(op==2){size_t best=1,run=1;v=q[0];for(size_t i=1;i<n;i++){run=q[i]==q[i-1]?run+1:1;if(run>best){best=run;v=q[i];}}}else v=sci_quantile(q,n,p);free(q);return sci_double(v);}
 if(op==5||op==6){double v=d(a->v[0]);for(size_t i=1;i<n;i++)v=op==5?fmin(v,d(a->v[i])):fmax(v,d(a->v[i]));return bits(v);}
 if(op==12||op==13){for(size_t i=0;i<n;i++){long double v=d(a->v[i]);if(v<=0)fail("media requer valores positivos");s+=op==12?logl(v):1/v;}return sci_double(op==12?expl(s/n):n/s);}
 s=sci_sum(a);avg=s/n;if(op==0)return sci_double(avg);if(op==7)return sci_double(s);
 if(op>=9&&op<=11){b=sci_vec(y);shape(a,b);bavg=sci_sum(b)/n;}
 if((op==15||op==16)&&n<2)fail("amostra requer ao menos 2 valores");
 for(size_t i=0;i<n;i++){long double u=(long double)d(a->v[i])-avg;ss+=u*u;if(b){long double v=(long double)d(b->v[i])-bavg;bb+=v*v;ab+=u*v;}}
 switch(op){case 3:return sci_double(ss/n);case 4:return sci_double(sqrtl(ss/n));case 15:return sci_double(ss/(n-1));case 16:return sci_double(sqrtl(ss/(n-1)));case 9:return sci_double(ab/n);case 10:if(ss==0||bb==0)fail("correlacao indefinida");return sci_double(fmaxl(-1,fminl(1,ab/sqrtl(ss)/sqrtl(bb))));case 11:{if(ss==0)fail("regressao indefinida");long double slope=ab/ss;Mat*m=mat_new(2,1);m->v[0]=sci_double(slope);m->v[1]=sci_double(bavg-slope*avg);return mh(m);}default:fail("operacao AKSTAT invalida");}return 0;
}
/* SplitMix64: reproducible non-cryptographic stream, explicit seed. */
static uint64_t rng_state=0;
static uint64_t sci_random64(void){uint64_t z=(rng_state+=UINT64_C(0x9e3779b97f4a7c15));z=(z^(z>>30))*UINT64_C(0xbf58476d1ce4e5b9);z=(z^(z>>27))*UINT64_C(0x94d049bb133111eb);return z^(z>>31);}
static double sci_u01(void){return (sci_random64()>>11)*0x1p-53;}
static uint64_t sci_bounded(uint64_t span){if(!span)return sci_random64();uint64_t threshold=(0-span)%span,r;do{r=sci_random64();}while(r<threshold);return r%span;}
static uint64_t sci_rand(uint64_t x,uint64_t y,uint64_t op){double a=d(x),b=d(y);switch(op){case 32:rng_state=x;return 0;case 33:return bits(sci_u01());case 34:if((int64_t)x>(int64_t)y)fail("intervalo aleatorio invalido");return x+sci_bounded(y-x+1);case 35:if(!isfinite(a)||!isfinite(b)||a>b)fail("intervalo aleatorio invalido");if(a==b)return bits(a);{double v=(double)((long double)a+((long double)b-a)*sci_u01());return bits(v>=b?nextafter(b,a):v);}case 36:if(!isfinite(a)||!isfinite(b)||b<0)fail("parametros normais invalidos");if(b==0)return bits(a);{double u;do{u=sci_u01();}while(u==0);return sci_double((long double)a+b*sqrtl(-2*logl(u))*cosl(6.283185307179586476925286766559L*sci_u01()));}case 37:{Mat*v=sci_vec(x),*m=mat_new(v->r,1);memcpy(m->v,v->v,v->r*8);for(size_t i=v->r;i>1;i--){size_t j=sci_bounded(i);uint64_t t=m->v[i-1];m->v[i-1]=m->v[j];m->v[j]=t;}return mh(m);}default:fail("operacao AKRAND invalida");}return 0;}
static uint64_t sci_prob(uint64_t x,uint64_t y,uint64_t z,uint64_t op){int64_t n=(int64_t)x,k=(int64_t)y;long double p=d(z),lambda=d(x);uint64_t r=1;
 switch(op){case 64:if(n<0)fail("fatorial requer n >= 0");if(n>20)fail("overflow Int");for(int64_t i=2;i<=n;i++)r*=i;return r;
 case 65:case 66:if(n<0||k<0||k>n)fail("combinatoria requer 0 <= k <= n");if(op==65&&k>n-k)k=n-k;for(int64_t i=0;i<k;i++){unsigned __int128 q=(unsigned __int128)r*(uint64_t)(n-i);if(op==65)q/=i+1;if(q>INT64_MAX)fail("overflow Int");r=(uint64_t)q;}return r;
 case 67:if(n<0||n>1000000||k<0||k>n||!isfinite(p)||p<0||p>1)fail("parametros binomiais invalidos");if(p==0)return bits(k==0);if(p==1)return bits(k==n);return sci_double(expl(lgammal(n+1.L)-lgammal(k+1.L)-lgammal(n-k+1.L)+k*logl(p)+(n-k)*log1pl(-p)));
 case 68:if(!isfinite(lambda)||lambda<0||k<0||k>1000000)fail("parametros Poisson invalidos");if(lambda==0)return bits(k==0);return sci_double(expl(k*logl(lambda)-lambda-lgammal(k+1.L)));
 case 69:{long double a=d(x),mu=d(y),sigma=d(z);if(!isfinite(a)||!isfinite(mu)||!isfinite(sigma)||sigma<=0)fail("parametros Gaussianos invalidos");long double v=(a-mu)/sigma;return sci_double(expl(-v*v/2)/(sqrtl(6.283185307179586476925286766559L)*sigma));}
 default:fail("operacao AKPROB invalida");}return 0;
}
uint64_t ak_sci(uint64_t x,uint64_t y,uint64_t z,uint64_t op){if(op<32)return sci_stat(x,y,op);if(op<64)return sci_rand(x,y,op);return sci_prob(x,y,z,op);}

/* AKCOMPLEX and AKMAG: immutable handles, bounded live allocations. */
#define BIG_BITS 16384u
#define DEC_MAX 4096u
typedef struct { double complex z; } AkComplex;
typedef struct { mpz_t z; } AkBig;
typedef struct { mpq_t q; } AkRat;
static void object_release(void*p);
static void gc_destroy(GcObject*o){
 void*p=(void*)o->base;
 switch(o->kind){case GC_STR:str_bytes-=o->size;break;case GC_LIVE:live_bytes-=o->size;break;case GC_REFS:case GC_MARKED_REFS:case GC_ARRAY:array_bytes-=o->size;break;case GC_LIST:list_free(p);array_bytes-=o->size;break;case GC_MAP:map_free(p);array_bytes-=o->size;break;case GC_LU:case GC_MAT:drop_marks(p);mat_bytes-=o->size;break;case GC_BIG:mpz_clear(((AkBig*)p)->z);adv_count--;break;case GC_RAT:mpq_clear(((AkRat*)p)->q);adv_count--;break;case GC_COMPLEX:adv_count--;break;case GC_OBJECT:object_release(p);break;default:fail("tipo GC invalido");}
 gc_bytes-=o->size;gc_freed++;free(p);
}
static void* adv_alloc(size_t n,unsigned kind){if(adv_count>=ADV_MAX)fail("limite de objetos AKMAG/AKCOMPLEX excedido");void*p=gc_alloc(n,kind);adv_count++;return p;}
static AkComplex* cx(uint64_t h){if(!h)fail("Complex nao inicializado");return (void*)(uintptr_t)h;}
static AkBig* big(uint64_t h){if(!h)fail("BigInt nao inicializado");return (void*)(uintptr_t)h;}
static AkRat* rat(uint64_t h){if(!h)fail("BigRat nao inicializado");return (void*)(uintptr_t)h;}
static uint64_t cxnew(double complex z){if(!isfinite(creal(z))||!isfinite(cimag(z)))fail("resultado Complex nao finito");AkComplex*p=adv_alloc(sizeof *p,GC_COMPLEX);p->z=z;return (uintptr_t)p;}
static AkBig* bnew(void){AkBig*p=adv_alloc(sizeof *p,GC_BIG);mpz_init(p->z);return p;}
static AkRat* qnew(void){AkRat*p=adv_alloc(sizeof *p,GC_RAT);mpq_init(p->q);return p;}
static void zlimit(mpz_srcptr z){if(mpz_sizeinbase(z,2)>BIG_BITS)fail("limite de precisao AKMAG excedido");}
static uint64_t bdone(AkBig*p){zlimit(p->z);return (uintptr_t)p;}
static uint64_t qdone(AkRat*p){if(!mpz_sgn(mpq_denref(p->q)))fail("divisao AKMAG por zero");mpq_canonicalize(p->q);zlimit(mpq_numref(p->q));zlimit(mpq_denref(p->q));return (uintptr_t)p;}
static int intsyntax(const char*s,size_t n){size_t i=0;if(n&&(s[0]=='-'||s[0]=='+'))i++;if(i==n)return 0;for(;i<n;i++)if(s[i]<'0'||s[i]>'9')return 0;return 1;}
static void parsez(mpz_t z,const char*s){size_t n=strlen(s);if(n>5000||!intsyntax(s,n)||mpz_set_str(z,s[0]=='+'?s+1:s,10))fail("literal BigInt invalido ou muito longo");zlimit(z);}
static void parseq(AkRat*p,const char*s){size_t n=strlen(s);if(n>10001||!n)fail("literal BigRat invalido ou muito longo");const char*slash=strchr(s,'/'),*dot=strchr(s,'.');
 if(slash){if(dot||strchr(slash+1,'/')||!intsyntax(s,slash-s)||!intsyntax(slash+1,strlen(slash+1)))fail("literal BigRat invalido");char *a=strndup(s,slash-s);if(!a)fail("memoria insuficiente");parsez(mpq_numref(p->q),a);free(a);parsez(mpq_denref(p->q),slash+1);}
 else if(dot){if(n>5000||strchr(dot+1,'.'))fail("literal BigRat invalido");char buf[5001];size_t j=0,nd=0;for(size_t i=0;i<n;i++){char c=s[i];if(c=='.')continue;if((c=='-'||c=='+')&&i==0){buf[j++]=c;continue;}if(c<'0'||c>'9')fail("literal BigRat invalido");buf[j++]=c;nd++;}if(!nd)fail("literal BigRat invalido");buf[j]=0;parsez(mpq_numref(p->q),buf);mpz_ui_pow_ui(mpq_denref(p->q),10,strlen(dot+1));}
 else parsez(mpq_numref(p->q),s);
}
/* Explicit fixed decimal rounding, ties to even, including negative values. */
static uint64_t decimal(AkRat*p,uint64_t digits){if(digits>DEC_MAX)fail("casas decimais AKMAG entre 0 e 4096");mpz_t a,b,q,r,scale;mpz_inits(a,b,q,r,scale,NULL);mpz_ui_pow_ui(scale,10,digits);mpz_abs(a,mpq_numref(p->q));mpz_mul(a,a,scale);mpz_set(b,mpq_denref(p->q));mpz_tdiv_qr(q,r,a,b);mpz_mul_ui(r,r,2);int cmp=mpz_cmp(r,b);if(cmp>0||(cmp==0&&mpz_odd_p(q)))mpz_add_ui(q,q,1);char* raw=mpz_get_str(NULL,10,q);size_t n=strlen(raw),pad=n<=digits?digits+1-n:0;int neg=mpq_sgn(p->q)<0&&mpz_sgn(q)!=0;size_t m=n+pad+neg+(digits?1:0);char*out=str_alloc(m+1);size_t j=0;if(neg)out[j++]='-';for(size_t i=0;i<n+pad;i++){if(digits&&i==n+pad-digits)out[j++]='.';out[j++]=i<pad?'0':raw[i-pad];}out[j]=0;free(raw);mpz_clears(a,b,q,r,scale,NULL);return (uintptr_t)out;}
static void adv_show(FILE*out,uint64_t h,uint64_t ty){if(!h){if(out==stdout)fail("valor AKMAG/AKCOMPLEX nao inicializado");fputs("<nulo>",out);return;}if(ty==8){double complex z=cx(h)->z;fprintf(out,"(%.17g%+.17gi)",creal(z),cimag(z));}else if(ty==9)mpz_out_str(out,10,big(h)->z);else if(ty==10)mpq_out_str(out,10,rat(h)->q);else fail("tipo AKMAG invalido");}
uint64_t ak_advprint(uint64_t h,uint64_t ty){adv_show(stdout,h,ty);return 0;}
uint64_t ak_adv(uint64_t x,uint64_t y,uint64_t op){
 if(op<32){if(op==0)return cxnew(CMPLX(d(x),d(y)));double complex a=cx(x)->z,b;double v;
 switch(op){case 1:return bits(creal(a));case 2:return bits(cimag(a));case 3:v=cabs(a);if(!isfinite(v))fail("resultado Complex nao finito");return bits(v);case 4:return bits(carg(a));case 5:return cxnew(conj(a));case 6:return cxnew(a+cx(y)->z);case 7:return cxnew(a-cx(y)->z);case 8:return cxnew(a*cx(y)->z);case 9:b=cx(y)->z;if(creal(b)==0&&cimag(b)==0)fail("divisao Complex por zero");return cxnew(a/b);case 10:return cxnew(csqrt(a));case 11:return cxnew(cexp(a));case 12:if(creal(a)==0&&cimag(a)==0)fail("log Complex de zero");return cxnew(clog(a));case 13:return cxnew(csin(a));case 14:return cxnew(ccos(a));case 15:return cxnew(cpow(a,cx(y)->z));default:fail("operacao AKCOMPLEX invalida");}}
 if(op==32){AkBig*p=bnew();parsez(p->z,str(x));return bdone(p);}
 if(op==41){if(x>2000)fail("fatorial AKMAG fora do limite 0 a 2000");AkBig*p=bnew();mpz_fac_ui(p->z,x);return bdone(p);}
 if(op>=33&&op<=40){AkBig*a=big(x);if(op==38){if(y>BIG_BITS)fail("expoente BigInt fora do limite");size_t n=mpz_sizeinbase(a->z,2);if(n>1&&y*(n-1)>=BIG_BITS)fail("limite de precisao AKMAG excedido");AkBig*p=bnew();mpz_pow_ui(p->z,a->z,y);return bdone(p);}AkBig*b=big(y);if(op==40){int v=mpz_cmp(a->z,b->z);return (uint64_t)(int64_t)((v>0)-(v<0));}AkBig*p=bnew();switch(op){case 33:mpz_add(p->z,a->z,b->z);break;case 34:mpz_sub(p->z,a->z,b->z);break;case 35:mpz_mul(p->z,a->z,b->z);break;case 36:case 37:if(!mpz_sgn(b->z))fail("divisao AKMAG por zero");if(op==36)mpz_tdiv_q(p->z,a->z,b->z);else mpz_tdiv_r(p->z,a->z,b->z);break;case 39:mpz_gcd(p->z,a->z,b->z);break;default:fail("operacao BigInt invalida");}return bdone(p);}
 if(op==48){AkRat*p=qnew();parseq(p,str(x));return qdone(p);}
 if(op==49){AkRat*p=qnew();mpq_set_num(p->q,big(x)->z);mpq_set_den(p->q,big(y)->z);return qdone(p);}
 AkRat*a=rat(x);if(op==55)return decimal(a,y);if(op==56||op==57){AkBig*p=bnew();mpz_set(p->z,op==56?mpq_numref(a->q):mpq_denref(a->q));return bdone(p);}AkRat*b=rat(y);if(op==54){int v=mpq_cmp(a->q,b->q);return (uint64_t)(int64_t)((v>0)-(v<0));}AkRat*p=qnew();switch(op){case 50:mpq_add(p->q,a->q,b->q);break;case 51:mpq_sub(p->q,a->q,b->q);break;case 52:mpq_mul(p->q,a->q,b->q);break;case 53:if(!mpq_sgn(b->q))fail("divisao AKMAG por zero");mpq_div(p->q,a->q,b->q);break;default:fail("operacao BigRat invalida");}return qdone(p);
}

// One GC allocation: public Matrix, original Matrix, permutation + parity,
// alignment padding, then the extended-precision packed factors.
typedef struct {
 Mat *original;
 uint64_t *perm,*odd;
 long double *f;
} LuView;

static size_t lu_size(size_t n){
 // The public shape bound also bounds every intermediate size calculation.
 if(!n || n>90 || n*(n+1)>8192)fail("AKSOLVER: dimensao LU invalida");
 size_t prefix=2*sizeof(Mat)+(n*(n+1)+n*n+n+1)*sizeof(uint64_t);
 size_t align=_Alignof(long double);
 return (prefix+align-1)/align*align+n*n*sizeof(long double);
}
static LuView lu_view(Mat*m,size_t bytes){
 size_t n=m->r;
 if(bytes!=lu_size(n) || m->c!=n+1)fail("AKSOLVER: tamanho LU invalido");
 unsigned char*base=(unsigned char*)m;
 Mat*a=(Mat*)(base+sizeof(Mat)+n*(n+1)*sizeof(uint64_t));
 uint64_t*perm=(uint64_t*)((unsigned char*)a+sizeof(Mat)+n*n*sizeof(uint64_t));
 long double*f=(long double*)(base+bytes-n*n*sizeof(long double));
 if((uintptr_t)f%_Alignof(long double) || (uintptr_t)a%_Alignof(Mat) ||
    (unsigned char*)(perm+n+1)>(unsigned char*)f)fail("AKSOLVER: alinhamento LU invalido");
 return (LuView){a,perm,perm+n,f};
}
static double lu_double(long double x){
 if(!isfinite(x) || fabsl(x)>DBL_MAX || (x!=0 && (double)x==0))
  fail("AKSOLVER: LU fora do intervalo Double");
 return (double)x;
}
// Do not infer provenance from user-writable cells or inspect a private tail
// until the collector confirms an exact allocation base, kind and extent.
static LuView lu_checked(Mat*m){
 // Survivors are sorted by gc_mark's collection pass. Only allocations
 // since the last collection can be out of order.
 size_t sorted=gc_count>gc_new?gc_count-gc_new:0;
 GcObject *o=NULL;
 for(size_t i=gc_count;i>sorted;i--){
  if(gc_objects[i-1].base==(uintptr_t)m){o=&gc_objects[i-1];break;}
 }
 if(!o && sorted){
  GcObject key={.base=(uintptr_t)m};
  o=bsearch(&key,gc_objects,sorted,sizeof *gc_objects,gc_compare);
 }
 if(!o || o->kind!=GC_LU || o->size<sizeof(Mat))
  fail("AKSOLVER: fatoracao LU invalida");
 LuView v=lu_view(m,o->size);
 size_t n=m->r;
 for(size_t i=0;i<n;i++){
  if(v.perm[i]>=n || m->v[i*(n+1)+n]!=bits((double)v.perm[i]))
   fail("AKSOLVER: permutacao LU alterada");
  for(size_t j=0;j<n;j++)
   if(m->v[i*(n+1)+j]!=bits(lu_double(v.f[i*n+j])))
    fail("AKSOLVER: fatores LU alterados");
 }
 return v;
}

#ifdef AK_LU_TEST
static size_t lu_factorizations;
#endif
static Mat* lu_factor(const Mat*a){
 square(a);
 size_t n=a->r,bytes=lu_size(n);
 if(bytes>MAT_LIMIT-mat_bytes)fail("limite de memoria AKTRIX excedido");
 Mat*m=gc_alloc(bytes,GC_LU);
 mat_bytes+=bytes;
 m->r=n;m->c=n+1;
 LuView v=lu_view(m,bytes);
 memcpy(v.original,a,sizeof(Mat)+n*n*sizeof(uint64_t));
 long double*f=v.f;
#ifdef AK_LU_TEST
 lu_factorizations++;
#endif
 for(size_t i=0;i<n;i++){
  v.perm[i]=i;
  for(size_t j=0;j<n;j++){
   double x=mg(a,i,j);
   if(!isfinite(x))fail("AKSOLVER: LU requer valores finitos");
   f[i*n+j]=x;
  }
 }
 for(size_t k=0;k<n;k++){
  size_t p=k;
  long double scale=0;
  for(size_t i=0;i<n;i++){
   scale=fmaxl(scale,fabsl(mg(a,i,k)));
   if(i>=k && fabsl(f[i*n+k])>fabsl(f[p*n+k]))p=i;
  }
  long double pivot=f[p*n+k];
  if(pivot==0)fail("AKSOLVER: matriz singular em LU");
  if(fabsl(pivot)<=8*n*DBL_EPSILON*scale)
   fail("AKSOLVER: matriz numericamente singular em LU");
  if(p!=k){
   // Earlier L columns must follow the swap as well.
   for(size_t j=0;j<n;j++){
    long double t=f[p*n+j];f[p*n+j]=f[k*n+j];f[k*n+j]=t;
   }
   uint64_t t=v.perm[k];v.perm[k]=v.perm[p];v.perm[p]=t;
   *v.odd^=1;
  }
  for(size_t i=k+1;i<n;i++){
   long double mult=(f[i*n+k]/=pivot);
   if(mult!=0)for(size_t j=k+1;j<n;j++)f[i*n+j]-=mult*f[k*n+j];
  }
 }
 for(size_t i=0;i<n;i++){
  for(size_t j=0;j<n;j++)ms(m,i,j,lu_double(f[i*n+j]));
  ms(m,i,n,(double)v.perm[i]);
 }
 // Validate the rounded public factors once, never on each solve.
 for(size_t i=0;i<n;i++)for(size_t j=0;j<n;j++){
  long double diff=-mg(a,v.perm[i],j),scale=fabsl(diff);
  for(size_t k=0;k<=i && k<=j;k++){
   long double term=(i==k?1.L:(long double)mg(m,i,k))*mg(m,k,j);
   diff+=term;scale+=fabsl(term);
  }
  if(!isfinite(diff) || !isfinite(scale) || fabsl(diff)>32*n*DBL_EPSILON*scale)
   fail("AKSOLVER: reconstrucao LU imprecisa");
 }
 return m;
}

static Mat* lu_solve(Mat*m,const Mat*b){
 LuView v=lu_checked(m);
 size_t n=m->r;
 if(b->r!=n || b->c!=1)fail("AKSOLVER: dimensoes LU incompativeis");
 long double*x=elimination_workspace(b);
 for(size_t i=0;i<n;i++){
  x[i]=mg(b,v.perm[i],0);
  for(size_t j=0;j<i;j++)x[i]-=v.f[i*n+j]*x[j];
 }
 for(size_t i=n;i-->0;){
  for(size_t j=i+1;j<n;j++)x[i]-=v.f[i*n+j]*x[j];
  x[i]/=v.f[i*n+i];
 }
 check_solution(v.original,b,x);
 Mat*out=mat_new(n,1);
 for(size_t i=0;i<n;i++)ms(out,i,0,(double)x[i]);
 free(x);return out;
}

static double lu_det(Mat*m){
 LuView v=lu_checked(m);
 long double mant=*v.odd?-1:1;
 int exponent=0;
 for(size_t i=0;i<m->r;i++){
  int e,shift;
  mant*=frexpl(v.f[i*m->r+i],&e);
  mant=frexpl(mant,&shift);
  exponent+=e+shift;
 }
 if(exponent>DBL_MAX_EXP || exponent<DBL_MIN_EXP-DBL_MANT_DIG)
  fail("AKSOLVER: determinante fora do intervalo Double");
 return lu_double(ldexpl(mant,exponent));
}

uint64_t ak_luop(uint64_t x,uint64_t y,uint64_t op){
 Mat*a=mat(x);
 switch(op){
 case 19:return mh(lu_factor(a));
 case 20:return mh(lu_solve(a,mat(y)));
 case 21:return bits(lu_det(a));
 default:fail("AKSOLVER: operacao LU invalida");return 0;
 }
}

// Each sweep preserves prev. Before writing next[i], its old value is
// still available for a two-cycle check, even in sequential mode.
typedef enum { SIMULTANEOUS, SEQUENTIAL } Sweep;
typedef struct {
 long double *prev,*next,*reference;
 uint64_t updates;
} Iteration;

static void iteration_add(long double *sum,long double *correction,long double term){
 long double s=*sum,t=s+term;
 *correction+=fabsl(s)>=fabsl(term)?(s-t)+term:(term-t)+s;
 *sum=t;
}

// An isolated homogeneous block needs an absolute target near zero. A
// zero RHS alone does not imply isolation. Traverse the undirected sparsity
// graph once (no permutation), including dependencies in either direction.
static void iteration_scales(Iteration*w,const Mat*a,const Mat*b){
 size_t n=a->r;
 uint8_t queue[n]; // n <= 90
 for(size_t i=0;i<n;i++)w->reference[i]=-1;
 for(size_t root=0;root<n;root++){
  if(w->reference[root]>=0)continue;
  queue[0]=root;w->reference[root]=0;
  size_t count=1;
  int homogeneous=1;
  long double amplitude=0;
  for(size_t head=0;head<count;head++){
   size_t i=queue[head];
   if(mg(b,i,0)!=0)homogeneous=0;
   amplitude=fmaxl(amplitude,fabsl(w->prev[i]));
   for(size_t j=0;j<n;j++){
    if(w->reference[j]<0 && (mg(a,i,j)!=0 || mg(a,j,i)!=0)){
     w->reference[j]=0;
     queue[count++]=j;
    }
   }
  }
  if(!homogeneous)continue;
  // Cap the initial amplitude so a huge X0 never relaxes the target.
  for(size_t k=0;k<count;k++){
   size_t i=queue[k];
   // Diagonal scaling makes the step anchor independent of row width.
   w->reference[i]=fabsl(mg(a,i,i))*fminl(1,amplitude);
  }
 }
}

// Evaluate the actual Double result without changing the iteration buffers.
static int iteration_accept(const Iteration*w,const Mat*a,const Mat*b,long double tol,int small_step){
 size_t n=a->r;
 int ok=1;
 for(size_t i=0;i<n;i++){
  long double rhs=mg(b,i,0),sum=-rhs,corr=0,scale=fabsl(rhs);
  for(size_t j=0;j<n;j++){
   long double x=(double)w->prev[j],c=mg(a,i,j),term=c*x;
   iteration_add(&sum,&corr,term);
   scale+=fabsl(term);
  }
  if(scale<w->reference[i])scale=w->reference[i];
  // Recover product roundoff before claiming exact cancellation or
  // accepting a tolerance close to the precision of the accumulator.
  if(scale && (sum+corr==0 || tol<64*n*LDBL_EPSILON)){
   for(size_t j=0;j<n;j++){
    long double x=(double)w->prev[j],c=mg(a,i,j);
    iteration_add(&sum,&corr,fmal(c,x,-(c*x)));
   }
  }
  long double residual=fabsl(sum+corr);
  if(!isfinite(residual) || !isfinite(scale) ||
     (residual!=0 && (!small_step || !scale || residual/scale>tol)))ok=0;
 }
 return ok;
}

#define ITER_ERROR(reason) (mode==SEQUENTIAL ? "AKSOLVER: Gauss-Seidel " reason : "AKSOLVER: Jacobi " reason)
static const char* iterate_system(Iteration*w,const Mat*a,const Mat*b,const Mat*x0,
                                  double tol,uint64_t limit,Sweep mode){
 size_t n=a->r;
 w->updates=0;
 for(size_t i=0;i<n;i++){
  long double scale=0;
  for(size_t j=0;j<n;j++){
   double c=mg(a,i,j);
   if(!isfinite(c))return ITER_ERROR("requer coeficientes finitos");
   scale=fmaxl(scale,fabsl(c));
  }
  long double diag=mg(a,i,i);
  if(diag==0)return ITER_ERROR("diagonal nula");
  if(fabsl(diag)<=8*n*DBL_EPSILON*scale)return ITER_ERROR("diagonal numericamente insegura");
  if(!isfinite(mg(b,i,0)) || !isfinite(mg(x0,i,0)))return ITER_ERROR("requer vetores finitos");
  w->prev[i]=mg(x0,i,0);
 }
 iteration_scales(w,a,b);
 if(iteration_accept(w,a,b,tol,1))return NULL;
 while(w->updates<limit){
  int same=1,cycle=w->updates!=0;
  int small_step=1;
  for(size_t i=0;i<n;i++){
   long double sum=mg(b,i,0),corr=0;
   const long double *left=mode==SEQUENTIAL?w->next:w->prev;
   for(size_t j=0;j<i;j++)
    iteration_add(&sum,&corr,-mg(a,i,j)*left[j]);
   for(size_t j=i+1;j<n;j++)
    iteration_add(&sum,&corr,-mg(a,i,j)*w->prev[j]);
   long double v=(sum+corr)/mg(a,i,i);
   if(!isfinite(v) || fabsl(v)>DBL_MAX)return ITER_ERROR("overflow ou divergencia");
   if((v!=0 && (double)v==0) || (v==0 && sum+corr!=0))return ITER_ERROR("underflow");
   if(v!=w->prev[i])same=0;
   if(cycle && v!=w->next[i])cycle=0;
   w->next[i]=v;
   long double x=(double)v,y=(double)w->prev[i];
   // A local fixed scale avoids both masking by another block and a
   // constant relative step when an independent block decays to zero.
   long double rhs=fabsl(mg(b,i,0));
   long double anchor=(rhs?rhs:w->reference[i])/fabsl(mg(a,i,i));
   long double norm=fmaxl(anchor,fmaxl(fabsl(x),fabsl(y)));
   if(norm && fabsl(x-y)/norm>tol)small_step=0;
  }
  long double *tmp=w->prev;w->prev=w->next;w->next=tmp;
  w->updates++;
  if(iteration_accept(w,a,b,tol,small_step))return NULL;
  if(same)return ITER_ERROR("estagnacao sem convergencia");
  if(cycle)return ITER_ERROR("oscilacao de periodo dois");
 }
 return ITER_ERROR("sem convergencia em MaxIter");
}

#ifdef AK_JACOBI_TEST
static uint64_t jacobi_updates,gaussseidel_updates;
// Keep the original white-box Jacobi tests on the simultaneous path.
typedef Iteration Jacobi;
static const char* jacobi_iterate(Jacobi*w,const Mat*a,const Mat*b,const Mat*x0,
                                  double tol,uint64_t limit){
 return iterate_system(w,a,b,x0,tol,limit,SIMULTANEOUS);
}
#endif
static uint64_t solve_iterative(uint64_t ah,uint64_t bh,uint64_t xh,uint64_t tolerance,int64_t limit,Sweep mode){
 const Mat*a=mat(ah),*b=mat(bh),*x0=mat(xh);
 square(a);
 size_t n=a->r;
 if(b->r!=n || x0->r!=n || b->c!=1 || x0->c!=1)fail(mode==SEQUENTIAL?"AKSOLVER: dimensoes Gauss-Seidel incompativeis":"AKSOLVER: dimensoes Jacobi incompativeis");
 double tol=d(tolerance);
 if(!isfinite(tol) || tol<=0)fail(ITER_ERROR("requer tolerancia positiva finita"));
 if(limit<=0)fail(ITER_ERROR("requer MaxIter positivo"));
 // Include the temporary component queue in the workspace budget.
 size_t bytes=3*n*sizeof(long double)+n*sizeof(uint8_t);
 if(bytes>MAT_LIMIT-mat_bytes || sizeof(Mat)+n*sizeof(uint64_t)>MAT_LIMIT-mat_bytes-bytes)
  fail(mode==SEQUENTIAL?"limite de memoria Gauss-Seidel excedido":"limite de memoria Jacobi excedido");
 long double scratch[3*n];
 Iteration work={scratch,scratch+n,scratch+2*n,0};
 const char*error=iterate_system(&work,a,b,x0,tol,(uint64_t)limit,mode);
#ifdef AK_JACOBI_TEST
 if(mode==SEQUENTIAL)gaussseidel_updates=work.updates;
 else jacobi_updates=work.updates;
#endif
 if(error)fail(error);
 Mat*out=mat_new(n,1);
 for(size_t i=0;i<n;i++)ms(out,i,0,(double)work.prev[i]);
 return mh(out);
}
#undef ITER_ERROR

uint64_t ak_jacobi(uint64_t a,uint64_t b,uint64_t x,uint64_t tol,int64_t limit){
 return solve_iterative(a,b,x,tol,limit,SIMULTANEOUS);
}

uint64_t ak_gaussseidel(uint64_t a,uint64_t b,uint64_t x,uint64_t tol,int64_t limit){
 return solve_iterative(a,b,x,tol,limit,SEQUENTIAL);
}

// Newton systems. Only the isolated input and the callback result are
// visible to akdLang. All work arrays belong to the current numerical frame.
typedef struct {
 size_t n,bytes,updates,samples,jacobians,solves;
 FluxFn fn;
 int pending_loss;
 int perturbation; // signed one-based column, zero outside a Jacobian sample
 long double data[];
} NewtonSystem;
static NewtonSystem *system_frames[NUMERICAL_DEPTH];

static void system_release(unsigned slot){
 NewtonSystem*w=system_frames[slot];
 if(w){
  mat_bytes-=w->bytes;
  free(w);
  system_frames[slot]=NULL;
  system_inputs[slot]=0;
 }
}
static void system_cleanup(void){
 for(unsigned i=NUMERICAL_DEPTH;i-->0;){
  NewtonSystem*w=system_frames[i];
  if(w && w->perturbation)
   fprintf(stderr,"AKSOLVER: Jacobiana coluna %d, perturbacao %c\n",
           abs(w->perturbation)-1,w->perturbation>0?'+':'-');
  system_release(i);
 }
}

#ifdef AK_SYSTEM_TEST
static size_t system_counts[5];
#endif
#ifndef SYSTEM_EVENT
#define SYSTEM_EVENT(event) ((void)0)
#endif

static void system_sample(NewtonSystem*w,const long double*x,long double*f){
 if(--flux_budget<0)fail("AKSOLVER: limite de avaliacoes");
 SYSTEM_EVENT(sample_start);
 size_t n=w->n;
 Mat*arg=mat_new(n,1);
 for(size_t i=0;i<n;i++)ms(arg,i,0,(double)x[i]);
 unsigned slot=flux_depth-1;
 system_inputs[slot]=mh(arg);
 int underflow,marked;
 uint64_t h=numerical_invoke(w->fn,mh(arg),&underflow,1,&marked);
 // No collection between return and the private copy. Never dereference
 // a callback result before checking its allocation and exact shape.
 size_t k=gc_count;
 while(k && gc_objects[k-1].base!=h)k--;
 if(!k || gc_objects[k-1].kind!=GC_MAT || gc_objects[k-1].size!=sizeof(Mat)+n*sizeof(uint64_t))
  fail("AKSOLVER: retorno Vector invalido ou dimensao incorreta");
 Mat*result=mat(h);
 if(result->r!=n || result->c!=1)fail("AKSOLVER: dimensao incorreta no callback");
 for(size_t i=0;i<n;i++){
  if(arg->v[i]!=bits((double)x[i]))fail("AKSOLVER: callback alterou a entrada");
  double y=mg(result,i,0);
  if(!isfinite(y))fail("AKSOLVER: componente nao finita no callback");
  if(marked || flagged(marks(result),i) || (underflow && y==0)){
   if(w->perturbation && fpclassify(y)==FP_SUBNORMAL)w->pending_loss=ak_lost=1;
   else fail("AKSOLVER: possivel underflow no callback");
  }
  f[i]=y;
 }
 system_inputs[slot]=0;
 w->samples++;
 SYSTEM_EVENT(sample_end);
}

static void system_jacobian(NewtonSystem*w,long double*x,const long double*f,
                            long double*j,long double*scale,long double*plus,long double*minus){
 size_t n=w->n;
 const long double factor=cbrtl(DBL_EPSILON);
 SYSTEM_EVENT(jac_start);
 for(size_t col=0;col<n;col++){
  double center=(double)x[col];
  long double step=factor*fmaxl(1,fabsl(center));
  if(step>DBL_MAX-fabsl(center))fail("AKSOLVER: perturbacao fora do intervalo Double");
  double hi=(double)(center+step),lo=(double)(center-step);
  if(hi==center)hi=nextafter(center,INFINITY);
  if(lo==center)lo=nextafter(center,-INFINITY);
  if(!(lo<center && center<hi) || !isfinite(lo) || !isfinite(hi))
   fail("AKSOLVER: perturbacoes indistinguiveis");
  // Use distances after conversion to the Double callback ABI.
  long double a=(long double)center-lo,b=(long double)hi-center;
  w->perturbation=(int)col+1;
  x[col]=hi;system_sample(w,x,plus);
  w->perturbation=-w->perturbation;
  x[col]=lo;system_sample(w,x,minus);
  w->perturbation=0;
  x[col]=center;
  scale[col]=0;
  for(size_t i=0;i<n;i++){
   long double left=(f[i]-minus[i])/a,right=(plus[i]-f[i])/b;
   long double v=a==b?(plus[i]-minus[i])/(a+b):
                  (b/(a+b))*left+(a/(a+b))*right;
   if(!isfinite(v))fail("AKSOLVER: derivada nao finita");
   j[i*n+col]=v;
   scale[col]=fmaxl(scale[col],fabsl(v));
  }
  if(!scale[col])fail("AKSOLVER: Jacobiana singular ou diferencas sem resolucao");
 }
 w->jacobians++;
 SYSTEM_EVENT(jac_end);
}

static long double system_norm(const long double*f,size_t n){
 long double norm=0;
 for(size_t i=0;i<n;i++)norm=fmaxl(norm,fabsl(f[i]));
 return norm;
}

/* TRY. The function of the program keeps a Catch in its frame and the innermost
   one is in ak_catcher. An error of the language goes back to it with the stack
   and the registers of that moment, so no C function in between returns. What
   those functions changed is undone here: the methods in progress, the memory
   that they borrowed and the List that they were sorting. */
typedef struct Catch {
 struct Catch*outer;
 uint64_t resume,rsp,registers[6]; // written by the generated code and by ak_try
 SampleScope*scope;
 void*borrowed;
 uint64_t depth;
 int tracked,mark;
} Catch;
_Static_assert(sizeof(Catch)==13*8,"Catch");
Catch*ak_catcher;
static struct { const char*message,*code; uint64_t line; } caught;
static void library_undo(const Catch*c);
void ak_try_enter(Catch*c);
__asm__(".text\n.globl ak_try\nak_try:\n mov %rbx,24(%rdi)\n mov %rbp,32(%rdi)\n mov %r12,40(%rdi)\n mov %r13,48(%rdi)\n mov %r14,56(%rdi)\n mov %r15,64(%rdi)\n jmp ak_try_enter\n"
 ".globl ak_try_resume\nak_try_resume:\n mov 24(%rdi),%rbx\n mov 32(%rdi),%rbp\n mov 40(%rdi),%r12\n mov 48(%rdi),%r13\n mov 56(%rdi),%r14\n mov 64(%rdi),%r15\n mov 16(%rdi),%rsp\n jmp *8(%rdi)\n");
_Noreturn void ak_try_resume(const Catch*c);
static _Noreturn void go_back(const char*message,const char*code){
 const Catch*c=ak_catcher;
 ak_catcher=c->outer;
 caught.message=message;caught.code=code;caught.line=ak_line;
 while(flux_depth>c->depth){--flux_depth;flux_mark[flux_depth]=NULL;system_release(flux_depth);}
 library_undo(c);
 // The error may be a consequence of any loss on the way.
 if(fetestexcept(FE_UNDERFLOW))ak_lost=1;
 while(sample_scope!=c->scope){sample_scope=sample_scope->parent;if(sample_scope)ak_lost|=sample_scope->lost;}
 ak_try_resume(c);
}
static _Noreturn void language_error(const char*s){
 if(!ak_catcher)fail(s);
 const CatalogMessage*m=catalog_find(runtime_messages,sizeof runtime_messages/sizeof*runtime_messages,s);
 go_back(tr(s),m->id);
}
static _Noreturn void language_error_of(const char*s,const char*part){
 char text[640];
 snprintf(text,sizeof text,tr(s),part);
 if(!ak_catcher)stop(text);
 const CatalogMessage*m=catalog_find(runtime_messages,sizeof runtime_messages/sizeof*runtime_messages,s);
 go_back(str(str_copy(text,strlen(text))),m->id);
}
// The text of the program is never translated and has no code.
_Noreturn void ak_throw(uint64_t message){
 if(!ak_catcher)stop(str(message));
 go_back(str(message),"");
}
// Nothing is allocated between the error and this call, at the start of CATCH.
void ak_caught(uint64_t*error){
 // The error may exist only because of a loss that no mark would tell.
 if(sample_scope && sample_scope->protected && ak_lost)ak_guard();
 error[0]=(uintptr_t)caught.message;error[1]=caught.line;error[2]=(uintptr_t)caught.code;
}

uint64_t ak_newtonsystem(FluxFn fn,uint64_t xh,uint64_t tolerance,int64_t limit){
 NumericalFlags saved=numerical_flags();
 Mat*start=mat(xh);
 size_t n=start->r;
 if(!n || n>90 || start->c!=1)fail("AKSOLVER: dimensao de X0 deve estar entre 1 e 90");
 double tol=d(tolerance);
 if(!isfinite(tol) || tol<=0)fail("AKSOLVER: tolerancia positiva finita obrigatoria");
 if(limit<=0)fail("AKSOLVER: MaxIter deve ser positivo");
 numerical_enter(1);
 size_t bytes=sizeof(NewtonSystem)+(2*n*n+8*n)*sizeof(long double);
 if(bytes>MAT_LIMIT-mat_bytes)fail("AKSOLVER: memoria insuficiente para Newton");
 NewtonSystem*w=calloc(1,bytes);
 if(!w)fail("AKSOLVER: memoria insuficiente para Newton");
 system_frames[flux_depth-1]=w;
 mat_bytes+=bytes;
 w->n=n;w->bytes=bytes;w->fn=fn;
 // Two n by n matrices followed by eight n-vectors, all in one allocation.
 long double *j=w->data,*work=j+n*n,*x=work+n*n,*old=x+n,*f=old+n;
 long double *plus=f+n,*minus=plus+n,*delta=minus+n,*rhs=delta+n,*scale=rhs+n;
 for(size_t i=0;i<n;i++){
  x[i]=mg(start,i,0);
  if(!isfinite(x[i]))fail("AKSOLVER: X0 nao finito");
 }
 system_sample(w,x,f);
 int accepted=system_norm(f,n)<=tol;
 while(!accepted && w->updates<(uint64_t)limit){
  system_jacobian(w,x,f,j,scale,plus,minus);
  SYSTEM_EVENT(solve_start);
  memcpy(work,j,n*n*sizeof *work);
  for(size_t i=0;i<n;i++)delta[i]=-f[i];
  if(solve_pivoted(n,work,delta,rhs,scale))
   fail("AKSOLVER: Jacobiana singular ou numericamente insegura");
  w->solves++;
  for(size_t i=0;i<n;i++){
   long double r=f[i],corr=0,s=fabsl(r);
   for(size_t k=0;k<n;k++){
    long double term=j[i*n+k]*delta[k];
    iteration_add(&r,&corr,term);s+=fabsl(term);
   }
   if(!isfinite(r+corr) || !isfinite(s) || fabsl(r+corr)>32*n*DBL_EPSILON*s)
    fail("AKSOLVER: residuo excessivo na resolucao da Jacobiana");
  }
  SYSTEM_EVENT(solve_end);
  if(w->pending_loss){
   // Preserve the actual overflow diagnostic without committing the step.
   for(size_t i=0;i<n;i++){
    long double v=x[i]+delta[i];
    if(!isfinite(v) || fabsl(v)>DBL_MAX)fail("AKSOLVER: overflow na atualizacao de Newton");
   }
   fail("AKSOLVER: possivel underflow no callback");
  }
  int same=1,cycle=w->updates>0;
  long double change=0;
  for(size_t i=0;i<n;i++){
   long double v=x[i]+delta[i];
   if(!isfinite(v) || fabsl(v)>DBL_MAX)fail("AKSOLVER: overflow na atualizacao de Newton");
   double y=(double)v;
   if(y==0 && v!=0)fail("AKSOLVER: underflow na atualizacao de Newton");
   change=fmaxl(change,fabsl(y-x[i])/fmaxl(1,fmaxl(fabsl(y),fabsl(x[i]))));
   if(y!=x[i])same=0;
   if(cycle && y!=old[i])cycle=0;
   old[i]=x[i];x[i]=y;
  }
  w->updates++;
  system_sample(w,x,f);
  long double residual=system_norm(f,n);
  accepted=residual==0 || (residual<=tol && change<=tol);
  if(!accepted && same)fail("AKSOLVER: Newton estagnacao sem convergencia");
  if(!accepted && cycle)fail("AKSOLVER: Newton oscilacao de periodo dois");
 }
 if(!accepted)fail("AKSOLVER: Newton sem convergencia em MaxIter");
 Mat*out=mat_new(n,1);
 for(size_t i=0;i<n;i++)ms(out,i,0,(double)x[i]);
#ifdef AK_SYSTEM_TEST
 system_counts[0]=w->updates;system_counts[1]=w->samples;
 system_counts[2]=w->jacobians;system_counts[3]=w->solves;system_counts[4]=bytes;
#endif
 system_release(--flux_depth);
 return numerical_return(saved,mh(out));
}

// The AOT caller passes the same argument registers as the ordinary ABI.
// Materialize the result before sampling fenv, even at -O2. The compiler
// merges RDX with the operand tags, including when the result is nonzero.
TaggedResult ak_math_tagged(uint64_t x,uint64_t y,uint64_t op){
 OriginScope s;origin_begin(&s);
 volatile uint64_t value=ak_math(x,y,op);
 return origin_end(&s,value);
}
TaggedResult ak_binary_tagged(uint64_t x,uint64_t y,uint64_t op,uint64_t type){
 OriginScope s;origin_begin(&s);
 volatile uint64_t value=ak_binary(x,y,op,type);
 return origin_end(&s,value);
}
TaggedResult ak_convert_tagged(uint64_t x,uint64_t from,uint64_t to){
 OriginScope s;origin_begin(&s);
 volatile uint64_t value=ak_convert(x,from,to);
 return origin_end(&s,value);
}
TaggedResult ak_adv_tagged(uint64_t x,uint64_t y,uint64_t op){
 OriginScope s;origin_begin(&s);
 volatile uint64_t value=ak_adv(x,y,op);
 return origin_end(&s,value);
}

// Native kernels do not expose the exact cell responsible for an event.
// Attach the loss to every output component, not to a transient handle.
static TaggedResult mark_output(TaggedResult out){
 Mat *m=mat(out.value);
 for(size_t i=0;i<m->r*m->c;i++)mark_cell(m,i,1);
 out.marked=0;
 return out;
}
TaggedResult ak_sci_tagged(uint64_t x,uint64_t y,uint64_t z,uint64_t op){
 OriginScope s;origin_begin(&s);
 volatile uint64_t value=ak_sci(x,y,z,op);
 TaggedResult out=origin_end(&s,value);
 if(out.marked && (op==11 || op==37))return mark_output(out);
 return out;
}

// Native operations with an explicit dependency policy. Dense solvers and
// private LU factors cannot safely consume a suspect pivot or RHS.
TaggedResult ak_mat_tagged(uint64_t x,uint64_t y,uint64_t op){
 Mat *a=op==6?NULL:mat(x);
 Mat *b=(op<=2 || op==8 || op==9 || op==10 || op==15 || op==16 || op==20)?mat(y):NULL;
 CellMarks *l=marks(a),*r=marks(b);
 if((op==3 || op==4 || op==8 || op>=15) && (any_mark(a)||any_mark(b)))ak_guard();
 OriginScope s;origin_begin(&s);
 volatile uint64_t h=op>=19?ak_luop(x,y,op):ak_matop(x,y,op);
 TaggedResult out=origin_end(&s,h);
 if(out.marked){
  // LU has a private representation independent of the visible cells.
  if(op==19)ak_guard();
  if(op==3 || op==7 || op==9 || op==11 || op==18 || op==21)return out;
  return mark_output(out);
 }
 if(!l && !r)return out;
 if(op==7){
  for(size_t i=0;i<a->r;i++)if(flagged(l,i*a->c+i))out.marked=1;
 }else if(op==9 || op==11){
  out.marked=any_mark(a)||any_mark(b);
 }else if(op<=2 || op==5 || op==10){
  Mat *m=mat(h);
  for(size_t i=0;i<m->r;i++)for(size_t j=0;j<m->c;j++){
   size_t k=i*m->c+j;
   int u=0;
   if(!op){
    for(size_t t=0;t<a->c;t++)
     if(flagged(l,i*a->c+t)||flagged(r,t*b->c+j)){u=1;break;}
   }else if(op==5)u=flagged(l,j*a->c+i);
   else if(op==10){
    for(size_t t=0;t<3;t++)if(t!=i && (flagged(l,t)||flagged(r,t)))u=1;
   }else u=flagged(l,k)||flagged(r,k);
   if(u)mark_cell(m,k,1);
  }
 }
 return out;
}

// AKFLUX. The sum of four products can cancel beyond long double precision.
// Grow a nonoverlapping expansion using TwoSum and exact product residuals.
// At most six products (including the subnormal check) need twelve slots.
// The native x86-64 extended exponent range covers products of two binary64s.
_Static_assert(LDBL_MAX_EXP >= 2100 && LDBL_MIN_EXP <= -2200 && LDBL_MANT_DIG >= 64,
               "INTERPLIN requires extended precision");
typedef struct { long double v[12]; unsigned n; } InterpSum;
static void interp_add(InterpSum *s,long double a){
 unsigned n=0;
 for(unsigned i=0;i<s->n;i++){
  long double b=s->v[i],sum=a+b,z=sum-a;
  long double error=(a-(sum-z))+(b-z);
  if(error!=0)s->v[n++]=error;
  a=sum;
 }
 if(a!=0)s->v[n++]=a;
 s->n=n;
}
static void interp_product(InterpSum *s,long double a,long double b){
 long double p=a*b;
 interp_add(s,fmal(a,b,-p));
 interp_add(s,p);
}
static InterpSum interp_numerator(long double a,long double b,long double q,
                                  long double l,long double r){
 InterpSum s={0};
 interp_product(&s,b,l);
 interp_product(&s,-q,l);
 interp_product(&s,q,r);
 interp_product(&s,-a,r);
 return s;
}
// Sign of the exact interpolant minus z. The denominator b-a is positive.
// z can also be a binary64 midpoint (at most 54 significant bits).
static int interp_compare(long double a,long double b,long double q,
                          long double l,long double r,long double z){
 InterpSum s=interp_numerator(a,b,q,l,r);
 interp_product(&s,-b,z);
 interp_product(&s,a,z);
 if(!s.n)return 0;
 return s.v[s.n-1]>0?1:-1;
}
static TaggedResult interp_value(long double a,long double b,long double q,
                                 long double l,long double r,unsigned mark){
 if(l==r)return (TaggedResult){bits(l),mark};
 long double num;
 if((l<0 && r>0)||(l>0 && r<0)){
  InterpSum s=interp_numerator(a,b,q,l,r);
  num=0;
  for(unsigned i=0;i<s.n;i++)num+=s.v[i];
 }else{
  // Form each distance independently. 1-t can round to zero at an endpoint.
  num=(b-q)*l+(q-a)*r;
 }
 long double value=num/(b-a);
 if(value<fminl(l,r))value=fminl(l,r);
 if(value>fmaxl(l,r))value=fmaxl(l,r);
 double y=(double)value;
 if(value!=y){
  // Independent weights can round in opposite directions on successive
  // queries. Resolve ambiguous binary64 rounding against the exact line.
  // The ordinary path has five rounding steps. For opposite signs the
  // exact expansion has at most eight terms before summation and division.
  // 32 extended epsilons enclose both errors, well below half a double ULP.
  int direction=value>y?1:-1;
  double other=nextafter(y,direction>0?INFINITY:-INFINITY);
  long double midpoint=((long double)y+other)*0.5L;
  if(fabsl(value-midpoint)<=32*LDBL_EPSILON*fabsl(value)){
   int side=interp_compare(a,b,q,l,r,midpoint);
   if(side==direction || (!side && (bits(y)&1)))y=other;
  }
 }
 // Test the final candidate even if the extended quotient looked exact.
 if(fabs(y)<=DBL_MIN && interp_compare(a,b,q,l,r,y))mark=1;
 return (TaggedResult){bits(y),mark};
}

TaggedResult ak_interplin_tagged(uint64_t hx,uint64_t hy,uint64_t hq){
 Mat *x=mat(hx),*y=mat(hy);
 size_t n=x->r;
 double q=d(hq);
 if(n!=y->r || x->c!=1 || y->c!=1)fail("AKFLUX: dimensoes incompativeis");
 if(n<2)fail("AKFLUX: minimo de dois pontos");
 if(!isfinite(q))fail("AKFLUX: consulta requer valor finito");
 // Every abscissa participates in validation and interval selection.
 if(any_mark(x))ak_guard();
 for(size_t i=0;i<n;i++){
  if(!isfinite(d(x->v[i])) || !isfinite(d(y->v[i])))fail("AKFLUX: dados devem ser finitos");
  if(i && d(x->v[i])<=d(x->v[i-1]))fail("AKFLUX: X deve ser estritamente crescente");
 }
 size_t lo=0,hi=n-1;
 if(q<d(x->v[lo]) || q>d(x->v[hi]))fail("AKFLUX: consulta fora do intervalo");
 while(hi-lo>1){
  size_t mid=lo+(hi-lo)/2;
  if(d(x->v[mid])<=q)lo=mid;else hi=mid;
 }
 CellMarks *m=marks(y);
 if(q==d(x->v[lo]))return (TaggedResult){y->v[lo],!!flagged(m,lo)};
 if(q==d(x->v[hi]))return (TaggedResult){y->v[hi],!!flagged(m,hi)};
 NumericalFlags saved=numerical_flags();
 TaggedResult result=interp_value(d(x->v[lo]),d(x->v[hi]),q,d(y->v[lo]),d(y->v[hi]),
                                  flagged(m,lo)||flagged(m,hi));
 result.value=numerical_return(saved,result.value);
 return result;
}
uint64_t ak_interplin(uint64_t x,uint64_t y,uint64_t q){
 TaggedResult out=ak_interplin_tagged(x,y,q);
 if(out.marked)fail("AKFLUX: underflow na interpolacao");
 return out.value;
}

// AKFLUX polynomial interpolation. Fixed workspace, no persistent weights.
// GCC's binary128 operators are provided by libgcc on the native target.
typedef __float128 LagReal;
typedef struct { LagReal m; int e; } LagTerm;
typedef struct { LagReal sum,correction,absolute; } LagSum;
enum { LAG_MAX=256, LAG_BITS=65536 };
_Static_assert(sizeof(LagTerm)*LAG_MAX<=8192,"Lagrange workspace");
static LagReal lag_abs(LagReal x){return x<0?-x:x;}
static void lag_add(LagSum *s,LagReal x){
 LagReal t=s->sum+x;
 s->correction+=lag_abs(s->sum)>=lag_abs(x)?(s->sum-t)+x:(x-t)+s->sum;
 s->sum=t;
 s->absolute+=lag_abs(x);
}

// Represent the reciprocal product including q-x_i. Extract only a
// power of two in extended precision; do not truncate the difference.
static void lag_factor(LagTerm *t,LagReal difference){
 int e;
 frexpl((long double)difference,&e);
 t->m*=difference*(LagReal)ldexpl(1,-e);
 t->e+=e;
 if(lag_abs(t->m)<0.5Q){t->m*=2;t->e--;}
}

// False requests exact recovery. Never drop a small term to fit the scale.
static int lag_fast(Mat *x,Mat *y,double q,double *out){
 LagTerm terms[LAG_MAX];
 int top=INT_MIN;
 for(size_t i=0;i<x->r;i++){
  LagReal a=d(x->v[i]);
  LagTerm product={1,0};
  for(size_t j=0;j<x->r;j++)if(j!=i)
   lag_factor(&product,a-(LagReal)d(x->v[j]));
  lag_factor(&product,(LagReal)q-a);
  terms[i]=(LagTerm){1/product.m,-product.e};
  if(terms[i].e>top)top=terms[i].e;
 }
 LagSum num={0},den={0};
 for(size_t i=0;i<x->r;i++){
  int shift=terms[i].e-top;
  if(shift < -8000)return 0;
  LagReal t=terms[i].m*(LagReal)ldexpl(1,shift);
  lag_add(&den,t);
  lag_add(&num,t*(LagReal)d(y->v[i]));
 }
 LagReal D=den.sum+den.correction,N=num.sum+num.correction;
 // Conservative forward error envelope. Each term takes <=2n+2
 // rounded operations, followed by compensated summation. The ratio
 // den.absolute/abs(D) is the local Lebesgue function estimate.
 LagReal eps=64*0x1p-112Q*x->r;
 LagReal lower=lag_abs(D)-eps*den.absolute;
 if(lower<=0)return 0;
 LagReal v=N/D;
 LagReal radius=eps*(num.absolute+lag_abs(v)*den.absolute)/lower;
 if(lag_abs(v)<=DBL_MIN+radius || lag_abs(v)+radius>DBL_MAX)return 0;
 double lo=(double)(v-radius),hi=(double)(v+radius);
 if(lo!=hi || fabs(lo)<=DBL_MIN)return 0;
 *out=lo;
 return 1;
}

static size_t lag_size(mpq_srcptr q){
 size_t a=mpz_sizeinbase(mpq_numref(q),2),b=mpz_sizeinbase(mpq_denref(q),2);
 return a>b?a:b;
}

// mpq_get_d truncates toward zero. Compare the exact magnitude with
// the midpoint and choose the even significand when the distances tie.
static int lag_round(mpq_ptr v,mpq_ptr a,mpq_ptr b,TaggedResult *out){
 int negative=mpq_sgn(v)<0;
 mpq_abs(v,v);
 mpq_set_d(a,DBL_MAX);
 if(mpq_cmp(v,a)>0)return 1;
 double z=mpq_get_d(v);
 mpq_set_d(a,z);
 if(mpq_cmp(v,a)!=0){
  double next=nextafter(z,INFINITY);
  mpq_set_d(b,next);
  mpq_add(a,a,b);
  mpq_div_2exp(a,a,1);
  int side=mpq_cmp(v,a);
  if(side>0 || (side==0 && (bits(z)&1)))z=next;
  if(z<=DBL_MIN)out->marked=1;
 }
 out->value=bits(negative?-z:z);
 return 0;
}

// Streaming rational basis evaluation. A factor made from differences
// of binary64s has at most 2099 bits per component in units of 2^-1074.
// Refuse products or sums whose preflight bound exceeds LAG_BITS.
static int lag_exact(Mat *x,Mat *y,double q,TaggedResult *out){
 mpq_t sum,term,xi,xj,query,a,b;
 mpq_inits(sum,term,xi,xj,query,a,b,NULL);
 mpq_set_d(query,q);
 int status=2;
 for(size_t i=0;i<x->r;i++){
  mpq_set_d(term,d(y->v[i]));
  if(!mpq_sgn(term))continue;
  mpq_set_d(xi,d(x->v[i]));
  for(size_t j=0;j<x->r;j++)if(i!=j){
   mpq_set_d(xj,d(x->v[j]));
   mpq_sub(a,query,xj);
   mpq_sub(b,xi,xj);
   mpq_div(a,a,b);
   if(lag_size(term)+lag_size(a)>LAG_BITS)goto done;
   mpq_mul(term,term,a);
  }
  if(lag_size(sum)+lag_size(term)+1>LAG_BITS)goto done;
  mpq_add(sum,sum,term);
 }
 status=lag_round(sum,a,b,out);
done:
 mpq_clears(sum,term,xi,xj,query,a,b,NULL);
 return status;
}

TaggedResult ak_lagrange_tagged(uint64_t hx,uint64_t hy,uint64_t hq){
 Mat *x=mat(hx),*y=mat(hy);
 size_t n=x->r;
 if(n!=y->r || x->c!=1 || y->c!=1)fail("AKFLUX: dimensoes incompativeis");
 if(n<2)fail("AKFLUX: minimo de dois pontos");
 if(n>LAG_MAX)fail("AKFLUX: limite de pontos de Lagrange excedido");
 if(n==2)return ak_interplin_tagged(hx,hy,hq);
 if(any_mark(x))ak_guard();
 double q=d(hq);
 if(!isfinite(q))fail("AKFLUX: consulta requer valor finito");
 size_t node=n;
 int constant=1;
 for(size_t i=0;i<n;i++){
  double v=d(x->v[i]);
  if(!isfinite(v)||!isfinite(d(y->v[i])))fail("AKFLUX: dados devem ser finitos");
  if(i && v==d(x->v[i-1]))fail("AKFLUX: nos repetidos em Lagrange");
  if(i && v<d(x->v[i-1]))fail("AKFLUX: X deve ser estritamente crescente");
  if(q==v)node=i;
  if(y->v[i]!=y->v[0])constant=0;
 }
 if(q<d(x->v[0])||q>d(x->v[n-1]))fail("AKFLUX: consulta fora do intervalo");
 if(node<n)return (TaggedResult){y->v[node],!!flagged(marks(y),node)};
 // Off-node every ordinate contributes, even if the table looks constant.
 TaggedResult out={y->v[0],any_mark(y)};
 if(constant)return out;
 NumericalFlags saved=numerical_flags();
 double result;
 int status=0;
 if(lag_fast(x,y,q,&result))out.value=bits(result);
 else status=lag_exact(x,y,q,&out);
 out.value=numerical_return(saved,out.value);
 if(status==1)fail("AKFLUX: resultado fora do intervalo numerico de Lagrange");
 if(status==2)fail("AKFLUX: limite de precisao de Lagrange excedido");
 return out;
}
uint64_t ak_lagrange(uint64_t x,uint64_t y,uint64_t q){
 if(mat(x)->r==2 && mat(y)->r==2)return ak_interplin(x,y,q);
 TaggedResult out=ak_lagrange_tagged(x,y,q);
 if(out.marked)fail("AKFLUX: underflow em Lagrange");
 return out.value;
}

#include "libraries/bibliotecas.c"
