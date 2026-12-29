/* AKMATH: special functions. Like the elementary ones, they return NaN outside
   the domain and infinity when the result tends to it or does not fit. The
   calculation in extended precision leaves only the rounding to Double. */
LIB(math_gamma){
 double x=DBL(0);
 // Zero and the negative integers are poles, with another sign on each side.
 if(x==0||(x<0&&x==floor(x)))return bits(NAN);
 return bits((double)tgammal(x));
}
LIB(math_lgamma){return bits((double)lgammal(DBL(0)));}
LIB(math_erf){return bits((double)erfl(DBL(0)));}
LIB(math_erfc){return bits((double)erfcl(DBL(0)));}
/* What Stirling's formula leaves out of the logarithm of gamma. From 16 on, the
   first term left out is below 1e-19. */
static long double stirling_rest(long double x){
 long double y=1/(x*x);
 return (1.L/12-y*(1.L/360-y*(1.L/1260-y*(1.L/1680-y*(1.L/1188-y*(691.L/360360-y/156))))))/x;
}
/* The difference of three logarithms of gamma loses the digits when they are
   large. Here the large parts cancel before the calculation. */
LIB(math_beta){
 double x=DBL(0),y=DBL(1);
 if(!(x>=0&&y>=0))return bits(NAN);
 long double p=fmin(x,y),q=fmax(x,y);
 if(p==0)return bits(isinf(q)?NAN:INFINITY);
 if(isinf(q))return bits(0);
 if(q<16)return bits((double)(tgammal(p)/tgammal(p+q)*tgammal(q)));
 long double h=p/(p+q),rest=stirling_rest(q)-stirling_rest(p+q);
 if(p<16)return bits((double)(tgammal(p)*expl(rest+p-p*logl(p+q)+(q-0.5L)*log1pl(-h))));
 return bits((double)(sqrtl(6.283185307179586476925286766559L/q)*expl(rest+stirling_rest(p)+(p-0.5L)*logl(h)+q*log1pl(-h))));
}
// The time grows with the order, up to a few milliseconds at the limit.
#define BESSEL_ORDER 1000000
LIB(math_besselj){
 int64_t n=INT(0);
 if(n<0||n>BESSEL_ORDER)return bits(NAN);
 return bits((double)jnl((int)n,DBL(1)));
}
LIB(math_bessely){
 int64_t n=INT(0);double x=DBL(1);
 if(n<0||n>BESSEL_ORDER||!(x>=0))return bits(NAN);
 if(x==0)return bits(-INFINITY);
 return bits((double)ynl((int)n,x));
}
/* Euler-Maclaurin: the first 15 terms, the integral of the others and ten
   corrections, B(2k)/(2k)! times the derivatives. */
LIB(math_zeta){
 static const long double factor[]={1.L/12,-1.L/720,1.L/30240,-1.L/1209600,1.L/47900160,-691.L/1307674368000,1.L/74724249600,-3617.L/10670622842880000,43867.L/5109094217170944000,-174611.L/802857662698291200000.L};
 double x=DBL(0);
 if(!(x>=1))return bits(NAN);
 if(x==1)return bits(INFINITY);
 if(x>64)return bits(1); // what is missing is less than half of the last digit
 const long double s=x,n=16,power=powl(n,-s);
 long double sum=0,term=s*power/n;
 for(int k=0;k<10;k++){sum+=factor[k]*term;term*=(s+2*k+1)*(s+2*k+2)/(n*n);}
 sum+=power/2;
 for(int k=15;k>1;k--)sum+=powl(k,-s);
 return bits((double)(sum+1+power*n/(s-1)));
}
/* Principal branch: w with w*exp(w)=x. Its derivative is infinite at -1/e,
   where a series in the distance to that point takes the place of the
   iterations. */
LIB(math_lambertw){
 double x=DBL(0);
 const double branch=-0.36787944117144233; // the Double nearest to -1/e, slightly below it
 if(x==branch)return bits(-1);
 if(!(x>branch))return bits(NAN);
 if(x==0||isinf(x))return bits(x);
 if(x<-0.25){
  // e*x+1 with e in two parts, without loss in the subtraction
  const long double e=2.718281828459045235360287471352662498L,e_rest=-6.788063664127784117170386e-20L;
  long double p=sqrtl(2*(fmal(e,x,1)+e_rest*x));
  long double w=-1+p*(1+p*(-1.L/3+p*(11.L/72+p*(-43.L/540+p*(769.L/17280+p*(-221.L/8505+p*(680863.L/43545600)))))));
  if(p<0.01L)return bits((double)w);
  for(int i=0;i<4;i++){long double g=expl(w),f=w*g-x;w-=f/(g*(w+1)-(w+2)*f/(2*w+2));}
  return bits((double)w);
 }
 if(x<3){
  long double w=log1pl(x);
  if(x>-1e-20&&x<1e-20)return bits(x); // the next term is x*x
  for(int i=0;i<6;i++){long double g=expl(w),f=w*g-x;w-=f/(g*(w+1)-(w+2)*f/(2*w+2));}
  return bits((double)w);
 }
 long double size=logl(x),w=size-logl(size); // the root of w+ln(w)=ln(x), without overflow
 for(int i=0;i<6;i++)w-=(w+logl(w)-size)*w/(w+1);
 return bits((double)w);
}
