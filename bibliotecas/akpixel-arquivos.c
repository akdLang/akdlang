/* AKPIXEL files. PNG through libpng and JPEG through libjpeg-turbo; PPM, PGM and
   BMP without compression are read and written here. */
typedef struct { void*opaque; uint32_t version,width,height,format,flags,colormap_entries,warning_or_error; char message[64]; } PngImage;
_Static_assert(sizeof(PngImage)==104&&offsetof(PngImage,message)==36,"png_image");
static int(*png_image_begin_read_from_memory)(PngImage*,const void*,size_t);
static int(*png_image_finish_read)(PngImage*,const void*,void*,int32_t,void*);
static void(*png_image_free)(PngImage*);
static int(*png_image_write_to_memory)(PngImage*,void*,size_t*,int,const void*,int32_t,const void*);
static void*(*tjInitDecompress)(void);
static void*(*tjInitCompress)(void);
static int(*tjDecompressHeader3)(void*,const unsigned char*,unsigned long,int*,int*,int*,int*);
static int(*tjDecompress2)(void*,const unsigned char*,unsigned long,unsigned char*,int,int,int,int,int);
static int(*tjCompress2)(void*,const unsigned char*,int,int,int,int,unsigned char**,unsigned long*,int,int,int);
static char*(*tjGetErrorStr2)(void*);
static void(*tjFree)(unsigned char*);
static int(*tjDestroy)(void*);
static Component png={.names="libpng16.so.16",.package="libpng16-16t64"};
static Component jpeg={.names="libturbojpeg.so.0",.package="libturbojpeg"};
static int image_fail(const char*why){lib_error(&image_error,"%s",tr(why));return 0;}
static int png_load(void){
 static const Import imports[]={NEED(png_image_begin_read_from_memory),NEED(png_image_finish_read),NEED(png_image_free),NEED(png_image_write_to_memory)};
 return LOAD(png,imports)||image_fail(png.problem);
}
static int jpeg_load(void){
 static const Import imports[]={NEED(tjInitDecompress),NEED(tjInitCompress),NEED(tjDecompressHeader3),NEED(tjDecompress2),NEED(tjCompress2),NEED(tjGetErrorStr2),NEED(tjFree),NEED(tjDestroy)};
 return LOAD(jpeg,imports)||image_fail(jpeg.problem);
}
static Image*image_sized(int64_t w,int64_t h){if(!image_fits(w,h)){image_fail("dimensoes de imagem fora dos limites");return NULL;}return image_new(w,h);}
static Image*read_png(const unsigned char*p,size_t n){
 PngImage x={.version=1};Image*m=NULL;
 if(!png_load())return NULL;
 if(!png_image_begin_read_from_memory(&x,p,n)){image_fail(x.message);return NULL;}
 x.format=3; // RGBA
 m=image_sized(x.width,x.height);
 if(m&&!png_image_finish_read(&x,NULL,m->p,0,NULL)){image_fail(x.message);m=NULL;}
 png_image_free(&x);
 return m;
}
static Image*read_jpeg(const unsigned char*p,size_t n){
 if(!jpeg_load())return NULL;
 void*t=tjInitDecompress();int w=0,h=0,sub,space;Image*m=NULL;
 if(!t)fail("memoria insuficiente");
 if(tjDecompressHeader3(t,p,n,&w,&h,&sub,&space))image_fail(tjGetErrorStr2(t));
 else if((m=image_sized(w,h))&&tjDecompress2(t,p,n,m->p,w,0,h,7,0)){image_fail(tjGetErrorStr2(t));m=NULL;}
 tjDestroy(t);
 return m;
}
static int pnm_number(const unsigned char*p,size_t n,size_t*at){
 int v=0,digits=0;
 for(;*at<n&&(isspace(p[*at])||p[*at]=='#');++*at)if(p[*at]=='#')while(*at<n&&p[*at]!='\n')++*at;
 for(;*at<n&&isdigit(p[*at])&&digits<7;++*at,digits++)v=v*10+p[*at]-'0';
 return digits?v:-1;
}
static Image*read_pnm(const unsigned char*p,size_t n){
 size_t at=2,k=p[1]=='6'?3:1;int w=pnm_number(p,n,&at),h=pnm_number(p,n,&at),most=pnm_number(p,n,&at);
 if(w<1||h<1||most!=255||at>=n||!isspace(p[at])){image_fail("cabecalho PPM ou PGM invalido, ou canal diferente de 8 bits");return NULL;}
 at++;
 Image*m=image_sized(w,h);
 if(!m)return NULL;
 size_t size=(size_t)w*(size_t)h;
 if(n-at<size*k){image_fail("arquivo PPM ou PGM incompleto");return NULL;}
 for(size_t i=0;i<size;i++){for(size_t c=0;c<3;c++)m->p[4*i+c]=p[at+i*k+(k==3?c:0)];m->p[4*i+3]=255;}
 return m;
}
static uint32_t little(const unsigned char*p,int n){uint32_t v=0;while(n--)v=v<<8|p[n];return v;}
static Image*read_bmp(const unsigned char*p,size_t n){
 if(n<54||little(p+14,4)<40){image_fail("cabecalho BMP invalido");return NULL;}
 uint32_t at=little(p+10,4),depth=little(p+28,2),packed=little(p+30,4);int32_t w=(int32_t)little(p+18,4),h=(int32_t)little(p+22,4);
 if((depth!=24&&depth!=32)||packed||h==INT32_MIN){image_fail("somente BMP de 24 ou 32 bits sem compressao");return NULL;}
 int down=h<0;if(down)h=-h;
 Image*m=image_sized(w,h);
 if(!m)return NULL;
 size_t row=((size_t)w*depth/8+3)/4*4;
 if(at>n||(n-at)/row<(size_t)h){image_fail("arquivo BMP incompleto");return NULL;}
 for(int32_t y=0;y<h;y++){const unsigned char*s=p+at+row*(size_t)(down?y:h-1-y);for(int32_t x=0;x<w;x++,s+=depth/8){unsigned char*q=pixel(m,x,y);q[0]=s[2];q[1]=s[1];q[2]=s[0];q[3]=255;}}
 return m;
}
LIB(image_load){
 size_t n;unsigned char*p=(unsigned char*)read_all(STR(0),OBJECT_LIMIT,&n);Image*m=NULL;
 if(!p){lib_error(&image_error,"%s: %s",STR(0),strerror(errno));return 0;}
 if(n>8&&!memcmp(p,"\x89PNG\r\n\x1a\n",8))m=read_png(p,n);
 else if(n>3&&p[0]==0xff&&p[1]==0xd8)m=read_jpeg(p,n);
 else if(n>2&&p[0]=='P'&&(p[1]=='6'||p[1]=='5'))m=read_pnm(p,n);
 else if(n>2&&p[0]=='B'&&p[1]=='M')m=read_bmp(p,n);
 else image_fail("formato nao reconhecido: use PNG, JPEG, BMP, PPM ou PGM");
 free(p);
 return (uintptr_t)m;
}
static int save_png(const Image*m,const char*path){
 if(!png_load())return 0;
 PngImage x={.version=1,.width=m->w,.height=m->h,.format=3};size_t n=0;
 if(!png_image_write_to_memory(&x,NULL,&n,0,m->p,0,NULL))return image_fail(x.message);
 void*b=memory(n);
 int ok=png_image_write_to_memory(&x,b,&n,0,m->p,0,NULL)||image_fail(x.message);
 if(ok&&!write_all(path,b,n)){lib_error(&image_error,"%s: %s",path,strerror(errno));ok=0;}
 free(b);
 return ok;
}
static int save_jpeg(const Image*m,const char*path){
 if(!jpeg_load())return 0;
 void*t=tjInitCompress();unsigned char*b=NULL;unsigned long n=0;
 if(!t)fail("memoria insuficiente");
 int ok=!tjCompress2(t,m->p,(int)m->w,0,(int)m->h,7,&b,&n,0,92,0)||image_fail(tjGetErrorStr2(t)); // 4:4:4, quality 92
 if(ok&&!write_all(path,b,n)){lib_error(&image_error,"%s: %s",path,strerror(errno));ok=0;}
 if(b)tjFree(b);
 tjDestroy(t);
 return ok;
}
static void put_little(unsigned char*p,uint32_t v,int n){for(;n--;v>>=8)*p++=(unsigned char)v;}
// The extension chooses the format. JPEG, BMP and PPM do not keep the alpha.
LIB(image_save){
 Image*m=image_get(A(0));const char*path=STR(1),*dot=strrchr(path,'.');char head[64]={0};size_t k,size=(size_t)m->w*m->h;
 if(dot&&!strcasecmp(dot,".png"))return (uint64_t)save_png(m,path);
 if(dot&&(!strcasecmp(dot,".jpg")||!strcasecmp(dot,".jpeg")))return (uint64_t)save_jpeg(m,path);
 unsigned char*b;
 if(dot&&!strcasecmp(dot,".ppm")){
  size_t at=(size_t)snprintf(head,sizeof head,"P6\n%u %u\n255\n",m->w,m->h);k=at+3*size;b=memory(k);memcpy(b,head,at);
  for(size_t i=0;i<size;i++)memcpy(b+at+3*i,m->p+4*i,3);
 }else if(dot&&!strcasecmp(dot,".bmp")){
  size_t row=((size_t)m->w*3+3)/4*4;k=54+row*m->h;b=calloc(k,1);
  if(!b)fail("memoria insuficiente");
  b[0]='B';b[1]='M';put_little(b+2,(uint32_t)k,4);put_little(b+10,54,4);put_little(b+14,40,4);put_little(b+18,m->w,4);put_little(b+22,m->h,4);put_little(b+26,1,2);put_little(b+28,24,2);put_little(b+34,(uint32_t)(k-54),4);
  for(uint32_t y=0;y<m->h;y++)for(uint32_t x=0;x<m->w;x++){const unsigned char*p=pixel(m,x,y);unsigned char*q=b+54+row*(m->h-1-y)+3*x;q[0]=p[2];q[1]=p[1];q[2]=p[0];}
 }else return (uint64_t)image_fail("extensao nao reconhecida: use .png, .jpg, .bmp ou .ppm");
 int ok=write_all(path,b,k);
 if(!ok)lib_error(&image_error,"%s: %s",path,strerror(errno));
 free(b);
 return (uint64_t)ok;
}
