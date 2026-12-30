/* AKMAG: number theory and combinatorics with BigInt. The results are exact or
   the program stops. Whatever grows is limited to BIG_BITS while it grows, so
   that a large argument costs neither memory nor time. */
#define BIG(i) (big(A(i))->z)
static uint64_t big_natural(int64_t n,uint64_t most,const char*name){
 if(n<0)failf("%s requer numero nao negativo",name);
 if((uint64_t)n>most)fail("limite de precisao AKMAG excedido");
 return (uint64_t)n;
}
// The last terms with at most BIG_BITS bits.
#define FIBONACCI_MAX 23601
#define CATALAN_MAX 8202
LIB(big_fibonacci){
 uint64_t n=big_natural(INT(0),FIBONACCI_MAX,"Fcc_BIGFIBONACCI");
 AkBig*p=bnew();mpz_fib_ui(p->z,n);return bdone(p);
}
LIB(big_catalan){
 uint64_t n=big_natural(INT(0),CATALAN_MAX,"Fcc_BIGCATALAN");
 AkBig*p=bnew();mpz_bin_uiui(p->z,2*n,n);mpz_divexact_ui(p->z,p->z,n+1);return bdone(p);
}
LIB(big_lcm){
 mpz_srcptr x=BIG(0),y=BIG(1);
 AkBig*p=bnew();
 if(!mpz_sgn(x)||!mpz_sgn(y))return bdone(p);
 mpz_gcd(p->z,x,y);mpz_divexact(p->z,x,p->z);
 // A product has the sum of the bits of its factors, or one less.
 if(mpz_sizeinbase(p->z,2)+mpz_sizeinbase(y,2)-1>BIG_BITS)fail("limite de precisao AKMAG excedido");
 mpz_mul(p->z,p->z,y);mpz_abs(p->z,p->z);return bdone(p);
}
/* 0 composite, 1 probable prime, 2 proven prime. Up to 64 bits the test of
   AKMATH is a proof. Above, GMP does the Baillie-PSW test and one more round of
   Miller-Rabin with a pseudorandom base, the same for the
   same number: 0 is always certain. */
LIB(big_isprime){
 mpz_srcptr n=BIG(0);
 if(mpz_sgn(n)<=0)return 0;
 if(mpz_fits_ulong_p(n))return int_prime(mpz_get_ui(n))?2:0;
 return mpz_probab_prime_p(n,25)?1:0;
}
LIB(big_nextprime){AkBig*p=bnew();mpz_nextprime(p->z,BIG(0));return bdone(p);}
// Not in constant time: the duration depends on the exponent.
LIB(big_modpow){
 mpz_srcptr base=BIG(0),e=BIG(1),m=BIG(2);
 if(mpz_sgn(e)<0||mpz_sgn(m)<=0)fail("Fcc_BIGMODPOW requer expoente nao negativo e modulo maior que zero");
 AkBig*p=bnew();mpz_powm(p->z,base,e,m);return bdone(p);
}
LIB(big_modinv){
 mpz_srcptr n=BIG(0),m=BIG(1);
 if(mpz_cmp_ui(m,1)<=0)fail("Fcc_BIGMODINV requer modulo maior que 1");
 AkBig*p=bnew();
 if(!mpz_invert(p->z,n,m))fail("Fcc_BIGMODINV requer numeros primos entre si");
 return bdone(p);
}
LIB(big_sqrt){
 mpz_srcptr n=BIG(0);
 if(mpz_sgn(n)<0)failf("%s requer numero nao negativo","Fcc_BIGSQRT");
 AkBig*p=bnew();mpz_sqrt(p->z,n);return bdone(p);
}
/* Each step at least doubles the value, except the last one of a permutation,
   so there are at most BIG_BITS steps, whatever the arguments. */
LIB(big_permutation){
 int64_t n=INT(0),k=INT(1);
 if(k<0||k>n)fail("combinatoria requer 0 <= k <= n");
 AkBig*p=bnew();mpz_set_ui(p->z,1);
 for(int64_t i=0;i<k;i++){mpz_mul_ui(p->z,p->z,(uint64_t)(n-i));zlimit(p->z);}
 return bdone(p);
}
LIB(big_combination){
 int64_t n=INT(0),k=INT(1);
 if(k<0||k>n)fail("combinatoria requer 0 <= k <= n");
 if(k>n-k)k=n-k;
 AkBig*p=bnew();mpz_set_ui(p->z,1);
 // After step i the value is the combination of n-k+i and i, an integer.
 for(int64_t i=1;i<=k;i++){mpz_mul_ui(p->z,p->z,(uint64_t)(n-k+i));mpz_divexact_ui(p->z,p->z,(uint64_t)i);zlimit(p->z);}
 return bdone(p);
}
#undef BIG
