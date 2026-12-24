/* AKFFT: discrete Fourier transform of any size. A spectrum is a Matrix with one
   row per frequency and two columns, real and imaginary. A Matrix holds up to 8192
   elements, so a spectrum has up to 4096 rows. */
#define FFT_LIMIT 4096
typedef struct { double re,im; } Cx;
static Cx cx_mul(Cx x,Cx y){return (Cx){x.re*y.re-x.im*y.im,x.re*y.im+x.im*y.re};}
static Cx turn_of(uint64_t k,uint64_t n){ // exp(-2 pi i k / n), exact at the axes
 k%=n;
 if(4*k%n==0){static const Cx axis[]={{1,0},{0,-1},{-1,0},{0,1}};return axis[4*k/n];}
 double t=2*PI_*((double)k/(double)n);
 return (Cx){cos(t),-sin(t)};
}
static void radix2(Cx*x,size_t n){
 for(size_t i=1,j=0;i<n;i++){size_t bit=n>>1;for(;j&bit;bit>>=1)j^=bit;j^=bit;if(i<j){Cx t=x[i];x[i]=x[j];x[j]=t;}}
 Cx*w=memory((n/2+1)*sizeof*w);
 for(size_t i=0;i<n/2;i++)w[i]=turn_of(i,n);
 for(size_t m=2;m<=n;m*=2)for(size_t at=0;at<n;at+=m)for(size_t k=0;k<m/2;k++){
  Cx u=x[at+k],v=cx_mul(w[k*(n/m)],x[at+k+m/2]);
  x[at+k]=(Cx){u.re+v.re,u.im+v.im};x[at+k+m/2]=(Cx){u.re-v.re,u.im-v.im};
 }
 free(w);
}
static void conjugate(Cx*x,size_t n,double scale){for(size_t i=0;i<n;i++){x[i].re*=scale;x[i].im*=-scale;}}
// Bluestein turns any size into a convolution whose size is a power of two.
static void fft(Cx*x,size_t n){
 if(!(n&(n-1))){radix2(x,n);return;}
 size_t m=1;while(m<2*n-1)m*=2;
 Cx*w=memory(n*sizeof*w),*p=calloc(m,sizeof*p),*q=calloc(m,sizeof*q);
 if(!p||!q)fail("memoria insuficiente");
 for(uint64_t i=0;i<n;i++){w[i]=turn_of(i*i%(2*n),2*n);p[i]=cx_mul(x[i],w[i]);}
 q[0]=(Cx){1,0};
 for(size_t i=1;i<n;i++)q[i]=q[m-i]=(Cx){w[i].re,-w[i].im};
 radix2(p,m);radix2(q,m);
 for(size_t i=0;i<m;i++)p[i]=cx_mul(p[i],q[i]);
 conjugate(p,m,1);radix2(p,m);conjugate(p,m,1/(double)m);
 for(size_t i=0;i<n;i++)x[i]=cx_mul(p[i],w[i]);
 free(w);free(p);free(q);
}
static Cx*fft_input(uint64_t h,size_t*n,int cols){
 Mat*m=finite_mat(h,"AKFFT");
 if((int)m->c!=cols)fail(cols==1?"AKFFT: Vector obrigatorio":"AKFFT: espectro requer Matrix de duas colunas");
 if(m->r>FFT_LIMIT)fail("AKFFT: limite de 4096 amostras excedido");
 Cx*x=memory(m->r*sizeof*x);*n=m->r;
 for(size_t i=0;i<m->r;i++)x[i]=cols==1?(Cx){vg(m,i),0}:(Cx){vg(m,2*i),vg(m,2*i+1)};
 return x;
}
static uint64_t fft_output(Cx*x,size_t n){
 Mat*m=mat_new(n,2);
 for(size_t i=0;i<n;i++){vs(m,2*i,x[i].re);vs(m,2*i+1,x[i].im);}
 free(x);
 return finite_out(m,"AKFFT");
}
LIB(fft_real){size_t n;Cx*x=fft_input(A(0),&n,1);fft(x,n);return fft_output(x,n);}
LIB(fft_complex){size_t n;Cx*x=fft_input(A(0),&n,2);fft(x,n);return fft_output(x,n);}
LIB(fft_inverse){size_t n;Cx*x=fft_input(A(0),&n,2);conjugate(x,n,1);fft(x,n);conjugate(x,n,1/(double)n);return fft_output(x,n);}
LIB(fft_inverse_real){
 size_t n;Cx*x=fft_input(A(0),&n,2);double most=0,odd=0;
 for(size_t i=0;i<n;i++){size_t j=(n-i)%n;most=fmax(most,hypot(x[i].re,x[i].im));odd=fmax(odd,hypot(x[i].re-x[j].re,x[i].im+x[j].im));}
 if(odd>1e-9*most)fail("AKFFT: o espectro nao e de um sinal real; use Fcc_IFFT");
 conjugate(x,n,1);fft(x,n);
 Mat*m=vec_new(n);for(size_t i=0;i<n;i++)vs(m,i,x[i].re/(double)n);
 free(x);
 return finite_out(m,"AKFFT");
}
// The definition, for comparison.
LIB(fft_direct){
 size_t n;Cx*x=fft_input(A(0),&n,1);
 Cx*y=memory(n*sizeof*y);
 for(size_t k=0;k<n;k++){long double re=0,im=0;for(size_t i=0;i<n;i++){Cx w=turn_of((uint64_t)k*i,n);re+=(long double)x[i].re*w.re;im+=(long double)x[i].re*w.im;}y[k]=(Cx){(double)re,(double)im};}
 free(x);
 return fft_output(y,n);
}
static uint64_t spectrum(uint64_t h,int kind){
 size_t n;Cx*x=fft_input(h,&n,2);Mat*m=vec_new(n);
 for(size_t i=0;i<n;i++)vs(m,i,kind==0?hypot(x[i].re,x[i].im):kind==1?atan2(x[i].im,x[i].re):(x[i].re*x[i].re+x[i].im*x[i].im)/(double)n);
 free(x);
 return finite_out(m,"AKFFT");
}
LIB(fft_magnitude){return spectrum(A(0),0);}
LIB(fft_phase){return spectrum(A(0),1);}
LIB(fft_power){return spectrum(A(0),2);}
LIB(fft_frequencies){
 double rate=finite_arg(DBL(1),"AKFFT");uint64_t n=A(0);
 if(!n||n>FFT_LIMIT||!(rate>0))fail("AKFFT: quantidade ou taxa de amostragem invalida");
 Mat*m=vec_new(n);
 for(uint64_t i=0;i<n;i++)vs(m,i,((double)i-(i>=(n+1)/2?(double)n:0))*(rate/(double)n));
 return finite_out(m,"AKFFT");
}
LIB(fft_shift){Mat*x=mat(A(0)),*m=mat_new(x->r,x->c);for(size_t i=0;i<x->r;i++)for(size_t j=0;j<x->c;j++)m->v[(i+x->r/2)%x->r*x->c+j]=x->v[i*x->c+j];return mh(m);}
static Mat*spectrum_row(uint64_t h,uint64_t i){Mat*m=mat(h);if(m->c!=2)fail("AKFFT: espectro requer Matrix de duas colunas");if(i>=m->r)fail("AKFFT: frequencia fora do espectro");return m;}
LIB(fft_bin){Mat*m=spectrum_row(A(0),A(1));return cxnew(CMPLX(vg(m,2*A(1)),vg(m,2*A(1)+1)));}
LIB(fft_set_bin){Mat*m=spectrum_row(A(0),A(1));m->v[2*A(1)]=bits(creal(cx(A(2))->z));m->v[2*A(1)+1]=bits(cimag(cx(A(2))->z));return 0;}
