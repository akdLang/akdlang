/* AKPIXEL: images of 8 bits per channel, RGBA, with the origin at the top left.
   A color is an Int 0xRRGGBBAA. Every transformation returns another image. */
typedef struct { Object o; uint32_t w,h; unsigned char*p; } Image;
static LibError image_error;
static void image_release(Object*o){free(((Image*)o)->p);}
static Image*image_get(uint64_t h){return object_get(h,OBJ_IMAGE,"Image");}
static int image_fits(int64_t w,int64_t h){return w>0&&h>0&&w<=32768&&h<=32768&&(uint64_t)w*(uint64_t)h*4<=OBJECT_LIMIT;}
static Image*image_new(int64_t w,int64_t h){
 if(!image_fits(w,h))fail("AKPIXEL: dimensoes entre 1 e 32768, com ate 67108864 pixels");
 Image*m=object_new(sizeof(Image),OBJ_IMAGE,image_release);size_t n=(size_t)w*(size_t)h*4;
 object_charge(&m->o,n);m->p=calloc(n,1);
 if(!m->p)fail("memoria insuficiente");
 m->w=(uint32_t)w;m->h=(uint32_t)h;
 return m;
}
static unsigned char*pixel(const Image*m,int64_t x,int64_t y){return m->p+4*((size_t)y*m->w+(size_t)x);}
static unsigned char*pixel_at(const Image*m,int64_t x,int64_t y){if(x<0||y<0||x>=m->w||y>=m->h)fail("AKPIXEL: pixel fora da imagem");return pixel(m,x,y);}
static const unsigned char*pixel_edge(const Image*m,int64_t x,int64_t y){return pixel(m,x<0?0:x>=m->w?m->w-1:x,y<0?0:y>=m->h?m->h-1:y);}
static unsigned char byte_of(double v){return (unsigned char)(v<=0?0:v>=255?255:floor(v+0.5));}
static void color_put(unsigned char*p,uint64_t c){if(c>0xffffffff)fail("AKPIXEL: cor fora de 0xRRGGBBAA");p[0]=(unsigned char)(c>>24);p[1]=(unsigned char)(c>>16);p[2]=(unsigned char)(c>>8);p[3]=(unsigned char)c;}
static uint64_t color_of(const unsigned char*p){return (uint64_t)p[0]<<24|(uint64_t)p[1]<<16|(uint64_t)p[2]<<8|p[3];}
static uint64_t channel(uint64_t v){if(v>255)fail("AKPIXEL: canal fora de 0 a 255");return v;}
LIB(image_rgb){return channel(A(0))<<24|channel(A(1))<<16|channel(A(2))<<8|255;}
LIB(image_rgba){return channel(A(0))<<24|channel(A(1))<<16|channel(A(2))<<8|channel(A(3));}
LIB(image_channel){if(A(0)>0xffffffff)fail("AKPIXEL: cor fora de 0xRRGGBBAA");if(A(1)>3)fail("AKPIXEL: canal entre 0 e 3");return A(0)>>(24-8*A(1))&255;}
LIB(image_err){(void)a;return lib_error_text(&image_error);}
LIB(image_create){Image*m=image_new(INT(0),INT(1));for(size_t i=0,n=(size_t)m->w*m->h;i<n;i++)color_put(m->p+4*i,A(2));return (uintptr_t)m;}
LIB(image_width){return image_get(A(0))->w;}
LIB(image_height){return image_get(A(0))->h;}
LIB(image_pixel){return color_of(pixel_at(image_get(A(0)),INT(1),INT(2)));}
LIB(image_set){color_put(pixel_at(image_get(A(0)),INT(1),INT(2)),A(3));return 0;}
static Image*image_copy(const Image*x){Image*m=image_new(x->w,x->h);memcpy(m->p,x->p,(size_t)x->w*x->h*4);return m;}
LIB(image_clone){return (uintptr_t)image_copy(image_get(A(0)));}
static double luma(const unsigned char*p){return 0.299*p[0]+0.587*p[1]+0.114*p[2];} // ITU-R BT.601
#define EACH(name,...) LIB(name){Image*m=image_copy(image_get(A(0)));for(size_t i=0,n=(size_t)m->w*m->h;i<n;i++){unsigned char*p=m->p+4*i;__VA_ARGS__}return (uintptr_t)m;}
EACH(image_gray,p[0]=p[1]=p[2]=byte_of(luma(p));)
EACH(image_invert,for(int k=0;k<3;k++)p[k]=(unsigned char)(255-p[k]);)
LIB(image_bright){double v=finite_arg(DBL(1),"AKPIXEL");Image*m=image_copy(image_get(A(0)));for(size_t i=0,n=(size_t)m->w*m->h;i<n;i++)for(int k=0;k<3;k++)m->p[4*i+(size_t)k]=byte_of(m->p[4*i+(size_t)k]+v);return (uintptr_t)m;}
LIB(image_contrast){double v=finite_arg(DBL(1),"AKPIXEL");if(v<0)fail("AKPIXEL: contraste negativo");Image*m=image_copy(image_get(A(0)));for(size_t i=0,n=(size_t)m->w*m->h;i<n;i++)for(int k=0;k<3;k++)m->p[4*i+(size_t)k]=byte_of((m->p[4*i+(size_t)k]-127.5)*v+127.5);return (uintptr_t)m;}
LIB(image_threshold){channel(A(1));Image*m=image_copy(image_get(A(0)));for(size_t i=0,n=(size_t)m->w*m->h;i<n;i++){unsigned char*p=m->p+4*i;p[0]=p[1]=p[2]=byte_of(luma(p))>=A(1)?255:0;}return (uintptr_t)m;}
LIB(image_crop){
 Image*x=image_get(A(0));int64_t l=INT(1),t=INT(2),w=INT(3),h=INT(4);
 if(l<0||t<0||w<1||h<1||w>x->w||h>x->h||l>x->w-w||t>x->h-h)fail("AKPIXEL: recorte fora da imagem");
 Image*m=image_new(w,h);
 for(int64_t y=0;y<h;y++)memcpy(pixel(m,0,y),pixel(x,l,t+y),(size_t)w*4);
 return (uintptr_t)m;
}
LIB(image_flip_h){Image*x=image_get(A(0)),*m=image_new(x->w,x->h);for(uint32_t j=0;j<x->h;j++)for(uint32_t i=0;i<x->w;i++)memcpy(pixel(m,i,j),pixel(x,x->w-1-i,j),4);return (uintptr_t)m;}
LIB(image_flip_v){Image*x=image_get(A(0)),*m=image_new(x->w,x->h);for(uint32_t j=0;j<x->h;j++)memcpy(pixel(m,0,j),pixel(x,0,x->h-1-j),(size_t)x->w*4);return (uintptr_t)m;}
LIB(image_quarter){
 Image*x=image_get(A(0));int k=(int)((INT(1)%4+4)%4);Image*m=k%2?image_new(x->h,x->w):image_new(x->w,x->h);
 for(uint32_t j=0;j<x->h;j++)for(uint32_t i=0;i<x->w;i++){
  uint32_t u=k==0?i:k==1?x->h-1-j:k==2?x->w-1-i:j,v=k==0?j:k==1?i:k==2?x->h-1-j:x->w-1-i;
  memcpy(pixel(m,u,v),pixel(x,i,j),4);
 }
 return (uintptr_t)m;
}
// Bilinear sample at a position in pixels. Colors are weighted by alpha, so a
// transparent neighbor does not stain the border.
static void bilinear(const Image*m,double x,double y,unsigned char*out){
 double fx=floor(x),fy=floor(y),u=x-fx,v=y-fy,s[4]={0};int64_t i=(int64_t)fx,j=(int64_t)fy;
 const unsigned char*p[]={pixel_edge(m,i,j),pixel_edge(m,i+1,j),pixel_edge(m,i,j+1),pixel_edge(m,i+1,j+1)};
 double w[]={(1-u)*(1-v),u*(1-v),(1-u)*v,u*v};
 for(int q=0;q<4;q++){double k=w[q]*p[q][3];s[3]+=k;for(int c=0;c<3;c++)s[c]+=k*p[q][c];}
 for(int c=0;c<3;c++)out[c]=s[3]>0?byte_of(s[c]/s[3]):0;
 out[3]=byte_of(s[3]);
}
LIB(image_resize){
 Image*x=image_get(A(0)),*m=image_new(INT(1),INT(2));double sx=(double)x->w/m->w,sy=(double)x->h/m->h;
 for(uint32_t j=0;j<m->h;j++)for(uint32_t i=0;i<m->w;i++){
  if(sx<=1&&sy<=1){bilinear(x,(i+0.5)*sx-0.5,(j+0.5)*sy-0.5,pixel(m,i,j));continue;}
  // A reduction averages the area that each pixel covers.
  double s[4]={0},area=0,l=i*sx,t=j*sy,r=fmin(x->w,l+sx),b=fmin(x->h,t+sy);
  for(int64_t v=(int64_t)t;v<b;v++)for(int64_t u=(int64_t)l;u<r;u++){
   double k=(fmin(r,(double)u+1)-fmax(l,(double)u))*(fmin(b,(double)v+1)-fmax(t,(double)v));const unsigned char*p=pixel_edge(x,u,v);
   area+=k;k*=p[3];s[3]+=k;for(int c=0;c<3;c++)s[c]+=k*p[c];
  }
  unsigned char*p=pixel(m,i,j);
  for(int c=0;c<3;c++)p[c]=s[3]>0?byte_of(s[c]/s[3]):0;
  p[3]=byte_of(s[3]/area);
 }
 return (uintptr_t)m;
}
LIB(image_nearest){Image*x=image_get(A(0)),*m=image_new(INT(1),INT(2));for(uint32_t j=0;j<m->h;j++)for(uint32_t i=0;i<m->w;i++)memcpy(pixel(m,i,j),pixel(x,(2*(int64_t)i+1)*x->w/(2*(int64_t)m->w),(2*(int64_t)j+1)*x->h/(2*(int64_t)m->h)),4);return (uintptr_t)m;}
// Clockwise around the center, keeping the size. Outside there is the given color.
LIB(image_turn){
 Image*x=image_get(A(0)),*m=image_new(x->w,x->h);double t=finite_arg(DBL(1),"AKPIXEL"),c=cos(t),s=sin(t),cx=(x->w-1)/2.0,cy=(x->h-1)/2.0;
 for(uint32_t j=0;j<m->h;j++)for(uint32_t i=0;i<m->w;i++){
  double u=(i-cx)*c+(j-cy)*s+cx,v=(j-cy)*c-(i-cx)*s+cy;
  if(u<-0.5||v<-0.5||u>x->w-0.5||v>x->h-0.5)color_put(pixel(m,i,j),A(2));else bilinear(x,u,v,pixel(m,i,j));
 }
 return (uintptr_t)m;
}
static Image*kernel(const Image*x,const double*k,int w,int h){ // the alpha does not change
 Image*m=image_new(x->w,x->h);
 for(int64_t j=0;j<x->h;j++)for(int64_t i=0;i<x->w;i++){
  double s[3]={0};
  for(int v=0;v<h;v++)for(int u=0;u<w;u++){const unsigned char*p=pixel_edge(x,i+u-w/2,j+v-h/2);for(int c=0;c<3;c++)s[c]+=k[v*w+u]*p[c];}
  unsigned char*p=pixel(m,i,j);
  for(int c=0;c<3;c++)p[c]=byte_of(s[c]);
  p[3]=pixel(x,i,j)[3];
 }
 return m;
}
LIB(image_filter){
 Mat*k=finite_mat(A(1),"AKPIXEL");
 if(k->r%2==0||k->c%2==0||k->r>63||k->c>63)fail("AKPIXEL: nucleo com dimensoes impares ate 63 obrigatorio");
 double*v=memory(k->r*k->c*sizeof*v);for(size_t i=0;i<k->r*k->c;i++)v[i]=vg(k,i);
 Image*m=kernel(image_get(A(0)),v,(int)k->c,(int)k->r);free(v);
 return (uintptr_t)m;
}
LIB(image_blur){
 double sigma=finite_arg(DBL(1),"AKPIXEL"),k[63],s=0;
 if(!(sigma>0&&sigma<=10))fail("AKPIXEL: desvio do desfoque entre 0 e 10");
 int r=(int)ceil(3*sigma),n=2*r+1;
 for(int i=0;i<n;i++)s+=k[i]=exp(-(i-r)*(i-r)/(2*sigma*sigma));
 for(int i=0;i<n;i++)k[i]/=s;
 return (uintptr_t)kernel(kernel(image_get(A(0)),k,n,1),k,1,n);
}
LIB(image_sharpen){static const double k[]={0,-1,0,-1,5,-1,0,-1,0};return (uintptr_t)kernel(image_get(A(0)),k,3,3);}
LIB(image_edges){
 Image*x=image_get(A(0)),*m=image_new(x->w,x->h);
 for(int64_t j=0;j<x->h;j++)for(int64_t i=0;i<x->w;i++){
  double g[9];for(int q=0;q<9;q++)g[q]=luma(pixel_edge(x,i+q%3-1,j+q/3-1));
  unsigned char*p=pixel(m,i,j);
  p[0]=p[1]=p[2]=byte_of(hypot(g[2]+2*g[5]+g[8]-g[0]-2*g[3]-g[6],g[6]+2*g[7]+g[8]-g[0]-2*g[1]-g[2]));p[3]=pixel(x,i,j)[3];
 }
 return (uintptr_t)m;
}
LIB(image_matrix){Image*x=image_get(A(0));if(A(1)>3)fail("AKPIXEL: canal entre 0 e 3");Mat*m=mat_new(x->h,x->w);for(size_t i=0,n=(size_t)x->w*x->h;i<n;i++)vs(m,i,x->p[4*i+A(1)]);return mh(m);}
LIB(image_from_matrix){Mat*x=finite_mat(A(0),"AKPIXEL");Image*m=image_new((int64_t)x->c,(int64_t)x->r);for(size_t i=0,n=x->r*x->c;i<n;i++){unsigned char*p=m->p+4*i;p[0]=p[1]=p[2]=byte_of(vg(x,i));p[3]=255;}return (uintptr_t)m;}
