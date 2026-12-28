/* AKCRYPTO over libcrypto (OpenSSL 3). No primitive is implemented here. Keys
   and results are hexadecimal text; the text to protect is a Str. */
static const void*(*EVP_get_digestbyname)(const char*);
static int(*EVP_Digest)(const void*,size_t,unsigned char*,unsigned*,const void*,void*);
static unsigned char*(*HMAC)(const void*,const void*,int,const unsigned char*,size_t,unsigned char*,unsigned*);
static int(*RAND_bytes)(unsigned char*,int);
static int(*PKCS5_PBKDF2_HMAC)(const char*,int,const unsigned char*,int,int,const void*,int,unsigned char*);
static int(*EVP_PBE_scrypt)(const char*,size_t,const unsigned char*,size_t,uint64_t,uint64_t,uint64_t,uint64_t,unsigned char*,size_t);
static void*(*EVP_PKEY_CTX_new_id)(int,void*);
static void(*EVP_PKEY_CTX_free)(void*);
static int(*EVP_PKEY_derive_init)(void*);
static int(*EVP_PKEY_derive)(void*,unsigned char*,size_t*);
static int(*EVP_PKEY_CTX_set_hkdf_md)(void*,const void*);
static int(*EVP_PKEY_CTX_set1_hkdf_salt)(void*,const unsigned char*,int);
static int(*EVP_PKEY_CTX_set1_hkdf_key)(void*,const unsigned char*,int);
static int(*EVP_PKEY_CTX_add1_hkdf_info)(void*,const unsigned char*,int);
static void*(*EVP_CIPHER_CTX_new)(void);
static void(*EVP_CIPHER_CTX_free)(void*);
static const void*(*EVP_aes_128_gcm)(void);
static const void*(*EVP_aes_256_gcm)(void);
static int(*EVP_CipherInit_ex)(void*,const void*,void*,const unsigned char*,const unsigned char*,int);
static int(*EVP_CipherUpdate)(void*,unsigned char*,int*,const unsigned char*,int);
static int(*EVP_CipherFinal_ex)(void*,unsigned char*,int*);
static int(*EVP_CIPHER_CTX_ctrl)(void*,int,int,void*);
static int(*CRYPTO_memcmp)(const void*,const void*,size_t);
static void(*OPENSSL_cleanse)(void*,size_t);
static Component crypto={.names="libcrypto.so.3",.package="libssl3t64"};
static LibError crypto_error;
static void crypto_need(void){
 static const Import imports[]={NEED(EVP_get_digestbyname),NEED(EVP_Digest),NEED(HMAC),NEED(RAND_bytes),NEED(PKCS5_PBKDF2_HMAC),NEED(EVP_PBE_scrypt),NEED(EVP_PKEY_CTX_new_id),NEED(EVP_PKEY_CTX_free),NEED(EVP_PKEY_derive_init),NEED(EVP_PKEY_derive),NEED(EVP_PKEY_CTX_set_hkdf_md),NEED(EVP_PKEY_CTX_set1_hkdf_salt),NEED(EVP_PKEY_CTX_set1_hkdf_key),NEED(EVP_PKEY_CTX_add1_hkdf_info),NEED(EVP_CIPHER_CTX_new),NEED(EVP_CIPHER_CTX_free),NEED(EVP_aes_128_gcm),NEED(EVP_aes_256_gcm),NEED(EVP_CipherInit_ex),NEED(EVP_CipherUpdate),NEED(EVP_CipherFinal_ex),NEED(EVP_CIPHER_CTX_ctrl),NEED(CRYPTO_memcmp),NEED(OPENSSL_cleanse)};
 if(!LOAD(crypto,imports))component_need("AKCRYPTO",&crypto);
}
static void crypto_check(int ok){if(ok<=0)fail("AKCRYPTO: falha na operacao do OpenSSL");}
static uint64_t hex_text(const unsigned char*p,size_t n){
 char*s=str_alloc(2*n+1);
 for(size_t i=0;i<n;i++){s[2*i]="0123456789abcdef"[p[i]>>4];s[2*i+1]="0123456789abcdef"[p[i]&15];}
 s[2*n]=0;
 return (uintptr_t)s;
}
// NULL when the text is not hexadecimal. The caller releases it with secret_free.
static unsigned char*hex_bytes(const char*s,size_t*n){
 size_t len=strlen(s);
 if(len%2)return NULL;
 unsigned char*p=memory(len/2);
 for(size_t i=0;i<len;i++){
  int k=digit_of(s[i]);
  if(k>15){OPENSSL_cleanse(p,len/2);free(p);return NULL;}
  p[i/2]=(unsigned char)(i%2?p[i/2]|k:k<<4);
 }
 *n=len/2;
 return p;
}
static void secret_free(unsigned char*p,size_t n){OPENSSL_cleanse(p,n);free(p);}
static unsigned char*hex_need(uint64_t s,size_t*n){unsigned char*p=hex_bytes(str(s),n);if(!p)fail("AKCRYPTO requer texto hexadecimal com quantidade par de digitos");return p;}
LIB(crypto_err){(void)a;return lib_error_text(&crypto_error);}
static uint64_t digest(const void*data,size_t n,const char*name){unsigned char b[64];unsigned k;crypto_check(EVP_Digest(data,n,b,&k,EVP_get_digestbyname(name),NULL));return hex_text(b,k);}
LIB(crypto_sha256){crypto_need();return digest(STR(0),strlen(STR(0)),"SHA256");}
LIB(crypto_sha512){crypto_need();return digest(STR(0),strlen(STR(0)),"SHA512");}
LIB(crypto_sha256_hex){crypto_need();size_t n;unsigned char*p=hex_need(A(0),&n);uint64_t r=digest(p,n,"SHA256");secret_free(p,n);return r;}
// Integrity of a file. Empty text and Fcc_CRYPTOERR in case of failure.
LIB(crypto_file){
 crypto_need();
 size_t n;char*p=read_all(STR(0),OBJECT_LIMIT,&n);
 if(!p){lib_error(&crypto_error,"%s: %s",STR(0),strerror(errno));return str_copy("",0);}
 uint64_t r=digest(p,n,"SHA256");free(p);
 return r;
}
static uint64_t hmac(const uint64_t*a,const char*name){
 crypto_need();
 size_t n;unsigned char*key=hex_need(A(0),&n),b[64];unsigned k;
 if(!n)fail("AKCRYPTO: chave vazia");
 crypto_check(HMAC(EVP_get_digestbyname(name),key,(int)n,(const unsigned char*)STR(1),strlen(STR(1)),b,&k)!=NULL);
 secret_free(key,n);
 return hex_text(b,k);
}
LIB(crypto_hmac256){return hmac(a,"SHA256");}
LIB(crypto_hmac512){return hmac(a,"SHA512");}
static int key_size(uint64_t n){if(n<1||n>1024)fail("AKCRYPTO: quantidade de bytes entre 1 e 1024");return (int)n;}
LIB(crypto_random){
 crypto_need();
 unsigned char b[1024];int n=key_size(A(0));
 crypto_check(RAND_bytes(b,n));
 uint64_t r=hex_text(b,(size_t)n);OPENSSL_cleanse(b,sizeof b);
 return r;
}
LIB(crypto_pbkdf2){
 crypto_need();
 size_t n;unsigned char*salt=hex_need(A(1),&n),b[1024];int size=key_size(A(3));
 if(INT(2)<1||INT(2)>100000000)fail("AKCRYPTO: iteracoes entre 1 e 100000000");
 crypto_check(PKCS5_PBKDF2_HMAC(STR(0),(int)strlen(STR(0)),salt,(int)n,(int)A(2),EVP_get_digestbyname("SHA256"),size,b));
 free(salt);
 uint64_t r=hex_text(b,(size_t)size);OPENSSL_cleanse(b,sizeof b);
 return r;
}
LIB(crypto_scrypt){
 crypto_need();
 size_t n;unsigned char*salt=hex_need(A(1),&n),b[1024];int size=key_size(A(5));
 if(INT(2)<2||INT(3)<1||INT(4)<1||A(2)>(1<<24)||A(3)>1024||A(4)>1024||(A(2)&(A(2)-1)))fail("AKCRYPTO: parametros scrypt invalidos");
 if(EVP_PBE_scrypt(STR(0),strlen(STR(0)),salt,n,A(2),A(3),A(4),256u<<20,b,(size_t)size)<=0)fail("AKCRYPTO: scrypt acima de 256 MiB");
 free(salt);
 uint64_t r=hex_text(b,(size_t)size);OPENSSL_cleanse(b,sizeof b);
 return r;
}
LIB(crypto_hkdf){
 crypto_need();
 size_t kn,sn,size=(size_t)key_size(A(3));unsigned char*key=hex_need(A(0),&kn),*salt=hex_need(A(1),&sn),b[1024];
 void*c=EVP_PKEY_CTX_new_id(1036,NULL); // EVP_PKEY_HKDF
 crypto_check(c&&kn&&EVP_PKEY_derive_init(c)>0&&EVP_PKEY_CTX_set_hkdf_md(c,EVP_get_digestbyname("SHA256"))>0&&EVP_PKEY_CTX_set1_hkdf_salt(c,salt,(int)sn)>0&&EVP_PKEY_CTX_set1_hkdf_key(c,key,(int)kn)>0&&EVP_PKEY_CTX_add1_hkdf_info(c,(const unsigned char*)STR(2),(int)strlen(STR(2)))>0&&EVP_PKEY_derive(c,b,&size)>0);
 EVP_PKEY_CTX_free(c);secret_free(key,kn);free(salt);
 uint64_t r=hex_text(b,size);OPENSSL_cleanse(b,sizeof b);
 return r;
}
/* AES-GCM. The protected text is hexadecimal: nonce of 12 random bytes, data
   and authentication tag of 16 bytes. */
enum { GCM_NONCE=12, GCM_TAG=16, GCM_GET_TAG=0x10, GCM_SET_TAG=0x11 };
static void*gcm_start(const unsigned char*key,size_t kn,const unsigned char*nonce,const char*aad,int encrypt){
 void*c=EVP_CIPHER_CTX_new();int n;
 if(kn!=16&&kn!=32)fail("AKCRYPTO: chave AES de 16 ou 32 bytes");
 crypto_check(c&&EVP_CipherInit_ex(c,kn==16?EVP_aes_128_gcm():EVP_aes_256_gcm(),NULL,key,nonce,encrypt)>0);
 if(*aad)crypto_check(EVP_CipherUpdate(c,NULL,&n,(const unsigned char*)aad,(int)strlen(aad)));
 return c;
}
LIB(crypto_encrypt){
 crypto_need();
 size_t kn,n=strlen(STR(1));unsigned char*key=hex_need(A(0),&kn);int k,last;
 if(n>STR_LIMIT/4)fail("limite de memoria Str excedido");
 unsigned char*b=memory(GCM_NONCE+n+GCM_TAG);
 crypto_check(RAND_bytes(b,GCM_NONCE));
 void*c=gcm_start(key,kn,b,STR(2),1);
 crypto_check(EVP_CipherUpdate(c,b+GCM_NONCE,&k,(const unsigned char*)STR(1),(int)n)>0&&EVP_CipherFinal_ex(c,b+GCM_NONCE+k,&last)>0&&EVP_CIPHER_CTX_ctrl(c,GCM_GET_TAG,GCM_TAG,b+GCM_NONCE+n)>0);
 EVP_CIPHER_CTX_free(c);secret_free(key,kn);
 uint64_t r=hex_text(b,GCM_NONCE+n+GCM_TAG);free(b);
 return r;
}
// Nothing is returned before the tag is checked.
static int gcm_open(const uint64_t*a,unsigned char**plain,size_t*size){
 crypto_need();
 size_t kn,n;unsigned char*key=hex_need(A(0),&kn),*b=hex_bytes(STR(1),&n);int k=0,last,ok=0;
 if(kn!=16&&kn!=32)fail("AKCRYPTO: chave AES de 16 ou 32 bytes");
 if(!b||n<GCM_NONCE+GCM_TAG)lib_error(&crypto_error,"texto cifrado malformado");
 else{
  *size=n-GCM_NONCE-GCM_TAG;*plain=memory(*size+GCM_TAG);
  void*c=gcm_start(key,kn,b,STR(2),0);
  ok=EVP_CipherUpdate(c,*plain,&k,b+GCM_NONCE,(int)*size)>0&&EVP_CIPHER_CTX_ctrl(c,GCM_SET_TAG,GCM_TAG,b+n-GCM_TAG)>0&&EVP_CipherFinal_ex(c,*plain+k,&last)>0;
  EVP_CIPHER_CTX_free(c);
  if(ok&&memchr(*plain,0,*size)){ok=0;lib_error(&crypto_error,"o conteudo tem byte NUL e nao cabe em Str");}
  else if(!ok)lib_error(&crypto_error,"autenticacao falhou: chave, dados ou contexto incorretos");
  if(!ok)secret_free(*plain,*size);
 }
 secret_free(key,kn);free(b);
 return ok;
}
LIB(crypto_verify){unsigned char*p;size_t n;if(!gcm_open(a,&p,&n))return 0;secret_free(p,n);return 1;}
LIB(crypto_decrypt){
 unsigned char*p;size_t n;
 if(!gcm_open(a,&p,&n))failf("AKCRYPTO: %s",crypto_error.text);
 uint64_t r=str_copy((char*)p,n);secret_free(p,n);
 return r;
}
LIB(crypto_equal){crypto_need();size_t n=strlen(STR(0));return n==strlen(STR(1))&&!CRYPTO_memcmp(STR(0),STR(1),n);}
