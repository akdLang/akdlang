/* AKUNIT: a unit is a product of symbols with integer powers, as in kg*m/s^2.
   Seven dimensions of the SI decide what is compatible. */
enum { UNIT_LINEAR, UNIT_PREFIX, UNIT_KELVIN };
typedef struct { const char*symbol; double factor; signed char dim[7]; int kind; } Unit; // m kg s A K mol cd
static const Unit units[]={
 {"m",1,{1},1},{"g",1e-3,{0,1},1},{"s",1,{0,0,1},1},{"A",1,{0,0,0,1},1},{"K",1,{0,0,0,0,1},1},{"mol",1,{0,0,0,0,0,1},1},{"cd",1,{0,0,0,0,0,0,1},1},
 {"rad",1,{0},1},{"deg",3.14159265358979323846/180,{0},0},{"arcmin",3.14159265358979323846/10800,{0},0},{"arcsec",3.14159265358979323846/648000,{0},1},{"rev",2*3.14159265358979323846,{0},0},
 {"min",60,{0,0,1},0},{"h",3600,{0,0,1},0},{"d",86400,{0,0,1},0},{"wk",604800,{0,0,1},0},{"yr",31557600,{0,0,1},1},
 {"Hz",1,{0,0,-1},1},{"rpm",2*3.14159265358979323846/60,{0,0,-1},0},{"N",1,{1,1,-2},1},{"dyn",1e-5,{1,1,-2},0},{"kgf",9.80665,{1,1,-2},0},{"lbf",4.4482216152605,{1,1,-2},0},
 {"Pa",1,{-1,1,-2},1},{"bar",1e5,{-1,1,-2},1},{"atm",101325,{-1,1,-2},0},{"mmHg",133.322387415,{-1,1,-2},0},{"torr",101325.0/760,{-1,1,-2},0},{"psi",6894.757293168361,{-1,1,-2},0},
 {"J",1,{2,1,-2},1},{"erg",1e-7,{2,1,-2},0},{"cal",4.184,{2,1,-2},1},{"BTU",1055.05585262,{2,1,-2},0},{"eV",1.602176634e-19,{2,1,-2},1},{"Wh",3600,{2,1,-2},1},
 {"W",1,{2,1,-3},1},{"hp",745.69987158227022,{2,1,-3},0},{"cv",735.49875,{2,1,-3},0},{"Lsun",3.828e26,{2,1,-3},0},
 {"C",1,{0,0,1,1},1},{"V",1,{2,1,-3,-1},1},{"ohm",1,{2,1,-3,-2},1},{"F",1,{-2,-1,4,2},1},{"H",1,{2,1,-2,-2},1},{"Wb",1,{2,1,-2,-1},1},{"T",1,{0,1,-2,-1},1},{"G",1e-4,{0,1,-2,-1},0},{"S",1,{-2,-1,3,2},1},
 {"angstrom",1e-10,{1},0},{"in",0.0254,{1},0},{"ft",0.3048,{1},0},{"yd",0.9144,{1},0},{"mi",1609.344,{1},0},{"nmi",1852,{1},0},{"au",149597870700.0,{1},0},{"ly",9460730472580800.0,{1},0},{"pc",3.0856775814913674e16,{1},1},{"Rearth",6378100,{1},0},{"Rjup",71492000,{1},0},{"Rsun",695700000,{1},0},
 {"t",1000,{0,1},0},{"lb",0.45359237,{0,1},0},{"oz",0.028349523125,{0,1},0},{"u",1.66053906892e-27,{0,1},0},{"Mearth",5.9721679e24,{0,1},0},{"Mjup",1.8981246e27,{0,1},0},{"Msun",1.9884099e30,{0,1},0},
 {"mph",0.44704,{1,0,-1},0},{"kn",1852.0/3600,{1,0,-1},0},{"L",1e-3,{3},1},{"gal",0.003785411784,{3},0},{"ha",1e4,{2},0},{"ac",4046.8564224,{2},0},
 {"degC",1,{0,0,0,0,1},2},{"degF",5.0/9,{0,0,0,0,1},2},{"degR",5.0/9,{0,0,0,0,1},0},
};
static LibError unit_error;
typedef struct { double factor,zero; int dim[7]; } Measure;
static double prefix_of(const char*s,size_t*n){
 static const struct{const char*p;double v;}list[]={{"da",1e1},{"Y",1e24},{"Z",1e21},{"E",1e18},{"P",1e15},{"T",1e12},{"G",1e9},{"M",1e6},{"k",1e3},{"h",1e2},{"d",1e-1},{"c",1e-2},{"m",1e-3},{"u",1e-6},{"\xc2\xb5",1e-6},{"\xce\xbc",1e-6},{"n",1e-9},{"p",1e-12},{"f",1e-15},{"a",1e-18},{"z",1e-21},{"y",1e-24}};
 for(size_t i=0;i<sizeof list/sizeof*list;i++){*n=strlen(list[i].p);if(!strncmp(s,list[i].p,*n))return list[i].v;}
 return 0;
}
// An exact symbol wins over a prefix: min is a minute and cd a candela.
static const Unit*unit_find(const char*s,double*prefix){
 size_t n=sizeof units/sizeof*units,k;
 *prefix=1;
 for(size_t i=0;i<n;i++)if(!strcmp(units[i].symbol,s))return &units[i];
 double v=prefix_of(s,&k);
 for(int pass=0;v&&pass<2;pass++){
  for(size_t i=0;i<n;i++)if(units[i].kind==UNIT_PREFIX&&!strcmp(units[i].symbol,s+k)){*prefix=v;return &units[i];}
  if(k!=2||s[0]!='d')break;
  v=1e-1;k=1; // "da" may also be deci and a symbol that starts with a
 }
 return NULL;
}
static int unit_parse(const char*text,Measure*m){
 *m=(Measure){.factor=1};
 const char*p=text;int sign=1,terms=0,shifted=0;
 for(;;){
  char name[24];size_t n=strcspn(p,"*/^ ");
  int one=n==1&&*p=='1';
  if(!n||n>=sizeof name){lib_error(&unit_error,"unidade invalida: %.80s",text);return 0;}
  memcpy(name,p,n);name[n]=0;p+=n;
  long power=1;
  if(*p=='^'){char*end;power=strtol(p+1,&end,10);if(end==p+1||p[1]==' '||power<-20||power>20||!power){lib_error(&unit_error,"expoente invalido: %.80s",text);return 0;}p=end;}
  double prefix=1;const Unit*u=one?NULL:unit_find(name,&prefix);
  if(!one&&!u){lib_error(&unit_error,"unidade desconhecida: %s",name);return 0;}
  if(u){
   power*=sign;terms++;
   m->factor*=pow(u->factor*prefix,(double)power);
   for(int i=0;i<7;i++)m->dim[i]+=u->dim[i]*(int)power;
   if(u->kind==UNIT_KELVIN){shifted=1;m->zero=!strcmp(name,"degC")?273.15:459.67*5/9;if(power!=1)terms=2;}
  }
  if(!*p)break;
  if((*p!='*'&&*p!='/')||!p[1]){lib_error(&unit_error,"unidade invalida: %.80s",text);return 0;}
  sign=*p++=='/'?-1:1;
  if(one&&sign==1)terms++;
 }
 if(shifted&&terms!=1){lib_error(&unit_error,"degC e degF nao entram em unidade composta; use K ou degR");return 0;}
 if(!isfinite(m->factor)||!m->factor){lib_error(&unit_error,"unidade fora do intervalo: %.80s",text);return 0;}
 return 1;
}
static Measure unit_need(uint64_t s){Measure m;if(!unit_parse(str(s),&m))failf("AKUNIT: %s",unit_error.text);return m;}
static int unit_same(const Measure*x,const Measure*y){return !memcmp(x->dim,y->dim,sizeof x->dim);}
static uint64_t unit_text(const Measure*m){
 static const char*const base[]={"m","kg","s","A","K","mol","cd"};Text t={0};char b[24];
 for(int i=0;i<7;i++)if(m->dim[i]){if(t.n)text_char(&t,'*');text_str(&t,base[i]);if(m->dim[i]!=1){snprintf(b,sizeof b,"^%d",m->dim[i]);text_str(&t,b);}}
 if(!t.n)text_char(&t,'1');
 return text_done(&t);
}
LIB(unit_err){(void)a;return lib_error_text(&unit_error);}
LIB(unit_valid){Measure m;return (uint64_t)unit_parse(STR(0),&m);}
LIB(unit_factor){return bits(unit_need(A(0)).factor);}
LIB(unit_dimension){Measure m=unit_need(A(0));return unit_text(&m);}
LIB(unit_compatible){Measure x=unit_need(A(0)),y=unit_need(A(1));return (uint64_t)unit_same(&x,&y);}
LIB(unit_convert){
 double v=finite_arg(DBL(0),"AKUNIT");Measure x=unit_need(A(1)),y=unit_need(A(2));
 if(!unit_same(&x,&y))failf("AKUNIT: %.80s e %.80s medem grandezas diferentes",STR(1),STR(2));
 if(!strcmp(STR(1),STR(2)))return bits(v);
 double kelvin=v*x.factor+x.zero;
 if((x.zero||y.zero)&&kelvin<-1e-9)fail("AKUNIT: temperatura abaixo do zero absoluto");
 return finite_bits(x.zero||y.zero?(kelvin-y.zero)/y.factor:(double)((long double)v*x.factor/y.factor),"AKUNIT");
}
