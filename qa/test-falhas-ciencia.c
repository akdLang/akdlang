/* Domains, limits and failures of the numerical libraries and of AKPIXEL in
   the static runtime. See qa/falhas.h. */
#include "falhas.h"
WRAP(void*,malloc,NULL,(size_t n),n)
WRAP(void*,calloc,NULL,(size_t n,size_t k),n,k)
CALLBACKS
#define PI M_PI
#define VAL(h,i) d(MAT(h)->v[i])
typedef double Row[5];
// One row for each way of leaving the domain. The other values are valid.
static void domain(uint64_t index,const char*text,size_t rows,const Row*row,int line){
 for(size_t i=0;i<rows;i++){
  pid_t child=begin_check();
  if(!child){uint64_t a[5];for(int k=0;k<5;k++)a[k]=bits(row[i][k]);ak_lib(lib_args(5,a),index);exit(0);}
  end_check(child,line,__FILE__,2,"",message(text));
 }
}
#define ROWS(...) (const Row[]){__VA_ARGS__}
#define BAD(name,text,...) domain(L_##name,text,sizeof ROWS(__VA_ARGS__)/sizeof(Row),ROWS(__VA_ARGS__),__LINE__)
#define R(...) {__VA_ARGS__}
static void domains(void){
#define P "AKPHYS: "
 BAD(TORRICELLI,P "o movel para antes deste deslocamento",R(1,-1,1));
 BAD(LAUNCHRANGE,P "velocidade, angulo ou gravidade invalidos",R(-1,.5,9.8),R(1,-.5,9.8),R(1,1.6,9.8),R(1,.5,0));
 BAD(LAUNCHHEIGHT,P "velocidade, angulo ou gravidade invalidos",R(-1,.5,9.8),R(1,-.5,9.8),R(1,1.6,9.8),R(1,.5,0));
 BAD(LAUNCHTIME,P "velocidade, angulo ou gravidade invalidos",R(-1,.5,9.8),R(1,-.5,9.8),R(1,1.6,9.8),R(1,.5,0));
 BAD(FORCE,P "massa negativa",R(-1,2));BAD(MOMENTUM,P "massa negativa",R(-1,2));BAD(KINETIC,P "massa negativa",R(-1,2));BAD(POTENTIAL,P "massa negativa",R(-1,2,3));BAD(MASSENERGY,P "massa negativa",R(-1));
 BAD(FRICTION,P "coeficiente ou forca normal negativos",R(-1,2),R(1,-2));
 BAD(INCLINE,P "angulo, atrito ou gravidade invalidos",R(-.1,.2,9.8),R(1.6,.2,9.8),R(.1,-.2,9.8),R(.1,.2,-1));
 BAD(SPRINGFORCE,P "constante elastica negativa",R(-1,2));BAD(SPRINGENERGY,P "constante elastica negativa",R(-1,2));
 BAD(DRAG,P "densidade, coeficiente ou area negativos",R(-1,2,3,4),R(1,2,-3,4),R(1,2,3,-4));
 BAD(TERMINALSPEED,P "valores positivos obrigatorios",R(0,1,1,1,1),R(1,0,1,1,1),R(1,1,1,1,0));
 BAD(ELASTIC,P "massas positivas obrigatorias",R(0,1,1,1),R(1,1,0,1));BAD(INELASTIC,P "massas positivas obrigatorias",R(0,1,1,1),R(1,1,0,1));
 BAD(POWER,P "tempo positivo obrigatorio",R(1,0));BAD(GRAVITY,P "massas ou distancia invalidas",R(-1,1,1),R(1,-1,1),R(1,1,0));BAD(GRAVENERGY,P "massas ou distancia invalidas",R(-1,1,1),R(1,-1,1),R(1,1,0));
 BAD(GRAVFIELD,P "massa ou distancia invalida",R(-1,1),R(1,0));BAD(CENTRIPETAL,P "raio positivo obrigatorio",R(1,0));BAD(ANGULARSPEED,P "periodo positivo obrigatorio",R(0));
 BAD(SPRINGPERIOD,P "massa e constante elastica positivas obrigatorias",R(0,1),R(1,0));BAD(PENDULUMPERIOD,P "comprimento e gravidade positivos obrigatorios",R(0,1),R(1,0));
 BAD(HYDROSTATIC,P "densidade ou profundidade negativa",R(1,-1,1,1),R(1,1,1,-1));BAD(BUOYANCY,P "densidade ou volume negativo",R(-1,1,1),R(1,-1,1));
 BAD(IDEALGAS,P "quantidade, temperatura ou volume invalidos",R(-1,1,1),R(1,-1,1),R(1,1,0));BAD(HEAT,P "massa ou calor especifico negativo",R(-1,1,1),R(1,-1,1));
 BAD(EXPANSION,P "comprimento negativo",R(-1,1,1));BAD(CARNOT,P "temperaturas absolutas invalidas",R(0,0),R(300,-1),R(300,301));
 BAD(CONDUCTION,P "condutividade, area ou espessura invalida",R(-1,1,1,1),R(1,-1,1,1),R(1,1,1,0));BAD(RADIATION,P "emissividade, area ou temperatura invalida",R(-.1,1,1),R(1.1,1,1),R(1,-1,1),R(1,1,-1));
 BAD(GASSPEED,P "temperatura ou massa molar invalida",R(-1,1),R(1,0));BAD(ADIABATIC,P "pressao, volumes ou expoente invalidos",R(-1,1,1,1.4),R(1,0,1,1.4),R(1,1,0,1.4),R(1,1,1,1));
 BAD(ISOTHERMALWORK,P "quantidade, temperatura ou volumes invalidos",R(-1,1,1,1),R(1,-1,1,1),R(1,1,0,1),R(1,1,1,0));BAD(ENTROPY,P "temperatura absoluta positiva obrigatoria",R(1,0));
 BAD(COULOMB,P "distancia positiva obrigatoria",R(1,1,0));BAD(ELECTRICFIELD,P "distancia positiva obrigatoria",R(1,0));BAD(ELECTRICPOTENTIAL,P "distancia positiva obrigatoria",R(1,0));BAD(WIREFIELD,P "distancia positiva obrigatoria",R(1,0));
 BAD(OHM,P "resistencia negativa",R(-1,1));BAD(JOULE,P "resistencia negativa",R(-1,1));BAD(CAPENERGY,P "capacitancia negativa",R(-1,1));
 BAD(PLATECAP,P "permissividade relativa, area ou distancia invalida",R(.9,1,1),R(1,-1,1),R(1,1,0));BAD(CAPCHARGE,P "resistencia, capacitancia ou tempo invalido",R(0,1,1,1),R(1,0,1,1),R(1,1,1,-1));
 BAD(SOLENOIDFIELD,P "densidade de espiras negativa",R(-1,1));BAD(FARADAY,P "espiras ou tempo invalido",R(-1,1,1),R(1,1,0));BAD(PHOTON,P "frequencia negativa",R(-1));
 BAD(WAVELENGTH,P "velocidade e frequencia positivas obrigatorias",R(0,1),R(1,0));BAD(LORENTZFACTOR,P "velocidade abaixo da luz obrigatoria",R(299792458),R(-299792458));
 BAD(FORCE,"AKPHYS requer valores finitos",R(NAN,1),R(1,INFINITY));BAD(KINETIC,"resultado AKPHYS nao finito",R(1,1e300));
 STOPS(P "resistencia negativa",CALL(RSERIES,VEC(1,-1)));STOPS("AKPHYS: constante desconhecida: x",CALL(PHYSCONST,T("x")));
 WORKS(CHECK(d(CALL(RPARALLEL,VEC(2,2)))==1&&d(CALL(RPARALLEL,VEC(2,0)))==0&&d(CALL(RSERIES,VEC(2,3)))==5);
  // The limits themselves belong to the domain.
  CHECK(d(CALL(LAUNCHRANGE,bits(0),bits(0),bits(1)))==0&&d(CALL(CARNOT,bits(300),bits(300)))==0&&d(CALL(CARNOT,bits(300),bits(0)))==1&&d(CALL(CAPCHARGE,bits(1),bits(1),bits(5),bits(0)))==0&&d(CALL(TORRICELLI,bits(1),bits(-.5),bits(1)))==0));
 done("dominios de AKPHYS");
#undef P
#define P "AKASTRO: "
#define POS P "valores positivos obrigatorios"
#define ECC P "semieixo positivo e excentricidade entre 0 e 1"
 BAD(PARALLAX,POS,R(0));BAD(ABSMAG,POS,R(1,0));BAD(REDSHIFTSPEED,P "desvio espectral acima de -1 obrigatorio",R(-1));
 BAD(ORBITPERIOD,POS,R(0,1),R(1,0));BAD(ORBITSPEED,POS,R(0,1),R(1,0));BAD(ESCAPESPEED,POS,R(0,1),R(1,0));BAD(ORBITAXIS,POS,R(0,1),R(1,0));BAD(ROCHE,POS,R(0,1,1),R(1,0,1),R(1,1,0));BAD(SCHWARZSCHILD,POS,R(0));BAD(HOHMANN,POS,R(0,1,1),R(1,0,1),R(1,1,0));
 BAD(VISVIVA,P "raio fora da orbita",R(0,1,1),R(1,1,0),R(1,0,1),R(3,1,1));BAD(PERIAPSIS,ECC,R(0,.5),R(1,-.1),R(1,1));BAD(APOAPSIS,ECC,R(0,.5),R(1,-.1),R(1,1));BAD(ORBITRADIUS,ECC,R(0,.5,0),R(1,-.1,0),R(1,1,0));
 BAD(SYNODIC,P "periodos positivos e diferentes obrigatorios",R(0,1),R(1,0),R(2,2));BAD(HILL,P "valores fora do dominio",R(0,.1,1,1),R(1,-.1,1,1),R(1,1,1,1),R(1,.1,0,1),R(1,.1,1,0));
 BAD(KEPLER,P "excentricidade entre 0 e 1 obrigatoria",R(1,-.1),R(1,1));BAD(TRUEANOMALY,P "excentricidade entre 0 e 1 obrigatoria",R(1,-.1),R(1,1));BAD(MEANANOMALY,P "periodo positivo obrigatorio",R(1,0));
 BAD(HMS2RAD,P "hora, minuto ou segundo invalido",R(-1,0,0),R(0,-1,0),R(0,60,0),R(0,0,-1),R(0,0,60));BAD(DMS2RAD,P "minuto ou segundo de arco invalido",R(1,-1,0),R(1,60,0),R(1,0,-1),R(1,0,60));
 BAD(EQ2ECL,P "latitude ou declinacao fora de -PI/2 a PI/2",R(0,1.6),R(0,-1.6));BAD(EQ2ECL,"AKASTRO requer valores finitos",R(NAN,0),R(0,NAN));
#define ORBIT P "orbita eliptica e GM positivo obrigatorios"
 STOPS(ORBIT,CALL(ORBITSTATE,VEC(0,.1,0,0,0,0),bits(1)));STOPS(ORBIT,CALL(ORBITSTATE,VEC(1,-.1,0,0,0,0),bits(1)));STOPS(ORBIT,CALL(ORBITSTATE,VEC(1,1,0,0,0,0),bits(1)));STOPS(ORBIT,CALL(ORBITSTATE,VEC(1,.1,0,0,0,0),bits(0)));
 STOPS(P "estado orbital degenerado",CALL(ORBITELEMENTS,VEC(1,0,0,0,1,0),bits(0)));STOPS(P "estado orbital degenerado",CALL(ORBITELEMENTS,VEC(0,0,0,0,1,0),bits(1)));STOPS(P "estado orbital degenerado",CALL(ORBITELEMENTS,VEC(1,0,0,1,0,0),bits(1)));
 STOPS(P "orbita eliptica obrigatoria",CALL(ORBITELEMENTS,VEC(1,0,0,0,2,0),bits(1)));
 STOPS(P "corpo desconhecido: plutao",CALL(BODYGM,T("plutao")));STOPS(P "o Sol nao tem orbita na tabela",CALL(BODYAXIS,T("sol")));
 WORKS(uint64_t r=CALL(ORBITELEMENTS,CALL(ORBITSTATE,VEC(2,.3,.5,1,2,3),bits(4)),bits(4));static const double want[]={2,.3,.5,1,2,3};for(int i=0;i<6;i++)NEAR(MAT(r)->v[i],want[i],1e-13);
  NEAR(CALL(KEPLER,bits(PI),bits(.999)),PI,1e-15);double e=.9,E=d(CALL(KEPLER,bits(.1),bits(e)));NEAR(bits(E-e*sin(E)),.1,1e-15);NEAR(CALL(KEPLER,bits(0),bits(.5)),0,1e-16));
 done("dominios de AKASTRO");
#undef P
#define P "AKGEOMATH: "
 BAD(CIRCLEAREA,P "raio negativo",R(-1));BAD(CIRCLELENGTH,P "raio negativo",R(-1));BAD(SPHEREAREA,P "raio negativo",R(-1));BAD(SPHEREVOLUME,P "raio negativo",R(-1));
 BAD(SECTORAREA,P "raio ou angulo invalido",R(-1,1),R(1,-1),R(1,6.3));BAD(ELLIPSEAREA,P "semieixo negativo",R(-1,1),R(1,-1));BAD(TRAPAREA,P "medida negativa",R(-1,1,1),R(1,-1,1),R(1,1,-1));
 BAD(HERON,P "lados nao formam um triangulo",R(-1,1,1),R(1,-1,1),R(1,1,-1),R(3,1,1),R(1,3,1),R(1,1,3));
 BAD(CYLINDERAREA,P "medida negativa",R(-1,1),R(1,-1));BAD(CYLINDERVOLUME,P "medida negativa",R(-1,1),R(1,-1));BAD(CONEAREA,P "medida negativa",R(-1,1),R(1,-1));BAD(CONEVOLUME,P "medida negativa",R(-1,1),R(1,-1));BAD(PYRAMIDVOLUME,P "medida negativa",R(-1,1),R(1,-1));
 BAD(BOXAREA,P "medida negativa",R(-1,1,1),R(1,-1,1),R(1,1,-1));BAD(BOXVOLUME,P "medida negativa",R(-1,1,1),R(1,-1,1),R(1,1,-1));BAD(TORUSVOLUME,P "raio do tubo entre 0 e o raio maior",R(1,2),R(1,-1));
 STOPS(P "Vector de 2 a 3 coordenadas obrigatorio",CALL(DISTANCE,VEC(1),VEC(1,2)));STOPS(P "Vector de 2 a 3 coordenadas obrigatorio",CALL(DISTANCE,VEC(1,2,3,4),VEC(1,2)));STOPS(P "Vector de 2 a 3 coordenadas obrigatorio",CALL(DISTANCE,MATRIX(2,2,1,2,3,4),VEC(1,2)));
 STOPS(P "Vector de 3 coordenadas obrigatorio",CALL(PLANE,VEC(1,2),VEC(1,2,3),VEC(1,2,3)));STOPS(P "Vector de 3 coordenadas obrigatorio",CALL(PLANE,VEC(1,2,3,4),VEC(1,2,3),VEC(1,2,3)));STOPS(P "pontos de dimensoes diferentes",CALL(DISTANCE,VEC(1,2,3),VEC(1,2)));
 STOPS(P "direcao nula ou fora do intervalo",CALL(ANGLEBETWEEN,VEC(0,0),VEC(1,2)));STOPS(P "direcao nula ou fora do intervalo",CALL(ANGLEBETWEEN,VEC(1.7e308,1.7e308),VEC(1,2)));
 STOPS(P "plano com normal nula",CALL(PLANEDIST,VEC(1,2,3),VEC(0,0,0,1)));STOPS(P "raio negativo",CALL(CIRCLEHITS,VEC(0,0),VEC(1,0),VEC(0,0),bits(-1)));STOPS(P "a reta nao encontra a circunferencia ou esfera",CALL(LINECIRCLE,VEC(0,2),VEC(1,2),VEC(0,0),bits(1)));
 STOPS(P "poligono requer Matrix de pelo menos 3 linhas e 2 colunas",CALL(POLYGONAREA,MATRIX(2,2,1,2,3,4)));STOPS(P "poligono requer Matrix de pelo menos 3 linhas e 2 colunas",CALL(POLYGONAREA,VEC(1,2,3)));STOPS(P "poligono sem area",CALL(POLYGONCENTER,MATRIX(3,2,0,0,1,1,2,2)));
 STOPS(P "Matrix 3x3 obrigatoria",CALL(AFFINE,MATRIX(2,3,1,0,0,0,1,0),VEC(1,2,3)));STOPS(P "Matrix 3x3 obrigatoria",CALL(AFFINE,MATRIX(3,2,1,0,0,0,1,0),VEC(1,2,3)));
 STOPS(P "dimensoes da transformacao e do ponto incompativeis",CALL(TRANSFORM,MATRIX(2,3,1,0,0,0,1,0),VEC(1,2)));STOPS(P "dimensoes da transformacao e do ponto incompativeis",CALL(TRANSFORM,CALL(ROT2,bits(1)),VEC(1,2,3)));
 STOPS(P "dimensoes da transformacao e do ponto incompativeis",uint64_t m=ak_matnew(4,4);CALL(TRANSFORM,m,VEC(1,2)));STOPS(P "ponto no infinito",uint64_t m=ak_matnew(4,4);CALL(TRANSFORM,m,VEC(1,2,3)));
 STOPS(P "quaternion nulo",CALL(QUATROTATE,VEC(0,0,0,0),VEC(1,2,3)));STOPS(P "reta paralela ao plano",CALL(LINEPLANE,VEC(0,0,1),VEC(1,0,1),VEC(0,0,1,0)));STOPS(P "retas paralelas",CALL(LINECROSS,VEC(0,0),VEC(1,0),VEC(0,1),VEC(1,1)));
 WORKS(CHECK(d(CALL(HERON,bits(3),bits(4),bits(5)))==6&&d(CALL(HERON,bits(5),bits(3),bits(4)))==6&&d(CALL(HERON,bits(1),bits(1),bits(2)))==0&&d(CALL(TORUSVOLUME,bits(1),bits(0)))==0);
  CHECK(d(CALL(SEGMENTDIST,VEC(3,4),VEC(0,0),VEC(0,0)))==5&&d(CALL(SEGMENTDIST,VEC(3,4),VEC(0,0),VEC(0,1)))==hypot(3,3)&&d(CALL(SEGMENTDIST,VEC(-3,-4),VEC(0,0),VEC(0,1)))==5&&d(CALL(SEGMENTDIST,VEC(2,1),VEC(0,0),VEC(0,2)))==2);
  CHECK(CALL(CIRCLEHITS,VEC(0,1),VEC(1,1),VEC(0,0),bits(1))==1&&CALL(CIRCLEHITS,VEC(0,0),VEC(1,0),VEC(0,0),bits(1))==2&&!CALL(CIRCLEHITS,VEC(0,2),VEC(1,2),VEC(0,0),bits(1))));
 static const struct{double p[8];int cross;}segments[]={{{0,0,2,2,0,2,2,0},1},{{0,0,2,0,1,0,1,1},1},{{0,0,2,0,1,1,1,0},1},{{1,0,1,1,0,0,2,0},1},{{1,1,1,0,0,0,2,0},1},{{0,0,1,0,2,0,3,0},0},{{0,0,1,0,0,1,1,1},0},{{0,0,1,0,3,0,3,1},0},{{0,0,1,0,3,1,3,0},0},{{3,0,3,1,0,0,1,0},0},{{3,1,3,0,0,0,1,0},0},{{0,0,1,0,-2,0,-1,0},0},{{0,0,0,1,0,2,0,3},0},{{0,2,0,3,0,0,0,1},0},{{0,0,3,0,1,0,2,0},1},{{0,0,0,2,0,1,0,3},1}};
 for(size_t i=0;i<sizeof segments/sizeof*segments;i++)WORKS(const double*p=segments[i].p;CHECK((int)CALL(SEGMENTCROSS,VEC(p[0],p[1]),VEC(p[2],p[3]),VEC(p[4],p[5]),VEC(p[6],p[7]))==segments[i].cross));
 done("dominios de AKGEOMATH");
#undef P
 // AKUNIT
 static const struct{const char*unit,*error;}units[]={{"","unidade invalida: "},{"m*","unidade invalida: m*"},{"m k","unidade invalida: m k"},{"m**s","unidade invalida: m**s"},{"abcdefghijklmnopqrstuvwxyz","unidade invalida: abcdefghijklmnopqrstuvwxyz"},{"m^","expoente invalido: m^"},{"m^ 2","expoente invalido: m^ 2"},{"m^21","expoente invalido: m^21"},{"m^-21","expoente invalido: m^-21"},{"m^0","expoente invalido: m^0"},
  {"daxyz","unidade desconhecida: daxyz"},{"kxyz","unidade desconhecida: kxyz"},{"xyz","unidade desconhecida: xyz"},{"dam*degC","degC e degF nao entram em unidade composta; use K ou degR"},{"degC^2","degC e degF nao entram em unidade composta; use K ou degR"},{"Ym^20","unidade fora do intervalo: Ym^20"},{"ym^20","unidade fora do intervalo: ym^20"}};
 for(size_t i=0;i<sizeof units/sizeof*units;i++)WORKS(CHECK(!CALL(UNITVALID,T(units[i].unit)));SAME(CALL(UNITERR),units[i].error));
 WORKS(NEAR(CALL(UNITFACTOR,T("darcsec")),PI/6480000,1e-20);NEAR(CALL(UNITFACTOR,T("dam")),10,0);NEAR(CALL(UNITFACTOR,T("\xc2\xb5m")),1e-6,0);CHECK(d(CALL(UNITFACTOR,T("1/s")))==1&&d(CALL(UNITFACTOR,T("m/1")))==1&&d(CALL(UNITFACTOR,T("1")))==1);
  SAME(CALL(UNITDIMENSION,T("1/s")),"s^-1");SAME(CALL(UNITDIMENSION,T("rad")),"1");SAME(CALL(UNITDIMENSION,T("N*m")),"m^2*kg*s^-2");
  CHECK(d(CALL(UNITCONVERT,bits(.1),T("km"),T("km")))==.1&&d(CALL(UNITCONVERT,bits(1.5),T("km"),T("m")))==1500);NEAR(CALL(UNITCONVERT,bits(32),T("degF"),T("degC")),0,1e-12);NEAR(CALL(UNITCONVERT,bits(100),T("degC"),T("K")),373.15,1e-12));
 STOPS("AKUNIT: temperatura abaixo do zero absoluto",CALL(UNITCONVERT,bits(-274),T("degC"),T("K")));STOPS("AKUNIT: m e s medem grandezas diferentes",CALL(UNITCONVERT,bits(1),T("m"),T("s")));STOPS("AKUNIT: unidade desconhecida: xyz",CALL(UNITFACTOR,T("xyz")));STOPS("AKUNIT requer valores finitos",CALL(UNITCONVERT,bits(NAN),T("m"),T("m")));
 done("AKUNIT");
}
// ---- AKOPT ------------------------------------------------------------------
static double center,power;
static uint64_t valley(uint64_t x,uint64_t y){(void)y;return bits(pow(fabs(d(x)-center),power));}
static uint64_t cliff(uint64_t x,uint64_t y){(void)y;double v=d(x);return bits(v<center?-v:v*v+3);}
static uint64_t waves(uint64_t x,uint64_t y){(void)y;return bits(sin(5*d(x))+0.1*d(x)*d(x));}
static uint64_t infinite(uint64_t x,uint64_t y){(void)x;(void)y;return bits(INFINITY);}
static uint64_t one_valley(uint64_t h,uint64_t y){return valley(MAT(h)->v[0],y);}
static uint64_t bowl(uint64_t h,uint64_t y){(void)y;double u=VAL(h,0)-1,v=VAL(h,1)+2;return bits(u*u+3*v*v);}
static uint64_t falling(uint64_t h,uint64_t y){(void)y;return bits(-VAL(h,0));}
static uint64_t tiny_slope(uint64_t h,uint64_t y){(void)y;return bits(VAL(h,0));}
static uint64_t tiny_slope_of(uint64_t h,uint64_t y){(void)h;(void)y;return VEC(1e-200);}
static uint64_t step_down(uint64_t h,uint64_t y){(void)y;double v=VAL(h,0);return bits(v<center?-v:10);}
static uint64_t step_down_of(uint64_t h,uint64_t y){(void)h;(void)y;return VEC(-1);}
static uint64_t wrong_rows(uint64_t h,uint64_t y){(void)h;(void)y;return VEC(1,2,3);}
static uint64_t wrong_cols(uint64_t h,uint64_t y){(void)y;return ak_matnew(MAT(h)->r,2);}
static uint64_t wrong_value(uint64_t h,uint64_t y){(void)y;uint64_t r=ak_matnew(MAT(h)->r,1);MAT(r)->v[0]=bits(NAN);return r;}
static uint64_t noisy(uint64_t h,uint64_t y){(void)y;double u=VAL(h,0);return bits(u*u+(fabs(u)<1e-3?floor(u*1e6)*1e-3:0));}
static uint64_t marked_value(uint64_t x,uint64_t y){(void)y;target_mark=1;return bits(d(x)*d(x));}
static uint64_t marked_value_of(uint64_t h,uint64_t y){return marked_value(MAT(h)->v[0],y);}
uint64_t(*second)(uint64_t,uint64_t); // the function of the gradient
static uint64_t value_or_gradient(uint64_t h,uint64_t y);
static uint64_t(*first)(uint64_t,uint64_t);
extern char call_gradient[];
__asm__(".pushsection .text\ncall_gradient:push %rbp;mov %rsp,%rbp;mov 16(%rbp),%rdi;xor %esi,%esi;and $-16,%rsp;call *second(%rip);xor %edx,%edx;leave;ret\n.popsection\n");
static uint64_t value_or_gradient(uint64_t h,uint64_t y){return first(h,y);}
#define WITH(f,g) (first=(f),second=(g),ONE(value_or_gradient)),T(call_gradient)
static void searches(void){
 WORKS(SAME(CALL(OPTSTATUS),"nenhuma busca executada");CHECK(!CALL(OPTITER)&&!CALL(OPTCONVERGED)));
 static const double tolerance[]={INFINITY,NAN,0,-1};for(int i=0;i<4;i++)STOPS("AKOPT: tolerancia positiva finita obrigatoria",CALL(MINIMIZE1,ONE(valley),bits(0),bits(1),bits(tolerance[i]),10));
 STOPS("AKOPT: limite de iteracoes entre 1 e 10000000",CALL(MINIMIZE1,ONE(valley),bits(0),bits(1),bits(.1),0));STOPS("AKOPT: limite de iteracoes entre 1 e 10000000",CALL(MINIMIZE1,ONE(valley),bits(0),bits(1),bits(.1),10000001));
 STOPS("AKOPT: intervalo crescente obrigatorio",CALL(MINIMIZE1,ONE(valley),bits(1),bits(1),bits(.1),10));
 STOPS("AKOPT: a funcao devolveu valor nao finito",CALL(MINIMIZE1,ONE(infinite),bits(0),bits(1),bits(.1),10));STOPS("AKOPT: a funcao devolveu valor nao finito",CALL(MINIMIZE,ONE(infinite),VEC(1),bits(.1),10));
 STOPS("AKOPT: Vector inicial de 1 a 100 componentes obrigatorio",CALL(MINIMIZE,ONE(bowl),ak_matnew(2,2),bits(.1),10));STOPS("AKOPT: Vector inicial de 1 a 100 componentes obrigatorio",CALL(MINIMIZE,ONE(bowl),ak_matnew(101,1),bits(.1),10));
 // Minimum at a known place, for soft and sharp valleys, also near the ends.
 for(int k=0;k<2;k++)for(int i=0;i<60;i++)WORKS(center=-1+i*.05;power=(double[]){1,1.5,2,3}[i%4];uint64_t x=k?CALL(GOLDEN,ONE(valley),bits(-1.02),bits(2.5),bits(1e-9),500):CALL(MINIMIZE1,ONE(valley),bits(-1.02),bits(2.5),bits(1e-9),500);CHECK(CALL(OPTCONVERGED)==1);NEAR(x,center,power>2?2e-3:1e-5));
 for(int i=0;i<40;i++)WORKS(center=.05+i*.02;NEAR(CALL(MINIMIZE1,ONE(cliff),bits(0),bits(1),bits(1e-9),500),center,1e-7));
 WORKS(double x=d(CALL(MINIMIZE1,ONE(waves),bits(-1),bits(1),bits(1e-10),500));CHECK(fabs(5*cos(5*x)+.2*x)<1e-5));
 WORKS(CALL(MINIMIZE1,ONE(valley),bits(-1),bits(2.5),bits(1e-12),2);CHECK(!CALL(OPTCONVERGED)&&CALL(OPTITER)==2);SAME(CALL(OPTSTATUS),"limite de iteracoes atingido"));
 for(int i=0;i<12;i++)WORKS(center=i-6;power=i%2?2:1.5;uint64_t r=CALL(MINIMIZE,ONE(one_valley),VEC(i%3?1:0),bits(1e-8),2000);CHECK(CALL(OPTCONVERGED)==1);NEAR(MAT(r)->v[0],center,1e-4)); // one dimension
 WORKS(uint64_t r=CALL(MINIMIZE,ONE(bowl),VEC(5,5),bits(1e-9),2000);NEAR(MAT(r)->v[0],1,1e-6);NEAR(MAT(r)->v[1],-2,1e-6));
 WORKS(power=.2;center=.5;uint64_t r=CALL(MINIMIZE,ONE(one_valley),VEC(3),bits(1e-6),2000);NEAR(MAT(r)->v[0],.5,1e-5)); // the values still differ when the simplex is small
 STOPS("AKOPT: gradiente com dimensao diferente do ponto",CALL(GRADMINWITH,WITH(bowl,wrong_rows),VEC(1,2),bits(1e-9),10));STOPS("AKOPT: gradiente com dimensao diferente do ponto",CALL(GRADMINWITH,WITH(bowl,wrong_cols),VEC(1,2),bits(1e-9),10));
 STOPS("AKOPT: gradiente nao finito",CALL(GRADMINWITH,WITH(bowl,wrong_value),VEC(1,2),bits(1e-9),10));
 WORKS(CALL(GRADMINWITH,WITH(tiny_slope,tiny_slope_of),VEC(1),bits(1e-300),10);SAME(CALL(OPTSTATUS),"direcao de descida nao encontrada");CHECK(!CALL(OPTCONVERGED)));
 WORKS(uint64_t r=CALL(GRADMIN,ONE(falling),VEC(0),bits(1e-9),3);SAME(CALL(OPTSTATUS),"limite de iteracoes atingido");CHECK(VAL(r,0)>1e17&&d(CALL(OPTVALUE))==-VAL(r,0))); // no minimum: the line search has a bound
 WORKS(center=.3;uint64_t r=CALL(GRADMINWITH,WITH(step_down,step_down_of),VEC(0),bits(1e-9),200);NEAR(MAT(r)->v[0],.3,1e-9);CHECK(VAL(r,0)<.3&&!CALL(OPTCONVERGED));SAME(CALL(OPTSTATUS),"sem reducao do valor na precisao disponivel"));
 // The result is never a point that the search did not accept.
 WORKS(for(int i=1;i<200;i++){center=1.2345e-6*i;uint64_t r=CALL(GRADMINWITH,WITH(step_down,step_down_of),VEC(0),bits(1e-9),200);CHECK(VAL(r,0)<center&&VAL(r,0)>.999*center&&d(CALL(OPTVALUE))==-VAL(r,0));});
 WORKS(uint64_t r=CALL(GRADMIN,ONE(noisy),VEC(1),bits(1e-14),50);CHECK(fabs(VAL(r,0))<.01&&CALL(OPTITER)<=50));
 WORKS(uint64_t r=CALL(GRADMIN,ONE(bowl),VEC(5,5),bits(1e-6),200);CHECK(CALL(OPTCONVERGED)==1);NEAR(MAT(r)->v[0],1,1e-6);NEAR(MAT(r)->v[1],-2,1e-6));
 // A mark returned by the function reaches the result only inside a numerical callback.
 WORKS(Tagged r=TAGGED(MINIMIZE1,ONE(marked_value),bits(-1),bits(2),bits(1e-6),100);CHECK(r.marked==1);NEAR(r.value,0,1e-3));
 WORKS(center=.5;power=2;Tagged r=TAGGED(MINIMIZE1,ONE(valley),bits(-1),bits(2),bits(1e-6),100);CHECK(!r.marked);NEAR(r.value,.5,1e-3));
 WORKS(Tagged r=TAGGED(GRADIENT,ONE(marked_value_of),VEC(3));CHECK(!r.marked&&ak_cell_load((uintptr_t)MAT(r.value)->v).marked==1));
 done("AKOPT");
}
// ---- AKODE ------------------------------------------------------------------
static uint64_t still(uint64_t t,uint64_t h){(void)t;return ak_matnew(MAT(h)->r,1);}
static uint64_t decay(uint64_t t,uint64_t h){(void)t;uint64_t r=ak_matnew(MAT(h)->r,1);for(size_t i=0;i<MAT(h)->r;i++)MAT(r)->v[i]=bits(-VAL(h,i));return r;}
static uint64_t marked_slope(uint64_t t,uint64_t h){target_mark=1;return decay(t,h);}
static uint64_t burst(uint64_t t,uint64_t h){(void)h;double v=d(t);return VEC(v>=.5?1e6:0);}
static uint64_t blow(uint64_t t,uint64_t h){(void)t;(void)h;return VEC(1.7e308);}
static uint64_t square_growth(uint64_t t,uint64_t h){(void)t;return VEC(VAL(h,0)*VAL(h,0));}
static uint64_t turned(uint64_t t,uint64_t h){(void)t;return ak_matnew(MAT(h)->r,2);}
static uint64_t longer(uint64_t t,uint64_t h){(void)t;return ak_matnew(MAT(h)->r+1,1);}
static uint64_t endless(uint64_t t,uint64_t y){(void)t;(void)y;return bits(NAN);}
static uint64_t constant(uint64_t t,uint64_t y){(void)t;(void)y;return bits(1);}
static void equations(void){
#define ODE(name,f,t0,y,t1,...) CALL(name,TWO(f),bits(t0),y,bits(t1),__VA_ARGS__)
 STOPS("AKODE: a funcao devolveu dimensao diferente do estado",ODE(ODERK4SYS,turned,0,VEC(1),1,10));STOPS("AKODE: a funcao devolveu dimensao diferente do estado",ODE(ODERK4SYS,longer,0,VEC(1),1,10));
 STOPS("AKODE: a funcao devolveu valor nao finito",ODE(ODEEULER,endless,0,bits(1),1,10));STOPS("AKODE: a solucao saiu do intervalo de Double",ODE(ODEEULERSYS,blow,0,VEC(1.7e308),1,1));
 STOPS("AKODE: intervalo fora de Double",ODE(ODEEULER,constant,-1.7e308,bits(1),1.7e308,10));STOPS("AKODE requer valores finitos",ODE(ODEEULER,constant,NAN,bits(1),1,10));
 STOPS("AKODE: estado inicial de 1 a 1000 componentes obrigatorio",ODE(ODERK4SYS,decay,0,ak_matnew(2,2),1,10));STOPS("AKODE: estado inicial de 1 a 1000 componentes obrigatorio",ODE(ODERK4SYS,decay,0,ak_matnew(1001,1),1,10));
 STOPS("AKODE: passo menor que a precisao de T",ODE(ODEEULER,constant,0x1p66,bits(0),0x1p66+16384,100));STOPS("AKODE: passo menor que a precisao de T",ODE(ODEEULER,constant,0x1p66-8192,bits(0),0x1p66+16384,4));
 STOPS("AKODE: quantidade de passos entre 1 e 10000000",ODE(ODEEULER,constant,0,bits(0),1,0));STOPS("AKODE: quantidade de passos entre 1 e 10000000",ODE(ODEEULER,constant,0,bits(0),1,10000001));
 STOPS("AKODE: trajetoria requer instantes diferentes",ODE(ODEPATH,decay,1,VEC(1),1,10));
 static const double tolerance[]={NAN,1e-15,1};for(int i=0;i<3;i++)STOPS("AKODE: tolerancia entre 1e-14 e 1 obrigatoria",ODE(ODEADAPT,decay,0,VEC(1),1,bits(tolerance[i]),100));
 STOPS("AKODE: a solucao saiu do intervalo de Double",ODE(ODEADAPT,blow,0,VEC(1.7e308),1000,bits(.5),100));
 STOPS("AKODE: limite de passos atingido antes do fim do intervalo",ODE(ODEADAPT,decay,0,VEC(1),100,bits(1e-12),5));
 STOPS("AKODE: passo menor que a precisao de T; o problema pode ser rigido ou singular",ODE(ODEADAPT,square_growth,1,VEC(1),3,bits(1e-10),100000));
 WORKS(uint64_t r=ODE(ODEADAPT,still,0,VEC(4),10,bits(1e-9),100);CHECK(VAL(r,0)==4&&CALL(ODEREFUSED)==0&&CALL(ODESTEPS)<20)); // no error: the step grows
 WORKS(uint64_t r=ODE(ODEADAPT,burst,0,VEC(0),1,bits(1e-6),10000);CHECK(CALL(ODEREFUSED)>0);NEAR(MAT(r)->v[0],5e5,1));
 WORKS(uint64_t r=ODE(ODEADAPT,decay,0,VEC(1),1,bits(1e-10),1000);NEAR(MAT(r)->v[0],exp(-1),1e-9);CHECK(d(ODE(ODEEULER,constant,2,bits(5),2,10))==5&&CALL(ODEREFUSED)==0));
 // Marks of the callback reach every element of the Matrix, but not a normal call.
 WORKS(Tagged r=TAGGED(ODEPATH,TWO(marked_slope),bits(0),VEC(1),bits(1),4);CHECK(!r.marked);for(size_t i=0;i<MAT(r.value)->r*MAT(r.value)->c;i++)CHECK(ak_cell_load((uintptr_t)(MAT(r.value)->v+i)).marked==1);
  uint64_t p=ODE(ODEPATH,marked_slope,0,VEC(1),1,4);CHECK(!ak_cell_load((uintptr_t)MAT(p)->v).marked);NEAR(MAT(p)->v[9],exp(-1),1e-3));
 done("AKODE");
 STOPS("memoria insuficiente",uint64_t x=VEC(1,2,3);fault(calloc,1,ENOMEM);CALL(FFT,x));STOPS("memoria insuficiente",uint64_t x=VEC(1,2,3);fault(calloc,2,ENOMEM);CALL(FFT,x));
 STOPS("AKFFT: Vector obrigatorio",CALL(FFT,MATRIX(2,2,1,2,3,4)));STOPS("AKFFT: espectro requer Matrix de duas colunas",CALL(IFFT,VEC(1,2)));STOPS("AKFFT: limite de 4096 amostras excedido",CALL(FFT,ak_matnew(4097,1)));
 static const struct{uint64_t n;double rate;}frequency[]={{0,1},{4097,1},{4,0}};for(int i=0;i<3;i++)STOPS("AKFFT: quantidade ou taxa de amostragem invalida",CALL(FFTFREQ,frequency[i].n,bits(frequency[i].rate)));
 STOPS("AKFFT: espectro requer Matrix de duas colunas",CALL(FFTBIN,VEC(1,2),0));STOPS("AKFFT: frequencia fora do espectro",CALL(FFTBIN,MATRIX(2,2,1,2,3,4),2));STOPS("AKFFT: o espectro nao e de um sinal real; use Fcc_IFFT",CALL(IFFTREAL,MATRIX(2,2,1,2,3,4)));
 WORKS(uint64_t x=VEC(1,2,3),r=CALL(IFFTREAL,CALL(FFT,x));for(int i=0;i<3;i++)NEAR(MAT(r)->v[i],i+1,1e-14);NEAR(MAT(CALL(FFT,x))->v[0],6,1e-14));
#define S "AKSIGNAL: "
 STOPS(S "Vector obrigatorio",CALL(PEAK,MATRIX(2,2,1,2,3,4)));STOPS(S "quantidade de amostras entre 1 e 8192",CALL(WINDOW,T("hann"),0));STOPS(S "quantidade de amostras entre 1 e 8192",CALL(WINDOW,T("hann"),8193));STOPS(S "janela rect, hann, hamming ou blackman",CALL(WINDOW,T("kaiser"),4));
 static const int counts[]={1,8193,4};for(int i=0;i<3;i++)STOPS(S "quantidade impar de coeficientes entre 3 e 8191",CALL(FIRLOW,(uint64_t)counts[i],bits(1),bits(10)));
 static const double cuts[]={0,5};for(int i=0;i<2;i++){STOPS(S "corte entre 0 e a metade da taxa de amostragem",CALL(FIRLOW,5,bits(cuts[i]),bits(10)));STOPS(S "corte entre 0 e a metade da taxa de amostragem",CALL(BIQUADLOW,bits(cuts[i]),bits(10),bits(1)));}
 STOPS(S "fator Q positivo obrigatorio",CALL(BIQUADLOW,bits(1),bits(10),bits(0)));STOPS(S "Matrix 2x3 de coeficientes obrigatoria",CALL(FILTERBIQUAD,ak_matnew(3,3),VEC(1)));STOPS(S "Matrix 2x3 de coeficientes obrigatoria",CALL(FILTERBIQUAD,ak_matnew(2,2),VEC(1)));
 STOPS("memoria insuficiente",uint64_t b=VEC(1),x=VEC(1,2);fault(calloc,1,ENOMEM);CALL(FILTERFIR,b,x));STOPS(S "primeiro coeficiente A nulo",CALL(FILTERIIR,VEC(1),VEC(0,1),VEC(1)));
 static const int windows[]={0,2,8193};for(int i=0;i<3;i++)STOPS(S "janela impar entre 1 e 8191 obrigatoria",CALL(MEDIANFILTER,VEC(1,2,3),(uint64_t)windows[i]));
 STOPS(S "fator entre 1 e o tamanho do sinal",CALL(DECIMATE,VEC(1,2),0));STOPS(S "fator entre 1 e o tamanho do sinal",CALL(DECIMATE,VEC(1,2),3));STOPS(S "sinal nulo nao pode ser normalizado",CALL(NORMALIZE,VEC(0,0)));STOPS(S "convolucao acima de 8192 amostras",CALL(CONVOLVE,ak_matnew(8192,1),ak_matnew(2,1)));
 STOPS(S "faixa crescente obrigatoria",CALL(FIRBAND,5,bits(3),bits(2),bits(10)));STOPS(S "taxa de amostragem positiva obrigatoria",CALL(SINEWAVE,4,bits(1),bits(0),bits(1)));
 WORKS(NEAR(MAT(CALL(WINDOW,T("hann"),1))->v[0],1,0);NEAR(MAT(CALL(WINDOW,T("hamming"),1))->v[0],1,1e-15);CHECK(VAL(CALL(RESAMPLE,VEC(7,9),1),0)==7);uint64_t r=CALL(RESAMPLE,VEC(0,2),3);CHECK(VAL(r,0)==0&&VAL(r,1)==1&&VAL(r,2)==2);r=CALL(DECIMATE,VEC(1,2,3),2);CHECK(MAT(r)->r==2&&VAL(r,1)==3));
 done("AKFFT e AKSIGNAL");
}
// ---- AKPIXEL ----------------------------------------------------------------
static uint64_t picture(size_t w,size_t h,const uint32_t*p){uint64_t g=CALL(IMGNEW,w,h,0);for(size_t i=0;i<w*h;i++)CALL(IMGSET,g,i%w,i/w,p[i]);return g;}
#define PICTURE(w,h,...) picture(w,h,(const uint32_t[]){__VA_ARGS__})
#define PIXELS(g,w,h,...) do{uint64_t g_=(g);static const uint32_t want[]={__VA_ARGS__};CHECK(CALL(IMGWIDTH,g_)==(w)&&CALL(IMGHEIGHT,g_)==(h));for(int i_=0;i_<(w)*(h);i_++){uint64_t got=CALL(IMGPIXEL,g_,(uint64_t)(i_%(w)),(uint64_t)(i_/(w)));if(got!=want[i_]){fprintf(stderr,"linha %d pixel %d: %08x\n",__LINE__,i_,(unsigned)got);exit(1);}}}while(0)
static void images(void){
#undef P
#define P "AKPIXEL: "
 static const int64_t sizes[][2]={{0,1},{1,0},{32769,1},{1,32769},{32768,2049}};
 for(int i=0;i<5;i++)STOPS(P "dimensoes entre 1 e 32768, com ate 67108864 pixels",CALL(IMGNEW,(uint64_t)sizes[i][0],(uint64_t)sizes[i][1],0));
 STOPS("memoria insuficiente",fault(calloc,2,ENOMEM);CALL(IMGNEW,2,2,0));STOPS("limite de memoria de objetos de biblioteca excedido",for(int i=0;i<5;i++)CALL(IMGNEW,4096,4096,0));
 STOPS(P "cor fora de 0xRRGGBBAA",CALL(IMGNEW,1,1,UINT64_C(0x100000000)));STOPS(P "cor fora de 0xRRGGBBAA",CALL(COLORCHANNEL,UINT64_C(0x100000000),0));STOPS(P "canal entre 0 e 3",CALL(COLORCHANNEL,1,4));STOPS(P "canal entre 0 e 3",CALL(IMGMATRIX,CALL(IMGNEW,1,1,0),4));STOPS(P "canal fora de 0 a 255",CALL(RGB,256,0,0));
 static const int64_t places[][2]={{-1,0},{0,-1},{2,0},{0,2}};
 for(int i=0;i<4;i++)STOPS(P "pixel fora da imagem",CALL(IMGPIXEL,CALL(IMGNEW,2,2,0),(uint64_t)places[i][0],(uint64_t)places[i][1]));
 static const int64_t crops[][4]={{-1,0,1,1},{0,-1,1,1},{0,0,0,1},{0,0,1,0},{0,0,3,1},{0,0,1,3},{1,0,2,1},{0,1,1,2}};
 for(int i=0;i<8;i++)STOPS(P "recorte fora da imagem",const int64_t*c=crops[i];CALL(IMGCROP,CALL(IMGNEW,2,2,0),(uint64_t)c[0],(uint64_t)c[1],(uint64_t)c[2],(uint64_t)c[3]));
 STOPS(P "contraste negativo",CALL(IMGCONTRAST,CALL(IMGNEW,1,1,0),bits(-1)));
 for(int i=0;i<4;i++)STOPS(P "nucleo com dimensoes impares ate 63 obrigatorio",CALL(IMGFILTER,CALL(IMGNEW,1,1,0),ak_matnew((const uint64_t[]){2,1,65,1}[i],(const uint64_t[]){1,2,1,65}[i])));
 for(int i=0;i<2;i++)STOPS(P "desvio do desfoque entre 0 e 10",CALL(IMGBLUR,CALL(IMGNEW,1,1,0),bits(i?10.5:0)));
 // Four different pixels show where each one goes.
#define FOUR PICTURE(2,2,0x102030ff,0x405060ff,0x708090ff,0xa0b0c0ff)
 WORKS(CHECK(CALL(RGB,1,2,3)==0x010203ff&&CALL(RGBA,1,2,3,4)==0x01020304&&CALL(COLORCHANNEL,0x01020304,0)==1&&CALL(COLORCHANNEL,0x01020304,3)==4);
  PIXELS(CALL(IMGCOPY,FOUR),2,2,0x102030ff,0x405060ff,0x708090ff,0xa0b0c0ff);
  PIXELS(CALL(IMGINVERT,FOUR),2,2,0xefdfcfff,0xbfaf9fff,0x8f7f6fff,0x5f4f3fff);
  PIXELS(CALL(IMGGRAY,FOUR),2,2,0x1d1d1dff,0x4d4d4dff,0x7d7d7dff,0xadadadff);
  PIXELS(CALL(IMGTHRESHOLD,FOUR,0x7d),2,2,0x000000ff,0x000000ff,0xffffffff,0xffffffff);
  PIXELS(CALL(IMGBRIGHT,FOUR,bits(100)),2,2,0x748494ff,0xa4b4c4ff,0xd4e4f4ff,0xffffffff);PIXELS(CALL(IMGBRIGHT,FOUR,bits(-100)),2,2,0x000000ff,0x000000ff,0x0c1c2cff,0x3c4c5cff);
  PIXELS(CALL(IMGCONTRAST,FOUR,bits(0)),2,2,0x808080ff,0x808080ff,0x808080ff,0x808080ff);
  PIXELS(CALL(IMGCROP,FOUR,1,0,1,2),1,2,0x405060ff,0xa0b0c0ff);
  PIXELS(CALL(IMGFLIPH,FOUR),2,2,0x405060ff,0x102030ff,0xa0b0c0ff,0x708090ff);PIXELS(CALL(IMGFLIPV,FOUR),2,2,0x708090ff,0xa0b0c0ff,0x102030ff,0x405060ff));
 WORKS(uint64_t g=PICTURE(3,1,0x01,0x02,0x03);PIXELS(CALL(IMGROTATE,g,0),3,1,1,2,3);PIXELS(CALL(IMGROTATE,g,1),1,3,1,2,3);PIXELS(CALL(IMGROTATE,g,2),3,1,3,2,1);PIXELS(CALL(IMGROTATE,g,3),1,3,3,2,1);PIXELS(CALL(IMGROTATE,g,(uint64_t)-1),1,3,3,2,1);
  g=PICTURE(1,2,0x01,0x02);PIXELS(CALL(IMGROTATE,g,1),2,1,2,1);PIXELS(CALL(IMGROTATE,g,2),1,2,2,1);PIXELS(CALL(IMGROTATE,g,3),2,1,1,2));
 WORKS(PIXELS(CALL(IMGNEAREST,FOUR,1,1),1,1,0xa0b0c0ff);PIXELS(CALL(IMGNEAREST,FOUR,4,2),4,2,0x102030ff,0x102030ff,0x405060ff,0x405060ff,0x708090ff,0x708090ff,0xa0b0c0ff,0xa0b0c0ff);
  PIXELS(CALL(IMGRESIZE,PICTURE(2,1,0x000000ff,0x646464ff),4,1),4,1,0x000000ff,0x191919ff,0x4b4b4bff,0x646464ff);PIXELS(CALL(IMGRESIZE,FOUR,1,1),1,1,0x586878ff);
  PIXELS(CALL(IMGRESIZE,PICTURE(2,1,0xff0000ff,0x00ff0000),1,1),1,1,0xff000080); // a transparent neighbor does not stain
  PIXELS(CALL(IMGRESIZE,PICTURE(2,1,0xff000000,0x00ff0000),1,1),1,1,0);PIXELS(CALL(IMGRESIZE,PICTURE(2,1,0xff000000,0x00ff0000),2,2),2,2,0,0,0,0);PIXELS(CALL(IMGRESIZE,PICTURE(2,1,0x000000ff,0x646464ff),1,2),1,2,0x323232ff,0x323232ff));
 WORKS(PIXELS(CALL(IMGTURN,FOUR,bits(0),0),2,2,0x102030ff,0x405060ff,0x708090ff,0xa0b0c0ff);PIXELS(CALL(IMGTURN,FOUR,bits(PI/2),0),2,2,0x708090ff,0x102030ff,0xa0b0c0ff,0x405060ff);
  uint64_t g=CALL(IMGTURN,CALL(IMGNEW,9,9,0xffffffff),bits(PI/4),0x000000ff);static const int corners[][2]={{0,0},{8,0},{0,8},{8,8}};for(int i=0;i<4;i++)CHECK(CALL(IMGPIXEL,g,(uint64_t)corners[i][0],(uint64_t)corners[i][1])==0x000000ff);CHECK(CALL(IMGPIXEL,g,4,4)==0xffffffff));
 WORKS(uint64_t dot=PICTURE(3,3,0,0,0,0,0x09000080,0,0,0,0),k=ak_matnew(3,3);for(int i=0;i<9;i++)MAT(k)->v[i]=bits(1);PIXELS(CALL(IMGFILTER,dot,k),3,3,0x09000000,0x09000000,0x09000000,0x09000000,0x09000080,0x09000000,0x09000000,0x09000000,0x09000000);
  PIXELS(CALL(IMGSHARPEN,dot),3,3,0,0,0,0,0x2d000080,0,0,0,0);PIXELS(CALL(IMGBLUR,CALL(IMGNEW,2,2,0x336699ff),bits(1)),2,2,0x336699ff,0x336699ff,0x336699ff,0x336699ff);
  PIXELS(CALL(IMGEDGES,PICTURE(3,1,0x000000ff,0x000000ff,0x0a0a0aff)),3,1,0x000000ff,0x282828ff,0x282828ff));
 WORKS(uint64_t m=CALL(IMGMATRIX,FOUR,2);CHECK(MAT(m)->r==2&&MAT(m)->c==2&&VAL(m,0)==0x30&&VAL(m,3)==0xc0);PIXELS(CALL(IMGFROMMATRIX,MATRIX(1,3,-5,100.4,300)),3,1,0x000000ff,0x646464ff,0xffffffff);SAME(CALL(IMGERR),""));
 WORKS(roots[0]=CALL(IMGNEW,64,64,0x01020304);for(int i=0;i<200;i++)CALL(IMGNEW,512,512,0);collect();CHECK(CALL(IMGPIXEL,roots[0],63,63)==0x01020304));
 done("AKPIXEL no runtime estatico");
}
int __wrap_main(void){domains();searches();equations();images();return failures!=0;}
