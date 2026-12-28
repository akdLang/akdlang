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
