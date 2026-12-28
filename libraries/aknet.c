/* AKNET: TCP and UDP over the sockets of the system and HTTP over libcurl,
   which verifies certificates. There is no function to turn that off. */
static LibError net_error;
static uint64_t net_ok(int ok){if(!ok)lib_error(&net_error,"%s",errno==EAGAIN||errno==EWOULDBLOCK||errno==ETIMEDOUT?tr("tempo limite excedido"):strerror(errno));return (uint64_t)(ok!=0);}
typedef struct { Object o; int fd,ms,type,listening,eof; struct sockaddr_storage peer; socklen_t peer_size; } Socket;
static void socket_shut(Socket*s){if(s->fd>=0)close(s->fd);s->fd=-1;}
static void socket_release(Object*o){socket_shut((Socket*)o);}
static Socket*socket_new(int fd,int type,int ms){Socket*s=object_new(sizeof(Socket),OBJ_SOCKET,socket_release);s->fd=fd;s->type=type;s->ms=ms;return s;}
static Socket*socket_get(uint64_t h){Socket*s=object_get(h,OBJ_SOCKET,"Socket");if(s->fd<0)fail("Socket fechado");return s;}
static Socket*socket_stream(uint64_t h){Socket*s=socket_get(h);if(s->type!=SOCK_STREAM||s->listening)fail("operacao requer uma conexao TCP");return s;}
static int net_ms(uint64_t v){if((int64_t)v<1||v>86400000)fail("tempo limite entre 1 e 86400000 milissegundos");return (int)v;}
static int net_port(uint64_t v,int least){if(v<(uint64_t)least||v>65535)fail("porta fora dos limites");return (int)v;}
static int net_wait(int fd,short event,int64_t until){
 for(;;){
  int64_t left=until-clock_ms();struct pollfd p={fd,event,0};
  int rc=poll(&p,1,left>0?(int)left:0);
  if(rc>0)return 1;
  if(!rc){errno=ETIMEDOUT;return 0;}
  if(errno!=EINTR)return 0;
 }
}
static struct addrinfo*net_lookup(const char*host,int port,int type,int passive){
 struct addrinfo hints={.ai_family=AF_UNSPEC,.ai_socktype=type,.ai_flags=AI_NUMERICSERV|(passive?AI_PASSIVE:0)},*list=NULL;char service[8];
 snprintf(service,sizeof service,"%d",port);
 int rc=getaddrinfo(*host?host:NULL,service,&hints,&list);
 if(rc){lib_error(&net_error,"%s: %s",host,rc==EAI_SYSTEM?strerror(errno):gai_strerror(rc));return NULL;}
 return list;
}
LIB(net_err){(void)a;return lib_error_text(&net_error);}
LIB(net_connect){
 int ms=net_ms(A(2)),fd=-1;int64_t until=clock_ms()+ms;
 struct addrinfo*list=net_lookup(STR(0),net_port(A(1),1),SOCK_STREAM,0);
 for(struct addrinfo*x=list;x&&fd<0;x=x->ai_next){
  fd=socket(x->ai_family,SOCK_STREAM|SOCK_NONBLOCK|SOCK_CLOEXEC,0);
  if(fd<0){net_ok(0);continue;}
  int error=0;socklen_t n=sizeof error;
  if(connect(fd,x->ai_addr,x->ai_addrlen)){
   if(errno!=EINPROGRESS||!net_wait(fd,POLLOUT,until))error=errno;
   else getsockopt(fd,SOL_SOCKET,SO_ERROR,&error,&n);
  }
  if(error){errno=error;net_ok(0);close(fd);fd=-1;continue;}
  Socket*s=socket_new(fd,SOCK_STREAM,ms);
  int yes=1;setsockopt(fd,IPPROTO_TCP,TCP_NODELAY,&yes,sizeof yes);
  memcpy(&s->peer,x->ai_addr,x->ai_addrlen);s->peer_size=x->ai_addrlen;
  freeaddrinfo(list);
  return (uintptr_t)s;
 }
 if(list)freeaddrinfo(list);
 return 0;
}
static uint64_t net_bind(const char*host,int port,int type,int ms){
 struct addrinfo*list=net_lookup(host,port,type,1);
 for(struct addrinfo*x=list;x;x=x->ai_next){
  int fd=socket(x->ai_family,type|SOCK_NONBLOCK|SOCK_CLOEXEC,0),yes=1;
  if(fd<0){net_ok(0);continue;}
  if(type==SOCK_STREAM)setsockopt(fd,SOL_SOCKET,SO_REUSEADDR,&yes,sizeof yes);
  if(bind(fd,x->ai_addr,x->ai_addrlen)||(type==SOCK_STREAM&&listen(fd,64))){net_ok(0);close(fd);continue;}
  Socket*s=socket_new(fd,type,ms);s->listening=type==SOCK_STREAM;
  freeaddrinfo(list);
  return (uintptr_t)s;
 }
 if(list)freeaddrinfo(list);
 return 0;
}
LIB(net_listen){int port=net_port(A(1),0);return net_bind(STR(0),port,SOCK_STREAM,net_ms(A(2)));}
LIB(net_udp){int port=net_port(A(1),0);return net_bind(STR(0),port,SOCK_DGRAM,net_ms(A(2)));}
LIB(net_accept){
 Socket*s=socket_get(A(0));int64_t until=clock_ms()+s->ms;
 if(!s->listening)fail("operacao requer um servidor TCP");
 for(;;){
  struct sockaddr_storage peer;socklen_t n=sizeof peer;
  int fd=accept4(s->fd,(struct sockaddr*)&peer,&n,SOCK_NONBLOCK|SOCK_CLOEXEC),yes=1;
  if(fd>=0){
   setsockopt(fd,IPPROTO_TCP,TCP_NODELAY,&yes,sizeof yes);
   Socket*c=socket_new(fd,SOCK_STREAM,s->ms);c->peer=peer;c->peer_size=n;
   return (uintptr_t)c;
  }
  if(errno!=EAGAIN&&errno!=EINTR&&errno!=ECONNABORTED)return net_ok(0);
  if(!net_wait(s->fd,POLLIN,until))return net_ok(0);
 }
}
LIB(net_close){socket_shut(object_get(A(0),OBJ_SOCKET,"Socket"));return 0;}
LIB(net_timeout){Socket*s=socket_get(A(0));s->ms=net_ms(A(1));return 0;}
LIB(net_eof){return (uint64_t)socket_get(A(0))->eof;}
LIB(net_own_port){
 struct sockaddr_storage x;socklen_t n=sizeof x;
 if(getsockname(socket_get(A(0))->fd,(struct sockaddr*)&x,&n))return net_ok(0),UINT64_MAX;
 return ntohs(x.ss_family==AF_INET6?((struct sockaddr_in6*)&x)->sin6_port:((struct sockaddr_in*)&x)->sin_port);
}
static uint64_t net_name(const struct sockaddr_storage*x,socklen_t n,int port){
 char host[INET6_ADDRSTRLEN+20]="",service[8]="",b[96];
 if(!n||getnameinfo((const struct sockaddr*)x,n,host,sizeof host,service,sizeof service,NI_NUMERICHOST|NI_NUMERICSERV))return str_copy("",0);
 int k=snprintf(b,sizeof b,!port?"%s":x->ss_family==AF_INET6?"[%s]:%s":"%s:%s",host,service);
 return str_copy(b,(size_t)k);
}
LIB(net_peer){Socket*s=socket_get(A(0));return net_name(&s->peer,s->peer_size,1);}
static int net_send(Socket*s,const char*p,size_t n){
 int64_t until=clock_ms()+s->ms;
 while(n){
  ssize_t k=send(s->fd,p,n,MSG_NOSIGNAL);
  if(k>0){p+=k;n-=(size_t)k;continue;}
  if(errno==EINTR)continue;
  if(errno!=EAGAIN||!net_wait(s->fd,POLLOUT,until))return (int)net_ok(0);
 }
 return 1;
}
// Bytes received, 0 at the end of the connection and -1 in case of failure.
static ssize_t net_recv(Socket*s,void*p,size_t n,int flags,int64_t until){
 for(;;){
  ssize_t k=recv(s->fd,p,n,flags);
  if(k>=0){s->eof=!k;*net_error.text=0;return k;}
  if(errno==EINTR)continue;
  if(errno!=EAGAIN||!net_wait(s->fd,POLLIN,until)){net_ok(0);return -1;}
 }
}
LIB(net_send_text){return (uint64_t)net_send(socket_stream(A(0)),STR(1),strlen(STR(1)));}
static size_t net_size(uint64_t n){if(!n||n>STR_LIMIT/4)fail("quantidade de bytes entre 1 e 16777216");return n;}
// What has arrived, up to the limit, without cutting a character. NULL bytes do
// not fit in Str: binary content uses the functions with bytes.
static int whole_text(const char*b,size_t*n){
 size_t start=*n;
 while(start&&*n-start<4&&((unsigned char)b[start-1]&0xc0)==0x80)start--;
 if(start&&(unsigned char)b[start-1]>=0xc0){
  unsigned char c=(unsigned char)b[start-1];size_t need=c>=0xf0?4:c>=0xe0?3:2;
  if(*n-(start-1)<need)*n=start-1;
 }
 return !memchr(b,0,*n);
}
LIB(net_recv_text){
 Socket*s=socket_stream(A(0));size_t size=net_size(A(1));int64_t until=clock_ms()+s->ms;
 if(size<4)fail("limite de texto a partir de 4 bytes");
 char*b=memory(size);
 for(;;){
  ssize_t k=net_recv(s,b,size,MSG_PEEK,until);size_t n=k>0?(size_t)k:0;
  if(k<=0)break;
  if(!whole_text(b,&n)){lib_error(&net_error,"os dados tem byte NUL: use Fcc_NETRECVBYTES");break;}
  if(n){net_recv(s,b,n,0,until);uint64_t r=str_copy(b,n);free(b);return r;}
  // Only the start of a character: wait for the rest.
  struct pollfd p={s->fd,POLLRDHUP,0};
  if(poll(&p,1,1)>0&&recv(s->fd,b,size,MSG_PEEK)==k){lib_error(&net_error,"conexao encerrada no meio de um caractere");break;}
  if(clock_ms()>=until){errno=ETIMEDOUT;net_ok(0);break;}
 }
 free(b);
 return str_copy("",0);
}
// One line without its end, for text protocols.
LIB(net_recv_line){
 Socket*s=socket_stream(A(0));size_t size=net_size(A(1));Text t={0};int64_t until=clock_ms()+s->ms;char b[4096];
 for(;;){
  ssize_t k=net_recv(s,b,sizeof b,MSG_PEEK,until);
  if(k<0){free(t.p);return str_copy("",0);}
  if(!k)break;
  char*end=memchr(b,'\n',(size_t)k);size_t n=end?(size_t)(end-b)+1:(size_t)k;
  net_recv(s,b,n,0,until);
  text_add(&t,b,n);
  if(t.n>size+2){free(t.p);lib_error(&net_error,"linha acima do limite");return str_copy("",0);}
  if(end)break;
 }
 if(t.n&&t.p[t.n-1]=='\n')t.n--;
 if(t.n&&t.p[t.n-1]=='\r')t.n--;
 if(t.n&&memchr(t.p,0,t.n)){free(t.p);lib_error(&net_error,"os dados tem byte NUL: use Fcc_NETRECVBYTES");return str_copy("",0);}
 return text_done(&t);
}
LIB(net_send_bytes){
 const uint64_t*x=ARR(1),*v=(uint64_t*)(uintptr_t)x[0];uint64_t n=A(5);
 if(n>ak_array_len(x))fail("quantidade de bytes acima do array");
 Socket*s=socket_stream(A(0));char*b=memory(n);
 for(uint64_t i=0;i<n;i++){if(v[i]>255)fail("byte fora de 0 a 255");b[i]=(char)v[i];}
 int ok=net_send(s,b,n);free(b);
 return (uint64_t)ok;
}
LIB(net_recv_bytes){
 Socket*s=socket_stream(A(0));const uint64_t*x=ARR(1);uint64_t*v=(uint64_t*)(uintptr_t)x[0];size_t n=net_size(ak_array_len(x));unsigned char*b=memory(n);
 ssize_t k=net_recv(s,b,n,0,clock_ms()+s->ms);
 for(ssize_t i=0;i<k;i++)v[i]=b[i];
 free(b);
 return (uint64_t)(int64_t)k;
}
static Socket*socket_datagram(uint64_t h){Socket*s=socket_get(h);if(s->type!=SOCK_DGRAM)fail("operacao requer um Socket UDP");return s;}
LIB(net_udp_send){
 Socket*s=socket_datagram(A(0));const char*text=STR(3);int ok=0;
 struct sockaddr_storage own;socklen_t size=sizeof own;getsockname(s->fd,(struct sockaddr*)&own,&size);
 struct addrinfo*list=net_lookup(STR(1),net_port(A(2),1),SOCK_DGRAM,0),*x=list;
 while(x&&x->ai_family!=own.ss_family)x=x->ai_next;
 if(list&&!x)lib_error(&net_error,"%s: endereco de outra familia IP",STR(1));
 if(x)ok=(int)net_ok(sendto(s->fd,text,strlen(text),MSG_NOSIGNAL,x->ai_addr,x->ai_addrlen)>=0);
 if(list)freeaddrinfo(list);
 return (uint64_t)ok;
}
LIB(net_udp_recv){
 Socket*s=socket_datagram(A(0));int64_t until=clock_ms()+s->ms;char b[65536];
 for(;;){
  s->peer_size=sizeof s->peer;
  ssize_t k=recvfrom(s->fd,b,sizeof b,0,(struct sockaddr*)&s->peer,&s->peer_size);
  if(k>=0){
   if(memchr(b,0,(size_t)k)){lib_error(&net_error,"o datagrama tem byte NUL");return str_copy("",0);}
   *net_error.text=0;
   return str_copy(b,(size_t)k);
  }
  s->peer_size=0;
  if(errno==EINTR)continue;
  if(errno!=EAGAIN||!net_wait(s->fd,POLLIN,until)){net_ok(0);return str_copy("",0);}
 }
}
LIB(net_dns){
 struct addrinfo*list=net_lookup(STR(0),0,SOCK_STREAM,0);
 if(!list)return 0;
 StrList*l=list_new();
 for(struct addrinfo*x=list;x;x=x->ai_next){
  char host[INET6_ADDRSTRLEN+20];
  if(!getnameinfo(x->ai_addr,x->ai_addrlen,host,sizeof host,NULL,0,NI_NUMERICHOST))list_add(l,host,strlen(host));
 }
 freeaddrinfo(list);
 return (uintptr_t)l;
}
LIB(net_ipv4){struct in_addr x;return inet_pton(AF_INET,STR(0),&x)==1;}
LIB(net_ipv6){struct in6_addr x;return inet_pton(AF_INET6,STR(0),&x)==1;}

static int(*curl_global_init)(long);
static void*(*curl_easy_init)(void);
static int(*curl_easy_setopt)(void*,int,...);
static int(*curl_easy_perform)(void*);
static int(*curl_easy_getinfo)(void*,int,...);
static void(*curl_easy_cleanup)(void*);
static const char*(*curl_easy_strerror)(int);
static void*(*curl_slist_append)(void*,const char*);
static void(*curl_slist_free_all)(void*);
static char*(*curl_easy_escape)(void*,const char*,int);
static void(*curl_free)(void*);
static Component curl={.names="libcurl.so.4 libcurl-gnutls.so.4",.package="libcurl4t64"};
enum { HTTP_URL=10002, HTTP_ERROR=10010, HTTP_WRITE=20011, HTTP_WRITE_TO=10001, HTTP_HEADER=20079, HTTP_HEADER_TO=10029, HTTP_METHOD=10036, HTTP_BODY=10015, HTTP_BODY_SIZE=30120, HTTP_HEADERS=10023, HTTP_MS=155, HTTP_NOSIGNAL=99, HTTP_NOBODY=44, HTTP_PROTOCOLS=181, HTTP_REDIR_PROTOCOLS=182, HTTP_FOLLOW=52, HTTP_MAXREDIRS=68, HTTP_VERIFY_PEER=64, HTTP_VERIFY_HOST=81, HTTP_SSLVERSION=32, HTTP_CA=10065, HTTP_CODE=0x200002 };
typedef struct { Object o; int64_t status; Text body,head; } Http;
static int64_t http_limit=16*1024*1024,http_redirects;
static char*http_ca;
static void http_release(Object*o){free(((Http*)o)->body.p);free(((Http*)o)->head.p);}
static Http*http_get(uint64_t h){return object_get(h,OBJ_HTTP,"HttpResponse");}
static int http_load(void){
 static const Import imports[]={NEED(curl_global_init),NEED(curl_easy_init),NEED(curl_easy_setopt),NEED(curl_easy_perform),NEED(curl_easy_getinfo),NEED(curl_easy_cleanup),NEED(curl_easy_strerror),NEED(curl_slist_append),NEED(curl_slist_free_all),NEED(curl_easy_escape),NEED(curl_free)};
 int first=!curl.tried;
 if(!LOAD(curl,imports)){lib_error(&net_error,"%s",curl.problem);return 0;}
 if(first)curl_global_init(3);
 return 1;
}
static int http_over;
static size_t http_take(Http*r,Text*t,const char*p,size_t n){
 if((int64_t)(r->body.n+r->head.n+n)>http_limit){http_over=1;return 0;}
 size_t before=t->cap;
 text_add(t,p,n);
 object_charge(&r->o,t->cap-before);
 return n;
}
static size_t http_body(char*p,size_t one,size_t n,void*r){return http_take(r,&((Http*)r)->body,p,one*n);}
static size_t http_head(char*p,size_t one,size_t n,void*x){
 Http*r=x;
 // After a redirection or an interim answer, only the last headers remain.
 if(one*n>5&&!memcmp(p,"HTTP/",5))r->head.n=0;
 return http_take(r,&r->head,p,one*n)?one*n:0;
}
static uint64_t http_send(const char*method,const char*url,uint64_t headers,const char*body,uint64_t ms){
 static const char*const methods[]={"GET","POST","PUT","PATCH","DELETE","HEAD","OPTIONS"};
 int known=0;long limit=net_ms(ms);
 for(int i=0;i<7;i++)known|=!strcmp(method,methods[i]);
 if(!known)fail("metodo HTTP: GET, POST, PUT, PATCH, DELETE, HEAD ou OPTIONS");
 JNode*h=headers?jroot(headers,J_OBJECT,NULL):NULL;
 void*list=NULL;
 if(!http_load())return 0;
 for(uint32_t i=0;h&&i<h->u.list.count;i++){
  JNode*v=&h->u.list.item[i];const char*name=h->u.list.key[i];
  if(v->type!=J_STR)fail("cabecalho HTTP requer texto");
  if(!*name||strpbrk(name,"\r\n: \t")||strpbrk(v->u.str.s,"\r\n"))fail("cabecalho HTTP invalido");
  Text t={0};text_str(&t,name);text_str(&t,v->u.str.n?": ":";");text_str(&t,v->u.str.s);text_char(&t,0);
  void*next=curl_slist_append(list,t.p);
  free(t.p);
  if(!next)fail("memoria insuficiente");
  list=next;
 }
 void*c=curl_easy_init();char why[256]="";
 if(!c)fail("memoria insuficiente");
 Http*r=object_new(sizeof(Http),OBJ_HTTP,http_release);
 int bad=0;
 #define SET(option,value) bad|=curl_easy_setopt(c,option,value)
 SET(HTTP_URL,url);SET(HTTP_ERROR,why);SET(HTTP_NOSIGNAL,1L);SET(HTTP_MS,limit);
 SET(HTTP_PROTOCOLS,3L);SET(HTTP_REDIR_PROTOCOLS,3L); // http and https only
 SET(HTTP_VERIFY_PEER,1L);SET(HTTP_VERIFY_HOST,2L);SET(HTTP_SSLVERSION,6L); // TLS 1.2 or newer
 if(http_ca)SET(HTTP_CA,http_ca);
 SET(HTTP_FOLLOW,(long)(http_redirects>0));SET(HTTP_MAXREDIRS,(long)http_redirects);
 SET(HTTP_WRITE,http_body);SET(HTTP_WRITE_TO,(void*)r);SET(HTTP_HEADER,http_head);SET(HTTP_HEADER_TO,(void*)r);
 if(list)SET(HTTP_HEADERS,list);
 if(*body||(*method=='P')){SET(HTTP_BODY_SIZE,(int64_t)strlen(body));SET(HTTP_BODY,body);}
 if(!strcmp(method,"HEAD"))SET(HTTP_NOBODY,1L);else SET(HTTP_METHOD,method);
 #undef SET
 http_over=0;
 struct sigaction old;pipe_hold(&old);
 int rc=bad?-1:curl_easy_perform(c);long code=0;
 pipe_free(&old);
 if(!rc)curl_easy_getinfo(c,HTTP_CODE,&code);
 if(rc){
  if(bad)lib_error(&net_error,"opcao recusada pela libcurl");
  else if(http_over)lib_error(&net_error,"resposta acima do limite de %" PRId64 " bytes",http_limit);
  else if(rc==28)lib_error(&net_error,"tempo limite excedido");
  else lib_error(&net_error,"%s",*why?why:curl_easy_strerror(rc));
 }
 curl_easy_cleanup(c);
 if(list)curl_slist_free_all(list);
 r->status=code;
 return rc?0:(uintptr_t)r;
}
LIB(http_request){return http_send(STR(0),STR(1),A(2),STR(3),A(4));}
LIB(http_simple){return http_send("GET",STR(0),0,"",A(1));}
LIB(http_status){return (uint64_t)http_get(A(0))->status;}
LIB(http_size){return http_get(A(0))->body.n;}
static uint64_t http_text(const Http*r){
 if(r->body.n&&memchr(r->body.p,0,r->body.n))fail("o corpo HTTP tem byte NUL: use Fcc_HTTPSAVE");
 return str_copy(r->body.n?r->body.p:"",r->body.n);
}
LIB(http_body_text){return http_text(http_get(A(0)));}
LIB(http_json){Http*r=http_get(A(0));Text t={0};text_add(&t,r->body.p,r->body.n);text_char(&t,0);Json*j=json_parse(t.p,t.n-1,&net_error);free(t.p);return (uintptr_t)j;}
LIB(http_save){Http*r=http_get(A(0));return net_ok(write_all(STR(1),r->body.n?r->body.p:"",r->body.n));}
LIB(http_header){
 Http*r=http_get(A(0));const char*name=STR(1),*p=r->head.p,*end=p+r->head.n;size_t n=strlen(name);
 while(p<end){
  const char*line=memchr(p,'\n',(size_t)(end-p));size_t k=(size_t)((line?line:end)-p);
  if(n&&k>n&&p[n]==':'&&!strncasecmp(p,name,n)){
   const char*s=p+n+1,*z=p+k;
   while(s<z&&(*s==' '||*s=='\t'))s++;
   while(z>s&&(z[-1]=='\r'||z[-1]==' '||z[-1]=='\t'))z--;
   if(memchr(s,0,(size_t)(z-s)))break;
   return str_copy(s,(size_t)(z-s));
  }
  p+=k+1;
 }
 return str_copy("",0);
}
LIB(http_set_limit){if(INT(0)<1||A(0)>OBJECT_LIMIT/2)fail("limite HTTP entre 1 e 134217728 bytes");http_limit=INT(0);return 0;}
LIB(http_set_redirects){if(A(0)>20)fail("redirecionamentos entre 0 e 20");http_redirects=INT(0);return 0;}
LIB(http_set_ca){const char*s=STR(0);free(http_ca);http_ca=NULL;if(*s){http_ca=memory(strlen(s)+1);strcpy(http_ca,s);}return 0;}
LIB(http_escape){
 if(!http_load())component_need("AKNET",&curl);
 const char*s=STR(0);char*e=*s?curl_easy_escape(NULL,s,(int)strlen(s)):NULL;
 uint64_t r=str_copy(e?e:"",e?strlen(e):0);
 if(e)curl_free(e);
 return r;
}
