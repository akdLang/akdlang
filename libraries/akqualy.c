/* AKQUALY: test results owned by a GC object; no global suite or shell.
   A test callback returns Bool. A runtime error terminates the process, unless TRY
   catches it: outside the callback, the interrupted case is not recorded. */
#define QUALY_MAX_CASES 1024
#define QUALY_NAME_MAX 256
#define QUALY_REASON_MAX 1024
enum { QUALY_PASS, QUALY_FAIL, QUALY_SKIP };
typedef struct { char *name,*reason; int state; uint64_t ns; } QualyCase;
typedef struct { Object o; char*name; size_t count,cap,passed,failed,skipped; QualyCase*cases; } Qualy;
static LibError qualy_error;
static void qualy_release(Object*o){
 Qualy*q=(Qualy*)o;
 for(size_t i=0;i<q->count;i++){free(q->cases[i].name);free(q->cases[i].reason);}
 free(q->cases);free(q->name);
}
static Qualy*qualy_get(uint64_t h){return object_get(h,OBJ_QUALY,"Qualy");}
/* The same text must be representable in UTF-8 JSON and XML 1.0. */
static void qualy_text(const char*s,size_t limit,int nonempty){
 size_t n=strlen(s);
 if((nonempty&&!n)||n>limit)fail("AKQUALY: texto invalido ou muito longo");
 for(size_t i=0;i<n;){
  uint32_t cp;int w=char_decode((const unsigned char*)s+i,n-i,&cp);
  if(w<=0||(cp<32&&cp!=9&&cp!=10&&cp!=13)||cp==0xfffe||cp==0xffff)fail("AKQUALY: texto invalido ou muito longo");
  i+=(size_t)w;
 }
}
static void qualy_check_name(Qualy*q,const char*name){
 qualy_text(name,QUALY_NAME_MAX,1);
 if(q->count>=QUALY_MAX_CASES)fail("AKQUALY: limite de casos excedido");
 for(size_t i=0;i<q->count;i++)if(!strcmp(q->cases[i].name,name))fail("AKQUALY: nome de caso duplicado");
}
static void qualy_append(Qualy*q,const char*name,const char*reason,int state,uint64_t ns){
 if(q->count==q->cap){
  size_t cap=q->cap?q->cap*2:8;
  object_charge(&q->o,(cap-q->cap)*sizeof(QualyCase));
  QualyCase*p=realloc(q->cases,cap*sizeof(QualyCase));
  if(!p)fail("memoria insuficiente");
  q->cases=p;q->cap=cap;
 }
 q->cases[q->count++]=(QualyCase){object_text(&q->o,name,strlen(name)),object_text(&q->o,reason,strlen(reason)),state,ns};
 if(state==QUALY_PASS)q->passed++;
 else if(state==QUALY_FAIL)q->failed++;
 else q->skipped++;
}
LIB(qualy_suite){
 const char*name=STR(0);qualy_text(name,QUALY_NAME_MAX,1);
 Qualy*q=object_new(sizeof(Qualy),OBJ_QUALY,qualy_release);
 q->name=object_text(&q->o,name,strlen(name));
 return (uintptr_t)q;
}
LIB(qualy_check){
 Qualy*q=qualy_get(A(0));const char*name=STR(1);qualy_check_name(q,name);
 int ok=A(2)!=0;const char*reason=STR(3);qualy_text(reason,QUALY_REASON_MAX,0);
 qualy_append(q,name,ok?"":reason,ok?QUALY_PASS:QUALY_FAIL,0);return ok;
}
LIB(qualy_test){
 Qualy*q=qualy_get(A(0));const char*name=STR(1);qualy_check_name(q,name);
 uint64_t start=(uint64_t)clock_ns(CLOCK_MONOTONIC);
 int ok=lib_call(A(2),NULL,0)!=0;
 uint64_t ns=(uint64_t)clock_ns(CLOCK_MONOTONIC)-start;
 qualy_append(q,name,ok?"":"callback_false",ok?QUALY_PASS:QUALY_FAIL,ns);return ok;
}
LIB(qualy_test_with){
 Qualy*q=qualy_get(A(0));const char*name=STR(1);qualy_check_name(q,name);
 uint64_t start=(uint64_t)clock_ns(CLOCK_MONOTONIC);
 int before=lib_call(A(2),NULL,0)!=0;
 int test=before&&lib_call(A(3),NULL,0)!=0;
 int after=lib_call(A(4),NULL,0)!=0;
 uint64_t ns=(uint64_t)clock_ns(CLOCK_MONOTONIC)-start;
 int ok=before&&test&&after;
 const char*reason=ok?"":!before?(!after?"before_and_after_false":"before_false"):!test?(!after?"test_and_after_false":"callback_false"):"after_false";
 qualy_append(q,name,reason,ok?QUALY_PASS:QUALY_FAIL,ns);return ok;
}
LIB(qualy_skip){
 Qualy*q=qualy_get(A(0));const char*name=STR(1),*reason=STR(2);
 qualy_check_name(q,name);qualy_text(reason,QUALY_REASON_MAX,1);
 qualy_append(q,name,reason,QUALY_SKIP,0);return 0;
}
LIB(qualy_count){return qualy_get(A(0))->count;}
LIB(qualy_passed){return qualy_get(A(0))->passed;}
LIB(qualy_failed){return qualy_get(A(0))->failed;}
LIB(qualy_skipped){return qualy_get(A(0))->skipped;}
LIB(qualy_exit){Qualy*q=qualy_get(A(0));return q->failed||!q->passed?1:0;}
static uint64_t qualy_ns(const Qualy*q){
 uint64_t ns=0;
 for(size_t i=0;i<q->count;i++){
  if(q->cases[i].ns>INT64_MAX-ns)return INT64_MAX;
  ns+=q->cases[i].ns;
 }
 return ns;
}
LIB(qualy_duration){return qualy_ns(qualy_get(A(0)));}
LIB(qualy_equal_int){return A(0)==A(1);}
LIB(qualy_unequal_int){return A(0)!=A(1);}
LIB(qualy_equal_str){return !strcmp(STR(0),STR(1));}
LIB(qualy_unequal_str){return strcmp(STR(0),STR(1))!=0;}
LIB(qualy_true){return A(0)!=0;}
LIB(qualy_false){return A(0)==0;}
LIB(qualy_near){
 double actual=DBL(0),expected=DBL(1),tol=DBL(2);
 if(!isfinite(actual)||!isfinite(expected)||!isfinite(tol)||tol<0)return 0;
 return fabsl((long double)actual-(long double)expected)<=(long double)tol;
}
LIB(qualy_contains){return strstr(STR(0),STR(1))!=NULL;}

static void qualy_num(Text*t,uint64_t v){char b[32];snprintf(b,sizeof b,"%" PRIu64,v);text_str(t,b);}
static void qualy_json_key(Text*t,const char*key){jquote(t,key,strlen(key));text_char(t,':');}
static void qualy_json_string(Text*t,const char*key,const char*v){qualy_json_key(t,key);jquote(t,v,strlen(v));}
static void qualy_json_num(Text*t,const char*key,uint64_t v){qualy_json_key(t,key);qualy_num(t,v);}
static const char*const qualy_states[]={"passed","failed","skipped"};
static void qualy_json(Text*t,const Qualy*q){
 text_char(t,'{');qualy_json_string(t,"suite",q->name);
 text_char(t,',');qualy_json_num(t,"total",q->count);
 text_char(t,',');qualy_json_num(t,"passed",q->passed);
 text_char(t,',');qualy_json_num(t,"failed",q->failed);
 text_char(t,',');qualy_json_num(t,"skipped",q->skipped);
 text_char(t,',');qualy_json_num(t,"duration_ns",qualy_ns(q));
 text_char(t,',');qualy_json_key(t,"cases");text_char(t,'[');
 for(size_t i=0;i<q->count;i++){
  const QualyCase*c=&q->cases[i];
  if(i)text_char(t,',');
  text_char(t,'{');qualy_json_string(t,"name",c->name);
  text_char(t,',');qualy_json_string(t,"status",qualy_states[c->state]);
  text_char(t,',');qualy_json_string(t,"reason",c->reason);
  text_char(t,',');qualy_json_num(t,"duration_ns",c->ns);text_char(t,'}');
 }
 text_str(t,"]}\n");
}
static void qualy_xml_escape(Text*t,const char*s){
 for(;*s;s++){
  switch(*s){
   case '&':text_str(t,"&amp;");break;
   case '<':text_str(t,"&lt;");break;
   case '>':text_str(t,"&gt;");break;
   case '"':text_str(t,"&quot;");break;
   case '\'':text_str(t,"&apos;");break;
   case '\n':text_str(t,"&#10;");break;
   case '\r':text_str(t,"&#13;");break;
   case '\t':text_str(t,"&#9;");break;
   default:text_char(t,*s);
  }
 }
}
static void qualy_xml_attr(Text*t,const char*key,const char*v){
 text_char(t,' ');text_str(t,key);text_str(t,"=\"");qualy_xml_escape(t,v);text_char(t,'"');
}
static void qualy_xml_num(Text*t,const char*key,uint64_t v){
 char b[32];snprintf(b,sizeof b,"%" PRIu64,v);qualy_xml_attr(t,key,b);
}
static void qualy_xml_time(Text*t,uint64_t ns){
 char b[48];snprintf(b,sizeof b,"%" PRIu64 ".%09" PRIu64,ns/UINT64_C(1000000000),ns%UINT64_C(1000000000));qualy_xml_attr(t,"time",b);
}
static void qualy_xml(Text*t,const Qualy*q){
 text_str(t,"<?xml version=\"1.0\" encoding=\"UTF-8\"?>\n<testsuite");
 qualy_xml_attr(t,"name",q->name);qualy_xml_num(t,"tests",q->count);
 qualy_xml_num(t,"failures",q->failed);qualy_xml_num(t,"errors",0);qualy_xml_num(t,"skipped",q->skipped);
 qualy_xml_time(t,qualy_ns(q));text_str(t,">\n");
 for(size_t i=0;i<q->count;i++){
  const QualyCase*c=&q->cases[i];text_str(t,"<testcase");
  qualy_xml_attr(t,"classname",q->name);qualy_xml_attr(t,"name",c->name);qualy_xml_time(t,c->ns);text_char(t,'>');
  if(c->state!=QUALY_PASS){
   text_str(t,c->state==QUALY_FAIL?"<failure":"<skipped");qualy_xml_attr(t,"message",c->reason);text_str(t,"/>");
  }
  text_str(t,"</testcase>\n");
 }
 text_str(t,"</testsuite>\n");
}
static uint64_t qualy_report(const uint64_t*a,int xml){
 Qualy*q=qualy_get(A(0));Text t={0};
 if(xml)qualy_xml(&t,q);else qualy_json(&t,q);
 int ok=write_all(STR(1),t.p,t.n);
 if(!ok)lib_error(&qualy_error,"%s: %s",STR(1),strerror(errno));else qualy_error.text[0]=0;
 free(t.p);return ok;
}
LIB(qualy_report_json){return qualy_report(a,0);}
LIB(qualy_report_junit){return qualy_report(a,1);}
LIB(qualy_err){(void)a;return lib_error_text(&qualy_error);}
