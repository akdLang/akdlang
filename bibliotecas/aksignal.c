/* AKSIGNAL: signals are Vectors of samples and rates are in samples per second. */
#define SIGNAL_LIMIT 8192 // of a Vector
static Mat*signal_in(uint64_t h){Mat*m=finite_mat(h,"AKSIGNAL");if(m->c!=1)fail("AKSIGNAL: Vector obrigatorio");return m;}
static uint64_t signal_size(uint64_t n){if(!n||n>SIGNAL_LIMIT)fail("AKSIGNAL: quantidade de amostras entre 1 e 8192");return n;}
static double signal_rate(double r){if(!(finite_arg(r,"AKSIGNAL")>0))fail("AKSIGNAL: taxa de amostragem positiva obrigatoria");return r;}
#define WAVE(name,expr) LIB(name){\
 uint64_t n=signal_size(A(0));double f=finite_arg(DBL(1),"AKSIGNAL"),rate=signal_rate(DBL(2)),amp=finite_arg(DBL(3),"AKSIGNAL");Mat*m=vec_new(n);\
 for(uint64_t i=0;i<n;i++){double t=(double)i*f/rate;t-=floor(t);vs(m,i,amp*(expr));}\
 return finite_out(m,"AKSIGNAL");}
WAVE(signal_sine,sin(2*PI_*t))
WAVE(signal_square,t<0.5?1:-1)
WAVE(signal_saw,2*t-1)
WAVE(signal_triangle,t<0.5?4*t-1:3-4*t)
LIB(signal_chirp){
 uint64_t n=signal_size(A(0));double f0=finite_arg(DBL(1),"AKSIGNAL"),f1=finite_arg(DBL(2),"AKSIGNAL"),rate=signal_rate(DBL(3)),end=(double)n/rate;Mat*m=vec_new(n);
 for(uint64_t i=0;i<n;i++){double t=(double)i/rate;vs(m,i,sin(2*PI_*(f0*t+(f1-f0)*t*t/(2*end))));}
 return finite_out(m,"AKSIGNAL");
}
LIB(signal_sample){
 double t0=finite_arg(DBL(1),"AKSIGNAL"),rate=signal_rate(DBL(2));uint64_t n=signal_size(A(3));Mat*m=vec_new(n);
 for(uint64_t i=0;i<n;i++){uint64_t t=bits(t0+(double)i/rate);vs(m,i,finite_arg(d(lib_call(A(0),&t,1)),"AKSIGNAL"));}
 return mh(m);
}
static double peak(const Mat*m){double p=0;for(size_t i=0;i<m->r;i++)p=fmax(p,fabs(vg(m,i)));return p;}
LIB(signal_peak){return bits(peak(signal_in(A(0))));}
LIB(signal_normalize){Mat*x=signal_in(A(0)),*m=vec_new(x->r);double p=peak(x);if(!p)fail("AKSIGNAL: sinal nulo nao pode ser normalizado");for(size_t i=0;i<x->r;i++)vs(m,i,vg(x,i)/p);return mh(m);}
LIB(signal_center){Mat*x=signal_in(A(0)),*m=vec_new(x->r);long double s=0;for(size_t i=0;i<x->r;i++)s+=vg(x,i);s/=x->r;for(size_t i=0;i<x->r;i++)vs(m,i,(double)(vg(x,i)-s));return finite_out(m,"AKSIGNAL");}
static long double energy(const Mat*m){long double s=0;for(size_t i=0;i<m->r;i++)s+=(long double)vg(m,i)*vg(m,i);return s;}
LIB(signal_energy){return finite_bits((double)energy(signal_in(A(0))),"AKSIGNAL");}
LIB(signal_rms){Mat*m=signal_in(A(0));return finite_bits((double)sqrtl(energy(m)/m->r),"AKSIGNAL");}
static Mat*convolve(const Mat*x,const Mat*y,int reverse){
 size_t n=x->r,k=y->r,size=n+k-1;
 if(size>SIGNAL_LIMIT)fail("AKSIGNAL: convolucao acima de 8192 amostras");
 Mat*m=vec_new(size);
 for(size_t i=0;i<size;i++){long double s=0;for(size_t j=i<n?0:i-n+1;j<k&&j<=i;j++)s+=(long double)vg(x,i-j)*vg(y,reverse?k-1-j:j);vs(m,i,(double)s);}
 return m;
}
LIB(signal_convolve){return finite_out(convolve(signal_in(A(0)),signal_in(A(1)),0),"AKSIGNAL");}
LIB(signal_correlate){return finite_out(convolve(signal_in(A(0)),signal_in(A(1)),1),"AKSIGNAL");}
LIB(signal_window){
 static const char*const names[]={"rect","hann","hamming","blackman"};uint64_t n=signal_size(A(1));int w=0;
 while(w<4&&strcmp(names[w],STR(0)))w++;
 if(w==4)fail("AKSIGNAL: janela rect, hann, hamming ou blackman");
 Mat*m=vec_new(n);
 for(uint64_t i=0;i<n;i++){double c=n>1?2*PI_*(double)i/(double)(n-1):PI_;vs(m,i,w==0?1:w==1?0.5-0.5*cos(c):w==2?0.54-0.46*cos(c):0.42-0.5*cos(c)+0.08*cos(2*c));}
 return mh(m);
}
// Windowed sinc (Hamming) with unit gain in the pass band.
static Mat*lowpass(uint64_t n,double cut,double rate){
 if(n<3||n>=SIGNAL_LIMIT||n%2==0)fail("AKSIGNAL: quantidade impar de coeficientes entre 3 e 8191");
 if(!(cut>0&&cut<rate/2))fail("AKSIGNAL: corte entre 0 e a metade da taxa de amostragem");
 Mat*m=vec_new(n);long double s=0;
 for(uint64_t i=0;i<n;i++){double k=(double)i-(double)(n-1)/2,v=(k?sin(2*PI_*cut/rate*k)/(PI_*k):2*cut/rate)*(0.54-0.46*cos(2*PI_*(double)i/(double)(n-1)));vs(m,i,v);s+=v;}
 for(uint64_t i=0;i<n;i++)vs(m,i,(double)(vg(m,i)/s));
 return m;
}
LIB(signal_fir_low){return mh(lowpass(A(0),finite_arg(DBL(1),"AKSIGNAL"),signal_rate(DBL(2))));}
LIB(signal_fir_high){Mat*m=lowpass(A(0),finite_arg(DBL(1),"AKSIGNAL"),signal_rate(DBL(2)));for(size_t i=0;i<m->r;i++)vs(m,i,(i==m->r/2)-vg(m,i));return mh(m);}
LIB(signal_fir_band){
 double rate=signal_rate(DBL(3));Mat*x=lowpass(A(0),finite_arg(DBL(1),"AKSIGNAL"),rate),*m=lowpass(A(0),finite_arg(DBL(2),"AKSIGNAL"),rate);
 if(!(DBL(1)<DBL(2)))fail("AKSIGNAL: faixa crescente obrigatoria");
 for(size_t i=0;i<m->r;i++)vs(m,i,vg(m,i)-vg(x,i));
 return mh(m);
}
// b and a as in y[n] = (b0 x[n] + b1 x[n-1] ... - a1 y[n-1] ...) / a0.
static uint64_t filter(const Mat*b,const Mat*a_,const Mat*x){
 size_t nb=b->r,na=a_?a_->r:1,n=nb>na?nb:na;double a0=a_?vg(a_,0):1;
 if(!a0)fail("AKSIGNAL: primeiro coeficiente A nulo");
 double*z=calloc(n+1,sizeof*z);if(!z)fail("memoria insuficiente");
 Mat*m=vec_new(x->r);
 for(size_t i=0;i<x->r;i++){
  double v=vg(x,i),y=(vg(b,0)*v+z[0])/a0;
  for(size_t j=1;j<n;j++)z[j-1]=z[j]+(j<nb?vg(b,j)*v:0)-(j<na?vg(a_,j)*y:0);
  vs(m,i,y);
 }
 free(z);
 return finite_out(m,"AKSIGNAL");
}
LIB(signal_fir){return filter(signal_in(A(0)),NULL,signal_in(A(1)));}
LIB(signal_iir){return filter(signal_in(A(0)),signal_in(A(1)),signal_in(A(2)));}
// Second-order sections (R. Bristow-Johnson): [b0, b1, b2] in the first row and [a0, a1, a2] in the second.
static uint64_t biquad(const uint64_t*a,int high){
 double f=finite_arg(DBL(0),"AKSIGNAL"),rate=signal_rate(DBL(1)),q=finite_arg(DBL(2),"AKSIGNAL");
 if(!(f>0&&f<rate/2))fail("AKSIGNAL: corte entre 0 e a metade da taxa de amostragem");
 if(!(q>0))fail("AKSIGNAL: fator Q positivo obrigatorio");
 double w=2*PI_*f/rate,c=cos(w),s=sin(w)/(2*q),k=high?(1+c)/2:(1-c)/2,v[]={k,high?-2*k:2*k,k,1+s,-2*c,1-s};
 Mat*m=mat_new(2,3);for(size_t i=0;i<6;i++)vs(m,i,v[i]/(1+s));
 return mh(m);
}
LIB(signal_biquad_low){return biquad(a,0);}
LIB(signal_biquad_high){return biquad(a,1);}
LIB(signal_biquad){
 Mat*m=finite_mat(A(0),"AKSIGNAL"),*b=vec_new(3),*c=vec_new(3);
 if(m->r!=2||m->c!=3)fail("AKSIGNAL: Matrix 2x3 de coeficientes obrigatoria");
 for(size_t i=0;i<3;i++){b->v[i]=m->v[i];c->v[i]=m->v[i+3];}
 return filter(b,c,signal_in(A(1)));
}
static size_t odd_size(uint64_t n){if(!n||n%2==0||n>=SIGNAL_LIMIT)fail("AKSIGNAL: janela impar entre 1 e 8191 obrigatoria");return n;}
// Centered windows, cut at the ends of the signal.
LIB(signal_average){
 Mat*x=signal_in(A(0)),*m=vec_new(x->r);size_t half=odd_size(A(1))/2,n=x->r;
 for(size_t i=0;i<n;i++){size_t lo=i<half?0:i-half,hi=i+half<n?i+half:n-1;long double s=0;for(size_t j=lo;j<=hi;j++)s+=vg(x,j);vs(m,i,(double)(s/(hi-lo+1)));}
 return finite_out(m,"AKSIGNAL");
}
static int double_compare(const void*x,const void*y){double p=*(const double*)x,q=*(const double*)y;return (p>q)-(p<q);}
LIB(signal_median){
 Mat*x=signal_in(A(0)),*m=vec_new(x->r);size_t half=odd_size(A(1))/2,n=x->r;double*w=memory((2*half+1)*sizeof*w);
 for(size_t i=0;i<n;i++){
  size_t lo=i<half?0:i-half,hi=i+half<n?i+half:n-1,k=hi-lo+1;
  for(size_t j=0;j<k;j++)w[j]=vg(x,lo+j);
  qsort(w,k,sizeof*w,double_compare);
  vs(m,i,k%2?w[k/2]:w[k/2-1]/2+w[k/2]/2);
 }
 free(w);
 return mh(m);
}
// Linear interpolation with the first and the last sample kept.
LIB(signal_resample){
 Mat*x=signal_in(A(0));uint64_t n=signal_size(A(1));Mat*m=vec_new(n);
 for(uint64_t i=0;i<n;i++){double p=n>1?(double)i*(double)(x->r-1)/(double)(n-1):0;size_t j=(size_t)p;double f=p-(double)j;vs(m,i,j+1<x->r?vg(x,j)*(1-f)+vg(x,j+1)*f:vg(x,x->r-1));}
 return mh(m);
}
LIB(signal_decimate){Mat*x=signal_in(A(0));uint64_t k=A(1);if(!k||k>x->r)fail("AKSIGNAL: fator entre 1 e o tamanho do sinal");size_t n=(x->r+k-1)/k;Mat*m=vec_new(n);for(size_t i=0;i<n;i++)m->v[i]=x->v[i*k];return mh(m);}
