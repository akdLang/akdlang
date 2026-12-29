/* AKMATH: number sequences. As in the number theory, an Int result is exact or
   the program stops. */
static uint64_t sequence_index(int64_t n,const char*name){if(n<0)failf("%s requer numero nao negativo",name);return (uint64_t)n;}
/* Term n of x(k+3)=p*x(k+2)+q*x(k+1)+r*x(k). The last term that fits an Int
   stops the search before the loop. The two terms after it may wrap, and are
   not used. */
static uint64_t sequence_term(uint64_t n,uint64_t last,const uint64_t start[3],const uint64_t factor[3]){
 if(n>last)fail("overflow Int");
 uint64_t x=start[0],y=start[1],z=start[2];
 while(n--){uint64_t next=factor[0]*z+factor[1]*y+factor[2]*x;x=y;y=z;z=next;}
 return x;
}
#define SEQUENCE(name,label,last,x,y,z,p,q,r) LIB(name){ \
 return sequence_term(sequence_index(INT(0),label),last,(const uint64_t[]){x,y,z},(const uint64_t[]){p,q,r});}
#define FIBONACCI_LAST 92
SEQUENCE(math_fibonacci,"Fcc_FIBONACCI",FIBONACCI_LAST,0,1,1,1,1,0)
SEQUENCE(math_lucas,"Fcc_LUCAS",90,2,1,3,1,1,0)
SEQUENCE(math_tribonacci,"Fcc_TRIBONACCI",74,0,0,1,1,1,1)
SEQUENCE(math_pell,"Fcc_PELL",50,0,1,2,2,1,0)
// All the terms of Fibonacci that fit an Int.
static void fibonacci_all(uint64_t*f){f[0]=0;f[1]=1;for(int i=2;i<=FIBONACCI_LAST;i++)f[i]=f[i-1]+f[i-2];}
static uint64_t fibonacci_copy(const uint64_t*x,const uint64_t*from,uint64_t count,const char*name){
 uint64_t*out=int_output(x,count,name);
 for(uint64_t i=0;i<count;i++)out[i]=from[i];
 return count;
}
LIB(math_fibonacci_range){
 int64_t from=INT(0),to=INT(1);
 const uint64_t*x=ARR(2);
 if(from>to)fail("intervalo invalido");
 uint64_t f[FIBONACCI_LAST+1];
 int first=0,end;
 fibonacci_all(f);
 while(first<=FIBONACCI_LAST&&(int64_t)f[first]<from)first++;
 for(end=first;end<=FIBONACCI_LAST&&(int64_t)f[end]<=to;)end++;
 return fibonacci_copy(x,f+first,(uint64_t)(end-first),"Fcc_FIBONACCI_RANGE");
}
LIB(math_fibonacci_terms){
 uint64_t first=sequence_index(INT(0),"Fcc_FIBONACCI_TERMS");
 const uint64_t*x=ARR(2);
 if(INT(0)>INT(1))fail("intervalo invalido");
 if(A(1)>FIBONACCI_LAST)fail("overflow Int");
 uint64_t f[FIBONACCI_LAST+1];
 fibonacci_all(f);
 return fibonacci_copy(x,f+first,A(1)-first+1,"Fcc_FIBONACCI_TERMS");
}
LIB(math_isfibonacci){
 if(INT(0)<0)return 0;
 uint64_t f[FIBONACCI_LAST+1];
 int i=0;
 fibonacci_all(f);
 while(i<FIBONACCI_LAST&&f[i]<A(0))i++;
 return f[i]==A(0);
}
LIB(math_catalan){
 uint64_t n=sequence_index(INT(0),"Fcc_CATALAN"),c=1;
 if(n>35)fail("overflow Int");
 for(uint64_t k=0;k<n;k++)c=(uint64_t)((unsigned __int128)c*(4*k+2)/(k+2));
 return c;
}
// Bell triangle: each row starts with the end of the previous one.
LIB(math_bell){
 uint64_t n=sequence_index(INT(0),"Fcc_BELL"),row[26]={1};
 if(n>25)fail("overflow Int");
 for(uint64_t k=1;k<=n;k++){
  uint64_t left=row[k-1];
  for(uint64_t i=0;i<k;i++){uint64_t up=row[i];row[i]=left;left+=up;}
  row[k]=left;
 }
 return row[0];
}
LIB(math_triangular){
 uint64_t n=sequence_index(INT(0),"Fcc_TRIANGULAR");
 if(n>UINT32_MAX)fail("overflow Int");
 return n*(n+1)/2; // the product of the last one still fits 64 bits
}
/* Up to 64 terms, the sum from the smallest. Above it, the Euler-Maclaurin
   series, whose first term left out is below 1e-20. */
LIB(math_harmonic){
 int64_t n=INT(0);
 if(n<0)return bits(NAN);
 long double s=0;
 if(n<=64){for(int64_t k=n;k>0;k--)s+=1.L/k;return bits((double)s);}
 long double x=1.L/n,y=x*x;
 s=x/2-y*(1.L/12-y*(1.L/120-y*(1.L/252-y/240)));
 return bits((double)(logl((long double)n)+0.577215664901532860606512090082402431L+s));
}
