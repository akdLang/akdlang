'use strict';
const assert=require('node:assert/strict');
const {symbols}=require('./intellisense');
const text='DEFINITION Numero = Int;\nENUM Cor :: VERDE, AZUL ::EENUM\nInt Fcc_F(Int $VR_P, Int $VR_Q) :: ret $VR_P+$VR_Q; ::EFcc\nInt Fcc_MAIN() ::\n Int $VR_A=1, $VR_B=Fcc_F($VR_A, $VR_A), $VR_C=$VR_B+1;\n Numero $VR_N=3, /* ignored , $VR_H */ $VR_M=$VR_N;\n Cor $VR_E=VERDE, $VR_F=AZUL;\n Str $VR_S="a, $VR_FAKE", $VR_T=$VR_S;\n Psh >> $VR_T;\n ret 0;\n::EFcc\n';
const expected=['$VR_A','$VR_B','$VR_C','$VR_N','$VR_M','$VR_E','$VR_F','$VR_S','$VR_T'];
const vars=symbols(text,text.indexOf('Psh')).variables;
assert.deepEqual(vars.map(v=>v.name),expected);
for(const v of vars)assert.equal(text.slice(v.offset,v.offset+v.name.length),v.name);
assert.deepEqual(vars.map(v=>v.type),['Int','Int','Int','Numero','Numero','Cor','Cor','Str','Str']);
assert.deepEqual(symbols(text,text.indexOf('$VR_C=')).variables.map(v=>v.name),['$VR_A','$VR_B']);
const invalid='Int Fcc_MAIN() ::\n CONST Int $VR_A=1, $VR_B=2;\n Int $VR_C[2], $VR_D;\n Int $VR_E, $VR_F[2];\n FOR Int $VR_G=0, $VR_H=0; $VR_G<1; $VR_G++ :: ::EFOR\n Psh >> 1;\n ret 0;\n::EFcc\n';
assert.deepEqual(symbols(invalid,invalid.indexOf('Psh')).variables.map(v=>v.name),
 ['$VR_A','$VR_C','$VR_E','$VR_G']);
console.log('PASS DECL EDITOR: nomes, tipos, offsets, escopo e delimitadores');
