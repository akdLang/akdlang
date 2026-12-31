"""Limits of memory: the default, 1 GiB for each group and 4 GiB for the objects
of the libraries, and AKDLANG_MEMORY, in MiB. The comment in the program is read
by qa/libraries/servidores.py, which sets the variable."""


def register(case):
    def check(group, name, body, expected='', err=None, header='', functions='', memory=None):
        comment = '' if memory is None else f' // AKDLANG_MEMORY={memory}'
        case(f'GEN{group}', name, source=f'{header}{functions}Int Fcc_MAIN() ::{comment}\n{body}\nret 0;\n::EFcc\n', expected=expected, rc=2 if err else 0, err=err)

    # Each one was refused by the old limit of 64 MiB, or 256 MiB in the list.
    string = 'CALL_LIB AKSTR;\n'
    check(537, 'texto-acima-de-64-mib', 'Str $VR_A=Fcc_STRREPEAT("abcdefgh",5000000); Str $VR_B=Fcc_STRREPEAT("xbcdefgh",5000000); Psh >> Fcc_STRBYTES($VR_A+$VR_B);', '80000000', header=string)
    check(537, 'array-acima-de-64-mib', 'Int $VR_A[20000000]; $VR_A[19999999]=7; Psh >> $VR_A[19999999] >> $VR_A[0] >> Fcc_LEN($VR_A);', '7020000000')
    check(537, 'lista-acima-de-256-mib', 'StrList $VR_L=Fcc_LISTNEW(); Str $VR_S=Fcc_STRREPEAT("abcdefgh",5000000); Int $VR_I; FOR $VR_I=0; $VR_I<8; $VR_I++ :: Fcc_LISTADD($VR_L,$VR_S); ::EFOR Psh >> Fcc_LISTLEN($VR_L);', '8', header=string)
    # Few large objects, since the campaign also collects at every instruction.
    fields = ' '.join(f'PUBLIC Int $VR_F{i};' for i in range(8000))
    node = f'CLASS N ::\n {fields}\n PUBLIC N $VR_P;\n::ECLASS\n'
    chain = 'N $VR_L; Int $VR_I; FOR $VR_I=0; $VR_I<1100; $VR_I++ :: N $VR_X=NEW N(); $VR_X.$VR_F7999=$VR_I; $VR_X.$VR_P=$VR_L; $VR_L=$VR_X; ::EFOR Psh >> $VR_L.$VR_F7999 >> " " >> $VR_L.$VR_P.$VR_F7999;'
    check(537, 'objetos-acima-de-64-mib', chain, '1099 1098', functions=node)
    check(537, 'objetos-no-limite-menor', chain, err='limite de memoria de objetos excedido', functions=node, memory=64)
    vectors = 'V $VR_L; Int $VR_I; FOR $VR_I=0; $VR_I<1100; $VR_I++ :: V $VR_X; Vector $VT_A[8192]; $VT_A[8191]=$VR_I; $VR_X.$VT_V=$VT_A; $VR_X.$VR_P=$VR_L; $VR_L=$VR_X; ::EFOR Psh >> $VR_L.$VT_V[8191] >> " " >> $VR_L.$VR_P.$VT_V[8191];'
    check(537, 'vetores-acima-de-64-mib', vectors, '1099 1098', functions='LIVE STRUCT V :: Vector $VT_V; V $VR_P; ::ESTRUCT\n')
    check(537, 'vetores-no-limite-menor', vectors, err='limite de memoria AKTRIX excedido', functions='LIVE STRUCT V :: Vector $VT_V; V $VR_P; ::ESTRUCT\n', memory=64)
    # The old limit was 8192 numbers in use.
    fields = ' '.join(f'PUBLIC BigInt $VR_B{i};' for i in range(100))
    values = ' '.join(f'$VR_X.$VR_B{i}=Fcc_BIGFACT({i});' for i in range(100))
    check(537, 'nove-mil-bigint', f'N $VR_L; Int $VR_I; FOR $VR_I=0; $VR_I<90; $VR_I++ :: N $VR_X=NEW N(); {values} $VR_X.$VR_P=$VR_L; $VR_L=$VR_X; ::EFOR Psh >> $VR_L.$VR_P.$VR_B5;', '120', header='CALL_LIB AKMAG;\n', functions=f'CLASS N ::\n {fields}\n PUBLIC N $VR_P;\n::ECLASS\n')

    # Garbage of 1 MB at a time does not reach the limit, even with little room.
    loop = 'Str $VR_A; Int $VR_I; FOR $VR_I=0; $VR_I<200; $VR_I++ :: $VR_A=Fcc_STRREPEAT("abcdefghij",100000); ::EFOR Psh >> Fcc_STRBYTES($VR_A);'
    check(537, 'lixo-com-pouca-memoria', loop, '1000000', header=string, memory=4)
    check(537, 'lixo-com-muito-vivo', 'Str $VR_B=Fcc_STRREPEAT("abcdefghij",2000000); '+loop, '1000000', header=string, memory=24)

    # The objects of the libraries: 122 MiB in use, of 128, and 200 lists of 1 MiB.
    fill = 'Str $VR_S=Fcc_STRREPEAT("abcdefgh",131000); StrList $VR_L=Fcc_LISTNEW(); Int $VR_I; FOR $VR_I=0; $VR_I<122; $VR_I++ :: Fcc_LISTADD($VR_L,$VR_S); ::EFOR '
    check(537, 'lixo-de-biblioteca', fill+'FOR $VR_I=0; $VR_I<200; $VR_I++ :: StrList $VR_M=Fcc_LISTNEW(); Fcc_LISTADD($VR_M,$VR_S); ::EFOR Psh >> Fcc_LISTLEN($VR_L);', '122', header=string, memory=32)
    kept = 'Str $VR_S=Fcc_STRREPEAT("abcdefgh",131000); StrList $VR_L=Fcc_LISTNEW(); Int $VR_I; FOR $VR_I=0; $VR_I<%d; $VR_I++ :: Fcc_LISTADD($VR_L,$VR_S); ::EFOR Psh >> Fcc_LISTLEN($VR_L);'
    check(537, 'biblioteca-quatro-vezes', kept % 7, '7', header=string, memory=2)
    check(537, 'biblioteca-acima-de-quatro-vezes', kept % 9, err='limite de memoria de objetos de biblioteca excedido', header=string, memory=2)

    text = 'Str $VR_A=Fcc_STRREPEAT("a",1048575); Psh >> Fcc_STRBYTES($VR_A);'
    check(537, 'um-mib-exato', text, '1048575', header=string, memory=1)
    check(537, 'um-mib-excedido', text.replace('1048575', '1048576'), err='limite de memoria Str excedido', header=string, memory=1)
    check(537, 'acima-do-padrao', 'Int $VR_A[150000000]; Psh >> Fcc_LEN($VR_A);', '150000000', memory=2048)
    check(537, 'padrao-excedido', 'Int $VR_A[134217729];', err='limite de memoria de arrays excedido')
    check(537, 'padrao-exato', 'Int $VR_A[134217728]; Psh >> Fcc_LEN($VR_A);', '134217728')
    check(537, 'texto-de-um-gib', 'Str $VR_A=Fcc_STRREPEAT("a",1073741824);', err='limite de memoria Str excedido', header=string, memory=4096)
    check(537, 'variavel-vazia', 'Psh >> 1;', '1', memory='')
    check(537, 'maior-valor', 'Psh >> 1;', '1', memory=1048576)
    for name, value in [('zero', '0'), ('negativo', '-5'), ('texto', 'abc'), ('unidade', '64M'), ('fracao', '1.5'), ('acima', '1048577'), ('enorme', '99999999999999999999'), ('sinal', '+64')]:
        check(537, 'rejeita-'+name, 'Psh >> 1;', err='AKDLANG_MEMORY requer MiB entre 1 e 1048576', memory=value)
