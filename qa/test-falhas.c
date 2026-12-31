/* Failures and limits of runtime.c: memory, collector, FILE, debugger and
   numbers. See qa/falhas.h. */
#include "falhas.h"
Tagged ak_math_tagged(uint64_t,uint64_t,uint64_t);
uint64_t ak_math(uint64_t,uint64_t,uint64_t),ak_binary(uint64_t,uint64_t,uint64_t,uint64_t),ak_intop(uint64_t,uint64_t,uint64_t),ak_convert(uint64_t,uint64_t,uint64_t);
uint64_t ak_debug_point(uint64_t,const char*,uintptr_t),ak_file(uint64_t,uint64_t,uint64_t),ak_readline(uint64_t,uint64_t*);
uint64_t ak_char_print(uint64_t),ak_char_input(void),ak_text(const char*,uint64_t),ak_truth(uint64_t,uint64_t),ak_str_num(uint64_t,uint64_t),ak_input(uint64_t);
uint64_t ak_solver(Callback,uint64_t,uint64_t,int64_t,unsigned,uint64_t),ak_flux(Callback,uint64_t,uint64_t,int64_t,unsigned),ak_publish(uint64_t,uint64_t),ak_newtonsystem(Callback,uint64_t,uint64_t,int64_t);
uint64_t ak_matop(uint64_t,uint64_t,uint64_t),ak_luop(uint64_t,uint64_t,uint64_t),ak_matprint(uint64_t,uint64_t),ak_mataddr(uint64_t,uint64_t,uint64_t),ak_checkmat(uint64_t);
uint64_t ak_sci(uint64_t,uint64_t,uint64_t,uint64_t),ak_adv(uint64_t,uint64_t,uint64_t),ak_advprint(uint64_t,uint64_t);
uint64_t ak_jacobi(uint64_t,uint64_t,uint64_t,uint64_t,int64_t),ak_gaussseidel(uint64_t,uint64_t,uint64_t,uint64_t,int64_t);
uint64_t ak_interplin(uint64_t,uint64_t,uint64_t),ak_lagrange(uint64_t,uint64_t,uint64_t);
Tagged ak_mat_tagged(uint64_t,uint64_t,uint64_t),ak_sci_tagged(uint64_t,uint64_t,uint64_t,uint64_t),ak_interplin_tagged(uint64_t,uint64_t,uint64_t),ak_lagrange_tagged(uint64_t,uint64_t,uint64_t);
uint64_t ak_list_new(uint64_t,uintptr_t),ak_list_len(uint64_t),ak_list_copy(uint64_t,uintptr_t);
void ak_list_add(uint64_t,uint64_t,uintptr_t),ak_list_sort(uint64_t,uint64_t,uint64_t);
uint64_t ak_map_new(uint64_t,uint64_t,uintptr_t),ak_map_copy(uint64_t,uintptr_t),ak_map_keys(uint64_t,uintptr_t);
void ak_map_put(uint64_t,uint64_t,uint64_t,uintptr_t);
uint64_t ak_live_new(const unsigned char*);void ak_live_null(const char*);
uint64_t ak_object_new(const unsigned char*);void ak_object_null(const char*),ak_method_null(const char*);
void ak_array_new(int64_t,int64_t,uintptr_t,uint64_t*,uint64_t);
WRAP(void*,malloc,NULL,(size_t n),n)
WRAP(void*,calloc,NULL,(size_t n,size_t k),n,k)
WRAP(void*,realloc,NULL,(void*p,size_t n),p,n)
WRAP(char*,strndup,NULL,(const char*s,size_t n),s,n)
WRAP(int,ungetc,EOF,(int c,FILE*f),c,f)
#define MB (1024UL*1024)
#define GMP(s) ak_adv(T(s),0,32)
#define RAT(s) ak_adv(T(s),0,48)

static uint64_t text_of_size(size_t n){char*p=malloc(n+1);memset(p,'a',n);p[n]=0;uint64_t h=ak_string(T(p),T(""),0);free(p);return h;}
// Occupies the memory of matrices, of which a part is already in use, until
// only the last bytes remain.
static void fill_matrices(size_t used,size_t left){
 const size_t big=16+8192*8;
 for(;64*MB-used-left>=big;used+=big)ak_matnew(8192,1);
 ak_matnew((64*MB-used-left-16)/8,1);
}
#define MATRIX_BYTES(r,c) (16+8*(size_t)(r)*(c))
static void memory(void){
 STOPS("memoria GC insuficiente",fault(realloc,1,ENOMEM);ak_matnew(1,1));
 STOPS("memoria GC insuficiente",fault(calloc,1,ENOMEM);ak_matnew(1,1));
 WORKS(CHECK(!ak_gc_point(1))); // nothing pending: the address is not read
 STOPS("pilha GC invalida",ak_stack_top=0;collect());
 STOPS("pilha GC invalida",ak_gc_pending=1;ak_gc_point(ak_stack_top+8));
 STOPS("pilha GC invalida",ak_gc_pending=1;ak_gc_point((uintptr_t)roots+4));
 WORKS( // a root keeps its value, everything else is released and can be used again
  roots[3]=ak_string(T("viva"),T("!"),0);
  for(int k=0;k<5;k++){for(int i=0;i<1000;i++)ak_matnew(8192,1);collect();SAME(roots[3],"viva!");});
 STOPS("limite de memoria Str excedido",text_of_size(40*MB);text_of_size(40*MB));
 STOPS("Str muito longa",uint64_t h=text_of_size(40*MB);ak_string(h,h,0));
 STOPS("Str muito longa",char*p=malloc(64*MB+2);memset(p,'a',64*MB+1);p[64*MB+1]=0;ak_string(T(p),T("b"),0));
 STOPS("Str muito longa",char*p=malloc(64*MB+2);memset(p,'a',64*MB+1);p[64*MB+1]=0;ak_string(T("b"),T(p),0));
 STOPS("limite de memoria AKTRIX excedido",for(;;)ak_matnew(8192,1));
 STOPS("limite de memoria AKTRIX excedido",fill_matrices(0,1000);ak_matnew(200,1));
 STOPS("dimensao Matrix/Vector invalida",ak_matnew(0,1));
 STOPS("dimensao Matrix/Vector invalida",ak_matnew(1,0));
 STOPS("dimensao Matrix/Vector invalida",ak_matnew(8193,1));
 STOPS("dimensao Matrix/Vector invalida",ak_matnew(1,8193));
 STOPS("dimensao Matrix/Vector invalida",ak_matnew(91,91));
 WORKS(uint64_t m=ak_matnew(1,8192);CHECK(MAT(m)->r==1&&MAT(m)->c==8192));
 // LIVE STRUCT: descriptor with words, references and their positions.
 static const uint64_t type[]={1000000,0};
 STOPS("limite de memoria LIVE STRUCT excedido",for(;;)ak_live_new((const unsigned char*)type));
 STOPS("acesso a campo de LIVE STRUCT NULL: $VR_A.$VR_B",ak_live_null("$VR_A.$VR_B"));
 STOPS("limite de memoria de arrays excedido",uint64_t a[8]={0};for(int i=0;i<2;i++){ak_array_new(5000000,1,(uintptr_t)roots,a,0);roots[i]=a[0];});
 WORKS(uint64_t a[8]={0};for(int i=0;i<4;i++){ak_array_new(5000000,1,(uintptr_t)roots,a,0);CHECK(a[1]==5000000&&a[2]==1&&!a[3]);}); // collects the previous one
 STOPS("limite de objetos AKMAG/AKCOMPLEX excedido",for(int i=0;i<=262144;i++)GMP("7"));
 done("memoria e coletor");
}
// A List grows outside the collected block.
static void lists(void){
#define LIST() uint64_t l=ak_list_new(0,(uintptr_t)roots);roots[0]=l;ak_list_add(l,2,(uintptr_t)roots);ak_list_add(l,1,(uintptr_t)roots)
 STOPS("memoria insuficiente",uint64_t l=ak_list_new(0,(uintptr_t)roots);roots[0]=l;fault(realloc,1,ENOMEM);ak_list_add(l,2,(uintptr_t)roots));
 STOPS("memoria insuficiente",LIST();fault(malloc,1,ENOMEM);ak_list_sort(l,0,0));
 STOPS("memoria insuficiente",LIST();fault(realloc,1,ENOMEM);ak_list_copy(l,(uintptr_t)roots));
 STOPS("limite de memoria de List excedido",LIST();ak_memory_limit=80;ak_list_new(0,(uintptr_t)roots));
 STOPS("limite de memoria de List excedido",LIST();for(;;)ak_list_add(l,1,(uintptr_t)roots));
#undef LIST
 done("listas");
}
// A Map builds a new block before it releases the old one.
static void maps(void){
#define MAP() uint64_t m=ak_map_new(0,0,(uintptr_t)roots);roots[0]=m;ak_map_put(m,1,2,(uintptr_t)roots)
 STOPS("memoria insuficiente",uint64_t m=ak_map_new(0,0,(uintptr_t)roots);roots[0]=m;fault(calloc,1,ENOMEM);ak_map_put(m,1,2,(uintptr_t)roots));
 STOPS("memoria insuficiente",MAP();fault(calloc,1,ENOMEM);for(uint64_t i=2;;i++)ak_map_put(m,i,2,(uintptr_t)roots));
 STOPS("memoria insuficiente",MAP();fault(calloc,2,ENOMEM);ak_map_copy(m,(uintptr_t)roots));
 STOPS("memoria insuficiente",MAP();fault(realloc,1,ENOMEM);ak_map_keys(m,(uintptr_t)roots));
 STOPS("limite de memoria de Map excedido",MAP();ak_memory_limit=230;ak_map_new(0,0,(uintptr_t)roots));
 STOPS("limite de memoria de Map excedido",MAP();for(uint64_t i=2;;i++)ak_map_put(m,i,2,(uintptr_t)roots));
#undef MAP
 done("mapas");
}
// Objects of a CLASS share the limit of LIVE STRUCT. The descriptor is the same.
static void objects(void){
 static const uint64_t big[]={1000000,0},one[]={1,1,0};
 #define OBJECT(type) ak_object_new((const unsigned char*)type)
 STOPS("limite de memoria de objetos excedido",for(;;)OBJECT(big));
 STOPS("limite de memoria de objetos excedido",for(int i=0;i<7;i++)ak_live_new((const unsigned char*)big);OBJECT(big));
 STOPS("limite de memoria LIVE STRUCT excedido",for(int i=0;i<7;i++)OBJECT(big);ak_live_new((const unsigned char*)big));
 STOPS("memoria GC insuficiente",fault(calloc,1,ENOMEM);OBJECT(one));
 STOPS("acesso a atributo de objeto NULL: $VR_A",ak_object_null("$VR_A"));
 WORKS( // an abandoned object gives its memory back, and a cycle too
  for(int i=0;i<100;i++){uint64_t x=OBJECT(big);((uint64_t*)(uintptr_t)x)[1]=x;collect();}
  for(int i=0;i<100;i++){uint64_t x=OBJECT(one);((uint64_t*)(uintptr_t)x)[1]=x;}
  roots[0]=OBJECT(one);collect();CHECK(((uint64_t*)(uintptr_t)roots[0])[0]==(uintptr_t)one));
 done("objetos de CLASS");
}
static void methods(void){
 STOPS("chamada de metodo em objeto NULL: Fcc_X",ak_method_null("Fcc_X"));
 done("metodos de CLASS");
}
// The marks of lost precision live outside the matrices and share their limit.
static void marks(void){
 STOPS("limite de memoria AKTRIX excedido",uint64_t m=ak_matnew(8192,1);fill_matrices(MATRIX_BYTES(8192,1),1000);
  ak_cell_store(ak_mataddr(m,0,0),bits(1),1));
 STOPS("memoria de metadados insuficiente",uint64_t m=ak_matnew(4,1);fault(calloc,1,ENOMEM);ak_cell_store(ak_mataddr(m,0,0),bits(1),1));
 STOPS("AKSOLVER: celula sem proprietario",ak_matnew(2,2);static uint64_t other;ak_cell_store((uintptr_t)&other,bits(1),1));
 WORKS( // the peak of a previous phase is higher than the current use
  for(int i=0;i<200;i++)ak_matnew(8192,1);
  collect();
  roots[0]=ak_matnew(3,1);uintptr_t at=ak_mataddr(roots[0],1,0);
  ak_cell_store(at,bits(2.5),1);CHECK(ak_cell_load(at).marked==1&&d(ak_cell_load(at).value)==2.5);
  CHECK(!ak_cell_load(ak_mataddr(roots[0],0,0)).marked);
  ak_cell_store(at,bits(4),0);CHECK(!ak_cell_load(at).marked&&d(ak_cell_load(at).value)==4);
  uint64_t outside=9;CHECK(ak_cell_load((uintptr_t)&outside).value==9);
  collect();CHECK(d(MAT(roots[0])->v[1])==4));
 WORKS( // enough marks ask for a collection
  for(int i=0;i<15;i++)ak_matnew(8192,1);
  ak_gc_pending=0;uint64_t m=ak_matnew(8000,1);ak_gc_pending=0;
  ak_cell_store(ak_mataddr(m,0,0),bits(1),1);CHECK(!ak_gc_pending);
  for(int i=0;!ak_gc_pending&&i<100;i++){uint64_t k=ak_matnew(8000,1);ak_gc_pending=0;ak_cell_store(ak_mataddr(k,0,0),bits(1),1);}
  CHECK(ak_gc_pending));
 STOPS("AKSOLVER: underflow em dependencia numerica",uint64_t m=ak_matnew(4,1);ak_cell_store(ak_mataddr(m,3,0),bits(1),1);ak_checkmat(m));
 WORKS(uint64_t m=ak_matnew(4,1),k=ak_matnew(4,1);ak_cell_store(ak_mataddr(m,3,0),bits(1),1);CHECK(ak_checkmat(k)==k));
 done("marcas de precisao");
}
// The entry point of a program, at the address of the compiled image.
uint64_t ak_assert(const char*);
static void program(const unsigned char*code,size_t n){
 unsigned char*p=mmap((void*)0x10000000,4096,PROT_READ|PROT_WRITE|PROT_EXEC,MAP_PRIVATE|MAP_ANONYMOUS|MAP_FIXED_NOREPLACE,-1,0);
 if(p!=(void*)0x10000000){perror("mmap");exit(1);}
 memcpy(p,code,n);
}
static const unsigned char return_7[]={0xb8,7,0,0,0,0xc3};
static void ending(void){
 RUN_(7,"","",program(return_7,sizeof return_7);exit(__real_main()));
 RUN_(7,"","",program(return_7,sizeof return_7);setenv("AKDLANG_GC_STATS","0",1);exit(__real_main()));
 RUN_(7,"","AKD_GC cycles=1 allocated=3 reclaimed=1 live=2 payload_bytes=48 peak_payload_bytes=72\n",
  program(return_7,sizeof return_7);setenv("AKDLANG_GC_STATS","1",1);
  ak_matnew(1,1);roots[0]=ak_matnew(1,1);roots[1]=ak_matnew(1,1);collect();exit(__real_main()));
 RUN_(2,"","akdLang runtime: overflow Int\n",ak_source="p.akdl";ak_line=0;ak_intop(INT64_MAX,1,0));
 RUN_(2,"","akdLang runtime: overflow Int\nAKD_RUNTIME p.akdl:12: overflow Int\n",ak_source="p.akdl";ak_line=12;ak_intop(INT64_MAX,1,0));
 done("fim do programa");
}
static void foreign(void){
 // A text that only looks like one of the libraries passes unchanged.
 RUN_(2,"","akdLang runtime: AK-7 recusado\n",ak_source=NULL;setenv("AKDLANG_LANG","de-DE",1);ak_assert("AK-7 recusado"));
 done("textos de terceiros");
}
static int channel(const char*commands){int p[2];if(pipe(p)||write(p[1],commands,strlen(commands))<0)exit(1);close(p[1]);return p[0];}
// Runs one stop of the debugger and shows the events on stdout.
static void events(const char*commands,const char*desc,uintptr_t frame,int calls){
 int in=channel(commands),out=dup(1);dup2(in,3);dup2(out,4);
 for(int i=0;i<calls;i++)CHECK(!ak_debug_point(5,desc,frame));
}
static void debugger(void){
 STOPS("debug requer adaptador akdLang no VS Code",close(3);close(4);ak_debug_point(1,"Fcc_F\n",0));
 STOPS("debug requer adaptador akdLang no VS Code",dup2(channel("go\n"),3);close(4);ak_debug_point(1,"Fcc_F\n",0));
 STOPS("metadados debug invalidos",events("go\n","sem fim de linha",0,1));
 PRINTS("STOP\t5\t0\tFcc_F\nEND\n",events("go\n","Fcc_F\n",0,1));
 PRINTS("STOP\t5\t0\tFcc_F\nEND\n",events("go\n","Fcc_F\nmalformado\n",0,1));
 PRINTS("STOP\t5\t0\tFcc_F\nEND\n",events("","Fcc_F\n",0,1);exit(1)); // the editor closed the channel: code 0
 PRINTS("STOP\t5\t0\tFcc_F\nEND\n",events("parar\n","Fcc_F\n",0,1);exit(1));
 RUN_(2,"","",dup2(channel("go\n"),3);int full=open("/dev/full",O_WRONLY);dup2(full,4);ak_debug_point(1,"Fcc_F\n",0));
 static uint64_t frame[40];char desc[600];
#define SHOW(want,type,count) do{snprintf(desc,sizeof desc,"F\n$V 0 %d %d -1",type,count);PRINTS("STOP\t5\tFRAME" want,(void)0);}while(0)
#undef SHOW
#define SHOW(want,type,count) do{char full[900];snprintf(desc,sizeof desc,"F\n$V 0 %d %d -1\n",type,count);snprintf(full,sizeof full,"STOP\t5\t%" PRIuPTR "\tF\nVAR\t$V\t%d\t%s\nEND\n",(uintptr_t)frame,type,want);PRINTS(full,events("go\n",desc,(uintptr_t)frame,1));}while(0)
 for(int i=0;i<10;i++)frame[i]=(uint64_t)i+1;
 SHOW("[3] {1, 2, 3}",0,3);SHOW("[10] {1, 2, 3, 4, 5, 6, 7, 8, ...}",0,10);
 frame[0]=bits(0.5);frame[1]=bits(-2);SHOW("[2] {0.5, -2}",2,2);
 frame[0]=T("aspas \" barra \\ tab \t fim");SHOW("\"aspas \\\" barra \\\\ tab \\x09 fim\"",3,0);
 char exact[81],longer[90],want[120];memset(exact,'x',80);exact[80]=0;memset(longer,'y',89);longer[89]=0;
 frame[0]=T(exact);snprintf(want,sizeof want,"\"%s\"",exact);SHOW(want,3,0);
 frame[0]=T(longer);snprintf(want,sizeof want,"\"%.80s...\"",longer);SHOW(want,3,0);
 frame[0]=0;SHOW("\"\"",3,0);SHOW("<nulo>",7,0);SHOW("<nulo>",6,0);SHOW("<nulo>",8,0);SHOW("<nulo>",9,0);SHOW("<nulo>",10,0);SHOW("<nulo>",11+3,0);
 frame[0]=MATRIX(2,5,1,2,3,4,5,6,7,8,9,10);SHOW("[2 x 5] {1, 2, 3, 4, 5, 6, 7, 8, ...}",6,0);
 frame[0]=VEC(1.5,2);SHOW("[2 x 1] {1.5, 2}",7,0);
 frame[0]=ak_adv(bits(1),bits(-2),0);SHOW("(1-2i)",8,0);frame[0]=GMP("-12");SHOW("-12",9,0);frame[0]=RAT("6/4");SHOW("3/2",10,0);
 frame[0]=1;SHOW("<referencia>",16,0);
 // The last line without an end does not repeat the name.
 frame[0]=42;snprintf(want,sizeof want,"STOP\t5\t%" PRIuPTR "\tF\nVAR\t$V\t0\t42\nEND\n",(uintptr_t)frame);
 PRINTS(want,events("go\n","F\n$V 0 0 0 -1",(uintptr_t)frame,1));
 STOPS("tipo AKMAG invalido",ak_advprint(GMP("1"),11));
 STOPS("valor AKMAG/AKCOMPLEX nao inicializado",ak_advprint(0,9));
 done("depurador");
}
static void full_output(void){int fd=open("/dev/full",O_WRONLY);dup2(fd,1);setvbuf(stdout,NULL,_IONBF,0);}
static uint64_t opened(const char*path,const char*mode){uint64_t h=ak_file(T(path),T(mode),0);CHECK(h);return h;}
static void files(void){
 FILE_TEXT("curto.txt","uma\r\nduas\n\nfim");
 char*big=malloc(64*MB+2);memset(big,'b',64*MB+1);file_with("grande.txt",big,64*MB+1);free(big);
 STOPS("falha na saida Char",full_output();ak_char_print('a'));
 STOPS("erro de escrita",full_output();ak_text("abc",3));
 STOPS("erro de leitura em Scn Char",CHECK(freopen("/","r",stdin));ak_char_input());
 STOPS("EOF em Scn Char",CHECK(freopen("/dev/null","r",stdin));ak_char_input());
 FILE_TEXT("cortado.txt","\xf0\x9f");FILE_TEXT("errado.txt","\xf0\x9f\x98z");
 STOPS("UTF-8 truncado em Scn Char",CHECK(freopen("cortado.txt","r",stdin));ak_char_input());
 STOPS("UTF-8 invalido em Scn Char",CHECK(freopen("errado.txt","r",stdin));ak_char_input());
 STOPS("File nulo ou fechado",ak_file(0,0,2));
 STOPS("File nulo ou fechado",uint64_t h=opened("curto.txt","r");CHECK(ak_file(h,0,1)==1);ak_file(h,0,2));
 WORKS(uint64_t ids[256];for(int i=0;i<256;i++){ids[i]=ak_file(T("curto.txt"),T("r"),0);CHECK(ids[i]==(uint64_t)i+1);}
  CHECK(!ak_file(T("curto.txt"),T("r"),0)); // no handle left
  CHECK(ak_file(ids[9],0,1)==1);CHECK(ak_file(T("curto.txt"),T("r"),0)==257);
  SAME(ak_file(257,0,2),"uma\r\nduas\n\nfim"));
 WORKS(CHECK(!ak_file(T("nao-existe"),T("r"),0));CHECK(!ak_file(T("curto.txt"),T("rw"),0)));
 STOPS("memoria insuficiente",uint64_t h=opened("curto.txt","r");fault(malloc,1,ENOMEM);ak_file(h,0,2));
 STOPS("memoria insuficiente",uint64_t h=opened("grande.txt","r");fault(realloc,1,ENOMEM);ak_file(h,0,2));
 STOPS("arquivo excede limite Str",ak_file(opened("grande.txt","r"),0,2));
 STOPS("erro de leitura",ak_file(opened("/","r"),0,2));
 STOPS("erro de escrita FILE",ak_file(opened("curto.txt","r"),T("x"),3));
 STOPS("erro de escrita FILE",ak_file(opened("/dev/full","w"),T("x"),3));
 STOPS("erro de leitura",ak_file(opened("/","r"),0,4));
 STOPS("erro de leitura",uint64_t h=opened("curto.txt","r");fault(ungetc,1,ENOMEM);ak_file(h,0,4));
 WORKS(CHECK(!ak_file(opened("curto.txt","r"),0,4));CHECK(ak_file(opened("/dev/null","r"),0,4)==1));
 WORKS(CHECK(ak_file(T("curto.txt"),0,6)==1);CHECK(!ak_file(T("/"),0,6));CHECK(!ak_file(T("nao-existe"),0,6)));
 STOPS("operacao FILE invalida",ak_file(0,0,7));
 WORKS(uint64_t h=opened("curto.txt","r"),s;
  CHECK(ak_readline(h,&s)==1);SAME(s,"uma");CHECK(ak_readline(h,&s)==1);SAME(s,"duas");CHECK(ak_readline(h,&s)==1);SAME(s,"");
  CHECK(ak_readline(h,&s)==1);SAME(s,"fim");CHECK(!ak_readline(h,&s)&&!s));
 STOPS("memoria insuficiente",uint64_t s,h=opened("curto.txt","r");fault(malloc,1,ENOMEM);ak_readline(h,&s));
 STOPS("memoria insuficiente",uint64_t s,h=opened("grande.txt","r");fault(realloc,1,ENOMEM);ak_readline(h,&s));
 STOPS("linha excede limite Str",uint64_t s;ak_readline(opened("grande.txt","r"),&s));
 STOPS("erro de leitura",uint64_t s;ak_readline(opened("/","r"),&s));
 unlink("grande.txt");
 done("FILE e entrada");
}
static void numbers(void){
 WORKS(CHECK(ak_convert(5,0,0)==5&&ak_convert(bits(2),2,2)==bits(2));CHECK(ak_truth(2,0)==1&&!ak_truth(0,0)&&ak_truth(bits(0.5),2)==1&&!ak_truth(bits(-0.0),2)));
 STOPS("conversao para Int fora do intervalo",ak_convert(bits(NAN),2,0));
 STOPS("conversao para Int fora do intervalo",ak_convert(bits(0x1p63),2,0));
 STOPS("conversao para Int fora do intervalo",ak_convert(bits(-0x1.0000000000001p63),2,0));
 WORKS(CHECK((int64_t)ak_convert(bits(-0x1p63),2,0)==INT64_MIN));
 STOPS("operador invalido",ak_binary(0,0,11,2));
 STOPS("operador Int invalido",ak_intop(1,1,5));
 STOPS("divisao Int por zero",ak_intop(1,0,3));
 STOPS("overflow Int",ak_intop((uint64_t)INT64_MIN,(uint64_t)-1,4));
 STOPS("funcao matematica invalida",ak_math(0,0,13));
 STOPS("texto decimal invalido",ak_str_num(T("1e5:"),2));
 STOPS("texto decimal invalido",ak_str_num(T("1e"),2));
 STOPS("texto decimal fora do intervalo",ak_str_num(T("1e999"),2));
 STOPS("texto Int fora do intervalo",ak_str_num(T("9223372036854775808"),0));
 // AKRAND: the same stream computed here, including the values that are refused.
 static const uint64_t gamma=0x9e3779b97f4a7c15;
 WORKS(
  uint64_t state=77;int refused=0;ak_sci(77,0,0,32);
  for(int i=0;i<200;i++){
   uint64_t span=(UINT64_C(1)<<63)+1,z;
   do{z=state+=gamma;z=(z^(z>>30))*UINT64_C(0xbf58476d1ce4e5b9);z=(z^(z>>27))*UINT64_C(0x94d049bb133111eb);z^=z>>31;}while(z<(UINT64_C(1)<<63)-1&&++refused);
   CHECK(ak_sci((uint64_t)INT64_MIN,0,0,34)==(uint64_t)INT64_MIN+z%span);
  }
  CHECK(refused>50));
 WORKS(ak_sci(0-gamma,0,0,32);CHECK(ak_sci(0,0,0,33)==bits(0)); // the seed whose first sample is zero
  ak_sci(0-gamma,0,0,32);double v=d(ak_sci(bits(3),bits(2),0,36));CHECK(isfinite(v)&&fabs(v-3)<40));
 WORKS(double a=1,b=nextafter(1,2);ak_sci(5,0,0,32);for(int i=0;i<100;i++)CHECK(d(ak_sci(bits(a),bits(b),0,35))==a);CHECK(ak_sci(bits(4),bits(4),0,35)==bits(4)&&ak_sci(bits(4),bits(0),0,36)==bits(4)));
 STOPS("intervalo aleatorio invalido",ak_sci(2,1,0,34));
 STOPS("intervalo aleatorio invalido",ak_sci(bits(INFINITY),bits(1),0,35));
 STOPS("intervalo aleatorio invalido",ak_sci(bits(0),bits(INFINITY),0,35));
 STOPS("intervalo aleatorio invalido",ak_sci(bits(2),bits(1),0,35));
 STOPS("parametros normais invalidos",ak_sci(bits(NAN),bits(1),0,36));
 STOPS("parametros normais invalidos",ak_sci(bits(0),bits(INFINITY),0,36));
 STOPS("parametros normais invalidos",ak_sci(bits(0),bits(-1),0,36));
 STOPS("operacao AKRAND invalida",ak_sci(0,0,0,38));
 STOPS("operacao AKSTAT invalida",ak_sci(VEC(1,2),0,0,17));
 STOPS("operacao AKPROB invalida",ak_sci(0,0,0,70));
 STOPS("correlacao indefinida",ak_sci(VEC(1,2),VEC(3,3),0,10));
 STOPS("correlacao indefinida",ak_sci(VEC(3,3),VEC(1,2),0,10));
 WORKS(CHECK(ak_sci(20,0,0,64)==2432902008176640000);CHECK(ak_sci(5,2,0,66)==20&&ak_sci(5,4,0,65)==5));
 STOPS("fatorial requer n >= 0",ak_sci((uint64_t)-1,0,0,64));
 STOPS("combinatoria requer 0 <= k <= n",ak_sci((uint64_t)-1,0,0,65));
 STOPS("combinatoria requer 0 <= k <= n",ak_sci(3,(uint64_t)-1,0,65));
 STOPS("combinatoria requer 0 <= k <= n",ak_sci(3,4,0,66));
 static const struct{int64_t n,k;double p;}binomial[]={{-1,0,.5},{1000001,1,.5},{5,-1,.5},{5,6,.5},{5,1,NAN},{5,1,-.1},{5,1,1.1}};
 for(size_t i=0;i<7;i++)STOPS("parametros binomiais invalidos",ak_sci((uint64_t)binomial[i].n,(uint64_t)binomial[i].k,bits(binomial[i].p),67));
 WORKS(CHECK(d(ak_sci(5,0,bits(0),67))==1&&d(ak_sci(5,1,bits(0),67))==0&&d(ak_sci(5,5,bits(1),67))==1&&d(ak_sci(5,4,bits(1),67))==0);NEAR(ak_sci(4,2,bits(.5),67),.375,1e-15));
 static const struct{double lambda;int64_t k;}poisson[]={{NAN,1},{-1,1},{1,-1},{1,1000001}};
 for(size_t i=0;i<4;i++)STOPS("parametros Poisson invalidos",ak_sci(bits(poisson[i].lambda),(uint64_t)poisson[i].k,0,68));
 WORKS(CHECK(d(ak_sci(bits(0),0,0,68))==1&&d(ak_sci(bits(0),2,0,68))==0);NEAR(ak_sci(bits(2),1,0,68),2*exp(-2),1e-15));
 static const double gauss[][3]={{NAN,0,1},{0,INFINITY,1},{0,0,NAN},{0,0,0}};
 for(size_t i=0;i<4;i++)STOPS("parametros Gaussianos invalidos",ak_sci(bits(gauss[i][0]),bits(gauss[i][1]),bits(gauss[i][2]),69));
 done("numeros e AKSCI");
}
static void exact(void){
 STOPS("Complex nao inicializado",ak_adv(0,0,1));STOPS("BigInt nao inicializado",ak_adv(0,0,38));STOPS("BigRat nao inicializado",ak_adv(0,0,55));
 STOPS("resultado Complex nao finito",ak_adv(bits(0),bits(NAN),0));STOPS("resultado Complex nao finito",ak_adv(bits(INFINITY),bits(0),0));
 STOPS("resultado Complex nao finito",ak_adv(ak_adv(bits(1.7e308),bits(1.7e308),0),0,3));
 STOPS("operacao AKCOMPLEX invalida",ak_adv(ak_adv(bits(1),bits(1),0),0,16));
 STOPS("divisao Complex por zero",ak_adv(ak_adv(bits(1),bits(1),0),ak_adv(0,0,0),9));
 STOPS("log Complex de zero",ak_adv(ak_adv(0,0,0),0,12));
 WORKS(uint64_t z=ak_adv(ak_adv(bits(1),bits(0),0),ak_adv(bits(0),bits(2),0),9);CHECK(d(ak_adv(z,0,1))==0&&d(ak_adv(z,0,2))==-0.5);
  z=ak_adv(ak_adv(bits(0),bits(1),0),0,12);NEAR(ak_adv(z,0,2),M_PI/2,1e-15);
  NEAR(ak_adv(ak_adv(bits(3),bits(4),0),0,3),5,0));
 static const char*const wrong[]={"","-","+","12a","1 2","1:"};
 for(size_t i=0;i<6;i++)STOPS("literal BigInt invalido ou muito longo",GMP(wrong[i]));
 STOPS("literal BigInt invalido ou muito longo",char*p=malloc(5002);memset(p,'1',5001);p[5001]=0;GMP(p));
 PRINTS("5 -7",ak_advprint(GMP("+5"),9);putchar(' ');ak_advprint(GMP("-7"),9));
 static const char*const rational[]={"1.5/2","1/2/3","a/2","1/b","/2","1/","1.2.3","1.a","1.:","."," .5","+.","1-.5"};
 for(size_t i=0;i<sizeof rational/sizeof*rational;i++)STOPS("literal BigRat invalido",RAT(rational[i]));
 STOPS("literal BigRat invalido ou muito longo",RAT(""));
 STOPS("literal BigRat invalido ou muito longo",char*p=malloc(10003);memset(p,'1',10002);p[10002]=0;RAT(p));
 STOPS("literal BigRat invalido",char*p=malloc(5003);memset(p,'1',5001);p[1]='.';p[5001]=0;RAT(p));
 STOPS("memoria insuficiente",fault(strndup,1,ENOMEM);RAT("1/2"));
 STOPS("divisao AKMAG por zero",RAT("1/0"));
 PRINTS("-5/4 1/2 3 5/4",ak_advprint(RAT("-1.25"),10);putchar(' ');ak_advprint(RAT(".5"),10);putchar(' ');ak_advprint(RAT("3"),10);putchar(' ');ak_advprint(RAT("+1.25"),10));
 WORKS(SAME(ak_adv(RAT("-1/8"),2,55),"-0.12");SAME(ak_adv(RAT("3/8"),2,55),"0.38");SAME(ak_adv(RAT("-1/8"),0,55),"0");SAME(ak_adv(RAT("5/2"),0,55),"2");SAME(ak_adv(RAT("1234"),1,55),"1234.0"));
 STOPS("casas decimais AKMAG entre 0 e 4096",ak_adv(RAT("1"),4097,55));
 STOPS("expoente BigInt fora do limite",ak_adv(GMP("2"),16385,38));
 STOPS("limite de precisao AKMAG excedido",ak_adv(GMP("2"),16384,38));
 PRINTS("1 1 1024",ak_advprint(ak_adv(GMP("1"),16384,38),9);putchar(' ');ak_advprint(ak_adv(GMP("9"),0,38),9);putchar(' ');ak_advprint(ak_adv(GMP("2"),10,38),9));
 STOPS("divisao AKMAG por zero",ak_adv(GMP("2"),GMP("0"),37));
 STOPS("divisao AKMAG por zero",ak_adv(RAT("2"),RAT("0"),53));
 STOPS("operacao BigRat invalida",ak_adv(RAT("1"),RAT("1"),58));
 WORKS(CHECK((int64_t)ak_adv(GMP("1"),GMP("2"),40)==-1&&ak_adv(GMP("2"),GMP("2"),40)==0&&ak_adv(GMP("3"),GMP("2"),40)==1);
  CHECK((int64_t)ak_adv(RAT("1"),RAT("2"),54)==-1&&ak_adv(RAT("2"),RAT("2"),54)==0&&ak_adv(RAT("3"),RAT("2"),54)==1));
 done("AKCOMPLEX e AKMAG");
}
// ---- numerical callbacks ----------------------------------------------------
static int turn_;
static uint64_t line(uint64_t x){return x;}
static uint64_t huge_range(uint64_t x){ak_flux(line,bits(0),bits(1),1000000,1);return x;}
static uint64_t lossy(uint64_t x){double v=d(x);return v==1?bits(1):ak_publish(bits(v),1);}
static uint64_t lossy_small(uint64_t x){double v=d(x);return v==1?bits(1):ak_publish(bits(v>1?2e-310:1e-310),1);}
static uint64_t almost(uint64_t x){double v=d(x);return bits(v==5e-324?5e-324:1.5*v);}
static uint64_t flat_far(uint64_t x){return bits(0.5+(d(x)-1e20)*5e-4);}
static uint64_t doubles(uint64_t x){(void)x;return bits(ldexp(1,turn_++));}
static uint64_t step_sign(uint64_t x){return bits(d(x)<=1?-1:1);}
static uint64_t step_sign_2(uint64_t x){return bits(d(x)<=1+DBL_EPSILON?-1:1);}
static uint64_t unmoved(uint64_t x){return bits(d(x)==1e20?0.1:1);}
static uint64_t steep(uint64_t x){return bits(d(x)*d(x)-2);}
static uint64_t steady(uint64_t x){(void)x;return bits(3);}
static uint64_t rational_sample(uint64_t x){return bits(1/(1+d(x)*d(x)));}
static uint64_t solver_in_flux(uint64_t x){return ak_solver(steep,bits(1),bits(1e-10),50,0,0);(void)x;}
static void callbacks(void){
 STOPS("AKFLUX: limite de avaliacoes",ak_flux(huge_range,bits(0),bits(1),2,0+2));
 STOPS("AKSOLVER: underflow na amostra",ak_solver(lossy,bits(1),bits(1e-10),20,0,0));
 STOPS("AKSOLVER: underflow na amostra",ak_solver(lossy_small,bits(1),bits(1e-10),20,0,0));
 STOPS("AKSOLVER: passo invalido",ak_solver(line,bits(DBL_MAX),bits(1),20,0,0));
 STOPS("AKSOLVER: passo invalido",ak_solver(line,bits(-DBL_MAX),bits(1),20,0,0));
 STOPS("AKFLUX: passo invalido",ak_flux(line,bits(1),bits(0),0,0));
 STOPS("AKFLUX: passo invalido",ak_flux(line,bits(1),bits(1e-30),0,0));
 STOPS("AKSOLVER: underflow no passo",ak_solver(almost,bits(5e-324),bits(1e-10),20,0,0));
 WORKS(CHECK(d(ak_solver(line,bits(1),bits(1e-10),20,0,0))==0);NEAR(ak_solver(steep,bits(1),bits(1e-12),50,0,0),M_SQRT2,1e-12));
 STOPS("AKSOLVER: estagnacao",ak_solver(flat_far,bits(1e20),bits(1),20,0,0));
 STOPS("AKSOLVER: estagnacao da bissecao",ak_solver(step_sign,bits(1),bits(nextafter(1,2)),50,1,bits(1e-30)));
 STOPS("AKSOLVER: estagnacao da bissecao",double a=1+DBL_EPSILON;ak_solver(step_sign_2,bits(a),bits(nextafter(a,2)),50,1,bits(1e-30)));
 STOPS("AKSOLVER: estagnacao da secante",ak_solver(unmoved,bits(nextafter(1e20,0)),bits(1e20),20,2,bits(1)));
 STOPS("AKSOLVER: divergencia do residuo",ak_solver(doubles,bits(1),bits(2),50,2,bits(1e-10)));
 STOPS("AKSOLVER: denominador da secante nulo ou mal condicionado",ak_solver(steady,bits(1),bits(2),50,2,bits(1e-10)));
 RUN_(0,"","AKSOLVER iterations=1 evaluations=4\n",setenv("AKDLANG_SOLVER_STATS","1",1);CHECK(d(ak_solver(line,bits(1),bits(1e-10),20,0,0))==0));
 WORKS(setenv("AKDLANG_SOLVER_STATS","0",1);CHECK(d(ak_solver(line,bits(1),bits(1e-10),20,0,0))==0));
 WORKS(setenv("AKDLANG_SOLVER_STATS","1",1);NEAR(ak_flux(solver_in_flux,bits(0),bits(1),2,1),M_SQRT2,1e-9)); // nested: no report
 static const double flux[][2]={{NAN,1},{0,INFINITY}};
 for(int i=0;i<2;i++)STOPS("AKFLUX: parametro nao finito",ak_flux(line,bits(flux[i][0]),bits(flux[i][1]),2,1));
 STOPS("AKSOLVER: parametro nao finito",ak_solver(line,bits(0),bits(INFINITY),5,1,bits(1)));
 WORKS(NEAR(ak_flux(rational_sample,bits(0),bits(1),1000,1),M_PI/4,1e-14));
 done("AKSOLVER e AKFLUX");
}
#define SQUARE_OVER MATRIX(2,2,1,1.7e308,1,-1.7e308)
static uint64_t system_line(uint64_t h){Mat*x=MAT(h);uint64_t r=ak_matnew(x->r,1);for(size_t i=0;i<x->r;i++)MAT(r)->v[i]=bits(d(x->v[i])-1);return r;}
static uint64_t system_expensive(uint64_t h){ak_flux(line,bits(0),bits(1),999999,2);return system_line(h);}
static uint64_t system_string(uint64_t h){(void)h;return ak_string(T("a"),T("b"),0);}
static uint64_t system_turned(uint64_t h){return ak_matnew(1,MAT(h)->r);}
static uint64_t system_lossy_cell(uint64_t h){uint64_t r=system_line(h);if(d(MAT(h)->v[0])!=3)ak_cell_store(ak_mataddr(r,1,0),bits(-1),1);return r;}
static uint64_t system_lossy_small(uint64_t h){uint64_t r=system_line(h);if(d(MAT(h)->v[0])!=3)ak_cell_store(ak_mataddr(r,1,0),bits(1e-310),1);return ak_publish(r,0);}
static uint64_t system_published(uint64_t h){return ak_publish(system_line(h),1);}
static uint64_t system_touch(uint64_t h){MAT(h)->v[0]=bits(7);return system_line(h);}
static uint64_t system_leap(uint64_t h){Mat*x=MAT(h);uint64_t r=ak_matnew(1,1);double v=d(x->v[0]);MAT(r)->v[0]=bits(v==1e308?-1e308:-1e308+(v-1e308)*0.1);return r;}
static uint64_t system_leap_lossy(uint64_t h){uint64_t r=system_leap(h);if(d(MAT(h)->v[0])!=1e308)return ak_publish(r,0);return r;}
static void systems(void){
 WORKS(uint64_t r=ak_newtonsystem(system_line,VEC(3,4),bits(1e-12),10);CHECK(d(MAT(r)->v[0])==1&&d(MAT(r)->v[1])==1));
 RUN_(2,"","AKSOLVER: Jacobiana coluna 0, perturbacao +\nakdLang runtime: AKSOLVER: limite de avaliacoes\n",ak_newtonsystem(system_expensive,VEC(3),bits(1e-12),10));
 STOPS("AKSOLVER: retorno Vector invalido ou dimensao incorreta",ak_newtonsystem(system_string,VEC(3),bits(1e-12),10));
 STOPS("AKSOLVER: dimensao incorreta no callback",ak_newtonsystem(system_turned,VEC(3,4),bits(1e-12),10));
 STOPS("AKSOLVER: callback alterou a entrada",ak_newtonsystem(system_touch,VEC(3,4),bits(1e-12),10));
 STOPS("AKSOLVER: possivel underflow no callback",ak_newtonsystem(system_published,VEC(3,4),bits(1e-12),10));
 RUN_(2,"","AKSOLVER: Jacobiana coluna 0, perturbacao +\nakdLang runtime: AKSOLVER: possivel underflow no callback\n",ak_newtonsystem(system_lossy_cell,VEC(3,4),bits(1e-12),10));
 STOPS("AKSOLVER: possivel underflow no callback",ak_newtonsystem(system_lossy_small,VEC(3,1),bits(1e-12),10));
 STOPS("AKSOLVER: overflow na atualizacao de Newton",ak_newtonsystem(system_leap,VEC(1e308),bits(1e-12),10));
 STOPS("AKSOLVER: overflow na atualizacao de Newton",ak_newtonsystem(system_leap_lossy,VEC(1e308),bits(1e-12),10));
 STOPS("AKSOLVER: dimensao de X0 deve estar entre 1 e 90",ak_newtonsystem(system_line,ak_matnew(91,1),bits(1e-12),10));
 STOPS("AKSOLVER: dimensao de X0 deve estar entre 1 e 90",ak_newtonsystem(system_line,ak_matnew(2,2),bits(1e-12),10));
 STOPS("AKSOLVER: X0 nao finito",ak_newtonsystem(system_line,VEC(NAN),bits(1e-12),10));
 STOPS("AKSOLVER: tolerancia positiva finita obrigatoria",ak_newtonsystem(system_line,VEC(1),bits(INFINITY),10));
 STOPS("AKSOLVER: MaxIter deve ser positivo",ak_newtonsystem(system_line,VEC(1),bits(1),0));
 STOPS("AKSOLVER: memoria insuficiente para Newton",uint64_t x=ak_matnew(90,1);fill_matrices(MATRIX_BYTES(90,1),2000);ak_newtonsystem(system_line,x,bits(1),1));
 STOPS("AKSOLVER: memoria insuficiente para Newton",uint64_t x=VEC(3);fault(calloc,1,ENOMEM);ak_newtonsystem(system_line,x,bits(1),1));
 done("Newton de sistemas");
}
static uint64_t dense(size_t n){uint64_t h=ak_matnew(n,n);for(size_t i=0;i<n;i++)for(size_t j=0;j<n;j++)MAT(h)->v[i*n+j]=bits(i==j?2*(double)n:1);return h;}
static void algebra(void){
 STOPS("memoria AKTRIX insuficiente",uint64_t m=dense(2);fault(malloc,1,ENOMEM);ak_matop(m,0,3));
 STOPS("memoria AKTRIX insuficiente",uint64_t m=dense(2);fault(calloc,1,ENOMEM);ak_matop(m,0,4));
 STOPS("memoria AKTRIX insuficiente",uint64_t m=dense(2),b=VEC(1,2);fault(malloc,1,ENOMEM);ak_matop(m,b,15));
 STOPS("resultado AKTRIX nao finito",ak_matop(SQUARE_OVER,0,3));
 STOPS("AKTRIX requer valores finitos",ak_matop(MATRIX(1,1,INFINITY),0,3));
 STOPS("operacao AKTRIX invalida",ak_matop(dense(2),0,22));
 STOPS("dimensoes AKTRIX incompativeis",ak_matop(dense(2),dense(2),15));
 STOPS("dimensoes AKTRIX incompativeis",ak_matop(dense(2),VEC(1,2,3),15));
 STOPS("dimensoes AKTRIX incompativeis",ak_matop(dense(2),VEC(1,2,3),8));
 STOPS("dimensoes AKTRIX incompativeis",ak_matop(dense(2),VEC(1,2,3),0));
 STOPS("dimensoes AKTRIX incompativeis",ak_matop(VEC(1,2),VEC(1,2,3),9));
 STOPS("AKSOLVER: dimensoes incompativeis",ak_matop(dense(2),dense(2),16));
 STOPS("AKSOLVER: dimensoes incompativeis",ak_matop(dense(2),VEC(1,2,3),16));
 STOPS("produto vetorial requer 3 elementos",ak_matop(VEC(1,2),VEC(1,2,3),10));
 STOPS("produto vetorial requer 3 elementos",ak_matop(VEC(1,2,3),VEC(1,2),10));
 STOPS("Matrix/Vector nao inicializado",ak_matop(0,0,7));
 WORKS(uint64_t r=ak_matop(VEC(1,0,0),VEC(0,1,0),10);CHECK(d(MAT(r)->v[0])==0&&d(MAT(r)->v[1])==0&&d(MAT(r)->v[2])==1);
  CHECK(d(ak_matop(MATRIX(2,2,1,2,3,4),0,3))==-2);
  uint64_t x=ak_matop(MATRIX(2,2,2,0,0,4),VEC(2,8),15);CHECK(d(MAT(x)->v[0])==1&&d(MAT(x)->v[1])==2));
 // LU: the private part of the factorization is checked before every use.
 WORKS(uint64_t m=MATRIX(2,2,0,2,4,1),f=ak_luop(m,0,19);CHECK(d(ak_luop(f,0,21))==-8);uint64_t x=ak_luop(f,VEC(2,5),20);CHECK(d(MAT(x)->v[0])==1&&d(MAT(x)->v[1])==1);
  roots[0]=f;collect();CHECK(d(ak_luop(f,0,21))==-8));
 STOPS("AKSOLVER: operacao LU invalida",ak_luop(dense(2),0,22));
 STOPS("AKSOLVER: dimensoes LU incompativeis",ak_luop(ak_luop(dense(2),0,19),dense(2),20));
 STOPS("AKSOLVER: dimensoes LU incompativeis",ak_luop(ak_luop(dense(2),0,19),VEC(1,2,3),20));
 STOPS("AKSOLVER: fatoracao LU invalida",ak_luop(dense(2),0,21));
 STOPS("AKSOLVER: fatoracao LU invalida",static uint64_t alien[20]={2,3};ak_luop(T(alien),0,21));
 STOPS("AKSOLVER: fatoracao LU invalida",static uint64_t alien[20]={2,3};roots[0]=dense(2);collect();ak_luop(T(alien),0,21));
 STOPS("AKSOLVER: tamanho LU invalido",uint64_t f=ak_luop(dense(2),0,19);MAT(f)->c=2;ak_luop(f,0,21));
 STOPS("AKSOLVER: tamanho LU invalido",uint64_t f=ak_luop(dense(2),0,19);MAT(f)->r=3;MAT(f)->c=4;ak_luop(f,0,21));
 STOPS("AKSOLVER: dimensao LU invalida",uint64_t f=ak_luop(dense(2),0,19);MAT(f)->r=0;ak_luop(f,0,21));
 STOPS("AKSOLVER: dimensao LU invalida",uint64_t f=ak_luop(dense(2),0,19);MAT(f)->r=91;ak_luop(f,0,21));
 STOPS("AKSOLVER: permutacao LU alterada",uint64_t f=ak_luop(dense(2),0,19);MAT(f)->v[2]=bits(1);ak_luop(f,0,21));
 STOPS("AKSOLVER: permutacao LU alterada",uint64_t f=ak_luop(dense(2),0,19);((uint64_t*)TEXT(f))[2+6+2+4]=9;ak_luop(f,0,21));
 STOPS("AKSOLVER: fatores LU alterados",uint64_t f=ak_luop(dense(2),0,19);MAT(f)->v[0]=bits(1);ak_luop(f,0,21));
 STOPS("limite de memoria AKTRIX excedido",uint64_t m=dense(80);fill_matrices(MATRIX_BYTES(80,80),1000);ak_luop(m,0,19));
 // Iterative methods.
 for(int k=0;k<2;k++){
  uint64_t(*method)(uint64_t,uint64_t,uint64_t,uint64_t,int64_t)=k?ak_gaussseidel:ak_jacobi;char size[80],memory_[80];
  snprintf(size,sizeof size,"AKSOLVER: dimensoes %s incompativeis",k?"Gauss-Seidel":"Jacobi");snprintf(memory_,sizeof memory_,"limite de memoria %s excedido",k?"Gauss-Seidel":"Jacobi");
  WORKS(uint64_t x=method(dense(2),VEC(5,5),VEC(0,0),bits(1e-12),100);NEAR(MAT(x)->v[0],1,1e-11);NEAR(MAT(x)->v[1],1,1e-11));
  STOPS(size,method(dense(2),dense(2),VEC(0,0),bits(1e-9),9));STOPS(size,method(dense(2),VEC(1,2),dense(2),bits(1e-9),9));
  STOPS(size,method(dense(2),VEC(1),VEC(0,0),bits(1e-9),9));STOPS(size,method(dense(2),VEC(1,2),VEC(0),bits(1e-9),9));
  STOPS(memory_,uint64_t m=dense(80),b=ak_matnew(80,1);fill_matrices(MATRIX_BYTES(80,80)+MATRIX_BYTES(80,1),1000);method(m,b,b,bits(1e-9),9));
  STOPS(memory_,uint64_t m=dense(80),b=ak_matnew(80,1);fill_matrices(MATRIX_BYTES(80,80)+MATRIX_BYTES(80,1),3*80*16+80+300);method(m,b,b,bits(1e-9),9));
 }
 // Marks go through the operations that depend on the marked cell.
#define MARKED(h,i) (ak_cell_store(ak_mataddr(h,(i)/MAT(h)->c,(i)%MAT(h)->c),MAT(h)->v[i],1),h)
#define MARK_AT(h,i,j) ak_cell_load(ak_mataddr(h,i,j)).marked
 WORKS(uint64_t m=dense(2);m=MARKED(m,1);
  uint64_t p=ak_mat_tagged(m,dense(2),0).value;CHECK(MARK_AT(p,0,0)&&MARK_AT(p,0,1)&&!MARK_AT(p,1,0)&&!MARK_AT(p,1,1));
  p=ak_mat_tagged(dense(2),m,0).value;CHECK(!MARK_AT(p,0,0)&&MARK_AT(p,0,1)&&!MARK_AT(p,1,0)&&MARK_AT(p,1,1));
  p=ak_mat_tagged(m,dense(2),1).value;CHECK(!MARK_AT(p,0,0)&&MARK_AT(p,0,1)&&d(MAT(p)->v[1])==2);
  p=ak_mat_tagged(m,0,5).value;CHECK(MARK_AT(p,1,0)&&!MARK_AT(p,0,1));
  CHECK(!ak_mat_tagged(m,0,7).marked);m=MARKED(m,3);CHECK(ak_mat_tagged(m,0,7).marked==1);
  uint64_t v=VEC(1,2,3),w=VEC(4,5,6);v=MARKED(v,0);p=ak_mat_tagged(v,w,10).value;CHECK(!MARK_AT(p,0,0)&&MARK_AT(p,1,0)&&MARK_AT(p,2,0));
  p=ak_mat_tagged(w,v,10).value;CHECK(!MARK_AT(p,0,0)&&MARK_AT(p,1,0));
  CHECK(ak_mat_tagged(v,w,9).marked==1&&ak_mat_tagged(w,v,9).marked==1&&ak_mat_tagged(v,0,11).marked==1&&!ak_mat_tagged(w,0,11).marked);
  CHECK(ak_mat_tagged(v,0,12).value==3&&!ak_mat_tagged(v,0,12).marked));
 WORKS( // a new loss inside the operation marks every component
  uint64_t t=MATRIX(2,2,1e-300,0,0,1),p=ak_mat_tagged(t,t,0).value;CHECK(MARK_AT(p,0,0)&&MARK_AT(p,1,1));
  CHECK(ak_mat_tagged(VEC(1e-300),VEC(1e-300),9).marked==1);CHECK(ak_mat_tagged(MATRIX(2,2,1e-300,0,0,1e-300),0,3).marked==1);
  CHECK(ak_mat_tagged(MATRIX(2,2,1e-300,0,0,1e-300),0,18).value==2));
 for(int op=3;op<=21;op++)if(op==3||op==4||op==8||(op>=15&&op!=20))
  STOPS("AKSOLVER: underflow em dependencia numerica",uint64_t m=dense(2);ak_mat_tagged(MARKED(m,0),VEC(1,2),(uint64_t)op));
 STOPS("AKSOLVER: underflow em dependencia numerica",uint64_t b=VEC(1,2);ak_mat_tagged(dense(2),MARKED(b,0),15));
 // Interpolation.
 for(int k=0;k<2;k++){
  uint64_t(*method)(uint64_t,uint64_t,uint64_t)=k?ak_lagrange:ak_interplin;
  STOPS("AKFLUX: dimensoes incompativeis",method(VEC(1,2,3),VEC(1,2),bits(1)));
  STOPS("AKFLUX: dimensoes incompativeis",method(MATRIX(3,2,1,2,3,4,5,6),VEC(1,2,3),bits(1)));
  STOPS("AKFLUX: dimensoes incompativeis",method(VEC(1,2,3),MATRIX(3,2,1,2,3,4,5,6),bits(1)));
  STOPS("AKFLUX: consulta requer valor finito",method(VEC(1,2,3),VEC(1,2,3),bits(NAN)));
  STOPS("AKFLUX: consulta fora do intervalo",method(VEC(1,2,3),VEC(1,2,3),bits(4)));
  STOPS("AKFLUX: consulta fora do intervalo",method(VEC(1,2,3),VEC(1,2,3),bits(0)));
  STOPS("AKFLUX: dados devem ser finitos",method(VEC(1,2,3),VEC(1,NAN,3),bits(2)));
  STOPS("AKFLUX: dados devem ser finitos",method(VEC(1,NAN,3),VEC(1,2,3),bits(2)));
  STOPS("AKSOLVER: underflow em dependencia numerica",uint64_t x=VEC(1,2,3);method(MARKED(x,2),VEC(1,2,3),bits(1.5)));
 }
 WORKS(NEAR(ak_lagrange(VEC(0,1,2),VEC(0,1,4),bits(1.5)),2.25,0);NEAR(ak_interplin(VEC(0,1,2),VEC(0,1,4),bits(1.5)),2.5,0);
  uint64_t y=VEC(0,1,4);y=MARKED(y,0);uint64_t x=VEC(0,1,2);CHECK(ak_lagrange_tagged(x,y,bits(1.5)).marked==1&&!ak_lagrange_tagged(x,y,bits(1)).marked&&!ak_interplin_tagged(x,y,bits(1.5)).marked&&ak_interplin_tagged(x,y,bits(0.5)).marked==1));
 STOPS("AKFLUX: limite de precisao de Lagrange excedido", // 256 nodes whose exact differences use thousands of bits
  uint64_t x=ak_matnew(256,1),y=ak_matnew(256,1);for(int i=0;i<256;i++){MAT(x)->v[i]=bits(ldexp(1+i*DBL_EPSILON,8*i-1020>1000?1000:8*i-1020));MAT(y)->v[i]=bits(i%2?1e300:-1e-300);}ak_lagrange(x,y,bits(0.7)));
 done("AKTRIX, LU e interpolacao");
}
static void json_items(void){
 // An array of 2^31 items, without its memory: the number of items and the room,
 // both 4, are next to each other in the document.
 STOPS("limite de memoria de objetos de biblioteca excedido",uint64_t x=CALL(JSONPARSE,T("[1,2,3,4]"));uint32_t*word=(uint32_t*)(uintptr_t)x;int i=0;
  while(i<16&&(word[i]!=4||word[i+1]!=4))i++;
  CHECK(i<16);word[i]=word[i+1]=UINT32_C(1)<<31;CALL(JSONPUSH,x,CALL(JSONPARSE,T("5"))));
 done("array Json de 2^31 itens");
}
int __wrap_main(void){
 memory();lists();maps();objects();methods();marks();ending();foreign();debugger();files();numbers();exact();callbacks();systems();algebra();json_items();
 return failures!=0;
}
