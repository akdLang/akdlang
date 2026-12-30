/* AKCSV: RFC 4180 with any one-character separator. The header, if there is
   one, is apart from the rows. Every row has the same number of columns. */
typedef struct { Object o; size_t cols,rows,cap; char**head; char**cell; } Csv;
static LibError csv_error;
static void csv_release(Object*o){
 Csv*c=(Csv*)o;
 if(c->head)for(size_t i=0;i<c->cols;i++)free(c->head[i]);
 for(size_t i=0;i<c->rows*c->cols;i++)free(c->cell[i]);
 free(c->head);free(c->cell);
}
static Csv*csv_get(uint64_t h){return object_get(h,OBJ_CSV,"Csv");}
static Csv*csv_make(size_t cols){Csv*c=object_new(sizeof(Csv),OBJ_CSV,csv_release);c->cols=cols;return c;}
static void csv_row(Csv*c){ // empty cells are NULL
 if(c->rows==c->cap){
  size_t cap=c->cap?c->cap*2:8,n=c->cols*sizeof(char*);
  if(cap>OBJECT_LIMIT/n)fail("limite de memoria de objetos de biblioteca excedido");
  object_charge(&c->o,(cap-c->cap)*n);
  char**p=realloc(c->cell,cap*n);
  if(!p)fail("memoria insuficiente");
  c->cell=p;c->cap=cap;
 }
 memset(c->cell+c->rows*c->cols,0,c->cols*sizeof(char*));c->rows++;
}
static void csv_store(Csv*c,char**slot,const char*s,size_t n){
 char*p=n?object_text(&c->o,s,n):NULL;
 if(*slot){object_discharge(&c->o,strlen(*slot)+1);free(*slot);}
 *slot=p;
}
static char csv_sep(uint64_t s){const char*p=str(s);if(strlen(p)!=1||*p=='"'||*p=='\n'||*p=='\r')fail("separador CSV requer um caractere ASCII, exceto aspas e fim de linha");return *p;}
static Csv*csv_parse(const char*s,size_t n,char sep,int header,LibError*error){
 const char*p=s,*end=s+n,*why=NULL;size_t line=1,row=1,cols=0,at=0;
 Csv*c=NULL;StrList*first=list_new();Text t={0};int is_first=1;
 if(memchr(s,0,n)){lib_error(error,"o arquivo contem byte NUL");return NULL;}
 if(n>=3&&!memcmp(p,"\xef\xbb\xbf",3))p+=3;
 if(p==end){lib_error(error,"documento vazio");return NULL;}
 while(p<end&&!why){
  size_t start=line;
  if(!at)row=line;
  t.n=0;
  if(*p=='"'){
   for(p++;;p++){
    if(p>=end){why="aspas sem fechamento";line=start;break;}
    if(*p=='"'){if(p+1<end&&p[1]=='"')p++;else{p++;break;}}
    else if(*p=='\n')line++;
    text_char(&t,*p);
   }
   if(!why&&p<end&&*p!=sep&&*p!='\n'&&!(*p=='\r'&&p+1<end&&p[1]=='\n')){why="texto depois das aspas";break;}
  }else for(;p<end&&*p!=sep&&*p!='\n'&&!(*p=='\r'&&p+1<end&&p[1]=='\n');p++){if(*p=='"'){why="aspas no meio do campo";break;}text_char(&t,*p);}
  if(why)break;
  if(is_first)list_add(first,t.n?t.p:"",t.n);
  else{
   if(!at)csv_row(c);
   if(at<cols)csv_store(c,&c->cell[(c->rows-1)*cols+at],t.n?t.p:"",t.n);
  }
  at++;
  int last=p>=end||*p!=sep;
  if(!last){
   p++;
   if(p<end)continue;
   // A separator at the end of the text opens one more empty field.
   if(is_first)list_add(first,"",0);
   at++;
  }
  if(!is_first&&at!=cols){why="quantidade de colunas diferente";line=row;break;}
  if(p<end&&*p=='\r')p++;
  if(p<end&&*p=='\n'){p++;line++;}
  if(is_first){
   is_first=0;cols=first->count;c=csv_make(cols);
   char**slot;
   if(header){object_charge(&c->o,cols*sizeof(char*));c->head=calloc(cols,sizeof(char*));if(!c->head)fail("memoria insuficiente");slot=c->head;}
   else{csv_row(c);slot=c->cell;}
   for(size_t i=0;i<cols;i++)csv_store(c,&slot[i],first->item[i],strlen(first->item[i]));
  }
  at=0;
 }
 free(t.p);
 if(why){lib_error(error,"linha %zu: %s",line,tr(why));return NULL;}
 return c;
}
static const char*csv_cell(uint64_t h,uint64_t r,uint64_t k){
 Csv*c=csv_get(h);
 if(r>=c->rows||k>=c->cols)fail("celula CSV fora dos limites");
 const char*s=c->cell[r*c->cols+k];
 return s?s:"";
}
static void csv_field(Text*t,const char*s,char sep){
 const char quoted[]={'"','\n','\r',sep,0};
 if(!s)return;
 if(!strpbrk(s,quoted)){text_str(t,s);return;}
 text_char(t,'"');
 for(;*s;s++){if(*s=='"')text_char(t,'"');text_char(t,*s);}
 text_char(t,'"');
}
static void csv_line(Text*t,char**cell,size_t cols,char sep){
 // A single empty column would be an empty line.
 if(cols==1&&!cell[0])text_str(t,"\"\"");
 for(size_t i=0;i<cols;i++){if(i)text_char(t,sep);csv_field(t,cell[i],sep);}
 text_char(t,'\n');
}
static void csv_print(Text*t,Csv*c,char sep){
 if(c->head)csv_line(t,c->head,c->cols,sep);
 for(size_t i=0;i<c->rows;i++)csv_line(t,c->cell+i*c->cols,c->cols,sep);
}
LIB(csv_err){(void)a;return lib_error_text(&csv_error);}
LIB(csv_from_text){const char*s=STR(0);return (uintptr_t)csv_parse(s,strlen(s),csv_sep(A(1)),A(2)!=0,&csv_error);}
LIB(csv_read){
 char sep=csv_sep(A(1));size_t n;char*s=read_all(STR(0),STR_LIMIT,&n);
 if(!s){lib_error(&csv_error,"%s: %s",STR(0),strerror(errno));return 0;}
 Csv*c=csv_parse(s,n,sep,A(2)!=0,&csv_error);
 free(s);
 return (uintptr_t)c;
}
LIB(csv_str){Csv*c=csv_get(A(0));Text t={0};csv_print(&t,c,csv_sep(A(1)));return text_done(&t);}
LIB(csv_write){
 Csv*c=csv_get(A(0));Text t={0};csv_print(&t,c,csv_sep(A(2)));
 int ok=write_all(STR(1),t.p,t.n);
 if(!ok)lib_error(&csv_error,"%s: %s",STR(1),strerror(errno));
 free(t.p);
 return (uint64_t)ok;
}
LIB(csv_new){if(INT(0)<1||A(0)>16384)fail("quantidade de colunas CSV entre 1 e 16384");return (uintptr_t)csv_make(A(0));}
LIB(csv_rows){return csv_get(A(0))->rows;}
LIB(csv_cols){return csv_get(A(0))->cols;}
LIB(csv_add_row){csv_row(csv_get(A(0)));return 0;}
LIB(csv_get_cell){const char*s=csv_cell(A(0),A(1),A(2));return str_copy(s,strlen(s));}
LIB(csv_set_cell){csv_cell(A(0),A(1),A(2));Csv*c=csv_get(A(0));csv_store(c,&c->cell[A(1)*c->cols+A(2)],STR(3),strlen(STR(3)));return 0;}
LIB(csv_header){Csv*c=csv_get(A(0));if(A(1)>=c->cols)fail("coluna CSV fora dos limites");const char*s=c->head&&c->head[A(1)]?c->head[A(1)]:"";return str_copy(s,strlen(s));}
LIB(csv_set_header){
 Csv*c=csv_get(A(0));
 if(A(1)>=c->cols)fail("coluna CSV fora dos limites");
 if(!c->head){object_charge(&c->o,c->cols*sizeof(char*));c->head=calloc(c->cols,sizeof(char*));if(!c->head)fail("memoria insuficiente");}
 csv_store(c,&c->head[A(1)],STR(2),strlen(STR(2)));
 return 0;
}
LIB(csv_column){Csv*c=csv_get(A(0));if(c->head)for(size_t i=0;i<c->cols;i++)if(!strcmp(c->head[i]?c->head[i]:"",STR(1)))return i;return UINT64_MAX;}
static uint64_t csv_number(const uint64_t*a,uint64_t r,uint64_t k,int type){
 const uint64_t text=(uintptr_t)csv_cell(A(0),r,k);
 const uint64_t probe[1]={text};
 int64_t v;
 if(type?!cv_can_double(probe):parse_int(str(text),10,&v)!=0)failf("celula CSV nao numerica: linha %" PRIu64 ", coluna %" PRIu64,r,k);
 return str_num(text,(uint64_t)type,fail);
}
LIB(csv_int){return csv_number(a,A(1),A(2),0);}
LIB(csv_double){return csv_number(a,A(1),A(2),2);}
LIB(csv_vector){
 Csv*c=csv_get(A(0));
 if(!c->rows)fail("CSV sem linhas");
 Mat*m=vec_new(c->rows);
 for(size_t i=0;i<c->rows;i++)m->v[i]=csv_number(a,i,A(1),2);
 return mh(m);
}
