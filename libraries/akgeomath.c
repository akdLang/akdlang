/* AKGEOMATH: plane and solid geometry. Angles are in radians, points are
   Vectors of 2 or 3 coordinates and every value must be finite. */
static const double PI_=3.14159265358979323846;
#define X d(a[0])
#define Y d(a[-1])
#define Z d(a[-2])
#define W d(a[-3])
// A formula of n Doubles. The condition says when the arguments make sense.
#define FORMULA(lib,name,n,ok,message,expr) LIB(name){\
 for(int i=0;i<(n);i++)finite_arg(DBL(i),lib);\
 if(!(ok))fail(lib ": " message);\
 return finite_bits(expr,lib);}
#define GFORM(name,n,ok,message,expr) FORMULA("AKGEOMATH",name,n,ok,message,expr)
static Mat*point(uint64_t h,size_t least,size_t most){
 Mat*m=finite_mat(h,"AKGEOMATH");
 if(m->c!=1||m->r<least||m->r>most)failf(least==most?"AKGEOMATH: Vector de %zu coordenadas obrigatorio":"AKGEOMATH: Vector de %zu a %zu coordenadas obrigatorio",least,most);
 return m;
}
static void same_size(const Mat*x,const Mat*y){if(x->r!=y->r)fail("AKGEOMATH: pontos de dimensoes diferentes");}
static uint64_t vec_of(size_t n,const double*x){Mat*m=vec_new(n);for(size_t i=0;i<n;i++)vs(m,i,x[i]);return finite_out(m,"AKGEOMATH");}
typedef struct { double v[3]; } P3;
static P3 p3(const Mat*m){P3 p={{0,0,0}};for(size_t i=0;i<m->r&&i<3;i++)p.v[i]=vg(m,i);return p;}
static P3 sub3(P3 x,P3 y){for(int i=0;i<3;i++)x.v[i]-=y.v[i];return x;}
static P3 along(P3 x,P3 u,double t){for(int i=0;i<3;i++)x.v[i]=fma(t,u.v[i],x.v[i]);return x;}
// a*b-c*d without cancellation of the rounding errors.
static double cross_term(double a,double b,double c,double e){double w=c*e,r=fma(-c,e,w),f=fma(a,b,-w);return f+r;}
static P3 cross3(P3 x,P3 y){return (P3){{cross_term(x.v[1],y.v[2],x.v[2],y.v[1]),cross_term(x.v[2],y.v[0],x.v[0],y.v[2]),cross_term(x.v[0],y.v[1],x.v[1],y.v[0])}};}
static double dot3(P3 x,P3 y){return (double)((long double)x.v[0]*y.v[0]+(long double)x.v[1]*y.v[1]+(long double)x.v[2]*y.v[2]);}
static double norm3(P3 x){return hypot(hypot(x.v[0],x.v[1]),x.v[2]);}
static P3 unit3(P3 x){double n=norm3(x);if(!(n>0)||!isfinite(n))fail("AKGEOMATH: direcao nula ou fora do intervalo");for(int i=0;i<3;i++)x.v[i]/=n;return x;}
static double turn(double x){x=remainder(x,2*PI_);return x>=PI_?-PI_:x;}

GFORM(geo_rad,1,1,"",X*(PI_/180))
GFORM(geo_deg,1,1,"",X*(180/PI_))
GFORM(geo_wrap,1,1,"",turn(X))
LIB(geo_point2){double v[]={X,Y};return vec_of(2,v);}
LIB(geo_point3){double v[]={X,Y,Z};return vec_of(3,v);}
LIB(geo_dist){Mat*x=point(A(0),2,3),*y=point(A(1),2,3);same_size(x,y);return finite_bits(norm3(sub3(p3(x),p3(y))),"AKGEOMATH");}
LIB(geo_middle){Mat*x=point(A(0),2,3),*y=point(A(1),2,3);same_size(x,y);double v[3]={0};for(size_t i=0;i<x->r;i++)v[i]=vg(x,i)/2+vg(y,i)/2;return vec_of(x->r,v);}
static double angle_of(P3 x,P3 y){x=unit3(x);y=unit3(y);P3 z;for(int i=0;i<3;i++)z.v[i]=x.v[i]+y.v[i];return 2*atan2(norm3(sub3(x,y)),norm3(z));}
LIB(geo_angle){Mat*x=point(A(0),2,3),*y=point(A(1),2,3);same_size(x,y);return bits(angle_of(p3(x),p3(y)));}
static void three(const uint64_t*a,P3 p[3]){Mat*m[3];for(int i=0;i<3;i++){m[i]=point(A(i),2,3);same_size(m[0],m[i]);p[i]=p3(m[i]);}}
LIB(geo_line_dist){P3 p[3];three(a,p);P3 u=unit3(sub3(p[2],p[1]));return finite_bits(norm3(cross3(sub3(p[0],p[1]),u)),"AKGEOMATH");}
LIB(geo_segment_dist){
 P3 p[3];three(a,p);
 P3 u=sub3(p[2],p[1]),w=sub3(p[0],p[1]);double n=dot3(u,u),t=n>0?dot3(w,u)/n:0;
 return finite_bits(norm3(sub3(p[0],along(p[1],u,t<0?0:t>1?1:t))),"AKGEOMATH");
}
// Unit normal n and offset k of the plane n.x = k.
LIB(geo_plane){
 P3 p[3];for(int i=0;i<3;i++)p[i]=p3(point(A(i),3,3));
 P3 n=cross3(sub3(p[1],p[0]),sub3(p[2],p[0]));
 if(!(norm3(n)>1e-14*norm3(sub3(p[1],p[0]))*norm3(sub3(p[2],p[0]))))fail("AKGEOMATH: pontos alinhados nao definem um plano");
 n=unit3(n);double v[]={n.v[0],n.v[1],n.v[2],dot3(n,p[0])};
 return vec_of(4,v);
}
static P3 plane_of(uint64_t h,double*k){Mat*m=point(h,4,4);P3 n=p3(m);double z=norm3(n);*k=vg(m,3);if(!(z>0))fail("AKGEOMATH: plano com normal nula");for(int i=0;i<3;i++)n.v[i]/=z;*k/=z;return n;}
LIB(geo_plane_dist){double k;P3 p=p3(point(A(0),3,3)),n=plane_of(A(1),&k);return finite_bits(fabs(dot3(n,p)-k),"AKGEOMATH");}
LIB(geo_line_plane){
 double k;P3 p=p3(point(A(0),3,3)),u=unit3(sub3(p3(point(A(1),3,3)),p)),n=plane_of(A(2),&k);double c=dot3(n,u);
 if(fabs(c)<1e-14)fail("AKGEOMATH: reta paralela ao plano");
 return vec_of(3,along(p,u,(k-dot3(n,p))/c).v);
}
LIB(geo_parallel){Mat*x=point(A(0),2,3),*y=point(A(1),2,3);same_size(x,y);return norm3(cross3(unit3(p3(x)),unit3(p3(y))))<1e-14;}
static void four(const uint64_t*a,P3 p[4]){for(int i=0;i<4;i++)p[i]=p3(point(A(i),2,2));}
LIB(geo_lines){
 P3 p[4];four(a,p);
 P3 u=unit3(sub3(p[1],p[0])),w=unit3(sub3(p[3],p[2])),q=sub3(p[2],p[0]);double c=cross3(u,w).v[2];
 if(fabs(c)<1e-14)fail("AKGEOMATH: retas paralelas");
 return vec_of(2,along(p[0],u,cross3(q,w).v[2]/c).v);
}
static int side(P3 p,P3 q,P3 r){double c=cross3(sub3(q,p),sub3(r,p)).v[2];return (c>0)-(c<0);}
static int between(P3 p,P3 q,P3 r){return fmin(p.v[0],q.v[0])<=r.v[0]&&r.v[0]<=fmax(p.v[0],q.v[0])&&fmin(p.v[1],q.v[1])<=r.v[1]&&r.v[1]<=fmax(p.v[1],q.v[1]);}
LIB(geo_segments_cross){
 P3 p[4];four(a,p);
 int s1=side(p[0],p[1],p[2]),s2=side(p[0],p[1],p[3]),s3=side(p[2],p[3],p[0]),s4=side(p[2],p[3],p[1]);
 if(s1*s2<0&&s3*s4<0)return 1;
 return (!s1&&between(p[0],p[1],p[2]))||(!s2&&between(p[0],p[1],p[3]))||(!s3&&between(p[2],p[3],p[0]))||(!s4&&between(p[2],p[3],p[1]));
}
// Line through A and B and circle (2D) or sphere (3D): the parameter in length.
static int line_ball(const uint64_t*a,P3*p,P3*u,double t[2],size_t*size){
 Mat*m[3];for(int i=0;i<3;i++){m[i]=point(A(i),2,3);same_size(m[0],m[i]);}
 double r=finite_arg(DBL(3),"AKGEOMATH");
 if(r<0)fail("AKGEOMATH: raio negativo");
 *size=m[0]->r;*p=p3(m[0]);*u=unit3(sub3(p3(m[1]),*p));
 P3 q=sub3(p3(m[2]),*p);double c=dot3(q,*u),h=norm3(cross3(q,*u)),g=(r-h)*(r+h);
 if(g<0)return 0;
 t[0]=c-sqrt(g);t[1]=c+sqrt(g);
 return g>0?2:1;
}
LIB(geo_line_hits){P3 p,u;double t[2];size_t n;return (uint64_t)line_ball(a,&p,&u,t,&n);}
LIB(geo_line_circle){
 P3 p,u;double t[2];size_t n;int hits=line_ball(a,&p,&u,t,&n);
 if(!hits)fail("AKGEOMATH: a reta nao encontra a circunferencia ou esfera");
 Mat*m=mat_new((size_t)hits,n);
 for(int i=0;i<hits;i++)for(size_t k=0;k<n;k++)vs(m,(size_t)i*n+k,along(p,u,t[i]).v[k]);
 return finite_out(m,"AKGEOMATH");
}

GFORM(geo_circle_area,1,X>=0,"raio negativo",PI_*X*X)
GFORM(geo_circle_length,1,X>=0,"raio negativo",2*PI_*X)
GFORM(geo_sector,2,X>=0&&Y>=0&&Y<=2*PI_,"raio ou angulo invalido",X*X*Y/2)
GFORM(geo_ellipse,2,X>=0&&Y>=0,"semieixo negativo",PI_*X*Y)
GFORM(geo_trapezoid,3,X>=0&&Y>=0&&Z>=0,"medida negativa",(X+Y)/2*Z)
static double heron(double x,double y,double z){
 double t;
 if(x<y){t=x;x=y;y=t;}
 if(y<z){t=y;y=z;z=t;}
 if(x<y){t=x;x=y;y=t;}
 // Kahan: the parentheses matter.
 return sqrt((x+(y+z))*(z-(x-y))*(z+(x-y))*(x+(y-z)))/4;
}
GFORM(geo_heron,3,X>=0&&Y>=0&&Z>=0&&X<=Y+Z&&Y<=X+Z&&Z<=X+Y,"lados nao formam um triangulo",heron(X,Y,Z))
LIB(geo_triangle){P3 p[3];three(a,p);return finite_bits(norm3(cross3(sub3(p[1],p[0]),sub3(p[2],p[0])))/2,"AKGEOMATH");}
static Mat*polygon(uint64_t h){Mat*m=finite_mat(h,"AKGEOMATH");if(m->c!=2||m->r<3)fail("AKGEOMATH: poligono requer Matrix de pelo menos 3 linhas e 2 colunas");return m;}
// Area with sign and centroid, relative to the first vertex.
static double polygon_area(const Mat*m,double*cx,double*cy){
 long double s=0,sx=0,sy=0,x0=mg(m,0,0),y0=mg(m,0,1);
 for(size_t i=0,n=m->r;i<n;i++){
  size_t j=(i+1)%n;long double x=mg(m,i,0)-x0,y=mg(m,i,1)-y0,u=mg(m,j,0)-x0,v=mg(m,j,1)-y0,c=x*v-u*y;
  s+=c;sx+=(x+u)*c;sy+=(y+v)*c;
 }
 if(cx){if(!s)fail("AKGEOMATH: poligono sem area");*cx=(double)(x0+sx/(3*s));*cy=(double)(y0+sy/(3*s));}
 return (double)(s/2);
}
LIB(geo_poly_area){return finite_bits(fabs(polygon_area(polygon(A(0)),NULL,NULL)),"AKGEOMATH");}
LIB(geo_poly_center){double v[2];polygon_area(polygon(A(0)),v,v+1);return vec_of(2,v);}
LIB(geo_poly_length){Mat*m=polygon(A(0));long double s=0;for(size_t i=0;i<m->r;i++){size_t j=(i+1)%m->r;s+=hypot(mg(m,i,0)-mg(m,j,0),mg(m,i,1)-mg(m,j,1));}return finite_bits((double)s,"AKGEOMATH");}
// The border belongs to the polygon.
LIB(geo_poly_has){
 Mat*m=polygon(A(0));P3 p=p3(point(A(1),2,2));int in=0;
 for(size_t i=0;i<m->r;i++){
  size_t j=(i+1)%m->r;P3 q={{mg(m,i,0),mg(m,i,1),0}},r={{mg(m,j,0),mg(m,j,1),0}};int s=side(q,r,p);
  if(!s&&between(q,r,p))return 1;
  if((q.v[1]>p.v[1])!=(r.v[1]>p.v[1])&&(r.v[1]>q.v[1]?s>0:s<0))in=!in;
 }
 return (uint64_t)in;
}
GFORM(geo_sphere_area,1,X>=0,"raio negativo",4*PI_*X*X)
GFORM(geo_sphere_volume,1,X>=0,"raio negativo",4*PI_/3*X*X*X)
GFORM(geo_cylinder_area,2,X>=0&&Y>=0,"medida negativa",2*PI_*X*(X+Y))
GFORM(geo_cylinder_volume,2,X>=0&&Y>=0,"medida negativa",PI_*X*X*Y)
GFORM(geo_cone_area,2,X>=0&&Y>=0,"medida negativa",PI_*X*(X+hypot(X,Y)))
GFORM(geo_cone_volume,2,X>=0&&Y>=0,"medida negativa",PI_/3*X*X*Y)
GFORM(geo_box_area,3,X>=0&&Y>=0&&Z>=0,"medida negativa",2*(X*Y+Y*Z+X*Z))
GFORM(geo_box_volume,3,X>=0&&Y>=0&&Z>=0,"medida negativa",X*Y*Z)
GFORM(geo_pyramid,2,X>=0&&Y>=0,"medida negativa",X*Y/3)
GFORM(geo_torus,2,X>=Y&&Y>=0,"raio do tubo entre 0 e o raio maior",2*PI_*PI_*X*Y*Y)
LIB(geo_tetra){P3 p[4];for(int i=0;i<4;i++)p[i]=p3(point(A(i),3,3));return finite_bits(fabs(dot3(sub3(p[1],p[0]),cross3(sub3(p[2],p[0]),sub3(p[3],p[0]))))/6,"AKGEOMATH");}

LIB(geo_from_polar){double v[]={X*cos(Y),X*sin(Y)};return vec_of(2,v);}
LIB(geo_to_polar){double v[]={hypot(X,Y),atan2(Y,X)};return vec_of(2,v);}
LIB(geo_from_sphere){double v[]={X*sin(Y)*cos(Z),X*sin(Y)*sin(Z),X*cos(Y)};return vec_of(3,v);}
LIB(geo_to_sphere){double q=hypot(X,Y),v[]={hypot(q,Z),atan2(q,Z),atan2(Y,X)};return vec_of(3,v);}
LIB(geo_from_cylinder){double v[]={X*cos(Y),X*sin(Y),Z};return vec_of(3,v);}
LIB(geo_to_cylinder){double v[]={hypot(X,Y),atan2(Y,X),Z};return vec_of(3,v);}

static uint64_t mat_of(size_t n,const double*x){Mat*m=mat_new(n,n);for(size_t i=0;i<n*n;i++)vs(m,i,x[i]);return finite_out(m,"AKGEOMATH");}
LIB(geo_rot2){double t=X,m[]={cos(t),-sin(t),sin(t),cos(t)};return mat_of(2,m);}
static uint64_t axis_turn(P3 u,double t){
 double c=cos(t),s=sin(t),k=2*sin(t/2)*sin(t/2),x=u.v[0],y=u.v[1],z=u.v[2];
 double m[]={c+x*x*k,x*y*k-z*s,x*z*k+y*s,y*x*k+z*s,c+y*y*k,y*z*k-x*s,z*x*k-y*s,z*y*k+x*s,c+z*z*k};
 return mat_of(3,m);
}
LIB(geo_rot_x){return axis_turn((P3){{1,0,0}},X);}
LIB(geo_rot_y){return axis_turn((P3){{0,1,0}},X);}
LIB(geo_rot_z){return axis_turn((P3){{0,0,1}},X);}
LIB(geo_rot_axis){return axis_turn(unit3(p3(point(A(0),3,3))),Y);}
// Rz(yaw) Ry(pitch) Rx(roll)
LIB(geo_euler){
 double cz=cos(X),sz=sin(X),cy=cos(Y),sy=sin(Y),cx=cos(Z),sx=sin(Z);
 double m[]={cz*cy,cz*sy*sx-sz*cx,cz*sy*cx+sz*sx,sz*cy,sz*sy*sx+cz*cx,sz*sy*cx-cz*sx,-sy,cy*sx,cy*cx};
 return mat_of(3,m);
}
// Homogeneous 4x4 matrix: rotation or scale R and then translation T.
LIB(geo_affine){
 Mat*r=finite_mat(A(0),"AKGEOMATH");P3 t=p3(point(A(1),3,3));
 if(r->r!=3||r->c!=3)fail("AKGEOMATH: Matrix 3x3 obrigatoria");
 double m[16]={0};
 for(size_t i=0;i<3;i++){for(size_t j=0;j<3;j++)m[4*i+j]=mg(r,i,j);m[4*i+3]=t.v[i];}
 m[15]=1;
 return mat_of(4,m);
}
LIB(geo_scale){double m[]={X,0,0,0,Y,0,0,0,Z};return mat_of(3,m);}
// Applies a 2x2, 3x3 or homogeneous 4x4 matrix to a point.
LIB(geo_apply){
 Mat*m=finite_mat(A(0),"AKGEOMATH"),*x=point(A(1),2,3);size_t n=m->r;double v[4];
 if(m->c!=n||(n!=x->r&&!(n==4&&x->r==3)))fail("AKGEOMATH: dimensoes da transformacao e do ponto incompativeis");
 for(size_t i=0;i<n;i++){long double s=n==4?mg(m,i,3):0;for(size_t j=0;j<x->r;j++)s+=(long double)mg(m,i,j)*vg(x,j);v[i]=(double)s;}
 if(n==4){if(!v[3])fail("AKGEOMATH: ponto no infinito");for(int i=0;i<3;i++)v[i]/=v[3];}
 return vec_of(x->r,v);
}
// Quaternions are [w, x, y, z].
LIB(geo_quat){P3 u=unit3(p3(point(A(0),3,3)));double s=sin(Y/2),v[]={cos(Y/2),u.v[0]*s,u.v[1]*s,u.v[2]*s};return vec_of(4,v);}
static void quat_mul(const double*p,const double*q,double*r){
 double v[]={p[0]*q[0]-p[1]*q[1]-p[2]*q[2]-p[3]*q[3],p[0]*q[1]+p[1]*q[0]+p[2]*q[3]-p[3]*q[2],p[0]*q[2]-p[1]*q[3]+p[2]*q[0]+p[3]*q[1],p[0]*q[3]+p[1]*q[2]-p[2]*q[1]+p[3]*q[0]};
 memcpy(r,v,sizeof v);
}
static void quat_get(uint64_t h,double*q){Mat*m=point(h,4,4);for(size_t i=0;i<4;i++)q[i]=vg(m,i);}
LIB(geo_quat_mul){double p[4],q[4];quat_get(A(0),p);quat_get(A(1),q);quat_mul(p,q,p);return vec_of(4,p);}
LIB(geo_quat_turn){
 double q[4],p[4]={0};quat_get(A(0),q);P3 x=p3(point(A(1),3,3));
 double n=hypot(hypot(q[0],q[1]),hypot(q[2],q[3]));
 if(!(n>0))fail("AKGEOMATH: quaternion nulo");
 for(int i=0;i<4;i++)q[i]/=n;
 memcpy(p+1,x.v,sizeof x.v);
 double c[]={q[0],-q[1],-q[2],-q[3]};
 quat_mul(q,p,p);quat_mul(p,c,p);
 return vec_of(3,p+1);
}
