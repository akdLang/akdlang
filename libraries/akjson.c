/* AKJSON: RFC 8259. A document owns its whole tree: reading a part or
   inserting a value copies it, so two variables never share a part. */
#define JSON_DEPTH 256
enum { J_NULL, J_BOOL, J_INT, J_DOUBLE, J_STR, J_ARRAY, J_OBJECT };
typedef struct JNode {
 int type;
 union {
  int64_t i; double d;
  struct { char*s; size_t n; } str;
  struct { struct JNode*item; char**key; uint32_t*index; uint32_t count,cap,slots; } list;
 } u;
} JNode;
typedef struct { Object o; JNode root; } Json;
static LibError json_error;

static void*jalloc(Object*o,size_t n){object_charge(o,n);return memory(n);}
static void jdrop(Object*o,void*p,size_t n){if(p){free(p);object_discharge(o,n);}}
static void jindex_drop(Object*o,JNode*x){jdrop(o,x->u.list.index,x->u.list.slots*sizeof(uint32_t));x->u.list.index=NULL;x->u.list.slots=0;}
static void jfree(Object*o,JNode*x){ // depth is limited by JSON_DEPTH
 if(x->type==J_STR)jdrop(o,x->u.str.s,x->u.str.n+1);
 if(x->type>=J_ARRAY){
  for(uint32_t i=0;i<x->u.list.count;i++){
   if(x->type==J_OBJECT)jdrop(o,x->u.list.key[i],strlen(x->u.list.key[i])+1);
   jfree(o,&x->u.list.item[i]);
  }
  jdrop(o,x->u.list.item,x->u.list.cap*sizeof(JNode));
  jdrop(o,x->u.list.key,x->u.list.cap*sizeof(char*));
  jindex_drop(o,x);
 }
 *x=(JNode){0};
}
static void json_release(Object*o){jfree(o,&((Json*)o)->root);}
static Json*json_new(void){return object_new(sizeof(Json),OBJ_JSON,json_release);}
static Json*json_get(uint64_t h){return object_get(h,OBJ_JSON,"Json");}
static void jtext(Object*o,JNode*x,const char*s,size_t n){x->type=J_STR;x->u.str.s=object_text(o,s,n);x->u.str.n=n;}
static JNode*jslot(Object*o,JNode*x){ // room for one more item, not counted yet
 if(x->u.list.count==x->u.list.cap){
  if(x->u.list.cap>>31)fail("limite de memoria de objetos de biblioteca excedido");
  uint32_t cap=x->u.list.cap?x->u.list.cap*2:4;
  JNode*item=jalloc(o,cap*sizeof(JNode));
  if(x->u.list.count)memcpy(item,x->u.list.item,x->u.list.count*sizeof(JNode));
  jdrop(o,x->u.list.item,x->u.list.cap*sizeof(JNode));
  x->u.list.item=item;
  if(x->type==J_OBJECT){
   char**key=jalloc(o,cap*sizeof(char*));
   if(x->u.list.count)memcpy(key,x->u.list.key,x->u.list.count*sizeof(char*));
   jdrop(o,x->u.list.key,x->u.list.cap*sizeof(char*));
   x->u.list.key=key;
  }
  x->u.list.cap=cap;
 }
 JNode*slot=&x->u.list.item[x->u.list.count];
 *slot=(JNode){0};
 return slot;
}
static uint64_t jhash(const char*s){uint64_t h=UINT64_C(14695981039346656037);for(;*s;s++)h=(h^(unsigned char)*s)*UINT64_C(1099511628211);return h^(h>>29);}
static void jindex_add(JNode*x,uint32_t i){uint64_t h=jhash(x->u.list.key[i]);while(x->u.list.index[h&(x->u.list.slots-1)])h++;x->u.list.index[h&(x->u.list.slots-1)]=i+1;}
// Position of the key, or -1. A large object has a table of positions.
static int64_t jfind(Object*o,JNode*x,const char*key){
 uint32_t n=x->u.list.count;
 if(n<16){for(uint32_t i=0;i<n;i++)if(!strcmp(x->u.list.key[i],key))return i;return -1;}
 if(x->u.list.slots<2*n){
  jindex_drop(o,x);
  uint32_t slots=64;while(slots<4*n)slots*=2;
  x->u.list.index=jalloc(o,slots*sizeof(uint32_t));memset(x->u.list.index,0,slots*sizeof(uint32_t));
  x->u.list.slots=slots;
  for(uint32_t i=0;i<n;i++)jindex_add(x,i);
 }
 for(uint64_t h=jhash(key);;h++){
  uint32_t at=x->u.list.index[h&(x->u.list.slots-1)];
  if(!at)return -1;
  if(!strcmp(x->u.list.key[at-1],key))return at-1;
 }
}
// The slot of the key, emptied if it already existed.
static JNode*jmember(Object*o,JNode*x,const char*key,size_t n){
 int64_t at=jfind(o,x,key);
 if(at>=0){jfree(o,&x->u.list.item[at]);return &x->u.list.item[at];}
 JNode*slot=jslot(o,x);
 x->u.list.key[x->u.list.count]=object_text(o,key,n);
 x->u.list.count++;
 if(x->u.list.index&&x->u.list.slots>=2*x->u.list.count)jindex_add(x,x->u.list.count-1);
 else jindex_drop(o,x);
 return slot;
}
static void jremove(Object*o,JNode*x,uint32_t i){
 uint32_t rest=x->u.list.count-i-1;
 jfree(o,&x->u.list.item[i]);
 memmove(x->u.list.item+i,x->u.list.item+i+1,rest*sizeof(JNode));
 if(x->type==J_OBJECT){
  jdrop(o,x->u.list.key[i],strlen(x->u.list.key[i])+1);
  memmove(x->u.list.key+i,x->u.list.key+i+1,rest*sizeof(char*));
  jindex_drop(o,x);
 }
 x->u.list.count--;
}
static void jcopy(Object*o,JNode*to,const JNode*from){
 if(from->type==J_STR){jtext(o,to,from->u.str.s,from->u.str.n);return;}
 if(from->type<J_ARRAY){*to=*from;return;}
 uint32_t n=from->u.list.count;
 *to=(JNode){.type=from->type};
 if(!n)return;
 to->u.list.item=jalloc(o,n*sizeof(JNode));
 if(from->type==J_OBJECT)to->u.list.key=jalloc(o,n*sizeof(char*));
 to->u.list.cap=n;
 for(uint32_t i=0;i<n;i++){
  if(from->type==J_OBJECT)to->u.list.key[i]=object_text(o,from->u.list.key[i],strlen(from->u.list.key[i]));
  jcopy(o,&to->u.list.item[i],&from->u.list.item[i]);
 }
 to->u.list.count=n;
}
static int jdepth(const JNode*x){
 int most=0;
 if(x->type>=J_ARRAY)for(uint32_t i=0;i<x->u.list.count;i++){int k=jdepth(&x->u.list.item[i]);if(k>most)most=k;}
 return most+(x->type>=J_ARRAY);
}

typedef struct { const char*start,*p,*end; Object*o; const char*error; } JParser;
static int jbad(JParser*j,const char*error){if(!j->error)j->error=error;return 0;}
static void jspace(JParser*j){while(j->p<j->end&&(*j->p==' '||*j->p=='\t'||*j->p=='\n'||*j->p=='\r'))j->p++;}
static int jhex(JParser*j,uint32_t*v){
 *v=0;
 for(int i=0;i<4;i++){int k=j->p<j->end?digit_of(*j->p):99;if(k>15)return jbad(j,"escape \\u invalido");*v=*v*16+(uint32_t)k;j->p++;}
 return 1;
}
static int jstring(JParser*j,Text*t){
 j->p++;t->n=0;text_room(t,1);
 for(;;){
  if(j->p>=j->end)return jbad(j,"texto sem fechamento");
  unsigned char c=(unsigned char)*j->p;
  if(c=='"'){j->p++;*text_room(t,1)=0;return 1;}
  if(c<32)return jbad(j,"caractere de controle em texto");
  if(c!='\\'){
   uint32_t cp;int w=char_decode((const unsigned char*)j->p,(size_t)(j->end-j->p),&cp);
   if(w<=0)return jbad(j,"UTF-8 invalido");
   text_add(t,j->p,(size_t)w);j->p+=w;continue;
  }
  j->p++;
  char e=j->p<j->end?*j->p++:0;
  const char*at=e?strchr("\"\\/bfnrt",e):NULL;
  if(at){text_char(t,"\"\\/\b\f\n\r\t"[at-"\"\\/bfnrt"]);continue;}
  if(e!='u')return jbad(j,"escape de texto invalido");
  uint32_t v,low;
  if(!jhex(j,&v))return 0;
  if(v>=0xd800&&v<0xdc00){
   if(j->end-j->p<6||j->p[0]!='\\'||j->p[1]!='u')return jbad(j,"par substituto Unicode incompleto");
   j->p+=2;
   if(!jhex(j,&low))return 0;
   if(low<0xdc00||low>0xdfff)return jbad(j,"par substituto Unicode invalido");
   v=0x10000+((v-0xd800)<<10)+(low-0xdc00);
  }
  if(!v)return jbad(j,"caractere NUL nao representavel em Str");
  if(!char_scalar(v))return jbad(j,"par substituto Unicode invalido");
  text_scalar(t,v);
 }
}
static int jnumber(JParser*j,JNode*x){
 const char*s=j->p,*p=s;int real=0;
 #define DIGIT(p) ((p)<j->end&&*(p)>='0'&&*(p)<='9')
 if(*p=='-')p++;
 if(!DIGIT(p))return jbad(j,"numero invalido");
 if(*p=='0')p++;else while(DIGIT(p))p++;
 if(DIGIT(p))return jbad(j,"numero com zero a esquerda");
 if(p<j->end&&*p=='.'){real=1;p++;if(!DIGIT(p))return jbad(j,"numero invalido");while(DIGIT(p))p++;}
 if(p<j->end&&(*p=='e'||*p=='E')){real=1;p++;if(p<j->end&&(*p=='+'||*p=='-'))p++;if(!DIGIT(p))return jbad(j,"numero invalido");while(DIGIT(p))p++;}
 #undef DIGIT
 j->p=p;
 // The text ends in NUL, so strtod never leaves it.
 if(!real){errno=0;long long v=strtoll(s,NULL,10);if(!errno){x->type=J_INT;x->u.i=v;return 1;}}
 x->type=J_DOUBLE;x->u.d=strtod(s,NULL);
 return isfinite(x->u.d)?1:jbad(j,"numero fora do intervalo de Double");
}
static int jvalue(JParser*j,JNode*x,int depth,Text*t){
 jspace(j);
 if(j->p>=j->end)return jbad(j,"valor esperado");
 char c=*j->p;
 if(c=='"'){if(!jstring(j,t))return 0;jtext(j->o,x,t->p,t->n);return 1;}
 if(c=='-'||(c>='0'&&c<='9'))return jnumber(j,x);
 if(c=='['||c=='{'){
  if(depth>=JSON_DEPTH)return jbad(j,"limite de 256 niveis excedido");
  char close=c=='['?']':'}';
  x->type=c=='['?J_ARRAY:J_OBJECT;
  j->p++;jspace(j);
  if(j->p<j->end&&*j->p==close){j->p++;return 1;}
  for(;;){
   JNode item={0},*slot;
   if(x->type==J_OBJECT){
    jspace(j);
    if(j->p>=j->end||*j->p!='"')return jbad(j,"nome de propriedade esperado");
    if(!jstring(j,t))return 0;
    slot=jmember(j->o,x,t->p,t->n); // a repeated name keeps the last value
    jspace(j);
    if(j->p>=j->end||*j->p!=':')return jbad(j,"esperado ':'");
    j->p++;
   }else{slot=jslot(j->o,x);x->u.list.count++;}
   int ok=jvalue(j,&item,depth+1,t);
   *slot=item; // also after an error, so that it is released with the tree
   if(!ok)return 0;
   jspace(j);
   if(j->p<j->end&&*j->p==close){j->p++;return 1;}
   if(j->p>=j->end||*j->p!=',')return jbad(j,close==']'?"esperado ',' ou ']'":"esperado ',' ou '}'");
   j->p++;
  }
 }
 static const struct{const char*word;int type;int64_t v;}words[]={{"true",J_BOOL,1},{"false",J_BOOL,0},{"null",J_NULL,0}};
 for(int i=0;i<3;i++){
  size_t n=strlen(words[i].word);
  if((size_t)(j->end-j->p)>=n&&!memcmp(j->p,words[i].word,n)){j->p+=n;x->type=words[i].type;x->u.i=words[i].v;return 1;}
 }
 return jbad(j,"valor esperado");
}
static Json*json_parse(const char*s,size_t n,LibError*error){
 Json*x=json_new();Text t={0};
 JParser j={s,s,s+n,&x->o,NULL};
 if(n>=3&&!memcmp(s,"\xef\xbb\xbf",3))j.p+=3;
 int ok=jvalue(&j,&x->root,0,&t);
 if(ok){jspace(&j);if(j.p<j.end)ok=jbad(&j,"conteudo depois do documento");}
 free(t.p);
 if(ok)return x;
 size_t line=1,column=1;
 for(const char*p=s;p<j.p;p++){if(*p=='\n'){line++;column=1;}else if(((unsigned char)*p&0xc0)!=0x80)column++;}
 lib_error(error,"linha %zu, coluna %zu: %s",line,column,tr(j.error));
 jfree(&x->o,&x->root);
 return NULL;
}
static void jquote(Text*t,const char*s,size_t n){
 text_char(t,'"');
 for(size_t i=0,from=0;i<=n;i++){
  unsigned char c=i<n?(unsigned char)s[i]:0;
  if(i<n&&c>=32&&c!='"'&&c!='\\')continue;
  text_add(t,s+from,i-from);from=i+1;
  if(i==n)break;
  const char*at=strchr("\"\\\b\f\n\r\t",c);
  if(at){text_char(t,'\\');text_char(t,"\"\\bfnrt"[at-"\"\\\b\f\n\r\t"]);}
  else{char b[8];snprintf(b,sizeof b,"\\u%04x",c);text_str(t,b);}
 }
 text_char(t,'"');
}
static void jprint(Text*t,const JNode*x,int indent,int level){
 char b[48];
 switch(x->type){
  case J_NULL:text_str(t,"null");return;
  case J_BOOL:text_str(t,x->u.i?"true":"false");return;
  case J_INT:snprintf(b,sizeof b,"%" PRId64,x->u.i);text_str(t,b);return;
  case J_DOUBLE:shortest(x->u.d,b);text_str(t,b);if(!strpbrk(b,".e"))text_str(t,".0");return;
  case J_STR:jquote(t,x->u.str.s,x->u.str.n);return;
 }
 text_char(t,x->type==J_ARRAY?'[':'{');
 for(uint32_t i=0;i<x->u.list.count;i++){
  if(i)text_char(t,',');
  if(indent){text_char(t,'\n');for(int k=0;k<indent*(level+1);k++)text_char(t,' ');}
  if(x->type==J_OBJECT){jquote(t,x->u.list.key[i],strlen(x->u.list.key[i]));text_str(t,indent?": ":":");}
  jprint(t,&x->u.list.item[i],indent,level+1);
 }
 if(indent&&x->u.list.count){text_char(t,'\n');for(int k=0;k<indent*level;k++)text_char(t,' ');}
 text_char(t,x->type==J_ARRAY?']':'}');
}

static const char*const json_types[]={"null","bool","int","double","string","array","object"};
static JNode*jroot(uint64_t h,int type,Object**o){
 Json*x=json_get(h);
 if(o)*o=&x->o;
 if(x->root.type!=type)failf("Json do tipo %s, esperado %s",json_types[x->root.type],json_types[type]);
 return &x->root;
}
static uint64_t json_part(const JNode*part){Json*x=json_new();jcopy(&x->o,&x->root,part);return (uintptr_t)x;}
// A NULL argument is the JSON null.
static JNode json_value(Object*o,uint64_t h){
 JNode copy={0};
 if(!h)return copy;
 Json*x=json_get(h);
 if(jdepth(&x->root)>=JSON_DEPTH)fail("limite de 256 niveis de Json excedido");
 jcopy(o,&copy,&x->root);
 return copy;
}
static const char*json_text(uint64_t s){const char*p=str(s);if(!utf8_valid(p,strlen(p)))fail("Json requer texto UTF-8 valido");return p;}
LIB(json_err){(void)a;return lib_error_text(&json_error);}
LIB(json_from_text){const char*s=STR(0);return (uintptr_t)json_parse(s,strlen(s),&json_error);}
LIB(json_valid){const char*s=STR(0);return json_parse(s,strlen(s),&json_error)!=NULL;}
LIB(json_str){Text t={0};jprint(&t,&json_get(A(0))->root,0,0);return text_done(&t);}
LIB(json_pretty){if(INT(1)<1||A(1)>16)fail("recuo de Json entre 1 e 16");Text t={0};jprint(&t,&json_get(A(0))->root,(int)A(1),0);return text_done(&t);}
LIB(json_object){(void)a;Json*x=json_new();x->root.type=J_OBJECT;return (uintptr_t)x;}
LIB(json_array){(void)a;Json*x=json_new();x->root.type=J_ARRAY;return (uintptr_t)x;}
LIB(json_null){(void)a;return (uintptr_t)json_new();}
LIB(json_from_str){Json*x=json_new();const char*s=json_text(A(0));jtext(&x->o,&x->root,s,strlen(s));return (uintptr_t)x;}
LIB(json_from_int){Json*x=json_new();x->root.type=J_INT;x->root.u.i=INT(0);return (uintptr_t)x;}
LIB(json_from_double){Json*x=json_new();x->root.type=J_DOUBLE;x->root.u.d=finite_arg(DBL(0),"AKJSON");return (uintptr_t)x;}
LIB(json_from_bool){Json*x=json_new();x->root.type=J_BOOL;x->root.u.i=A(0)!=0;return (uintptr_t)x;}
LIB(json_type){const char*s=json_types[json_get(A(0))->root.type];return str_copy(s,strlen(s));}
LIB(json_isnull){return !A(0)||json_get(A(0))->root.type==J_NULL;}
LIB(json_as_str){JNode*x=jroot(A(0),J_STR,NULL);return str_copy(x->u.str.s,x->u.str.n);}
LIB(json_as_int){return (uint64_t)jroot(A(0),J_INT,NULL)->u.i;}
LIB(json_as_double){Json*x=json_get(A(0));if(x->root.type==J_INT)return bits((double)x->root.u.i);return bits(jroot(A(0),J_DOUBLE,NULL)->u.d);}
LIB(json_as_bool){return (uint64_t)jroot(A(0),J_BOOL,NULL)->u.i;}
LIB(json_len){JNode*x=&json_get(A(0))->root;if(x->type<J_ARRAY)fail("Json sem itens: esperado array ou object");return x->u.list.count;}
LIB(json_has){Object*o;JNode*x=jroot(A(0),J_OBJECT,&o);return jfind(o,x,STR(1))>=0;}
LIB(json_member){Object*o;JNode*x=jroot(A(0),J_OBJECT,&o);int64_t i=jfind(o,x,STR(1));return i<0?0:json_part(&x->u.list.item[i]);}
static uint32_t jindex(const JNode*x,uint64_t i){if(i>=x->u.list.count)fail("indice Json fora dos limites");return (uint32_t)i;}
LIB(json_at){JNode*x=jroot(A(0),J_ARRAY,NULL);return json_part(&x->u.list.item[jindex(x,A(1))]);}
LIB(json_key){JNode*x=jroot(A(0),J_OBJECT,NULL);const char*s=x->u.list.key[jindex(x,A(1))];return str_copy(s,strlen(s));}
LIB(json_set){
 Object*o;JNode*x=jroot(A(0),J_OBJECT,&o);const char*key=json_text(A(1));
 JNode v=json_value(o,A(2));
 *jmember(o,x,key,strlen(key))=v;
 return 0;
}
LIB(json_delete){Object*o;JNode*x=jroot(A(0),J_OBJECT,&o);int64_t i=jfind(o,x,STR(1));if(i>=0)jremove(o,x,(uint32_t)i);return i>=0;}
LIB(json_push){Object*o;JNode*x=jroot(A(0),J_ARRAY,&o),v=json_value(o,A(1));*jslot(o,x)=v;x->u.list.count++;return 0;}
LIB(json_put){Object*o;JNode*x=jroot(A(0),J_ARRAY,&o);uint32_t i=jindex(x,A(1));JNode v=json_value(o,A(2));jfree(o,&x->u.list.item[i]);x->u.list.item[i]=v;return 0;}
LIB(json_remove){Object*o;JNode*x=jroot(A(0),J_ARRAY,&o);jremove(o,x,jindex(x,A(1)));return 0;}
// Path of RFC 6901: /name/0/other. ~1 is a slash and ~0 a tilde.
LIB(json_find){
 Json*j=json_get(A(0));JNode*x=&j->root;const char*p=STR(1);
 if(*p&&*p!='/')fail("caminho Json deve ser vazio ou comecar por /");
 Text t={0};
 while(*p){
  t.n=0;
  for(p++;*p&&*p!='/';p++){
   if(*p!='~'){text_char(&t,*p);continue;}
   p++;
   if(*p!='0'&&*p!='1')fail("caminho Json invalido depois de ~");
   text_char(&t,*p=='0'?'~':'/');
  }
  text_char(&t,0);
  int64_t i=-1;
  if(x->type==J_OBJECT)i=jfind(&j->o,x,t.p);
  else if(x->type==J_ARRAY&&t.n>1&&t.n<12&&strspn(t.p,"0123456789")==t.n-1&&(t.p[0]!='0'||t.n==2)){i=atoll(t.p);if(i>=x->u.list.count)i=-1;}
  if(i<0){free(t.p);return 0;}
  x=&x->u.list.item[i];
 }
 free(t.p);
 return json_part(x);
}
static int jequal(Object*o,JNode*x,JNode*y){
 if(x->type!=y->type)return (x->type==J_INT&&y->type==J_DOUBLE&&(double)x->u.i==y->u.d)||(x->type==J_DOUBLE&&y->type==J_INT&&x->u.d==(double)y->u.i);
 switch(x->type){
  case J_NULL:return 1;
  case J_BOOL:case J_INT:return x->u.i==y->u.i;
  case J_DOUBLE:return x->u.d==y->u.d;
  case J_STR:return x->u.str.n==y->u.str.n&&!memcmp(x->u.str.s,y->u.str.s,x->u.str.n);
 }
 if(x->u.list.count!=y->u.list.count)return 0;
 for(uint32_t i=0;i<x->u.list.count;i++){
  int64_t at=x->type==J_ARRAY?(int64_t)i:jfind(o,y,x->u.list.key[i]);
  if(at<0||!jequal(o,&x->u.list.item[i],&y->u.list.item[at]))return 0;
 }
 return 1;
}
LIB(json_equal){Json*x=json_get(A(0)),*y=json_get(A(1));return (uint64_t)jequal(&y->o,&x->root,&y->root);}
LIB(json_read){
 size_t n;char*s=read_all(STR(0),STR_LIMIT,&n);
 if(!s){lib_error(&json_error,"%s: %s",STR(0),strerror(errno));return 0;}
 Json*x=json_parse(s,n,&json_error);
 free(s);
 return (uintptr_t)x;
}
LIB(json_write){
 Text t={0};jprint(&t,&json_get(A(0))->root,2,0);text_char(&t,'\n');
 int ok=write_all(STR(1),t.p,t.n);
 if(!ok)lib_error(&json_error,"%s: %s",STR(1),strerror(errno));
 free(t.p);
 return (uint64_t)ok;
}
