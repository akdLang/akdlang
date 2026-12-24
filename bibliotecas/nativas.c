/* Libraries that depend on a component of the system. */
static const LibEntry native_lib_table[]={
{NULL,"v",""}, // the table may not be empty

#define AK(lib,name,function,ret,args,...) {function,ret,args},
#include "libs_nativas.def"
#undef AK
};
uint64_t ak_native_lib(const uint64_t*a,uint64_t index){
 lib_tracked=0;
 return native_lib_table[index+1].function(a);
}
TaggedResult ak_native_lib_tagged(const uint64_t*a,uint64_t index){return lib_run(&native_lib_table[index+1],a);}
