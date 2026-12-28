/* AKSTR: text as a sequence of Unicode scalars encoded in UTF-8. Positions
   count scalars from 0. Functions that need positions reject invalid UTF-8. */
typedef struct { Object o; size_t count,cap; char**item; } StrList;
static void list_release(Object*o){
 StrList*l=(StrList*)o;
 for(size_t i=0;i<l->count;i++)free(l->item[i]);
 free(l->item);
}
static StrList*list_new(void){return object_new(sizeof(StrList),OBJ_LIST,list_release);}
static StrList*list_get(uint64_t h){return object_get(h,OBJ_LIST,"StrList");}
static char*object_text(Object*o,const char*s,size_t n){
 object_charge(o,n+1);
 char*p=memory(n+1);memcpy(p,s,n);p[n]=0;
 return p;
}
static void list_add(StrList*l,const char*s,size_t n){
 if(l->count==l->cap){
  size_t cap=l->cap?l->cap*2:8;
  object_charge(&l->o,(cap-l->cap)*sizeof(char*));
  char**p=realloc(l->item,cap*sizeof(char*));
  if(!p)fail("memoria insuficiente");
  l->item=p;l->cap=cap;
 }
 l->item[l->count]=object_text(&l->o,s,n);
 l->count++;
}
static const char*list_item(uint64_t h,uint64_t i){
 StrList*l=list_get(h);
 if(i>=l->count)fail("indice StrList fora dos limites");
 return l->item[i];
}

static uint32_t utf8_at(const char*s,size_t left,int*width){
 uint32_t cp=0;
 *width=char_decode((const unsigned char*)s,left,&cp);
 if(*width<=0)fail("texto UTF-8 invalido");
 return cp;
}
static int utf8_valid(const char*s,size_t n){
 uint32_t cp;
 for(size_t i=0;i<n;){int w=char_decode((const unsigned char*)s+i,n-i,&cp);if(w<=0)return 0;i+=(size_t)w;}
 return 1;
}
static size_t utf8_count(const char*s,size_t n){size_t count=0;int w;for(size_t i=0;i<n;i+=(size_t)w,count++)utf8_at(s+i,n-i,&w);return count;}
// Bytes occupied by the first scalars, up to the end of the text. The number
// that was reached goes to done.
static size_t utf8_skip(const char*s,size_t n,uint64_t scalars,uint64_t*done){
 size_t i=0;uint64_t k=0;int w;
 for(;i<n&&k<scalars;k++){utf8_at(s+i,n-i,&w);i+=(size_t)w;}
 if(done)*done=k;
 return i;
}
static size_t position(const char*s,size_t n,int64_t at){
 uint64_t done;
 if(at<0)fail("posicao de texto fora dos limites");
 size_t i=utf8_skip(s,n,(uint64_t)at,&done);
 if(done!=(uint64_t)at)fail("posicao de texto fora dos limites");
 return i;
}
static void utf8_check(const char*s){if(!utf8_valid(s,strlen(s)))fail("texto UTF-8 invalido");}

LIB(str_scalars){const char*s=STR(0);return utf8_count(s,strlen(s));}
LIB(str_size){return strlen(STR(0));}
LIB(str_valid){const char*s=STR(0);return (uint64_t)utf8_valid(s,strlen(s));}
LIB(str_cat){return ak_string(A(0),A(1),0);}
LIB(str_sub){
 const char*s=STR(0);size_t n=strlen(s),from=position(s,n,INT(1));
 if(INT(2)<0)fail("quantidade de caracteres negativa");
 return str_copy(s+from,utf8_skip(s+from,n-from,A(2),NULL));
}
LIB(str_at){
 const char*s=STR(0);size_t n=strlen(s),from=position(s,n,INT(1));int w;
 if(from==n)fail("posicao de texto fora dos limites");
 return utf8_at(s+from,n-from,&w);
}
LIB(str_find){
 const char*s=STR(0),*what=STR(1);
 utf8_check(s);utf8_check(what);
 const char*found=strstr(s+position(s,strlen(s),INT(2)),what);
 return found?utf8_count(s,(size_t)(found-s)):UINT64_MAX;
}
LIB(str_rfind){
 const char*s=STR(0),*what=STR(1);size_t n=strlen(s),m=strlen(what);
 utf8_check(s);utf8_check(what);
 if(m<=n)for(size_t i=n-m+1;i--;)if(!memcmp(s+i,what,m)&&(((unsigned char)s[i]&0xc0)!=0x80))return utf8_count(s,i);
 return UINT64_MAX;
}
LIB(str_count){
 const char*s=STR(0),*what=STR(1);size_t m=strlen(what);uint64_t count=0;
 if(!m)fail("texto procurado vazio");
 while((s=strstr(s,what))){count++;s+=m;}
 return count;
}
LIB(str_replace){
 const char*s=STR(0),*old=STR(1),*new=STR(2),*next;size_t m=strlen(old);
 if(!m)fail("texto procurado vazio");
 Text t={0};
 for(;(next=strstr(s,old));s=next+m){text_add(&t,s,(size_t)(next-s));text_str(&t,new);}
 text_str(&t,s);
 return text_done(&t);
}
// One scalar to one scalar: ASCII, Latin-1, Latin Extended-A, Greek, Cyrillic
// and Latin Extended Additional. Any other scalar stays unchanged.
static uint32_t upper(uint32_t c){
 if(c<128)return c>='a'&&c<='z'?c-32:c;
 if(c==0xb5)return 0x39c;
 if(c==0xff)return 0x178;
 if(c>=0xe0&&c<=0xfe&&c!=0xf7)return c-32;
 if((c>=0x100&&c<=0x12f)||(c>=0x132&&c<=0x137)||(c>=0x14a&&c<=0x177)||(c>=0x1e00&&c<=0x1e95)||(c>=0x1ea0&&c<=0x1eff)||(c>=0x460&&c<=0x481)||(c>=0x48a&&c<=0x4bf))return c&~1U;
 if((c>=0x139&&c<=0x148)||(c>=0x179&&c<=0x17e))return c&1?c:c-1;
 if(c==0x17f)return 'S';
 if(c==0x3ac)return 0x386;
 if(c>=0x3ad&&c<=0x3af)return c-37;
 if(c==0x3c2)return 0x3a3;
 if(c>=0x3b1&&c<=0x3cb)return c-32;
 if(c==0x3cc)return 0x38c;
 if(c==0x3cd||c==0x3ce)return c-63;
 if(c>=0x430&&c<=0x44f)return c-32;
 if(c>=0x450&&c<=0x45f)return c-80;
 return c;
}
static uint32_t lower(uint32_t c){
 if(c<128)return c>='A'&&c<='Z'?c+32:c;
 if(c==0x178)return 0xff;
 if(c==0x130)return 'i';
 if(c==0x1e9e)return 0xdf;
 if(c>=0xc0&&c<=0xde&&c!=0xd7)return c+32;
 if((c>=0x100&&c<=0x12f)||(c>=0x132&&c<=0x137)||(c>=0x14a&&c<=0x177)||(c>=0x1e00&&c<=0x1e95)||(c>=0x1ea0&&c<=0x1eff)||(c>=0x460&&c<=0x481)||(c>=0x48a&&c<=0x4bf))return c|1U;
 if((c>=0x139&&c<=0x148)||(c>=0x179&&c<=0x17e))return c&1?c+1:c;
 if(c==0x386)return 0x3ac;
 if(c>=0x388&&c<=0x38a)return c+37;
 if(c>=0x391&&c<=0x3ab&&c!=0x3a2)return c+32;
 if(c==0x38c)return 0x3cc;
 if(c==0x38e||c==0x38f)return c+63;
 if(c>=0x410&&c<=0x42f)return c+32;
 if(c>=0x400&&c<=0x40f)return c+80;
 return c;
}
static uint64_t str_map(const char*s,uint32_t(*map)(uint32_t)){
 Text t={0};int w;
 for(size_t i=0,n=strlen(s);i<n;i+=(size_t)w)text_scalar(&t,map(utf8_at(s+i,n-i,&w)));
 return text_done(&t);
}
LIB(str_upper){return str_map(STR(0),upper);}
LIB(str_lower){return str_map(STR(0),lower);}
static int blank(uint32_t c){return (c>=9&&c<=13)||c==32||c==0x85||c==0xa0||c==0x1680||(c>=0x2000&&c<=0x200a)||c==0x2028||c==0x2029||c==0x202f||c==0x205f||c==0x3000;}
static uint64_t str_trim(const char*s,int left,int right){
 size_t n=strlen(s),from=0,to=0;int w,started=!left;
 for(size_t i=0;i<n;i+=(size_t)w){
  uint32_t c=utf8_at(s+i,n-i,&w);
  if(!blank(c)){if(!started){from=i;started=1;}to=i+(size_t)w;}
 }
 if(!started)return str_copy("",0);
 if(!right)to=n;
 return str_copy(s+from,to-from);
}
LIB(str_trim_both){return str_trim(STR(0),1,1);}
LIB(str_trim_left){return str_trim(STR(0),1,0);}
LIB(str_trim_right){return str_trim(STR(0),0,1);}
LIB(str_split){
 const char*s=STR(0),*sep=STR(1),*next;size_t m=strlen(sep);
 StrList*l=list_new();
 if(!m){ // one item per scalar
  int w;
  for(size_t i=0,n=strlen(s);i<n;i+=(size_t)w){utf8_at(s+i,n-i,&w);list_add(l,s+i,(size_t)w);}
  return (uintptr_t)l;
 }
 for(;(next=strstr(s,sep));s=next+m)list_add(l,s,(size_t)(next-s));
 list_add(l,s,strlen(s));
 return (uintptr_t)l;
}
LIB(str_join){
 StrList*l=list_get(A(0));const char*sep=STR(1);Text t={0};
 for(size_t i=0;i<l->count;i++){if(i)text_str(&t,sep);text_str(&t,l->item[i]);}
 return text_done(&t);
}
LIB(strlist_new){(void)a;return (uintptr_t)list_new();}
LIB(strlist_len){return list_get(A(0))->count;}
LIB(strlist_get){const char*s=list_item(A(0),A(1));return str_copy(s,strlen(s));}
LIB(strlist_set){
 list_item(A(0),A(1));
 StrList*l=list_get(A(0));const char*s=STR(2);
 char*p=object_text(&l->o,s,strlen(s));
 object_discharge(&l->o,strlen(l->item[A(1)])+1);
 free(l->item[A(1)]);l->item[A(1)]=p;
 return 0;
}
LIB(strlist_add){const char*s=STR(1);list_add(list_get(A(0)),s,strlen(s));return 0;}
static int64_t sign_of(int x){return (x>0)-(x<0);}
LIB(str_compare){return (uint64_t)sign_of(strcmp(STR(0),STR(1)));}
LIB(str_compare_nocase){
 const char*x=STR(0),*y=STR(1);size_t n=strlen(x),m=strlen(y),i=0,j=0;int w;
 utf8_check(x);utf8_check(y);
 while(i<n&&j<m){
  uint32_t p=lower(upper(utf8_at(x+i,n-i,&w)));i+=(size_t)w;
  uint32_t q=lower(upper(utf8_at(y+j,m-j,&w)));j+=(size_t)w;
  if(p!=q)return p<q?UINT64_MAX:1;
 }
 return (uint64_t)((int64_t)(i<n)-(int64_t)(j<m));
}
LIB(str_starts){const char*s=STR(0),*p=STR(1);return strncmp(s,p,strlen(p))==0;}
LIB(str_ends){const char*s=STR(0),*p=STR(1);size_t n=strlen(s),m=strlen(p);return m<=n&&!memcmp(s+n-m,p,m);}
LIB(str_repeat){
 const char*s=STR(0);size_t n=strlen(s);
 if(INT(1)<0)fail("quantidade de repeticoes negativa");
 if(n&&A(1)>=STR_LIMIT/n)fail("limite de memoria Str excedido");
 Text t={0};
 for(uint64_t i=0;n&&i<A(1);i++)text_add(&t,s,n);
 return text_done(&t);
}
LIB(str_reverse){
 const char*s=STR(0);size_t n=strlen(s);int w;
 char*p=str_alloc(n+1);
 for(size_t i=0;i<n;i+=(size_t)w){utf8_at(s+i,n-i,&w);memcpy(p+n-i-(size_t)w,s+i,(size_t)w);}
 return (uintptr_t)p;
}
