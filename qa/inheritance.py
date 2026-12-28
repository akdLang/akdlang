"""Single inheritance, with EXTENDS and SUPER (POO-05).
Expected values are derived from docs/archive/technical/POO-05.md, not from the compiler output.
  inheritance.py FOLDER   writes the programs of one file, for the simulated failures"""
from pathlib import Path
import sys


def register(case):
    def check(group, name, header, body='', expected='', error=None, rc=0, helper='', files=None, stdin=''):
        # rc 1 is refused by the compiler, and rc 2 stops the program.
        case(f'CLASS{group}', name, source=header+'\nInt Fcc_MAIN() ::\n'+body+'\nret 0;\n::EFcc\n'+helper,
             expected=None if rc == 1 else expected, compile_error=rc == 1, rc=rc, err=error, stdin=stdin,
             files={path: text.encode() for path, text in (files or {}).items()})

    def rows(group, header, helper, cases):
        for key, body, out in cases:
            check(group, key, header, body, out, helper=helper)

    def at(line, message, file='case.akdl'):
        return f'/{file}: linha {line}: {message}'

    def cls(name, *members):
        return f'CLASS {name} ::'+''.join(f'\n PUBLIC {m}' for m in members)+'\n::ECLASS\n'

    def types(want, got):
        return f'tipos incompativeis: esperado {want}, recebido {got}'

    lixo = 'VOID Fcc_LIXO() :: Int $VR_I; Str $VR_S; FOR $VR_I=0; $VR_I<600; $VR_I++ :: $VR_S="a"+"b"; ::EFOR ::EFcc\n'
    contrato = ('CLASS Pessoa ::\n    PUBLIC Str $VR_NOME;\n\n    PUBLIC Pessoa(Str $VR_N) ::\n        this.$VR_NOME = $VR_N;\n    ::EFcc\n\n'
                '    PUBLIC VOID Fcc_SAUDAR() ::\n        Psh >> "Oi, " >> this.$VR_NOME \\L;\n    ::EFcc\n::ECLASS\n\n'
                'CLASS Aluno EXTENDS Pessoa ::\n    PUBLIC Str $VR_CURSO;\n\n    PUBLIC Aluno(Str $VR_N, Str $VR_C) ::\n        SUPER($VR_N);\n        this.$VR_CURSO = $VR_C;\n    ::EFcc\n::ECLASS\n\n'
                'VOID Fcc_RECEBER(Pessoa $VR_P) ::\n    $VR_P.Fcc_SAUDAR();\n::EFcc\n')

    # Inherited attributes: every type, with its default, at two levels.
    tipos = 'ENUM Cor :: VERMELHO, VERDE ::EENUM\nSTRUCT Par :: Int $VR_A; Str $VR_B; ::ESTRUCT\nLIVE STRUCT Item :: Int $VR_V; ::ESTRUCT\nCLASS Outra :: PUBLIC Int $VR_V; ::ECLASS\n'
    for key, ty, value, show, default, out in [
        ('int', 'Int', '-7', '{}', '0', '-7'), ('float', 'Float', '0.5', '{}', '0', '0.5'), ('double', 'Double', '-0.25', '{}', '0', '-0.25'), ('bool', 'Bool', 'TRUE', '{}', '0', '1'), ('byte', 'Byte', 'Byte(200)', '{}', '0', '200'),
        ('char', 'Char', "'z'", "({}==Char(0))>>({}=='z')", '10', '01'), ('str', 'Str', '"ação"', '"["+{}+"]"', '[]', '[ação]'), ('enum', 'Cor', 'VERDE', 'Str({})', 'VERMELHO', 'VERDE'),
        ('struct', 'Par', None, '{}.$VR_A>>{}.$VR_B', '0', '4x'), ('live-struct', 'Item', None, '({}==NULL)', '1', '0'), ('objeto', 'Outra', 'NEW Outra()', '({}==NULL)', '1', '0')]:
        put = {'Par': 'Par $VR_P; $VR_P.$VR_A=4; $VR_P.$VR_B="x"; {}=$VR_P;', 'Item': 'Item $VR_P; {}=$VR_P;'}.get(ty, '{}='+str(value)+';')
        read = lambda name: 'Psh >> '+show.replace('{}', '$VR_C.'+name)+'; '
        check(480, 'tipo-'+key, tipos+cls('A', 'Int $VR_X;', ty+' $VR_G;')+cls('B EXTENDS A', ty+' $VR_H;')+cls('C EXTENDS B', 'Int $VR_Y;'),
              'C $VR_C=NEW C(); '+read('$VR_G')+read('$VR_H')+put.format('$VR_C.$VR_G')+' Psh >> "|"; '+read('$VR_G')+read('$VR_H')+put.format('$VR_C.$VR_H').replace(ty+' $VR_P;', ty+' $VR_Q;').replace('$VR_P', '$VR_Q')+' Psh >> "|"; '+read('$VR_G')+read('$VR_H')+'Psh >> $VR_C.$VR_X >> $VR_C.$VR_Y;',
              f'{default}{default}|{out}{default}|{out}{out}00')
    # The blocks around the sizes at which the marks take one more word.
    for sizes in [(1, 1), (7, 1), (8, 1), (9, 1), (1, 7), (1, 8), (8, 8), (9, 9), (16, 17), (0, 3), (3, 0, 2), (0, 0, 1), (7, 1, 1, 9), (8, 9, 7)]:
        header, fields, total = '', [], 0
        for i, n in enumerate(sizes):
            names = [f'$VR_A{i}_{j}' for j in range(n)]
            fields += names
            header += cls(f'K{i}'+(f' EXTENDS K{i-1}' if i else ''), *[f'Int {x};' for x in names], *([] if names or i else ['VOID Fcc_NADA() :: ::EFcc']))
        last = f'K{len(sizes)-1}'
        body = f'{last} $VR_O=NEW {last}(); {last} $VR_Q=NEW {last}();\n'+''.join(f'$VR_O.{x}={k+1}; $VR_Q.{x}={-k-1};\n' for k, x in enumerate(fields))
        body += 'Int $VR_BAD;\n'+''.join(f'IF $VR_O.{x}!={k+1} || $VR_Q.{x}!={-k-1} :: $VR_BAD++; ::EIF\n' for k, x in enumerate(fields))+'Psh >> $VR_BAD;'
        check(480, 'blocos-'+'-'.join(map(str, sizes)), header, body, '0')
    niveis = ''.join(cls(f'N{i}'+(f' EXTENDS N{i-1}' if i else ''), f'Int $VR_V{i};') for i in range(40))
    check(480, 'quarenta-niveis', niveis, 'N39 $VR_O=NEW N39(); $VR_O.$VR_V0=5; $VR_O.$VR_V20=6; $VR_O.$VR_V39=7; Psh >> $VR_O.$VR_V0 >> $VR_O.$VR_V1 >> $VR_O.$VR_V20 >> $VR_O.$VR_V38 >> $VR_O.$VR_V39;', '50607')
    many = lambda n, prefix: ' PUBLIC Int '+'; PUBLIC Int '.join(f'$VR_{prefix}{i}' for i in range(n))+';'
    check(480, 'limite-com-herdados', f'CLASS A ::\n{many(8000, "A")}\n::ECLASS\nCLASS B EXTENDS A ::\n{many(192, "B")}\n::ECLASS', 'B $VR_O=NEW B(); $VR_O.$VR_A7999=3; $VR_O.$VR_B0=4; $VR_O.$VR_B191=5; Psh >> $VR_O.$VR_A7999 >> $VR_O.$VR_B0 >> $VR_O.$VR_B191 >> $VR_O.$VR_A0;', '3450')
    check(489, 'limite-com-herdados-excedido', f'CLASS A ::\n{many(8000, "A")}\n::ECLASS\nCLASS B EXTENDS A ::\n{many(192, "B")}\n PUBLIC Int $VR_Z;\n::ECLASS', error=at(6, 'limite de 8192 atributos por CLASS excedido'), rc=1)
    usos = tipos+cls('A', 'Int $VR_N;', 'Str $VR_S;', 'Par $VR_D;', 'A $VR_P;')+cls('B EXTENDS A', 'Int $VR_M;', 'B $VR_Q;')
    b = 'B $VR_B=NEW B(); '
    rows(480, usos, 'VOID Fcc_MAIS(REF Int $VR_X) :: $VR_X+=5; ::EFcc\n', [
        ('operadores', b+'$VR_B.$VR_N=3; $VR_B.$VR_N*=4; $VR_B.$VR_N++; $VR_B.$VR_M-=2; Psh >> $VR_B.$VR_N >> $VR_B.$VR_M;', '13-2'),
        ('ref', b+'Fcc_MAIS(REF $VR_B.$VR_N); Fcc_MAIS(REF $VR_B.$VR_M); Fcc_MAIS(REF $VR_B.$VR_N); Psh >> $VR_B.$VR_N >> $VR_B.$VR_M;', '105'),
        ('campo-de-struct', b+'$VR_B.$VR_D.$VR_A=6; $VR_B.$VR_D.$VR_B="k"; Psh >> $VR_B.$VR_D.$VR_A >> $VR_B.$VR_D.$VR_B >> $VR_B.$VR_M;', '6k0'),
        ('caminho', b+'$VR_B.$VR_Q=NEW B(); $VR_B.$VR_Q.$VR_P=NEW A(); $VR_B.$VR_Q.$VR_P.$VR_N=8; Psh >> $VR_B.$VR_Q.$VR_P.$VR_N >> $VR_B.$VR_Q.$VR_N;', '80'),
        ('null', 'B $VR_B; Psh >> ($VR_B==NULL);', '1')])
    check(480, 'scn', usos, b+'Scn << $VR_B.$VR_N; Scn << $VR_B.$VR_M; Psh >> $VR_B.$VR_M >> $VR_B.$VR_N;', '21', stdin='1\n2\n')
    check(480, 'herdado-de-null', usos, 'B $VR_B;\nPsh >> $VR_B.$VR_N;', '', 'case.akdl:18: acesso a atributo de objeto NULL: $VR_N', 2)
    check(480, 'derivada-sem-membros', cls('A', 'Int $VR_N;')+'CLASS B EXTENDS A :: ::ECLASS', 'B $VR_B=NEW B(); $VR_B.$VR_N=4; Psh >> $VR_B.$VR_N;', '4')
    check(480, 'base-por-alias', cls('A', 'Int $VR_N;')+'DEFINITION Base = A;\n'+cls('B EXTENDS Base', 'Int $VR_M;'), 'B $VR_B=NEW B(); A $VR_A=$VR_B; $VR_A.$VR_N=4; Psh >> $VR_B.$VR_N;', '4')

    # Inherited methods.
    check(481, 'exemplo-do-contrato', contrato, 'Aluno $VR_A = NEW Aluno("Ana", "Fisica");\nFcc_RECEBER($VR_A);\nPsh >> $VR_A.$VR_NOME >> " " >> $VR_A.$VR_CURSO \\L;', 'Oi, Ana\nAna Fisica\n')
    for key, ty, value, show, out in [
        ('int', 'Int', '-7', '{}', '-7'), ('float', 'Float', '0.5', '{}', '0.5'), ('double', 'Double', '-0.25', '{}', '-0.25'), ('bool', 'Bool', 'TRUE', '{}', '1'), ('byte', 'Byte', 'Byte(200)', '{}', '200'),
        ('char', 'Char', "'z'", '{}', 'z'), ('str', 'Str', '"ação"', '{}', 'ação'), ('enum', 'Cor', 'VERDE', 'Str({})', 'VERDE')]:
        check(481, 'tipo-'+key, tipos+cls('A', ty+' $VR_G;', f'{ty} Fcc_ECO(Int $VR_N, {ty} $VR_X) :: this.$VR_G=$VR_X; ret this.$VR_G; ::EFcc')+cls('B EXTENDS A', f'{ty} $VR_H;', f'{ty} Fcc_DOIS({ty} $VR_X) :: this.$VR_H=this.Fcc_ECO(1,$VR_X); ret this.$VR_H; ::EFcc'),
              f'B $VR_B=NEW B(); Psh >> {show.format("$VR_B.Fcc_ECO(1,"+value+")")} >> {show.format("$VR_B.Fcc_DOIS("+value+")")} >> ($VR_B.$VR_G==$VR_B.$VR_H);', out+out+'1')
    linha = tipos+cls('A', 'Int $VR_N;', 'Int Fcc_N() :: ret this.$VR_N; ::EFcc', 'VOID Fcc_MAIS(Int $VR_X) :: this.$VR_N+=$VR_X; ::EFcc', 'A Fcc_EU() :: ret this; ::EFcc', 'Par Fcc_PAR(Str $VR_S) :: Par $VR_P; $VR_P.$VR_A=this.$VR_N; $VR_P.$VR_B=$VR_S; ret $VR_P; ::EFcc', 'VOID Fcc_REF(REF Int $VR_X) :: $VR_X=this.$VR_N; ::EFcc', 'Int Fcc_ARR(Int $VR_V[]) :: ret $VR_V[1]+this.$VR_N; ::EFcc', 'Int Fcc_FAT(Int $VR_K) :: IF $VR_K<2 :: ret 1; ::EIF ret $VR_K*this.Fcc_FAT($VR_K-1); ::EFcc')
    linha += cls('B EXTENDS A', 'Int $VR_M;', 'Int Fcc_SOMA() :: this.Fcc_MAIS(1); ret this.Fcc_N()+this.$VR_M+this.$VR_N; ::EFcc')+cls('C EXTENDS B', 'Int Fcc_TUDO() :: ret this.Fcc_SOMA()*10+this.Fcc_N(); ::EFcc', 'Int Fcc_DE(A $VR_X) :: ret $VR_X.Fcc_N(); ::EFcc', 'Int Fcc_MEU() :: ret this.Fcc_DE(this); ::EFcc')
    c = 'C $VR_C=NEW C(); $VR_C.$VR_N=2; $VR_C.$VR_M=5; '
    rows(481, linha, '', [
        ('por-variavel-em-tres-niveis', c+'$VR_C.Fcc_MAIS(3); Psh >> $VR_C.Fcc_N() >> $VR_C.$VR_M;', '55'), ('por-this-em-tres-niveis', c+'Psh >> $VR_C.Fcc_TUDO();', '113'),
        ('this-e-o-mesmo-objeto', c+'Psh >> ($VR_C.Fcc_EU()==$VR_C); A $VR_A=$VR_C.Fcc_EU(); $VR_A.$VR_N=9; Psh >> $VR_C.$VR_N;', '19'), ('this-como-argumento-ancestral', c+'Psh >> $VR_C.Fcc_MEU();', '2'),
        ('retorno-struct', c+'Par $VR_P=$VR_C.Fcc_PAR("x"); Psh >> $VR_P.$VR_A >> $VR_P.$VR_B;', '2x'), ('ref', c+'Int $VR_X; $VR_C.Fcc_REF(REF $VR_X); $VR_C.Fcc_REF(REF $VR_C.$VR_M); Psh >> $VR_X >> $VR_C.$VR_M;', '22'),
        ('array', c+'Int $VR_V[2]={3,4}; Psh >> $VR_C.Fcc_ARR($VR_V);', '6'), ('recursao', c+'Psh >> $VR_C.Fcc_FAT(6);', '720')])
    check(481, 'herdado-de-null', linha, 'C $VR_C;\n$VR_C.Fcc_N();', '', 'chamada de metodo em objeto NULL: Fcc_N', 2)

    # Compatibility: the derived one where an ancestor is expected.
    familia = cls('Avo', 'Int $VR_N;', 'Int Fcc_N() :: ret this.$VR_N; ::EFcc')+cls('Pai EXTENDS Avo', 'Int $VR_M;', 'Avo $VR_REF;')+cls('Filho EXTENDS Pai', 'Int $VR_K;')+cls('Tio EXTENDS Avo', 'Int $VR_T;')
    familia += cls('Caixa', 'Avo $VR_A;', 'Caixa(Avo $VR_X) :: this.$VR_A=$VR_X; ::EFcc', 'VOID Fcc_POE(Avo $VR_X) :: this.$VR_A=$VR_X; ::EFcc')+cls('Mala EXTENDS Caixa', 'Mala(Filho $VR_X) :: SUPER($VR_X); ::EFcc')
    ajuda = 'Int Fcc_LE(Avo $VR_X) :: ret $VR_X.Fcc_N(); ::EFcc\nAvo Fcc_SOBE(Filho $VR_X) :: ret $VR_X; ::EFcc\nVOID Fcc_TROCA(REF Avo $VR_X) :: $VR_X=NEW Tio(); $VR_X.$VR_N=6; ::EFcc\nFilho Fcc_NADA() :: ret NULL; ::EFcc\n'
    f = 'Filho $VR_F=NEW Filho(); $VR_F.$VR_N=3; $VR_F.$VR_K=4; '
    rows(482, familia, ajuda, [
        ('declaracao', f+'Avo $VR_A=$VR_F; Pai $VR_P=$VR_F; Psh >> $VR_A.$VR_N >> $VR_P.$VR_N;', '33'), ('declaracao-com-new', 'Avo $VR_A=NEW Filho(); $VR_A.$VR_N=5; Psh >> $VR_A.Fcc_N();', '5'),
        ('atribuicao', f+'Avo $VR_A; $VR_A=$VR_F; Psh >> $VR_A.$VR_N; $VR_A=NEW Tio(); Psh >> $VR_A.$VR_N;', '30'), ('atributo', f+'Pai $VR_P=NEW Pai(); $VR_P.$VR_REF=$VR_F; Psh >> $VR_P.$VR_REF.$VR_N;', '3'),
        ('argumento', f+'Psh >> Fcc_LE($VR_F) >> Fcc_LE(NEW Tio());', '30'), ('argumento-de-metodo', f+'Caixa $VR_C=NEW Caixa(NULL); $VR_C.Fcc_POE($VR_F); Psh >> $VR_C.$VR_A.$VR_N;', '3'), ('retorno', f+'Psh >> Fcc_LE(Fcc_SOBE($VR_F)) >> (Fcc_SOBE($VR_F)==$VR_F);', '31'),
        ('argumento-de-new', f+'Caixa $VR_C=NEW Caixa($VR_F); Psh >> $VR_C.$VR_A.Fcc_N();', '3'), ('argumento-de-super', f+'Mala $VR_C=NEW Mala($VR_F); Psh >> $VR_C.$VR_A.Fcc_N();', '3'),
        ('identidade', f+'Avo $VR_A=$VR_F; $VR_A.$VR_N=8; $VR_F.$VR_N++; Psh >> $VR_A.$VR_N >> $VR_F.$VR_N >> ($VR_A==$VR_F) >> ($VR_F==$VR_A) >> ($VR_A!=$VR_F) >> ($VR_F!=$VR_A);', '991100'),
        ('objetos-distintos', f+'Avo $VR_A=NEW Filho(); $VR_A.$VR_N=3; Psh >> ($VR_A==$VR_F) >> ($VR_F!=$VR_A);', '01'), ('igualdade-com-ancestral-distante', f+'Avo $VR_A=$VR_F; Pai $VR_P=$VR_F; Psh >> ($VR_F==$VR_A) >> ($VR_P==$VR_A) >> ($VR_F==$VR_P);', '111'),
        ('null', 'Avo $VR_A=Fcc_NADA(); Filho $VR_F; Psh >> ($VR_A==NULL) >> ($VR_A==$VR_F);', '11'), ('ref-da-mesma-classe', 'Avo $VR_A=NEW Filho(); Fcc_TROCA(REF $VR_A); Psh >> $VR_A.$VR_N;', '6'),
        ('varios-na-mesma-variavel', 'Avo $VR_A; Int $VR_I; Int $VR_T; FOR $VR_I=0; $VR_I<4; $VR_I++ :: IF $VR_I%2==0 :: $VR_A=NEW Filho(); ELSE :: $VR_A=NEW Tio(); ::EIF $VR_A.$VR_N=$VR_I; $VR_T+=$VR_A.Fcc_N(); ::EFOR Psh >> $VR_T;', '6')])
    for key, body, error in [
        ('ancestral-em-derivada', 'Avo $VR_A=NEW Avo(); Filho $VR_F=$VR_A;', types('Filho', 'Avo')), ('derivado-guardado-como-ancestral', 'Avo $VR_A=NEW Filho(); Filho $VR_F=$VR_A;', types('Filho', 'Avo')), ('new-da-base', 'Filho $VR_F=NEW Pai();', types('Filho', 'Pai')),
        ('irmas', 'Pai $VR_P=NEW Tio();', types('Pai', 'Tio')), ('atribuicao', 'Pai $VR_P; Avo $VR_A; $VR_P=$VR_A;', types('Pai', 'Avo')), ('argumento', 'Fcc_SOBE(NEW Pai());', types('Filho', 'Pai')), ('sem-parentesco', 'Avo $VR_A=NEW Caixa(NULL);', types('Avo', 'Caixa')),
        ('retorno', 'Filho $VR_F=Fcc_SOBE(NULL);', types('Filho', 'Avo')), ('ref-de-derivada', 'Filho $VR_F; Fcc_TROCA(REF $VR_F);', types('Avo', 'Filho')), ('numero', 'Avo $VR_A=1;', types('Avo', 'Int')), ('igualdade-entre-irmas', 'Pai $VR_P; Tio $VR_T; Psh >> ($VR_P==$VR_T);', 'operador incompativel com tipos'),
        ('igualdade-sem-parentesco', 'Avo $VR_P; Caixa $VR_T; Psh >> ($VR_P!=$VR_T);', 'operador incompativel com tipos'), ('ordem', 'Avo $VR_P; Filho $VR_T; Psh >> ($VR_P<$VR_T);', 'operador incompativel com tipos'),
        ('membro-da-derivada-pelo-ancestral', 'Avo $VR_A=NEW Filho();\nPsh >> $VR_A.$VR_K;', at(26, 'atributo inexistente em Avo: $VR_K')), ('psh', 'Filho $VR_F; Psh >> $VR_F;', 'Psh nao imprime objeto de CLASS: Filho')]:
        check(489, 'tipos-'+key, familia, body, error=error, rc=1, helper=ajuda)
    acoes = 'FBACK VOID Acao(Pai $VR_X);\n'
    check(482, 'fback-com-a-mesma-assinatura', familia+acoes, 'Fcc_USA(Fcc_VE);', '7', helper='VOID Fcc_USA(Acao $VR_F) :: Filho $VR_X=NEW Filho(); $VR_X.$VR_N=7; $VR_F($VR_X); ::EFcc\nVOID Fcc_VE(Pai $VR_X) :: Psh >> $VR_X.$VR_N; ::EFcc\n')
    for key, ty in [('ancestral', 'Avo'), ('derivada', 'Filho')]:
        check(489, 'tipos-fback-com-'+key, familia+acoes, 'Fcc_USA(Fcc_VE);', error='assinatura incompativel com FBACK Acao: esperado VOID(Pai), recebido VOID('+ty+')', rc=1, helper=f'VOID Fcc_USA(Acao $VR_F) :: ::EFcc\nVOID Fcc_VE({ty} $VR_X) :: ::EFcc\n')

    # Construction.
    diz = lambda text: f'Psh >> "{text}";'
    n = 'Int $VR_N;'
    for key, header, body, out in [
        ('base-sem-construtor', cls('A', n)+cls('B EXTENDS A', 'Int $VR_M;'), 'B $VR_B=NEW B(); Psh >> $VR_B.$VR_N;', '0'),
        ('base-sem-parametros', cls('A', n, 'A() :: this.$VR_N=4; ::EFcc')+cls('B EXTENDS A', 'Int $VR_M;'), 'B $VR_B=NEW B(); Psh >> $VR_B.$VR_N;', '4'),
        ('super-omitido', cls('A', n, 'A() :: this.$VR_N=4; ::EFcc')+cls('B EXTENDS A', 'B(Int $VR_X) :: this.$VR_N+=$VR_X; ::EFcc'), 'B $VR_B=NEW B(3); Psh >> $VR_B.$VR_N;', '7'),
        ('super-escrito', cls('A', n, 'A() :: this.$VR_N++; ::EFcc')+cls('B EXTENDS A', 'B(Int $VR_X) :: SUPER(); this.$VR_N+=$VR_X; ::EFcc'), 'B $VR_B=NEW B(3); Psh >> $VR_B.$VR_N;', '4'),
        ('super-sem-construtor-na-base', cls('A', n)+cls('B EXTENDS A', 'B() :: SUPER(); this.$VR_N=2; ::EFcc'), 'B $VR_B=NEW B(); Psh >> $VR_B.$VR_N;', '2'),
        ('omitido-sem-construtor-na-base', cls('A', n)+cls('B EXTENDS A', 'B() :: this.$VR_N=2; ::EFcc'), 'B $VR_B=NEW B(); Psh >> $VR_B.$VR_N;', '2'),
        ('super-com-argumentos', cls('A', n, 'Str $VR_S;', 'A(Int $VR_X, Str $VR_Y) :: this.$VR_N=$VR_X; this.$VR_S=$VR_Y; ::EFcc')+cls('B EXTENDS A', 'B(Str $VR_Y) :: SUPER(2+3,$VR_Y+"!"); ::EFcc'), 'B $VR_B=NEW B("a"); Psh >> $VR_B.$VR_N >> $VR_B.$VR_S;', '5a!'),
        ('ordem-em-tres-niveis', cls('A', 'A() :: '+diz('A')+' ::EFcc')+cls('B EXTENDS A', 'B(Int $VR_X) :: SUPER(); '+diz('B')+' ::EFcc')+cls('C EXTENDS B', 'C() :: SUPER(Fcc_X()); '+diz('C')+' ::EFcc'), 'C $VR_C=NEW C(); Psh >> "|"; $VR_C=NEW C();', 'xABC|xABC'),
        ('argumentos-antes-dos-construtores', cls('A', 'A(Int $VR_X) :: '+diz('A')+' ::EFcc')+cls('B EXTENDS A', 'B(Int $VR_X) :: SUPER(Fcc_X()); '+diz('B')+' ::EFcc'), 'B $VR_B=NEW B(Fcc_Y());', 'yxAB'),
        ('classe-do-meio-sem-construtor', cls('A', n, 'A() :: this.$VR_N=6; ::EFcc')+cls('B EXTENDS A', 'Int $VR_M;')+cls('C EXTENDS B', 'C() :: this.$VR_N++; ::EFcc')+cls('E EXTENDS C', 'Int $VR_E;'), 'E $VR_E=NEW E(); B $VR_B=NEW B(); Psh >> $VR_E.$VR_N >> $VR_B.$VR_N;', '76'),
        ('avo-com-parametros', cls('A', n, 'A(Int $VR_X) :: this.$VR_N=$VR_X; ::EFcc')+cls('B EXTENDS A', 'B() :: SUPER(9); ::EFcc')+cls('C EXTENDS B', 'Int $VR_C;'), 'C $VR_C=NEW C(); Psh >> $VR_C.$VR_N;', '9'),
        ('ret-na-base', cls('A', n, 'A(Int $VR_X) :: IF $VR_X==1 :: ret; ::EIF this.$VR_N=5; ::EFcc')+cls('B EXTENDS A', 'B(Int $VR_X) :: SUPER($VR_X); this.$VR_N++; ::EFcc'), 'B $VR_B=NEW B(1); B $VR_C=NEW B(2); Psh >> $VR_B.$VR_N >> $VR_C.$VR_N;', '16'),
        ('this-em-argumento-de-super', cls('A', n, 'A $VR_P;', 'A(A $VR_X, Int $VR_Y) :: this.$VR_P=$VR_X; this.$VR_N=$VR_Y; ::EFcc')+cls('B EXTENDS A', 'Int $VR_M;', 'B() :: SUPER(this,this.$VR_M+this.$VR_N+1); ::EFcc'), 'B $VR_B=NEW B(); Psh >> ($VR_B.$VR_P==$VR_B) >> $VR_B.$VR_N;', '11'),
        ('padroes-da-derivada-durante-a-base', cls('A', n, 'A() :: Fcc_VE(this); ::EFcc')+cls('B EXTENDS A', 'Int $VR_M;', 'B() :: this.$VR_M=3; Fcc_VE(this); ::EFcc'), 'B $VR_B=NEW B();', '00'),
        ('ref-em-super', cls('A', n, 'A(REF Int $VR_X) :: this.$VR_N=$VR_X; $VR_X=8; ::EFcc')+cls('B EXTENDS A', 'B(Int $VR_X) :: SUPER(REF $VR_X); this.$VR_N+=$VR_X; ::EFcc'), 'B $VR_B=NEW B(2); Psh >> $VR_B.$VR_N;', '10'),
        ('struct-e-array-em-super', 'STRUCT Par :: Int $VR_A; Int $VR_B; ::ESTRUCT\n'+cls('A', n, 'A(Par $VR_P, Int $VR_V[]) :: this.$VR_N=$VR_P.$VR_B*10+$VR_V[1]; ::EFcc')+cls('B EXTENDS A', 'B() :: SUPER(Fcc_P(),Fcc_NADA()); ::EFcc').replace('Fcc_P(),Fcc_NADA()', '$VR_P,$VR_V').replace('B()', 'B(Par $VR_P, Int $VR_V[])'), 'Par $VR_P; $VR_P.$VR_B=4; Int $VR_V[2]={1,2}; B $VR_B=NEW B($VR_P,$VR_V); Psh >> $VR_B.$VR_N;', '42'),
        ('metodo-herdado-no-construtor', cls('A', n, 'VOID Fcc_POE(Int $VR_X) :: this.$VR_N=$VR_X; ::EFcc')+cls('B EXTENDS A', 'B() :: this.Fcc_POE(7); ::EFcc'), 'B $VR_B=NEW B(); Psh >> $VR_B.$VR_N;', '7'),
        ('new-da-propria-base-no-construtor', cls('A', n, 'A(Int $VR_X) :: this.$VR_N=$VR_X; ::EFcc')+cls('B EXTENDS A', 'A $VR_P;', 'B() :: SUPER(1); this.$VR_P=NEW A(2); ::EFcc'), 'B $VR_B=NEW B(); Psh >> $VR_B.$VR_N >> $VR_B.$VR_P.$VR_N;', '12'),
        ('construtor-vazio', cls('A', n, 'A() :: this.$VR_N=3; ::EFcc')+cls('B EXTENDS A', 'B() :: ::EFcc'), 'B $VR_B=NEW B(); Psh >> $VR_B.$VR_N;', '3')]:
        check(483, key, header, body, out, helper='Int Fcc_X() :: '+diz('x')+' ret 1; ::EFcc\nInt Fcc_Y() :: '+diz('y')+' ret 1; ::EFcc\n'+('VOID Fcc_VE(A $VR_X) :: Psh >> $VR_X.$VR_N; ::EFcc\n' if 'Fcc_VE' in header else ''))
    check(483, 'erro-na-linha-da-base', 'CLASS A :: PUBLIC A $VR_P; PUBLIC Int $VR_N;\n PUBLIC A(A $VR_X) ::\n this.$VR_N=$VR_X.$VR_N; ::EFcc\n::ECLASS\nCLASS B EXTENDS A ::\n PUBLIC B() ::\n SUPER(NULL); ::EFcc\n::ECLASS', 'B $VR_B=NEW B();', '', 'case.akdl:3: acesso a atributo de objeto NULL: $VR_N', 2)

    # Names.
    f = lambda name, out: f'Int {name}() :: ret {out}; ::EFcc'
    check(484, 'irmas-com-os-mesmos-nomes', cls('A', n)+cls('B EXTENDS A', 'Int $VR_X;', f('Fcc_F', 1))+cls('C EXTENDS A', 'Str $VR_X;', f('Fcc_F', 2)), 'B $VR_B=NEW B(); C $VR_C=NEW C(); $VR_C.$VR_X="s"; Psh >> $VR_B.$VR_X >> $VR_C.$VR_X >> $VR_B.Fcc_F() >> $VR_C.Fcc_F();', '0s12')
    check(484, 'funcao-com-nome-de-metodo-herdado', cls('A', f('Fcc_F', 1))+cls('B EXTENDS A', 'Int Fcc_G() :: ret this.Fcc_F()*10+Fcc_F(); ::EFcc'), 'B $VR_B=NEW B(); Psh >> $VR_B.Fcc_G();', '12', helper=f('Fcc_F', 2)+'\n')
    check(484, 'biblioteca-com-nome-de-metodo-herdado', 'CALL_LIB AKMATH;\n'+cls('A', 'Double Fcc_SQRT(Double $VR_X) :: ret 1; ::EFcc')+cls('B EXTENDS A', 'Double Fcc_G() :: ret this.Fcc_SQRT(9)*10+Fcc_SQRT(9); ::EFcc'), 'B $VR_B=NEW B(); Psh >> $VR_B.Fcc_G();', '13')
    check(484, 'local-com-nome-de-atributo-herdado', cls('A', n)+cls('B EXTENDS A', 'Int Fcc_G(Int $VR_N) :: this.$VR_N=2; ret $VR_N*10+this.$VR_N; ::EFcc'), 'B $VR_B=NEW B(); Psh >> $VR_B.Fcc_G(3);', '32')
    check(484, 'nome-da-classe-como-atributo-da-outra', cls('A', 'Int $VR_B;')+cls('B EXTENDS A', 'Int $VR_A;'), 'B $VR_B=NEW B(); $VR_B.$VR_B=1; $VR_B.$VR_A=2; Psh >> $VR_B.$VR_B >> $VR_B.$VR_A;', '12')

    # Isolation.
    rows(485, cls('A', n, 'Str $VR_S;', 'VOID Fcc_P(Int $VR_X) :: this.$VR_N=$VR_X; this.$VR_S=Str($VR_X); ::EFcc')+cls('B EXTENDS A', 'Int $VR_M;')+cls('C EXTENDS A', 'Int $VR_M;'), '', [
        ('duas-derivadas', 'B $VR_X=NEW B(); B $VR_Y=NEW B(); $VR_X.Fcc_P(1); $VR_X.$VR_M=5; $VR_Y.Fcc_P(2); Psh >> $VR_X.$VR_N >> $VR_X.$VR_S >> $VR_X.$VR_M >> $VR_Y.$VR_N >> $VR_Y.$VR_S >> $VR_Y.$VR_M;', '115220'),
        ('base-derivada-e-irma', 'A $VR_X=NEW A(); B $VR_Y=NEW B(); C $VR_Z=NEW C(); $VR_X.Fcc_P(1); $VR_Y.Fcc_P(2); $VR_Z.Fcc_P(3); $VR_Y.$VR_M=8; Psh >> $VR_X.$VR_N >> $VR_Y.$VR_N >> $VR_Z.$VR_N >> $VR_X.$VR_S >> $VR_Y.$VR_S >> $VR_Z.$VR_S >> $VR_Z.$VR_M;', '1231230'),
        ('por-variaveis-do-ancestral', 'A $VR_X=NEW B(); A $VR_Y=NEW C(); $VR_X.Fcc_P(4); $VR_Y.Fcc_P(5); Psh >> $VR_X.$VR_N >> $VR_Y.$VR_N;', '45')])

    # Collector.
    vivo = tipos+cls('No', 'Str $VR_S;', 'No $VR_P;', 'No(Int $VR_X) :: this.$VR_S="n"+Str($VR_X); Fcc_LIXO(); ::EFcc', 'Str Fcc_S() :: Fcc_LIXO(); ret this.$VR_S; ::EFcc')
    vivo += cls('Rico EXTENDS No', *[f'Int $VR_K{i};' for i in range(8)], 'Str $VR_T;', 'No $VR_Q;', 'Par $VR_D;', 'Item $VR_I;', 'Rico(Int $VR_X) :: SUPER($VR_X); this.$VR_T="r"+Str($VR_X); Fcc_LIXO(); ::EFcc', 'Str Fcc_T() :: Fcc_LIXO(); ret this.$VR_S+this.$VR_T; ::EFcc')
    vivo += cls('Extra EXTENDS Rico', 'Str $VR_E;', 'Extra() :: SUPER(7); this.$VR_E="e"+this.$VR_T; ::EFcc')
    rows(486, vivo, lixo+'No Fcc_FAZ(Int $VR_X) :: Rico $VR_R=NEW Rico($VR_X); $VR_R.$VR_Q=NEW Rico($VR_X+1); $VR_R.$VR_P=NEW No($VR_X+2); $VR_R.$VR_Q.$VR_P=$VR_R; ret $VR_R; ::EFcc\nInt Fcc_SOLTA(REF Rico $VR_X) :: $VR_X=NULL; Fcc_LIXO(); ret 5; ::EFcc\n', [
        ('referencia-na-base-e-na-derivada', 'Rico $VR_R=NEW Rico(1); $VR_R.$VR_P=NEW No(2); $VR_R.$VR_Q=NEW Rico(3); Fcc_LIXO(); Psh >> $VR_R.Fcc_T() >> $VR_R.$VR_P.Fcc_S() >> $VR_R.$VR_Q.Fcc_S();', 'n1r1n2n3'),
        ('guardado-como-ancestral', 'No $VR_N=Fcc_FAZ(1); Fcc_LIXO(); Psh >> $VR_N.Fcc_S() >> $VR_N.$VR_P.$VR_S;', 'n1n3'), ('cadeia-de-tres-construtores', 'Extra $VR_E=NEW Extra(); Fcc_LIXO(); Psh >> $VR_E.$VR_S >> $VR_E.$VR_T >> $VR_E.$VR_E;', 'n7r7er7'),
        ('struct-e-live-na-derivada', 'Rico $VR_R=NEW Rico(1); $VR_R.$VR_D.$VR_B="a"+"b"; Item $VR_I; $VR_I.$VR_V=6; $VR_R.$VR_I=$VR_I; Fcc_LIXO(); Psh >> $VR_R.$VR_D.$VR_B >> $VR_R.$VR_I.$VR_V;', 'ab6'),
        ('objeto-so-em-construcao', 'Rico $VR_R=NEW Rico(1); $VR_R=NEW Rico(Fcc_SOLTA(REF $VR_R)); Psh >> $VR_R.Fcc_T();', 'n5r5'), ('muitos', 'No $VR_N; Int $VR_I; FOR $VR_I=0; $VR_I<20; $VR_I++ :: $VR_N=Fcc_FAZ($VR_I); ::EFOR Psh >> $VR_N.Fcc_S();', 'n19')])

    # Underflow marks in a numerical callback, in the block of each CLASS.
    libs = 'CALL_LIB AKMATH; CALL_LIB AKSOLVER; CALL_LIB AKFLUX;\nSTRUCT Duplo :: Double $VR_X; Double $VR_Y; ::ESTRUCT\n'
    lose = 'Fcc_DERIV("Fcc_IN",0,0.25)'
    le = 'Double Fcc_L{0}() :: ret this.$VR_{0}; ::EFcc'
    marcas = libs+cls('A', *[f'Double $VR_A{i};' for i in range(9)], *[le.format(f'A{i}') for i in (0, 7, 8)], 'VOID Fcc_GRAVA(Double $VR_X) :: this.$VR_A8=$VR_X; ::EFcc')+cls('B EXTENDS A', *[f'Double $VR_B{i};' for i in range(8)], 'Duplo $VR_D;', le.format('B0'), le.format('B7'))+cls('C EXTENDS B', 'Double $VR_C0;')
    com = libs+cls('A', 'Double $VR_A0;', 'Double $VR_A1;', 'A(Double $VR_X, Double $VR_Y) :: this.$VR_A0=$VR_X; this.$VR_A1=$VR_Y; ::EFcc')+cls('B EXTENDS A', 'Double $VR_B0;', 'B(Double $VR_X, Double $VR_Y) :: SUPER($VR_X,$VR_Y); this.$VR_B0=$VR_Y; ::EFcc')
    vazio = libs+cls('A', 'Double $VR_A0;', f'A() :: this.$VR_A0={lose}; ::EFcc')+cls('B EXTENDS A', 'Double $VR_B0;')+cls('C EXTENDS A', 'Double $VR_B0;', 'C() :: this.$VR_B0=0; ::EFcc')
    names = ['A0', 'A7', 'A8', 'B0', 'B7', 'D.$VR_X', 'D.$VR_Y', 'C0']
    todos = lambda skip: '+'.join(f'$VR_O.$VR_{x}' for x in names if x != skip)
    marks = []
    for x in names:
        key = x.replace('.$VR_', '-').lower()
        marks += [(f'marca-{key}', marcas, f'C $VR_O=NEW C(); $VR_O.$VR_{x}={lose}; ret $VR_X+$VR_O.$VR_{x};', True), (f'sem-marca-alem-de-{key}', marcas, f'C $VR_O=NEW C(); $VR_O.$VR_{x}={lose}; ret $VR_X+{todos(x)};', False)]
    # Eight words fill the marks of a block, so one out of place would fall on the next one.
    cheia = libs+cls('A', 'Int $VR_A0;')+cls('B EXTENDS A', *[f'Int $VR_B{i};' for i in range(8)])+cls('C EXTENDS B', 'Int $VR_C0;')
    grava = ' '.join(f'$VR_O.$VR_B{i}={i};' for i in range(8))
    marks += [('bloco-cheio-antes-de-outro', cheia, f'C $VR_O=NEW C(); $VR_O.$VR_C0=1027; {grava} ret $VR_X+Double($VR_O.$VR_C0-1027);', False)]
    marks += [
        ('metodo-herdado', marcas, f'C $VR_O=NEW C(); $VR_O.Fcc_GRAVA({lose}); ret $VR_X+$VR_O.Fcc_LA8();', True), ('metodo-herdado-outro', marcas, f'C $VR_O=NEW C(); $VR_O.Fcc_GRAVA({lose}); ret $VR_X+$VR_O.Fcc_LA7()+$VR_O.Fcc_LB0();', False),
        ('pelo-ancestral', marcas, f'C $VR_O=NEW C(); A $VR_Z=$VR_O; $VR_Z.$VR_A7={lose}; ret $VR_X+$VR_O.$VR_A7;', True), ('sobrescrita', marcas, f'C $VR_O=NEW C(); $VR_O.$VR_B7={lose}; $VR_O.$VR_B7=0; ret $VR_X+$VR_O.Fcc_LB7();', False),
        ('por-super', com, f'B $VR_O=NEW B({lose},0); ret $VR_X+$VR_O.$VR_A0;', True), ('por-super-outro', com, f'B $VR_O=NEW B({lose},0); ret $VR_X+$VR_O.$VR_A1+$VR_O.$VR_B0;', False), ('super-segundo-argumento', com, f'B $VR_O=NEW B(0,{lose}); ret $VR_X+$VR_O.$VR_A1;', True),
        ('super-implicito-sem-construtor', vazio, 'B $VR_O=NEW B(); ret $VR_X+$VR_O.$VR_A0;', True), ('super-implicito-com-construtor', vazio, 'C $VR_O=NEW C(); ret $VR_X+$VR_O.$VR_A0;', True), ('super-implicito-outro-atributo', vazio, 'C $VR_O=NEW C(); ret $VR_X+$VR_O.$VR_B0;', False)]
    for key, header, body, bad in marks:
        check(487, 'underflow-'+key, header, 'Psh >> Fcc_NEWTON("Fcc_F",0,1e-8,10);', '' if bad else '0', 'underflow' if bad else None, 2 if bad else 0,
              'Double Fcc_F(Double $VR_X) :: '+body+' ::EFcc\nDouble Fcc_IN(Double $VR_T) :: ret 1e300*Fcc_EXP($VR_T-800.0)+1e-120; ::EFcc\n')

    # IMPORT.
    module = 'IMPORT "util.akdl";\n'
    base = cls('Base', n, 'Base(Int $VR_X) :: this.$VR_N=$VR_X+Fcc_U(); ::EFcc', 'Int Fcc_V() :: ret this.$VR_N; ::EFcc')+'Int Fcc_U() :: ret 1; ::EFcc\n'
    filha = cls('Filha EXTENDS Base', 'Int $VR_M;', 'Filha(Int $VR_X) :: SUPER($VR_X); this.$VR_M=$VR_X; ::EFcc')
    use = 'Filha $VR_F=NEW Filha(4); Psh >> $VR_F.Fcc_V() >> $VR_F.$VR_N >> $VR_F.$VR_M;'
    check(488, 'base-importada', module+filha, use, '554', files={'util.akdl': base})
    check(488, 'por-import-lib', 'IMPORT_LIB "util.akdl";\n'+filha, use, '554', files={'util.akdl': 'LIB UTIL ::\n'+base+'::ELIB\n'})
    meio = {'util.akdl': 'IMPORT "c.akdl";\n'+filha, 'c.akdl': base}
    check(488, 'base-da-base-nao-importada', module+cls('Neta EXTENDS Filha', 'Neta() :: SUPER(4); ::EFcc'), use.replace('Filha $VR_F=NEW Filha(4)', 'Neta $VR_F=NEW Neta()'), '554', files=meio)
    check(488, 'derivada-importada-com-base-nao-importada', module, use, '554', files=meio)
    check(488, 'compatibilidade-entre-arquivos', module+'IMPORT "c.akdl";\n', 'Base $VR_B=NEW Filha(2); Psh >> $VR_B.Fcc_V();', '3', files=meio)
    check(488, 'null-em-metodo-do-modulo', module+'CLASS B EXTENDS A :: ::ECLASS', 'B $VR_B=NEW B(); $VR_B.Fcc_F();', '', 'util.akdl:3: chamada de metodo em objeto NULL: Fcc_F', 2, files={'util.akdl': 'CLASS A :: PUBLIC A $VR_P;\n PUBLIC VOID Fcc_F() ::\n this.$VR_P.Fcc_F(); ::EFcc\n::ECLASS\n'})
    check(488, 'base-nao-importada-diretamente', module+cls('Neta EXTENDS Base', 'Neta() :: SUPER(1); ::EFcc'), error=at(2, 'Base esta em c.akdl; importe "c.akdl"'), rc=1, files=meio)
    check(488, 'base-em-quem-importa', module+cls('Base', n), error=at(2, 'Base esta em case.akdl, que importa este arquivo', 'util.akdl'), rc=1, files={'util.akdl': '\nCLASS Filha EXTENDS Base :: ::ECLASS\n'})
    check(488, 'nome-herdado-de-outro-arquivo', module+'CLASS X EXTENDS Filha ::\n PUBLIC Int $VR_N;\n::ECLASS', error=at(3, 'atributo ja existe na base Base: $VR_N'), rc=1, files=meio)
    check(488, 'falta-construtor-de-outro-arquivo', module+'\nCLASS X EXTENDS Filha ::\n::ECLASS', error=at(3, 'construtor da base Filha exige argumentos: use SUPER(...) no construtor de X'), rc=1, files=meio)
    check(488, 'erro-no-modulo', module, error=at(2, 'CLASS base precisa ser declarada antes: B', 'util.akdl'), rc=1, files={'util.akdl': '\nCLASS A EXTENDS B :: ::ECLASS\n'+cls('B', n)})

    # Refused uses. The CLASS at fault starts on line 3 when there is a base.
    a = 'CLASS A :: PUBLIC Int $VR_N; PUBLIC VOID Fcc_F() :: ::EFcc\n::ECLASS\n'
    com_args = 'CLASS A :: PUBLIC A(Int $VR_X) :: ::EFcc\n::ECLASS\n'
    outside, first = 'SUPER apenas em construtor de CLASS com EXTENDS', 'SUPER precisa ser a primeira instrucao do construtor'
    exige = 'construtor da base A exige argumentos: use SUPER(...) no construtor de B'
    later = ' ainda nao e aceito nesta versao'
    misplaced = 'EXTENDS apenas depois do nome de uma CLASS'
    for key, header, error in [
        *[('base-'+name.lower(), tipos.replace('\n', ' ')+f'\nCLASS B EXTENDS {name} :: ::ECLASS', at(2, 'EXTENDS requer uma CLASS, recebido '+name)) for name in ('Int', 'Str', 'Par', 'Item', 'Cor', 'Nada')],
        ('base-alias-de-outro-tipo', 'DEFINITION Idade = Int;\nCLASS B EXTENDS Idade :: ::ECLASS', at(2, 'EXTENDS requer uma CLASS, recebido Idade (Int)')), ('base-texto', '\nCLASS B EXTENDS "A" :: ::ECLASS', at(2, 'EXTENDS requer uma CLASS, recebido')), ('base-ausente', '\nCLASS B EXTENDS :: ::ECLASS', at(2, 'EXTENDS requer uma CLASS, recebido ::')),
        ('base-posterior', '\nCLASS B EXTENDS A :: ::ECLASS\n'+a, at(2, 'CLASS base precisa ser declarada antes: A')), ('propria-classe', '\nCLASS B EXTENDS B :: PUBLIC Int $VR_N; ::ECLASS', at(2, 'CLASS base precisa ser declarada antes: B')), ('ciclo', '\nCLASS A EXTENDS B :: ::ECLASS\nCLASS B EXTENDS A :: ::ECLASS', at(2, 'CLASS base precisa ser declarada antes: B')),
        ('live-struct-posterior', '\nCLASS B EXTENDS L :: ::ECLASS\nLIVE STRUCT L :: Int $VR_N; ::ESTRUCT', at(2, 'EXTENDS requer uma CLASS, recebido L')),
        ('duas-bases', a+'CLASS C :: PUBLIC Int $VR_Z; ::ECLASS\nCLASS B EXTENDS A, C :: ::ECLASS', at(4, 'CLASS aceita uma so base: B')), ('extends-repetido', a+'CLASS B EXTENDS A EXTENDS A :: ::ECLASS', at(3, 'EXTENDS apenas depois do nome de uma CLASS')),
        ('extends-no-corpo', a+'CLASS B ::\n EXTENDS A;\n::ECLASS', at(4, 'EXTENDS apenas depois do nome de uma CLASS')), ('extends-sem-abertura', a+'CLASS B EXTENDS A\n PUBLIC Int $VR_X; ::ECLASS', at(4, 'PUBLIC apenas no inicio de um membro de CLASS')), ('em-struct', a+'STRUCT B EXTENDS A :: Int $VR_X; ::ESTRUCT', at(3, misplaced)),
        *[('em-'+key, a+text, at(3, misplaced)) for key, text in (('live-struct', 'LIVE STRUCT B EXTENDS A :: Int $VR_X; ::ESTRUCT'), ('enum', 'ENUM B EXTENDS A :: UM ::EENUM'), ('funcao', 'VOID Fcc_Z() EXTENDS A :: ::EFcc'), ('nome-de-variavel', 'VOID Fcc_Z() :: Int EXTENDS; ::EFcc'), ('declaracao', 'VOID Fcc_Z() :: Int $VR_X EXTENDS Int; ::EFcc'))],
        ('atributo-herdado', a+'CLASS B EXTENDS A ::\n PUBLIC Str $VR_N;\n::ECLASS', at(4, 'atributo ja existe na base A: $VR_N')), ('atributo-da-avo', a+'CLASS C EXTENDS A :: ::ECLASS\nCLASS B EXTENDS C ::\n PUBLIC Int $VR_N;\n::ECLASS', at(5, 'atributo ja existe na base A: $VR_N')), ('atributo-repetido-na-propria', a+'CLASS B EXTENDS A ::\n PUBLIC Int $VR_X; PUBLIC Int $VR_X;\n::ECLASS', at(4, 'atributo de CLASS repetido: $VR_X')),
        ('metodo-herdado', a+'CLASS B EXTENDS A ::\n PUBLIC VOID Fcc_F() :: ::EFcc\n::ECLASS', at(4, 'metodo ja existe na base A: Fcc_F')), ('metodo-da-avo-com-outra-assinatura', a+'CLASS C EXTENDS A :: ::ECLASS\nCLASS B EXTENDS C ::\n PUBLIC Int Fcc_F(Int $VR_X) :: ret 1; ::EFcc\n::ECLASS', at(5, 'metodo ja existe na base A: Fcc_F')),
        ('falta-construtor', com_args+'CLASS B EXTENDS A ::\n PUBLIC Int $VR_X;\n::ECLASS', at(3, exige)), ('falta-super', com_args+'CLASS B EXTENDS A :: PUBLIC Int $VR_X;\n PUBLIC B() :: this.$VR_X=1; ::EFcc\n::ECLASS', at(4, exige)), ('falta-super-em-construtor-vazio', com_args+'CLASS B EXTENDS A ::\n PUBLIC B() :: ::EFcc\n::ECLASS', at(4, exige)),
        ('falta-super-da-avo', com_args+'CLASS C EXTENDS A :: PUBLIC C(Int $VR_X) :: SUPER($VR_X); ::EFcc ::ECLASS\nCLASS B EXTENDS C ::\n::ECLASS', at(4, exige.replace('base A', 'base C'))),
        ('super-sem-base', '\nCLASS A ::\n PUBLIC A() :: SUPER(); ::EFcc\n::ECLASS', at(3, outside)), ('super-em-metodo', a+'CLASS B EXTENDS A ::\n PUBLIC VOID Fcc_G() :: SUPER(); ::EFcc\n::ECLASS', at(4, outside)), ('super-em-expressao', a+'CLASS B EXTENDS A ::\n PUBLIC B() :: Int $VR_X=SUPER(); ::EFcc\n::ECLASS', at(4, first)),
        ('super-depois-de-instrucao', a+'CLASS B EXTENDS A ::\n PUBLIC B() :: this.$VR_N=1;\n SUPER(); ::EFcc\n::ECLASS', at(5, first)), ('super-depois-com-argumentos', com_args+'CLASS B EXTENDS A :: PUBLIC Int $VR_N;\n PUBLIC B() :: this.$VR_N=1;\n SUPER(1); ::EFcc\n::ECLASS', at(5, first)), ('super-repetido', a+'CLASS B EXTENDS A ::\n PUBLIC B() :: SUPER();\n SUPER(); ::EFcc\n::ECLASS', at(5, first)), ('super-em-if', a+'CLASS B EXTENDS A ::\n PUBLIC B() ::\n IF 1 :: SUPER(); ::EIF ::EFcc\n::ECLASS', at(5, first)),
        *[('super-tardio-'+key, com_args+'CLASS B EXTENDS A :: PUBLIC Int $VR_X;\n PUBLIC B() :: SUPER(1);\n '+text+' ::EFcc\n::ECLASS\nVOID Fcc_Z(Int $VR_X) :: ::EFcc', at(5, first)) for key, text in (('atribuido', 'this.$VR_X=SUPER(1);'), ('na-condicao', 'IF SUPER(1) :: ::EIF'), ('no-inicio-do-for', 'FOR SUPER(1); 1; 1 :: ::EFOR'), ('no-passo-do-for', 'FOR this.$VR_X=0; this.$VR_X<1; SUPER(1) :: ::EFOR'), ('na-escrita', 'Psh >> SUPER(1);'), ('no-argumento', 'Fcc_Z(SUPER(1));'))],
        ('super-dentro-de-super', com_args+'CLASS B EXTENDS A ::\n PUBLIC B() :: SUPER(SUPER(1)); ::EFcc\n::ECLASS', at(4, first)), ('super-depois-do-texto-EFcc', com_args+'CLASS B EXTENDS A ::\n PUBLIC B() :: Psh >> "EFcc";\n SUPER(1); ::EFcc\n::ECLASS', at(5, first)),
        ('super-em-expressao-de-metodo', a+'CLASS B EXTENDS A ::\n PUBLIC Int Fcc_G() :: ret SUPER(); ::EFcc\n::ECLASS', at(4, outside)), ('super-em-expressao-sem-base', '\nCLASS A ::\n PUBLIC A() :: Int $VR_X=SUPER(); ::EFcc\n::ECLASS', at(3, outside)),
        ('primeira-classe-do-arquivo', com_args+'CLASS Z EXTENDS A ::\n::ECLASS\nCLASS B EXTENDS A ::\n::ECLASS', at(3, exige.replace('de B', 'de Z'))), ('new-SUPER-nao-e-super', com_args+'CLASS SUPER :: PUBLIC SUPER(Int $VR_X) :: ::EFcc ::ECLASS\nCLASS B EXTENDS A ::\n PUBLIC B() :: SUPER $VR_S=NEW SUPER(1); ::EFcc\n::ECLASS', at(5, exige)),
        ('super-sem-parenteses', a+'CLASS B EXTENDS A ::\n PUBLIC B() :: SUPER; ::EFcc\n::ECLASS', "esperado '('"), ('super-sem-parenteses-em-expressao', a+'CLASS B EXTENDS A ::\n PUBLIC B() :: Int $VR_X=SUPER; ::EFcc\n::ECLASS', "esperado '('"), ('super-sem-ponto-e-virgula', a+'CLASS B EXTENDS A ::\n PUBLIC B() :: SUPER() ::EFcc\n::ECLASS', "esperado ';'"), ('super-com-metodo', a+'CLASS B EXTENDS A ::\n PUBLIC B() :: SUPER.Fcc_F(); ::EFcc\n::ECLASS', None), ('super-com-metodo-em-expressao', a+'CLASS B EXTENDS A ::\n PUBLIC Int Fcc_G() :: ret SUPER.Fcc_F(); ::EFcc\n::ECLASS', 'linha 4: chamada VOID sem valor: use como instrucao'),
        ('super-argumentos-demais', com_args+'CLASS B EXTENDS A ::\n PUBLIC B() :: SUPER(1,2); ::EFcc\n::ECLASS', "esperado ')'"), ('super-argumentos-sem-construtor', a+'CLASS B EXTENDS A ::\n PUBLIC B() :: SUPER(1); ::EFcc\n::ECLASS', "esperado ')'"), ('super-tipo-de-argumento', com_args+'CLASS B EXTENDS A ::\n PUBLIC B() :: SUPER("a"); ::EFcc\n::ECLASS', types('Int', 'Str')), ('super-sem-argumentos', com_args+'CLASS B EXTENDS A ::\n PUBLIC B() :: SUPER(); ::EFcc\n::ECLASS', 'expressao numerica esperada'),
        ('construtor-da-base-pelo-nome', com_args+'CLASS B EXTENDS A ::\n PUBLIC B() :: SUPER(1); this.A(1); ::EFcc\n::ECLASS', at(4, 'nome de CLASS nao e um valor: A; use NEW para criar o objeto')),
        *[('grafia-'+word, a+f'CLASS B {word} A :: ::ECLASS', at(3, f'grafia invalida: {word}; use EXTENDS')) for word in ('Extends', 'extends')], *[(f'grafia-{word}-obrigatorio', com_args+f'CLASS B EXTENDS A ::\n PUBLIC B() ::\n {word}(1); ::EFcc\n::ECLASS', at(5, f'grafia invalida: {word}; use SUPER')) for word in ('Super', 'super')], *[('grafia-'+word, a+f'CLASS B EXTENDS A ::\n PUBLIC B() :: {word}(); ::EFcc\n::ECLASS', at(4, f'grafia invalida: {word}; use SUPER')) for word in ('Super', 'super')],
        *[('futura-'+word.lower(), a+f'CLASS B EXTENDS A ::\n PUBLIC {word} VOID Fcc_G() :: ::EFcc\n::ECLASS', message and at(4, message)) for word, message in (('VIRT', None), ('OVRD', 'OVRD sem metodo VIRT ou ABSTRACT na base: Fcc_G'), ('FINAL', 'FINAL em metodo exige OVRD: Fcc_G'), ('ABSTRACT', 'metodo ABSTRACT exige ABSTRACT CLASS: Fcc_G'), ('VIRTUAL', 'grafia invalida: VIRTUAL; use VIRT'), ('OVERRIDE', 'grafia invalida: OVERRIDE; use OVRD'))],
        ('classe-This-antes-da-declaracao', '\nCLASS A ::\n PUBLIC A() :: Int $VR_X=This; ::EFcc\n::ECLASS\nCLASS This :: PUBLIC Int $VR_N; ::ECLASS', at(3, 'nome de CLASS nao e um valor: This; use NEW para criar o objeto')), ('classe-THIS-antes-da-declaracao', '\nDEFINITION T = THIS;\nCLASS THIS :: PUBLIC Int $VR_N; ::ECLASS', at(2, 'CLASS precisa ser declarada antes deste uso: THIS'))]:
        check(489, key, header, error=error, rc=1 if error else 0)
    check(489, 'super-em-funcao', a, 'SUPER();', error=at(5, outside), rc=1)
    check(489, 'classe-SUPER-sem-new', 'CLASS SUPER :: PUBLIC Int $VR_N; ::ECLASS', 'SUPER(1);', error=at(3, 'nome de CLASS nao e um valor: SUPER; use NEW para criar o objeto'), rc=1)
    check(489, 'super-no-for', a, 'FOR SUPER(); 1; 1 :: ::EFOR', error=at(5, outside), rc=1)
    check(489, 'metodo-inexistente-na-linha', a+'CLASS B EXTENDS A :: ::ECLASS', 'B $VR_B=NEW B(); $VR_B.Fcc_Z();', error=at(5, 'metodo inexistente em B: Fcc_Z'), rc=1)
    check(489, 'atributo-inexistente-na-linha', a+'CLASS B EXTENDS A :: ::ECLASS', 'B $VR_B=NEW B(); $VR_B.$VR_Z=1;', error=at(5, 'atributo inexistente em B: $VR_Z'), rc=1)
    check(489, 'new-com-argumentos-sem-construtor-proprio', 'CLASS A :: PUBLIC A() :: ::EFcc ::ECLASS\nCLASS B EXTENDS A :: ::ECLASS', 'B $VR_B=NEW B(1);', error="esperado ')'", rc=1)

    # The words are not reserved.
    for word in ('EXTENDS', 'SUPER', 'VIRT', 'OVRD', 'Extends', 'Super'):
        check(490, 'tipo-'+word, f'DEFINITION {word} = Int;', f'{word} $VR_A=3; Psh >> $VR_A;', '3')
        check(490, 'classe-'+word, cls(word, n, f('Fcc_F', 5)), f'{word} $VR_A=NEW {word}(); Psh >> $VR_A.$VR_N >> $VR_A.Fcc_F();', '05')
        check(490, 'enum-'+word, f'ENUM E :: {word}, OUTRO ::EENUM', f'E $VR_A={word}; Psh >> Str($VR_A);', word)
    check(490, 'heranca-com-tipos-de-mesmo-nome', cls('SUPER', n, 'SUPER(Int $VR_X) :: this.$VR_N=$VR_X; ::EFcc')+cls('EXTENDS EXTENDS SUPER', 'EXTENDS() :: SUPER(6); ::EFcc'), 'EXTENDS $VR_E=NEW EXTENDS(); SUPER $VR_S=$VR_E; Psh >> $VR_S.$VR_N;', '6')


if __name__ == '__main__':
    folder = Path(sys.argv[1])
    folder.mkdir()

    def save(group, name, source, files=None, **_):
        if not files and len(source) < 2000:
            (folder/f'{group}-{name}.akdl').write_text(source)
    register(save)
