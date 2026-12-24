/* Failures, limits and domains of the libraries embedded in every program.
   See qa/falhas.h. */
#include "falhas.h"
#include <sys/statvfs.h>
uint64_t ak_file(uint64_t,uint64_t,uint64_t),ak_mataddr(uint64_t,uint64_t,uint64_t),ak_adv(uint64_t,uint64_t,uint64_t);
WRAP(void*,malloc,NULL,(size_t n),n)
WRAP(void*,calloc,NULL,(size_t n,size_t k),n,k)
WRAP(void*,realloc,NULL,(void*p,size_t n),p,n)
WRAP(int,ferror,1,(FILE*f),f)
WRAP(int,fstat,-1,(int fd,struct stat*s),fd,s)
WRAP(int,access,-1,(const char*p,int m),p,m)
WRAP(ssize_t,read,-1,(int fd,void*p,size_t n),fd,p,n)
WRAP(ssize_t,write,-1,(int fd,const void*p,size_t n),fd,p,n)
WRAP(int,fchmod,-1,(int fd,mode_t m),fd,m)
WRAP(int,close,-1,(int fd),fd)
WRAP(int,rename,-1,(const char*x,const char*y),x,y)
WRAP(struct dirent*,readdir,NULL,(DIR*p),p)
WRAP(FILE*,fopen,errno?NULL:__real_fopen("/dev/null","r"),(const char*p,const char*m),p,m)
WRAP(int,clock_gettime,-1,(clockid_t c,struct timespec*t),c,t)
WRAP(struct tm*,gmtime_r,NULL,(const time_t*t,struct tm*x),t,x)
WRAP(int,nanosleep,-1,(const struct timespec*t,struct timespec*r),t,r)
WRAP(int,setenv,-1,(const char*n,const char*v,int o),n,v,o)
WRAP(char*,getcwd,NULL,(char*p,size_t n),p,n)
WRAP(ssize_t,readlink,-1,(const char*p,char*b,size_t n),p,b,n)
// Code 0: the function works, but leaves the underflow flag of the processor on.
WRAP(int,fseeko,errno?-1:(feraiseexcept(FE_UNDERFLOW),__real_fseeko(f,at,w)),(FILE*f,off_t at,int w),f,at,w)
CALLBACKS
#define MB (1024UL*1024)
static uint64_t text_of_size(size_t n){char*p=malloc(n+1);memset(p,'a',n);p[n]=0;uint64_t h=ak_string(T(p),T(""),0);free(p);return h;}

static void support(void){
 STOPS("StrList nulo ou nao inicializado",CALL(LISTLEN,0));
 STOPS("objeto de biblioteca invalido",CALL(CSVROWS,CALL(LISTNEW)));
 STOPS("memoria insuficiente",fault(malloc,1,ENOMEM);CALL(LISTADD,CALL(LISTNEW),T("a")));
 STOPS("memoria insuficiente",fault(realloc,2,ENOMEM);CALL(LISTADD,CALL(LISTNEW),T("a"))); // the first one is the table of the collector
 STOPS("memoria insuficiente",uint64_t l=CALL(LISTNEW);CALL(LISTADD,l,T("a"));fault(realloc,1,ENOMEM);CALL(JOIN,l,T(",")));
 STOPS("limite de memoria de objetos de biblioteca excedido",uint64_t l=CALL(LISTNEW),s=text_of_size(60*MB);for(;;)CALL(LISTADD,l,s));
 STOPS("limite de memoria Str excedido",uint64_t l=CALL(LISTNEW),s=text_of_size(40*MB);CALL(LISTADD,l,s);CALL(LISTADD,l,s);CALL(JOIN,l,T("")));
 STOPS("limite de memoria Str excedido",CALL(STRREPEAT,T("ab"),32*MB));
 // read_all and write_all, through AKJSON.
 FILE_TEXT("j.json","[1,2]");
#define READ_ERROR(path,reason,...) WORKS(__VA_ARGS__;CHECK(!CALL(JSONREAD,T(path)));SAME(CALL(JSONERR),path ": " reason))
#define WRITE_ERROR(path,reason,...) WORKS(uint64_t j=CALL(JSONPARSE,T("[7]"));__VA_ARGS__;CHECK(!CALL(JSONWRITE,j,T(path)));SAME(CALL(JSONERR),path ": " reason))
 READ_ERROR("ausente.json","No such file or directory",(void)0);
 READ_ERROR("/","Is a directory",(void)0);
 READ_ERROR("/","Is a directory",fault(fstat,1,EIO));
 READ_ERROR("j.json","Cannot allocate memory",uint64_t s=0;(void)s;fault(realloc,1,ENOMEM));
 READ_ERROR("j.json","Input/output error",fault(ferror,1,0));
 {int fd=open("grande.json",O_WRONLY|O_CREAT|O_TRUNC,0644);if(ftruncate(fd,64*MB+1))exit(1);close(fd);}
 READ_ERROR("grande.json","File too large",(void)0);
 unlink("grande.json");
 WORKS(SAME(CALL(JSONSTR,CALL(JSONREAD,T("j.json"))),"[1,2]"));
 WRITE_ERROR("/tmp","Is a directory",(void)0);
 WRITE_ERROR("/dev/null","Invalid argument",(void)0);
 WRITE_ERROR("j.json","Permission denied",fault(access,1,EACCES));
 WRITE_ERROR("nao/existe.json","No such file or directory",(void)0);
 WRITE_ERROR("j.json","No space left on device",fault(write,1,ENOSPC));
 WRITE_ERROR("j.json","Operation not permitted",fault(fchmod,1,EPERM));
 WRITE_ERROR("j.json","Input/output error",fault(close,1,EIO));
 WRITE_ERROR("j.json","No space left on device",fault(write,1,ENOSPC);fault(close,1,EIO)); // the first reason stays
 WRITE_ERROR("j.json","Read-only file system",fault(rename,1,EROFS));
 // After each failure the old content is intact and nothing else is left.
 WORKS(SAME(CALL(JSONSTR,CALL(JSONREAD,T("j.json"))),"[1,2]");uint64_t l=CALL(DIRLIST,T("."));SAME(CALL(JOIN,l,T(",")),"j.json"));
 WORKS( // an interrupted write continues, the mode and the link are kept
  CHECK(!chmod("j.json",0600)&&!symlink("j.json","elo.json"));uint64_t j=CALL(JSONPARSE,T("[7]"));fault(write,1,EINTR);CHECK(CALL(JSONWRITE,j,T("elo.json"))==1);
  SAME(CALL(JSONSTR,CALL(JSONREAD,T("j.json"))),"[7]");struct stat s;CHECK(!lstat("elo.json",&s)&&S_ISLNK(s.st_mode)&&!stat("j.json",&s)&&(s.st_mode&0777)==0600);CHECK(!unlink("elo.json")));
 WORKS(umask(027);CHECK(CALL(JSONWRITE,CALL(JSONPARSE,T("{}")),T("novo.json"))==1);struct stat s;CHECK(!stat("novo.json",&s)&&(s.st_mode&0777)==0640);unlink("novo.json"));
 done("objetos, leitura e escrita de arquivos");
}
static void texts(void){
 // Letters at the limits of every interval that has upper and lower case.
#define UP(x,y) SAME(CALL(UPPER,T(x)),y)
#define LOW(x,y) SAME(CALL(LOWER,T(x)),y)
 WORKS(UP("az{`","AZ{`");UP("àþ÷ß","ÀÞ÷ß");UP("µÿ","ΜŸ");UP("āįĳķŋŷ","ĀĮĲĶŊŶ");UP("ıĸŸ","ıĸŸ");UP("ẁẕẖạỿ","ẀẔẖẠỾ");UP("ἀ","ἀ");UP("ѡҁ҂ҋҿӀ","ѠҀ҂ҊҾӀ");
  UP("ĺňźžſƀ","ĹŇŹŽSƀ");UP("άέίΰ","ΆΈΊΰ");UP("ςαϋόύώϐ","ΣΑΫΌΎΏϐ");UP("аяѐџѠ","АЯЀЏѠ"));
 WORKS(LOW("AZ[@","az[@");LOW("ÀÞ×ß","àþ×ß");LOW("Ÿİẞ","ÿiß");LOW("ĀĮĲĶŊŶ","āįĳķŋŷ");LOW("ĸıƀ","ĸıƀ");LOW("ẀẔẖẠỾἀ","ẁẕẖạỿἀ");LOW("ѠҀ҂ҊҾӀ","ѡҁ҂ҋҿӀ");
  LOW("ĹŇŹŽſ","ĺňźžſ");LOW("ΆΈΊ·","άέί·");LOW("ΑΫά΢","αϋά΢");LOW("ΌΎΏΐ","όύώΐ");LOW("АЯЀЏа","аяѐџа"));
 WORKS(SAME(CALL(TRIM,T("\t\r \xc2\x85\xc2\xa0\xe1\x9a\x80\xe2\x80\x80\xe2\x80\x8a" "a b" "\xe2\x80\xa8\xe2\x80\xa9\xe2\x80\xaf\xe2\x81\x9f\xe3\x80\x80")),"a b");
  SAME(CALL(TRIM,T("\x08" "a\x0e")),"\x08" "a\x0e");SAME(CALL(TRIM,T("\xe2\x80\x8b")),"\xe2\x80\x8b");SAME(CALL(TRIM,T("\xe2\x80\xab" "a\xe1\x9f\xbf")),"\xe2\x80\xab" "a\xe1\x9f\xbf"));
 WORKS(CHECK((int64_t)CALL(STRRFIND,T("abcab"),T("ab"))==3&&(int64_t)CALL(STRRFIND,T("ab"),T("abc"))==-1&&(int64_t)CALL(STRRFIND,T("xa"),T("b"))==-1&&CALL(STRRFIND,T("aç"),T(""))==2));
 WORKS(CHECK((int64_t)CALL(STRICMP,T("ABC"),T("abd"))==-1&&CALL(STRICMP,T("abd"),T("ABC"))==1&&(int64_t)CALL(STRICMP,T("ab"),T("ABC"))==-1&&CALL(STRICMP,T("ABC"),T("ab"))==1&&!CALL(STRICMP,T("Ação"),T("aÇÃO"))));
 WORKS(CHECK(CALL(ENDSWITH,T("abc"),T("bc"))==1&&!CALL(ENDSWITH,T("abc"),T("bd"))&&!CALL(ENDSWITH,T("c"),T("bc")));
  SAME(CALL(STRREPEAT,T(""),100*MB),"");SAME(CALL(STRREPEAT,T("ab"),0),"");SAME(CALL(STRREPEAT,T("ab"),2),"abab"));
 STOPS("quantidade de repeticoes negativa",CALL(STRREPEAT,T("a"),(uint64_t)-1));
 // UTF-8: truncated, overlong, surrogate and above U+10FFFF.
 static const char*const wrong[]={"\x80","\xc1\x81","\xe0\x9f\xbf","\xed\xa0\x80","\xf0\x8f\xbf\xbf","\xf4\x90\x80\x80","\xf5\x80\x80\x80","\xe2\x82","\xc3(","\xf0\x9f\x98("};
 for(size_t i=0;i<sizeof wrong/sizeof*wrong;i++){WORKS(CHECK(!CALL(STRVALID,T(wrong[i]))));STOPS("texto UTF-8 invalido",CALL(STRLEN,T(wrong[i])));}
 WORKS(CHECK(CALL(STRVALID,T("\xe0\xa0\x80\xed\x9f\xbf\xee\x80\x80\xf0\x90\x80\x80\xf4\x8f\xbf\xbf"))==1&&CALL(STRLEN,T("\xe0\xa0\x80\xed\x9f\xbf\xee\x80\x80\xf0\x90\x80\x80\xf4\x8f\xbf\xbf"))==5));
 done("AKSTR e UTF-8");
 // AKCONVERT
 static const struct{const char*s;int base,ok;int64_t v;}ints[]={{"-ff",16,1,-255},{"0XfF",16,1,255},{"0b101",2,1,5},{"0o17",8,1,15},{"0b1",16,1,0xb1},{"0x1",10,0,0},{"0o7",10,0,0},{"zZ",36,1,1295},{"a[",16,0,0},{"a{",36,0,0},{"@",36,0,0},{"/",10,0,0},{"",10,0,0},{"+",10,0,0},{"-0",10,1,0},{"-9223372036854775808",10,1,INT64_MIN},{"9223372036854775808",10,0,0},{"99999999999999999999999",10,0,0}};
 for(size_t i=0;i<sizeof ints/sizeof*ints;i++)WORKS(CHECK((int)CALL(CANINT,T(ints[i].s),(uint64_t)ints[i].base)==ints[i].ok);if(ints[i].ok)CHECK((int64_t)CALL(PARSEINT,T(ints[i].s),(uint64_t)ints[i].base)==ints[i].v));
 STOPS("texto Int invalido para a base",CALL(PARSEINT,T("12"),2));STOPS("texto Int fora do intervalo",CALL(PARSEINT,T("9223372036854775808"),10));
 for(int i=0;i<2;i++){STOPS("base numerica entre 2 e 36",CALL(PARSEINT,T("1"),i?1:37));STOPS("base numerica entre 2 e 36",CALL(TOBASE,1,i?1:37));STOPS("quantidade de digitos entre 0 e 64",CALL(TOHEX,1,i?(uint64_t)-1:65));STOPS("digitos significativos entre 0 e 17",CALL(DOUBLESTR,bits(1),i?(uint64_t)-1:18));}
 static const struct{const char*s;int ok;}doubles[]={{"+1.5",1},{"-1",1},{"1.",1},{".5",1},{".",0},{"",0},{"1e5",1},{"1E+5",1},{"1e-5",1},{"1e",0},{"1e+",0},{"1e5x",0},{"1.5:",0},{"1/2",0},{"1.2.3",0},{"1e/",0},{"1e999",0},{"inf",0},{"0x10",0},{"1 ",0}};
 for(size_t i=0;i<sizeof doubles/sizeof*doubles;i++)WORKS(CHECK((int)CALL(CANDOUBLE,T(doubles[i].s))==doubles[i].ok));
 static const struct{const char*s;int v;}bools[]={{"TRUE",1},{"true",1},{"1",1},{"FALSE",0},{"false",0},{"0",0},{"True",-1}};
 for(size_t i=0;i<7;i++)WORKS(CHECK((int)CALL(CANBOOL,T(bools[i].s))==(bools[i].v>=0));if(bools[i].v>=0)CHECK((int)CALL(PARSEBOOL,T(bools[i].s))==bools[i].v));
 STOPS("texto Bool invalido",CALL(PARSEBOOL,T("sim")));
 WORKS(SAME(CALL(DOUBLESTR,bits(NAN),0),"nan");SAME(CALL(DOUBLESTR,bits(-INFINITY),0),"-inf");SAME(CALL(DOUBLESTR,bits(0),0),"0");SAME(CALL(DOUBLESTR,bits(0.1),0),"0.1");SAME(CALL(DOUBLESTR,bits(1e15),0),"1000000000000000");SAME(CALL(DOUBLESTR,bits(1e16),0),"1e+16");SAME(CALL(DOUBLESTR,bits(1e-5),0),"0.00001");SAME(CALL(DOUBLESTR,bits(1e-6),0),"1e-06");SAME(CALL(DOUBLESTR,bits(0.1+0.2),0),"0.30000000000000004"));
 for(int i=0;i<2;i++){STOPS("largura de campo invalida",CALL(PADLEFT,T("a"),i?(uint64_t)-1:64*MB+1,T(" ")));STOPS("quantidade de digitos entre 0 e 200",CALL(ZEROFILL,1,i?(uint64_t)-1:201));}
 done("AKCONVERT e AKFORMAT");
}
static void times(void){
 STOPS("relogio do sistema indisponivel",fault(clock_gettime,1,EINVAL);CALL(NOW));
 STOPS("data fora do intervalo",fault(gmtime_r,1,EOVERFLOW);CALL(TIMEISO,0));
 STOPS("ano entre 1 e 9999",CALL(ISLEAP,0));STOPS("ano entre 1 e 9999",CALL(ISLEAP,10000));
 STOPS("mes entre 1 e 12",CALL(DAYSINMONTH,2024,0));STOPS("mes entre 1 e 12",CALL(DAYSINMONTH,2024,13));
 STOPS("instante fora dos anos 1 a 9999",CALL(TIMEISO,(uint64_t)-62135596801));STOPS("instante fora dos anos 1 a 9999",CALL(TIMEISO,253402300800));
 WORKS(SAME(CALL(TIMEISO,(uint64_t)-62135596800),"0001-01-01T00:00:00Z");SAME(CALL(TIMEISO,253402300799),"9999-12-31T23:59:59Z"));
 static const int days[][6]={{2023,2,29,0,0,0},{2024,2,30,0,0,0},{2024,1,0,0,0,0},{2024,4,31,0,0,0}};
 for(int i=0;i<4;i++)STOPS("dia invalido para o mes",CALL(DATEUTC,(uint64_t)days[i][0],(uint64_t)days[i][1],(uint64_t)days[i][2],0,0,0));
 static const int hours[][3]={{-1,0,0},{24,0,0},{0,-1,0},{0,60,0},{0,0,-1},{0,0,60}};
 for(int i=0;i<6;i++)STOPS("hora invalida",CALL(DATEUTC,2024,1,1,(uint64_t)(int64_t)hours[i][0],(uint64_t)(int64_t)hours[i][1],(uint64_t)(int64_t)hours[i][2]));
 WORKS(CHECK(CALL(DATEUTC,2024,2,29,23,59,59)==1709251199);CHECK((int64_t)CALL(DATEUTC,1,1,1,0,0,0)==-62135596800));
 // Local hours that the clock skips: one hour, half an hour and a whole day.
 STOPS("hora local inexistente",__real_setenv("TZ","EST5EDT,M3.2.0,M11.1.0",1);tzset();CALL(DATELOCAL,2024,3,10,2,30,0));
 STOPS("hora local inexistente",__real_setenv("TZ","LHS-10:30LHD-11,M10.1.0/2,M4.1.0/2",1);tzset();CALL(DATELOCAL,2024,10,6,2,15,0));
 STOPS("hora local inexistente",__real_setenv("TZ","AAA11BBB-13,M10.1.0/0,M4.1.0/0",1);tzset();CALL(DATELOCAL,2024,10,6,12,0,0));
 WORKS(__real_setenv("TZ","AAA3",1);tzset();CHECK(CALL(DATELOCAL,1970,1,1,0,0,0)==10800);SAME(CALL(TIMEFORMAT,0,T("%d %H %z"),0),"31 21 -0300");CHECK((int64_t)CALL(UTCOFFSET,0)==-10800);
  __real_setenv("TZ","AAA-5:30",1);tzset();SAME(CALL(TIMEFORMAT,0,T("%H:%M %z %%"),0),"05:30 +0530 %"));
 STOPS("formato de data aceita %Y %m %d %H %M %S %j %w %z e %%",CALL(TIMEFORMAT,0,T("%q"),1));
 STOPS("formato de data aceita %Y %m %d %H %M %S %j %w %z e %%",CALL(TIMEFORMAT,0,T("%"),1));
 STOPS("parte de data: year, month, day, hour, minute, second, weekday ou yearday",CALL(TIMEPART,0,T("week"),1));
 static const struct{const char*s,*f;int64_t t;}read[]={ // -1: invalid
  {"1970-01-02","%Y-%m-%d",86400},{"100%1970-01-01","100%%%Y-%m-%d",0},{"100x1970-01-01","100%%%Y-%m-%d",-1},{"1970/01-02","%Y-%m-%d",-1},{"1970-01-0","%Y-%m-%d",-1},{"1970-01-0:","%Y-%m-%d",-1},{"1970-01-02 ","%Y-%m-%d",-1},
  {"19700102T00Z","%Y%m%dT%H%z",86400},{"19700102+0100","%Y%m%d%z",82800},{"19700102-01:30","%Y%m%d%z",91800},{"19700102*0100","%Y%m%d%z",-1},{"19700102+01x0","%Y%m%d%z",-1},{"19700102+01/0","%Y%m%d%z",-1},{"19700102+2400","%Y%m%d%z",-1},{"19700102+0060","%Y%m%d%z",-1},{"19700102ZZ","%Y%m%d%z%z",-1},
  {"197001021970","%Y%m%d%Y",-1},{"1970-01","%Y-%m",-1},{"0000-01-01","%Y-%m-%d",-1},{"1970-00-01","%Y-%m-%d",-1},{"1970-13-01","%Y-%m-%d",-1},{"1970-01-00","%Y-%m-%d",-1},{"1970-02-29","%Y-%m-%d",-1},{"1970010124","%Y%m%d%H",-1},{"1970010160","%Y%m%d%M",-1},{"1970010160","%Y%m%d%S",-1},{"19700101000159","%Y%m%d%H%M%S",119}};
 for(size_t i=0;i<sizeof read/sizeof*read;i++)WORKS(CHECK((int)CALL(TIMEVALID,T(read[i].s),T(read[i].f))==(read[i].t>=0));if(read[i].t>=0)CHECK((int64_t)CALL(TIMEPARSE,T(read[i].s),T(read[i].f),1)==read[i].t));
 STOPS("data invalida para o formato",CALL(TIMEPARSE,T("x"),T("%Y%m%d"),1));
 STOPS("leitura de data aceita %Y %m %d %H %M %S %z e %%",CALL(TIMEVALID,T("1"),T("%j")));
 STOPS("leitura de data aceita %Y %m %d %H %M %S %z e %%",CALL(TIMEVALID,T("1"),T("%")));
 STOPS("overflow Int",CALL(TIMEDIFF,(uint64_t)INT64_MIN,1));
 for(int i=-1;i<2;i+=2){STOPS("instante fora dos anos 1 a 9999",CALL(ADDDAYS,0,(uint64_t)(int64_t)(i*4000001)));STOPS("instante fora dos anos 1 a 9999",CALL(ADDMONTHS,0,(uint64_t)(int64_t)(i*200001)));STOPS("instante fora dos anos 1 a 9999",CALL(ADDMONTHS,0,(uint64_t)(int64_t)(i*100000)));}
 STOPS("instante fora dos anos 1 a 9999",CALL(ADDMONTHS,0,(uint64_t)(int64_t)-23640));
 WORKS(SAME(CALL(TIMEISO,CALL(ADDMONTHS,CALL(DATEUTC,2024,1,31,1,2,3),1)),"2024-02-29T01:02:03Z");SAME(CALL(TIMEISO,CALL(ADDMONTHS,CALL(DATEUTC,2024,1,31,1,2,3),(uint64_t)-1)),"2023-12-31T01:02:03Z"));
 STOPS("tempo de espera negativo",CALL(SLEEP,(uint64_t)-1));
 WORKS(struct timespec x,y;clock_gettime(CLOCK_MONOTONIC,&x);fault(nanosleep,1,EINTR);CALL(SLEEP,30);clock_gettime(CLOCK_MONOTONIC,&y);CHECK((y.tv_sec-x.tv_sec)*1000+(y.tv_nsec-x.tv_nsec)/1000000>=29)); // interrupted: waits the rest
 done("AKTIME");
}
static uint64_t opened(const char*path,const char*mode){uint64_t h=CALL(FILEOPEN,T(path),T(mode));CHECK(h);return h;}
#define FILE_ERROR(reason,value,...) WORKS(CHECK((__VA_ARGS__)==(uint64_t)(value));SAME(CALL(FILEERR),reason))
#define FILE_FAULT(function,nth,code,reason,value,...) WORKS(fault(function,nth,code);CHECK((__VA_ARGS__)==(uint64_t)(value));SAME(CALL(FILEERR),reason))
static void files(void){
 FILE_TEXT("a.txt","conteudo");mkdir("pasta",0755);mkfifo("cano",0600);
 FILE_ERROR("Is a directory",-1,CALL(FILESIZE,T("pasta")));FILE_ERROR("Invalid argument",-1,CALL(FILESIZE,T("cano")));FILE_ERROR("No such file or directory",-1,CALL(FILESIZE,T("nada")));
 FILE_ERROR("No such file or directory",-1,CALL(FILETIME,T("nada")));FILE_ERROR("No such file or directory",-1,CALL(FILEMODE,T("nada")));FILE_ERROR("No such file or directory",0,CALL(CHMOD,T("nada"),0644));
 STOPS("permissao entre 0 e 511 (0777 em octal)",CALL(CHMOD,T("a.txt"),01000));
 FILE_FAULT(access,1,EROFS,"Read-only file system",0,CALL(CANWRITE,T("a.txt")));FILE_ERROR("No such file or directory",0,CALL(CANREAD,T("nada")));
 WORKS(CHECK(CALL(CANWRITE,T("a.txt"))==1&&CALL(FILESIZE,T("a.txt"))==8&&CALL(CHMOD,T("a.txt"),0600)==1&&CALL(FILEMODE,T("a.txt"))==0600);struct stat s;CHECK(!stat("a.txt",&s)&&(int64_t)CALL(FILETIME,T("a.txt"))==s.st_mtime));
 FILE_ERROR("No such file or directory",0,CALL(FILECOPY,T("nada"),T("b.txt")));FILE_ERROR("Is a directory",0,CALL(FILECOPY,T("pasta"),T("b.txt")));
 WORKS(int keep=open("cano",O_RDWR);CHECK(keep>=0&&!CALL(FILECOPY,T("cano"),T("b.txt")));SAME(CALL(FILEERR),"Invalid argument"));
 FILE_ERROR("Invalid argument",0,CALL(FILECOPY,T("a.txt"),T("./a.txt")));FILE_ERROR("No such file or directory",0,CALL(FILECOPY,T("a.txt"),T("nada/b.txt")));
#define COPY_FAULT(function,nth,code,reason) WORKS(fault(function,nth,code);CHECK(!CALL(FILECOPY,T("a.txt"),T("b.txt")));SAME(CALL(FILEERR),reason);CHECK(access("b.txt",F_OK))) /* no partial copy */
 COPY_FAULT(fstat,1,EIO,"Input/output error");
 COPY_FAULT(read,1,EIO,"Input/output error");
 COPY_FAULT(write,1,ENOSPC,"No space left on device");
 COPY_FAULT(close,1,EDQUOT,"Disk quota exceeded");
 WORKS(fault(read,1,EINTR);fault(write,1,EINTR);CHECK(CALL(FILECOPY,T("a.txt"),T("b.txt"))==1);SAME(ak_file(ak_file(T("b.txt"),T("r"),0),0,2),"conteudo"));
 WORKS(CHECK(CALL(FILECOPY,T("a.txt"),T("b.txt"))==1&&CALL(FILESIZE,T("b.txt"))==8)); // over an existing file
 FILE_ERROR("No such file or directory",0,CALL(FILEMOVE,T("nada"),T("c.txt")));
 WORKS(fault(rename,1,EXDEV);CHECK(CALL(FILEMOVE,T("b.txt"),T("c.txt"))==1);CHECK(access("b.txt",F_OK)&&!access("c.txt",F_OK))); // another file system
 WORKS(fault(rename,1,EXDEV);fault(write,1,ENOSPC);CHECK(!CALL(FILEMOVE,T("c.txt"),T("d.txt")));SAME(CALL(FILEERR),"No space left on device");CHECK(!access("c.txt",F_OK)&&access("d.txt",F_OK)));
 WORKS(CHECK(CALL(FILEMOVE,T("c.txt"),T("d.txt"))==1&&access("c.txt",F_OK)&&!unlink("d.txt")));
 FILE_ERROR("No such file or directory",0,CALL(DIRLIST,T("nada")));FILE_FAULT(readdir,2,EIO,"Input/output error",0,CALL(DIRLIST,T(".")));
 WORKS(CHECK(!CALL(LISTLEN,CALL(DIRLIST,T("pasta"))));SAME(CALL(JOIN,CALL(DIRLIST,T(".")),T(",")),"a.txt,cano,j.json,pasta"));
 STOPS("modo de arquivo: r, w, a, r+, w+ ou a+",CALL(FILEOPEN,T("a.txt"),T("rb")));
 FILE_ERROR("Is a directory",0,CALL(FILEOPEN,T("pasta"),T("r")));FILE_ERROR("No such file or directory",0,CALL(FILEOPEN,T("nada"),T("r")));
 WORKS(for(int i=0;i<256;i++)opened("a.txt","r");CHECK(!CALL(FILEOPEN,T("a.txt"),T("r")));SAME(CALL(FILEERR),"Too many open files"));
 WORKS(fault(fstat,1,EIO);CHECK(opened("a.txt","r"))); // the type is unknown, the stream is valid
 static uint64_t block[4];
 STOPS("posicao de arquivo negativa",CALL(SEEK,opened("a.txt","r"),(uint64_t)-1));
 WORKS(CHECK(CALL(READBYTES,ak_file(T("/"),T("r"),0),ARRAY(block,4))==UINT64_MAX);SAME(CALL(FILEERR),"Is a directory"));
 WORKS(block[0]='x';CHECK(CALL(WRITEBYTES,opened("a.txt","r"),ARRAY(block,4),1)==UINT64_MAX);SAME(CALL(FILEERR),"Bad file descriptor"));
 WORKS(block[0]='x';CHECK(CALL(WRITEBYTES,opened("/dev/full","w"),ARRAY(block,4),1)==UINT64_MAX);SAME(CALL(FILEERR),"No space left on device"));
 STOPS("quantidade de bytes maior que o array",CALL(WRITEBYTES,opened("a.txt","r"),ARRAY(block,4),5));
 STOPS("Byte fora do intervalo 0..255",block[1]=256;CALL(WRITEBYTES,opened("a.txt","r"),ARRAY(block,4),2));
 STOPS("array nao inicializado",CALL(READBYTES,opened("a.txt","r"),ARRAY(0,0)));
 WORKS(uint64_t f=opened("n.bin","w+");block[0]=0;block[1]=255;block[2]=10;CHECK(CALL(WRITEBYTES,f,ARRAY(block,4),3)==3&&CALL(TELL,f)==3&&CALL(SEEK,f,1)==1);memset(block,7,sizeof block);
  CHECK(CALL(READBYTES,f,ARRAY(block,4))==2&&block[0]==255&&block[1]==10&&CALL(FLUSH,f)==1&&!CALL(WRITEBYTES,f,ARRAY(block,4),0)));
 FILE_ERROR("Illegal seek",-1,CALL(TELL,({int p[2];if(pipe(p))exit(1);char path[64];snprintf(path,sizeof path,"/dev/fd/%d",p[0]);opened(path,"r");})));
 // Elements with lost precision cannot leave through an array.
 static unsigned char lost[4];
 STOPS("AKSOLVER: underflow em dependencia numerica",lost[2]=1;TAGGED(WRITEBYTES,opened("n.bin","w"),T(lost),1,4,T(block),1));
 WORKS(memset(block,0,sizeof block);Tagged r=TAGGED(WRITEBYTES,opened("n.bin","w"),T(lost),1,4,T(block),2);CHECK(r.value==2&&!r.marked);r=TAGGED(WRITEBYTES,opened("n.bin","w"),ARRAY(block,4),2);CHECK(r.value==2&&!r.marked));
 // A marked result does not mark an array of Int, because its elements are exact.
 WORKS(memset(lost,0,sizeof lost);uint64_t f=opened("/dev/null","r");fault(fseeko,1,0);Tagged r=TAGGED(READBYTES,f,T(lost),1,4,T(block));CHECK(!r.value&&r.marked==1&&!memchr(lost,1,sizeof lost));fault(fseeko,1,0);r=TAGGED(READBYTES,f,ARRAY(block,4));CHECK(r.marked==1));
 done("AKFILE");
 // AKSYS
 STOPS("nome de variavel de ambiente invalido",CALL(SETENV,T(""),T("1")));STOPS("nome de variavel de ambiente invalido",CALL(SETENV,T("A=B"),T("1")));
 WORKS(CHECK(CALL(SETENV,T("AKD_X"),T("valor"))==1&&CALL(HASENV,T("AKD_X"))==1&&!CALL(HASENV,T("AKD_Y")));SAME(CALL(ENV,T("AKD_X")),"valor");SAME(CALL(ENV,T("AKD_Y")),""));
#define SYS_FAULT(function,code,reason,...) WORKS(fault(function,1,code);__VA_ARGS__;SAME(CALL(SYSERR),reason))
 SYS_FAULT(setenv,ENOMEM,"Cannot allocate memory",CHECK(!CALL(SETENV,T("AKD_X"),T("1"))));
 SYS_FAULT(getcwd,ENOENT,"No such file or directory",SAME(CALL(CWD),""));SYS_FAULT(readlink,EACCES,"Permission denied",SAME(CALL(PROGRAMPATH),""));
 SYS_FAULT(fopen,EACCES,"Permission denied",CHECK(CALL(MEMTOTAL)==UINT64_MAX));
 WORKS(CHECK(CALL(DISKFREE,T("/nada"))==UINT64_MAX);SAME(CALL(SYSERR),"No such file or directory");CHECK(!CALL(CHDIR,T("/nada"))));
 STOPS("argumentos do programa indisponiveis",fault(fopen,1,EACCES);CALL(ARGCOUNT));
 STOPS("argumento do programa fora dos limites",CALL(ARG,0));
 // Files of /proc without the expected content.
 WORKS(fault(fopen,1,0);CHECK(CALL(MEMTOTAL)==UINT64_MAX);fault(fopen,1,0);CHECK(!CALL(ARGCOUNT)));STOPS("argumento do programa fora dos limites",fault(fopen,1,0);CALL(ARG,0));
 WORKS(CHECK(!CALL(ARGCOUNT)&&CALL(MEMTOTAL)>CALL(MEMUSED)&&CALL(PID)==(uint64_t)getpid()&&CALL(PARENTPID)==(uint64_t)getppid()&&CALL(USERID)==(uint64_t)getuid());char b[4096];CHECK(getcwd(b,sizeof b));SAME(CALL(CWD),b));
 // The program again, with arguments, one of them empty.
 WORKS(CHECK(!execl("/proc/self/exe","falhas","um","","três",(char*)NULL)));
 done("AKSYS");
}
static int with_arguments(int count){
 ak_stack_top=(uintptr_t)(roots+64);
 if(CALL(ARGCOUNT)!=(uint64_t)count)return 1;
 return strcmp(TEXT(CALL(ARG,0)),"um")||strcmp(TEXT(CALL(ARG,1)),"")||strcmp(TEXT(CALL(ARG,2)),"três");
}
#define JSON(s) CALL(JSONPARSE,T(s))
static void documents(void){
 static const struct{const char*s,*error;}wrong[]={
  {"","linha 1, coluna 1: valor esperado"},{"\"\\u12","linha 1, coluna 6: escape \\u invalido"},{"\"\\u12g4\"","linha 1, coluna 6: escape \\u invalido"},{"\"\\","linha 1, coluna 3: escape de texto invalido"},{"\"\\x\"","linha 1, coluna 4: escape de texto invalido"},
  {"\"\xff\"","linha 1, coluna 2: UTF-8 invalido"},{"\"\xc3","linha 1, coluna 2: UTF-8 invalido"},{"\"\x01\"","linha 1, coluna 2: caractere de controle em texto"},{"\"\\ud800\"","linha 1, coluna 8: par substituto Unicode incompleto"},{"\"\\ud800xxxxxx\"","linha 1, coluna 8: par substituto Unicode incompleto"},{"\"\\ud800\\nxxxx\"","linha 1, coluna 8: par substituto Unicode incompleto"},
  {"\"\\ud800\\uZZZZ\"","linha 1, coluna 10: escape \\u invalido"},{"\"\\ud800\\u0041\"","linha 1, coluna 14: par substituto Unicode invalido"},{"\"\\ud800\\ue000\"","linha 1, coluna 14: par substituto Unicode invalido"},{"\"\\udc00\"","linha 1, coluna 8: par substituto Unicode invalido"},{"\"\\u0000\"","linha 1, coluna 8: caractere NUL nao representavel em Str"},
  {"-","linha 1, coluna 1: numero invalido"},{"-/","linha 1, coluna 1: numero invalido"},{"-:","linha 1, coluna 1: numero invalido"},{"01","linha 1, coluna 1: numero com zero a esquerda"},{"1.","linha 1, coluna 1: numero invalido"},{"1./","linha 1, coluna 1: numero invalido"},{"1.:","linha 1, coluna 1: numero invalido"},{"1e","linha 1, coluna 1: numero invalido"},{"1e+","linha 1, coluna 1: numero invalido"},{"1e/","linha 1, coluna 1: numero invalido"},{"1e:","linha 1, coluna 1: numero invalido"},{"1e999","linha 1, coluna 6: numero fora do intervalo de Double"},
  {"{\"a\\q\":1}","linha 1, coluna 6: escape de texto invalido"},{"{\"a\"","linha 1, coluna 5: esperado ':'"},{"{\"a\" 1}","linha 1, coluna 6: esperado ':'"},{"{","linha 1, coluna 2: nome de propriedade esperado"},{"{1:2}","linha 1, coluna 2: nome de propriedade esperado"},{"[","linha 1, coluna 2: valor esperado"},{"[1","linha 1, coluna 3: esperado ',' ou ']'"},{"[1 2]","linha 1, coluna 4: esperado ',' ou ']'"},{"{\"a\":1;","linha 1, coluna 7: esperado ',' ou '}'"},{"[1]\r\n\t x","linha 2, coluna 3: conteudo depois do documento"},{"tru","linha 1, coluna 1: valor esperado"}};
 for(size_t i=0;i<sizeof wrong/sizeof*wrong;i++)WORKS(CHECK(!JSON(wrong[i].s));SAME(CALL(JSONERR),wrong[i].error));
 WORKS(SAME(CALL(JSONSTR,JSON("[0.5,-1E+2,1e-2,\"\\ud83d\\ude00\\u00e7\\/\\b\",1.50,-0]")),"[0.5,-100.0,0.01,\"😀ç/\\b\",1.5,0]");SAME(CALL(JSONSTR,JSON("\"\\u0001\"")),"\"\\u0001\""));
 STOPS("Json requer texto UTF-8 valido",CALL(JSONFROMSTR,T("\xff")));STOPS("recuo de Json entre 1 e 16",CALL(JSONPRETTY,JSON("1"),0));STOPS("recuo de Json entre 1 e 16",CALL(JSONPRETTY,JSON("1"),17));
 STOPS("Json sem itens: esperado array ou object",CALL(JSONLEN,JSON("1")));STOPS("Json do tipo int, esperado string",CALL(JSONTEXT,JSON("1")));
 STOPS("caminho Json invalido depois de ~",CALL(JSONFIND,JSON("{}"),T("/a~2")));STOPS("caminho Json invalido depois de ~",CALL(JSONFIND,JSON("{}"),T("/a~")));STOPS("caminho Json deve ser vazio ou comecar por /",CALL(JSONFIND,JSON("{}"),T("a")));
 WORKS(uint64_t j=JSON("{\"a/b\":{\"~\":[10,[20]]}}");SAME(CALL(JSONSTR,CALL(JSONFIND,j,T("/a~1b/~0/1/0"))),"20");SAME(CALL(JSONSTR,CALL(JSONFIND,j,T("/a~1b/~0/0"))),"10");
  static const char*const absent[]={"/a~1b/~0/2","/a~1b/~0/01","/a~1b/~0/","/a~1b/~0/-1","/a~1b/~0/123456789012","/a~1b/~0/0/0","/c"};for(int i=0;i<7;i++)CHECK(!CALL(JSONFIND,j,T(absent[i]))));
 static const struct{const char*x,*y;int same;}pairs[]={{"1","1.0",1},{"1.0","1",1},{"1","1.5",0},{"1.5","1",0},{"1","\"1\"",0},{"1.0","\"1\"",0},{"null","null",1},{"true","true",1},{"true","false",0},{"1.5","1.5",1},{"\"a\"","\"a\"",1},{"\"a\"","\"b\"",0},{"\"a\"","\"ab\"",0},{"[1]","[1,2]",0},{"[1,2]","[1,3]",0},{"{\"a\":1,\"b\":2}","{\"b\":2,\"a\":1}",1},{"{\"a\":1}","{\"b\":1}",0},{"null","1",0},{"1.0","null",0}};
 for(size_t i=0;i<sizeof pairs/sizeof*pairs;i++)WORKS(CHECK((int)CALL(JSONEQUAL,JSON(pairs[i].x),JSON(pairs[i].y))==pairs[i].same));
 WORKS(CHECK(CALL(JSONISNULL,0)==1&&CALL(JSONISNULL,JSON("null"))==1&&!CALL(JSONISNULL,JSON("0"))));
 WORKS(uint64_t j=CALL(JSONOBJECT);char k[16];for(int i=0;i<200;i++){snprintf(k,sizeof k,"k%d",i);CALL(JSONSET,j,T(k),CALL(JSONFROMINT,(uint64_t)i));}for(int i=0;i<200;i+=2){snprintf(k,sizeof k,"k%d",i);CHECK(CALL(JSONDELETE,j,T(k))==1&&!CALL(JSONHAS,j,T(k)));}
  CHECK(CALL(JSONLEN,j)==100);for(int i=1;i<200;i+=2){snprintf(k,sizeof k,"k%d",i);CHECK(CALL(JSONINT,CALL(JSONGET,j,T(k)))==(uint64_t)i);}CHECK(!CALL(JSONDELETE,j,T("k0"))));
 STOPS("memoria insuficiente",uint64_t j=CALL(JSONARRAY),v=JSON("1");fault(malloc,1,ENOMEM);CALL(JSONPUSH,j,v));
 done("AKJSON");
 // AKCSV
#define CSV(s,sep,head) CALL(CSVPARSE,T(s),T(sep),head)
 static const struct{const char*s,*error;}bad[]={{"","documento vazio"},{"\xef\xbb\xbf","documento vazio"},{"\"a","linha 1: aspas sem fechamento"},{"a\n\"b\nc","linha 2: aspas sem fechamento"},{"\"a\"b","linha 1: texto depois das aspas"},{"\"a\"\rb","linha 1: texto depois das aspas"},{"\"a\"\r","linha 1: texto depois das aspas"},{"a\"b","linha 1: aspas no meio do campo"},{"a,b\nc","linha 2: quantidade de colunas diferente"},{"a\nb,c","linha 2: quantidade de colunas diferente"}};
 for(size_t i=0;i<sizeof bad/sizeof*bad;i++)WORKS(CHECK(!CSV(bad[i].s,",",0));SAME(CALL(CSVERR),bad[i].error));
 static const struct{const char*s,*out;}good[]={{"\xef\xbb\xbf" "a,b","a,b\n"},{"ab\n","ab\n"},{"a,","a,\n"},{"a,b\r\nc,\r\n","a,b\nc,\n"},{"a\rb,c\r","\"a\rb\",\"c\r\"\n"},{"\"a\"\"b\",\"c\nd\"\r\n","\"a\"\"b\",\"c\nd\"\n"},{"\"a\"","a\n"},{"a\n\"\"\n","a\n\"\"\n"},{"\"a\",b","a,b\n"}};
 for(size_t i=0;i<sizeof good/sizeof*good;i++)WORKS(SAME(CALL(CSVSTR,CSV(good[i].s,",",0),T(",")),good[i].out));
 static const char*const seps[]={"","ab","\"","\n","\r"};
 for(int i=0;i<5;i++)STOPS("separador CSV requer um caractere ASCII, exceto aspas e fim de linha",CSV("a",seps[i],0));
 WORKS(file_with("nul.csv","a\0b",3);CHECK(!CALL(CSVREAD,T("nul.csv"),T(","),0));SAME(CALL(CSVERR),"o arquivo contem byte NUL");CHECK(!CALL(CSVREAD,T("nada.csv"),T(","),0));SAME(CALL(CSVERR),"nada.csv: No such file or directory");
  uint64_t c=CSV("n;v\nx;1",";",1);CHECK(!CALL(CSVWRITE,c,T("/dev/null"),T(";")));SAME(CALL(CSVERR),"/dev/null: Invalid argument");CHECK(CALL(CSVWRITE,c,T("c.csv"),T(";"))==1);SAME(ak_file(ak_file(T("c.csv"),T("r"),0),0,2),"n;v\nx;1\n");CHECK(CALL(CSVROWS,CALL(CSVREAD,T("c.csv"),T(";"),1))==1));
 STOPS("quantidade de colunas CSV entre 1 e 16384",CALL(CSVNEW,0));STOPS("quantidade de colunas CSV entre 1 e 16384",CALL(CSVNEW,16385));
 STOPS("celula CSV fora dos limites",CALL(CSVCELL,CSV("a,b",",",0),1,0));STOPS("celula CSV fora dos limites",CALL(CSVCELL,CSV("a,b",",",0),0,2));
 STOPS("coluna CSV fora dos limites",CALL(CSVHEADER,CSV("a,b",",",0),2));STOPS("coluna CSV fora dos limites",CALL(CSVSETHEADER,CSV("a,b",",",0),2,T("x")));
 WORKS(uint64_t c=CSV("a,b\n1,2",",",0);SAME(CALL(CSVHEADER,c,0),"");CHECK(CALL(CSVCOLUMN,c,T("a"))==UINT64_MAX);CALL(CSVSETHEADER,c,1,T("w"));SAME(CALL(CSVHEADER,c,0),"");SAME(CALL(CSVHEADER,c,1),"w");CHECK(CALL(CSVCOLUMN,c,T("w"))==1&&CALL(CSVCOLUMN,c,T(""))==0&&CALL(CSVCOLUMN,c,T("z"))==UINT64_MAX);CALL(CSVSETHEADER,c,1,T("k"));SAME(CALL(CSVSTR,c,T(",")),",k\na,b\n1,2\n"));
 STOPS("memoria insuficiente",fault(calloc,3,ENOMEM);CSV("a,b\n1,2",",",1));
 STOPS("memoria insuficiente",uint64_t c=CSV("a,b",",",0);fault(calloc,1,ENOMEM);CALL(CSVSETHEADER,c,0,T("x")));
 STOPS("memoria insuficiente",uint64_t c=CALL(CSVNEW,2);fault(realloc,1,ENOMEM);CALL(CSVADDROW,c));
 STOPS("limite de memoria de objetos de biblioteca excedido",uint64_t c=CALL(CSVNEW,12000);for(int i=0;i<2049;i++)CALL(CSVADDROW,c));
 STOPS("celula CSV nao numerica: linha 1, coluna 0",CALL(CSVVECTOR,CSV("1\nx",",",0),0));STOPS("celula CSV nao numerica: linha 0, coluna 0",CALL(CSVINT,CSV("1.5",",",0),0,0));STOPS("CSV sem linhas",CALL(CSVVECTOR,CALL(CSVNEW,1),0));
 WORKS(uint64_t c=CSV("7,2.5",",",0);CHECK(CALL(CSVINT,c,0,0)==7&&d(CALL(CSVDOUBLE,c,0,1))==2.5));
 done("AKCSV");
}
int __wrap_main(int argc,char**argv){
 (void)argv;
 if(argc>1)return with_arguments(argc-1);
 support();texts();times();files();documents();
 return failures!=0;
}
