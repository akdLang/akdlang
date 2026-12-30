/* AKDB over the official or usual client of each database: SQLite, libpq,
   MariaDB Connector/C, libmongoc and hiredis. No protocol is implemented here.
   Values always travel apart from the command, so they are never read as SQL.
   Failures return NULL, FALSE or -1 and Fcc_DBERR has the reason, which never
   includes the text of the connection, because it may have a password. */
static int(*sqlite3_open_v2)(const char*,void**,int,const char*);
static int(*sqlite3_close_v2)(void*);
static int(*sqlite3_busy_timeout)(void*,int);
static void(*sqlite3_progress_handler)(void*,int,int(*)(void*),void*);
static int(*sqlite3_prepare_v2)(void*,const char*,int,void**,const char**);
static int(*sqlite3_bind_parameter_count)(void*);
static int(*sqlite3_bind_int64)(void*,int,int64_t);
static int(*sqlite3_bind_double)(void*,int,double);
static int(*sqlite3_bind_text)(void*,int,const char*,int,void(*)(void*));
static int(*sqlite3_step)(void*);
static int(*sqlite3_finalize)(void*);
static int(*sqlite3_column_count)(void*);
static const char*(*sqlite3_column_name)(void*,int);
static int(*sqlite3_column_type)(void*,int);
static int64_t(*sqlite3_column_int64)(void*,int);
static double(*sqlite3_column_double)(void*,int);
static const void*(*sqlite3_column_blob)(void*,int);
static int(*sqlite3_column_bytes)(void*,int);
static int(*sqlite3_total_changes)(void*);
static int(*sqlite3_changes)(void*);
static int(*sqlite3_get_autocommit)(void*);
static const char*(*sqlite3_errmsg)(void*);

static void*(*PQconnectdbParams)(const char*const*,const char*const*,int);
static int(*PQstatus)(const void*);
static char*(*PQerrorMessage)(const void*);
static void(*PQfinish)(void*);
static void*(*PQsetNoticeProcessor)(void*,void(*)(void*,const char*),void*);
static void*(*PQexecParams)(void*,const char*,int,const unsigned*,const char*const*,const int*,const int*,int);
static int(*PQresultStatus)(const void*);
static char*(*PQresultErrorMessage)(const void*);
static int(*PQntuples)(const void*);
static int(*PQnfields)(const void*);
static char*(*PQfname)(const void*,int);
static unsigned(*PQftype)(const void*,int);
static int(*PQgetisnull)(const void*,int,int);
static char*(*PQgetvalue)(const void*,int,int);
static int(*PQgetlength)(const void*,int,int);
static char*(*PQcmdTuples)(void*);
static char*(*PQcmdStatus)(void*);
static void(*PQclear)(void*);

typedef struct { unsigned long*length; char*is_null; void*buffer; char*error; void*reserved[4]; unsigned long buffer_length; void*more[3]; int buffer_type; char error_value,is_unsigned; char tail[10]; } MyBind;
typedef struct { char*name; char skip1[56]; unsigned long max_length; char skip2[28]; unsigned flags,decimals,charset; int type; char tail[12]; } MyField;
_Static_assert(sizeof(MyBind)==112&&offsetof(MyBind,buffer_length)==64&&offsetof(MyBind,buffer_type)==96&&offsetof(MyBind,is_unsigned)==101,"MYSQL_BIND");
_Static_assert(sizeof(MyField)==128&&offsetof(MyField,max_length)==64&&offsetof(MyField,flags)==100&&offsetof(MyField,charset)==108&&offsetof(MyField,type)==112,"MYSQL_FIELD");
static void*(*mysql_init)(void*);
static int(*mysql_options)(void*,int,const void*);
static void*(*mysql_real_connect)(void*,const char*,const char*,const char*,const char*,unsigned,const char*,unsigned long);
static void(*mysql_close)(void*);
static const char*(*mysql_error)(void*);
static int(*mysql_query)(void*,const char*);
static void*(*mysql_stmt_init)(void*);
static int(*mysql_stmt_prepare)(void*,const char*,unsigned long);
static unsigned long(*mysql_stmt_param_count)(void*);
static char(*mysql_stmt_attr_set)(void*,int,const void*);
static char(*mysql_stmt_bind_param)(void*,MyBind*);
static char(*mysql_stmt_bind_result)(void*,MyBind*);
static int(*mysql_stmt_execute)(void*);
static int(*mysql_stmt_store_result)(void*);
static void*(*mysql_stmt_result_metadata)(void*);
static int(*mysql_stmt_fetch)(void*);
static unsigned long long(*mysql_stmt_affected_rows)(void*);
static const char*(*mysql_stmt_error)(void*);
static char(*mysql_stmt_close)(void*);
static unsigned(*mysql_num_fields)(void*);
static MyField*(*mysql_fetch_fields)(void*);
static void(*mysql_free_result)(void*);

typedef struct { const void*functions; int err; char text[128]; } Redis;
typedef struct RedisReply { int type; long long integer; double dval; size_t len; char*str; char vtype[4]; size_t elements; struct RedisReply**element; } RedisReply;
_Static_assert(offsetof(RedisReply,str)==32&&offsetof(RedisReply,elements)==48,"redisReply");
static void*(*redisConnectWithTimeout)(const char*,int,struct timeval);
static int(*redisSetTimeout)(void*,const struct timeval);
static void*(*redisCommandArgv)(void*,int,const char**,const size_t*);
static void(*freeReplyObject)(void*);
static void(*redisFree)(void*);

typedef struct { uint32_t domain,code; char message[504]; } BsonError;
typedef struct { _Alignas(128) unsigned char bytes[128]; } Bson;
static Bson*(*bson_new_from_json)(const unsigned char*,ssize_t,BsonError*);
static Bson*(*bson_new)(void);
static char*(*bson_as_relaxed_extended_json)(const Bson*,size_t*);
static void(*bson_destroy)(Bson*);
static void(*bson_free)(void*);
static void(*mongoc_init)(void);
static void(*mongoc_log_set_handler)(void(*)(int,const char*,const char*,void*),void*);
static void*(*mongoc_uri_new_with_error)(const char*,BsonError*);
static _Bool(*mongoc_uri_set_option_as_int32)(void*,const char*,int32_t);
static const char*(*mongoc_uri_get_database)(const void*);
static void(*mongoc_uri_destroy)(void*);
static void*(*mongoc_client_new_from_uri_with_error)(const void*,BsonError*);
static _Bool(*mongoc_client_set_error_api)(void*,int32_t);
static void(*mongoc_client_destroy)(void*);
static _Bool(*mongoc_client_command_with_opts)(void*,const char*,const Bson*,const void*,const Bson*,Bson*,BsonError*);
static void*(*mongoc_client_start_session)(void*,const void*,BsonError*);
static _Bool(*mongoc_client_session_start_transaction)(void*,const void*,BsonError*);
static _Bool(*mongoc_client_session_commit_transaction)(void*,Bson*,BsonError*);
static _Bool(*mongoc_client_session_abort_transaction)(void*,BsonError*);
static _Bool(*mongoc_client_session_append)(const void*,Bson*,BsonError*);
static void(*mongoc_client_session_destroy)(void*);

static Component sqlite_lib={.names="libsqlite3.so.0",.package="libsqlite3-0"};
static Component pq_lib={.names="libpq.so.5",.package="libpq5"};
static Component mysql_lib={.names="libmariadb.so.3",.package="libmariadb3"};
static Component redis_lib={.names="libhiredis.so.1.1.0 libhiredis.so.1 libhiredis.so.1.0.0 libhiredis.so.1.2.0 libhiredis.so.1.3.0",.package="libhiredis1.1.0"};
static Component bson_lib={.names="libbson-1.0.so.0",.package="libbson-1.0-0t64"};
static Component mongo_lib={.names="libmongoc-1.0.so.0",.package="libmongoc-1.0-0t64"};
static LibError db_error;

enum { DB_CLOSED, DB_SQLITE, DB_POSTGRES, DB_MYSQL, DB_MONGO, DB_REDIS };
typedef struct { Object o; int kind,ms,transaction; void*c,*session; char*name; int64_t deadline; } Database;
typedef struct { Object o; size_t cols,rows,cap; char**name; JNode*cell; } DbResult;

// A connection that the server closed must not end the program.
static void pipe_hold(struct sigaction*old){struct sigaction s={.sa_handler=SIG_IGN};sigaction(SIGPIPE,&s,old);}
static void pipe_free(const struct sigaction*old){sigaction(SIGPIPE,old,NULL);}
static int db_fail(const char*text){
 text=tr(text);
 size_t n=strlen(text);
 while(n&&(text[n-1]=='\n'||text[n-1]==' '))n--;
 if(!n){text=tr("falha sem descricao do cliente do banco");n=strlen(text);}
 lib_error(&db_error,"%.*s",(int)(n>500?500:n),text);
 return 0;
}
static int db_kind(uint64_t s){
 static const struct{const char*name;int kind;}names[]={{"sqlite",DB_SQLITE},{"postgresql",DB_POSTGRES},{"mysql",DB_MYSQL},{"mariadb",DB_MYSQL},{"mongodb",DB_MONGO},{"redis",DB_REDIS}};
 for(int i=0;i<6;i++)if(!strcmp(names[i].name,str(s)))return names[i].kind;
 fail("banco: sqlite, postgresql, mysql, mariadb, mongodb ou redis");
 return 0;
}
static int db_load(int kind){
 static const Import sqlite[]={NEED(sqlite3_open_v2),NEED(sqlite3_close_v2),NEED(sqlite3_busy_timeout),NEED(sqlite3_progress_handler),NEED(sqlite3_prepare_v2),NEED(sqlite3_bind_parameter_count),NEED(sqlite3_bind_int64),NEED(sqlite3_bind_double),NEED(sqlite3_bind_text),NEED(sqlite3_step),NEED(sqlite3_finalize),NEED(sqlite3_column_count),NEED(sqlite3_column_name),NEED(sqlite3_column_type),NEED(sqlite3_column_int64),NEED(sqlite3_column_double),NEED(sqlite3_column_blob),NEED(sqlite3_column_bytes),NEED(sqlite3_total_changes),NEED(sqlite3_changes),NEED(sqlite3_get_autocommit),NEED(sqlite3_errmsg)};
 static const Import pq[]={NEED(PQconnectdbParams),NEED(PQstatus),NEED(PQerrorMessage),NEED(PQfinish),NEED(PQsetNoticeProcessor),NEED(PQexecParams),NEED(PQresultStatus),NEED(PQresultErrorMessage),NEED(PQntuples),NEED(PQnfields),NEED(PQfname),NEED(PQftype),NEED(PQgetisnull),NEED(PQgetvalue),NEED(PQgetlength),NEED(PQcmdTuples),NEED(PQcmdStatus),NEED(PQclear)};
 static const Import mysql[]={NEED(mysql_init),NEED(mysql_options),NEED(mysql_real_connect),NEED(mysql_close),NEED(mysql_error),NEED(mysql_query),NEED(mysql_stmt_init),NEED(mysql_stmt_prepare),NEED(mysql_stmt_param_count),NEED(mysql_stmt_attr_set),NEED(mysql_stmt_bind_param),NEED(mysql_stmt_bind_result),NEED(mysql_stmt_execute),NEED(mysql_stmt_store_result),NEED(mysql_stmt_result_metadata),NEED(mysql_stmt_fetch),NEED(mysql_stmt_affected_rows),NEED(mysql_stmt_error),NEED(mysql_stmt_close),NEED(mysql_num_fields),NEED(mysql_fetch_fields),NEED(mysql_free_result)};
 static const Import redis[]={NEED(redisConnectWithTimeout),NEED(redisSetTimeout),NEED(redisCommandArgv),NEED(freeReplyObject),NEED(redisFree)};
 static const Import bson[]={NEED(bson_new_from_json),NEED(bson_new),NEED(bson_as_relaxed_extended_json),NEED(bson_destroy),NEED(bson_free)};
 static const Import mongo[]={NEED(mongoc_init),NEED(mongoc_log_set_handler),NEED(mongoc_uri_new_with_error),NEED(mongoc_uri_set_option_as_int32),NEED(mongoc_uri_get_database),NEED(mongoc_uri_destroy),NEED(mongoc_client_new_from_uri_with_error),NEED(mongoc_client_set_error_api),NEED(mongoc_client_destroy),NEED(mongoc_client_command_with_opts),NEED(mongoc_client_start_session),NEED(mongoc_client_session_start_transaction),NEED(mongoc_client_session_commit_transaction),NEED(mongoc_client_session_abort_transaction),NEED(mongoc_client_session_append),NEED(mongoc_client_session_destroy)};
 switch(kind){
  case DB_SQLITE:return LOAD(sqlite_lib,sqlite)||db_fail(sqlite_lib.problem);
  case DB_POSTGRES:return LOAD(pq_lib,pq)||db_fail(pq_lib.problem);
  case DB_MYSQL:return LOAD(mysql_lib,mysql)||db_fail(mysql_lib.problem);
  case DB_REDIS:return LOAD(redis_lib,redis)||db_fail(redis_lib.problem);
 }
 return (LOAD(bson_lib,bson)||db_fail(bson_lib.problem))&&(LOAD(mongo_lib,mongo)||db_fail(mongo_lib.problem));
}
static void db_shut(Database*x){
 if(x->kind==DB_CLOSED)return;
 struct sigaction old;pipe_hold(&old);
 switch(x->kind){
  case DB_SQLITE:sqlite3_close_v2(x->c);break;
  case DB_POSTGRES:PQfinish(x->c);break;
  case DB_MYSQL:mysql_close(x->c);break;
  case DB_REDIS:redisFree(x->c);break;
  case DB_MONGO:if(x->session)mongoc_client_session_destroy(x->session);mongoc_client_destroy(x->c);break;
 }
 pipe_free(&old);
 free(x->name);x->name=NULL;x->c=x->session=NULL;x->kind=DB_CLOSED;x->transaction=0;
}
static void db_release(Object*o){db_shut((Database*)o);}
static Database*db_get(uint64_t h){Database*x=object_get(h,OBJ_DB,"Database");if(!x->kind)fail("conexao de banco fechada");return x;}

/* Connection text of PostgreSQL, MySQL and Redis: name=value pairs, with single
   quotes around a value that has spaces and \ before a quote or another \. */
typedef struct { const char*name[34],*value[34]; int count; /* 30, three of PostgreSQL and the end */ char*text; size_t size; } Options;
static int options_parse(Options*o,const char*s){
 *o=(Options){.size=strlen(s)+1};
 char*p=o->text=memory(o->size),*w=p;
 strcpy(p,s);
 for(;;){
  p+=strspn(p," \t\n");
  if(!*p)return 1;
  size_t n=strcspn(p,"= \t\n'");
  if(!n||p[n]!='='||o->count==30)return db_fail("texto de conexao invalido: esperado nome=valor");
  o->name[o->count]=p;p[n]=0;p+=n+1;
  int quote=*p=='\'';
  if(quote)p++;
  o->value[o->count++]=w=p;
  for(;*p&&(quote?*p!='\'':!strchr(" \t\n",*p));p++){if(*p=='\\'&&p[1])p++;*w++=*p;}
  if(quote&&!*p)return db_fail("texto de conexao invalido: aspas sem fechamento");
  if(*p)p++;
  *w=0;
 }
}
static const char*option(Options*o,const char*name){for(int i=o->count;i--;)if(!strcmp(o->name[i],name))return o->value[i];return NULL;}
static int options_known(Options*o,const char*names){
 for(int i=0;i<o->count;i++){
  char key[40];snprintf(key,sizeof key," %.36s ",o->name[i]);
  if(!strstr(names,key)){lib_error(&db_error,"opcao de conexao desconhecida; aceitas:%s",names);return 0;}
 }
 return 1;
}
static int option_port(Options*o,int port){const char*s=option(o,"port");char*end;if(!s)return port;long v=strtol(s,&end,10);return *s&&!*end&&v>0&&v<65536?(int)v:db_fail("porta de conexao invalida");}
static void pq_quiet(void*x,const char*s){(void)x;(void)s;}
static void mongo_quiet(int level,const char*domain,const char*s,void*x){(void)level;(void)domain;(void)s;(void)x;}
static int sqlite_expired(void*x){return clock_ms()>((Database*)x)->deadline;}
static RedisReply*redis_run(Database*x,int n,const char**word,const size_t*size);

static int open_sqlite(Database*x,const char*s){
 // READWRITE|CREATE|FULLMUTEX, without URI: the text is only a path.
 int rc=sqlite3_open_v2(s,&x->c,2|4|0x10000,NULL);
 if(rc){db_fail(x->c?sqlite3_errmsg(x->c):"memoria insuficiente");sqlite3_close_v2(x->c);return 0;}
 sqlite3_busy_timeout(x->c,x->ms);sqlite3_progress_handler(x->c,1000,sqlite_expired,x);
 return 1;
}
static int open_postgres(Database*x,Options*o){
 char seconds[16],ms[16];
 // libpq waits at least two seconds.
 snprintf(seconds,sizeof seconds,"%d",x->ms<2000?2:(x->ms+999)/1000);snprintf(ms,sizeof ms,"%d",x->ms);
 o->name[o->count]="connect_timeout";o->value[o->count]=seconds;
 o->name[o->count+1]="client_encoding";o->value[o->count+1]="UTF8";
 o->name[o->count+2]="tcp_user_timeout";o->value[o->count+2]=ms;
 o->name[o->count+3]=NULL;
 x->c=PQconnectdbParams(o->name,o->value,0);
 if(!x->c)return db_fail("memoria insuficiente");
 if(PQstatus(x->c)){db_fail(PQerrorMessage(x->c));PQfinish(x->c);return 0;}
 PQsetNoticeProcessor(x->c,pq_quiet,NULL);
 const char*value=ms;
 void*r=PQexecParams(x->c,"SELECT set_config('statement_timeout',$1,false)",1,NULL,&value,NULL,NULL,0);
 int ok=PQresultStatus(r)==2;
 if(!ok){db_fail(PQerrorMessage(x->c));PQfinish(x->c);}
 PQclear(r);
 return ok;
}
static int open_mysql(Database*x,Options*o){
 int port=option_port(o,3306);unsigned seconds=(unsigned)(x->ms+999)/1000,none=0;char yes=1;
 if(!port||!options_known(o," host port user password dbname socket sslca "))return 0;
 x->c=mysql_init(NULL);
 if(!x->c)return db_fail("memoria insuficiente");
 mysql_options(x->c,0,&seconds);mysql_options(x->c,11,&seconds);mysql_options(x->c,12,&seconds); // connect, read and write timeout
 mysql_options(x->c,7,"utf8mb4");
 mysql_options(x->c,8,&none); // the server may not ask for local files
 const char*ca=option(o,"sslca");
 if(ca){mysql_options(x->c,27,ca);mysql_options(x->c,38,&yes);mysql_options(x->c,21,&yes);} // TLS required and verified
 if(!mysql_real_connect(x->c,option(o,"host"),option(o,"user"),option(o,"password"),option(o,"dbname"),(unsigned)port,option(o,"socket"),0)){db_fail(mysql_error(x->c));mysql_close(x->c);return 0;}
 return 1;
}
static int open_redis(Database*x,Options*o){
 int port=option_port(o,6379);struct timeval t={x->ms/1000,x->ms%1000*1000};
 if(!port||!options_known(o," host port user password dbname "))return 0;
 const char*host=option(o,"host"),*user=option(o,"user"),*password=option(o,"password"),*name=option(o,"dbname");
 x->c=redisConnectWithTimeout(host?host:"127.0.0.1",port,t);
 if(!x->c)return db_fail("memoria insuficiente");
 int ok=!((Redis*)x->c)->err||db_fail(((Redis*)x->c)->text);
 ok=ok&&(!redisSetTimeout(x->c,t)||db_fail("tempo limite recusado"));
 if(ok&&password){
  const char*word[]={"AUTH",user?user:"default",password};size_t size[]={4,strlen(word[1]),strlen(password)};
  RedisReply*r=redis_run(x,3,word,size);
  if(r)freeReplyObject(r);else ok=0;
 }
 if(ok&&name){
  const char*word[]={"SELECT",name};size_t size[]={6,strlen(name)};
  RedisReply*r=redis_run(x,2,word,size);
  if(r)freeReplyObject(r);else ok=0;
 }
 if(!ok)redisFree(x->c);
 return ok;
}
static int open_mongo(Database*x,const char*s){
 static int ready;BsonError error={0};
 if(!ready){mongoc_log_set_handler(mongo_quiet,NULL);mongoc_init();ready=1;}
 void*uri=mongoc_uri_new_with_error(s,&error);
 if(!uri)return db_fail("endereco MongoDB invalido: esperado mongodb://servidor:porta/banco");
 mongoc_uri_set_option_as_int32(uri,"connectTimeoutMS",x->ms);mongoc_uri_set_option_as_int32(uri,"socketTimeoutMS",x->ms);mongoc_uri_set_option_as_int32(uri,"serverSelectionTimeoutMS",x->ms);
 const char*name=mongoc_uri_get_database(uri);
 name=name&&*name?name:"test";
 x->name=memory(strlen(name)+1);strcpy(x->name,name);
 x->c=mongoc_client_new_from_uri_with_error(uri,&error);
 mongoc_uri_destroy(uri);
 int ok=x->c||db_fail(error.message);
 if(ok){
  mongoc_client_set_error_api(x->c,2);
  Bson reply,*ping=bson_new_from_json((const unsigned char*)"{\"ping\":1}",-1,&error);
  ok=mongoc_client_command_with_opts(x->c,x->name,ping,NULL,NULL,&reply,&error)||db_fail(error.message);
  bson_destroy(ping);bson_destroy(&reply);
  if(!ok)mongoc_client_destroy(x->c);
 }
 if(!ok){free(x->name);x->name=NULL;}
 return ok;
}
LIB(db_err){(void)a;return lib_error_text(&db_error);}
LIB(db_available){return (uint64_t)db_load(db_kind(A(0)));}
LIB(db_open){
 int kind=db_kind(A(0)),ok;const char*s=STR(1);
 if(INT(2)<1||INT(2)>86400000)fail("tempo limite entre 1 e 86400000 milissegundos");
 if(!db_load(kind))return 0;
 Database*x=object_new(sizeof(Database),OBJ_DB,db_release);
 x->ms=(int)A(2);x->deadline=INT64_MAX;
 struct sigaction old;pipe_hold(&old);
 if(kind==DB_SQLITE)ok=open_sqlite(x,s);
 else if(kind==DB_MONGO)ok=open_mongo(x,s);
 else{
  Options o;
  ok=options_parse(&o,s)&&(kind==DB_POSTGRES?open_postgres(x,&o):kind==DB_MYSQL?open_mysql(x,&o):open_redis(x,&o));
  explicit_bzero(o.text,o.size);free(o.text);
 }
 pipe_free(&old);
 if(!ok)return 0;
 x->kind=kind;
 return (uintptr_t)x;
}
LIB(db_close){db_shut(object_get(A(0),OBJ_DB,"Database"));return 0;}

static void result_release(Object*o){
 DbResult*r=(DbResult*)o;
 for(size_t i=0;i<r->rows*r->cols;i++)jfree(o,&r->cell[i]);
 if(r->name)for(size_t i=0;i<r->cols;i++)free(r->name[i]);
 free(r->name);free(r->cell);
}
static void result_columns(DbResult*r,size_t n){
 object_charge(&r->o,n*sizeof(char*));
 r->name=calloc(n?n:1,sizeof(char*));
 if(!r->name)fail("memoria insuficiente");
 r->cols=n;
}
static void result_name(DbResult*r,size_t i,const char*s){r->name[i]=object_text(&r->o,s,strlen(s));}
static JNode*result_row(DbResult*r){
 if(r->rows==r->cap){
  size_t cap=r->cap?r->cap*2:8,n=r->cols*sizeof(JNode);
  if(cap>OBJECT_LIMIT/n)fail("limite de memoria de objetos de biblioteca excedido");
  object_charge(&r->o,(cap-r->cap)*n);
  JNode*p=realloc(r->cell,cap*n);
  if(!p)fail("memoria insuficiente");
  r->cell=p;r->cap=cap;
 }
 JNode*row=r->cell+r->rows*r->cols;
 memset(row,0,r->cols*sizeof(JNode));r->rows++;
 return row;
}
static int cell_text(Object*o,JNode*x,const char*s,size_t n){
 if(memchr(s,0,n)||!utf8_valid(s,n))return db_fail("o banco devolveu texto com NUL ou fora de UTF-8");
 jtext(o,x,s,n);
 return 1;
}
static int cell_blob(Object*o,JNode*x,const unsigned char*p,size_t n){
 if(n>STR_LIMIT/2)return db_fail("conteudo binario grande demais");
 char*s=memory(2*n+1);
 for(size_t i=0;i<n;i++){s[2*i]="0123456789abcdef"[p[i]>>4];s[2*i+1]="0123456789abcdef"[p[i]&15];}
 jtext(o,x,s,2*n);free(s);
 return 1;
}
// NaN and infinities do not exist in JSON and become text.
static void cell_double(Object*o,JNode*x,double v){
 if(isfinite(v)){x->type=J_DOUBLE;x->u.d=v;return;}
 const char*s=isnan(v)?"NaN":v>0?"Infinity":"-Infinity";
 jtext(o,x,s,strlen(s));
}
// Parameters: an array of null, booleans, numbers and texts. A nested array or
// object goes as JSON text.
static JNode*db_params(uint64_t h){static JNode empty={.type=J_ARRAY};return h?jroot(h,J_ARRAY,NULL):&empty;}
static char**param_texts(JNode*p){
 uint32_t n=p->u.list.count;char**text=memory((n+1)*sizeof(char*)),b[48];
 for(uint32_t i=0;i<n;i++){
  JNode*x=&p->u.list.item[i];Text t={0};
  text[i]=NULL;
  if(x->type==J_NULL)continue;
  if(x->type==J_STR)text_add(&t,x->u.str.s,x->u.str.n);
  else if(x->type==J_DOUBLE){snprintf(b,sizeof b,"%.17g",x->u.d);text_str(&t,b);}
  else jprint(&t,x,0,0);
  text_char(&t,0);text[i]=t.p;
 }
 return text;
}
static void param_free(char**text,uint32_t n){for(uint32_t i=0;i<n;i++)free(text[i]);free(text);}

static int run_sqlite(Database*x,const char*sql,JNode*p,DbResult*r,int64_t*changed){
 void*st=NULL,*more=NULL;const char*tail;uint32_t n=p->u.list.count;int ok=1,rc=0;
 x->deadline=clock_ms()+x->ms;
 if(sqlite3_prepare_v2(x->c,sql,-1,&st,&tail))return db_fail(sqlite3_errmsg(x->c));
 if(!st)return db_fail("comando SQL vazio");
 if(sqlite3_prepare_v2(x->c,tail,-1,&more,NULL)||more){sqlite3_finalize(more);sqlite3_finalize(st);return db_fail("apenas um comando SQL por chamada");}
 if(sqlite3_bind_parameter_count(st)!=(int)n){sqlite3_finalize(st);return db_fail("quantidade de parametros diferente do comando SQL");}
 char**text=param_texts(p);
 for(uint32_t i=0;i<n&&!rc;i++){
  JNode*v=&p->u.list.item[i];
  if(v->type==J_INT||v->type==J_BOOL)rc=sqlite3_bind_int64(st,(int)i+1,v->u.i);
  else if(v->type==J_DOUBLE)rc=sqlite3_bind_double(st,(int)i+1,v->u.d);
  else if(v->type!=J_NULL)rc=sqlite3_bind_text(st,(int)i+1,text[i],-1,NULL);
 }
 if(rc)ok=db_fail(sqlite3_errmsg(x->c)); // such as a text above the limit of SQLite
 int cols=sqlite3_column_count(st),before=sqlite3_total_changes(x->c);
 result_columns(r,(size_t)cols);
 for(int i=0;i<cols;i++)result_name(r,(size_t)i,sqlite3_column_name(st,i));
 while(ok&&(rc=sqlite3_step(st))==100){
  JNode*row=result_row(r);
  for(int i=0;ok&&i<cols;i++)switch(sqlite3_column_type(st,i)){
   case 1:row[i].type=J_INT;row[i].u.i=sqlite3_column_int64(st,i);break;
   case 2:cell_double(&r->o,&row[i],sqlite3_column_double(st,i));break;
   case 3:case 4:{
    const void*b=sqlite3_column_blob(st,i);size_t k=(size_t)sqlite3_column_bytes(st,i);
    ok=sqlite3_column_type(st,i)==3?cell_text(&r->o,&row[i],b?b:"",k):cell_blob(&r->o,&row[i],b,k);
   }
  }
 }
 if(ok&&rc!=101)ok=db_fail(rc==9?"tempo limite excedido":sqlite3_errmsg(x->c));
 *changed=sqlite3_total_changes(x->c)!=before?sqlite3_changes(x->c):0;
 sqlite3_finalize(st);param_free(text,n);
 x->deadline=INT64_MAX;
 return ok;
}
static int run_postgres(Database*x,const char*sql,JNode*p,DbResult*r,int64_t*changed){
 uint32_t n=p->u.list.count;
 if(n>65535)return db_fail("parametros demais");
 char**text=param_texts(p);
 void*q=PQexecParams(x->c,sql,(int)n,NULL,(const char*const*)text,NULL,NULL,0);
 param_free(text,n);
 int status=q?PQresultStatus(q):7,ok=status==1||status==2; // COMMAND_OK or TUPLES_OK
 if(!ok)db_fail(status==0?"comando SQL vazio":status==3||status==4||status==8?"COPY nao e suportado":q&&*PQresultErrorMessage(q)?PQresultErrorMessage(q):PQerrorMessage(x->c));
 else{
  int cols=PQnfields(q),rows=PQntuples(q);
  *changed=strtoll(PQcmdTuples(q),NULL,10);
  // COMMIT after an error answers ROLLBACK.
  if(!strcmp(sql,"COMMIT")&&strcmp(PQcmdStatus(q),"COMMIT"))ok=db_fail("transacao desfeita por erro anterior");
  result_columns(r,(size_t)cols);
  for(int i=0;i<cols;i++)result_name(r,(size_t)i,PQfname(q,i));
  for(int k=0;ok&&cols&&k<rows;k++){
   JNode*row=result_row(r);
   for(int i=0;ok&&i<cols;i++){
    if(PQgetisnull(q,k,i))continue;
    const char*s=PQgetvalue(q,k,i);size_t size=(size_t)PQgetlength(q,k,i);
    switch(PQftype(q,i)){
     case 16:row[i].type=J_BOOL;row[i].u.i=*s=='t';break;
     case 20:case 21:case 23:case 26:row[i].type=J_INT;row[i].u.i=strtoll(s,NULL,10);break;
     case 700:case 701:cell_double(&r->o,&row[i],strtod(s,NULL));break;
     case 17:if(size>=2&&s[0]=='\\'&&s[1]=='x'){jtext(&r->o,&row[i],s+2,size-2);break;} // bytea in hexadecimal
     __attribute__((fallthrough));
     default:ok=cell_text(&r->o,&row[i],s,size);
    }
   }
  }
 }
 if(q)PQclear(q);
 return ok;
}
enum { MY_FLOAT=4, MY_DOUBLE=5, MY_NULL=6, MY_BIGINT=8, MY_BIT=16, MY_STRING=254 };
static int mysql_cells(DbResult*r,void*st,void*meta,unsigned cols){
 MyField*f=mysql_fetch_fields(meta);MyBind*b=memory(cols*sizeof(MyBind));unsigned long*size=memory(cols*sizeof(long));char*null=memory(cols);
 int ok=1,rc=0;
 memset(b,0,cols*sizeof(MyBind));
 for(unsigned i=0;i<cols;i++){
  int t=f[i].type;
  b[i].buffer_type=(t>=1&&t<=3)||t==8||t==9||t==13?MY_BIGINT:t==MY_FLOAT||t==MY_DOUBLE?MY_DOUBLE:MY_STRING;
  b[i].buffer_length=b[i].buffer_type==MY_STRING?f[i].max_length+1:8;
  b[i].is_unsigned=(f[i].flags&32)!=0;
  b[i].buffer=memory(b[i].buffer_length);b[i].length=&size[i];b[i].is_null=&null[i];
 }
 if(mysql_stmt_bind_result(st,b))ok=db_fail(mysql_stmt_error(st));
 while(ok&&!(rc=mysql_stmt_fetch(st))){
  JNode*row=result_row(r);
  for(unsigned i=0;ok&&i<cols;i++){
   if(null[i])continue;
   if(b[i].buffer_type==MY_DOUBLE){double v;memcpy(&v,b[i].buffer,8);cell_double(&r->o,&row[i],v);}
   else if(b[i].buffer_type==MY_BIGINT){
    int64_t v;memcpy(&v,b[i].buffer,8);
    if(v<0&&b[i].is_unsigned){char s[24];int k=snprintf(s,sizeof s,"%" PRIu64,(uint64_t)v);jtext(&r->o,&row[i],s,(size_t)k);} // above Int
    else{row[i].type=J_INT;row[i].u.i=v;}
   }
   // Character set 63 of a text type marks binary content.
   else if(f[i].type==MY_BIT||(f[i].charset==63&&f[i].type>=249&&f[i].type<=254))ok=cell_blob(&r->o,&row[i],b[i].buffer,size[i]);
   else ok=cell_text(&r->o,&row[i],b[i].buffer,size[i]);
  }
 }
 if(ok&&rc!=100)ok=db_fail(rc==101?"conteudo truncado":mysql_stmt_error(st));
 for(unsigned i=0;i<cols;i++)free(b[i].buffer);
 free(b);free(size);free(null);
 return ok;
}
static int run_mysql(Database*x,const char*sql,JNode*p,DbResult*r,int64_t*changed){
 uint32_t n=p->u.list.count;void*st=mysql_stmt_init(x->c);char yes=1;
 if(!st)return db_fail(mysql_error(x->c));
 int ok=!mysql_stmt_prepare(st,sql,strlen(sql))||db_fail(mysql_stmt_error(st));
 ok=ok&&(mysql_stmt_param_count(st)==n||db_fail("quantidade de parametros diferente do comando SQL"));
 char**text=param_texts(p);
 MyBind*b=memory(n*sizeof(MyBind));memset(b,0,n*sizeof(MyBind));
 for(uint32_t i=0;i<n;i++){
  JNode*v=&p->u.list.item[i];
  b[i].buffer=v->type==J_DOUBLE?(void*)&v->u.d:v->type<=J_INT?(void*)&v->u.i:text[i];
  b[i].buffer_type=v->type==J_NULL?MY_NULL:v->type==J_DOUBLE?MY_DOUBLE:v->type<=J_INT?MY_BIGINT:MY_STRING;
  if(b[i].buffer_type==MY_STRING)b[i].buffer_length=strlen(text[i]);
 }
 if(ok&&((n&&mysql_stmt_bind_param(st,b))||mysql_stmt_attr_set(st,0,&yes)||mysql_stmt_execute(st)))ok=db_fail(mysql_stmt_error(st));
 if(ok){
  void*meta=mysql_stmt_result_metadata(st);
  if(!meta){*changed=(int64_t)mysql_stmt_affected_rows(st);result_columns(r,0);}
  else{
   ok=!mysql_stmt_store_result(st)||db_fail(mysql_stmt_error(st));
   if(ok){
    // max_length is known only after the rows arrive.
    mysql_free_result(meta);meta=mysql_stmt_result_metadata(st);
    unsigned cols=mysql_num_fields(meta);
    result_columns(r,cols);
    for(unsigned i=0;i<cols;i++)result_name(r,i,mysql_fetch_fields(meta)[i].name);
    ok=mysql_cells(r,st,meta,cols);
   }
   mysql_free_result(meta);
  }
 }
 free(b);param_free(text,n);mysql_stmt_close(st);
 return ok;
}
static int db_run(Database*x,const char*sql,JNode*params,DbResult*r,int64_t*changed){
 struct sigaction old;int ok;
 *changed=0;
 pipe_hold(&old);
 switch(x->kind){
  case DB_SQLITE:ok=run_sqlite(x,sql,params,r,changed);break;
  case DB_POSTGRES:ok=run_postgres(x,sql,params,r,changed);break;
  case DB_MYSQL:ok=run_mysql(x,sql,params,r,changed);break;
  default:pipe_free(&old);fail("MongoDB e Redis usam Fcc_DBCOMMAND");return 0;
 }
 pipe_free(&old);
 return ok;
}
static DbResult*result_new(void){return object_new(sizeof(DbResult),OBJ_RESULT,result_release);}
LIB(db_exec){DbResult*r=result_new();int64_t changed;return db_run(db_get(A(0)),STR(1),db_params(A(2)),r,&changed)?(uint64_t)changed:UINT64_MAX;}
LIB(db_query){DbResult*r=result_new();int64_t changed;return db_run(db_get(A(0)),STR(1),db_params(A(2)),r,&changed)?(uintptr_t)r:0;}

static RedisReply*redis_run(Database*x,int n,const char**word,const size_t*size){
 RedisReply*r=redisCommandArgv(x->c,n,word,size);
 if(!r){db_fail(((Redis*)x->c)->err==1&&(errno==EAGAIN||errno==EWOULDBLOCK)?"tempo limite excedido":((Redis*)x->c)->text);return NULL;}
 if(r->type==6){db_fail(r->str);freeReplyObject(r);return NULL;}
 return r;
}
static int redis_json(Object*o,JNode*x,const RedisReply*r){
 switch(r->type){
  case 1:case 5:case 14:return cell_text(o,x,r->str,r->len);
  case 3:x->type=J_INT;x->u.i=r->integer;return 1;
  case 4:return 1;
  case 6:return db_fail(r->str);
  case 7:cell_double(o,x,r->dval);return 1;
  case 8:x->type=J_BOOL;x->u.i=r->integer!=0;return 1;
  case 2:case 9:case 10:
   x->type=J_ARRAY;
   for(size_t i=0;i<r->elements;i++){JNode item={0};int ok=redis_json(o,&item,r->element[i]);*jslot(o,x)=item;x->u.list.count++;if(!ok)return 0;}
   return 1;
 }
 return db_fail("resposta Redis nao suportada");
}
static Json*command_redis(Database*x,JNode*p){
 uint32_t n=p->u.list.count;
 for(uint32_t i=0;i<n;i++)if(p->u.list.item[i].type==J_NULL)fail("comando Redis nao aceita NULL");
 if(!n)fail("comando Redis vazio");
 char**text=param_texts(p);size_t*size=memory(n*sizeof(size_t));
 for(uint32_t i=0;i<n;i++)size[i]=strlen(text[i]);
 RedisReply*r=redis_run(x,(int)n,(const char**)text,size);
 Json*j=NULL;
 if(r){j=json_new();if(!redis_json(&j->o,&j->root,r))j=NULL;freeReplyObject(r);}
 free(size);param_free(text,n);
 return j;
}
static Json*command_mongo(Database*x,JNode*p){
 BsonError error={0};Text t={0};Json*j=NULL;
 jprint(&t,p,0,0);text_char(&t,0);
 Bson reply,*command=bson_new_from_json((unsigned char*)t.p,-1,&error),*options=bson_new();
 free(t.p);
 if(!command)db_fail(error.message);
 else if(x->transaction&&!mongoc_client_session_append(x->session,options,&error))db_fail(error.message);
 else{
  int ok=mongoc_client_command_with_opts(x->c,x->name,command,NULL,options,&reply,&error)||db_fail(error.message);
  size_t n;char*s=ok?bson_as_relaxed_extended_json(&reply,&n):NULL;
  if(s){
   j=json_parse(s,n,&db_error);
   JNode*e=NULL;int64_t at;
   // A write that a rule of the collection refused answers without a failure.
   if(j&&j->root.type==J_OBJECT&&(at=jfind(&j->o,&j->root,"writeErrors"))>=0){
    e=&j->root.u.list.item[at];
    if(e->type==J_ARRAY&&e->u.list.count&&(e=e->u.list.item)->type==J_OBJECT&&(at=jfind(&j->o,e,"errmsg"))>=0&&e->u.list.item[at].type==J_STR)db_fail(e->u.list.item[at].u.str.s);
    else db_fail("escrita recusada pelo MongoDB");
    j=NULL;
   }
   bson_free(s);
  }else if(ok)db_fail("resposta MongoDB invalida");
  bson_destroy(&reply);
 }
 if(command)bson_destroy(command);
 bson_destroy(options);
 return j;
}
LIB(db_command){
 Database*x=db_get(A(0));
 if(x->kind!=DB_MONGO&&x->kind!=DB_REDIS)fail("Fcc_DBCOMMAND atende MongoDB e Redis; para SQL use Fcc_DBQUERY ou Fcc_DBEXEC");
 JNode*p=jroot(A(1),x->kind==DB_MONGO?J_OBJECT:J_ARRAY,NULL);
 struct sigaction old;pipe_hold(&old);
 Json*j=x->kind==DB_MONGO?command_mongo(x,p):command_redis(x,p);
 pipe_free(&old);
 return (uintptr_t)j;
}
static int transaction_mongo(Database*x,const char*word){
 BsonError error={0};Bson reply;int ok;
 if(*word=='B'){
  if(!x->session&&!(x->session=mongoc_client_start_session(x->c,NULL,&error)))return db_fail(error.message);
  return mongoc_client_session_start_transaction(x->session,NULL,&error)||db_fail(error.message);
 }
 if(*word=='R')return mongoc_client_session_abort_transaction(x->session,&error)||db_fail(error.message);
 ok=mongoc_client_session_commit_transaction(x->session,&reply,&error)||db_fail(error.message);
 bson_destroy(&reply);
 return ok;
}
static int transaction_redis(Database*x,const char*word){
 const char*command=*word=='B'?"MULTI":*word=='C'?"EXEC":"DISCARD";size_t n=strlen(command);
 RedisReply*r=redis_run(x,1,&command,&n);
 if(!r)return 0;
 int ok=r->type!=4||db_fail("transacao cancelada: chave observada mudou");
 for(size_t i=0;ok&&r->type==2&&i<r->elements;i++)if(r->element[i]->type==6)ok=db_fail(r->element[i]->str);
 freeReplyObject(r);
 return ok;
}
static uint64_t transaction(const uint64_t*a,const char*word){
 Database*x=db_get(A(0));int begin=*word=='B',ok;int64_t changed;
 if(begin==x->transaction)return (uint64_t)db_fail(begin?"ja existe uma transacao aberta":"nenhuma transacao aberta");
 struct sigaction old;pipe_hold(&old);
 if(x->kind==DB_MONGO)ok=transaction_mongo(x,word);
 else if(x->kind==DB_REDIS)ok=transaction_redis(x,word);
 // MySQL does not prepare these commands.
 else if(x->kind==DB_MYSQL)ok=!mysql_query(x->c,begin?"START TRANSACTION":word)||db_fail(mysql_error(x->c));
 else ok=db_run(x,word,db_params(0),result_new(),&changed);
 pipe_free(&old);
 x->transaction=x->kind==DB_SQLITE?!sqlite3_get_autocommit(x->c):begin&&ok;
 return (uint64_t)ok;
}
LIB(db_begin){return transaction(a,"BEGIN");}
LIB(db_commit){return transaction(a,"COMMIT");}
LIB(db_rollback){return transaction(a,"ROLLBACK");}

static DbResult*result_get(uint64_t h){return object_get(h,OBJ_RESULT,"DbResult");}
static JNode*db_cell(const uint64_t*a){DbResult*r=result_get(A(0));if(A(1)>=r->rows||A(2)>=r->cols)fail("celula do resultado fora dos limites");return &r->cell[A(1)*r->cols+A(2)];}
LIB(db_rows){return result_get(A(0))->rows;}
LIB(db_cols){return result_get(A(0))->cols;}
LIB(db_name){DbResult*r=result_get(A(0));if(A(1)>=r->cols)fail("coluna do resultado fora dos limites");return str_copy(r->name[A(1)],strlen(r->name[A(1)]));}
LIB(db_column){DbResult*r=result_get(A(0));for(size_t i=0;i<r->cols;i++)if(!strcmp(r->name[i],STR(1)))return i;return UINT64_MAX;}
LIB(db_isnull){return db_cell(a)->type==J_NULL;}
static JNode*db_filled(const uint64_t*a){JNode*x=db_cell(a);if(x->type==J_NULL)fail("celula do resultado e NULL");return x;}
LIB(db_text){
 JNode*x=db_filled(a);
 if(x->type==J_STR)return str_copy(x->u.str.s,x->u.str.n);
 Text t={0};jprint(&t,x,0,0);
 return text_done(&t);
}
LIB(db_int){JNode*x=db_filled(a);if(x->type!=J_INT&&x->type!=J_BOOL)fail("celula do resultado nao e inteira");return (uint64_t)x->u.i;}
// A decimal column arrives as text, so that no digit is lost.
LIB(db_double){
 JNode*x=db_filled(a);
 if(x->type==J_DOUBLE)return bits(x->u.d);
 if(x->type==J_INT)return bits((double)x->u.i);
 char*end;double v=x->type==J_STR?strtod(x->u.str.s,&end):0;
 if(x->type!=J_STR||!x->u.str.n||*end||!isfinite(v))fail("celula do resultado nao e numerica");
 return bits(v);
}
// An array with one object per row.
LIB(db_json){
 DbResult*r=result_get(A(0));Json*j=json_new();
 j->root.type=J_ARRAY;
 for(size_t i=0;i<r->rows;i++){
  JNode row={.type=J_OBJECT};
  for(size_t k=0;k<r->cols;k++){JNode v={0};jcopy(&j->o,&v,&r->cell[i*r->cols+k]);*jmember(&j->o,&row,r->name[k],strlen(r->name[k]))=v;}
  *jslot(&j->o,&j->root)=row;j->root.u.list.count++;
 }
 return (uintptr_t)j;
}
