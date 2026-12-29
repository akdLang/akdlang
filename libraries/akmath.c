/* AKMATH: the functions added after the ones that ak_math holds. Like those,
   they return NaN outside the domain and accept infinities. */
// The Double nearest to the text of FMTFIXED, so that number and text agree.
LIB(math_round){
 double x=DBL(0);int k=decimals(A(1));
 if(!isfinite(x))return bits(x);
 char*p=fixed(x,(uint64_t)k);x=strtod(p,NULL);free(p);
 return bits(x);
}
LIB(math_asin){return bits(asin(DBL(0)));}
LIB(math_acos){return bits(acos(DBL(0)));}
LIB(math_atan){return bits(atan(DBL(0)));}
LIB(math_atan2){return bits(atan2(DBL(0),DBL(1)));}
LIB(math_log2){return bits(log2(DBL(0)));}
LIB(math_log1p){return bits(log1p(DBL(0)));}
LIB(math_expm1){return bits(expm1(DBL(0)));}
LIB(math_trunc){return bits(trunc(DBL(0)));}
LIB(math_hypot){return bits(hypot(DBL(0),DBL(1)));}
LIB(math_sinh){return bits(sinh(DBL(0)));}
LIB(math_cosh){return bits(cosh(DBL(0)));}
LIB(math_tanh){return bits(tanh(DBL(0)));}
LIB(math_asinh){return bits(asinh(DBL(0)));}
LIB(math_acosh){return bits(acosh(DBL(0)));}
LIB(math_atanh){return bits(atanh(DBL(0)));}
LIB(math_isinf){return isinf(DBL(0))!=0;}
LIB(math_frac){double x=DBL(0);return bits(x-trunc(x));}
// The other results are Double and can say NaN. An Int cannot.
LIB(math_sign){
 double x=DBL(0);
 if(isnan(x))fail("Fcc_SIGN nao aceita NaN");
 return (uint64_t)(int64_t)((x>0)-(x<0));
}
// The extended precision makes the roots of exact powers exact.
LIB(math_cbrt){return bits((double)cbrtl(DBL(0)));}
LIB(math_nroot){
 double x=DBL(0);int64_t n=INT(1);
 if(n<1||isnan(x)||(x<0&&n%2==0))return bits(NAN);
 if(n==1||x==0||isinf(x))return bits(x);
 long double size=fabsl((long double)x),r=powl(size,1.0L/n);
 r-=(r-size/powl(r,n-1))/n; // one step of Newton removes the rounding of 1/n
 return bits((double)(x<0?-r:r));
}
LIB(math_logbase){
 double x=DBL(0),b=DBL(1);
 if(!(b>0)||b==1||isinf(b))return bits(NAN);
 return bits((double)(logl(x)/logl(b)));
}
