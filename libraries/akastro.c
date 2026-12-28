/* AKASTRO: two bodies, no perturbations, SI units, radians and J2000 equatorial
   coordinates. GM is the gravitational parameter of the central body. */
typedef struct { const char*name; double gm,radius,axis; } Body; // m3/s2, m, m
static const Body bodies[]={ // GM and mean radius: JPL DE440 and IAU 2015; semi-major axis of the orbit
 {"sol",1.32712440041279419e20,695700000,0},{"mercurio",2.2031868551e13,2439400,57909226541.5},{"venus",3.24858592e14,6051800,108209474537.4},{"terra",3.98600435507e14,6371008.4,149598261150.4},
 {"lua",4.902800118e12,1737400,384400000},{"marte",4.2828375816e13,3389500,227943822428.2},{"jupiter",1.26712764100e17,69911000,778340816693.1},{"saturno",3.79405848418e16,58232000,1426666414179.9},
 {"urano",5.794556400e15,25362000,2870658170655.7},{"netuno",6.836527100580e15,24622000,4498396417009.5},
};
static const Body*body_of(uint64_t s){for(size_t i=0;i<sizeof bodies/sizeof*bodies;i++)if(!strcmp(bodies[i].name,str(s)))return &bodies[i];failf("AKASTRO: corpo desconhecido: %.40s",str(s));return NULL;}
LIB(astro_gm){return bits(body_of(A(0))->gm);}
LIB(astro_mass){return bits(body_of(A(0))->gm/GRAV);}
LIB(astro_radius){return bits(body_of(A(0))->radius);}
LIB(astro_axis){const Body*b=body_of(A(0));if(!b->axis)fail("AKASTRO: o Sol nao tem orbita na tabela");return bits(b->axis);}
#define ASTRO(name,n,ok,message,expr) FORMULA("AKASTRO",name,n,ok,message,expr)
#define POSITIVE "valores positivos obrigatorios"
ASTRO(astro_parallax,1,X>0,POSITIVE,1/X)
ASTRO(astro_modulus,2,1,"",pow(10,(X-Y)/5+1))
ASTRO(astro_absolute,2,Y>0,POSITIVE,X-5*(log10(Y)-1))
static double redshift(double z){double q=(1+z)*(1+z);return LIGHT*((q-1)/(q+1));}
ASTRO(astro_redshift,1,X>-1,"desvio espectral acima de -1 obrigatorio",redshift(X))
ASTRO(astro_period,2,X>0&&Y>0,POSITIVE,2*PI_*X*sqrt(X/Y))
ASTRO(astro_speed,2,X>0&&Y>0,POSITIVE,sqrt(Y/X))
ASTRO(astro_escape,2,X>0&&Y>0,POSITIVE,sqrt(2*Y/X))
ASTRO(astro_visviva,3,X>0&&Z>0&&Y&&2/X-1/Y>=0,"raio fora da orbita",sqrt(Z*(2/X-1/Y)))
ASTRO(astro_axis_of,2,X>0&&Y>0,POSITIVE,cbrt(Y*sq(X/(2*PI_))))
ASTRO(astro_periapsis,2,X>0&&Y>=0&&Y<1,"semieixo positivo e excentricidade entre 0 e 1",X*(1-Y))
ASTRO(astro_apoapsis,2,X>0&&Y>=0&&Y<1,"semieixo positivo e excentricidade entre 0 e 1",X*(1+Y))
ASTRO(astro_synodic,2,X>0&&Y>0&&X!=Y,"periodos positivos e diferentes obrigatorios",X/fabs(X-Y)*Y)
ASTRO(astro_hill,4,X>0&&Y>=0&&Y<1&&Z>0&&W>0,"valores fora do dominio",X*(1-Y)*cbrt(Z/(3*W)))
ASTRO(astro_roche,3,X>0&&Y>0&&Z>0,POSITIVE,X*cbrt(2*Y/Z))
ASTRO(astro_schwarzschild,1,X>0,POSITIVE,2*GRAV*X/LIGHT/LIGHT)
// M = E - e sin E for an ellipse. The interval always contains the root, so
// Newton falls back to bisection.
static double kepler(double m,double e){
 double base=turn(m),x=fabs(base),lo=x,hi=fmin(PI_,x+e),y=x+e*sin(x);
 for(int i=0;i<200;i++){
  double f=y-e*sin(y)-x;
  if(f>0)hi=y;else lo=y;
  double next=y-f/(1-e*cos(y));
  if(!(next>lo&&next<hi))next=lo+(hi-lo)/2;
  if(next==y||fabs(next-y)<=2e-16*next)break;
  y=next;
 }
 return copysign(y,base)+(m-base);
}
ASTRO(astro_kepler,2,Y>=0&&Y<1,"excentricidade entre 0 e 1 obrigatoria",kepler(X,Y))
ASTRO(astro_true,2,Y>=0&&Y<1,"excentricidade entre 0 e 1 obrigatoria",X+2*atan2(Y*sin(X),1+sqrt((1-Y)*(1+Y))-Y*cos(X)))
ASTRO(astro_mean,2,Y>0,"periodo positivo obrigatorio",2*PI_*fmod(X,Y)/Y)
ASTRO(astro_orbit_radius,3,X>0&&Y>=0&&Y<1,"semieixo positivo e excentricidade entre 0 e 1",X*(1-Y)*(1+Y)/(1+Y*cos(Z)))
// Both changes of speed, with sign, and the time between them.
LIB(astro_hohmann){
 for(int i=0;i<3;i++)if(!(finite_arg(DBL(i),"AKASTRO")>0))fail("AKASTRO: " POSITIVE);
 double s=X+Y,v[]={sqrt(Z/X)*(sqrt(2*Y/s)-1),sqrt(Z/Y)*(1-sqrt(2*X/s)),PI_*s/2*sqrt(s/(2*Z))};
 return vec_of(3,v);
}
// [a, e, i, node, argument of periapsis, true anomaly] to [x, y, z, vx, vy, vz]
LIB(astro_state){
 Mat*m=point(A(0),6,6);double gm=finite_arg(Y,"AKASTRO"),a0=vg(m,0),e=vg(m,1),i=vg(m,2),n=vg(m,3),w=vg(m,4),t=vg(m,5);
 if(!(a0>0&&e>=0&&e<1&&gm>0))fail("AKASTRO: orbita eliptica e GM positivo obrigatorios");
 double p=a0*(1-e)*(1+e),r=p/(1+e*cos(t)),k=sqrt(gm/p),q[]={r*cos(t),r*sin(t)},u[]={-k*sin(t),k*(e+cos(t))},v[6];
 double cn=cos(n),sn=sin(n),cw=cos(w),sw=sin(w),ci=cos(i),si=sin(i);
 double f[3]={cn*cw-sn*sw*ci,sn*cw+cn*sw*ci,sw*si},g[3]={-cn*sw-sn*cw*ci,-sn*sw+cn*cw*ci,cw*si};
 for(int j=0;j<3;j++){v[j]=q[0]*f[j]+q[1]*g[j];v[j+3]=u[0]*f[j]+u[1]*g[j];}
 return vec_of(6,v);
}
static double full(double x){x=fmod(x,2*PI_);return x<0?x+2*PI_:x;}
// The inverse. Without inclination the node is 0, and in a circle the argument.
LIB(astro_elements){
 Mat*m=point(A(0),6,6);double gm=finite_arg(Y,"AKASTRO");P3 r,v;
 for(size_t i=0;i<3;i++){r.v[i]=vg(m,i);v.v[i]=vg(m,i+3);}
 double rn=norm3(r),energy=dot3(v,v)/2-gm/rn;P3 h=cross3(r,v);double hn=norm3(h);
 if(!(gm>0&&rn>0&&hn>0))fail("AKASTRO: estado orbital degenerado");
 if(!(energy<0))fail("AKASTRO: orbita eliptica obrigatoria");
 P3 e=cross3(v,h);for(int i=0;i<3;i++)e.v[i]=e.v[i]/gm-r.v[i]/rn;
 double en=norm3(e),i=atan2(hypot(h.v[0],h.v[1]),h.v[2]);
 int flat=hypot(h.v[0],h.v[1])<1e-11*hn,round=en<1e-11;
 P3 node=flat?(P3){{1,0,0}}:unit3((P3){{-h.v[1],h.v[0],0}}),hu=unit3(h),side=cross3(hu,node);
 double w=round?0:atan2(dot3(e,side),dot3(e,node)),u=atan2(dot3(r,side),dot3(r,node));
 double out[]={-gm/(2*energy),en,i,flat?0:full(atan2(node.v[1],node.v[0])),full(w),full(u-w)};
 return vec_of(6,out);
}
ASTRO(astro_julian,1,1,"",X/86400+2440587.5)
// Greenwich mean sidereal time (IAU 1982, UT1 taken as UTC) plus the longitude.
static double sidereal(double jd,double lon){
 double t=(jd-2451545)/36525,deg=280.46061837+360.98564736629*(jd-2451545)+t*t*(0.000387933-t/38710000);
 return full(fmod(deg,360)*(PI_/180)+lon);
}
ASTRO(astro_sidereal,2,1,"",sidereal(X,Y))
static uint64_t sky(const double m[3][3],double lon,double lat){
 finite_arg(lon,"AKASTRO");
 if(!(fabs(finite_arg(lat,"AKASTRO"))<=PI_/2+1e-12))fail("AKASTRO: latitude ou declinacao fora de -PI/2 a PI/2");
 P3 p={{cos(lat)*cos(lon),cos(lat)*sin(lon),sin(lat)}},q;
 for(int i=0;i<3;i++)q.v[i]=dot3((P3){{m[i][0],m[i][1],m[i][2]}},p);
 double v[]={full(atan2(q.v[1],q.v[0])),atan2(q.v[2],hypot(q.v[0],q.v[1]))};
 return vec_of(2,v);
}
#define OBLIQUITY 0.40909280422232897 /* 84381.448 arcsec, J2000 */
LIB(astro_to_ecliptic){double c=cos(OBLIQUITY),s=sin(OBLIQUITY);const double m[3][3]={{1,0,0},{0,c,s},{0,-s,c}};return sky(m,X,Y);}
LIB(astro_from_ecliptic){double c=cos(OBLIQUITY),s=sin(OBLIQUITY);const double m[3][3]={{1,0,0},{0,c,-s},{0,s,c}};return sky(m,X,Y);}
// Hipparcos catalogue, volume 1.
static const double galaxy[3][3]={{-0.0548755604162154,-0.8734370902348850,-0.4838350155487132},{0.4941094278755837,-0.4448296299600112,0.7469822444972189},{-0.8676661490190047,-0.1980763734312015,0.4559837761750669}};
LIB(astro_to_galactic){return sky(galaxy,X,Y);}
LIB(astro_from_galactic){double m[3][3];for(int i=0;i<3;i++)for(int j=0;j<3;j++)m[i][j]=galaxy[j][i];return sky(m,X,Y);}
// Azimuth from the north to the east. The same rotation is its own inverse.
static uint64_t horizon(double x,double y,double lat){double s=sin(finite_arg(lat,"AKASTRO")),c=cos(lat);const double m[3][3]={{-s,0,c},{0,-1,0},{c,0,s}};return sky(m,x,y);}
LIB(astro_to_horizon){return horizon(W-X,Y,Z);}
LIB(astro_from_horizon){uint64_t r=horizon(X,Y,Z);Mat*m=mat(r);vs(m,0,full(finite_arg(W,"AKASTRO")-vg(m,0)));return r;}
static double separation(double a1,double d1,double a2,double d2){
 double q=a2-a1,x=cos(d2)*sin(q),y=cos(d1)*sin(d2)-sin(d1)*cos(d2)*cos(q);
 return atan2(hypot(x,y),sin(d1)*sin(d2)+cos(d1)*cos(d2)*cos(q));
}
ASTRO(astro_separation,4,1,"",separation(X,Y,Z,W))
ASTRO(astro_hms,3,X>=0&&Y>=0&&Y<60&&Z>=0&&Z<60,"hora, minuto ou segundo invalido",(X+Y/60+Z/3600)*(PI_/12))
// The sign belongs to the degrees; -0 keeps it.
ASTRO(astro_dms,3,Y>=0&&Y<60&&Z>=0&&Z<60,"minuto ou segundo de arco invalido",copysign((fabs(X)+Y/60+Z/3600)*(PI_/180),X))
