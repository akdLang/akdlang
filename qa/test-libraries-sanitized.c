/* The libraries of libraries/ under ASan, UBSan and LeakSanitizer. Calls the
   functions as the compiled program does: words on the stack, the first
   argument at the highest address. Data that comes from outside (JSON, CSV,
   regular expressions, image files, connection texts) is also mutated: any
   answer is accepted, except memory errors, leaks and the end of the process. */
#ifndef _GNU_SOURCE
#define _GNU_SOURCE
#endif
#include <gmp.h>
#include <sys/mman.h>
#include <sys/wait.h>
// What AKMAG asks of GMP, seen also by the parent of a process that stops.
static struct work{long calls;size_t bits;}*work;
static void counted(mpz_srcptr r){size_t n=mpz_sizeinbase(r,2);if(work){work->calls++;if(n>work->bits)work->bits=n;}}
static void counted_fib(mpz_ptr r,unsigned long n){mpz_fib_ui(r,n);counted(r);}
static void counted_bin(mpz_ptr r,unsigned long n,unsigned long k){mpz_bin_uiui(r,n,k);counted(r);}
static void counted_mul(mpz_ptr r,mpz_srcptr x,mpz_srcptr y){mpz_mul(r,x,y);counted(r);}
static void counted_step(mpz_ptr r,mpz_srcptr x,unsigned long y){mpz_mul_ui(r,x,y);counted(r);}
#undef mpz_fib_ui
#undef mpz_bin_uiui
#undef mpz_mul
#undef mpz_mul_ui
#define mpz_fib_ui counted_fib
#define mpz_bin_uiui counted_bin
#define mpz_mul counted_mul
#define mpz_mul_ui counted_step
#define main akdlang_runtime_entry_unused
#include "../runtime_native.c"
#undef main
#include <assert.h>
enum {
#define AK(lib,name,...) L_##name,
#include "../libraries/libs.def"
#undef AK
};
enum {
#define AK(lib,name,...) N_##name,
#include "../libraries/libs_nativas.def"
#undef AK
};
static uint64_t roots[64];
static uint64_t call(int native,uint64_t index,size_t n,const uint64_t*args){
 uint64_t a[16]={0};
 for(size_t i=0;i<n;i++)a[15-i]=args[i];
 return native?ak_native_lib(a+15,index):ak_lib(a+15,index);
}
#define WORDS(...) (const uint64_t[]){0,##__VA_ARGS__}
#define CALL(name,...) call(0,L_##name,sizeof WORDS(__VA_ARGS__)/8-1,WORDS(__VA_ARGS__)+1)
#define NATIVE(name,...) call(1,N_##name,sizeof WORDS(__VA_ARGS__)/8-1,WORDS(__VA_ARGS__)+1)
#define T(s) ((uint64_t)(uintptr_t)(s))
#define SAME(h,s) assert(!strcmp(str(h),s))
#define NEAR(h,v,tol) assert(fabs(d(h)-(v))<=(tol))
static void collect(void){ak_gc_pending=1;ak_gc_point((uintptr_t)roots);}
static void done(const char*name){memset(roots,0,sizeof roots);collect();assert(!object_bytes);printf("PASS LIBS %s\n",name);fflush(stdout);}
static uint64_t vec(size_t n,const double*v){Mat*m=vec_new(n);for(size_t i=0;i<n;i++)vs(m,i,v[i]);return mh(m);}
#define VEC(...) vec(sizeof (double[]){__VA_ARGS__}/8,(double[]){__VA_ARGS__})
static uint32_t seed=20261215;
static uint32_t dice(uint32_t n){seed^=seed<<13;seed^=seed>>17;seed^=seed<<5;return seed%n;}
// A copy with up to four changes: another byte, a cut, a repeated piece.
static char*mutant(const char*s,size_t*n,int text){
 size_t k=*n,cap=2*k+16;char*p=malloc(cap);memcpy(p,s,k);
 for(uint32_t times=1+dice(4);times--&&k>1;){
  size_t at=dice((uint32_t)k);
  switch(dice(4)){
   case 0:p[at]=(char)dice(256);break;
   case 1:p[at]=s[dice((uint32_t)*n)];break;
   case 2:k=dice(8)?k:at+1;break;
   default:{size_t m=dice((uint32_t)(k-at));if(k+m<cap){memmove(p+at+m,p+at,k-at);k+=m;}}
  }
 }
 if(text)for(size_t i=0;i<k;i++)if(!p[i])p[i]=' ';
 p[k]=0;*n=k;
 return p;
}
// Callbacks in the convention of the compiled program.
__asm__(".text\n"
 "call_one:push %rbp;mov %rsp,%rbp;mov 16(%rbp),%rdi;and $-16,%rsp;call *target(%rip);xor %edx,%edx;leave;ret\n"
 "call_two:push %rbp;mov %rsp,%rbp;mov 24(%rbp),%rdi;mov 16(%rbp),%rsi;and $-16,%rsp;call *target(%rip);xor %edx,%edx;leave;ret\n");
extern char call_one[],call_two[];
uint64_t(*target)(uint64_t,uint64_t);
static uint64_t curve(uint64_t x,uint64_t y){(void)y;return bits((d(x)-2)*(d(x)-2)+3);}
static uint64_t bowl(uint64_t h,uint64_t y){(void)y;Mat*m=mat(h);double u=vg(m,0)-1,v=vg(m,1)+2;return bits(u*u+3*v*v);}
static uint64_t decay(uint64_t t,uint64_t y){(void)t;return bits(-d(y));}
static uint64_t swing(uint64_t t,uint64_t h){(void)t;Mat*m=mat(h);return VEC(vg(m,1),-vg(m,0));}

static void texts(void){
 uint64_t list=CALL(SPLIT,T("um,dois,,três"),T(","));roots[0]=list;
 for(int i=0;i<200;i++)CALL(LISTADD,list,T("ação"));
 collect();assert(CALL(LISTLEN,list)==204);SAME(CALL(LISTGET,list,3),"três");
 roots[1]=CALL(JOIN,list,T("--"));CALL(LISTSET,list,0,roots[1]);
 SAME(CALL(UPPER,T("maçã €😀")),"MAÇÃ €😀");SAME(CALL(STRREVERSE,T("aç😀")),"😀ça");SAME(CALL(SUBSTR,T("aç😀b"),1,2),"ç😀");
 SAME(CALL(STRREPLACE,T("aXbXX"),T("X"),T("yz")),"ayzbyzyz");SAME(CALL(TRIM,T(" \t a ")),"a");SAME(CALL(STRREPEAT,T("ab"),3),"ababab");
 assert((int64_t)CALL(STRFIND,T("abcabc"),T("ca"),0)==2&&(int64_t)CALL(STRRFIND,T("abc"),T("z"))==-1);
 done("AKSTR");
 assert((int64_t)CALL(PARSEINT,T("-ff"),16)==-255);SAME(CALL(TOBASE,(uint64_t)INT64_MIN,2),"-1000000000000000000000000000000000000000000000000000000000000000");
 for(int i=0;i<2000;i++){double v=d((uint64_t)dice(~0u)<<32|dice(~0u));if(isfinite(v)){double back=strtod(str(CALL(DOUBLESTR,bits(v),17)),NULL);assert(back==v);}}
 done("AKCONVERT");
 SAME(CALL(FMTNUM,bits(-1234567.891),2,T(","),T(".")),"-1.234.567,89");SAME(CALL(FMTMONEY,(uint64_t)-123456,T("R$ "),T(","),T(".")),"-R$ 1.234,56");
 CALL(FMTFIXED,bits(1.7976931348623157e308),17);SAME(CALL(CENTER,T("ç"),4,T("é")),"éçéé");SAME(CALL(ZEROFILL,(uint64_t)-7,5),"-00007");
 done("AKFORMAT");
 uint64_t t=CALL(DATEUTC,2024,2,29,12,30,15);
 SAME(CALL(TIMEFORMAT,t,T("%Y-%m-%d %H:%M:%S"),1),"2024-02-29 12:30:15");assert(CALL(TIMEPARSE,T("2024-02-29 12:30:15"),T("%Y-%m-%d %H:%M:%S"),1)==t);
 assert(CALL(ADDMONTHS,t,12)==CALL(DATEUTC,2025,2,28,12,30,15));
 for(int i=0;i<500;i++){size_t n=17;char*p=mutant("2024-02-29 %Y-%d%",&n,1);CALL(TIMEVALID,T(p),T("%Y-%m-%d"));free(p);}
 done("AKTIME");
}
static void files(void){
 assert(CALL(MKDIR,T("d"))&&!CALL(MKDIR,T("d"))&&*str(CALL(FILEERR)));
 assert(write_all("d/a","conteudo",8)&&CALL(FILECOPY,T("d/a"),T("d/b"))&&CALL(FILEMOVE,T("d/b"),T("d/c")));
 roots[0]=CALL(DIRLIST,T("d"));assert(CALL(LISTLEN,roots[0])==2);
 roots[1]=CALL(FILEOPEN,T("d/c"),T("r+"));assert(CALL(SEEK,roots[1],3)&&CALL(TELL,roots[1])==3);
 assert(!CALL(FILEOPEN,T("d/x"),T("r")));
 assert(!unlink("d/a")&&!unlink("d/c")&&CALL(RMDIR,T("d")));
 memset(roots,0,sizeof roots);
 collect();
 done("AKFILE");
}
static void documents(void){
 static const char json[]="{\"nome\":\"a\\u00e7\\ud83d\\ude00\",\"n\":[1,-2.5e3,true,null,{\"x\":[[],{}]}],\"g\":123456789012345678901}";
 roots[0]=CALL(JSONPARSE,T(json));assert(roots[0]);
 roots[1]=CALL(JSONGET,roots[0],T("n"));
 CALL(JSONPUSH,roots[1],roots[0]);CALL(JSONSET,roots[0],T("n"),roots[1]);CALL(JSONSET,roots[0],T("novo"),roots[0]);
 collect();
 assert(CALL(JSONLEN,CALL(JSONFIND,roots[0],T("/novo/n")))==6);CALL(JSONREMOVE,roots[1],0);CALL(JSONDELETE,roots[0],T("nome"));
 roots[2]=CALL(JSONPARSE,CALL(JSONPRETTY,roots[0],2));assert(CALL(JSONEQUAL,roots[0],roots[2]));
 int good=0;
 for(int i=0;i<20000;i++){size_t n=sizeof json-1;char*p=mutant(json,&n,1);uint64_t h=CALL(JSONPARSE,T(p));if(h){good++;assert(CALL(JSONEQUAL,h,CALL(JSONPARSE,CALL(JSONSTR,h))));}else assert(*str(CALL(JSONERR)));free(p);if(i%100==0)collect();}
 assert(good>100);
 char*deep=memset(calloc(100001,1),'[',100000);assert(!CALL(JSONPARSE,T(deep)));free(deep);
 done("AKJSON");
 static const char csv[]="a,b,\"c \"\"x\"\"\"\r\n1,\"linha\ndupla\",3\n4,5,\n";
 roots[0]=CALL(CSVPARSE,T(csv),T(","),1);assert(CALL(CSVROWS,roots[0])==2);
 for(int i=0;i<100;i++)CALL(CSVADDROW,roots[0]);
 CALL(CSVSETCELL,roots[0],101,2,T("fim;"));collect();SAME(CALL(CSVCELL,roots[0],101,2),"fim;");
 good=0;
 for(int i=0;i<20000;i++){size_t n=sizeof csv-1;char*p=mutant(csv,&n,1);uint64_t h=CALL(CSVPARSE,T(p),T(","),dice(2));if(h){good++;CALL(CSVSTR,h,T(";"));}free(p);if(i%100==0)collect();}
 assert(good>100);
 done("AKCSV");
}
static void expressions(void){
 assert(NATIVE(REGEXVALID,T("a")));
 static const char rx[]="(?<ano>\\d{4})-([a-zç]+|\\p{L}*?)(?=x)\\1?[^a-f]$";
 static const char text[]="2024-abcx 1999-çx çé😀 aaaaaaaaaaaaaaaaaaaaaaaaaaaa";
 for(int i=0;i<8000;i++){
  size_t n=sizeof rx-1,m=sizeof text-1;char*p=mutant(rx,&n,1),*q=mutant(text,&m,1);
  if(CALL(STRVALID,T(p))&&CALL(STRVALID,T(q))&&NATIVE(REGEXVALID,T(p))){NATIVE(REGEXALL,T("[a-z]*"),T(q));NATIVE(REGEXREPLACE,T("(\\d)|ç"),T(q),T("<$1>"));}
  free(p);free(q);if(i%100==0)collect();
 }
 roots[0]=NATIVE(REGEXGROUPS,T("(\\d+)-(x)?(y)"),T("..12-y"));assert(CALL(LISTLEN,roots[0])==4);SAME(CALL(LISTGET,roots[0],1),"12");
 done("AKREGEX");
 SAME(NATIVE(SHA256,T("abc")),"ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad");
 const uint64_t key=T("000102030405060708090a0b0c0d0e0f101112131415161718191a1b1c1d1e1f");
 for(int i=0;i<200;i++){
  roots[0]=NATIVE(AESENCRYPT,key,T("segredo ç"),T("contexto"));SAME(NATIVE(AESDECRYPT,key,roots[0],T("contexto")),"segredo ç");
  size_t n=strlen(str(roots[0]));char*p=mutant(str(roots[0]),&n,1);if(strcasecmp(p,str(roots[0])))assert(!NATIVE(AESVERIFY,key,T(p),T("contexto")));free(p);
 }
 done("AKCRYPTO");
}
static void services(void){
 roots[0]=NATIVE(DBOPEN,T("sqlite"),T("banco.db"),1000);assert(roots[0]);
 assert((int64_t)NATIVE(DBEXEC,roots[0],T("create table t(a integer,b text,c real,d blob)"),0)>=0);
 roots[1]=CALL(JSONPARSE,T("[1,\"ç'--\",2.5,null]"));
 for(int i=0;i<50;i++)assert(NATIVE(DBEXEC,roots[0],T("insert into t values(?,?,?,?)"),roots[1])==1);
 roots[2]=NATIVE(DBQUERY,roots[0],T("select * from t"),0);collect();
 assert(NATIVE(DBROWS,roots[2])==50&&NATIVE(DBISNULL,roots[2],49,3));SAME(NATIVE(DBTEXT,roots[2],49,1),"ç'--");
 roots[3]=NATIVE(DBJSON,roots[2]);
 static const char sql[]="select a,b as x,count(*) from t where b='ç' and c>1.5 group by 1,2 -- fim";
 for(int i=0;i<3000;i++){size_t n=sizeof sql-1;char*p=mutant(sql,&n,1);NATIVE(DBQUERY,roots[0],T(p),0);free(p);if(i%100==0)collect();}
 static const char options[]="host='127.0.0.1' port=1 user=u password='a\\'b' dbname=x";
 for(int i=0;i<3000;i++){size_t n=sizeof options-1;char*p=mutant(options,&n,1);Options o;options_parse(&o,p);free(o.text);free(p);}
 NATIVE(DBCLOSE,roots[0]);
 done("AKDB");
 roots[0]=NATIVE(TCPLISTEN,T("127.0.0.1"),0,1000);assert(roots[0]);
 roots[1]=NATIVE(TCPCONNECT,T("127.0.0.1"),NATIVE(NETPORT,roots[0]),1000);roots[2]=NATIVE(TCPACCEPT,roots[0]);assert(roots[1]&&roots[2]);
 assert(NATIVE(NETSEND,roots[1],T("linha ç\r\nresto")));SAME(NATIVE(NETRECVLINE,roots[2],100),"linha ç");SAME(NATIVE(NETRECV,roots[2],100),"resto");
 NATIVE(NETCLOSE,roots[1]);NATIVE(NETRECV,roots[2],10);assert(NATIVE(NETEOF,roots[2]));
 roots[3]=NATIVE(UDPOPEN,T("127.0.0.1"),0,1000);assert(NATIVE(UDPSEND,roots[3],T("127.0.0.1"),NATIVE(NETPORT,roots[3]),T("oi")));SAME(NATIVE(UDPRECV,roots[3]),"oi");
 assert(!NATIVE(HTTPGET,T("http://127.0.0.1:1/"),1000));SAME(NATIVE(URLENCODE,T("a ç&")),"a%20%C3%A7%26");
 done("AKNET");
 assert(CALL(SETENV,T("AKD_TESTE"),T("ç"))&&CALL(HASENV,T("AKD_TESTE")));SAME(CALL(ENV,T("AKD_TESTE")),"ç");
 CALL(CWD);CALL(HOSTNAME);CALL(OSVERSION);CALL(MEMFREE);CALL(CPUCOUNT);assert(CALL(PID)==(uint64_t)getpid());
 done("AKSYS");
}
static void science(void){
 uint64_t axis=VEC(1,2,-2),p=VEC(3,4,5);
 NEAR(CALL(DISTANCE,CALL(TRANSFORM,CALL(ROTAXIS,axis,bits(0.9)),p),CALL(QUATROTATE,CALL(QUATAXIS,axis,bits(0.9)),p)),0,1e-14);
 Mat*square=mat_new(4,2);const double xy[]={0,0,2,0,2,2,0,2};for(size_t i=0;i<8;i++)vs(square,i,xy[i]);
 NEAR(CALL(POLYGONAREA,mh(square)),4,0);assert(CALL(INPOLYGON,mh(square),VEC(1,1)));
 done("AKGEOMATH");
 NEAR(CALL(UNITCONVERT,bits(100),T("km/h"),T("m/s")),100/3.6,1e-13);
 for(int i=0;i<20000;i++){size_t n=17;char*q=mutant("kg*m^2/s^2/mmol^2",&n,1);CALL(UNITVALID,T(q));free(q);if(i%1000==0)collect();}
 done("AKUNIT");
 NEAR(CALL(RSERIES,VEC(1,2,3)),6,0);NEAR(CALL(PHYSCONST,T("c")),299792458,0);CALL(LORENTZ,bits(1),VEC(1,0,0),VEC(0,1,0),VEC(0,0,1));CALL(ELASTIC,bits(1),bits(2),bits(3),bits(4));
 done("AKPHYS");
 uint64_t state=CALL(ORBITSTATE,VEC(7e6,0.1,1,2,3,4),bits(3.986e14));NEAR(CALL(DISTANCE,VEC(7,0.1),VEC(d(mat(CALL(ORBITELEMENTS,state,bits(3.986e14)))->v[0])/1e6,0.1)),0,1e-9);
 NEAR(CALL(KEPLER,bits(0.2),bits(0.99)),1.066997365282,1e-12);
 done("AKASTRO");
 target=curve;NEAR(CALL(MINIMIZE1,T(call_one),bits(-9),bits(9),bits(1e-9),100),2,1e-7);
 target=bowl;
 for(int k=0;k<2;k++){uint64_t at=k?CALL(GRADMIN,T(call_one),VEC(5,5),bits(1e-6),100):CALL(MINIMIZE,T(call_one),VEC(5,5),bits(1e-9),1000);NEAR(d(mat(at)->v[0])==0?0:mat(at)->v[0],1,1e-5);NEAR(mat(at)->v[1],-2,1e-5);}
 done("AKOPT");
 target=decay;NEAR(CALL(ODERK4,T(call_two),bits(0),bits(1),bits(1),100),exp(-1),1e-9);
 target=swing;NEAR(mat(CALL(ODEADAPT,T(call_two),bits(0),VEC(1,0),bits(5),bits(1e-10),1000))->v[0],cos(5),1e-8);CALL(ODEPATH,T(call_two),bits(0),VEC(1,0),bits(5),100);CALL(ODEHEUNSYS,T(call_two),bits(0),VEC(1,0),bits(5),100);
 done("AKODE");
 for(size_t n=1;n<=4096;n=n<40?n+1:n*2-n%7){
  Mat*m=vec_new(n);for(size_t i=0;i<n;i++)vs(m,i,(double)dice(1000));
  Mat*back=mat(CALL(IFFTREAL,CALL(FFT,mh(m))));for(size_t i=0;i<n;i++)assert(fabs(vg(m,i)-vg(back,i))<1e-8);
  collect();
 }
 done("AKFFT");
 CALL(CONVOLVE,VEC(1,2,3),VEC(1,1));CALL(CORRELATE,VEC(1),VEC(1,1,4));CALL(FILTERIIR,VEC(1,2,3),VEC(1,0.5),VEC(1,2,3,4));CALL(FILTERIIR,VEC(1),VEC(1,0.5,1),VEC(1));CALL(MEDIANFILTER,VEC(1,2),9);CALL(MOVINGAVG,VEC(1,2),9);CALL(RESAMPLE,VEC(1,2),7);CALL(DECIMATE,VEC(1,2,3),2);
 done("AKSIGNAL");
}
static void images(void){
 static const char*const kinds[]={"i.png","i.jpg","i.bmp","i.ppm"};
 roots[0]=CALL(IMGNEW,13,7,0x10203040);for(int i=0;i<60;i++)CALL(IMGSET,roots[0],dice(13),dice(7),dice(~0u));
 int good=0;
 for(int k=0;k<4;k++){
  assert(NATIVE(IMGSAVE,roots[0],T(kinds[k])));
  size_t n;char*s=read_all(kinds[k],1<<20,&n);assert(s);
  for(int i=0;i<2000;i++){
   size_t m=n;char*p=mutant(s,&m,0);FILE*f=fopen("mutante","wb");fwrite(p,1,m,f);fclose(f);free(p);
   uint64_t h=NATIVE(IMGLOAD,T("mutante"));if(h){good++;CALL(IMGGRAY,h);}
   if(i%20==0)collect();
  }
  free(s);
 }
 assert(good>100);
 for(int i=0;i<200;i++){roots[1]=CALL(IMGRESIZE,roots[0],1+dice(40),1+dice(40));roots[1]=CALL(IMGTURN,roots[1],bits(dice(100)/7.0),0xff);CALL(IMGNEAREST,roots[1],1+dice(40),1+dice(40));CALL(IMGEDGES,CALL(IMGROTATE,roots[1],dice(4)));collect();}
 CALL(IMGBLUR,roots[0],bits(9.9));CALL(IMGSHARPEN,roots[0]);
 done("AKPIXEL");
}
static uint64_t ones(unsigned long n){AkBig*p=bnew();mpz_setbit(p->z,n);mpz_sub_ui(p->z,p->z,1);return bdone(p);}
static void leave(void){_exit(2);} // the process stops halfway: its leaks are not counted
// The call must stop with the error of the limit. Returns the calls of GMP.
static long refused(uint64_t index,uint64_t x,uint64_t y){
 fflush(NULL);*work=(struct work){0};
 pid_t child=fork();assert(child>=0);
 if(!child){atexit(leave);assert(freopen("erro","w",stderr));setvbuf(stderr,NULL,_IONBF,0);call(0,index,2,WORDS(x,y)+1);_exit(0);}
 int status;assert(waitpid(child,&status,0)==child&&WIFEXITED(status)&&WEXITSTATUS(status)==2);
 char text[200]={0};FILE*f=fopen("erro","r");assert(f&&fread(text,1,sizeof text-1,f));fclose(f);unlink("erro");
 assert(strstr(text,"limite de precisao AKMAG excedido"));
 return work->calls;
}
static void exact(void){
 work=mmap(NULL,sizeof *work,PROT_READ|PROT_WRITE,MAP_SHARED|MAP_ANONYMOUS,-1,0);assert(work!=MAP_FAILED);
 // The size is refused before any product.
 assert(!refused(L_BIGFIBONACCI,23602,0)&&!refused(L_BIGFIBONACCI,INT64_MAX,0));
 assert(!refused(L_BIGCATALAN,8203,0)&&!refused(L_BIGCATALAN,INT64_MAX,0));
 roots[0]=ones(16384);roots[1]=ones(16383);
 assert(!refused(L_BIGLCM,roots[0],roots[1]));
 // Or while it grows, with one factor beyond the limit at most.
 assert(refused(L_BIGPERMUTATION,INT64_MAX,INT64_MAX)<=BIG_BITS/62+1&&work->bits<=BIG_BITS+64);
 assert(refused(L_BIGCOMBINATION,INT64_MAX,INT64_MAX/2)<=BIG_BITS&&work->bits<=BIG_BITS+64);
 // The largest results are accepted, so the counters do see the calls.
 *work=(struct work){0};CALL(BIGFIBONACCI,23601);assert(work->calls==1&&work->bits==BIG_BITS);
 *work=(struct work){0};CALL(BIGCATALAN,8202);assert(work->calls==1);
 *work=(struct work){0};CALL(BIGLCM,ones(8192),ones(8191));assert(work->calls==1&&work->bits==BIG_BITS-1);
 assert(!munmap(work,sizeof *work));work=NULL;
 done("AKMAG");
}
int main(void){
 ak_stack_top=(uintptr_t)(roots+64);
 texts();files();documents();expressions();services();science();images();exact();
 gc_finish();assert(!gc_bytes&&gc_allocated==gc_freed);
 puts("PASS LIBS all memory returned");
}
