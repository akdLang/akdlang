/* AKREGEX over PCRE2. Patterns and texts are UTF-8 and positions count
   characters. Limits on steps and memory stop a pattern that explodes. */
#define REGEX_STEPS 1000000u
#define REGEX_HEAP 32768u /* KiB */
static void*(*pcre2_compile_8)(const char*,size_t,uint32_t,int*,size_t*,void*);
static void(*pcre2_code_free_8)(void*);
static void*(*pcre2_match_data_create_from_pattern_8)(const void*,void*);
static void(*pcre2_match_data_free_8)(void*);
static int(*pcre2_match_8)(const void*,const char*,size_t,size_t,uint32_t,void*,void*);
static size_t*(*pcre2_get_ovector_pointer_8)(void*);
static uint32_t(*pcre2_get_ovector_count_8)(void*);
static void*(*pcre2_match_context_create_8)(void*);
static int(*pcre2_set_match_limit_8)(void*,uint32_t);
static int(*pcre2_set_depth_limit_8)(void*,uint32_t);
static int(*pcre2_set_heap_limit_8)(void*,uint32_t);
static int(*pcre2_get_error_message_8)(int,char*,size_t);
static int(*pcre2_substitute_8)(const void*,const char*,size_t,size_t,uint32_t,void*,void*,const char*,size_t,char*,size_t*);
static Component pcre={.names="libpcre2-8.so.0",.package="libpcre2-8-0"};
static void*regex_limits;
static LibError regex_error;
enum { RX_UTF=0x80000, RX_UCP=0x20000, RX_SAFE=0x100000, RX_ANCHORED=(int)0x80000000, RX_END=0x20000000, RX_NOTEMPTY=8, RX_GLOBAL=0x100, RX_UNSET_EMPTY=0x400, RX_LENGTH=0x1000, RX_NOMATCH=-1, RX_NOMEMORY=-48 };

static struct { char*pattern; void*code; } regex_cache[16];
static unsigned regex_next;
static void*regex_compile(uint64_t pattern){
 static const Import imports[]={NEED(pcre2_compile_8),NEED(pcre2_code_free_8),NEED(pcre2_match_data_create_from_pattern_8),NEED(pcre2_match_data_free_8),NEED(pcre2_match_8),NEED(pcre2_get_ovector_pointer_8),NEED(pcre2_get_ovector_count_8),NEED(pcre2_match_context_create_8),NEED(pcre2_set_match_limit_8),NEED(pcre2_set_depth_limit_8),NEED(pcre2_set_heap_limit_8),NEED(pcre2_get_error_message_8),NEED(pcre2_substitute_8)};
 if(!LOAD(pcre,imports))component_need("AKREGEX",&pcre);
 if(!regex_limits){
  regex_limits=pcre2_match_context_create_8(NULL);
  if(!regex_limits)fail("memoria insuficiente");
  pcre2_set_match_limit_8(regex_limits,REGEX_STEPS);pcre2_set_depth_limit_8(regex_limits,REGEX_STEPS);pcre2_set_heap_limit_8(regex_limits,REGEX_HEAP);
 }
 const char*s=str(pattern);
 for(int i=0;i<16;i++)if(regex_cache[i].pattern&&!strcmp(regex_cache[i].pattern,s))return regex_cache[i].code;
 int error;size_t at;
 void*code=strlen(s)>65536?(error=0,at=0,NULL):pcre2_compile_8(s,strlen(s),RX_UTF|RX_UCP|RX_SAFE,&error,&at,NULL);
 if(!code){
  char text[256]="expressao com mais de 65536 bytes";
  if(error)pcre2_get_error_message_8(error,text,sizeof text);
  lib_error(&regex_error,"posicao %zu: %s",at,error?text:tr(text));
  return NULL;
 }
 unsigned i=regex_next++%16;
 if(regex_cache[i].pattern){free(regex_cache[i].pattern);pcre2_code_free_8(regex_cache[i].code);}
 regex_cache[i].pattern=memory(strlen(s)+1);strcpy(regex_cache[i].pattern,s);
 return regex_cache[i].code=code;
}
static void*regex_need(uint64_t pattern){void*code=regex_compile(pattern);if(!code)failf("expressao regular invalida: %s",regex_error.text);return code;}
static void regex_failed(int rc){
 char text[256]="";
 if(rc==-47||rc==-53||rc==-63)fail("AKREGEX: limite de processamento excedido");
 pcre2_get_error_message_8(rc,text,sizeof text);
 failf("AKREGEX: %s",text);
}
// Number of groups found, 0 when there is no match. ov receives the positions.
static int regex_run(void*code,void*data,const char*s,size_t n,size_t from,uint32_t options){
 int rc=pcre2_match_8(code,s,n,from,options,data,regex_limits);
 if(rc==RX_NOMATCH)return 0;
 if(rc<0)regex_failed(rc);
 return rc;
}
static void*regex_data(void*code){void*data=pcre2_match_data_create_from_pattern_8(code,NULL);if(!data)fail("memoria insuficiente");return data;}
LIB(regex_err){(void)a;return lib_error_text(&regex_error);}
LIB(regex_valid){return regex_compile(A(0))!=NULL;}
static uint64_t regex_test(const uint64_t*a,uint32_t options){
 void*code=regex_need(A(0)),*data=regex_data(code);const char*s=STR(1);
 int found=regex_run(code,data,s,strlen(s),0,options);
 pcre2_match_data_free_8(data);
 return found>0;
}
LIB(regex_search){return regex_test(a,0);}
LIB(regex_match){return regex_test(a,(uint32_t)RX_ANCHORED|RX_END);}
LIB(regex_find){
 void*code=regex_need(A(0)),*data=regex_data(code);const char*s=STR(1);size_t n=strlen(s);
 utf8_check(s);
 int found=regex_run(code,data,s,n,position(s,n,INT(2)),0);
 uint64_t at=found?utf8_count(s,pcre2_get_ovector_pointer_8(data)[0]):UINT64_MAX;
 pcre2_match_data_free_8(data);
 return at;
}
static void regex_group(StrList*l,const char*s,const size_t*ov,uint32_t i){
 if(ov[2*i]==SIZE_MAX||ov[2*i+1]<ov[2*i])list_add(l,"",0);else list_add(l,s+ov[2*i],ov[2*i+1]-ov[2*i]);
}
LIB(regex_groups){
 void*code=regex_need(A(0)),*data=regex_data(code);const char*s=STR(1);
 StrList*l=NULL;
 if(regex_run(code,data,s,strlen(s),0,0)){
  l=list_new();
  for(uint32_t i=0,n=pcre2_get_ovector_count_8(data);i<n;i++)regex_group(l,s,pcre2_get_ovector_pointer_8(data),i);
 }
 pcre2_match_data_free_8(data);
 return (uintptr_t)l;
}
LIB(regex_all){
 void*code=regex_need(A(0)),*data=regex_data(code);const char*s=STR(1);size_t n=strlen(s),at=0;uint32_t options=0;
 StrList*l=list_new();
 while(at<=n){
  if(!regex_run(code,data,s,n,at,options)){
   if(!options||at==n)break;
   // After an empty match, advance one character.
   for(at++;at<n&&((unsigned char)s[at]&0xc0)==0x80;)at++;
   options=0;continue;
  }
  const size_t*ov=pcre2_get_ovector_pointer_8(data);
  regex_group(l,s,ov,0);
  options=ov[0]==ov[1]?(uint32_t)RX_NOTEMPTY|(uint32_t)RX_ANCHORED:0;
  at=ov[1]>at||options?ov[1]:at+1;
 }
 pcre2_match_data_free_8(data);
 return (uintptr_t)l;
}
LIB(regex_replace){
 void*code=regex_need(A(0));const char*s=STR(1),*by=STR(2);
 size_t n=strlen(s),size=n+strlen(by)+64;
 for(;;){
  char*out=memory(size);size_t used=size;
  int rc=pcre2_substitute_8(code,s,n,0,RX_GLOBAL|RX_UNSET_EMPTY|RX_LENGTH,NULL,regex_limits,by,strlen(by),out,&used);
  if(rc>=0){uint64_t r=str_copy(out,used);free(out);return r;}
  free(out);
  if(rc!=RX_NOMEMORY)regex_failed(rc);
  if(used<=size||used>STR_LIMIT)fail("limite de memoria Str excedido");
  size=used;
 }
}
