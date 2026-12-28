/* AKCONVERT: explicit conversions. Invalid text is an error; the functions
   that start with CAN answer first. */
static int digit_of(char c){return c>='0'&&c<='9'?c-'0':c>='a'&&c<='z'?c-'a'+10:c>='A'&&c<='Z'?c-'A'+10:99;}
// Optional sign, optional 0x, 0b or 0o of the same base, digits. 0 ok, 1 syntax, 2 range.
static int parse_int(const char*s,int64_t base,int64_t*out){
 if(base<2||base>36)fail("base numerica entre 2 e 36");
 int negative=*s=='-';
 if(*s=='-'||*s=='+')s++;
 if(*s=='0'){char c=(char)tolower((unsigned char)s[1]);if((c=='x'&&base==16)||(c=='b'&&base==2)||(c=='o'&&base==8))s+=2;}
 if(!*s)return 1;
 uint64_t v=0,limit=(uint64_t)INT64_MAX+(uint64_t)negative;int over=0;
 for(;*s;s++){
  int k=digit_of(*s);
  if(k>=base)return 1;
  if(!over&&v>(limit-(uint64_t)k)/(uint64_t)base)over=1;
  if(!over)v=v*(uint64_t)base+(uint64_t)k;
 }
 if(over)return 2;
 *out=(int64_t)(negative?0-v:v);
 return 0;
}
LIB(cv_can_int){int64_t v;return parse_int(STR(0),INT(1),&v)==0;}
LIB(cv_parse_int){
 int64_t v=0;int e=parse_int(STR(0),INT(1),&v);
 if(e)fail(e==1?"texto Int invalido para a base":"texto Int fora do intervalo");
 return (uint64_t)v;
}
// The syntax accepted by Double(Str), with a finite value.
LIB(cv_can_double){
 const char*p=STR(0),*s=p;size_t n=0;
 if(*p=='+'||*p=='-')p++;
 for(;*p>='0'&&*p<='9';p++)n++;
 if(*p=='.')for(p++;*p>='0'&&*p<='9';p++)n++;
 if(n&&(*p=='e'||*p=='E')){p++;if(*p=='+'||*p=='-')p++;for(n=0;*p>='0'&&*p<='9';p++)n++;}
 if(!n||*p)return 0;
 errno=0;strtod(s,NULL);
 return errno==0;
}
static uint64_t in_base(uint64_t v,unsigned base,int negative,int64_t width){
 char b[72];size_t at=sizeof b;
 if(width<0||width>64)fail("quantidade de digitos entre 0 e 64");
 do{b[--at]="0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"[v%base];v/=base;}while(v);
 while(sizeof b-at<(size_t)width)b[--at]='0';
 if(negative)b[--at]='-';
 return str_copy(b+at,sizeof b-at);
}
LIB(cv_to_base){
 int64_t v=INT(0),base=INT(1);
 if(base<2||base>36)fail("base numerica entre 2 e 36");
 return in_base(v<0?0-(uint64_t)v:(uint64_t)v,(unsigned)base,v<0,0);
}
LIB(cv_hex){return in_base(A(0),16,0,INT(1));}
LIB(cv_bin){return in_base(A(0),2,0,INT(1));}
LIB(cv_oct){return in_base(A(0),8,0,INT(1));}
static int parse_bool(const char*s){return !strcmp(s,"TRUE")||!strcmp(s,"true")||!strcmp(s,"1")?1:!strcmp(s,"FALSE")||!strcmp(s,"false")||!strcmp(s,"0")?0:-1;}
LIB(cv_can_bool){return parse_bool(STR(0))>=0;}
LIB(cv_parse_bool){int v=parse_bool(STR(0));if(v<0)fail("texto Bool invalido");return (uint64_t)v;}
LIB(cv_bool_str){return str_copy(A(0)?"TRUE":"FALSE",A(0)?4:5);}
LIB(cv_fits_int){double x=DBL(0);return x>=-0x1p63&&x<0x1p63&&x==trunc(x);}
LIB(cv_fits_byte){return A(0)<=255;}
LIB(cv_fits_char){return (uint64_t)char_scalar(A(0));}
LIB(cv_round){double x=round(DBL(0));if(!(x>=-0x1p63&&x<0x1p63))fail("conversao para Int fora do intervalo");return (uint64_t)(int64_t)x;}
LIB(cv_exact){int64_t v=INT(0);double x=(double)v;return x<0x1p63&&(int64_t)x==v;}
LIB(cv_clamp){int64_t v=INT(0),lo=INT(1),hi=INT(2);if(lo>hi)fail("limites invertidos");return (uint64_t)(v<lo?lo:v>hi?hi:v);}
// The fewest digits that read back the same value. Fixed notation from 1e-5 to 1e16.
static void shortest(double x,char b[40]){
 int k=1;
 for(;k<=17;k++){snprintf(b,40,"%.*g",k,x);if(!isfinite(x)||strtod(b,NULL)==x)break;}
 if(!isfinite(x)||x==0)return;
 char e[40];snprintf(e,sizeof e,"%.*e",k-1,x);
 int power=atoi(strchr(e,'e')+1);
 if(power>=-5&&power<16)snprintf(b,40,"%.*f",k-1>power?k-1-power:0,x);
}
LIB(cv_double_str){
 int64_t digits=INT(1);double x=DBL(0);char b[40];
 if(digits<0||digits>17)fail("digitos significativos entre 0 e 17");
 if(digits)snprintf(b,sizeof b,"%.*g",(int)digits,x);
 else shortest(x,b);
 return str_copy(b,strlen(b));
}
LIB(cv_same){return A(0);} // the 64 bits, seen as the other type
