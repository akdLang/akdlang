/* AKMATH: number theory with Int. The results are exact or the program stops:
   an Int has no value that means "outside the domain". */
static uint64_t int_size(int64_t x){return x<0?0-(uint64_t)x:(uint64_t)x;}
static uint64_t int_result(uint64_t x){if(x>INT64_MAX)fail("overflow Int");return x;}
static uint64_t int_positive(int64_t x,const char*name){if(x<1)failf("%s requer numero maior que zero",name);return (uint64_t)x;}
static uint64_t int_gcd(uint64_t x,uint64_t y){while(y){uint64_t r=x%y;x=y;y=r;}return x;}
static uint64_t int_sqrt(uint64_t n){
 uint64_t r=(uint64_t)sqrtl((long double)n);
 while((unsigned __int128)r*r>n)--r;
 while((unsigned __int128)(r+1)*(r+1)<=n)++r;
 return r;
}
static uint64_t mod_mul(uint64_t x,uint64_t y,uint64_t m){return (uint64_t)((unsigned __int128)x*y%m);}
static uint64_t mod_pow(uint64_t x,uint64_t e,uint64_t m){
 uint64_t r=1%m;
 for(x%=m;e;e>>=1){if(e&1)r=mod_mul(r,x,m);if(e>1)x=mod_mul(x,x,m);}
 return r;
}
/* Miller-Rabin with the first primes as bases. The limits are the smallest
   composites that pass (OEIS A014233), so below them the answer is a proof. */
static int int_prime(uint64_t n){
 static const unsigned char base[]={2,3,5,7,11,13,17,19,23,29,31,37};
 if(n<2)return 0;
 for(size_t i=0;i<sizeof base;i++)if(n%base[i]==0)return n==base[i];
 if(n<41*41)return 1;
 size_t count=n<3215031751u?4:n<341550071728321u?7:n<3825123056546413051u?9:12;
 int twos=__builtin_ctzll(n-1);
 for(size_t i=0;i<count;i++){
  uint64_t x=mod_pow(base[i],(n-1)>>twos,n);
  if(x==1||x==n-1)continue;
  int k=1;
  for(;k<twos;k++){x=mod_mul(x,x,n);if(x==n-1)break;}
  if(k==twos)return 0;
 }
 return 1;
}
/* A factor of a composite without small factors: Pollard's rho with the cycle
   search of Brent. About the fourth root of n steps, 65 thousand at most on
   average. */
static uint64_t int_split(uint64_t n){
 uint64_t root=int_sqrt(n);
 if(root*root==n)return root;
 for(uint64_t c=1;;c++){
  uint64_t x=2,y=2,g=1,product=1,saved=2;
  for(uint64_t length=1;g==1;length*=2){
   x=y;
   for(uint64_t done=0;done<length&&g==1;){
    saved=y;
    uint64_t batch=length-done<128?length-done:128;
    for(uint64_t i=0;i<batch;i++){
     y=(uint64_t)(((unsigned __int128)y*y+c)%n);
     product=mod_mul(product,x>y?x-y:y-x,n);
    }
    g=int_gcd(product,n);done+=batch;
   }
  }
  if(g==n){ // the batch joined all the factors: repeat it one step at a time
   y=saved;
   do{y=(uint64_t)(((unsigned __int128)y*y+c)%n);g=int_gcd(x>y?x-y:y-x,n);}while(g==1);
  }
  if(g!=n)return g;
 }
}
static size_t int_split_all(uint64_t n,uint64_t*out){
 if(n==1)return 0;
 if(int_prime(n)){*out=n;return 1;}
 uint64_t f=int_split(n);
 size_t count=int_split_all(f,out);
 return count+int_split_all(n/f,out+count);
}
// The prime factors in order, with repetitions. 2^62 has the most, 62.
#define FACTORS 63
static size_t int_factors(uint64_t n,uint64_t*out){
 size_t count=0;
 for(uint64_t p=2;p<256&&p*p<=n;p+=1+(p&1))while(n%p==0){out[count++]=p;n/=p;}
 size_t first=count;
 count+=int_split_all(n,out+count);
 for(size_t i=first+1;i<count;i++)for(size_t j=i;j>first&&out[j]<out[j-1];j--){uint64_t x=out[j];out[j]=out[j-1];out[j-1]=x;}
 return count;
}
// The array of the program that receives a list. It never receives a part of it.
static uint64_t*int_output(const uint64_t*x,uint64_t needed,const char*name){
 if(needed>ak_array_len(x))failf("%s: array menor que os %" PRIu64 " resultados",name,needed);
 return (uint64_t*)(uintptr_t)x[0];
}

LIB(math_isprime){return INT(0)>1&&int_prime(A(0));}
LIB(math_nextprime){
 int64_t n=INT(0);
 if(n<2)return 2;
 for(uint64_t p=((uint64_t)n+1)|1;p<=INT64_MAX;p+=2)if(int_prime(p))return p;
 fail("overflow Int");
}
/* Sieve of the odd numbers of the interval. When the sieve would need primes
   above the limit, what is left goes through the test of primality. */
#define PRIME_RANGE 10000000
LIB(math_primes){
 int64_t from=INT(0),to=INT(1);
 const uint64_t*x=ARR(2);
 if(from>to)fail("intervalo invalido");
 if(to<2)return 0;
 uint64_t low=from<2?2:(uint64_t)from,high=(uint64_t)to;
 if(high-low>=PRIME_RANGE)failf("Fcc_PRIMES aceita ate %d numeros por chamada",PRIME_RANGE);
 uint64_t first=low|1,size=high<first?0:(high-first)/2+1,root=int_sqrt(high),limit=high-low<1024?1024:high-low;
 if(limit>1<<20)limit=1<<20;
 if(limit>root)limit=root;
 unsigned char*composite=memory(size),*small=memory(limit/2+1); // position i of small is 2i+1
 memset(composite,0,size);memset(small,0,limit/2+1);
 for(uint64_t p=3;p<=limit;p+=2){
  if(small[p/2])continue;
  for(uint64_t m=p*p;m<=limit;m+=2*p)small[m/2]=1;
  uint64_t rest=first%p,skip=rest?p-rest:0; // the distance to the first odd multiple
  if(skip&1)skip+=p;
  if(first+skip<p*p)skip=p*p-first;
  for(uint64_t i=skip/2;i<size;i+=p)composite[i]=1;
 }
 uint64_t count=low==2;
 for(uint64_t i=0;i<size;i++){
  if(!composite[i]&&limit<root&&!int_prime(first+2*i))composite[i]=1;
  count+=!composite[i];
 }
 uint64_t*out=int_output(x,count,"Fcc_PRIMES"),at=0;
 if(low==2)out[at++]=2;
 for(uint64_t i=0;i<size;i++)if(!composite[i])out[at++]=first+2*i;
 free(composite);free(small);
 return count;
}
LIB(math_gcd){return int_result(int_gcd(int_size(INT(0)),int_size(INT(1))));}
LIB(math_lcm){
 uint64_t x=int_size(INT(0)),y=int_size(INT(1)),r;
 if(!x||!y)return 0;
 if(__builtin_mul_overflow(x/int_gcd(x,y),y,&r))fail("overflow Int");
 return int_result(r);
}
LIB(math_primefactors){
 uint64_t f[FACTORS],n=int_positive(INT(0),"Fcc_PRIMEFACTORS");
 size_t count=int_factors(n,f);
 uint64_t*out=int_output(ARR(1),count,"Fcc_PRIMEFACTORS");
 for(size_t i=0;i<count;i++)out[i]=f[i];
 return count;
}
static int int_order(const void*a,const void*b){uint64_t x=*(const uint64_t*)a,y=*(const uint64_t*)b;return (x>y)-(x<y);}
LIB(math_divisors){
 uint64_t f[FACTORS],n=int_positive(INT(0),"Fcc_DIVISORS"),total=1;
 size_t factors=int_factors(n,f);
 for(size_t i=0,j;i<factors;i=j){for(j=i;j<factors&&f[j]==f[i];)j++;total*=j-i+1;}
 uint64_t*out=int_output(ARR(1),total,"Fcc_DIVISORS"),count=1;
 out[0]=1;
 for(size_t i=0,j;i<factors;i=j){
  uint64_t before=count,power=1;
  for(j=i;j<factors&&f[j]==f[i];j++){power*=f[i];for(uint64_t k=0;k<before;k++)out[count++]=out[k]*power;}
 }
 qsort(out,count,sizeof *out,int_order);
 return count;
}
LIB(math_totient){
 uint64_t f[FACTORS],n=int_positive(INT(0),"Fcc_TOTIENT"),r=n;
 size_t count=int_factors(n,f);
 for(size_t i=0;i<count;i++)if(!i||f[i]!=f[i-1])r-=r/f[i];
 return r;
}
LIB(math_iseven){return !(A(0)&1);}
LIB(math_isodd){return A(0)&1;}
// Every even perfect number is 2^(p-1)(2^p-1), with 2^p-1 prime. An odd one,
// if it exists, has more than 1500 digits.
LIB(math_isperfect){
 static const unsigned char exponent[]={2,3,5,7,13,17,19,31};
 for(size_t i=0;i<sizeof exponent;i++)if(A(0)==((UINT64_C(1)<<exponent[i])-1)<<(exponent[i]-1))return 1;
 return 0;
}
LIB(math_issquare){
 if(INT(0)<0)return 0;
 uint64_t r=int_sqrt(A(0));
 return r*r==A(0);
}
LIB(math_isqrt){
 if(INT(0)<0)fail("Fcc_ISQRT requer numero nao negativo");
 return int_sqrt(A(0));
}
static uint64_t int_residue(int64_t x,int64_t m){int64_t r=x%m;return (uint64_t)(r<0?r+m:r);}
LIB(math_modpow){
 if(INT(1)<0||INT(2)<1)fail("Fcc_MODPOW requer expoente nao negativo e modulo maior que zero");
 return mod_pow(int_residue(INT(0),INT(2)),A(1),A(2));
}
LIB(math_modinv){
 int64_t m=INT(1);
 if(m<2)fail("Fcc_MODINV requer modulo maior que 1");
 int64_t r0=m,r1=(int64_t)int_residue(INT(0),m),t0=0,t1=1; // |t| never exceeds m
 while(r1){
  int64_t q=r0/r1,r=r0-q*r1;r0=r1;r1=r;
  if(!r1)break;
  int64_t t=t0-q*t1;t0=t1;t1=t;
 }
 if(r0!=1)fail("Fcc_MODINV requer numeros primos entre si");
 return int_residue(t1,m);
}
