#!/usr/bin/env python3
"""Native GC black-box tests; no changes to akdLang syntax."""
import argparse, os, pathlib, re, resource, subprocess, tempfile
os.environ['AKDLANG_LANG'] = 'C'  # the tests check the reference texts
p=argparse.ArgumentParser(); p.add_argument('--compiler',default='./akdlangc'); p.add_argument('--baseline'); a=p.parse_args()
compiler=str(pathlib.Path(a.compiler).resolve()); baseline=str(pathlib.Path(a.baseline).resolve()) if a.baseline else None
libs='CALL_LIB AKTRIX;\nCALL_LIB AKMAG;\nCALL_LIB AKCOMPLEX;\nCALL_LIB AKFILE;\n'
def program(body,extra=''): return libs+'Int Fcc_MAIN () ::\n'+body+'\nret 0;\n::EFcc\n'+extra
cases=[]
def add(name,body,out,extra='',**kw): cases.append((name,program(body,extra),out,kw))
add('matrix_10000', 'Matrix $VT_A; Int $VR_I=0; WHILE $VR_I<10000 :: $VT_A=Fcc_IDENTITY(90); $VR_I++; ::EWHILE Psh >> $VT_A[89][89] \\L;', '1\n', limit=32, old='limite de memoria AKTRIX', reclaimed=9900)
add('vector_10000','Int $VR_I=0; WHILE $VR_I<10000 :: Vector $VT_V[8192]; $VT_V[8191]=9; $VR_I++; ::EWHILE Psh >> $VT_V[8191] \\L;', '9\n',limit=32,old='limite de memoria AKTRIX',reclaimed=9900)
add('bigint_100000','BigInt $VR_A=Fcc_BIGINT("0"); BigInt $VR_ONE=Fcc_BIGINT("1"); Int $VR_I=0; WHILE $VR_I<100000 :: $VR_A=Fcc_BIGADD($VR_A,$VR_ONE); $VR_I++; ::EWHILE Psh >> $VR_A \\L;', '100000\n', limit=32,old='limite de objetos',reclaimed=99000)
add('rat_25000','BigRat $VR_A=Fcc_BIGRAT("0"); BigRat $VR_B=Fcc_BIGRAT("1/3"); Int $VR_I=0; WHILE $VR_I<25000 :: $VR_A=Fcc_RATADD($VR_A,$VR_B); $VR_I++; ::EWHILE Psh >> $VR_A \\L;', '25000/3\n', limit=32,old='limite de objetos',reclaimed=24000)
add('complex_25000','Complex $VR_A=Fcc_COMPLEX(0,0); Complex $VR_B=Fcc_COMPLEX(1,2); Int $VR_I=0; WHILE $VR_I<25000 :: $VR_A=Fcc_CADD($VR_A,$VR_B); $VR_I++; ::EWHILE Psh >> $VR_A \\L;', '(25000+50000i)\n',limit=32,old='limite de objetos',reclaimed=24000)
add('string_100000','Str $VR_A; Int $VR_I=0; WHILE $VR_I<100000 :: $VR_A="'+('x'*1024)+'"+"y"; $VR_I++; ::EWHILE Psh >> ($VR_A=="'+('x'*1024)+'y") \\L;', '1\n',limit=32,old='limite de memoria Str',reclaimed=99000)
add('file_70000','File $VR_H=Fcc_OPEN("input.txt","r"); Str $VR_L; Int $VR_N=0; WHILE Fcc_READLINE($VR_H,$VR_L) :: $VR_N++; ::EWHILE Fcc_CLOSE($VR_H); Psh >> $VR_N \\L;', '70000\n', file=True,limit=32,old='limite de memoria Str',reclaimed=69000)
add('matrix_alias','Matrix $VT_A=Fcc_IDENTITY(2); Matrix $VT_B=$VT_A; $VT_A=Fcc_IDENTITY(3); $VT_B[0][1]=7; Psh >> $VT_B[0][1] >> " " >> $VT_A[0][1] \\L;', '7 0\n')
add('aliases_all','Str $VR_A="a"+"b"; Str $VR_S=$VR_A; BigInt $VR_B=Fcc_BIGINT("42"); BigInt $VR_C=$VR_B; BigRat $VR_Q=Fcc_BIGRAT("2/3"); BigRat $VR_R=$VR_Q; Complex $VR_Z=Fcc_COMPLEX(3,4); Complex $VR_W=$VR_Z; $VR_A="x"+"y"; $VR_B=Fcc_BIGINT("9"); $VR_Q=Fcc_BIGRAT("0"); $VR_Z=Fcc_COMPLEX(0,0); Psh >> $VR_S >> " " >> $VR_C >> " " >> $VR_R >> " " >> $VR_W \\L;', 'ab 42 2/3 (3+4i)\n')
add('temporary_str_argument','Psh >> Fcc_JOIN("a"+"b",Fcc_TEMP()) \\L;', 'abcd\n','Str Fcc_TEMP() :: Str $VR_X="c"+"d"; ret $VR_X; ::EFcc\nStr Fcc_JOIN(Str $VR_A,Str $VR_B) :: ret $VR_A+$VR_B; ::EFcc')
add('temporary_big_argument','Psh >> Fcc_BIGADD(Fcc_BIGINT("123"),Fcc_TEMP()) \\L;', '130\n','BigInt Fcc_TEMP() :: BigInt $VR_B=Fcc_BIGINT("7"); ret $VR_B; ::EFcc')
add('nested_assignment','Matrix $VT_A[2][2]={{1,2},{3,4}}; $VT_A[0][1]=Fcc_TEMP(); Psh >> $VT_A[0][1] \\L;', '77\n','Double Fcc_TEMP() :: Matrix $VT_B=Fcc_IDENTITY(5); ret 77; ::EFcc')
add('nested_initializer','Matrix $VT_A[2][2]={{Fcc_TEMP(),2},{3,4}}; Psh >> $VT_A[0][0] \\L;', '77\n','Double Fcc_TEMP() :: Matrix $VT_B=Fcc_IDENTITY(5); ret 77; ::EFcc')
add('recursive_return','Psh >> Fcc_REC(500) \\L;', '501\n','BigInt Fcc_REC(Int $VR_N) :: BigInt $VR_ONE=Fcc_BIGINT("1"); IF $VR_N==0 :: ret $VR_ONE; ::EIF ret Fcc_BIGADD($VR_ONE,Fcc_REC($VR_N-1)); ::EFcc')
add('loop_for','BigInt $VR_N=Fcc_BIGINT("0"); Int $VR_I; FOR $VR_I=0; $VR_I<1000; $VR_I++ :: $VR_N=Fcc_BIGADD($VR_N,Fcc_BIGINT("1")); ::EFOR Psh >> $VR_N \\L;', '1000\n')
add('live_matrix_limit','Psh >> Fcc_REC(1100);',None,'Int Fcc_REC(Int $VR_N) :: Matrix $VT_A=Fcc_IDENTITY(90); IF $VR_N==0 :: ret 0; ::EIF ret Fcc_REC($VR_N-1)+$VT_A[0][0]; ::EFcc',error='limite de memoria AKTRIX')
common=libs; libs+='CLASS N :: PUBLIC BigInt $VR_V; PUBLIC N $VR_P; ::ECLASS\n'
add('live_advanced_limit','N $VR_L; Int $VR_I; FOR $VR_I=0; $VR_I<=262144; $VR_I++ :: N $VR_A=NEW N(); $VR_A.$VR_V=Fcc_BIGINT("1"); $VR_A.$VR_P=$VR_L; $VR_L=$VR_A; ::EFOR',None,error='limite de objetos')
libs=common
add('decimal_temporaries','BigRat $VR_A=Fcc_BIGRAT("1/3"); Str $VR_S; Int $VR_I=0; WHILE $VR_I<10000 :: $VR_S=Fcc_BIGDECIMAL($VR_A,100); $VR_I++; ::EWHILE Psh >> ($VR_S=="0.'+('3'*100)+'") \\L;', '1\n',limit=32,reclaimed=9900)
add('gmp_large_integer_limbs','BigInt $VR_TWO=Fcc_BIGINT("2"); BigInt $VR_A; Int $VR_I=0; WHILE $VR_I<50000 :: $VR_A=Fcc_BIGPOW($VR_TWO,8192); $VR_I++; ::EWHILE Psh >> Fcc_BIGCMP($VR_A,Fcc_BIGPOW($VR_TWO,8192)) \\L;', '0\n',limit=32,reclaimed=49000)
add('gmp_large_rational_limbs','BigInt $VR_ONE=Fcc_BIGINT("1"); BigInt $VR_DEN=Fcc_BIGPOW(Fcc_BIGINT("2"),8192); BigRat $VR_A; Int $VR_I=0; WHILE $VR_I<50000 :: $VR_A=Fcc_RATFROM($VR_ONE,$VR_DEN); $VR_I++; ::EWHILE Psh >> Fcc_RATCMP($VR_A,Fcc_RATFROM($VR_ONE,$VR_DEN)) \\L;', '0\n',limit=32,reclaimed=49000)
add('no_alloc','Int $VR_A=42; Psh >> $VR_A \\L;', '42\n', noalloc=True)
libs+='CALL_LIB AKFLUX;\n'
add('flux_roots',
    'Matrix $VT_M=Fcc_IDENTITY(2); Psh >> Fcc_SIMPSON("Fcc_F",0,1,2000) >> $VT_M[0][0] \\L;',
    '11\n','Double Fcc_F(Double $VR_X) :: Matrix $VT_A=Fcc_IDENTITY(2); ret $VT_A[1][1]; ::EFcc',
    reclaimed=1000)
libs+='CALL_LIB AKSOLVER;\n'
for method,args in [('NEWTON','1,1e-9,20'),('BISECTION','0,2,1e-9,20'),('SECANT','0,2,1e-9,20')]:
    add('solver_'+method,
        'Matrix $VT_M=Fcc_IDENTITY(2); Int $VR_I=0; Double $VR_R; WHILE $VR_I<1500 :: '
        f'$VR_R=Fcc_{method}("Fcc_F",{args}); $VR_I++; ::EWHILE '
        'Psh >> $VR_R >> $VT_M[1][1] \\L;', '11\n',
        'Double Fcc_F(Double $VR_X) :: Matrix $VT_A=Fcc_IDENTITY(2); ret $VR_X-$VT_A[0][0]; ::EFcc',
        reclaimed=1000)
# LIVE STRUCT: each scenario abandons its objects in a function that returned.
# One more Str requests the collection, so only that Str may stay alive.
libs=('LIVE STRUCT No :: Int $VR_V; No $VR_P; Str $VR_S; Matrix $VT_M; Vector $VT_V; ::ESTRUCT\n'
      'STRUCT Elo :: Anel $VR_A; Int $VR_K; ::ESTRUCT\nLIVE STRUCT Anel :: Int $VR_V; Elo $VR_E; ::ESTRUCT\n')
fill='$VR_A.$VR_S="a"+"b"; Matrix $VT_M[2][2]; $VR_A.$VT_M=$VT_M; Vector $VT_V[3]; $VR_A.$VT_V=$VT_V; '
for name,body,objects in [
    ('simples','No $VR_A; '+fill,4),
    ('proprio','No $VR_A; $VR_A.$VR_P=$VR_A; '+fill,4),
    ('par','No $VR_A; No $VR_B; $VR_A.$VR_P=$VR_B; $VR_B.$VR_P=$VR_A; '+fill,5),
    ('anel','No $VR_A; No $VR_U=$VR_A; Int $VR_I; FOR $VR_I=1; $VR_I<300; $VR_I++ :: No $VR_B; $VR_U.$VR_P=$VR_B; $VR_U=$VR_B; ::EFOR $VR_U.$VR_P=$VR_A; '+fill,303),
    ('por_struct','Elo $VR_E; Anel $VR_A; $VR_E.$VR_A=$VR_A; $VR_A.$VR_E=$VR_E;',1)]:
    add('live_abandono_'+name,'Fcc_F(); Str $VR_Z="y"+"z"; Psh >> $VR_Z \\L;','yz\n','Void Fcc_F() :: '+body+' ::EFcc',objects=objects+1,alive=1)
add('live_abandono_null','No $VR_A; '+fill+'$VT_M=Fcc_N(); $VT_V=Fcc_V(); $VR_A=NULL; Str $VR_Z="y"+"z"; Psh >> $VR_Z \\L;','yz\n',
    'Matrix Fcc_N() :: Matrix $VT_A[1][1]; ret $VT_A; ::EFcc\nVector Fcc_V() :: Vector $VT_A[1]; ret $VT_A; ::EFcc',objects=7,alive=3)
add('live_ciclos_200000','Int $VR_I=0; WHILE $VR_I<100000 :: Fcc_F($VR_I); $VR_I++; ::EWHILE Psh >> $VR_I \\L;','100000\n',
    'Void Fcc_F(Int $VR_N) :: No $VR_A; No $VR_B; $VR_A.$VR_P=$VR_B; $VR_B.$VR_P=$VR_A; $VR_A.$VR_S=Str($VR_N); ::EFcc',limit=32,reclaimed=299000)
add('live_lista_200000','No $VR_L=NULL; Int $VR_I=0; WHILE $VR_I<200000 :: No $VR_A; $VR_A.$VR_V=$VR_I; $VR_A.$VR_P=$VR_L; $VR_L=$VR_A; $VR_I++; ::EWHILE '
    'Int $VR_T; WHILE $VR_L!=NULL :: $VR_T+=$VR_L.$VR_V; $VR_L=$VR_L.$VR_P; ::EWHILE Psh >> $VR_T \\L;','19999900000\n',limit=128,stack=256)
libs='LIVE STRUCT G :: '+' '.join(f'Int $VR_F{i};' for i in range(8191))+' G $VR_P; ::ESTRUCT\n'
add('live_limite','G $VR_L=NULL; Int $VR_I=0; WHILE $VR_I<1000 :: G $VR_A; $VR_A.$VR_P=$VR_L; $VR_L=$VR_A; $VR_I++; ::EWHILE',None,error='limite de memoria LIVE STRUCT excedido')
add('live_limite_simultaneo','Int $VR_I=0; WHILE $VR_I<5000 :: G $VR_A; $VR_A.$VR_P=$VR_A; $VR_I++; ::EWHILE Psh >> $VR_I \\L;','5000\n',limit=32,reclaimed=4900)
# Objects of a CLASS: the same, with NEW.
libs=('LIVE STRUCT Item :: Str $VR_S; ::ESTRUCT\nSTRUCT Par :: Str $VR_S; Item $VR_L; ::ESTRUCT\n'
      'CLASS Obj :: PUBLIC Int $VR_V; PUBLIC Obj $VR_P; PUBLIC Str $VR_S; PUBLIC Par $VR_D; ::ECLASS\n')
for name,body,objects in [
    ('simples','Obj $VR_A=NEW Obj(); $VR_A.$VR_S="a"+"b";',2),
    ('atributos','Obj $VR_A=NEW Obj(); Item $VR_L; $VR_L.$VR_S="a"+"b"; $VR_A.$VR_D.$VR_S="c"+"d"; $VR_A.$VR_D.$VR_L=$VR_L;',4),
    ('proprio','Obj $VR_A=NEW Obj(); $VR_A.$VR_P=$VR_A;',1),
    ('par','Obj $VR_A=NEW Obj(); Obj $VR_B=NEW Obj(); $VR_A.$VR_P=$VR_B; $VR_B.$VR_P=$VR_A;',2),
    ('anel','Obj $VR_A=NEW Obj(); Obj $VR_U=$VR_A; Int $VR_I; FOR $VR_I=1; $VR_I<300; $VR_I++ :: Obj $VR_B=NEW Obj(); $VR_U.$VR_P=$VR_B; $VR_U=$VR_B; ::EFOR $VR_U.$VR_P=$VR_A;',300),
    ('substituido','Obj $VR_A=NEW Obj(); $VR_A=NEW Obj(); $VR_A=NULL;',2)]:
    add('objeto_abandono_'+name,'Fcc_F(); Str $VR_Z="y"+"z"; Psh >> $VR_Z \\L;','yz\n','Void Fcc_F() :: '+body+' ::EFcc',objects=objects+1,alive=1)
add('objeto_declaracao_sem_alocacao','Obj $VR_A; Obj $VR_B=$VR_A; Psh >> ($VR_B==NULL) \\L;','1\n',noalloc=True)
add('objeto_ciclos_200000','Int $VR_I=0; WHILE $VR_I<100000 :: Fcc_F($VR_I); $VR_I++; ::EWHILE Psh >> $VR_I \\L;','100000\n',
    'Void Fcc_F(Int $VR_N) :: Obj $VR_A=NEW Obj(); Obj $VR_B=NEW Obj(); $VR_A.$VR_P=$VR_B; $VR_B.$VR_P=$VR_A; $VR_A.$VR_S=Str($VR_N); ::EFcc',limit=32,reclaimed=299000)
add('objeto_lista_200000','Obj $VR_L; Int $VR_I=0; WHILE $VR_I<200000 :: Obj $VR_A=NEW Obj(); $VR_A.$VR_V=$VR_I; $VR_A.$VR_P=$VR_L; $VR_L=$VR_A; $VR_I++; ::EWHILE '
    'Int $VR_T; WHILE $VR_L!=NULL :: $VR_T+=$VR_L.$VR_V; $VR_L=$VR_L.$VR_P; ::EWHILE Psh >> $VR_T \\L;','19999900000\n',limit=128,stack=256)
libs='CLASS G :: '+' '.join(f'PUBLIC Int $VR_F{i};' for i in range(8191))+' PUBLIC G $VR_P; ::ECLASS\n'
add('objeto_limite','G $VR_L; Int $VR_I=0; WHILE $VR_I<1000 :: G $VR_A=NEW G(); $VR_A.$VR_P=$VR_L; $VR_L=$VR_A; $VR_I++; ::EWHILE',None,error='limite de memoria de objetos excedido')
add('objeto_limite_simultaneo','Int $VR_I=0; WHILE $VR_I<5000 :: G $VR_A=NEW G(); $VR_A.$VR_P=$VR_A; $VR_I++; ::EWHILE Psh >> $VR_I \\L;','5000\n',limit=32,reclaimed=4900)
# Methods and constructors: this keeps the object only during the call.
libs=('CLASS Obj :: PUBLIC Int $VR_V; PUBLIC Obj $VR_P; PUBLIC Str $VR_S; PUBLIC Obj(Str $VR_X) :: this.$VR_S=$VR_X; ::EFcc '
      'PUBLIC Void Fcc_MAIS() :: this.$VR_V++; ::EFcc PUBLIC Void Fcc_LIGA(Obj $VR_O) :: this.$VR_P=$VR_O; $VR_O.$VR_P=this; ::EFcc '
      'PUBLIC Obj Fcc_FILHO() :: Obj $VR_X=NEW Obj("c"); $VR_X.Fcc_LIGA(this); ret $VR_X; ::EFcc ::ECLASS\n')
for name,body,objects in [
    ('construtor','Obj $VR_A=NEW Obj("a"+"b");',2),
    ('this','Obj $VR_A=NEW Obj("a"); $VR_A.Fcc_MAIS();',1),
    ('ciclo','Obj $VR_A=NEW Obj("a"); Obj $VR_B=NEW Obj("b"); $VR_A.Fcc_LIGA($VR_B);',2),
    ('retorno','Obj $VR_A=NEW Obj("a"); $VR_A=$VR_A.Fcc_FILHO();',2)]:
    add('metodo_abandono_'+name,'Fcc_F(); Str $VR_Z="y"+"z"; Psh >> $VR_Z \\L;','yz\n','Void Fcc_F() :: '+body+' ::EFcc',objects=objects+1,alive=1)
add('metodo_chamada_sem_alocacao','Obj $VR_A=NEW Obj("a"); Int $VR_I; FOR $VR_I=0; $VR_I<1000; $VR_I++ :: $VR_A.Fcc_MAIS(); ::EFOR Psh >> $VR_A.$VR_V \\L;','1000\n',objects=1,alive=1)
add('metodo_ciclos_200000','Int $VR_I=0; WHILE $VR_I<100000 :: Fcc_F($VR_I); $VR_I++; ::EWHILE Psh >> $VR_I \\L;','100000\n',
    'Void Fcc_F(Int $VR_N) :: Obj $VR_A=NEW Obj(Str($VR_N)); $VR_A=$VR_A.Fcc_FILHO(); ::EFcc',limit=32,reclaimed=299000)
# Inheritance: references in the block of the base and in that of the derived CLASS.
libs=('CLASS Base :: PUBLIC Str $VR_S; PUBLIC Base $VR_P; PUBLIC Base(Str $VR_X) :: this.$VR_S=$VR_X; ::EFcc ::ECLASS\n'
      'CLASS Filha EXTENDS Base :: '+' '.join(f'PUBLIC Int $VR_K{i};' for i in range(8))+' PUBLIC Str $VR_T; PUBLIC Base $VR_Q; PUBLIC Filha(Str $VR_X) :: SUPER($VR_X); this.$VR_T=$VR_X+"t"; ::EFcc ::ECLASS\n')
for name,body,objects in [
    ('construtores','Filha $VR_A=NEW Filha("a");',2),
    ('como_ancestral','Base $VR_A=NEW Filha("a"); $VR_A=NEW Base("b");',3),
    ('ciclo','Filha $VR_A=NEW Filha("a"); Base $VR_B=NEW Base("b"); $VR_A.$VR_Q=$VR_B; $VR_B.$VR_P=$VR_A;',3)]:
    add('heranca_abandono_'+name,'Fcc_F(); Str $VR_Z="y"+"z"; Psh >> $VR_Z \\L;','yz\n','Void Fcc_F() :: '+body+' ::EFcc',objects=objects+1,alive=1)
add('heranca_vivos','Base $VR_A=NEW Filha("a"); $VR_A.$VR_P=NEW Filha("b"); Str $VR_Z="y"+"z"; Psh >> $VR_A.$VR_S >> $VR_A.$VR_P.$VR_S \\L;','ab\n',objects=5,alive=5)
add('heranca_ciclos_200000','Int $VR_I=0; WHILE $VR_I<100000 :: Fcc_F(Str($VR_I)); $VR_I++; ::EWHILE Psh >> $VR_I \\L;','100000\n',
    'Void Fcc_F(Str $VR_N) :: Filha $VR_A=NEW Filha($VR_N); Filha $VR_B=NEW Filha($VR_N); $VR_A.$VR_Q=$VR_B; $VR_B.$VR_P=$VR_A; ::EFcc',limit=32,reclaimed=499000)
# Polymorphism: the version of the object allocates, in a constructor of the base and with SUPER.Fcc_.
libs=('ABSTRACT CLASS Forma :: PUBLIC Str $VR_S; PUBLIC Forma $VR_P; PUBLIC Forma() :: this.Fcc_INICIA(); ::EFcc PUBLIC ABSTRACT Void Fcc_INICIA(); PUBLIC VIRT Forma Fcc_COPIA() :: ret this; ::EFcc ::ECLASS\n'
      'CLASS Uma EXTENDS Forma :: PUBLIC OVRD Void Fcc_INICIA() :: this.$VR_S="u"+"m"; ::EFcc ::ECLASS\n'
      'CLASS Outra EXTENDS Forma :: '+' '.join(f'PUBLIC Int $VR_K{i};' for i in range(8))+' PUBLIC Forma $VR_Q; PUBLIC OVRD Void Fcc_INICIA() :: this.$VR_Q=NEW Uma(); ::EFcc PUBLIC OVRD Forma Fcc_COPIA() :: Forma $VR_X=NEW Outra(); $VR_X.$VR_P=SUPER.Fcc_COPIA(); ret $VR_X; ::EFcc ::ECLASS\n')
for name,body,objects in [
    ('construtor','Forma $VR_A=NEW Outra();',3),
    ('retorno','Forma $VR_A=NEW Outra(); $VR_A=$VR_A.Fcc_COPIA();',6),
    ('ciclo','Forma $VR_A=NEW Outra(); $VR_A.$VR_P=$VR_A.Fcc_COPIA();',6)]:
    add('polimorfismo_abandono_'+name,'Fcc_F(); Str $VR_Z="y"+"z"; Psh >> $VR_Z \\L;','yz\n','Void Fcc_F() :: '+body+' ::EFcc',objects=objects+1,alive=1)
add('polimorfismo_chamada_sem_alocacao','Forma $VR_A=NEW Uma(); Int $VR_I; FOR $VR_I=0; $VR_I<1000; $VR_I++ :: $VR_A.Fcc_COPIA(); ::EFOR Psh >> $VR_A.$VR_S \\L;','um\n',objects=2,alive=2)
add('polimorfismo_ciclos_200000','Int $VR_I=0; WHILE $VR_I<100000 :: Fcc_F(); $VR_I++; ::EWHILE Psh >> $VR_I \\L;','100000\n',
    'Void Fcc_F() :: Forma $VR_A=NEW Outra(); $VR_A.$VR_P=$VR_A.Fcc_COPIA(); ::EFcc',limit=32,reclaimed=599000)
libs=('CLASS G :: '+' '.join(f'PUBLIC Int $VR_F{i};' for i in range(4000))+' PUBLIC G $VR_P; ::ECLASS\nCLASS H EXTENDS G :: '+' '.join(f'PUBLIC Int $VR_H{i};' for i in range(4191))+' ::ECLASS\n')
add('heranca_limite','H $VR_L; Int $VR_I=0; WHILE $VR_I<1000 :: H $VR_A=NEW H(); $VR_A.$VR_P=$VR_L; $VR_L=$VR_A; $VR_I++; ::EWHILE',None,error='limite de memoria de objetos excedido')
libs=''
add('array_laco_10000','Int $VR_N=8192; Int $VR_I=0; WHILE $VR_I<10000 :: Double $VR_A[$VR_N]; $VR_A[8191]=9; $VR_I++; ::EWHILE Psh >> $VR_A[8191] \\L;','9\n',limit=32,reclaimed=9900)
add('array_abandono','Fcc_F(3); Str $VR_Z="y"+"z"; Psh >> $VR_Z \\L;','yz\n','Void Fcc_F(Int $VR_N) :: Int $VR_A[$VR_N]; Double $VR_B[$VR_N][2]; $VR_A[2]=1; $VR_B[2][1]=1; ::EFcc',objects=3,alive=1)
add('array_fixo_sem_alocacao','Int $VR_A[3]={1,2,3}; Psh >> Fcc_F($VR_A) \\L;','33\n','Int Fcc_F(Int $VR_X[]) :: ret Fcc_LEN($VR_X)*10+$VR_X[2]; ::EFcc',noalloc=True)
add('array_limite','Psh >> Fcc_F(1100);',None,'Int Fcc_F(Int $VR_N) :: Int $VR_A[8193]; IF $VR_N==0 :: ret 0; ::EIF ret Fcc_F($VR_N-1)+$VR_A[0]; ::EFcc',error='limite de memoria de arrays excedido')
add('ref_sem_alocacao','Int $VR_A=1; Int $VR_V[2]; Fcc_F(REF $VR_A); Fcc_F(REF $VR_V[1]); Psh >> $VR_A >> $VR_V[1] \\L;','21\n','Void Fcc_F(REF Int $VR_X) :: $VR_X++; ::EFcc',noalloc=True)
add('ref_str_100000','Str $VR_S; Int $VR_I=0; WHILE $VR_I<100000 :: Fcc_F(REF $VR_S); $VR_I++; ::EWHILE Psh >> $VR_S \\L;','ab\n','Void Fcc_F(REF Str $VR_X) :: $VR_X="a"+"b"; ::EFcc',limit=32,reclaimed=99000)
passed=0; failed=0; comparisons=0
with tempfile.TemporaryDirectory() as tmp:
    d=pathlib.Path(tmp); (d/'input.txt').write_bytes((b'x'*1024+b'\n')*70000)
    for name,source,out,kw in cases:
        try:
            src=d/(name+'.akdl'); src.write_text(source); exe=d/'prog'
            subprocess.run([compiler,str(src),'-o',str(exe)],check=True,capture_output=True,timeout=20)
            modes=['normal'] if kw.get('error') or kw.get('limit') else ['normal','stress']
            for mode in modes:
                env=dict(os.environ,AKDLANG_GC_STATS='1',AKDLANG_GC_STRESS='1' if mode=='stress' else '0')
                if kw.get('error'): env['AKDLANG_MEMORY']='64' # so that the limits are reached soon
                def cap():
                    if kw.get('limit'): resource.setrlimit(resource.RLIMIT_AS,(kw['limit']*1024**2,)*2)
                    if kw.get('stack'): resource.setrlimit(resource.RLIMIT_STACK,(kw['stack']*1024,)*2)
                r=subprocess.run([str(exe)],cwd=d,env=env,preexec_fn=cap,capture_output=True,text=True,timeout=30)
                if kw.get('error'): assert r.returncode==2 and kw['error'] in r.stderr,(r.returncode,r.stderr)
                else:
                    assert r.returncode==0 and r.stdout==out,(r.returncode,r.stdout,r.stderr)
                    m=re.search(r'AKD_GC cycles=(\d+) allocated=(\d+) reclaimed=(\d+) live=(\d+) payload_bytes=(\d+) peak_payload_bytes=(\d+)',r.stderr); assert m,r.stderr
                    c,al,fr,live,b,peak=map(int,m.groups()); assert al==fr+live
                    if kw.get('reclaimed'): assert fr>=kw['reclaimed'] and c>0,(fr,c)
                    if kw.get('objects'): assert al==kw['objects'] and (mode=='normal' or live==kw['alive']),(al,live)
                    if kw.get('noalloc'): assert al==fr==live==c==0
                    print(f'  {mode}: {m.group(0)}')
                passed+=1; print(f'PASS {name} [{mode}]')
            if baseline and kw.get('old'):
                subprocess.run([baseline,str(src),'-o',str(exe)],check=True,capture_output=True,timeout=20)
                r=subprocess.run([str(exe)],cwd=d,capture_output=True,text=True,timeout=30)
                assert r.returncode==2 and kw['old'] in r.stderr,(r.returncode,r.stderr)
                comparisons+=1; print(f'  alpha.6 baseline: {kw["old"]} (expected)')
        except Exception as e:
            failed+=1; print(f'FAIL {name}: {e!r}')
print(f'Memory: {passed} passed, {failed} failed; {comparisons} baseline comparisons')
raise SystemExit(bool(failed))
