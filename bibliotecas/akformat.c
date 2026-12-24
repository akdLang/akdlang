/* AKFORMAT: text of numbers. The separators are always given by the program;
   the locale of the system is never used. Halves are decided by the exact
   binary value, as in printf. */
static int decimals(uint64_t n){if(n>100)fail("casas decimais entre 0 e 100");return (int)n;}
static char*fixed(double x,uint64_t n){
 finite_arg(x,"AKFORMAT");
 int k=decimals(n),size=snprintf(NULL,0,"%.*f",k,x);
 char*p=memory((size_t)size+1);
 snprintf(p,(size_t)size+1,"%.*f",k,x);
 if(*p=='-'&&!p[strspn(p,"-0.")])memmove(p,p+1,(size_t)size); // no negative zero
 return p;
}
static uint64_t take_text(char*p){uint64_t r=str_copy(p,strlen(p));free(p);return r;}
LIB(fmt_fixed){return take_text(fixed(DBL(0),A(1)));}
LIB(fmt_sci){char b[128];snprintf(b,sizeof b,"%.*e",decimals(A(1)),finite_arg(DBL(0),"AKFORMAT"));return str_copy(b,strlen(b));}
// digits is an optional sign, an integer part and an optional .fraction.
static void group(Text*t,const char*digits,const char*point,const char*thousands){
 if(*digits=='-')text_char(t,*digits++);
 size_t whole=strcspn(digits,".");
 for(size_t i=0;i<whole;i++){if(i&&(whole-i)%3==0)text_str(t,thousands);text_char(t,digits[i]);}
 if(digits[whole]){text_str(t,point);text_str(t,digits+whole+1);}
}
LIB(fmt_int){char b[32];snprintf(b,sizeof b,"%" PRId64,INT(0));Text t={0};group(&t,b,"",STR(1));return text_done(&t);}
LIB(fmt_number){char*p=fixed(DBL(0),A(1));Text t={0};group(&t,p,STR(2),STR(3));free(p);return text_done(&t);}
LIB(fmt_percent){char*p=fixed(DBL(0)*100,A(1));Text t={0};text_str(&t,p);text_char(&t,'%');free(p);return text_done(&t);}
LIB(fmt_money){
 int64_t v=INT(0);uint64_t u=v<0?0-(uint64_t)v:(uint64_t)v;char b[40];
 snprintf(b,sizeof b,"%" PRIu64 ".%02u",u/100,(unsigned)(u%100));
 Text t={0};
 if(v<0)text_char(&t,'-');
 text_str(&t,STR(1));group(&t,b,STR(2),STR(3));
 return text_done(&t);
}
static uint64_t pad(const uint64_t*a,int left,int right){
 const char*s=STR(0),*fill=STR(2);size_t n=strlen(s),count=utf8_count(s,n);
 if(utf8_count(fill,strlen(fill))!=1)fail("preenchimento requer um caractere");
 if(INT(1)<0||A(1)>STR_LIMIT)fail("largura de campo invalida");
 size_t missing=A(1)>count?A(1)-count:0,before=left&&right?missing/2:left?missing:0;
 Text t={0};
 for(size_t i=0;i<before;i++)text_str(&t,fill);
 text_add(&t,s,n);
 for(size_t i=before;i<missing;i++)text_str(&t,fill);
 return text_done(&t);
}
LIB(fmt_left){return pad(a,1,0);}
LIB(fmt_right){return pad(a,0,1);}
LIB(fmt_center){return pad(a,1,1);}
LIB(fmt_zeros){
 char b[256];int64_t v=INT(0),n=INT(1);
 if(n<0||n>200)fail("quantidade de digitos entre 0 e 200");
 snprintf(b,sizeof b,"%s%0*" PRIu64,v<0?"-":"",(int)n,v<0?0-(uint64_t)v:(uint64_t)v);
 return str_copy(b,strlen(b));
}
