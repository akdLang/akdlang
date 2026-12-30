/* Failures of the libraries that use a component of the system. Sockets are
   real, over the loopback, and so are SQLite, PCRE2, OpenSSL, libpng and
   libjpeg-turbo. A function of a component is replaced (DOUBLE) only for
   answers that cannot be provoked, and for database servers that this harness
   does not start: the suite has them. See qa/falhas.h. */
#include "falhas.h"
#include <netdb.h>
uint64_t ak_native_lib(const uint64_t*,uint64_t),ak_file(uint64_t,uint64_t,uint64_t);
Tagged ak_native_lib_tagged(const uint64_t*,uint64_t);
void ak_native_open(const char*,const char*),ak_native_function(const char*),ak_native_begin(void);
Tagged ak_native_end(uint64_t);
extern void**ak_native_functions;
enum {
#define AK(lib,name,...) N_##name,
#include "../libraries/libs_nativas.def"
#undef AK
};
#define NATIVE(name,...) ak_native_lib(lib_args(COUNT(__VA_ARGS__),WORDS(__VA_ARGS__)+1),N_##name)

// ---- replaced functions and missing components --------------------------------
static struct { const char*name; void*function; } doubles[64];
static int double_count;
static const char*missing,*lacking; // part of the name of a component, a function
static void replace(const char*name,void*f){doubles[double_count].name=name;doubles[double_count++].function=f;}
#define DOUBLE(symbol,f) replace(#symbol,(void*)(f))
void*__real_dlopen(const char*,int),*__wrap_dlopen(const char*,int),*__real_dlsym(void*,const char*),*__wrap_dlsym(void*,const char*);
void*__wrap_dlopen(const char*name,int flags){return missing&&strstr(name,missing)?NULL:__real_dlopen(name,flags);}
void*__wrap_dlsym(void*handle,const char*name){
 if(lacking&&!strcmp(name,lacking))return NULL;
 for(int i=double_count;i--;)if(!strcmp(doubles[i].name,name))return doubles[i].function;
 return __real_dlsym(handle,name);
}
static void*null_result(void){return NULL;}
static int zero(void){return 0;}
static int one(void){return 1;}
static int minus(void){return -1;}

// ---- system ---------------------------------------------------------------------
static int connected(int fd,const struct sockaddr*a,socklen_t n);
WRAP(void*,malloc,NULL,(size_t n),n)
WRAP(void*,calloc,NULL,(size_t n,size_t k),n,k)
WRAP(void*,realloc,NULL,(void*p,size_t n),p,n)
WRAP(ssize_t,readlink,errno?-1:(memset(b,'x',n),b[0]='/',b[n-1]='/',(ssize_t)n),(const char*p,char*b,size_t n),p,b,n)
WRAP(int,socket,-1,(int f,int t,int p),f,t,p)
WRAP(int,connect,errno?-1:connected(fd,a,n),(int fd,const struct sockaddr*a,socklen_t n),fd,a,n)
WRAP(int,listen,-1,(int fd,int n),fd,n)
WRAP(int,poll,errno?-1:0,(struct pollfd*p,nfds_t n,int ms),p,n,ms)
WRAP(ssize_t,send,-1,(int fd,const void*p,size_t n,int f),fd,p,n,f)
WRAP(ssize_t,recv,-1,(int fd,void*p,size_t n,int f),fd,p,n,f)
WRAP(ssize_t,recvfrom,-1,(int fd,void*p,size_t n,int f,struct sockaddr*a,socklen_t*k),fd,p,n,f,a,k)
WRAP(int,getaddrinfo,EAI_SYSTEM,(const char*h,const char*s,const struct addrinfo*i,struct addrinfo**l),h,s,i,l)
WRAP(int,getnameinfo,EAI_MEMORY,(const struct sockaddr*a,socklen_t n,char*h,socklen_t k,char*s,socklen_t m,int f),a,n,h,k,s,m,f)
static int six(struct sockaddr*a,socklen_t*n){ // the address of an IPv6 peer
 struct sockaddr_in6 x={.sin6_family=AF_INET6,.sin6_port=htons(4321),.sin6_addr=IN6ADDR_LOOPBACK_INIT};
 memcpy(a,&x,sizeof x);*n=sizeof x;return 0;
}
WRAP(int,getsockname,errno?-1:six(a,n),(int fd,struct sockaddr*a,socklen_t*n),fd,a,n)
static int peer_kind; // 1: IPv6, 2: unknown
int __real_accept4(int,struct sockaddr*,socklen_t*,int),__wrap_accept4(int,struct sockaddr*,socklen_t*,int);
int __wrap_accept4(int s,struct sockaddr*a,socklen_t*n,int f){
 if(struck(F_accept4))return -1;
 int fd=__real_accept4(s,a,n,f);
 if(peer_kind==1)six(a,n);
 if(peer_kind==2)*n=1;
 return fd;
}
static int connected(int fd,const struct sockaddr*a,socklen_t n){int f=fcntl(fd,F_GETFL);fcntl(fd,F_SETFL,f&~O_NONBLOCK);int r=__real_connect(fd,a,n);fcntl(fd,F_SETFL,f);return r;}

// ---- libraries of the user ----------------------------------------------------
static void user_libraries(void){
 STOPS("biblioteca nao encontrada liba.so: /nada/liba.so",ak_native_open("liba.so","/nada/liba.so"));
 STOPS("memoria insuficiente para biblioteca",ak_native_open("libm.so.6","/lib/x86_64-linux-gnu/libm.so.6");fault(realloc,1,ENOMEM);ak_native_function("cos"));
 STOPS("funcao ausente na biblioteca libm.so.6: nenhuma",ak_native_open("libm.so.6","/lib/x86_64-linux-gnu/libm.so.6");ak_native_function("nenhuma"));
 // Without the folder of the program, or with a path that does not fit, the compiled path is used.
#define COSINE ak_native_function("cos");double(*f)(double)=(double(*)(double))ak_native_functions[0];CHECK(f(0)==1)
 WORKS(fault(readlink,1,EACCES);ak_native_open("libm.so.6","/lib/x86_64-linux-gnu/libm.so.6");COSINE);
 WORKS(fault(readlink,1,0);ak_native_open("libm.so.6","/lib/x86_64-linux-gnu/libm.so.6");COSINE);
 WORKS(ak_native_begin();Tagged r=ak_native_end(bits(2));CHECK(d(r.value)==2&&!r.marked);
  ak_native_begin();feraiseexcept(FE_UNDERFLOW);r=ak_native_end(bits(DBL_MIN));CHECK(r.marked==1);
  ak_native_begin();feraiseexcept(FE_UNDERFLOW);r=ak_native_end(bits(2));CHECK(d(r.value)==2));
 done("bibliotecas .so do usuario");
}
// ---- AKREGEX --------------------------------------------------------------------
static int match_code;
static int match_with(void){return match_code;}
static size_t inverted[]={2,1};
static size_t*inverted_vector(void*x){(void)x;return inverted;}
static size_t needed;
static int substitute(const void*c,const char*s,size_t n,size_t at,uint32_t o,void*m,void*x,const char*r,size_t k,char*out,size_t*used){(void)c;(void)s;(void)n;(void)at;(void)o;(void)m;(void)x;(void)r;(void)k;(void)out;*used=needed;return -48;}
static void expressions(void){
#define ABSENT(lib,file,package) lib ": componente do sistema ausente: " file "; instale o pacote " package
 STOPS(ABSENT("AKREGEX","libpcre2-8.so.0","libpcre2-8-0"),missing="pcre2";NATIVE(REGEXVALID,T("a")));
 STOPS("AKREGEX: versao incompativel de libpcre2-8.so.0: falta pcre2_match_8",lacking="pcre2_match_8";NATIVE(REGEXVALID,T("a")));
 STOPS("memoria insuficiente",DOUBLE(pcre2_match_context_create_8,null_result);NATIVE(REGEXVALID,T("a")));
 STOPS("memoria insuficiente",DOUBLE(pcre2_match_data_create_from_pattern_8,null_result);NATIVE(REGEXTEST,T("a"),T("a")));
 static const int limits[]={-47,-53,-63};for(int i=0;i<3;i++)STOPS("AKREGEX: limite de processamento excedido",match_code=limits[i];DOUBLE(pcre2_match_8,match_with);NATIVE(REGEXTEST,T("a"),T("a")));
 STOPS("AKREGEX: bad offset into UTF string",match_code=-36;DOUBLE(pcre2_match_8,match_with);NATIVE(REGEXTEST,T("a"),T("a")));
 WORKS(char*p=malloc(65538);memset(p,'a',65537);p[65537]=0;CHECK(!NATIVE(REGEXVALID,T(p)));SAME(NATIVE(REGEXERR),"posicao 0: expressao com mais de 65536 bytes");p[65536]=0;p[65535]='(';CHECK(!NATIVE(REGEXVALID,T(p)));SAME(NATIVE(REGEXERR),"posicao 65536: missing closing parenthesis"));
 WORKS(uint64_t l=NATIVE(REGEXALL,T("x*"),T("çxx€"));SAME(CALL(JOIN,l,T("|")),"|xx||");CHECK(CALL(LISTLEN,l)==4);l=NATIVE(REGEXGROUPS,T("(a)|(b)"),T("b"));SAME(CALL(JOIN,l,T("|")),"b||b"));
 WORKS(DOUBLE(pcre2_get_ovector_pointer_8,inverted_vector);uint64_t l=NATIVE(REGEXGROUPS,T("a"),T("aaa"));CHECK(CALL(LISTLEN,l)==1);SAME(CALL(LISTGET,l,0),""));
 STOPS("limite de memoria Str excedido",needed=1;DOUBLE(pcre2_substitute_8,substitute);NATIVE(REGEXREPLACE,T("a"),T("a"),T("b")));STOPS("limite de memoria Str excedido",needed=(64UL<<20)+1;DOUBLE(pcre2_substitute_8,substitute);NATIVE(REGEXREPLACE,T("a"),T("a"),T("b")));
 WORKS(char b[64];for(int i=0;i<40;i++){snprintf(b,sizeof b,"^a{%d}$",i%20);CHECK(!NATIVE(REGEXTEST,T(b),T("b")));}CHECK(NATIVE(REGEXTEST,T("^a{3}$"),T("aaa"))==1)); // more than the 16 kept
 WORKS(Tagged r=ak_native_lib_tagged(lib_args(2,WORDS(T("^b+$"),T("bbb"))+1),N_REGEXTEST);CHECK(r.value==1&&!r.marked));
 done("AKREGEX");
}
// ---- AKCRYPTO -------------------------------------------------------------------
#define KEY16 T("000102030405060708090a0b0c0d0e0f")
static void secrets(void){
#define OPENSSL "AKCRYPTO: falha na operacao do OpenSSL"
#define HEX "AKCRYPTO requer texto hexadecimal com quantidade par de digitos"
 STOPS(ABSENT("AKCRYPTO","libcrypto.so.3","libssl3t64"),missing="crypto";NATIVE(SHA256,T("a")));
 STOPS(OPENSSL,DOUBLE(EVP_Digest,zero);NATIVE(SHA256,T("a")));STOPS(OPENSSL,DOUBLE(HMAC,null_result);NATIVE(HMACSHA256,T("00"),T("a")));STOPS(OPENSSL,DOUBLE(RAND_bytes,minus);NATIVE(RANDOMHEX,4));STOPS(OPENSSL,DOUBLE(PKCS5_PBKDF2_HMAC,zero);NATIVE(PBKDF2,T("a"),T("00"),1,4));
 STOPS(HEX,NATIVE(SHA256HEX,T("abc")));STOPS(HEX,NATIVE(SHA256HEX,T("0g")));STOPS("AKCRYPTO: chave vazia",NATIVE(HMACSHA256,T(""),T("a")));
 for(int i=0;i<2;i++){STOPS("AKCRYPTO: quantidade de bytes entre 1 e 1024",NATIVE(RANDOMHEX,i?1025:0));STOPS("AKCRYPTO: iteracoes entre 1 e 100000000",NATIVE(PBKDF2,T("a"),T("00"),i?100000001:0,4));}
 static const int cost[][3]={{1,1,1},{4,0,1},{4,1,0},{1<<25,1,1},{4,1025,1},{4,1,1025},{6,1,1}};
 for(int i=0;i<7;i++)STOPS("AKCRYPTO: parametros scrypt invalidos",NATIVE(SCRYPT,T("a"),T("00"),(uint64_t)cost[i][0],(uint64_t)cost[i][1],(uint64_t)cost[i][2],4));
 STOPS("AKCRYPTO: scrypt acima de 256 MiB",NATIVE(SCRYPT,T("a"),T("00"),1<<20,8,1,4));
 STOPS(OPENSSL,NATIVE(HKDF,T(""),T("00"),T("x"),4));STOPS(OPENSSL,DOUBLE(EVP_PKEY_CTX_new_id,null_result);NATIVE(HKDF,T("00"),T("00"),T("x"),4));
 static const char*const steps[]={"EVP_PKEY_derive_init","EVP_PKEY_CTX_set_hkdf_md","EVP_PKEY_CTX_set1_hkdf_salt","EVP_PKEY_CTX_set1_hkdf_key","EVP_PKEY_CTX_add1_hkdf_info","EVP_PKEY_derive"};
 for(int i=0;i<6;i++)STOPS(OPENSSL,doubles[0].name=steps[i];doubles[0].function=(void*)zero;double_count=1;NATIVE(HKDF,T("00"),T("00"),T("x"),4));
 STOPS(OPENSSL,DOUBLE(EVP_CIPHER_CTX_new,null_result);NATIVE(AESENCRYPT,KEY16,T("a"),T("")));STOPS("AKCRYPTO: chave AES de 16 ou 32 bytes",NATIVE(AESENCRYPT,T("00"),T("a"),T("")));STOPS("AKCRYPTO: chave AES de 16 ou 32 bytes",NATIVE(AESDECRYPT,T("00"),T("a"),T("")));
 static const char*const cipher[]={"EVP_CipherInit_ex","EVP_CipherUpdate","EVP_CipherFinal_ex","EVP_CIPHER_CTX_ctrl"};
 for(int i=0;i<4;i++)STOPS(OPENSSL,doubles[0].name=cipher[i];doubles[0].function=(void*)zero;double_count=1;NATIVE(AESENCRYPT,KEY16,T("a"),T("")));
 STOPS(OPENSSL,DOUBLE(EVP_CipherUpdate,zero);NATIVE(AESENCRYPT,KEY16,T("a"),T("contexto")));
 STOPS("limite de memoria Str excedido",size_t n=(16UL<<20)+1;char*p=malloc(n+1);memset(p,'a',n);p[n]=0;NATIVE(AESENCRYPT,KEY16,T(p),T("")));
 static const char*const bad[]={"zz","00","00112233445566778899aabbccddeeff"};
 for(int i=0;i<3;i++)WORKS(CHECK(!NATIVE(AESVERIFY,KEY16,T(bad[i]),T("")));SAME(NATIVE(CRYPTOERR),"texto cifrado malformado"));
 WORKS(uint64_t c=NATIVE(AESENCRYPT,KEY16,T("segredo"),T("x"));CHECK(strlen(TEXT(c))==2*(12+7+16));SAME(NATIVE(AESDECRYPT,KEY16,c,T("x")),"segredo");CHECK(!NATIVE(AESVERIFY,KEY16,c,T("y")));SAME(NATIVE(CRYPTOERR),"autenticacao falhou: chave, dados ou contexto incorretos"));
 // A failure in the middle of the decryption never accepts the text.
#define SEALED "000102030405060708090a0b00000000000000000000000000000000ff"
 for(int i=1;i<4;i++)WORKS(doubles[0].name=cipher[i];doubles[0].function=(void*)zero;double_count=1;CHECK(!NATIVE(AESVERIFY,KEY16,T(SEALED),T("")));SAME(NATIVE(CRYPTOERR),"autenticacao falhou: chave, dados ou contexto incorretos"));
 WORKS(SAME(NATIVE(SHA256FILE,T("nada")),"");SAME(NATIVE(CRYPTOERR),"nada: No such file or directory"));
 done("AKCRYPTO");
}
// ---- AKNET ----------------------------------------------------------------------
static uint64_t server,client,peer;
static void pair(void){
 server=NATIVE(TCPLISTEN,T("127.0.0.1"),0,2000);CHECK(server);
 client=NATIVE(TCPCONNECT,T("127.0.0.1"),NATIVE(NETPORT,server),2000);CHECK(client);
 peer=NATIVE(TCPACCEPT,server);CHECK(peer);
 roots[0]=server;roots[1]=client;roots[2]=peer;
}
#define SENDS(bytes) do{static uint64_t v_[32];size_t n_=sizeof bytes-1;for(size_t i_=0;i_<n_;i_++)v_[i_]=(unsigned char)(bytes)[i_];CHECK(NATIVE(NETSENDBYTES,client,ARRAY(v_,32),n_)==1);struct timespec w_={0,2000000};nanosleep(&w_,NULL);}while(0)
#define NET_ERROR(text) SAME(NATIVE(NETERR),text)
#define LATE "tempo limite excedido"
static void network(void){
 for(int i=0;i<2;i++){STOPS("tempo limite entre 1 e 86400000 milissegundos",NATIVE(TCPCONNECT,T("127.0.0.1"),1,i?86400001:0));STOPS("porta fora dos limites",NATIVE(TCPCONNECT,T("127.0.0.1"),i?65536:0,1));}
 STOPS("porta fora dos limites",NATIVE(TCPLISTEN,T(""),65536,1));
 WORKS(fault(getaddrinfo,1,ENOMEM);CHECK(!NATIVE(TCPCONNECT,T("servidor"),1,1));NET_ERROR("servidor: Cannot allocate memory"));
 WORKS(fault(getaddrinfo,1,ENOMEM);CHECK(!NATIVE(TCPLISTEN,T("servidor"),1,1));NET_ERROR("servidor: Cannot allocate memory"));
 WORKS(fault(getaddrinfo,1,ENOMEM);CHECK(!NATIVE(DNSLOOKUP,T("servidor")));NET_ERROR("servidor: Cannot allocate memory"));
 WORKS(fault(getnameinfo,1,0);CHECK(!CALL(LISTLEN,NATIVE(DNSLOOKUP,T("127.0.0.1"))));SAME(CALL(JOIN,NATIVE(DNSLOOKUP,T("127.0.0.1")),T(",")),"127.0.0.1"));
 WORKS(fault(socket,1,EMFILE);CHECK(!NATIVE(TCPCONNECT,T("127.0.0.1"),1,100));NET_ERROR("Too many open files"));
 WORKS(fault(socket,1,EMFILE);CHECK(!NATIVE(TCPLISTEN,T("127.0.0.1"),0,100));NET_ERROR("Too many open files"));
 WORKS(fault(listen,1,EADDRINUSE);CHECK(!NATIVE(TCPLISTEN,T("127.0.0.1"),0,100));NET_ERROR("Address already in use"));
 WORKS(uint64_t s=NATIVE(TCPLISTEN,T("127.0.0.1"),0,100);CHECK(!NATIVE(TCPLISTEN,T("127.0.0.1"),NATIVE(NETPORT,s),100));NET_ERROR("Address already in use"));
 WORKS(fault(connect,1,ENETUNREACH);CHECK(!NATIVE(TCPCONNECT,T("127.0.0.1"),1,100));NET_ERROR("Network is unreachable"));
 WORKS(fault(connect,1,EINPROGRESS);fault(poll,1,0);CHECK(!NATIVE(TCPCONNECT,T("127.0.0.1"),1,100));NET_ERROR(LATE));
 WORKS(fault(connect,1,EINPROGRESS);fault(poll,1,ENOMEM);CHECK(!NATIVE(TCPCONNECT,T("127.0.0.1"),1,100));NET_ERROR("Cannot allocate memory"));
 WORKS(uint64_t s=NATIVE(TCPLISTEN,T("127.0.0.1"),0,100),p=NATIVE(NETPORT,s);NATIVE(NETCLOSE,s);CHECK(!NATIVE(TCPCONNECT,T("127.0.0.1"),p,1000));NET_ERROR("Connection refused"));
 WORKS(uint64_t s=NATIVE(TCPLISTEN,T("127.0.0.1"),0,100);fault(connect,1,0);uint64_t c=NATIVE(TCPCONNECT,T("127.0.0.1"),NATIVE(NETPORT,s),100);CHECK(c&&NATIVE(TCPACCEPT,s))); // connected at once
 // Accept
 STOPS("operacao requer um servidor TCP",pair();NATIVE(TCPACCEPT,client));STOPS("operacao requer uma conexao TCP",pair();NATIVE(NETSEND,server,T("a")));STOPS("Socket fechado",pair();NATIVE(NETCLOSE,client);NATIVE(NETSEND,client,T("a")));
 WORKS(uint64_t s=NATIVE(TCPLISTEN,T("127.0.0.1"),0,5);CHECK(!NATIVE(TCPACCEPT,s));NET_ERROR(LATE);fault(accept4,1,EMFILE);CHECK(!NATIVE(TCPACCEPT,s));NET_ERROR("Too many open files"));
 static const int again[]={EINTR,ECONNABORTED,EAGAIN};
 for(int i=0;i<3;i++)WORKS(uint64_t s=NATIVE(TCPLISTEN,T("127.0.0.1"),0,1000);CHECK(NATIVE(TCPCONNECT,T("127.0.0.1"),NATIVE(NETPORT,s),1000));fault(accept4,1,again[i]);if(i)fault(poll,1,EINTR);CHECK(NATIVE(TCPACCEPT,s)));
 WORKS(pair();char want[64];snprintf(want,sizeof want,"127.0.0.1:%d",(int)NATIVE(NETPORT,client));SAME(NATIVE(NETPEER,peer),want);SAME(NATIVE(NETPEER,server),""));
 WORKS(peer_kind=1;pair();SAME(NATIVE(NETPEER,peer),"[::1]:4321"));WORKS(peer_kind=2;pair();SAME(NATIVE(NETPEER,peer),""));
 WORKS(pair();fault(getsockname,1,ENOBUFS);CHECK(NATIVE(NETPORT,client)==UINT64_MAX);NET_ERROR("No buffer space available");fault(getsockname,1,0);CHECK(NATIVE(NETPORT,client)==4321));
 // Send
 WORKS(pair();fault(send,1,EINTR);CHECK(NATIVE(NETSEND,client,T("ab"))==1);fault(send,1,EAGAIN);CHECK(NATIVE(NETSEND,client,T("cd"))==1);SAME(NATIVE(NETRECV,peer,100),"abcd"));
 WORKS(pair();fault(send,1,EPIPE);CHECK(!NATIVE(NETSEND,client,T("a")));NET_ERROR("Broken pipe");fault(send,1,EAGAIN);fault(poll,1,0);CHECK(!NATIVE(NETSEND,client,T("a")));NET_ERROR(LATE));
 static uint64_t v[32];
 WORKS(pair();CHECK(NATIVE(NETSENDBYTES,client,ARRAY(v,2),0)==1);NATIVE(NETTIMEOUT,peer,5);CHECK(NATIVE(NETRECVBYTES,peer,ARRAY(v,2))==UINT64_MAX);NET_ERROR(LATE));
 STOPS("quantidade de bytes acima do array",pair();NATIVE(NETSENDBYTES,client,ARRAY(v,2),3));STOPS("byte fora de 0 a 255",pair();v[1]=256;NATIVE(NETSENDBYTES,client,ARRAY(v,2),2));
 // Receive
 for(int i=0;i<2;i++)STOPS("quantidade de bytes entre 1 e 16777216",pair();NATIVE(NETRECV,client,i?(16UL<<20)+1:0));
 STOPS("limite de texto a partir de 4 bytes",pair();NATIVE(NETRECV,client,3));
 WORKS(pair();SENDS("ab");fault(recv,1,EINTR);SAME(NATIVE(NETRECV,peer,100),"ab");NATIVE(NETTIMEOUT,peer,5);SAME(NATIVE(NETRECV,peer,100),"");NET_ERROR(LATE);CHECK(!NATIVE(NETEOF,peer));fault(recv,1,ECONNRESET);SAME(NATIVE(NETRECV,peer,100),"");NET_ERROR("Connection reset by peer"));
 WORKS(pair();SENDS("a\0");SAME(NATIVE(NETRECV,peer,100),"");NET_ERROR("os dados tem byte NUL: use Fcc_NETRECVBYTES");CHECK(NATIVE(NETRECVBYTES,peer,ARRAY(v,32))==2&&v[0]=='a'&&!v[1]);NATIVE(NETCLOSE,client);CHECK(!NATIVE(NETRECVBYTES,peer,ARRAY(v,32))&&NATIVE(NETEOF,peer)==1);NET_ERROR(""));
 // A character is never cut, for the widths of two, three and four bytes.
 static const char*const cut[][2]={{"\xc3","\xa7"},{"\xe2\x82","\xac"},{"\xf0\x9f\x98","\x80"},{"\xf0","\x9f\x98\x80"}};
 for(int i=0;i<4;i++)WORKS(pair();char text[16];snprintf(text,sizeof text,"x%s",cut[i][0]);NATIVE(NETSEND,client,T(text));struct timespec w={0,2000000};nanosleep(&w,NULL);SAME(NATIVE(NETRECV,peer,100),"x");NATIVE(NETSEND,client,T(cut[i][1]));snprintf(text,sizeof text,"%s%s",cut[i][0],cut[i][1]);nanosleep(&w,NULL);SAME(NATIVE(NETRECV,peer,100),text));
 WORKS(pair();SENDS("\x80\x80");SAME(NATIVE(NETRECV,peer,100),"\x80\x80");SENDS("a\x80\x80\x80\x80\x80");SAME(NATIVE(NETRECV,peer,100),"a\x80\x80\x80\x80\x80"));
 WORKS(pair();NATIVE(NETTIMEOUT,peer,5);SENDS("\xc3");SAME(NATIVE(NETRECV,peer,100),"");NET_ERROR(LATE));
 WORKS(pair();SENDS("\xc3");NATIVE(NETCLOSE,client);fault(recv,2,EAGAIN);SAME(NATIVE(NETRECV,peer,100),"");NET_ERROR("conexao encerrada no meio de um caractere"));
 WORKS(pair();SENDS("um\r\n\ndois");SAME(NATIVE(NETRECVLINE,peer,10),"um");SAME(NATIVE(NETRECVLINE,peer,10),"");CHECK(!NATIVE(NETEOF,peer));NATIVE(NETCLOSE,client);SAME(NATIVE(NETRECVLINE,peer,10),"dois");SAME(NATIVE(NETRECVLINE,peer,10),"");CHECK(NATIVE(NETEOF,peer)==1));
 WORKS(pair();SENDS("abcdef\n");SAME(NATIVE(NETRECVLINE,peer,2),"");NET_ERROR("linha acima do limite");SENDS("a\0b\n");SAME(NATIVE(NETRECVLINE,peer,10),"");NET_ERROR("os dados tem byte NUL: use Fcc_NETRECVBYTES");NATIVE(NETTIMEOUT,peer,5);SAME(NATIVE(NETRECVLINE,peer,10),"");NET_ERROR(LATE));
 done("AKNET: TCP real em loopback");
 // UDP
 STOPS("operacao requer um Socket UDP",pair();NATIVE(UDPRECV,client));
#define DATAGRAM __attribute__((unused)) uint64_t s=NATIVE(UDPOPEN,T("127.0.0.1"),0,1000),p=NATIVE(NETPORT,s);CHECK(s)
 WORKS(DATAGRAM;CHECK(NATIVE(UDPSEND,s,T("127.0.0.1"),p,T("oi"))==1);fault(recvfrom,1,EINTR);SAME(NATIVE(UDPRECV,s),"oi");char want[64];snprintf(want,sizeof want,"127.0.0.1:%d",(int)p);SAME(NATIVE(NETPEER,s),want);NATIVE(NETTIMEOUT,s,5);SAME(NATIVE(UDPRECV,s),"");NET_ERROR(LATE);SAME(NATIVE(NETPEER,s),""));
 WORKS(DATAGRAM;fault(recvfrom,1,ECONNREFUSED);SAME(NATIVE(UDPRECV,s),"");NET_ERROR("Connection refused"));
 WORKS(DATAGRAM;int fd=socket(AF_INET,SOCK_DGRAM,0);struct sockaddr_in to={.sin_family=AF_INET,.sin_port=htons((uint16_t)p),.sin_addr={htonl(INADDR_LOOPBACK)}};CHECK(sendto(fd,"a\0b",3,0,(struct sockaddr*)&to,sizeof to)==3);SAME(NATIVE(UDPRECV,s),"");NET_ERROR("o datagrama tem byte NUL"));
 WORKS(DATAGRAM;CHECK(!NATIVE(UDPSEND,s,T("::1"),p,T("oi")));NET_ERROR("::1: endereco de outra familia IP");fault(getaddrinfo,1,ENOMEM);CHECK(!NATIVE(UDPSEND,s,T("servidor"),p,T("oi")));NET_ERROR("servidor: Cannot allocate memory");CHECK(!NATIVE(UDPSEND,s,T("255.255.255.255"),p,T("oi")));NET_ERROR("Permission denied"));
 WORKS(CHECK(NATIVE(ISIPV4,T("1.2.3.4"))==1&&!NATIVE(ISIPV4,T("1.2.3"))&&NATIVE(ISIPV6,T("::1"))==1&&!NATIVE(ISIPV6,T("1.2.3.4"))));
 done("AKNET: UDP real em loopback");
}
// HTTP: libcurl itself is replaced. The suite has real HTTP and HTTPS servers.
static struct { size_t(*body)(char*,size_t,size_t,void*),(*head)(char*,size_t,size_t,void*); void*to; char*why; int refused,result; const char*const*lines; const char*content; size_t size; const char*reason; long code; char method[16],sent[512]; int nobody; int64_t length; } web;
static int web_option(void*c,int option,...){
 (void)c;va_list a;va_start(a,option);void*p=va_arg(a,void*);va_end(a);
 if(option==web.refused)return 48;
 switch(option){
  case 20011:web.body=(size_t(*)(char*,size_t,size_t,void*))p;break;
  case 20079:web.head=(size_t(*)(char*,size_t,size_t,void*))p;break;
  case 10001:web.to=p;break;
  case 10010:web.why=p;break;
  case 10036:snprintf(web.method,sizeof web.method,"%s",(char*)p);break;
  case 44:web.nobody=1;break;
  case 30120:web.length=(int64_t)(intptr_t)p;break;
  case 10023:for(struct{char*data;void*next;}*l=p;l;l=l->next)snprintf(web.sent+strlen(web.sent),sizeof web.sent-strlen(web.sent),"%s|",l->data);break;
 }
 return 0;
}
static int web_perform(void*c){
 (void)c;
 for(const char*const*l=web.lines;l&&*l;l++)if(web.head((char*)*l,1,strlen(*l),web.to)!=strlen(*l))return 23;
 if(web.size&&web.body((char*)web.content,1,web.size,web.to)!=web.size)return 23;
 if(web.reason)strcpy(web.why,web.reason);
 return web.result;
}
static int web_info(void*c,int what,...){(void)c;(void)what;va_list a;va_start(a,what);*va_arg(a,long*)=web.code;va_end(a);return 0;}
// libcurl changes its wording across releases. Verify the exact fallback and
// the preference for the error buffer using a controlled message for code 7.
static const char*web_error(int rc){return rc==7?"test connection refused":"unexpected curl error";}
static void*web_new(void){static int x;return &x;}
#define WEB(...) (web=(__typeof__(web)){__VA_ARGS__},DOUBLE(curl_easy_init,web_new),DOUBLE(curl_easy_setopt,web_option),DOUBLE(curl_easy_perform,web_perform),DOUBLE(curl_easy_getinfo,web_info),DOUBLE(curl_easy_cleanup,zero))
#define GET NATIVE(HTTPGET,T("http://exemplo/"),1000)
#define LINES(...) (const char*const[]){__VA_ARGS__,NULL}
static void web_answers(void){
 WORKS(missing="curl";CHECK(!GET);NET_ERROR(ABSENT("","libcurl.so.4","libcurl4t64")+2));STOPS(ABSENT("AKNET","libcurl.so.4","libcurl4t64"),missing="curl";NATIVE(URLENCODE,T("a b")));
 WORKS(SAME(NATIVE(URLENCODE,T("a b/ç")),"a%20b%2F%C3%A7");SAME(NATIVE(URLENCODE,T("")),""));
 STOPS("metodo HTTP: GET, POST, PUT, PATCH, DELETE, HEAD ou OPTIONS",NATIVE(HTTPREQUEST,T("get"),T("http://x"),0,T(""),1));
#define REQUEST(method,headers,body) NATIVE(HTTPREQUEST,T(method),T("http://x"),CALL(JSONPARSE,T(headers)),T(body),1000)
 STOPS("cabecalho HTTP requer texto",REQUEST("GET","{\"a\":1}",""));
 static const char*const headers[]={"{\"\":\"x\"}","{\"a b\":\"x\"}","{\"a:\":\"x\"}","{\"a\":\"x\\r\\ny: z\"}"};for(int i=0;i<4;i++)STOPS("cabecalho HTTP invalido",NATIVE(HTTPREQUEST,T("GET"),T("http://x"),CALL(JSONPARSE,T(headers[i])),T(""),1000));
 STOPS("memoria insuficiente",DOUBLE(curl_slist_append,null_result);REQUEST("GET","{\"a\":\"b\"}",""));STOPS("memoria insuficiente",DOUBLE(curl_easy_init,null_result);GET);
 WORKS(WEB(.code=204);uint64_t r=REQUEST("PUT","{\"X-A\":\"1\",\"X-B\":\"\"}","");CHECK(NATIVE(HTTPSTATUS,r)==204&&!NATIVE(HTTPSIZE,r)&&!strcmp(web.sent,"X-A: 1|X-B;|")&&!strcmp(web.method,"PUT")&&web.length==0&&!web.nobody);SAME(NATIVE(HTTPBODY,r),"");CHECK(NATIVE(HTTPSAVE,r,T("vazio.bin"))==1&&CALL(FILESIZE,T("vazio.bin"))==0);CHECK(!NATIVE(HTTPJSON,r));NET_ERROR("linha 1, coluna 1: valor esperado"));
 WORKS(WEB(.code=200,.length=-1);CHECK(REQUEST("HEAD","{}",""));CHECK(web.nobody&&!*web.method&&web.length==-1);WEB(.code=200,.length=-1);CHECK(REQUEST("DELETE","{}","abc"));CHECK(!strcmp(web.method,"DELETE")&&web.length==3));
 WORKS(WEB(.refused=68);CHECK(!GET);NET_ERROR("opcao recusada pela libcurl"));WORKS(WEB(.result=28);CHECK(!GET);NET_ERROR(LATE));WORKS(DOUBLE(curl_easy_strerror,web_error);WEB(.result=7);CHECK(!GET);NET_ERROR("test connection refused"));WORKS(WEB(.result=7,.reason="porta 1 recusada");CHECK(!GET);NET_ERROR("porta 1 recusada"));
 for(int i=0;i<2;i++)STOPS("limite HTTP entre 1 e 134217728 bytes",NATIVE(HTTPLIMIT,i?(128UL<<20)+1:0));
 STOPS("redirecionamentos entre 0 e 20",NATIVE(HTTPREDIRECTS,21));
 WORKS(NATIVE(HTTPLIMIT,20);WEB(.lines=LINES("HTTP/1.1 200 OK\r\n"),.content="1234",.size=4);CHECK(!GET);NET_ERROR("resposta acima do limite de 20 bytes");WEB(.lines=LINES("HTTP/1.1 200 OK\r\n","X: 1\r\n"));CHECK(!GET);NET_ERROR("resposta acima do limite de 20 bytes");WEB(.lines=LINES("HTTP/1.1 200 OK\r\n"),.content="123",.size=3,.code=200);SAME(NATIVE(HTTPBODY,GET),"123"));
 WORKS(WEB(.code=200,.lines=LINES("HTTP/1.1 100 Continue\r\n","Velho: 1\r\n","HTTP/1.1 200 OK\r\n","Tipo:\t texto \t\r\n","Vazio:  \r\n","Nada:\r\n","Fim: x"));uint64_t r=GET;SAME(NATIVE(HTTPHEADER,r,T("tipo")),"texto");SAME(NATIVE(HTTPHEADER,r,T("Vazio")),"");SAME(NATIVE(HTTPHEADER,r,T("Nada")),"");SAME(NATIVE(HTTPHEADER,r,T("fim")),"x");SAME(NATIVE(HTTPHEADER,r,T("velho")),"");SAME(NATIVE(HTTPHEADER,r,T("")),"");SAME(NATIVE(HTTPHEADER,r,T("um-nome-muito-comprido-para-a-linha")),""));
 WORKS(WEB(.lines=LINES("A: x"),.content="a\0b",.size=3);uint64_t r=GET;web.head("\r\nN: a\0b\r\nN: c\r\n",1,17,web.to);SAME(NATIVE(HTTPHEADER,r,T("N")),"");CHECK(NATIVE(HTTPSIZE,r)==3&&NATIVE(HTTPSAVE,r,T("nul.bin"))==1&&CALL(FILESIZE,T("nul.bin"))==3);CHECK(!NATIVE(HTTPSAVE,r,T("nada/x")));NET_ERROR("No such file or directory"));
 STOPS("o corpo HTTP tem byte NUL: use Fcc_HTTPSAVE",WEB(.content="a\0b",.size=3);NATIVE(HTTPBODY,GET));
 WORKS(WEB(.code=200);NATIVE(HTTPCA,T("ca.pem"));web.refused=10065;CHECK(!GET);NET_ERROR("opcao recusada pela libcurl");NATIVE(HTTPCA,T(""));CHECK(GET)); // the file of the CA goes to libcurl only while it is set
 done("AKNET: HTTP com libcurl substituida");
}
// ---- AKPIXEL files --------------------------------------------------------------
typedef struct { void*opaque; uint32_t version,width,height,format,flags,colormap_entries,warning_or_error; char message[64]; } Png;
static int png_after;
static int png_write(Png*x,void*b,size_t*n,int c,const void*p,int32_t s,const void*m){(void)b;(void)c;(void)p;(void)s;(void)m;*n=8;if(png_after--)return 1;strcpy(x->message,"falha simulada");return 0;}
static int wide,high;
static int jpeg_size(void*t,const unsigned char*p,unsigned long n,int*w,int*h,int*s,int*c){(void)t;(void)p;(void)n;*w=wide;*h=high;*s=*c=0;return 0;}
static char*jpeg_reason(void*t){(void)t;return (char*)"falha simulada";}
static void pictures(void){
#define LOADS(name,text,n) (file_with(name,text,n),NATIVE(IMGLOAD,T(name)))
#define IMAGE_ERROR(text) SAME(CALL(IMGERR),text)
#define REFUSES(text,reason) WORKS(CHECK(!LOADS("i.bin",text,sizeof text-1));IMAGE_ERROR(reason))
#define PNG_HEAD "\x89PNG\r\n\x1a\n"
#define DOT CALL(IMGNEW,1,1,0x102030ff)
 WORKS(missing="png";CHECK(!LOADS("i.png",PNG_HEAD "x",9));IMAGE_ERROR(ABSENT("","libpng16.so.16","libpng16-16t64")+2);CHECK(!NATIVE(IMGSAVE,DOT,T("o.png"))));
 WORKS(missing="jpeg";CHECK(!LOADS("i.jpg","\xff\xd8\xff\xe0",4));IMAGE_ERROR(ABSENT("","libturbojpeg.so.0","libturbojpeg")+2);CHECK(!NATIVE(IMGSAVE,DOT,T("o.jpg"))));
 WORKS(CHECK(!NATIVE(IMGLOAD,T("nada.png")));IMAGE_ERROR("nada.png: No such file or directory"));
 REFUSES(PNG_HEAD "lixo","read beyond end of data");
 STOPS("memoria insuficiente",DOUBLE(tjInitDecompress,null_result);LOADS("i.jpg","\xff\xd8\xff\xe0",4));STOPS("memoria insuficiente",DOUBLE(tjInitCompress,null_result);NATIVE(IMGSAVE,DOT,T("o.jpg")));
 REFUSES("\xff\xd8\xff\xe0","dimensoes de imagem fora dos limites");
 WORKS(DOUBLE(tjGetErrorStr2,jpeg_reason);DOUBLE(tjDecompressHeader3,minus);CHECK(!LOADS("i.jpg","\xff\xd8\xff\xe0",4));IMAGE_ERROR("falha simulada"));
 WORKS(DOUBLE(tjGetErrorStr2,jpeg_reason);DOUBLE(tjDecompressHeader3,jpeg_size);DOUBLE(tjDecompress2,minus);wide=high=1;CHECK(!LOADS("i.jpg","\xff\xd8\xff\xe0",4));IMAGE_ERROR("falha simulada");wide=40000;CHECK(!LOADS("i.jpg","\xff\xd8\xff\xe0",4));IMAGE_ERROR("dimensoes de imagem fora dos limites"));
 WORKS(DOUBLE(tjGetErrorStr2,jpeg_reason);DOUBLE(tjCompress2,minus);CHECK(!NATIVE(IMGSAVE,DOT,T("o.jpg"))&&access("o.jpg",F_OK));IMAGE_ERROR("falha simulada"));
 for(int i=0;i<2;i++)WORKS(png_after=i;DOUBLE(png_image_write_to_memory,png_write);CHECK(!NATIVE(IMGSAVE,DOT,T("o.png"))&&access("o.png",F_OK));IMAGE_ERROR("falha simulada"));
 static const char*const saved[]={"nada/o.png","nada/o.jpeg","nada/o.ppm","nada/o.bmp"};for(int i=0;i<4;i++)WORKS(CHECK(!NATIVE(IMGSAVE,DOT,T(saved[i])));char want[80];snprintf(want,sizeof want,"%s: No such file or directory",saved[i]);IMAGE_ERROR(want));
 WORKS(CHECK(!NATIVE(IMGSAVE,DOT,T("semponto")));IMAGE_ERROR("extensao nao reconhecida: use .png, .jpg, .bmp ou .ppm");CHECK(!NATIVE(IMGSAVE,DOT,T("o.gif"))));
 STOPS("memoria insuficiente",uint64_t m=DOT;fault(calloc,1,ENOMEM);NATIVE(IMGSAVE,m,T("o.bmp")));
#define FORMAT "formato nao reconhecido: use PNG, JPEG, BMP, PPM ou PGM"
 REFUSES("",FORMAT);REFUSES("\xff\xd8",FORMAT);REFUSES("\xff\xd9xx",FORMAT);REFUSES("P6",FORMAT);REFUSES("P3 1",FORMAT);REFUSES("BM",FORMAT);REFUSES("BX1",FORMAT);REFUSES("\x89PNG",FORMAT);REFUSES("\x89PNG\r\n\x1a\r\n",FORMAT);
#define PNM "cabecalho PPM ou PGM invalido, ou canal diferente de 8 bits"
 REFUSES("P6 ",PNM);REFUSES("P6 # sem fim",PNM);REFUSES("P6 0 1 255 ",PNM);REFUSES("P6 1 0 255 ",PNM);REFUSES("P6 1 1 254 ",PNM);REFUSES("P6 1 1 255",PNM);REFUSES("P6 1 1 255x",PNM);REFUSES("P6 x 1 255 ",PNM);REFUSES("P6 12345678 1 255 ",PNM);REFUSES("P6 1",PNM);
 REFUSES("P6 40000 1 255 ","dimensoes de imagem fora dos limites");REFUSES("P6 1 1 255 ab","arquivo PPM ou PGM incompleto");
 WORKS(uint64_t m=LOADS("i.ppm","P6# um\n#dois\n1 1 255\nabc",24);CHECK(m&&CALL(IMGPIXEL,m,0,0)==0x616263ff);m=LOADS("i.pgm","P5 2 1 255\nab",13);CHECK(CALL(IMGWIDTH,m)==2&&CALL(IMGPIXEL,m,1,0)==0x626262ff));
 // BMP: each field at a time.
 static const struct{int at,size;uint32_t v;const char*reason;}fields[]={{14,4,12,"cabecalho BMP invalido"},{28,2,8,"somente BMP de 24 ou 32 bits sem compressao"},{30,4,1,"somente BMP de 24 ou 32 bits sem compressao"},{22,4,0x80000000,"somente BMP de 24 ou 32 bits sem compressao"},{18,4,0,"dimensoes de imagem fora dos limites"},{22,4,2,"arquivo BMP incompleto"},{10,4,1000,"arquivo BMP incompleto"}};
 for(size_t i=0;i<sizeof fields/sizeof*fields;i++)WORKS(CHECK(NATIVE(IMGSAVE,DOT,T("o.bmp"))==1);char b[58];FILE*f=fopen("o.bmp","rb");CHECK(fread(b,1,58,f)==58);fclose(f);for(int k=0;k<fields[i].size;k++)b[fields[i].at+k]=(char)(fields[i].v>>8*k);CHECK(!LOADS("i.bmp",b,58));IMAGE_ERROR(fields[i].reason);CHECK(!LOADS("i.bmp",b,53));IMAGE_ERROR("cabecalho BMP invalido"));
 WORKS(uint64_t m=CALL(IMGNEW,2,2,0x000000ff);CALL(IMGSET,m,0,0,0x112233ff);CALL(IMGSET,m,1,1,0x445566ff);static const char*const files[]={"o.png","o.PPM","o.bmp"};for(int i=0;i<3;i++){CHECK(NATIVE(IMGSAVE,m,T(files[i]))==1);uint64_t r=NATIVE(IMGLOAD,T(files[i]));CHECK(CALL(IMGPIXEL,r,0,0)==0x112233ff&&CALL(IMGPIXEL,r,1,0)==0x000000ff&&CALL(IMGPIXEL,r,1,1)==0x445566ff);}
  char b[70];FILE*f=fopen("o.bmp","rb");CHECK(fread(b,1,70,f)==70);fclose(f);b[22]=-2;b[23]=b[24]=b[25]=-1;uint64_t r=LOADS("i.bmp",b,70);CHECK(CALL(IMGPIXEL,r,0,1)==0x112233ff)); // the rows from the top
 done("arquivos de AKPIXEL");
}
// ---- AKDB -----------------------------------------------------------------------
#define OPEN(kind,text) NATIVE(DBOPEN,T(kind),T(text),1000)
#define EXEC(db,sql,params) NATIVE(DBEXEC,db,T(sql),CALL(JSONPARSE,T(params)))
#define QUERY(db,sql,params) NATIVE(DBQUERY,db,T(sql),CALL(JSONPARSE,T(params)))
#define DB_ERROR(text) SAME(NATIVE(DBERR),text)
#define SELECTS(db,sql,params,want) SAME(CALL(JSONSTR,NATIVE(DBJSON,QUERY(db,sql,params))),want)
#define FAILS_WITH(call,text) do{uint64_t r_=(call);CHECK(!r_||r_==UINT64_MAX);DB_ERROR(text);}while(0)
static int open_nothing(const char*s,void**c,int f,const char*v){(void)s;(void)f;(void)v;*c=NULL;return 7;}
static int hundred(void){return 100;}
static int many_columns(void){return 2000;}
static const char*column_name(void){return "c";}
static int column_null(void){return 5;}
static void sqlite(void){
 static const char*const names[][3]={{"sqlite","sqlite3",ABSENT("","libsqlite3.so.0","libsqlite3-0")},{"postgresql","libpq",ABSENT("","libpq.so.5","libpq5")},{"mysql","mariadb",ABSENT("","libmariadb.so.3","libmariadb3")},{"redis","hiredis",ABSENT("","libhiredis.so.1.1.0","libhiredis1.1.0")},{"mongodb","bson",ABSENT("","libbson-1.0.so.0","libbson-1.0-0t64")},{"mongodb","mongoc",ABSENT("","libmongoc-1.0.so.0","libmongoc-1.0-0t64")}};
 for(int i=0;i<6;i++)WORKS(missing=names[i][1];for(int k=0;k<2;k++)CHECK(!NATIVE(DBAVAILABLE,T(names[i][0])));DB_ERROR(names[i][2]+2);CHECK(!NATIVE(DBOPEN,T(names[i][0]),T(""),1)));
 STOPS("banco: sqlite, postgresql, mysql, mariadb, mongodb ou redis",NATIVE(DBAVAILABLE,T("oracle")));for(int i=0;i<2;i++)STOPS("tempo limite entre 1 e 86400000 milissegundos",NATIVE(DBOPEN,T("sqlite"),T(":memory:"),i?86400001:0));
 WORKS(DOUBLE(sqlite3_open_v2,open_nothing);FAILS_WITH(OPEN("sqlite","x"),"memoria insuficiente"));WORKS(FAILS_WITH(OPEN("sqlite","/"),"unable to open database file"));
#define MEMORY uint64_t x=OPEN("sqlite",":memory:");CHECK(x)
 STOPS("conexao de banco fechada",MEMORY;NATIVE(DBCLOSE,x);NATIVE(DBCLOSE,x);EXEC(x,"SELECT 1","[]"));STOPS("Fcc_DBCOMMAND atende MongoDB e Redis; para SQL use Fcc_DBQUERY ou Fcc_DBEXEC",MEMORY;NATIVE(DBCOMMAND,x,CALL(JSONPARSE,T("[]"))));
 WORKS(MEMORY;SELECTS(x,"SELECT ?1 a,?2 b,?3 c,?4 d,?5 e,?6 f","[true,7,1.5,null,\"t\",[1,{}]]","[{\"a\":1,\"b\":7,\"c\":1.5,\"d\":null,\"e\":\"t\",\"f\":\"[1,{}]\"}]");
  SELECTS(x,"SELECT 9e999 a,-9e999 b,x'0aff' c,x'' d,'' e","[]","[{\"a\":\"Infinity\",\"b\":\"-Infinity\",\"c\":\"0aff\",\"d\":\"\",\"e\":\"\"}]"));
 WORKS(MEMORY;static const char*const texts[]={"SELECT CAST(x'6100' AS TEXT),1","SELECT CAST(x'ff' AS TEXT),1"};for(int i=0;i<2;i++)FAILS_WITH(NATIVE(DBQUERY,x,T(texts[i]),0),"o banco devolveu texto com NUL ou fora de UTF-8");FAILS_WITH(QUERY(x,"SELECT zeroblob(33554433)","[]"),"conteudo binario grande demais"));
 WORKS(MEMORY;FAILS_WITH(EXEC(x,"","[]"),"comando SQL vazio");FAILS_WITH(EXEC(x,"SELECT 1;SELECT 2","[]"),"apenas um comando SQL por chamada");FAILS_WITH(EXEC(x,"SELECT 1;SELECT","[]"),"apenas um comando SQL por chamada");FAILS_WITH(EXEC(x,"SELECT ?","[]"),"quantidade de parametros diferente do comando SQL");FAILS_WITH(EXEC(x,"SELEC","[]"),"near \"SELEC\": syntax error");
  CHECK(EXEC(x,"CREATE TABLE t(a UNIQUE)","[]")==0&&EXEC(x,"INSERT INTO t VALUES(?),(?)","[1,2]")==2);FAILS_WITH(EXEC(x,"INSERT INTO t VALUES(1)","[]"),"UNIQUE constraint failed: t.a"));
 WORKS(uint64_t x=NATIVE(DBOPEN,T("sqlite"),T(":memory:"),20);FAILS_WITH(QUERY(x,"WITH RECURSIVE c(n) AS (SELECT 1 UNION ALL SELECT n+1 FROM c) SELECT count(*) FROM c","[]"),LATE);SELECTS(x,"SELECT 1 a","[]","[{\"a\":1}]"));
 STOPS("memoria insuficiente",MEMORY;uint64_t p=CALL(JSONPARSE,T("[]"));fault(calloc,2,ENOMEM);NATIVE(DBQUERY,x,T("SELECT 1"),p));
 STOPS("limite de memoria de objetos de biblioteca excedido",DOUBLE(sqlite3_column_count,many_columns);DOUBLE(sqlite3_step,hundred);DOUBLE(sqlite3_column_name,column_name);DOUBLE(sqlite3_column_type,column_null);MEMORY;QUERY(x,"SELECT 1","[]"));
 // Transactions
 WORKS(MEMORY;CHECK(!NATIVE(DBCOMMIT,x));DB_ERROR("nenhuma transacao aberta");CHECK(NATIVE(DBBEGIN,x)==1&&!NATIVE(DBBEGIN,x));DB_ERROR("ja existe uma transacao aberta");EXEC(x,"CREATE TABLE t(a)","[]");CHECK(NATIVE(DBROLLBACK,x)==1);FAILS_WITH(EXEC(x,"SELECT * FROM t","[]"),"no such table: t"));
 // Results
#define ROW MEMORY;uint64_t r=QUERY(x,"SELECT 7 i,1.5 d,'2.25' t,NULL n,'' v,'1x' w,'inf' f","[]");CHECK(r)
 STOPS("celula do resultado fora dos limites",ROW;NATIVE(DBTEXT,r,1,0));STOPS("celula do resultado fora dos limites",ROW;NATIVE(DBTEXT,r,0,7));STOPS("coluna do resultado fora dos limites",ROW;NATIVE(DBCOLNAME,r,7));STOPS("celula do resultado e NULL",ROW;NATIVE(DBINT,r,0,3));STOPS("celula do resultado nao e inteira",ROW;NATIVE(DBINT,r,0,1));
 for(uint64_t i=4;i<7;i++)STOPS("celula do resultado nao e numerica",ROW;NATIVE(DBDOUBLE,r,0,i));
 WORKS(ROW;CHECK(NATIVE(DBINT,r,0,0)==7&&d(NATIVE(DBDOUBLE,r,0,0))==7&&d(NATIVE(DBDOUBLE,r,0,1))==1.5&&d(NATIVE(DBDOUBLE,r,0,2))==2.25&&NATIVE(DBISNULL,r,0,3)==1&&NATIVE(DBCOLUMN,r,T("t"))==2&&NATIVE(DBCOLUMN,r,T("z"))==UINT64_MAX);SAME(NATIVE(DBTEXT,r,0,1),"1.5");SAME(NATIVE(DBCOLNAME,r,2),"t"));
 done("AKDB: componentes e SQLite real");
}
// A client of PostgreSQL that answers what the test asks.
static struct { int bad,result,rows,commit; const char*error,*detail,*value,*tag; unsigned type; int size; char sent[512]; int values; } pg;
static void*pg_connect(const char*const*n,const char*const*v){for(;*n;n++,v++)snprintf(pg.sent+strlen(pg.sent),sizeof pg.sent-strlen(pg.sent),"%s=%s ",*n,*v);return &pg;}
static int pg_state(void){return pg.bad;}
static const char*pg_error(void){return pg.error?pg.error:"";}
static void*pg_exec(void*c,const char*sql,int n,const void*t,const char*const*v){(void)c;(void)t;(void)v;pg.values=n;static char setup;if(strstr(sql,"statement_timeout"))return &setup;return pg.result<0?NULL:&pg;}
static int pg_setup=2;
static int pg_status(const void*r){return r==&pg?pg.result:pg_setup;}
static const char*pg_detail(void){return pg.detail?pg.detail:"";}
static int pg_rows(void){return pg.rows;}
static int pg_columns(void){return pg.value?2:0;}
static unsigned pg_type(void){return pg.type;}
static const char*pg_value(void){return pg.value;}
static int pg_size(void){return pg.size;}
static const char*pg_count(void){return "3";}
static const char*pg_tag(void){return pg.tag?pg.tag:"";}
#define PG(...) (pg=(__typeof__(pg)){.result=2,__VA_ARGS__},DOUBLE(PQconnectdbParams,pg_connect),DOUBLE(PQstatus,pg_state),DOUBLE(PQerrorMessage,pg_error),DOUBLE(PQfinish,zero),DOUBLE(PQsetNoticeProcessor,zero),DOUBLE(PQexecParams,pg_exec),DOUBLE(PQresultStatus,pg_status),DOUBLE(PQresultErrorMessage,pg_detail),DOUBLE(PQntuples,pg_rows),DOUBLE(PQnfields,pg_columns),DOUBLE(PQfname,column_name),DOUBLE(PQftype,pg_type),DOUBLE(PQgetisnull,zero),DOUBLE(PQgetvalue,pg_value),DOUBLE(PQgetlength,pg_size),DOUBLE(PQcmdTuples,pg_count),DOUBLE(PQcmdStatus,pg_tag),DOUBLE(PQclear,zero))
// A text above the limit of SQLite, without its 1 GB: only its size is given.
static int text_too_big(void*st,int i,const char*s,int n,void(*f)(void*)){
 int(*bind)(void*,int,const char*,int,void(*)(void*))=(int(*)(void*,int,const char*,int,void(*)(void*)))__real_dlsym(__real_dlopen("libsqlite3.so.0",RTLD_NOW),"sqlite3_bind_text");
 return bind(st,i,s,*s=='g'?1000000001:n,f);
}
static void sqlite_text(void){
 WORKS(DOUBLE(sqlite3_bind_text,text_too_big);MEMORY;CHECK(EXEC(x,"CREATE TABLE t(a,b)","[]")==0);
  FAILS_WITH(EXEC(x,"INSERT INTO t VALUES(?,?)","[\"g\",1]"),"string or blob too big");
  SELECTS(x,"SELECT count(*) n FROM t","[]","[{\"n\":0}]");
  CHECK(EXEC(x,"INSERT INTO t VALUES(?,?)","[\"p\",1]")==1);SELECTS(x,"SELECT a FROM t","[]","[{\"a\":\"p\"}]"));
 done("texto recusado pelo SQLite");
}
static void postgres(void){
#define PAIRS "texto de conexao invalido: esperado nome=valor"
 static const char*const wrong[]={"=x","host","host x","'a'=b"," 'x"};for(int i=0;i<5;i++)WORKS(PG();FAILS_WITH(NATIVE(DBOPEN,T("postgresql"),T(wrong[i]),1),PAIRS));
 WORKS(PG();char many[128]="";for(int i=0;i<30;i++)strcat(many,"a=b ");CHECK(NATIVE(DBOPEN,T("postgresql"),T(many),1)&&!strncmp(pg.sent,many,strlen(many)));strcat(many,"a=b");FAILS_WITH(NATIVE(DBOPEN,T("postgresql"),T(many),1),PAIRS));
 static const char*const open[]={"a='b","a='b\\'","a='"};for(int i=0;i<3;i++)WORKS(PG();FAILS_WITH(NATIVE(DBOPEN,T("postgresql"),T(open[i]),1),"texto de conexao invalido: aspas sem fechamento"));
 WORKS(PG();CHECK(OPEN("postgresql","a='b c\\'d\\\\' e=f\\ g\th=i\\\n"));CHECK(!strcmp(pg.sent,"a=b c'd\\ e=f g h=i\n connect_timeout=2 client_encoding=UTF8 tcp_user_timeout=1000 ")));
 WORKS(PG();CHECK(OPEN("postgresql","a=b\\"));CHECK(!strncmp(pg.sent,"a=b\\ connect",12)));
 WORKS(PG();DOUBLE(PQconnectdbParams,null_result);FAILS_WITH(OPEN("postgresql",""),"memoria insuficiente"));WORKS(PG(.bad=1,.error="servidor ausente \n\n");FAILS_WITH(OPEN("postgresql",""),"servidor ausente"));WORKS(PG(.bad=1,.error=" \n");FAILS_WITH(OPEN("postgresql",""),"falha sem descricao do cliente do banco"));
 WORKS(static char longer[700];memset(longer,'e',699);PG(.bad=1,.error=longer);CHECK(!OPEN("postgresql",""));CHECK(strlen(TEXT(NATIVE(DBERR)))==500));
 WORKS(PG(.error="recusado");pg_setup=7;FAILS_WITH(OPEN("postgresql",""),"recusado"));
#define PGOPEN uint64_t x=OPEN("postgresql","");CHECK(x)
#define ANSWERS(want,...) WORKS(PG(__VA_ARGS__);PGOPEN;FAILS_WITH(QUERY(x,"SELECT","[]"),want))
 ANSWERS("comando SQL vazio",.result=0);ANSWERS("COPY nao e suportado",.result=3);ANSWERS("COPY nao e suportado",.result=4);ANSWERS("COPY nao e suportado",.result=8);ANSWERS("erro do comando",.result=7,.detail="erro do comando",.error="outro");ANSWERS("conexao perdida",.result=7,.error="conexao perdida");ANSWERS("sem memoria",.result=-1,.error="sem memoria");
 WORKS(PG();PGOPEN;uint64_t p=CALL(JSONARRAY);for(int i=0;i<65535;i++)CALL(JSONPUSH,p,0);CHECK(NATIVE(DBEXEC,x,T("S"),p)==3&&pg.values==65535);CALL(JSONPUSH,p,0);FAILS_WITH(NATIVE(DBEXEC,x,T("S"),p),"parametros demais"));
#define VALUE(want,t,s) WORKS(PG(.rows=1,.type=t,.value=s,.size=sizeof s-1);PGOPEN;SAME(CALL(JSONSTR,CALL(JSONFIND,NATIVE(DBJSON,QUERY(x,"S","[]")),T("/0/c"))),want))
 VALUE("true",16,"t");VALUE("false",16,"f");VALUE("12",20,"12");VALUE("-1",26,"-1");VALUE("1.5",700,"1.5");VALUE("\"NaN\"",701,"NaN");VALUE("\"0aff\"",17,"\\x0aff");VALUE("\"\\\\\"",17,"\\");VALUE("\"\\\\001\"",17,"\\001");VALUE("\"ab\"",17,"ab");VALUE("\"1.10\"",1700,"1.10");
 WORKS(PG(.rows=2,.type=25,.value="\xff",.size=1);PGOPEN;FAILS_WITH(QUERY(x,"S","[]"),"o banco devolveu texto com NUL ou fora de UTF-8"));
 WORKS(PG(.tag="BEGIN");PGOPEN;CHECK(NATIVE(DBBEGIN,x)==1);pg.tag="ROLLBACK";CHECK(!NATIVE(DBCOMMIT,x));DB_ERROR("transacao desfeita por erro anterior");CHECK(!NATIVE(DBROLLBACK,x));DB_ERROR("nenhuma transacao aberta"));
 STOPS("memoria insuficiente",PG(.rows=1,.type=25,.value="a",.size=1);PGOPEN;uint64_t p=CALL(JSONPARSE,T("[]"));fault(realloc,1,ENOMEM);NATIVE(DBQUERY,x,T("S"),p));
 done("AKDB: respostas simuladas da libpq");
}
typedef struct { unsigned long*length; char*is_null; void*buffer; char*error; void*reserved[4]; unsigned long buffer_length; void*more[3]; int buffer_type; char error_value,is_unsigned; char tail[10]; } MyBind;
typedef struct { char*name; char skip1[56]; unsigned long max_length; char skip2[28]; unsigned flags,decimals,charset; int type; char tail[12]; } MyField;
static MyField my_field[2];
static struct { MyBind*out; int fetched,last; int64_t number; double real; const char*text; } my;
static const char*my_error(void){return "falha simulada";}
static MyField*my_fields(void){return my_field;}
static char my_bind(void*st,MyBind*b){(void)st;my.out=b;return 0;}
static int two(void){return 2;}
static int my_fetch(void){
 if(my.fetched++)return my.last;
 for(int i=0;i<2;i++){MyBind*b=my.out+i;*b->is_null=0;if(b->buffer_type==5)memcpy(b->buffer,&my.real,8);else if(b->buffer_type==8)memcpy(b->buffer,&my.number,8);else{*b->length=strlen(my.text);memcpy(b->buffer,my.text,*b->length);}}
 return 0;
}
#define MY(kind,cs,fl) (memset(&my,0,sizeof my),my.last=100,my.text="ab",my_field[0]=my_field[1]=(MyField){.name=(char*)"c",.max_length=2,.flags=fl,.charset=cs,.type=kind},DOUBLE(mysql_init,web_new),DOUBLE(mysql_options,zero),DOUBLE(mysql_real_connect,web_new),DOUBLE(mysql_close,zero),DOUBLE(mysql_error,my_error),DOUBLE(mysql_query,zero),DOUBLE(mysql_stmt_init,web_new),DOUBLE(mysql_stmt_prepare,zero),DOUBLE(mysql_stmt_param_count,zero),DOUBLE(mysql_stmt_attr_set,zero),DOUBLE(mysql_stmt_bind_param,zero),DOUBLE(mysql_stmt_bind_result,my_bind),DOUBLE(mysql_stmt_execute,zero),DOUBLE(mysql_stmt_store_result,zero),DOUBLE(mysql_stmt_result_metadata,web_new),DOUBLE(mysql_stmt_fetch,my_fetch),DOUBLE(mysql_stmt_error,my_error),DOUBLE(mysql_stmt_close,zero),DOUBLE(mysql_num_fields,two),DOUBLE(mysql_fetch_fields,my_fields),DOUBLE(mysql_free_result,zero))
static void mysql(void){
 static const char*const ports[]={"port=","port=1x","port=0","port=65536"};for(int i=0;i<4;i++)WORKS(MY(3,0,0);FAILS_WITH(NATIVE(DBOPEN,T("mysql"),T(ports[i]),1000),"porta de conexao invalida"));
 WORKS(MY(3,0,0);FAILS_WITH(OPEN("mysql","porta=1"),"opcao de conexao desconhecida; aceitas: host port user password dbname socket sslca "));WORKS(MY(3,0,0);DOUBLE(mysql_init,null_result);FAILS_WITH(OPEN("mysql",""),"memoria insuficiente"));WORKS(MY(3,0,0);DOUBLE(mysql_real_connect,null_result);FAILS_WITH(OPEN("mariadb","port=3307"),"falha simulada"));
#define MYOPEN uint64_t x=OPEN("mysql","");CHECK(x)
#define MYFAIL(name,f) WORKS(MY(3,0,0);DOUBLE(name,f);MYOPEN;FAILS_WITH(QUERY(x,"S","[]"),"falha simulada"))
 MYFAIL(mysql_stmt_init,null_result);MYFAIL(mysql_stmt_prepare,one);MYFAIL(mysql_stmt_attr_set,one);MYFAIL(mysql_stmt_execute,one);MYFAIL(mysql_stmt_store_result,one);MYFAIL(mysql_stmt_bind_result,one);
 WORKS(MY(3,0,0);MYOPEN;FAILS_WITH(QUERY(x,"S","[1]"),"quantidade de parametros diferente do comando SQL"));WORKS(MY(3,0,0);DOUBLE(mysql_stmt_param_count,one);DOUBLE(mysql_stmt_bind_param,one);MYOPEN;FAILS_WITH(QUERY(x,"S","[1]"),"falha simulada"));
 WORKS(MY(3,0,0);my.last=1;MYOPEN;FAILS_WITH(QUERY(x,"S","[]"),"falha simulada"));WORKS(MY(3,0,0);my.last=101;MYOPEN;FAILS_WITH(QUERY(x,"S","[]"),"conteudo truncado"));
 static const struct{int type;unsigned charset,flags;int64_t number;const char*want;}cells[]={{0,33,0,0,"\"ab\""},{1,0,0,-5,"-5"},{2,0,0,5,"5"},{3,0,0,6,"6"},{4,0,0,0,"2.5"},{5,0,0,0,"2.5"},{7,33,0,0,"\"ab\""},{8,0,0,-1,"-1"},{8,0,32,-1,"\"18446744073709551615\""},{8,0,32,9,"9"},{9,0,0,7,"7"},{13,0,0,2024,"2024"},{16,33,0,0,"\"6162\""},{252,63,0,0,"\"6162\""},{252,33,0,0,"\"ab\""},{246,63,0,0,"\"ab\""},{255,63,0,0,"\"ab\""}};
 for(size_t i=0;i<sizeof cells/sizeof*cells;i++)WORKS(MY(cells[i].type,cells[i].charset,cells[i].flags);my.number=cells[i].number;my.real=2.5;MYOPEN;SAME(CALL(JSONSTR,CALL(JSONFIND,NATIVE(DBJSON,QUERY(x,"S","[]")),T("/0/c"))),cells[i].want));
 WORKS(MY(252,33,0);my.text="\xff";MYOPEN;FAILS_WITH(QUERY(x,"S","[]"),"o banco devolveu texto com NUL ou fora de UTF-8"));
 WORKS(MY(3,0,0);MYOPEN;CHECK(NATIVE(DBBEGIN,x)==1&&NATIVE(DBCOMMIT,x)==1));WORKS(MY(3,0,0);DOUBLE(mysql_query,one);MYOPEN;CHECK(!NATIVE(DBBEGIN,x));DB_ERROR("falha simulada");CHECK(!NATIVE(DBCOMMIT,x));DB_ERROR("nenhuma transacao aberta"));
 done("AKDB: respostas simuladas do MariaDB Connector/C");
}
typedef struct Reply { int type; long long integer; double dval; size_t len; char*str; char vtype[4]; size_t elements; struct Reply**element; } Reply;
static struct { const void*f; int err; char text[128]; } redis_context;
static Reply*redis_answer[4];static int redis_at,redis_errno;static char redis_sent[256];
static void*redis_connect(void){return &redis_context;}
static void*redis_command(void*c,int n,const char**w,const size_t*size){(void)c;for(int i=0;i<n;i++)snprintf(redis_sent+strlen(redis_sent),sizeof redis_sent-strlen(redis_sent),"%.*s%s",(int)size[i],w[i],i+1<n?" ":";");errno=redis_errno;return redis_answer[redis_at++];}
static Reply redis_ok={.type=5,.str=(char*)"OK",.len=2},redis_bad={.type=6,.str=(char*)"ERR recusado"};
#define REDIS(...) (memcpy(redis_answer,(Reply*[4]){__VA_ARGS__},sizeof redis_answer),DOUBLE(redisConnectWithTimeout,redis_connect),DOUBLE(redisSetTimeout,zero),DOUBLE(redisCommandArgv,redis_command),DOUBLE(freeReplyObject,zero),DOUBLE(redisFree,zero))
#define COMMAND(x,json) NATIVE(DBCOMMAND,x,CALL(JSONPARSE,T(json)))
static void redis(void){
 WORKS(REDIS(NULL);FAILS_WITH(OPEN("redis","port=0"),"porta de conexao invalida");FAILS_WITH(OPEN("redis","x=0"),"opcao de conexao desconhecida; aceitas: host port user password dbname "));
 WORKS(REDIS(NULL);DOUBLE(redisConnectWithTimeout,null_result);FAILS_WITH(OPEN("redis","host=h"),"memoria insuficiente"));WORKS(REDIS(NULL);redis_context.err=1;strcpy(redis_context.text,"Connection refused");FAILS_WITH(OPEN("redis","password=x"),"Connection refused"));WORKS(REDIS(NULL);DOUBLE(redisSetTimeout,minus);FAILS_WITH(OPEN("redis",""),"tempo limite recusado"));
 WORKS(REDIS(&redis_ok,&redis_ok);CHECK(OPEN("redis","password=p dbname=2")&&!strcmp(redis_sent,"AUTH default p;SELECT 2;")));WORKS(REDIS(&redis_ok);CHECK(OPEN("redis","password=p user=u")&&!strcmp(redis_sent,"AUTH u p;")));
 WORKS(REDIS(&redis_bad);FAILS_WITH(OPEN("redis","password=p dbname=2"),"ERR recusado");CHECK(!strcmp(redis_sent,"AUTH default p;")));WORKS(REDIS(&redis_bad);FAILS_WITH(OPEN("redis","dbname=2"),"ERR recusado"));
#define REOPEN uint64_t x=OPEN("redis","");CHECK(x)
 STOPS("comando Redis vazio",REDIS(NULL);REOPEN;COMMAND(x,"[]"));STOPS("comando Redis nao aceita NULL",REDIS(NULL);REOPEN;COMMAND(x,"[\"GET\",null]"));STOPS("MongoDB e Redis usam Fcc_DBCOMMAND",REDIS(NULL);REOPEN;QUERY(x,"S","[]"));
 static Reply number={.type=3,.integer=4},nothing={.type=4},real={.type=7,.dval=1.5},yes={.type=8,.integer=1},map={.type=9},set={.type=10},verbatim={.type=14,.str=(char*)"v",.len=1},strange={.type=13},invalid={.type=1,.str=(char*)"\xff",.len=1};
 static Reply*all[]={&number,&nothing,&real,&yes,&map,&set,&verbatim},*mixed[]={&number,&strange},*broken[]={&redis_bad};static Reply list={.type=2,.elements=7,.element=all},half={.type=2,.elements=2,.element=mixed},error={.type=2,.elements=1,.element=broken};
 WORKS(REDIS(&list,&half,&error,&invalid);REOPEN;SAME(CALL(JSONSTR,COMMAND(x,"[\"X\",1]")),"[4,null,1.5,true,[],[],\"v\"]");CHECK(!strcmp(redis_sent,"X 1;"));FAILS_WITH(COMMAND(x,"[\"X\"]"),"resposta Redis nao suportada");FAILS_WITH(COMMAND(x,"[\"X\"]"),"ERR recusado");FAILS_WITH(COMMAND(x,"[\"X\"]"),"o banco devolveu texto com NUL ou fora de UTF-8"));
 static const struct{int err,code;const char*want;}lost[]={{1,EAGAIN,LATE},{1,ECONNRESET,"Server closed the connection"},{3,EAGAIN,"Server closed the connection"}};
 for(int i=0;i<3;i++)WORKS(REDIS(NULL);REOPEN;redis_context.err=lost[i].err;strcpy(redis_context.text,"Server closed the connection");redis_errno=lost[i].code;FAILS_WITH(COMMAND(x,"[\"X\"]"),lost[i].want));
 WORKS(REDIS(&redis_ok,&nothing,&redis_ok,&error);REOPEN;CHECK(NATIVE(DBBEGIN,x)==1&&!NATIVE(DBCOMMIT,x));DB_ERROR("transacao cancelada: chave observada mudou");CHECK(NATIVE(DBBEGIN,x)==1&&!NATIVE(DBCOMMIT,x));DB_ERROR("ERR recusado");CHECK(!strcmp(redis_sent,"MULTI;EXEC;MULTI;EXEC;")));
 WORKS(REDIS(&redis_bad,&redis_ok,&redis_ok);REOPEN;CHECK(!NATIVE(DBBEGIN,x));DB_ERROR("ERR recusado");CHECK(NATIVE(DBBEGIN,x)==1&&NATIVE(DBROLLBACK,x)==1&&!strcmp(redis_sent,"MULTI;MULTI;DISCARD;")));
 done("AKDB: respostas simuladas da hiredis");
}
typedef struct { uint32_t domain,code; char message[504]; } BsonError;
static const char*mongo_reply,*mongo_name;static int mongo_calls,mongo_fail;static char mongo_used[32];
static void*mongo_client(const void*u,BsonError*e){(void)u;strcpy(e->message,"cliente recusado");return mongo_fail==1?NULL:web_new();}
static _Bool mongo_command(void*c,const char*name,const void*b,const void*r,const void*o,void*reply,BsonError*e){(void)c;(void)b;(void)r;(void)o;memset(reply,0,128);snprintf(mongo_used,sizeof mongo_used,"%s",name);strcpy(e->message,"comando recusado");return ++mongo_calls!=mongo_fail-10;}
static char*mongo_json(const void*b,size_t*n){(void)b;if(!mongo_reply)return NULL;*n=strlen(mongo_reply);return strdup(mongo_reply);}
static const char*mongo_database(void){return mongo_name;}
static void*mongo_session(void*c,const void*o,BsonError*e){(void)c;(void)o;strcpy(e->message,"sessao recusada");return mongo_fail==2?NULL:web_new();}
static _Bool mongo_start(void*s,const void*o,BsonError*e){(void)s;(void)o;strcpy(e->message,"inicio recusado");return mongo_fail!=3;}
static _Bool mongo_commit(void*s,void*r,BsonError*e){(void)s;(void)r;strcpy(e->message,"commit recusado");return mongo_fail!=4;}
static _Bool mongo_abort(void*s,BsonError*e){(void)s;strcpy(e->message,"abort recusado");return mongo_fail!=5;}
static _Bool mongo_append(const void*s,void*b,BsonError*e){(void)s;(void)b;strcpy(e->message,"sessao encerrada");return mongo_fail!=6;}
static void*mongo_parse(const unsigned char*s,ssize_t n,BsonError*e){(void)s;(void)n;strcpy(e->message,"json recusado");return mongo_fail==7&&mongo_calls?NULL:web_new();}
#define MONGO(f,answer) (mongo_fail=f,mongo_reply=answer,DOUBLE(mongoc_init,zero),DOUBLE(mongoc_log_set_handler,zero),DOUBLE(mongoc_uri_new_with_error,web_new),DOUBLE(mongoc_uri_set_option_as_int32,one),DOUBLE(mongoc_uri_get_database,mongo_database),DOUBLE(mongoc_uri_destroy,zero),DOUBLE(mongoc_client_new_from_uri_with_error,mongo_client),DOUBLE(mongoc_client_set_error_api,one),DOUBLE(mongoc_client_destroy,zero),DOUBLE(mongoc_client_command_with_opts,mongo_command),DOUBLE(mongoc_client_start_session,mongo_session),DOUBLE(mongoc_client_session_start_transaction,mongo_start),DOUBLE(mongoc_client_session_commit_transaction,mongo_commit),DOUBLE(mongoc_client_session_abort_transaction,mongo_abort),DOUBLE(mongoc_client_session_append,mongo_append),DOUBLE(mongoc_client_session_destroy,zero),DOUBLE(bson_new_from_json,mongo_parse),DOUBLE(bson_new,web_new),DOUBLE(bson_as_relaxed_extended_json,mongo_json),DOUBLE(bson_destroy,zero),DOUBLE(bson_free,free))
static void mongo(void){
#define MONGOOPEN uint64_t x=OPEN("mongodb","mongodb://x");CHECK(x)
 WORKS(MONGO(0,"{}");DOUBLE(mongoc_uri_new_with_error,null_result);FAILS_WITH(OPEN("mongodb","x"),"endereco MongoDB invalido: esperado mongodb://servidor:porta/banco"));WORKS(MONGO(1,"{}");FAILS_WITH(OPEN("mongodb","x"),"cliente recusado"));WORKS(MONGO(11,"{}");FAILS_WITH(OPEN("mongodb","x"),"comando recusado"));
 static const char*const names[][2]={{NULL,"test"},{"","test"},{"loja","loja"}};for(int i=0;i<3;i++)WORKS(MONGO(0,"{\"ok\":1}");mongo_name=names[i][0];MONGOOPEN;SAME(CALL(JSONSTR,COMMAND(x,"{\"ping\":1}")),"{\"ok\":1}");CHECK(!strcmp(mongo_used,names[i][1])));
 WORKS(MONGO(12,"{}");MONGOOPEN;FAILS_WITH(COMMAND(x,"{\"a\":1}"),"comando recusado"));WORKS(MONGO(7,"{}");MONGOOPEN;FAILS_WITH(COMMAND(x,"{\"a\":1}"),"json recusado"));WORKS(MONGO(0,NULL);MONGOOPEN;FAILS_WITH(COMMAND(x,"{\"a\":1}"),"resposta MongoDB invalida"));WORKS(MONGO(0,"[1");MONGOOPEN;FAILS_WITH(COMMAND(x,"{\"a\":1}"),"linha 1, coluna 3: esperado ',' ou ']'"));WORKS(MONGO(0,"[1]");MONGOOPEN;SAME(CALL(JSONSTR,COMMAND(x,"{\"a\":1}")),"[1]"));
#define REFUSED "escrita recusada pelo MongoDB"
 static const char*const writes[][2]={{"{\"writeErrors\":[{\"errmsg\":\"chave repetida\"}]}","chave repetida"},{"{\"writeErrors\":1}",REFUSED},{"{\"writeErrors\":[]}",REFUSED},{"{\"writeErrors\":[1]}",REFUSED},{"{\"writeErrors\":[{}]}",REFUSED},{"{\"writeErrors\":[{\"errmsg\":1}]}",REFUSED}};
 for(int i=0;i<6;i++)WORKS(MONGO(0,writes[i][0]);MONGOOPEN;FAILS_WITH(COMMAND(x,"{\"insert\":\"c\"}"),writes[i][1]));
 WORKS(MONGO(2,"{}");MONGOOPEN;CHECK(!NATIVE(DBBEGIN,x));DB_ERROR("sessao recusada"));WORKS(MONGO(3,"{}");MONGOOPEN;CHECK(!NATIVE(DBBEGIN,x));DB_ERROR("inicio recusado"));WORKS(MONGO(4,"{}");MONGOOPEN;CHECK(NATIVE(DBBEGIN,x)==1&&!NATIVE(DBCOMMIT,x));DB_ERROR("commit recusado"));WORKS(MONGO(5,"{}");MONGOOPEN;CHECK(NATIVE(DBBEGIN,x)==1&&!NATIVE(DBROLLBACK,x));DB_ERROR("abort recusado"));WORKS(MONGO(6,"{}");MONGOOPEN;CHECK(NATIVE(DBBEGIN,x)==1);FAILS_WITH(COMMAND(x,"{\"a\":1}"),"sessao encerrada"));
 WORKS(MONGO(0,"{}");MONGOOPEN;for(int i=0;i<2;i++)CHECK(NATIVE(DBBEGIN,x)==1&&(i?NATIVE(DBROLLBACK,x):NATIVE(DBCOMMIT,x))==1);CHECK(NATIVE(DBBEGIN,x)==1&&COMMAND(x,"{\"a\":1}")));
 done("AKDB: respostas simuladas da libmongoc");
}
int __wrap_main(void){
 user_libraries();expressions();secrets();network();web_answers();pictures();sqlite();sqlite_text();postgres();mysql();redis();mongo();
 return failures!=0;
}
