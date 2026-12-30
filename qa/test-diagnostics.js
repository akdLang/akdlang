'use strict';
const assert=require('node:assert/strict');
const path=require('node:path');
const {validate,parseError,sourceOffsets,explain,suggestedFix}=require('./diagnostics');
const compiler=path.resolve(process.argv[2]||'./akdlangc');
const program=body=>`Int Fcc_MAIN () ::\n    ${body}\n    ret 0;\n::EFcc\n`;
const cases=[
 ['valid',program('Psh >> 5 \\L;'),null],
 ['Psh operator',program('Psh > 5;'),'AKD201','>','>>'],
 ['Scn operator',program('Int $VR_X; Scn < $VR_X;'),'AKD201','<','<<'],
 ['end delimiter',program('Psh >> 5;').replace('::EFcc',':EFcc'),'AKD101',':','::'],
 ['missing semicolon',program('Psh >> 5'),'AKD201','',';'],
 ['missing import',program('Psh >> Fcc_SQRT(4);'),'AKD303','Fcc_SQRT','CALL_LIB AKMATH;\n'],
 ['missing AKSTAT',program('Vector $VT_A[2] = {1,2}; Psh >> Fcc_MEAN($VT_A);'),'AKD303','Fcc_MEAN','CALL_LIB AKSTAT;\n'],
 ['missing AKFILE',program('File $VR_F = Fcc_OPEN("abc", "r");'),'AKD303','Fcc_OPEN','CALL_LIB AKFILE;\n'],
 ['type assignment',program('Int $VR_X = "abc";'),'AKD304','"abc"'],
 ['type argument','CALL_LIB AKSTAT;\n'+program('Psh >> Fcc_MEAN(4);'),'AKD304','4'],
 ['undeclared variable',program('Psh >> $VR_UNKNOWN;'),'AKD301','$VR_UNKNOWN'],
 ['wrong prefix',program('Matrix $VR_A[2][2];'),'AKD202','$VR_A'],
 ['lowercase vector',program('Vector $VT_lower[2];'),'AKD202','$VT_lower'],
 ['bad dimension',program('Vector $VT_A[0];'),'AKD305','0'],
 ['bad library','CALL_LIB AKWRONG;\n'+program('Psh >> 1;'),'AKD306','AKWRONG'],
 ['unterminated string',program('Psh >> "abc;'),'AKD102','"abc;'],
 ['invalid escape',program('Psh >> "abc\\q";'),'AKD103','\\q'],
 ['invalid exponent',program('Psh >> 1e+;'),'AKD104','1e+'],
 ['accent before token',program('Psh >> "ação 😀" >> $VR_FALTA;'),'AKD301','$VR_FALTA'],
 ['CRLF',program('Psh > 1;').replace(/\n/g,'\r\n'),'AKD201','>','>>'],
 ['duplicate token',program('Int $VR_X=1; Psh >> $VR_X >> $VR_Z;'),'AKD301','$VR_Z'],
 ['missing terminator',program('Psh >> 1;').replace('::EFcc\n',''),'AKD201',''],
 ['unknown function',program('Psh >> Fcc_UNKNOWN(1);'),'AKD303','Fcc_UNKNOWN'],
 ['non-ASCII unexpected',program('Psh >> 1; é'),'AKD101','é']
];
cases.push(
 ['radix valid',program('Psh >> 0xDEAD >> 0B10;'),null],
 ['radix invalid digit',program('Psh >> "ação 😀" >> 0b102;'),'AKD105','0b102'],
 ['radix invalid suffix',program('Psh >> 0xF.F;'),'AKD105','0xF.F'],
 ['radix empty',program('Psh >> 0X;'),'AKD105','0X'],
 ['radix overflow',program('Psh >> 0x8000000000000000;'),'AKD106','0x8000000000000000'],
);
cases.push(
 ['control flow valid',program("DO :: SWITCH 'a' :: CASE 'a', 'b' :: BREAK; ::ECASE DEFAULT :: CONTINUE; ::ECASE ::ESWITCH ::EDO WHILE 1;"),null],
 ['BREAK outside loop',program('Psh >> "ação 😀"; BREAK;'),'AKD309','BREAK'],
 ['SWITCH type',program('SWITCH 1.5 :: ::ESWITCH'),'AKD310','1.5'],
 ['duplicate CASE',program('SWITCH 1 :: CASE 1 :: ::ECASE CASE 2, 0x1 :: ::ECASE ::ESWITCH'),'AKD310','0x1'],
 ['ECASE delimiter',program('SWITCH 1 :: CASE 1 :: Psh >> 1; :ECASE ::ESWITCH'),'AKD101',':','::'],
 ['EDO semicolon',program('DO :: Psh >> 1; ::EDO WHILE 0'),'AKD201','',';'],
);
const cor='ENUM Cor :: VERDE, AZUL ::EENUM\n';
cases.push(
 ['Sprint 02 valid',cor+program('/* a\n b */ CONST Cor $VR_K=AZUL; SWITCH VERDE :: CASE $VR_K :: ::ECASE ::ESWITCH'),null],
 ['unterminated comment',program('Psh >> "ação 😀"; /* Psh > 1; @ "'),'AKD107','/*'],
 ['CONST changed',program('CONST Int $VR_K=1; $VR_K=2;'),'AKD311','$VR_K'],
 ['CONST expression',program('CONST Int $VR_K=1+1;'),'AKD311','1'],
 ['CONST semicolon',program('CONST Int $VR_K=1'),'AKD201','',';'],
 ['ENUM repeated value',cor+'ENUM Tom :: AZUL ::EENUM\n'+program(''),'AKD312','AZUL'],
 ['ENUM to Int',cor+program('Int $VR_I=VERDE;'),'AKD304','VERDE'],
 ['ENUM CASE type',cor+program('SWITCH VERDE :: CASE 1 :: ::ECASE ::ESWITCH'),'AKD310','1'],
 ['EENUM delimiter',cor.replace('::EENUM',':EENUM')+program(''),'AKD101',':','::'],
);
cases.push(
 ['conversions valid',cor+program('Psh >> Int("1") >> Str(VERDE) >> Double(1) >> Float("2") >> Bool(3);'),null],
 ['conversion source',cor+program('Psh >> Bool("ação");'),'AKD304','"ação"'],
 ['conversion source ENUM',cor+program('Psh >> Double(VERDE);'),'AKD304','VERDE'],
);
const live='LIVE STRUCT No :: Int $VR_V; No $VR_P; ::ESTRUCT\n';
const aluno='STRUCT Aluno :: Str $VR_NOME; Int $VR_IDADE; ::ESTRUCT\n';
cases.push(
 ['STRUCT valid',aluno+program('Aluno $VR_A; $VR_A.$VR_NOME="ação"; Aluno $VR_B=$VR_A; Psh >> $VR_B.$VR_IDADE;'),null],
 ['STRUCT unknown field',aluno+program('Aluno $VR_A; Psh >> "ação" >> $VR_A.$VR_X;'),'AKD313','$VR_X'],
 ['STRUCT printed',aluno+program('Aluno $VR_A; Psh >> $VR_A;'),'AKD313',';'],
 ['STRUCT field type','STRUCT X :: File $VR_A; ::ESTRUCT\n'+program(''),'AKD313','File'],
 ['STRUCT to Int',aluno+program('Aluno $VR_A; Int $VR_I=$VR_A;'),'AKD304','$VR_A'],
 ['STRUCT field semicolon',aluno.replace('IDADE;','IDADE')+program(''),'AKD201','',';'],
 ['LIVE STRUCT valid',live+program('No $VR_A; No $VR_B=$VR_A; $VR_A.$VR_P=$VR_B; Psh >> ($VR_A==$VR_B);'),null],
 ['LIVE STRUCT unknown field',live+program('No $VR_A; Psh >> $VR_A.$VR_X;'),'AKD313','$VR_X'],
 ['LIVE STRUCT printed',live+program('No $VR_A; Psh >> $VR_A;'),'AKD313',';'],
 ['LIVE STRUCT field type','LIVE STRUCT X :: File $VR_A; ::ESTRUCT\n'+program(''),'AKD313','File'],
 ['LIVE STRUCT field semicolon',live.replace('$VR_P;','$VR_P')+program(''),'AKD201','',';'],
 ['ESTRUCT delimiter',aluno.replace('::ESTRUCT',':ESTRUCT')+program(''),'AKD101',':','::'],
);
cases.push(
 ['ASSERT valid',program('Int $VR_X=1; ASSERT $VR_X>0; ASSERT $VR_X, "ação 😀";'),null],
 ['ASSERT message',program('Str $VR_S="ação 😀"; ASSERT 1, $VR_S;'),'AKD314','$VR_S'],
 ['ASSERT semicolon',program('ASSERT 1, "ação 😀"'),'AKD201','',';'],
);
const pessoa='CLASS Pessoa ::\n PUBLIC Str $VR_NOME; /* ação 😀 */ PUBLIC Int $VR_IDADE;\n::ECLASS\n';
cases.push(
 ['CLASS valid',pessoa+program('Psh >> 1;'),null],
 ['CLASS attribute without PUBLIC',pessoa.replace('PUBLIC Int','Int')+program(''),'AKD318','Int'],
 ['CLASS repeated attribute',pessoa.replace('$VR_IDADE','$VR_NOME')+program(''),'AKD318','$VR_NOME'],
 ['CLASS PRIVATE',pessoa.replace('PUBLIC Int','PRIVATE Int')+program('Pessoa $VR_P=NEW Pessoa(); Psh >> $VR_P.$VR_IDADE;'),'AKD318','$VR_IDADE'],
 ['CLASS spelling',pessoa.replace('CLASS','Class')+program(''),'AKD318','Class'],
 ['CLASS not closed',pessoa.replace('::ECLASS\n','')+program(''),'AKD318','Pessoa'],
 ['CLASS variable',pessoa+program('Pessoa $VR_P;'),null],
 ['CLASS in a text',program('Psh >> "CLASS"; Int $VR_A = ;'),'AKD203',';'],
 ['CLASS as a DEFINITION name','DEFINITION CLASS = Int;\n'+program(''),'AKD199','CLASS'],
 ['CLASS semicolon',pessoa.replace('IDADE;','IDADE')+program(''),'AKD201','',';'],
 ['ECLASS delimiter',pessoa.replace('::ECLASS',':ECLASS')+program(''),'AKD101',':','::'],
);
const ana='Pessoa $VR_P = NEW Pessoa(); ';
cases.push(
 ['OBJECT valid',pessoa+program(ana+'$VR_P.$VR_IDADE=2; Pessoa $VR_Q=$VR_P; Psh >> ($VR_P==$VR_Q);'),null],
 ['OBJECT unknown attribute',pessoa+program(ana+'Psh >> "ação" >> $VR_P.$VR_X;'),'AKD318','$VR_X'],
 ['OBJECT printed',pessoa+program(ana+'Psh >> $VR_P;'),'AKD318',';'],
 ['OBJECT of a type that is not a class',pessoa+program('Pessoa $VR_P = NEW Int();'),'AKD318','Int'],
 ['OBJECT without parentheses',pessoa+program('Pessoa $VR_P = NEW Pessoa;'),'AKD318','Pessoa'],
 ['OBJECT with arguments',pessoa+program('Pessoa $VR_P = NEW Pessoa("a");'),'AKD201','"a"'],
 ['OBJECT not stored',pessoa+program('NEW Pessoa();'),'AKD318','NEW'],
 ['OBJECT without NEW',pessoa+program('Pessoa $VR_P = Pessoa();'),'AKD318','Pessoa'],
 ['OBJECT attribute of NEW',pessoa+program('Psh >> NEW Pessoa().$VR_IDADE;'),'AKD318','.'],
 ['OBJECT spelling',pessoa+program('Pessoa $VR_P = new Pessoa();'),'AKD318','new'],
 ['OBJECT to Int',pessoa+program(ana+'Int $VR_I=$VR_P;'),'AKD304','$VR_P'],
 ['OBJECT semicolon',pessoa+program('Pessoa $VR_P = NEW Pessoa()'),'AKD201','',';'],
 ['OBJECT NEW as a DEFINITION name','DEFINITION NEW = Int;\n'+program(''),'AKD199','NEW'],
);
const conta='CLASS Conta ::\n PUBLIC Int $VR_N; /* ação 😀 */ PUBLIC Conta(Int $VR_X) :: this.$VR_N=$VR_X; ::EFcc\n PUBLIC Int Fcc_N() :: ret this.$VR_N; ::EFcc\n::ECLASS\n';
const nova='Conta $VR_C = NEW Conta(1); ';
cases.push(
 ['METHOD valid',conta+program(nova+'Psh >> $VR_C.Fcc_N(); $VR_C.Fcc_N();'),null],
 ['METHOD unknown',conta+program(nova+'Psh >> "ação" >> $VR_C.Fcc_X();'),'AKD318','Fcc_X'],
 ['METHOD without PUBLIC',conta.replace('PUBLIC Int Fcc_N','Int Fcc_N')+program(''),'AKD318','Fcc_N'],
 ['METHOD repeated',conta.replace('PUBLIC Int $VR_N;','PUBLIC Int $VR_N; PUBLIC Void Fcc_N() :: ::EFcc')+program(''),'AKD318','Fcc_N'],
 ['METHOD of NEW',conta+program('Psh >> NEW Conta(1).Fcc_N();'),null],
 ['METHOD of an Int',conta+program('Int $VR_I; $VR_I.Fcc_N();'),'AKD318','Fcc_N'],
 ['METHOD as FBACK','FBACK Int Acao();\n'+conta+'Void Fcc_F(Acao $VR_F) :: ::EFcc\n'+program(nova+'Fcc_F($VR_C.Fcc_N());'),'AKD316','Fcc_N'],
 ['METHOD this in a function',conta+program('Psh >> "ação"; this.$VR_N=1;'),'AKD318','this'],
 ['METHOD this assigned',conta.replace('this.$VR_N=$VR_X','this=NULL')+program(''),'AKD318','this'],
 ['METHOD this spelling',conta.replace('ret this','ret THIS')+program(''),'AKD318','THIS'],
 ['METHOD constructor with a type',conta.replace('PUBLIC Conta(','PUBLIC Void Conta(')+program(''),'AKD318','Conta'],
 ['METHOD argument type',conta+program('Conta $VR_C = NEW Conta("ação");'),'AKD304','"ação"'],
 ['METHOD body semicolon',conta.replace('ret this.$VR_N;','ret this.$VR_N')+program(''),'AKD201','',';'],
);
const filha=conta+'CLASS Filha EXTENDS Conta :: PUBLIC Int $VR_M; /* ação 😀 */ PUBLIC Filha() :: SUPER(1); this.$VR_M=2; ::EFcc\n::ECLASS\n';
cases.push(
 ['INHERIT valid',filha+program('Conta $VR_C = NEW Filha(); Psh >> $VR_C.Fcc_N();'),null],
 ['INHERIT base that is not a class','/* ação */ CLASS B EXTENDS Int :: ::ECLASS\n'+program(''),'AKD318','Int'],
 ['INHERIT base declared later','CLASS B EXTENDS C :: ::ECLASS\nCLASS C :: PUBLIC Int $VR_N; ::ECLASS\n'+program(''),'AKD318','C'],
 ['INHERIT two bases',filha.replace('EXTENDS Conta','EXTENDS Conta, Conta')+program(''),'AKD318',','],
 ['INHERIT repeated attribute',filha.replace('PUBLIC Int $VR_M;','PUBLIC Int $VR_M; PUBLIC Str $VR_N;')+program(''),'AKD318','$VR_N'],
 ['INHERIT repeated method',filha.replace('PUBLIC Int $VR_M;','PUBLIC Int $VR_M; PUBLIC Void Fcc_N() :: ::EFcc')+program(''),'AKD318','Fcc_N'],
 ['INHERIT without SUPER',filha.replace('SUPER(1); ','')+program(''),'AKD318','Filha'],
 ['INHERIT late SUPER',filha.replace('SUPER(1); this.$VR_M=2;','this.$VR_M=2; SUPER(1);')+program(''),'AKD318','SUPER'],
 ['INHERIT SUPER in a function',conta+program('Psh >> "ação"; SUPER(1);'),'AKD318','SUPER'],
 ['INHERIT spelling',filha.replace('EXTENDS','extends')+program(''),'AKD318','extends'],
 ['INHERIT misplaced EXTENDS',conta.replace('PUBLIC Int $VR_N;','EXTENDS Conta;')+program(''),'AKD318','EXTENDS'],
 ['INHERIT ancestor to derived',filha+program('Conta $VR_C; Filha $VR_F = $VR_C;'),'AKD304','$VR_C'],
 ['INHERIT SUPER argument type',filha.replace('SUPER(1)','SUPER("ação")')+program(''),'AKD304','"ação"'],
);
const forma='ABSTRACT CLASS Forma ::\n PUBLIC ABSTRACT Int Fcc_AREA(); /* ação 😀 */ PUBLIC VIRT Int Fcc_LADOS() :: ret 0; ::EFcc\n PUBLIC Void Fcc_C() :: ::EFcc\n::ECLASS\n';
const quadrado=forma+'CLASS Quadrado EXTENDS Forma :: /* ação 😀 */ PUBLIC OVRD Int Fcc_AREA() :: ret 1; ::EFcc PUBLIC OVRD FINAL Int Fcc_LADOS() :: ret SUPER.Fcc_LADOS()+4; ::EFcc\n::ECLASS\n';
cases.push(
 ['VIRTUAL valid',quadrado+program('Forma $VR_F = NEW Quadrado(); Psh >> $VR_F.Fcc_LADOS();'),null],
 ['VIRTUAL without OVRD',quadrado.replace('OVRD Int Fcc_AREA','Int Fcc_AREA')+program(''),'AKD318','Fcc_AREA'],
 ['VIRTUAL repeated common method',quadrado.replace('OVRD Int Fcc_AREA','Void Fcc_C')+program(''),'AKD318','Fcc_C'],
 ['VIRTUAL OVRD without a base method',quadrado.replace('OVRD Int Fcc_AREA','OVRD Int Fcc_ARAE')+program(''),'AKD318','Fcc_ARAE'],
 ['VIRTUAL signature',quadrado.replace('OVRD Int Fcc_AREA()','OVRD Int Fcc_AREA(Int $VR_X)')+program(''),'AKD318','Fcc_AREA'],
 ['VIRTUAL FINAL method',quadrado+'CLASS B EXTENDS Quadrado :: /* ação */ PUBLIC OVRD Int Fcc_LADOS() :: ret 1; ::EFcc ::ECLASS\n'+program(''),'AKD318','Fcc_LADOS'],
 ['VIRTUAL FINAL class',quadrado.replace('CLASS Quadrado','FINAL CLASS Quadrado')+'CLASS B EXTENDS Quadrado :: ::ECLASS\n'+program(''),'AKD318','Quadrado'],
 ['VIRTUAL NEW of an ABSTRACT CLASS',quadrado+program('Psh >> "ação"; Forma $VR_F = NEW Forma();'),'AKD318','Forma'],
 ['VIRTUAL missing abstract method',quadrado.replace('OVRD Int Fcc_AREA','Int Fcc_ZERO')+program(''),'AKD318','Quadrado'],
 ['VIRTUAL abstract method in a common CLASS',forma.replace('ABSTRACT CLASS','CLASS')+program(''),'AKD318','Fcc_AREA'],
 ['VIRTUAL abstract method with a body',forma.replace('Fcc_AREA();','Fcc_AREA() :: ret 1; ::EFcc')+program(''),'AKD318','::'],
 ['VIRTUAL attribute',quadrado.replace('OVRD Int Fcc_AREA','VIRT Int $VR_X; PUBLIC OVRD Int Fcc_AREA')+program(''),'AKD318','VIRT'],
 ['VIRTUAL FINAL without OVRD',quadrado.replace('OVRD Int Fcc_AREA','FINAL Int Fcc_AREA')+program(''),'AKD318','FINAL'],
 ['VIRTUAL combination',quadrado.replace('OVRD FINAL','VIRT OVRD')+program(''),'AKD318','OVRD'],
 ['VIRTUAL SUPER of an abstract method',quadrado.replace('SUPER.Fcc_LADOS','SUPER.Fcc_AREA')+program(''),'AKD318','Fcc_AREA'],
 ['VIRTUAL SUPER in a function',quadrado+program('Psh >> "ação"; SUPER.Fcc_LADOS();'),'AKD318','SUPER'],
 ['VIRTUAL SUPER attribute',quadrado.replace('SUPER.Fcc_LADOS()','SUPER.$VR_X')+program(''),'AKD318','$VR_X'],
 ['VIRTUAL spelling',quadrado.replace('OVRD FINAL','OVERRIDE FINAL')+program(''),'AKD318','OVERRIDE'],
);
const recebe='Void Fcc_F(Int $VR_X[]) :: ::EFcc\n';
cases.push(
 ['LIST valid',program('List<Int> $VR_L; $VR_L.Fcc_ADD(1); $VR_L[0]+=2; $VR_L.Fcc_SORT(); Psh >> $VR_L[0];'),null],
 ['LIST without type',program('Psh >> "ação 😀"; List $VR_L;'),'AKD319','List'],
 ['LIST item type',program('List<Matrix> $VR_L;'),'AKD319','Matrix'],
 ['LIST printed',program('List<Int> $VR_L; Psh >> $VR_L;'),'AKD319',';'],
 ['LIST unknown method',program('List<Int> $VR_L; $VR_L.Fcc_X();'),'AKD319','Fcc_X'],
 ['LIST extra index',program('List<Int> $VR_L; Psh >> $VR_L[0][1];'),'AKD319','['],
 ['LIST sort without function',program('List<Bool> $VR_L; $VR_L.Fcc_SORT();'),'AKD319','Fcc_SORT'],
 ['MAP valid',program('Map<Str, Int> $VR_M; $VR_M["ação 😀"]=1; $VR_M["ação 😀"]+=2; FOREACH Str $VR_K IN $VR_M :: Psh >> $VR_K >> $VR_M[$VR_K]; ::EFOREACH'),null],
 ['MAP without types',program('Psh >> "ação 😀"; Map $VR_M;'),'AKD321','Map'],
 ['MAP key type',program('Map<Double, Int> $VR_M;'),'AKD321','Double'],
 ['MAP value type',program('Map<Str, Matrix> $VR_M;'),'AKD321','Matrix'],
 ['MAP printed',program('Map<Str, Int> $VR_M; Psh >> $VR_M;'),'AKD321',';'],
 ['MAP unknown method',program('Map<Str, Int> $VR_M; $VR_M.Fcc_ADD(1);'),'AKD321','Fcc_ADD'],
 ['MAP extra index',program('Map<Str, Int> $VR_M; Psh >> $VR_M["a"][1];'),'AKD321','['],
 ['MAP item by REF','Void Fcc_R(REF Int $VR_X) :: ret; ::EFcc\n'+program('Map<Str, Int> $VR_M; Fcc_R(REF $VR_M["a"]);'),'AKD321','['],
 ['MAP key value',program('Map<Str, Int> $VR_M; $VR_M[7]=1;'),'AKD304','7'],
 ['FOREACH type',program('FOREACH Int $VR_X IN 3 :: ::EFOREACH'),'AKD321','3'],
 ['FOREACH without type',program('List<Int> $VR_L; FOREACH $VR_X IN $VR_L :: ::EFOREACH'),'AKD321','$VR_X'],
 ['FOREACH delimiter',program('List<Int> $VR_L; FOREACH Int $VR_X IN $VR_L :: Psh >> 1; :EFOREACH'),'AKD101',':','::'],
 ['TRY valid',program('TRY :: THROW "ação 😀"; ::ETRY CATCH Error $VR_E :: Psh >> $VR_E.$VR_MESSAGE >> $VR_E.$VR_LINE >> $VR_E.$VR_CODE; ::ECATCH'),null],
 ['TRY without CATCH',program('TRY :: ::ETRY ret 1;'),'AKD320','ret'],
 ['TRY CATCH alone',program('CATCH Error $VR_E :: ::ECATCH'),'AKD320','CATCH'],
 ['TRY FINALLY',program('TRY :: ::ETRY CATCH Error $VR_E :: ::ECATCH FINALLY :: ::EFINALLY'),'AKD320','FINALLY'],
 ['TRY THROW type',program('THROW 1;'),'AKD304','1'],
 ['TRY CATCH field',program('TRY :: ::ETRY CATCH Error $VR_E :: Psh >> $VR_E.$VR_X; ::ECATCH'),'AKD313','$VR_X'],
 ['TRY delimiter',program('TRY :: Psh >> 1; :ETRY CATCH Error $VR_E :: ::ECATCH'),'AKD101',':','::'],
 ['LIST value',program('List<Int> $VR_L; $VR_L.Fcc_ADD("a");'),'AKD304','"a"'],
 ['ARRAY valid',recebe+program('Int $VR_N=2; Int $VR_A[$VR_N]; Double $VR_M[3][4]; Fcc_F($VR_A); Psh >> "ação" >> Fcc_LEN($VR_M);'),null],
 ['ARRAY size type',program('Psh >> "ação 😀"; Int $VR_A[2.5];'),'AKD305','2.5'],
 ['ARRAY three dimensions',program('Int $VR_A[2][2][2];'),'AKD305','['],
 ['ARRAY extra index',program('Int $VR_A[1+1]; Psh >> $VR_A[0][1];'),'AKD305','['],
 ['ARRAY sized parameter','Void Fcc_F(Int $VR_X[2]) :: ::EFcc\n'+program(''),'AKD305','2'],
 ['ARRAY element argument',recebe+program('Fcc_F(1);'),'AKD304','1'],
 ['ARRAY argument type',recebe+program('Double $VR_D[2]; Fcc_F($VR_D);'),'AKD304','$VR_D'],
);
const dobrar='Void Fcc_DOBRAR(REF Int $VR_X) :: $VR_X=$VR_X*2; ::EFcc\n';
cases.push(
 ['REF valid',dobrar+program('Int $VR_A=5; Fcc_DOBRAR(REF $VR_A); Psh >> "ação" >> $VR_A;'),null],
 ['REF missing in call',dobrar+program('Int $VR_A; Psh >> "ação 😀"; Fcc_DOBRAR($VR_A);'),'AKD315','$VR_A','REF '],
 ['REF literal',dobrar+program('Fcc_DOBRAR(REF 5);'),'AKD315','5'],
 ['REF local variable',program('Int $VR_A; REF Int $VR_B=$VR_A;'),'AKD315','REF'],
 ['REF array parameter','Void Fcc_F(REF Int $VR_X[]) :: ::EFcc\n'+program(''),'AKD315','['],
 ['REF constant',dobrar+program('CONST Int $VR_K=5; Fcc_DOBRAR(REF $VR_K);'),'AKD311','$VR_K'],
 ['REF argument type',dobrar+program('Double $VR_D; Fcc_DOBRAR(REF $VR_D);'),'AKD304','$VR_D'],
);
const acao='FBACK Int Acao(Int $VR_A);\nInt Fcc_ECO(Int $VR_A) :: ret $VR_A; ::EFcc\nInt Fcc_F(Acao $VR_F) :: ret $VR_F(1); ::EFcc\n';
cases.push(
 ['FBACK valid',acao+program('Psh >> "ação" >> Fcc_F(Fcc_ECO);'),null],
 ['FBACK quoted name',acao+program('Psh >> "ação 😀" >> Fcc_F("Fcc_ECO");'),'AKD316','"Fcc_ECO"'],
 ['FBACK signature',acao+program('Psh >> Fcc_F(Fcc_F);'),'AKD316','Fcc_F'],
 ['FBACK local variable',acao+program('Acao $VR_X;'),'AKD316','Acao'],
 ['FBACK stored',acao+'Int Fcc_H(Acao $VR_F) :: Int $VR_N=$VR_F; ret 0; ::EFcc\n'+program(''),'AKD316','$VR_F'],
 ['FBACK semicolon','FBACK Int Acao()\n'+program(''),'AKD201','',';'],
);
cases.push(['function name repeats prefix','Int Fcc_Fcc() :: ret 1; ::EFcc\n'+program('Psh >> "ação";'),'AKD202','Fcc_Fcc']);
(async()=>{let passed=0;for(const [name,src,code,fragment,replacement] of cases){try{const r=await validate(compiler,src);if(!code){assert.equal(r.error,null);}else{assert.equal(r.error.code,1);const d=r.diagnostic;assert.ok(d&&d.structured);assert.equal(explain(d).code,code);const range=sourceOffsets(src,d);assert.ok(range);assert.equal(src.slice(...range),fragment);if(replacement!==undefined){const f=suggestedFix(src,d);assert.ok(f);assert.equal(f.replacement,replacement);const fixed=src.slice(0,f.start)+f.replacement+src.slice(f.end);const check=await validate(compiler,fixed);assert.equal(check.error,null,check.stderr);}else assert.equal(suggestedFix(src,d),null);}console.log('PASS:',name);passed++;}catch(e){console.error('FAIL:',name,e);process.exitCode=1;}}
try{for(const prefix of ['akdLang','Akade']){const d=parseError(prefix+': erro: linha 3: esperado \'>>\' (encontrado: >)\n');assert.equal(d.line,2);assert.equal(d.token,'>');assert.equal(d.structured,false);assert.equal(sourceOffsets('abc',d),null);}console.log('PASS: legacy parser');passed++;}catch(e){console.error(e);process.exitCode=1;}
if(process.argv[3]){try{const r=await validate(path.resolve(process.argv[3]),program('Psh > 1;'));assert.equal(r.error.code,1);assert.equal(r.diagnostic.structured,false);assert.equal(explain(r.diagnostic).code,'AKD201');console.log('PASS: previous compiler fallback');passed++;}catch(e){console.error(e);process.exitCode=1;}}
console.log(`${passed}/${cases.length+1+(process.argv[3]?1:0)} diagnostic tests passed`);})();
