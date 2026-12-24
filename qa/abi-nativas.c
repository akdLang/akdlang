/* Compares the declarations of bibliotecas/ with the official headers. The
   comparison is made by the compiler, so there is nothing to run:
     cc -fsyntax-only $(pkg-config --cflags libmongoc-1.0) qa/abi-nativas.c
   Needs libpcre2-dev, libcurl4-openssl-dev, libsqlite3-dev, libpq-dev,
   libssl-dev, libmariadb-dev, libhiredis-dev, libmongoc-dev, libpng-dev and
   libturbojpeg0-dev. The program and its tests do not need any of them. */
#define PCRE2_CODE_UNIT_WIDTH 8
#include <stddef.h>
#include <stdio.h>
#include <pcre2.h>
#include <curl/curl.h>
#include <sqlite3.h>
#include <openssl/evp.h>
#include <postgresql/libpq-fe.h>
#include <mariadb/mysql.h>
#include <hiredis/hiredis.h>
#include <mongoc/mongoc.h>
#include <png.h>
#include <turbojpeg.h>
#define IS(x,value) _Static_assert((long)(x)==(long)(value),#x);
#define AT(type,field,offset) _Static_assert(offsetof(type,field)==(offset),#type "." #field);
// akregex.c
IS((int)PCRE2_UTF,0x80000) IS(PCRE2_UCP,0x20000) IS(PCRE2_NEVER_BACKSLASH_C,0x100000) IS((int)PCRE2_ANCHORED,(int)0x80000000) IS(PCRE2_ENDANCHORED,0x20000000)
IS(PCRE2_NOTEMPTY_ATSTART,8) IS(PCRE2_SUBSTITUTE_GLOBAL,0x100) IS(PCRE2_SUBSTITUTE_UNSET_EMPTY,0x400) IS(PCRE2_SUBSTITUTE_OVERFLOW_LENGTH,0x1000) IS(PCRE2_ERROR_NOMATCH,-1) IS(PCRE2_ERROR_NOMEMORY,-48)
// aknet.c
IS(CURLOPT_URL,10002) IS(CURLOPT_ERRORBUFFER,10010) IS(CURLOPT_WRITEFUNCTION,20011) IS(CURLOPT_WRITEDATA,10001) IS(CURLOPT_HEADERFUNCTION,20079) IS(CURLOPT_HEADERDATA,10029)
IS(CURLOPT_CUSTOMREQUEST,10036) IS(CURLOPT_POSTFIELDS,10015) IS(CURLOPT_POSTFIELDSIZE_LARGE,30120) IS(CURLOPT_HTTPHEADER,10023) IS(CURLOPT_TIMEOUT_MS,155) IS(CURLOPT_NOSIGNAL,99)
IS(CURLOPT_NOBODY,44) IS(CURLOPT_PROTOCOLS,181) IS(CURLOPT_REDIR_PROTOCOLS,182) IS(CURLOPT_FOLLOWLOCATION,52) IS(CURLOPT_MAXREDIRS,68) IS(CURLOPT_SSL_VERIFYPEER,64)
IS(CURLOPT_SSL_VERIFYHOST,81) IS(CURLOPT_SSLVERSION,32) IS(CURLOPT_CAINFO,10065) IS(CURLINFO_RESPONSE_CODE,0x200002)
// akdb.c
IS(SQLITE_OPEN_READWRITE|SQLITE_OPEN_CREATE|SQLITE_OPEN_FULLMUTEX,2|4|0x10000)
IS(CONNECTION_BAD,1) IS(PGRES_COMMAND_OK,1) IS(PGRES_TUPLES_OK,2) IS(PGRES_FATAL_ERROR,7)
IS(MYSQL_OPT_CONNECT_TIMEOUT,0) IS(MYSQL_OPT_READ_TIMEOUT,11) IS(MYSQL_OPT_WRITE_TIMEOUT,12) IS(MYSQL_SET_CHARSET_NAME,7) IS(MYSQL_OPT_LOCAL_INFILE,8) IS(MYSQL_OPT_SSL_CA,27) IS(MYSQL_OPT_SSL_ENFORCE,38) IS(MYSQL_OPT_SSL_VERIFY_SERVER_CERT,21)
IS(REDIS_REPLY_ERROR,6) IS(REDIS_REPLY_ARRAY,2)
IS(sizeof(MYSQL_BIND),112) AT(MYSQL_BIND,length,0) AT(MYSQL_BIND,is_null,8) AT(MYSQL_BIND,buffer,16) AT(MYSQL_BIND,buffer_length,64) AT(MYSQL_BIND,buffer_type,96) AT(MYSQL_BIND,is_unsigned,101)
IS(sizeof(MYSQL_FIELD),128) AT(MYSQL_FIELD,name,0) AT(MYSQL_FIELD,max_length,64) AT(MYSQL_FIELD,flags,100) AT(MYSQL_FIELD,charsetnr,108) AT(MYSQL_FIELD,type,112)
IS(MYSQL_TYPE_FLOAT,4) IS(MYSQL_TYPE_DOUBLE,5) IS(MYSQL_TYPE_NULL,6) IS(MYSQL_TYPE_LONGLONG,8) IS(MYSQL_TYPE_BIT,16) IS(MYSQL_TYPE_STRING,254) IS(UNSIGNED_FLAG,32) IS(MYSQL_NO_DATA,100) IS(MYSQL_DATA_TRUNCATED,101)
AT(redisContext,err,8) AT(redisContext,errstr,12) AT(redisReply,type,0) AT(redisReply,integer,8) AT(redisReply,dval,16) AT(redisReply,len,24) AT(redisReply,str,32) AT(redisReply,elements,48) AT(redisReply,element,56)
IS(sizeof(bson_t),128) IS(_Alignof(bson_t),128) IS(sizeof(bson_error_t),512) AT(bson_error_t,message,8)
// akcrypto.c
IS(EVP_PKEY_HKDF,1036) IS(EVP_CTRL_GCM_GET_TAG,0x10) IS(EVP_CTRL_GCM_SET_TAG,0x11)
// akpixel-arquivos.c
IS(sizeof(png_image),104) AT(png_image,opaque,0) AT(png_image,version,8) AT(png_image,width,12) AT(png_image,height,16) AT(png_image,format,20) AT(png_image,flags,24) AT(png_image,colormap_entries,28) AT(png_image,warning_or_error,32) AT(png_image,message,36)
IS(PNG_IMAGE_VERSION,1) IS(PNG_FORMAT_RGBA,3) IS(TJPF_RGBA,7) IS(TJSAMP_444,0)
