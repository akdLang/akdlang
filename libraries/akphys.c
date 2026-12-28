/* AKPHYS: formulas of classical physics in SI units and constants of CODATA
   2022. Angles are in radians. */
enum { LIGHT=299792458 };
static const double GRAV=6.67430e-11,PLANCK=6.62607015e-34,BOLTZ=1.380649e-23,CHARGE=1.602176634e-19,AVOGADRO=6.02214076e23,EPSILON0=8.8541878188e-12,MU0=1.25663706127e-6,STEFAN=5.6703744191844314e-8;
static const struct { const char*name; double value; } constants[]={
 {"c",299792458},{"G",6.67430e-11},{"h",6.62607015e-34},{"hbar",1.0545718176461565e-34},{"k",1.380649e-23},{"e",1.602176634e-19},{"NA",6.02214076e23},{"R",8.31446261815324},{"F",96485.33212331001},
 {"eps0",8.8541878188e-12},{"mu0",1.25663706127e-6},{"sigma",5.6703744191844314e-8},{"wien",2.8977719551851727e-3},{"me",9.1093837139e-31},{"mp",1.67262192595e-27},{"mn",1.67492750056e-27},{"u",1.66053906892e-27},{"a0",5.29177210544e-11},{"Rinf",10973731.568157},{"alpha",7.2973525643e-3},{"g",9.80665},{"atm",101325},
};
LIB(phys_const){
 for(size_t i=0;i<sizeof constants/sizeof*constants;i++)if(!strcmp(constants[i].name,STR(0)))return bits(constants[i].value);
 failf("AKPHYS: constante desconhecida: %.40s",STR(0));return 0;
}
#define PHYS(name,n,ok,message,expr) FORMULA("AKPHYS",name,n,ok,message,expr)
static double sq(double x){return x*x;}
PHYS(phys_position,4,1,"",X+Y*W+Z*W*W/2)
PHYS(phys_velocity,3,1,"",X+Y*Z)
PHYS(phys_torricelli,3,X*X+2*Y*Z>=0,"o movel para antes deste deslocamento",sqrt(X*X+2*Y*Z))
PHYS(phys_range,3,X>=0&&Y>=0&&Y<=PI_/2&&Z>0,"velocidade, angulo ou gravidade invalidos",X*X*sin(2*Y)/Z)
PHYS(phys_height,3,X>=0&&Y>=0&&Y<=PI_/2&&Z>0,"velocidade, angulo ou gravidade invalidos",sq(X*sin(Y))/(2*Z))
PHYS(phys_flight,3,X>=0&&Y>=0&&Y<=PI_/2&&Z>0,"velocidade, angulo ou gravidade invalidos",2*X*sin(Y)/Z)
LIB(phys_launch){for(int i=0;i<4;i++)finite_arg(DBL(i),"AKPHYS");double v[]={X*cos(Y)*W,X*sin(Y)*W-Z*W*W/2};return vec_of(2,v);}
PHYS(phys_force,2,X>=0,"massa negativa",X*Y)
PHYS(phys_friction,2,X>=0&&Y>=0,"coeficiente ou forca normal negativos",X*Y)
PHYS(phys_incline,3,X>=0&&X<=PI_/2&&Y>=0&&Z>=0,"angulo, atrito ou gravidade invalidos",fmax(0,Z*(sin(X)-Y*cos(X))))
PHYS(phys_momentum,2,X>=0,"massa negativa",X*Y)
PHYS(phys_spring,2,X>=0,"constante elastica negativa",-X*Y)
PHYS(phys_drag,4,X>=0&&Z>=0&&W>=0,"densidade, coeficiente ou area negativos",X*Y*fabs(Y)*Z*W/2)
LIB(phys_terminal){for(int i=0;i<5;i++)if(!(finite_arg(DBL(i),"AKPHYS")>0))fail("AKPHYS: valores positivos obrigatorios");return finite_bits(sqrt(2*X*Y/(Z*W*DBL(4))),"AKPHYS");}
LIB(phys_elastic){
 for(int i=0;i<4;i++)finite_arg(DBL(i),"AKPHYS");
 if(!(X>0&&Z>0))fail("AKPHYS: massas positivas obrigatorias");
 double c=(X*Y+Z*W)/(X+Z),v[]={2*c-Y,2*c-W};
 return vec_of(2,v);
}
PHYS(phys_inelastic,4,X>0&&Z>0,"massas positivas obrigatorias",(X*Y+Z*W)/(X+Z))
PHYS(phys_kinetic,2,X>=0,"massa negativa",X*Y*Y/2)
PHYS(phys_potential,3,X>=0,"massa negativa",X*Y*Z)
PHYS(phys_spring_energy,2,X>=0,"constante elastica negativa",X*Y*Y/2)
PHYS(phys_mass_energy,1,X>=0,"massa negativa",X*LIGHT*LIGHT)
PHYS(phys_work,3,1,"",X*Y*cos(Z))
PHYS(phys_power,2,Y>0,"tempo positivo obrigatorio",X/Y)
PHYS(phys_gravity,3,X>=0&&Y>=0&&Z>0,"massas ou distancia invalidas",GRAV*X/Z*Y/Z)
PHYS(phys_field,2,X>=0&&Y>0,"massa ou distancia invalida",GRAV*X/Y/Y)
PHYS(phys_gravity_energy,3,X>=0&&Y>=0&&Z>0,"massas ou distancia invalidas",-GRAV*X*Y/Z)
PHYS(phys_centripetal,2,Y>0,"raio positivo obrigatorio",X*X/Y)
PHYS(phys_angular,1,X>0,"periodo positivo obrigatorio",2*PI_/X)
PHYS(phys_spring_period,2,X>0&&Y>0,"massa e constante elastica positivas obrigatorias",2*PI_*sqrt(X/Y))
PHYS(phys_pendulum,2,X>0&&Y>0,"comprimento e gravidade positivos obrigatorios",2*PI_*sqrt(X/Y))
PHYS(phys_hydrostatic,4,Y>=0&&W>=0,"densidade ou profundidade negativa",X+Y*Z*W)
PHYS(phys_buoyancy,3,X>=0&&Y>=0,"densidade ou volume negativo",X*Y*Z)
PHYS(phys_gas,3,X>=0&&Y>=0&&Z>0,"quantidade, temperatura ou volume invalidos",X*8.31446261815324*Y/Z)
PHYS(phys_heat,3,X>=0&&Y>=0,"massa ou calor especifico negativo",X*Y*Z)
PHYS(phys_expansion,3,X>=0,"comprimento negativo",X*(1+Y*Z))
PHYS(phys_carnot,2,X>0&&Y>=0&&Y<=X,"temperaturas absolutas invalidas",1-Y/X)
PHYS(phys_conduction,4,X>=0&&Y>=0&&W>0,"condutividade, area ou espessura invalida",X*Y*Z/W)
PHYS(phys_radiation,3,X>=0&&X<=1&&Y>=0&&Z>=0,"emissividade, area ou temperatura invalida",X*STEFAN*Y*sq(sq(Z)))
PHYS(phys_gas_speed,2,X>=0&&Y>0,"temperatura ou massa molar invalida",sqrt(3*8.31446261815324*X/Y))
PHYS(phys_adiabatic,4,X>=0&&Y>0&&Z>0&&W>1,"pressao, volumes ou expoente invalidos",X*pow(Y/Z,W))
PHYS(phys_isothermal,4,X>=0&&Y>=0&&Z>0&&W>0,"quantidade, temperatura ou volumes invalidos",X*8.31446261815324*Y*log(W/Z))
PHYS(phys_entropy,2,Y>0,"temperatura absoluta positiva obrigatoria",X/Y)
PHYS(phys_coulomb,3,Z>0,"distancia positiva obrigatoria",X/(4*PI_*EPSILON0)/Z*Y/Z)
PHYS(phys_electric_field,2,Y>0,"distancia positiva obrigatoria",X/(4*PI_*EPSILON0)/Y/Y)
PHYS(phys_electric_potential,2,Y>0,"distancia positiva obrigatoria",X/(4*PI_*EPSILON0)/Y)
PHYS(phys_ohm,2,X>=0,"resistencia negativa",X*Y)
PHYS(phys_joule,2,X>=0,"resistencia negativa",X*Y*Y)
static double resistors(uint64_t h,int parallel){
 Mat*m=finite_mat(h,"AKPHYS");long double s=0;
 for(size_t i=0;i<m->r*m->c;i++){double r=vg(m,i);if(r<0)fail("AKPHYS: resistencia negativa");if(parallel&&!r)return 0;s+=parallel?1/(long double)r:r;}
 return (double)(parallel?1/s:s);
}
LIB(phys_series){return finite_bits(resistors(A(0),0),"AKPHYS");}
LIB(phys_parallel){return finite_bits(resistors(A(0),1),"AKPHYS");}
PHYS(phys_capacitor,2,X>=0,"capacitancia negativa",X*Y*Y/2)
PHYS(phys_plates,3,X>=1&&Y>=0&&Z>0,"permissividade relativa, area ou distancia invalida",X*EPSILON0*Y/Z)
PHYS(phys_charge,4,X>0&&Y>0&&W>=0,"resistencia, capacitancia ou tempo invalido",-Z*expm1(-W/(X*Y)))
PHYS(phys_wire,2,Y>0,"distancia positiva obrigatoria",MU0*X/(2*PI_*Y))
PHYS(phys_solenoid,2,X>=0,"densidade de espiras negativa",MU0*X*Y)
PHYS(phys_faraday,3,X>=0&&Z>0,"espiras ou tempo invalido",-X*Y/Z)
LIB(phys_lorentz){
 double q=finite_arg(X,"AKPHYS");P3 e=p3(point(A(1),3,3)),v=p3(point(A(2),3,3)),b=p3(point(A(3),3,3)),f=cross3(v,b);
 for(int i=0;i<3;i++)f.v[i]=q*(e.v[i]+f.v[i]);
 return vec_of(3,f.v);
}
PHYS(phys_photon,1,X>=0,"frequencia negativa",PLANCK*X)
PHYS(phys_wavelength,2,X>0&&Y>0,"velocidade e frequencia positivas obrigatorias",X/Y)
PHYS(phys_gamma,1,fabs(X)<LIGHT,"velocidade abaixo da luz obrigatoria",1/sqrt((1-X/LIGHT)*(1+X/LIGHT)))
