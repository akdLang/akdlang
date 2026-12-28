"""Methods, this and constructors of a CLASS (POO-03).
Expected values are derived from docs/archive/technical/POO-03.md, not from the compiler output.
  methods.py FOLDER   writes the programs of one file, for the simulated failures"""
from pathlib import Path
import sys


def register(case):
    def check(group, name, header, body='', expected='', error=None, rc=0, helper='', stdin='', files=None):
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

    lixo = 'VOID Fcc_LIXO() :: Int $VR_I; Str $VR_S; FOR $VR_I=0; $VR_I<600; $VR_I++ :: $VR_S="a"+"b"; ::EFOR ::EFcc\n'
    contrato = ('CLASS Conta ::\n    PUBLIC Str $VR_TITULAR;\n    PUBLIC Double $VR_SALDO;\n\n    PUBLIC Conta(Str $VR_NOME, Double $VR_INICIAL) ::\n        this.$VR_TITULAR = $VR_NOME;\n        this.$VR_SALDO = $VR_INICIAL;\n    ::EFcc\n\n'
                '    PUBLIC VOID Fcc_DEPOSITAR(Double $VR_VALOR) ::\n        this.$VR_SALDO += $VR_VALOR;\n    ::EFcc\n\n    PUBLIC Double Fcc_DOBRO() ::\n        ret this.$VR_SALDO * 2;\n    ::EFcc\n::ECLASS\n')

    # Methods: parameters, results and calls follow the rules of functions.
    check(466, 'exemplo-do-contrato', contrato, 'Conta $VR_C = NEW Conta("Ana", 100);\n$VR_C.Fcc_DEPOSITAR(50);\nPsh >> $VR_C.$VR_TITULAR >> " " >> $VR_C.Fcc_DOBRO() \\L;', 'Ana 300\n')
    tipos = 'ENUM Cor :: VERMELHO, VERDE ::EENUM\nSTRUCT Par :: Int $VR_A; Str $VR_B; ::ESTRUCT\nLIVE STRUCT Item :: Int $VR_V; ::ESTRUCT\n'
    for key, ty, value, show, out in [
        ('int', 'Int', '-7', '{}', '-7'), ('float', 'Float', '0.5', '{}', '0.5'), ('double', 'Double', '-0.25', '{}', '-0.25'), ('bool', 'Bool', 'TRUE', '{}', '1'), ('byte', 'Byte', 'Byte(200)', '{}', '200'),
        ('char', 'Char', "'z'", '{}', 'z'), ('str', 'Str', '"ação"', '{}', 'ação'), ('enum', 'Cor', 'VERDE', 'Str({})', 'VERDE'), ('bigint', 'BigInt', 'Fcc_BIGINT("12345678901234567890")', '{}', '12345678901234567890')]:
        # The value goes through a parameter, an attribute when the type allows it, and the result.
        keep = '' if ty == 'BigInt' else f'{ty} $VR_G;'
        members = [f'{ty} Fcc_ECO(Int $VR_N, {ty} $VR_X, Str $VR_S) :: '+(f'this.$VR_G=$VR_X; ret this.$VR_G;' if keep else 'ret $VR_X;')+' ::EFcc']
        check(466, 'tipo-'+key, 'CALL_LIB AKMAG;\n'*(ty == 'BigInt')+tipos+cls('T', *([keep] if keep else []), *members), f'T $VR_T=NEW T(); Psh >> {show.format(f"$VR_T.Fcc_ECO(1,{value},{chr(34)*2})")};', out)
    obj = tipos+cls('T', 'Int $VR_N;', 'T $VR_P;', 'Par $VR_D;',
        'Par Fcc_PAR(Int $VR_A, Str $VR_B) :: Par $VR_X; $VR_X.$VR_A=$VR_A+this.$VR_N; $VR_X.$VR_B=$VR_B; this.$VR_D=$VR_X; ret $VR_X; ::EFcc',
        'Int Fcc_SOMA(Par $VR_X, Int $VR_Y) :: ret $VR_X.$VR_A*10+$VR_Y+this.$VR_N; ::EFcc',
        'Item Fcc_ITEM(Item $VR_I) :: $VR_I.$VR_V+=this.$VR_N; ret $VR_I; ::EFcc',
        'T Fcc_NOVO(Int $VR_V) :: T $VR_X=NEW T(); $VR_X.$VR_N=$VR_V; $VR_X.$VR_P=this; ret $VR_X; ::EFcc',
        'VOID Fcc_REFS(REF Int $VR_A, REF Str $VR_B) :: $VR_A+=this.$VR_N; $VR_B=$VR_B+"!"; ::EFcc',
        'Int Fcc_ARRAY(Int $VR_A[], Double $VR_M[][]) :: $VR_A[0]=this.$VR_N; ret Fcc_LEN($VR_A)+Int($VR_M[1][1]); ::EFcc',
        'Int Fcc_APLICA(Acao $VR_F, Int $VR_X) :: ret $VR_F($VR_X)+this.$VR_N; ::EFcc',
        'Int Fcc_FAT(Int $VR_K) :: IF $VR_K<2 :: ret 1; ::EIF ret $VR_K*this.Fcc_FAT($VR_K-1); ::EFcc',
        'Bool Fcc_PARES(Int $VR_K) :: IF $VR_K==0 :: ret TRUE; ::EIF ret this.Fcc_IMPARES($VR_K-1); ::EFcc',
        'Bool Fcc_IMPARES(Int $VR_K) :: IF $VR_K==0 :: ret FALSE; ::EIF ret this.Fcc_PARES($VR_K-1); ::EFcc',
        'VOID Fcc_SAI(Int $VR_K) :: IF $VR_K==1 :: ret; ::EIF this.$VR_N=$VR_K; ::EFcc',
        'Int Fcc_SEM_RET() :: this.$VR_N++; ::EFcc',
        'Double Fcc_MEIO(Double $VR_X) :: ret $VR_X/2; ::EFcc',
        'Int Fcc_OITO(Int $VR_A,Int $VR_B,Int $VR_C,Int $VR_E,Int $VR_F,Int $VR_G,Int $VR_H,Int $VR_I) :: ret $VR_A*10+$VR_I+this.$VR_N; ::EFcc',
        'Int Fcc_N() :: ret this.$VR_N; ::EFcc').replace('CLASS T', 'FBACK Int Acao(Int $VR_A);\nCLASS T')
    new = 'T $VR_T=NEW T(); $VR_T.$VR_N=2; '
    rows(466, obj, 'Int Fcc_TRIPLO(Int $VR_A) :: ret 3*$VR_A; ::EFcc\n', [
        ('retorno-struct', new+'Par $VR_X=$VR_T.Fcc_PAR(3,"b"); Psh >> $VR_X.$VR_A >> $VR_X.$VR_B >> $VR_T.$VR_D.$VR_A;', '5b5'),
        ('struct-em-argumento', new+'Psh >> $VR_T.Fcc_SOMA($VR_T.Fcc_PAR(3,"b"),4);', '56'),
        ('duas-structs', new+'T $VR_U=NEW T(); Par $VR_A=$VR_T.Fcc_PAR(1,"a"); Par $VR_B=$VR_U.Fcc_PAR(1,"b"); Psh >> $VR_A.$VR_A >> $VR_A.$VR_B >> $VR_B.$VR_A >> $VR_B.$VR_B;', '3a1b'),
        ('retorno-struct-por-atributo', new+'$VR_T.$VR_P=NEW T(); $VR_T.$VR_P.$VR_N=6; Par $VR_A=$VR_T.$VR_P.Fcc_PAR(1,"a"); Psh >> $VR_A.$VR_A >> $VR_A.$VR_B;', '7a'),
        ('live-struct', new+'Item $VR_I; Item $VR_J=$VR_T.Fcc_ITEM($VR_I); Psh >> $VR_I.$VR_V >> ($VR_I==$VR_J);', '21'),
        ('retorno-de-objeto', new+'T $VR_U=$VR_T.Fcc_NOVO(7); Psh >> $VR_U.$VR_N >> ($VR_U.$VR_P==$VR_T);', '71'),
        ('ref', new+'Int $VR_A=1; Str $VR_S="x"; $VR_T.Fcc_REFS(REF $VR_A,REF $VR_S); $VR_T.Fcc_REFS(REF $VR_T.$VR_N,REF $VR_S); Psh >> $VR_A >> $VR_S >> $VR_T.$VR_N;', '3x!!4'),
        ('array', new+'Int $VR_A[3]; Int $VR_L=2; Double $VR_M[$VR_L][$VR_L]; $VR_M[1][1]=5; Psh >> $VR_T.Fcc_ARRAY($VR_A,$VR_M) >> $VR_A[0];', '82'),
        ('fback', new+'Psh >> $VR_T.Fcc_APLICA(Fcc_TRIPLO,5);', '17'),
        ('recursao', new+'Psh >> $VR_T.Fcc_FAT(10);', '3628800'),
        ('recursao-mutua-e-posterior', new+'Psh >> $VR_T.Fcc_PARES(10) >> $VR_T.Fcc_PARES(7);', '10'),
        ('ret-vazio', new+'$VR_T.Fcc_SAI(1); Psh >> $VR_T.$VR_N; $VR_T.Fcc_SAI(5); Psh >> $VR_T.$VR_N;', '25'),
        ('sem-ret-em-int', new+'Psh >> $VR_T.Fcc_SEM_RET() >> $VR_T.$VR_N;', '03'),
        ('conversao', new+'Psh >> $VR_T.Fcc_MEIO(3); Int $VR_I=$VR_T.Fcc_MEIO(5); Psh >> $VR_I;', '1.52'),
        ('oito-parametros', new+'Psh >> $VR_T.Fcc_OITO(1,2,3,4,5,6,7,8);', '20'),
        ('em-expressao', new+'Psh >> 10-$VR_T.Fcc_N()*3+$VR_T.Fcc_N();', '6'),
        ('em-condicao', new+'IF $VR_T.Fcc_N()==2 && $VR_T.Fcc_PARES(2) :: Psh >> 1; ELSE :: Psh >> 2; ::EIF', '1'),
        ('em-laco', new+'Int $VR_I; FOR $VR_I=0; $VR_I<$VR_T.Fcc_N(); $VR_I++ :: Psh >> $VR_I; ::EFOR WHILE $VR_T.Fcc_N()<5 :: $VR_T.$VR_N++; ::EWHILE Psh >> $VR_T.$VR_N;', '015'),
        ('em-switch', new+'SWITCH $VR_T.Fcc_N() :: CASE 1 :: Psh >> "a"; ::ECASE CASE 2 :: Psh >> "b"; ::ECASE ::ESWITCH', 'b'),
        ('em-indice', new+'Int $VR_A[3]={4,5,6}; Psh >> $VR_A[$VR_T.Fcc_N()];', '6'),
        ('em-argumento-do-mesmo-metodo', new+'Psh >> $VR_T.Fcc_FAT($VR_T.Fcc_FAT(3));', '720'),
        ('retorno-descartado', new+'$VR_T.Fcc_SEM_RET(); $VR_T.Fcc_SEM_RET(); Psh >> $VR_T.$VR_N;', '4'),
        ('por-parenteses-no-resultado', new+'Psh >> ($VR_T.Fcc_N())+1;', '3'),
        ('espacos-e-comentarios', new+'Psh >> $VR_T /* a */ . // b\n Fcc_N /* c */ ( );', '2')])
    check(466, 'ref-de-objeto-e-parametro', cls('T', 'Int $VR_N;', 'Int Fcc_N() :: ret this.$VR_N; ::EFcc'), 'T $VR_T=NEW T(); $VR_T.$VR_N=1; Psh >> Fcc_A($VR_T) >> Fcc_B(REF $VR_T) >> $VR_T.Fcc_N();', '129',
          helper='Int Fcc_A(T $VR_X) :: ret $VR_X.Fcc_N(); ::EFcc\nInt Fcc_B(REF T $VR_X) :: Int $VR_R=$VR_X.Fcc_N()+1; $VR_X=NEW T(); $VR_X.$VR_N=9; ret $VR_R; ::EFcc\n')
    check(466, 'matriz-e-vetor', 'CALL_LIB AKTRIX;\n'+cls('T', 'Vector Fcc_V(Vector $VT_X) :: $VT_X[0]=9; ret $VT_X; ::EFcc'), 'T $VR_T=NEW T(); Vector $VT_A[2]={1,2}; Vector $VT_B[2]; $VT_B=$VR_T.Fcc_V($VT_A); Psh >> $VT_B[0] >> $VT_B[1] >> $VT_A[0];', '929')
    check(466, 'membros-em-qualquer-ordem', cls('T', 'Int Fcc_F() :: ret this.Fcc_G()+this.$VR_N; ::EFcc', 'T() :: this.$VR_N=4; ::EFcc', 'Int $VR_N;', 'Int Fcc_G() :: ret 1; ::EFcc'), 'T $VR_T=NEW T(); Psh >> $VR_T.Fcc_F();', '5')
    check(466, 'classe-posterior', cls('A', 'B Fcc_B(B $VR_X) :: $VR_X.$VR_N++; B $VR_Y=NEW B(); $VR_Y.$VR_N=$VR_X.Fcc_N(); ret $VR_Y; ::EFcc')+cls('B', 'Int $VR_N;', 'Int Fcc_N() :: ret this.$VR_N*2; ::EFcc'), 'A $VR_A=NEW A(); B $VR_B=NEW B(); B $VR_C=$VR_A.Fcc_B($VR_B); Psh >> $VR_B.$VR_N >> $VR_C.$VR_N;', '12')
    check(466, 'tipo-posterior', cls('A', 'Int Fcc_F(Gente $VR_X) :: ret $VR_X; ::EFcc')+'DEFINITION Gente = Int;', 'A $VR_A=NEW A(); Psh >> $VR_A.Fcc_F(3);', '3')
    check(466, 'sem-uso', cls('A', 'Int $VR_X;', 'Int Fcc_F() :: ret this.$VR_X; ::EFcc'), 'Psh >> 1;', '1')

    # this, and the isolation between objects.
    no = cls('No', 'Int $VR_V;', 'No $VR_P;', 'Str $VR_S;', 'No Fcc_EU() :: ret this; ::EFcc', 'Bool Fcc_IGUAL(No $VR_X) :: ret this==$VR_X; ::EFcc', 'Bool Fcc_NULO() :: ret this==NULL || !(this!=NULL); ::EFcc',
             'VOID Fcc_LIGA(No $VR_X) :: $VR_X.$VR_P=this; this.$VR_P=$VR_X; ::EFcc', 'VOID Fcc_SOMA(Int $VR_N) :: this.$VR_V+=$VR_N; ::EFcc', 'No Fcc_COPIA() :: No $VR_X=this; $VR_X.$VR_V++; ret $VR_X; ::EFcc',
             'VOID Fcc_REFS() :: Fcc_DOBRA(REF this.$VR_V); Fcc_DOBRA(REF this.$VR_P.$VR_V); ::EFcc', 'VOID Fcc_PASSA() :: Fcc_ZERA(this); ::EFcc', 'VOID Fcc_LE() :: Scn << this.$VR_V; ::EFcc',
             'Int Fcc_LOCAL(Int $VR_V) :: Int $VR_P=5; ret this.$VR_V*100+$VR_V*10+$VR_P; ::EFcc', 'VOID Fcc_TUDO() :: this.$VR_V=7; this.$VR_V-=1; this.$VR_V--; this.$VR_S="t"; FOR this.$VR_V=0; this.$VR_V<3; this.$VR_V++ :: Psh >> this.$VR_V; ::EFOR Psh >> this.$VR_S; ::EFcc')
    a = 'No $VR_A=NEW No(); No $VR_B=NEW No(); '
    rows(467, no, 'VOID Fcc_DOBRA(REF Int $VR_X) :: $VR_X*=2; ::EFcc\nVOID Fcc_ZERA(No $VR_X) :: $VR_X.$VR_V=0; ::EFcc\n', [
        ('retorno', a+'Psh >> ($VR_A.Fcc_EU()==$VR_A) >> ($VR_A.Fcc_EU()==$VR_B);', '10'), ('comparacao', a+'Psh >> $VR_A.Fcc_IGUAL($VR_A) >> $VR_A.Fcc_IGUAL($VR_B) >> $VR_A.Fcc_IGUAL(NULL);', '100'),
        ('nunca-null', a+'Psh >> $VR_A.Fcc_NULO();', '0'), ('guardado', a+'$VR_A.Fcc_LIGA($VR_B); Psh >> ($VR_A.$VR_P==$VR_B) >> ($VR_B.$VR_P==$VR_A);', '11'),
        ('variavel-local', a+'Psh >> ($VR_A.Fcc_COPIA()==$VR_A) >> $VR_A.$VR_V;', '11'), ('ref-de-atributo', a+'$VR_A.$VR_P=$VR_B; $VR_A.$VR_V=2; $VR_B.$VR_V=3; $VR_A.Fcc_REFS(); Psh >> $VR_A.$VR_V >> $VR_B.$VR_V;', '46'),
        ('argumento', a+'$VR_A.$VR_V=2; $VR_B.$VR_V=3; $VR_A.Fcc_PASSA(); Psh >> $VR_A.$VR_V >> $VR_B.$VR_V;', '03'), ('nome-local-igual-ao-atributo', a+'$VR_A.$VR_V=2; Psh >> $VR_A.Fcc_LOCAL(3) >> $VR_A.$VR_V;', '2352'),
        ('operacoes', a+'$VR_A.Fcc_TUDO(); Psh >> $VR_A.$VR_V >> $VR_B.$VR_V;', '012t30'),
        ('isolamento', a+'$VR_A.Fcc_SOMA(1); $VR_B.Fcc_SOMA(5); $VR_A.Fcc_SOMA(1); Psh >> $VR_A.$VR_V >> $VR_B.$VR_V;', '25'),
        ('duas-variaveis', a+'No $VR_C=$VR_A; $VR_C.Fcc_SOMA(4); $VR_A.Fcc_SOMA(1); Psh >> $VR_A.$VR_V >> $VR_C.$VR_V >> $VR_B.$VR_V;', '550'),
        ('pelo-caminho', a+'$VR_A.Fcc_LIGA($VR_B); $VR_A.$VR_P.Fcc_SOMA(3); $VR_A.$VR_P.$VR_P.Fcc_SOMA(4); Psh >> $VR_A.$VR_V >> $VR_B.$VR_V;', '43')])
    check(467, 'scn', no, a+'$VR_A.Fcc_LE(); Psh >> $VR_A.$VR_V;', '8', stdin='8', helper='VOID Fcc_DOBRA(REF Int $VR_X) :: ::EFcc\nVOID Fcc_ZERA(No $VR_X) :: ::EFcc\n')
    check(467, 'readline', 'CALL_LIB AKFILE;\n'+cls('L', 'Str $VR_S;', 'VOID Fcc_LE() :: File $VR_F=Fcc_OPEN("a.txt","r"); Fcc_READLINE($VR_F,this.$VR_S); Fcc_CLOSE($VR_F); ::EFcc'), 'L $VR_L=NEW L(); $VR_L.Fcc_LE(); Psh >> $VR_L.$VR_S;', 'oi', files={'a.txt': 'oi\nx\n'})

    # Constructor.
    ponto = cls('Ponto', 'Double $VR_X;', 'Double $VR_Y;', 'Str $VR_S;', 'Ponto(Double $VR_A, Double $VR_B) :: this.$VR_X=$VR_A; this.$VR_Y=$VR_B; ::EFcc')
    rows(468, ponto, 'Ponto Fcc_P() :: ret NEW Ponto(1,2); ::EFcc\nDouble Fcc_SX(Ponto $VR_P, Ponto $VR_Q) :: ret $VR_P.$VR_X*10+$VR_Q.$VR_X; ::EFcc\n', [
        ('parametros-e-conversao', 'Ponto $VR_P=NEW Ponto(3,0.5); Psh >> $VR_P.$VR_X >> "|" >> $VR_P.$VR_Y >> "|" >> $VR_P.$VR_S;', '3|0.5|'),
        ('em-retorno', 'Ponto $VR_P=Fcc_P(); Psh >> $VR_P.$VR_X >> $VR_P.$VR_Y;', '12'), ('em-argumentos', 'Psh >> Fcc_SX(NEW Ponto(1,0),NEW Ponto(2,0));', '12'),
        ('em-comparacao', 'Psh >> (NEW Ponto(1,2)==NEW Ponto(1,2)) >> (NEW Ponto(1,2)!=NULL);', '01'),
        ('em-laco', 'Ponto $VR_U; Int $VR_I; FOR $VR_I=0; $VR_I<3; $VR_I++ :: Ponto $VR_P=NEW Ponto($VR_I,$VR_I); Psh >> $VR_P.$VR_X >> ($VR_P==$VR_U); $VR_U=$VR_P; ::EFOR', '001020')])
    check(468, 'por-alias', ponto+'DEFINITION P = Ponto;', 'P $VR_P=NEW P(4,5); Psh >> $VR_P.$VR_X >> $VR_P.$VR_Y;', '45')
    check(468, 'sem-parametros', cls('A', 'Int $VR_N;', 'A() :: this.$VR_N=7; ::EFcc'), 'A $VR_A=NEW A(); Psh >> $VR_A.$VR_N;', '7')
    check(468, 'ausente-com-metodo', cls('A', 'Int $VR_N;', 'Int Fcc_N() :: ret this.$VR_N; ::EFcc'), 'A $VR_A=NEW A(); Psh >> $VR_A.Fcc_N();', '0')
    check(468, 'padroes-antes-do-construtor', tipos+cls('A', 'Int $VR_I;', 'Str $VR_S;', 'Cor $VR_C;', 'A $VR_P;', 'Item $VR_L;', 'A() :: Psh >> this.$VR_I >> "[" >> this.$VR_S >> "]" >> Str(this.$VR_C) >> (this.$VR_P==NULL) >> (this.$VR_L==NULL); ::EFcc'), 'A $VR_A=NEW A();', '0[]VERMELHO11')
    check(468, 'ret-antes-do-fim', cls('A', 'Int $VR_N;', 'A(Int $VR_X) :: this.$VR_N=1; IF $VR_X>0 :: ret; ::EIF this.$VR_N=2; ::EFcc'), 'A $VR_A=NEW A(1); A $VR_B=NEW A(0); Psh >> $VR_A.$VR_N >> $VR_B.$VR_N;', '12')
    check(468, 'cria-outros-objetos', cls('A', 'Int $VR_N;', 'A $VR_P;', 'A(Int $VR_X) :: this.$VR_N=$VR_X; IF $VR_X>0 :: this.$VR_P=NEW A($VR_X-1); ::EIF ::EFcc', 'Int Fcc_SOMA() :: IF this.$VR_P==NULL :: ret this.$VR_N; ::EIF ret this.$VR_N+this.$VR_P.Fcc_SOMA(); ::EFcc'), 'A $VR_A=NEW A(4); Psh >> $VR_A.Fcc_SOMA();', '10')
    check(468, 'chama-metodo', cls('A', 'Int $VR_N;', 'A() :: this.Fcc_MAIS(); this.Fcc_MAIS(); ::EFcc', 'VOID Fcc_MAIS() :: this.$VR_N++; ::EFcc'), 'A $VR_A=NEW A(); Psh >> $VR_A.$VR_N;', '2')
    check(468, 'this-sai-antes-do-fim', cls('Caixa', 'A $VR_A;')+cls('A', 'Int $VR_N;', 'A(Caixa $VR_C) :: this.$VR_N=1; $VR_C.$VR_A=this; Psh >> $VR_C.$VR_A.$VR_N; $VR_C.$VR_A.$VR_N=5; Psh >> this.$VR_N; this.$VR_N=6; ::EFcc'), 'Caixa $VR_C=NEW Caixa(); A $VR_A=NEW A($VR_C); Psh >> $VR_C.$VR_A.$VR_N >> ($VR_C.$VR_A==$VR_A);', '1561')
    check(468, 'ref-array-struct-e-fback', tipos+'FBACK Int Acao(Int $VR_A);\n'+cls('A', 'Int $VR_N;', 'A(REF Int $VR_R, Int $VR_V[], Par $VR_P, Acao $VR_F) :: $VR_R=9; this.$VR_N=$VR_F($VR_V[1]+$VR_P.$VR_A); ::EFcc'), 'Int $VR_R; Int $VR_V[2]={1,2}; Par $VR_P; $VR_P.$VR_A=3; A $VR_A=NEW A(REF $VR_R,$VR_V,$VR_P,Fcc_D); Psh >> $VR_R >> $VR_A.$VR_N;', '910', helper='Int Fcc_D(Int $VR_A) :: ret 2*$VR_A; ::EFcc\n')
    check(468, 'classe-so-com-construtor', cls('A', 'A(Int $VR_N) :: Psh >> $VR_N; ::EFcc'), 'A $VR_A=NEW A(3); A $VR_B=NEW A(4); Psh >> ($VR_A==$VR_B);', '340')
    check(468, 'classe-so-com-metodo', cls('A', 'Int Fcc_F() :: ret 8; ::EFcc'), 'A $VR_A=NEW A(); A $VR_B=NEW A(); Psh >> $VR_A.Fcc_F() >> ($VR_A==$VR_B);', '80')

    # Names.
    f = 'Int Fcc_F() :: ret {}; ::EFcc'.format
    check(469, 'mesmo-nome-em-duas-classes', cls('A', f(1))+cls('B', f(2)), 'A $VR_A=NEW A(); B $VR_B=NEW B(); Psh >> $VR_A.Fcc_F() >> $VR_B.Fcc_F();', '12')
    check(469, 'mesmo-nome-de-funcao', cls('A', f(1), 'Int Fcc_G() :: ret Fcc_F()*10+this.Fcc_F(); ::EFcc'), 'A $VR_A=NEW A(); Psh >> $VR_A.Fcc_F() >> Fcc_F() >> $VR_A.Fcc_G();', '1331', helper=f(3))
    check(469, 'mesmo-nome-de-biblioteca', 'CALL_LIB AKMATH;\n'+cls('A', 'Double Fcc_SQRT(Double $VR_X) :: ret Fcc_SQRT($VR_X)+100; ::EFcc', 'Int Fcc_LEN(Int $VR_X) :: ret $VR_X; ::EFcc'), 'A $VR_A=NEW A(); Psh >> $VR_A.Fcc_SQRT(9) >> Fcc_SQRT(9) >> $VR_A.Fcc_LEN(5);', '10335')
    check(469, 'parametro-e-local-como-atributo', cls('A', 'Int $VR_X;', 'VOID Fcc_X(Int $VR_X) :: $VR_X=9; this.$VR_X+=1; ::EFcc'), 'Int $VR_X=5; A $VR_A=NEW A(); $VR_A.Fcc_X($VR_X); Psh >> $VR_X >> $VR_A.$VR_X;', '51')
    check(469, 'this-em-maiusculas-declarado', 'DEFINITION THIS = Int;\nENUM E :: This ::EENUM\n'+cls('A', 'THIS Fcc_F(THIS $VR_THIS) :: ret $VR_THIS; ::EFcc'), 'A $VR_A=NEW A(); Psh >> $VR_A.Fcc_F(3) >> Str(This);', '3This')
    # D3 reserves only this, in lower case.
    for word in ('This', 'THIS'):
        check(469, 'classe-'+word, cls(word, 'Int $VR_N;', 'Int Fcc_N() :: ret this.$VR_N; ::EFcc'), f'{word} $VR_A=NEW {word}(); {word} $VR_B; {word} $VR_C=NULL; $VR_A.$VR_N=4; IF $VR_B==$VR_C :: {word} $VR_E=$VR_A; $VR_E.$VR_N++; ::EIF FOR {word} $VR_D=$VR_A; $VR_D.$VR_N<7; $VR_D.$VR_N++ :: ::EFOR Psh >> $VR_A.Fcc_N();', '7')
    check(469, 'fechamentos-em-texto-e-comentario', cls('A', 'Str Fcc_F() :: /* ::EFcc ::ECLASS */ ret "::EFcc ::ECLASS"; // ::EFcc\n ::EFcc', 'Int $VR_N;'), 'A $VR_A=NEW A(); Psh >> $VR_A.Fcc_F() >> $VR_A.$VR_N;', '::EFcc ::ECLASS0')

    # NULL: the object is checked before the arguments, also when this is not used.
    nulo = cls('No', 'Int $VR_V;', 'No $VR_P;', 'Int Fcc_V(Int $VR_X) :: ret 1; ::EFcc', 'VOID Fcc_N() :: ::EFcc', 'Int Fcc_DENTRO() ::\n ret this.$VR_P.Fcc_V(1); ::EFcc').replace('\n PUBLIC', ' PUBLIC').replace('::\n ret', ':: ret').replace('\n::ECLASS\n', ' ::ECLASS')
    for key, body, name, out in [
        ('expressao', 'No $VR_A;\nPsh >> $VR_A.Fcc_V(1);', 'chamada de metodo em objeto NULL: Fcc_V', ''), ('instrucao', 'No $VR_A;\n$VR_A.Fcc_N();', 'chamada de metodo em objeto NULL: Fcc_N', ''),
        ('antes-dos-argumentos', 'No $VR_A;\n$VR_A.Fcc_V(Fcc_I());', 'chamada de metodo em objeto NULL: Fcc_V', ''), ('fim-do-caminho', 'No $VR_A=NEW No();\n$VR_A.$VR_P.Fcc_N();', 'chamada de metodo em objeto NULL: Fcc_N', ''),
        ('meio-do-caminho', 'No $VR_A;\n$VR_A.$VR_P.Fcc_N();', 'acesso a atributo de objeto NULL: $VR_P', ''), ('depois-de-null', 'No $VR_A=NEW No(); $VR_A.Fcc_N(); $VR_A=NULL;\n$VR_A.Fcc_N();', 'chamada de metodo em objeto NULL: Fcc_N', ''),
        ('parametro-ref', 'No $VR_A;\nFcc_R(REF $VR_A);', None, '')]:
        line = 5 if key == 'parametro-ref' else 4
        helper = 'Int Fcc_I() :: Psh >> "i"; ret 1; ::EFcc\nVOID Fcc_R(REF No $VR_X) :: $VR_X.Fcc_N(); ::EFcc\n'
        where = 'case.akdl:8: chamada de metodo em objeto NULL: Fcc_N' if name is None else f'case.akdl:{line}: {name}'
        check(470, 'erro-'+key, nulo, body, out, where, 2, helper)
    check(470, 'erro-dentro-do-metodo', nulo, 'No $VR_A=NEW No();\nPsh >> $VR_A.Fcc_DENTRO();', '', 'case.akdl:1: chamada de metodo em objeto NULL: Fcc_V', 2)
    check(470, 'curto-circuito', nulo, 'No $VR_A; Psh >> ($VR_A!=NULL && $VR_A.Fcc_V(1)==1);', '0')

    # Order: the object is chosen first, and the arguments go from left to right.
    ordem = cls('A', 'Int $VR_N;', 'A $VR_P;', 'Int Fcc_F(Int $VR_X, Int $VR_Y) :: ret this.$VR_N*100+$VR_X*10+$VR_Y; ::EFcc', 'Int Fcc_SOLTA(REF A $VR_X) :: $VR_X=NULL; ret this.$VR_N; ::EFcc', 'A(Int $VR_X) :: this.$VR_N=$VR_X; ::EFcc')
    helper = 'Int Fcc_TROCA(REF A $VR_X, Int $VR_R) :: $VR_X=NEW A(9); ret $VR_R; ::EFcc\nInt Fcc_D(Int $VR_X) :: Psh >> $VR_X; ret $VR_X; ::EFcc\n'
    rows(471, ordem, helper, [
        ('argumento-troca-a-variavel', 'A $VR_A=NEW A(1); Psh >> $VR_A.Fcc_F(Fcc_TROCA(REF $VR_A,2),3) >> $VR_A.$VR_N;', '1239'),
        ('argumento-troca-o-atributo', 'A $VR_A=NEW A(1); $VR_A.$VR_P=NEW A(4); Psh >> $VR_A.$VR_P.Fcc_F(Fcc_TROCA(REF $VR_A.$VR_P,2),3) >> $VR_A.$VR_P.$VR_N;', '4239'),
        ('metodo-solta-a-variavel', 'A $VR_A=NEW A(6); Psh >> $VR_A.Fcc_SOLTA(REF $VR_A) >> ($VR_A==NULL);', '61'),
        ('esquerda-para-a-direita', 'A $VR_A=NEW A(1); Psh >> $VR_A.Fcc_F(Fcc_D(5),Fcc_D(6));', '56156'),
        ('argumentos-do-construtor', 'A $VR_A=NEW A(1); $VR_A=NEW A($VR_A.$VR_N+Fcc_D(4)); Psh >> $VR_A.$VR_N;', '45')])

    # Refused. Lines count from the header, of 8 lines.
    conta = 'CLASS Conta ::\n PUBLIC Int $VR_N; PUBLIC Conta $VR_P;\n PUBLIC Conta(Int $VR_X) :: this.$VR_N=$VR_X; ::EFcc\n PUBLIC VOID Fcc_V(Int $VR_X) :: ::EFcc\n PUBLIC Int Fcc_I() :: ret 1; ::EFcc\n PUBLIC Conta Fcc_C() :: ret this; ::EFcc\n::ECLASS\nCLASS Vazia :: PUBLIC Int $VR_N; ::ECLASS'
    a = 'Conta $VR_A=NEW Conta(1); '
    types, needs = 'tipos incompativeis: esperado {}, recebido {}'.format, 'chamada de metodo requer variavel ou this'
    outside, value = 'this apenas em metodo ou construtor de CLASS', 'nome de CLASS nao e um valor: Conta; use NEW para criar o objeto'
    for key, body, message in [
        ('metodo-inexistente', a+'$VR_A.Fcc_X();', at(10, 'metodo inexistente em Conta: Fcc_X')), ('metodo-inexistente-em-expressao', a+'Psh >> $VR_A.$VR_P.Fcc_X();', at(10, 'metodo inexistente em Conta: Fcc_X')),
        ('metodo-de-outra-classe', 'Vazia $VR_X=NEW Vazia(); $VR_X.Fcc_I();', at(10, 'metodo inexistente em Vazia: Fcc_I')), ('metodo-sem-objeto', 'Fcc_I();', 'funcao inexistente: Fcc_I'),
        ('void-em-expressao', a+'Psh >> $VR_A.Fcc_V(1);', 'chamada VOID sem valor: use como instrucao'), ('faltam-argumentos', a+'$VR_A.Fcc_V();', 'expressao numerica esperada'), ('sobram-argumentos', a+'$VR_A.Fcc_V(1,2);', "esperado ')'"),
        ('argumento-de-outro-tipo', a+'$VR_A.Fcc_V("a");', types('Int', 'Str')), ('retorno-de-outro-tipo', a+'Str $VR_S=$VR_A.Fcc_I();', types('Str', 'Int')), ('sem-parenteses', a+'Psh >> $VR_A.Fcc_I;', "esperado '('"),
        ('ref-inesperado', a+'$VR_A.Fcc_V(REF $VR_A.$VR_N);', 'REF na chamada exige parametro REF'), ('atribuir-a-chamada', a+'$VR_A.Fcc_I()=3;', "esperado ';'"), ('scn-de-metodo', a+'Scn << $VR_A.Fcc_I();', 'Scn requer variavel numerica ou Char'),
        ('sobre-new', 'Psh >> NEW Conta(1).Fcc_I();', at(10, needs)), ('sobre-new-em-instrucao', 'NEW Conta(1).Fcc_I();', at(10, needs)), ('encadeada', a+'Psh >> $VR_A.Fcc_C().Fcc_I();', at(10, needs)), ('encadeada-em-instrucao', a+'$VR_A.Fcc_C().Fcc_I();', at(10, needs)),
        ('sobre-parenteses', a+'Psh >> ($VR_A).Fcc_I();', at(10, needs)), ('atributo-do-retorno', a+'Psh >> $VR_A.Fcc_C().$VR_N;', at(10, 'acesso a atributo requer variavel')),
        ('sobre-int', 'Int $VR_I; $VR_I.Fcc_I();', at(10, 'chamada de metodo requer objeto de CLASS, recebido Int')), ('sobre-atributo-int', a+'Psh >> $VR_A.$VR_N.Fcc_I();', at(10, 'chamada de metodo requer objeto de CLASS, recebido Int')),
        ('sobre-array', 'Int $VR_I[2]; $VR_I.Fcc_I();', at(10, 'chamada de metodo requer objeto de CLASS, recebido array')), ('nao-declarada', '$VR_Z.Fcc_I();', 'variavel nao declarada: $VR_Z'),
        ('this-em-funcao', 'Psh >> (this==NULL);', at(10, outside)), ('this-em-funcao-instrucao', 'this.Fcc_I();', at(10, outside)), ('this-em-funcao-atributo', 'this.$VR_N=1;', at(10, outside)), ('this-em-case', 'SWITCH 1 :: CASE this :: ::ECASE ::ESWITCH', at(10, outside)),
        ('fback', a+'Fcc_F($VR_A.Fcc_I());', at(10, 'FBACK requer metodo sem parenteses: Fcc_I')), ('fback-de-nome-solto', 'Fcc_F(Fcc_I);', 'FBACK requer nome de funcao do programa ou parametro FBACK, sem parenteses'),
        ('construtor-sem-new', 'Conta $VR_B=Conta(1);', at(10, value)), ('construtor-sem-new-em-instrucao', 'Conta(1);', at(10, value)), ('construtor-sem-new-no-for', 'FOR Conta(1); 1; Conta(1) :: ::EFOR', at(10, value)), ('construtor-sem-new-no-passo', 'Int $VR_I; FOR $VR_I=0; $VR_I<2; Conta(1) :: ::EFOR', at(10, value)), ('construtor-pelo-objeto', a+'$VR_A.Conta(1);', at(10, value)), ('new-em-instrucao', 'NEW Conta(1);', at(10, 'objeto criado por NEW precisa ser guardado: Conta')),
        ('new-sem-argumentos', 'Conta $VR_B=NEW Conta();', 'expressao numerica esperada'), ('new-com-argumento-de-outro-tipo', 'Conta $VR_B=NEW Conta("a");', types('Int', 'Str')), ('new-com-argumentos-demais', 'Conta $VR_B=NEW Conta(1,2);', "esperado ')'"),
        ('new-com-argumento-sem-construtor', 'Vazia $VR_B=NEW Vazia(1);', "esperado ')'")]:
        # The FBACK type shares the last line of the first class, so the lines stay the same.
        if key in ('sobre-new','sobre-new-em-instrucao','encadeada','encadeada-em-instrucao'):
            check(472,key,conta,body,expected='1' if 'Psh' in body else '')
            continue
        fback = 'fback' in key
        check(472, key, conta.replace('\nCLASS Vazia', ' FBACK Int Acao();\nCLASS Vazia') if fback else conta, body, error=message, rc=1, helper='VOID Fcc_F(Acao $VR_F) :: ::EFcc\n' if fback else '')
    for key, member, message in [
        ('atribuir-this', 'VOID Fcc_X() :: this=NULL; ::EFcc', at(2, 'this nao pode ser alterado')), ('atribuir-this-no-construtor', 'A() :: this=NEW A(); ::EFcc', at(2, 'this nao pode ser alterado')), ('ref-this', 'VOID Fcc_X() :: Fcc_R(REF this); ::EFcc', at(2, 'this nao pode ser alterado')),
        ('incrementar-this', 'VOID Fcc_X() :: this++; ::EFcc', at(2, 'this nao pode ser alterado')), ('scn-this', 'VOID Fcc_X() :: Scn << this; ::EFcc', at(2, 'this nao pode ser alterado')),
        ('psh-this', 'VOID Fcc_X() :: Psh >> this; ::EFcc', at(2, 'Psh nao imprime objeto de CLASS: A')), ('declarar-this', 'VOID Fcc_X() :: Int this=1; ::EFcc', 'identificador esperado: $VR_'), ('parametro-this', 'VOID Fcc_X(Int this) :: ::EFcc', at(2, 'identificador esperado: $VR_')),
        *[('grafia-'+word, f'VOID Fcc_X() :: {word}.$VR_N=1; ::EFcc', at(2, f'grafia invalida: {word}; use this')) for word in ('THIS', 'This')], ('grafia-em-expressao', 'Int Fcc_X() :: ret THIS.$VR_N; ::EFcc', at(2, 'grafia invalida: THIS; use this')),
        ('grafia-no-for', 'VOID Fcc_X() :: FOR THIS.$VR_N=0; this.$VR_N<2; this.$VR_N++ :: ::EFOR ::EFcc', at(2, 'grafia invalida: THIS; use this')), ('grafia-no-passo', 'VOID Fcc_X() :: FOR this.$VR_N=0; this.$VR_N<2; THIS.$VR_N++ :: ::EFOR ::EFcc', at(2, 'grafia invalida: THIS; use this')), ('grafia-em-scn', 'VOID Fcc_X() :: Scn << THIS.$VR_N; ::EFcc', at(2, 'grafia invalida: THIS; use this')), ('construtor-sem-new-no-metodo', 'VOID Fcc_X() :: A(); ::EFcc', at(2, 'nome de CLASS nao e um valor: A; use NEW para criar o objeto')),
        ('atributo-sem-this', 'VOID Fcc_X() :: $VR_N=1; ::EFcc', 'variavel nao declarada: $VR_N'), ('metodo-sem-this', 'VOID Fcc_X() :: Fcc_X(); ::EFcc', 'funcao inexistente: Fcc_X'), ('atributo-inexistente', 'VOID Fcc_X() :: this.$VR_Z=1; ::EFcc', at(2, 'atributo inexistente em A: $VR_Z')),
        ('construtor-pelo-this', 'VOID Fcc_X() :: this.A(); ::EFcc', at(2, 'nome de CLASS nao e um valor: A; use NEW para criar o objeto')),
        ('ret-com-valor-no-construtor', 'A() :: ret 1; ::EFcc', at(2, 'construtor de CLASS nao tem retorno: A')), ('ret-this-no-construtor', 'A() :: ret this; ::EFcc', at(2, 'construtor de CLASS nao tem retorno: A')), ('void-antes-do-construtor', 'VOID A() :: ::EFcc', at(2, 'construtor de CLASS nao tem retorno: A')),
        ('tipo-antes-do-construtor', 'Int A(Int $VR_X) :: ::EFcc', at(2, 'construtor de CLASS nao tem retorno: A')), ('ret-com-valor-em-void', 'VOID Fcc_X() :: ret 1; ::EFcc', "ret em VOID exige apenas ';'"), ('ret-sem-valor', 'Int Fcc_X() :: ret; ::EFcc', 'ret sem valor requer funcao VOID'),
        ('sem-ret-em-todos-os-caminhos', 'A Fcc_X() :: IF this.$VR_N==1 :: ret this; ::EIF ::EFcc', 'retorno A obrigatorio em todos os caminhos'), ('main', 'Int Fcc_MAIN() :: ret 0; ::EFcc', at(2, 'Fcc_MAIN nao pode ser metodo de CLASS')),
        ('prefixo-repetido', 'Int Fcc_Fcc() :: ret 0; ::EFcc', at(2, 'nome de funcao nao pode repetir o prefixo Fcc_: Fcc_Fcc')), ('tipo-desconhecido', 'Nada Fcc_X() :: ::EFcc', at(2, 'tipo esperado')), ('sem-tipo', 'Fcc_X() :: ::EFcc', at(2, 'tipo esperado')), ('parametro-de-tipo-desconhecido', 'VOID Fcc_X(Nada $VR_X) :: ::EFcc', at(2, 'tipo esperado')),
        ('parametro-repetido', 'VOID Fcc_X(Int $VR_X, Int $VR_X) :: ::EFcc', 'variavel duplicada: $VR_X'), ('sem-abertura', 'VOID Fcc_X() ret; ::EFcc', at(2, "esperado '::'")), ('sem-fechamento', 'VOID Fcc_X() :: Psh >> 1;', at(3, "esperado 'EFcc'")), ('sem-lista-de-parametros', 'VOID Fcc_X :: ::EFcc', at(2, "esperado '('")),
        ('metodo-const', 'CONST Int Fcc_X() :: ret 1; ::EFcc', at(2, 'tipo esperado')), ('funcao-interna', 'VOID Fcc_X() :: Int Fcc_Y() :: ret 1; ::EFcc', 'identificador esperado: $VR_')]:
        check(472, key, f'CLASS A :: PUBLIC Int $VR_N;\n PUBLIC {member}\n::ECLASS', error=message, rc=1, helper='VOID Fcc_R(REF A $VR_X) :: ::EFcc\n')
    for key, text, message in [
        ('metodo-repetido', 'CLASS A :: PUBLIC Int Fcc_X() :: ret 1; ::EFcc\n PUBLIC VOID Fcc_X() :: ::EFcc\n::ECLASS', at(2, 'metodo de CLASS repetido: Fcc_X')), ('dois-construtores', 'CLASS A :: PUBLIC A() :: ::EFcc\n PUBLIC A() :: ::EFcc\n::ECLASS', at(2, 'CLASS aceita um so construtor: A')),
        ('construtor-sem-public', 'CLASS A ::\n A() :: ::EFcc\n::ECLASS', at(2, 'metodo de CLASS exige PUBLIC, PRIVATE ou PROTECTED: A')), ('metodo-sem-public', 'CLASS A ::\n VOID Fcc_X() :: ::EFcc\n::ECLASS', at(2, 'metodo de CLASS exige PUBLIC, PRIVATE ou PROTECTED: Fcc_X')),
        ('construtor-de-outro-nome', 'CLASS B :: PUBLIC Int $VR_N; ::ECLASS\nCLASS A ::\n PUBLIC B() :: ::EFcc\n::ECLASS', at(3, 'identificador esperado: $VR_')), ('classe-sem-fechamento', '\nCLASS A ::\n PUBLIC VOID Fcc_X() :: ::EFcc', at(2, 'CLASS sem fechamento: A; esperado ::ECLASS')),
        ('grafia-em-readline', 'CALL_LIB AKFILE;\nCLASS L :: PUBLIC Str $VR_S;\n PUBLIC VOID Fcc_X() :: File $VR_F=Fcc_OPEN("a","r"); Fcc_READLINE($VR_F,This.$VR_S); ::EFcc\n::ECLASS', at(3, 'grafia invalida: This; use this')),
        ('reservada-this', 'DEFINITION this = Int;', 'nome de DEFINITION invalido ou reservado: this')]:
        check(472, key, text, error=message, rc=1)

    # Collector: an object held only by the call.
    vivo = cls('No', 'Int $VR_V;', 'Str $VR_S;', 'No $VR_P;', 'No(Int $VR_X) :: this.$VR_V=$VR_X; this.$VR_S="n"+Str($VR_X); Fcc_LIXO(); this.$VR_P=NULL; ::EFcc', 'Str Fcc_S() :: Fcc_LIXO(); ret this.$VR_S; ::EFcc',
               'Str Fcc_SOLTA(REF No $VR_X) :: $VR_X=NULL; Fcc_LIXO(); ret this.$VR_S; ::EFcc', 'Str Fcc_JUNTA(No $VR_A, No $VR_B) :: Fcc_LIXO(); ret this.$VR_S+$VR_A.$VR_S+$VR_B.$VR_S; ::EFcc', 'No Fcc_ATE(Int $VR_N) :: No $VR_X=NEW No($VR_N); $VR_X.$VR_P=this; IF $VR_N<20 :: ret $VR_X.Fcc_ATE($VR_N+1); ::EIF ret $VR_X; ::EFcc')
    rows(473, vivo, lixo+'Int Fcc_TROCA(REF No $VR_X) :: $VR_X=NULL; Fcc_LIXO(); ret 5; ::EFcc\n', [
        ('objeto-em-construcao', 'No $VR_A=NEW No(3); Psh >> $VR_A.$VR_V >> $VR_A.$VR_S;', '3n3'), ('so-por-this', 'No $VR_A=NEW No(4); Psh >> $VR_A.Fcc_SOLTA(REF $VR_A) >> ($VR_A==NULL);', 'n41'),
        ('argumentos-novos', 'No $VR_A=NEW No(1); Psh >> $VR_A.Fcc_JUNTA(NEW No(2),NEW No(3));', 'n1n2n3'), ('new-como-operandos', 'Psh >> (NEW No(1)==NEW No(2));', '0'),
        ('argumento-que-coleta', 'No $VR_A=NEW No(7); No $VR_B=NEW No(Fcc_TROCA(REF $VR_A)); Psh >> $VR_B.$VR_S >> ($VR_A==NULL);', 'n51'),
        ('cadeia-recursiva', 'No $VR_A=NEW No(0); $VR_A=$VR_A.Fcc_ATE(1); Int $VR_T; WHILE $VR_A!=NULL :: $VR_T+=$VR_A.$VR_V; $VR_A=$VR_A.$VR_P; ::EWHILE Psh >> $VR_T;', '210'),
        ('muitos-objetos', 'No $VR_A; Int $VR_I; FOR $VR_I=0; $VR_I<30; $VR_I++ :: $VR_A=NEW No($VR_I); ::EFOR Psh >> $VR_A.Fcc_S();', 'n29')])

    # Underflow marks in a numerical callback.
    libs = 'CALL_LIB AKMATH; CALL_LIB AKSOLVER; CALL_LIB AKFLUX;\nSTRUCT Duplo :: Double $VR_X; Double $VR_Y; ::ESTRUCT\n'
    lose = 'Fcc_DERIV("Fcc_IN",0,0.25)'
    marks = libs+cls('Obj', 'Double $VR_A;', 'Double $VR_B;', 'Double Fcc_ECO(Double $VR_X, Double $VR_Y) :: ret $VR_X; ::EFcc', 'Double Fcc_LE() :: ret this.$VR_A; ::EFcc', 'VOID Fcc_GRAVA(Double $VR_X) :: this.$VR_A=$VR_X; ::EFcc', 'Double Fcc_PERDE() :: ret '+lose+'; ::EFcc',
                     'Duplo Fcc_DUPLO(Double $VR_X) :: Duplo $VR_D; $VR_D.$VR_Y=$VR_X; ret $VR_D; ::EFcc', 'VOID Fcc_REF(REF Double $VR_X) :: $VR_X=this.$VR_A; ::EFcc')
    com = marks.replace('CLASS Obj ::', 'CLASS Obj ::\n PUBLIC Obj(Double $VR_X) :: this.$VR_B=$VR_X; ::EFcc')
    obj = 'Obj $VR_O=NEW Obj(); '
    for key, header, body, bad in [
        ('sem-perda', marks, obj+'$VR_O.Fcc_GRAVA(0); ret $VR_X+$VR_O.Fcc_LE();', False), ('parametro-e-retorno', marks, obj+f'ret $VR_X+$VR_O.Fcc_ECO({lose},0);', True), ('outro-parametro', marks, obj+f'ret $VR_X+$VR_O.Fcc_ECO(0,{lose});', False),
        ('gravado-e-lido', marks, obj+f'$VR_O.Fcc_GRAVA({lose}); ret $VR_X+$VR_O.Fcc_LE();', True), ('sobrescrito', marks, obj+f'$VR_O.Fcc_GRAVA({lose}); $VR_O.Fcc_GRAVA(0); ret $VR_X+$VR_O.Fcc_LE();', False),
        ('outro-objeto', marks, obj+f'Obj $VR_Q=NEW Obj(); $VR_Q.Fcc_GRAVA({lose}); ret $VR_X+$VR_O.Fcc_LE();', False), ('perdido-no-metodo', marks, obj+'ret $VR_X+$VR_O.Fcc_PERDE();', True),
        ('retorno-struct', marks, obj+f'Duplo $VR_D=$VR_O.Fcc_DUPLO({lose}); ret $VR_X+$VR_D.$VR_Y;', True), ('retorno-struct-limpo', marks, obj+f'Duplo $VR_D=$VR_O.Fcc_DUPLO({lose}); ret $VR_X+$VR_D.$VR_X;', False),
        ('ref', marks, obj+f'Double $VR_Z; $VR_O.Fcc_GRAVA({lose}); $VR_O.Fcc_REF(REF $VR_Z); ret $VR_X+$VR_Z;', True), ('construtor', com, f'Obj $VR_O=NEW Obj({lose}); ret $VR_X+$VR_O.$VR_B;', True), ('construtor-outro-atributo', com, f'Obj $VR_O=NEW Obj({lose}); ret $VR_X+$VR_O.$VR_A;', False)]:
        check(474, 'underflow-'+key, header, 'Psh >> Fcc_NEWTON("Fcc_F",0,1e-8,10);', '' if bad else '0', 'underflow' if bad else None, 2 if bad else 0,
              'Double Fcc_F(Double $VR_X) :: '+body+' ::EFcc\nDouble Fcc_IN(Double $VR_T) :: ret 1e300*Fcc_EXP($VR_T-800.0)+1e-120; ::EFcc\n')
    check(474, 'raiz-por-metodo', libs+cls('Curva', 'Double $VR_K;', 'Curva(Double $VR_X) :: this.$VR_K=$VR_X; ::EFcc', 'Double Fcc_Y(Double $VR_X) :: ret $VR_X*$VR_X-this.$VR_K; ::EFcc'), 'Psh >> (Fcc_ABS(Fcc_NEWTON("Fcc_F",1,1e-12,50)-1.4142135623730951)<1e-9);', '1',
          helper='Double Fcc_F(Double $VR_X) :: Curva $VR_C=NEW Curva(2); ret $VR_C.Fcc_Y($VR_X); ::EFcc\n')

    # IMPORT.
    module = 'IMPORT "util.akdl";\n'
    util = cls('No', 'Int $VR_V;', 'No(Int $VR_X) :: this.$VR_V=$VR_X+Fcc_U(); ::EFcc', 'Int Fcc_V() :: ret this.$VR_V; ::EFcc')+'Int Fcc_U() :: ret 1; ::EFcc\n'
    use = 'No $VR_A=NEW No(2); Psh >> $VR_A.Fcc_V();'
    check(475, 'classe-importada', module, use, '3', files={'util.akdl': util})
    check(475, 'por-import-lib', 'IMPORT_LIB "util.akdl";\n', use, '3', files={'util.akdl': 'LIB UTIL ::\n'+util+'::ELIB\n'})
    check(475, 'parametro-de-classe-importada', module+cls('Dono', 'Int Fcc_F(No $VR_N) :: ret $VR_N.Fcc_V()*2; ::EFcc'), 'Dono $VR_D=NEW Dono(); Psh >> $VR_D.Fcc_F(NEW No(4));', '10', files={'util.akdl': util})
    check(475, 'mesmo-metodo-nos-dois-arquivos', module+cls('Eu', 'Int Fcc_V() :: ret 8; ::EFcc'), 'Eu $VR_E=NEW Eu(); No $VR_A=NEW No(2); Psh >> $VR_E.Fcc_V() >> $VR_A.Fcc_V();', '83', files={'util.akdl': util})
    chain = {'util.akdl': 'IMPORT "c.akdl";\nNo Fcc_N() :: ret NEW No(5); ::EFcc\n', 'c.akdl': util}
    check(475, 'new-nao-importado-diretamente', module, 'Psh >> (NEW No(1)==NULL);', error='linha 4: No esta em c.akdl; importe "c.akdl"', rc=1, files=chain)
    check(475, 'parametro-nao-importado', module+'CLASS D ::\n PUBLIC VOID Fcc_F(No $VR_N) :: ::EFcc\n::ECLASS', error=at(3, 'No esta em c.akdl; importe "c.akdl"'), rc=1, files=chain)
    check(475, 'funcao-nao-importada-no-metodo', module, use, error='linha 3: Fcc_Z esta em case.akdl, que importa este arquivo', rc=1, helper='Int Fcc_Z() :: ret 1; ::EFcc\n', files={'util.akdl': util.replace('Fcc_U();', 'Fcc_Z();')})
    check(475, 'erro-no-modulo', module, error=at(2, 'metodo inexistente em A: Fcc_Z', 'util.akdl'), rc=1, files={'util.akdl': 'CLASS A ::\n PUBLIC VOID Fcc_F() :: this.Fcc_Z(); ::EFcc\n::ECLASS\n'})
    check(475, 'null-no-modulo', module, 'A $VR_A=NEW A(); $VR_A.Fcc_F();', '', 'util.akdl:3: chamada de metodo em objeto NULL: Fcc_F', 2, files={'util.akdl': 'CLASS A :: PUBLIC A $VR_P;\n PUBLIC VOID Fcc_F() ::\n this.$VR_P.Fcc_F(); ::EFcc\n::ECLASS\n'})
    check(475, 'null-depois-de-voltar-do-modulo', module, 'No $VR_A=NEW No(2); $VR_A.Fcc_V(); $VR_A=NULL;\n$VR_A.Fcc_V();', '', 'case.akdl:5: chamada de metodo em objeto NULL: Fcc_V', 2, files={'util.akdl': util})


if __name__ == '__main__':
    folder = Path(sys.argv[1])
    folder.mkdir()

    def save(group, name, source, files=None, **_):
        if not files and len(source) < 2000:
            (folder/f'{group}-{name}.akdl').write_text(source)
    register(save)
