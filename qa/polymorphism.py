"""Virtual methods, abstract classes and dynamic dispatch (POO-06).
Expected values are derived from docs/archive/technical/POO-06.md, not from the compiler output.
  polymorphism.py FOLDER   writes the programs of one file, for the simulated failures"""
from pathlib import Path
import random
import sys


def hierarchy(seed):
    """A random program and its output, from a model that knows only the rules:
    each object runs the version of its own CLASS or of the nearest base."""
    r = random.Random(seed)
    classes, source, out, body = [], '', [], ''

    def line(c):
        while c is not None:
            yield c
            c = classes[c]['base']

    def nearest(c, name):
        return next((k for k in line(c) if name in classes[k]['own']), None)

    def run(c, name, value, x, trace):
        """Runs the version seen from c, for an object of the CLASS value."""
        k = nearest(c, name)
        kind, step = classes[k]['own'][name]
        trace.append(f'{name[-1]}{k};')
        if kind == 'super':
            return run(classes[k]['base'], name, value, x+step, trace)+1
        if kind == 'this':
            return run(value, 'Fcc_VA', value, x+step, trace)*2
        return x*step+k

    for c in range(r.randint(3, 7)):
        base = r.choice([None, *range(c)]) if c else None
        classes.append({'base': base, 'own': {}})
        members = ''
        inherited = {name for k in line(base) for name in classes[k]['own']} if base is not None else set()
        for name in ('Fcc_VA', 'Fcc_VB', 'Fcc_VC', 'Fcc_VD'):
            if r.random() < (.45 if base is not None else .6):
                kinds = ['value'] + ['super']*(name in inherited) + ['this']*(name != 'Fcc_VA' and ('Fcc_VA' in inherited or 'Fcc_VA' in classes[c]['own']))
                kind, step = r.choice(kinds), r.randint(1, 9)
                classes[c]['own'][name] = kind, step
                result = {'value': f'$VR_X*{step}+{c}', 'super': f'SUPER.{name}($VR_X+{step})+1', 'this': f'this.Fcc_VA($VR_X+{step})*2'}[kind]
                members += f' PUBLIC {"OVRD" if name in inherited else "VIRT"} Int {name}(Int $VR_X) :: Psh >> "{name[-1]}{c};"; ret {result}; ::EFcc\n'
        for i in range(r.choice([0, 1, 7, 8, 9])):
            members += f' PUBLIC Int $VR_K{c}N{i};\n'
        source += f'CLASS K{c}{"" if base is None else f" EXTENDS K{base}"} ::\n{members or f" PUBLIC Int $VR_K{c}N0;{chr(10)}"}::ECLASS\n'
    objects = []
    for i in range(r.randint(4, 8)):
        c = r.randrange(len(classes))
        seen = r.choice(list(line(c)))
        objects.append([seen, c])
        body += f'K{seen} $VR_O{i}=NEW K{c}();\n'
    for _ in range(25):
        i = r.randrange(len(objects))
        seen, c = objects[i]
        same = [k for k, (_, other) in enumerate(objects) if seen in line(objects[k][0])]
        if r.random() < .3:
            k = r.choice(same)
            body += f'$VR_O{i}=$VR_O{k};\n'
            objects[i][1] = objects[k][1]
            continue
        names = sorted({name for k in line(seen) for name in classes[k]['own']})
        if names:
            name, x, trace = r.choice(names), r.randint(0, 9), []
            result = run(c, name, c, x, trace)
            body += f'Psh >> $VR_O{i}.{name}({x}) >> " ";\n'
            out.append(''.join(trace)+f'{result} ')
    return source, body, ''.join(out)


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

    def cls(name, *members, before=''):
        return f'{before}CLASS {name} ::'+''.join(f'\n PUBLIC {m}' for m in members)+'\n::ECLASS\n'

    def m(kind, name, result, ty='Int', args=''):
        return f'{kind} {ty} Fcc_{name}({args}) :: {"" if ty == "VOID" else "ret "}{result}; ::EFcc'.strip()

    n = 'Int $VR_N;'
    lixo = 'VOID Fcc_LIXO() :: Int $VR_I; Str $VR_S; FOR $VR_I=0; $VR_I<600; $VR_I++ :: $VR_S="a"+"b"; ::EFOR ::EFcc\n'
    contrato = ('ABSTRACT CLASS Forma ::\n PUBLIC ABSTRACT Int Fcc_AREA();\n PUBLIC VIRT Str Fcc_NOME() :: ret "forma"; ::EFcc\n PUBLIC VOID Fcc_MOSTRAR() :: Psh >> this.Fcc_NOME() >> ": " >> this.Fcc_AREA() \\L; ::EFcc\n::ECLASS\n'
                'CLASS Retangulo EXTENDS Forma ::\n PUBLIC Int $VR_L;\n PUBLIC Int $VR_A;\n PUBLIC Retangulo(Int $VR_X, Int $VR_Y) :: this.$VR_L=$VR_X; this.$VR_A=$VR_Y; ::EFcc\n PUBLIC OVRD Int Fcc_AREA() :: ret this.$VR_L*this.$VR_A; ::EFcc\n::ECLASS\n'
                'FINAL CLASS Quadrado EXTENDS Retangulo ::\n PUBLIC Quadrado(Int $VR_X) :: SUPER($VR_X,$VR_X); ::EFcc\n PUBLIC OVRD Str Fcc_NOME() :: ret "quadrado, uma "+SUPER.Fcc_NOME(); ::EFcc\n::ECLASS\n')

    # Dispatch. D and E replace Fcc_F at different levels, and C does not.
    niveis = (cls('A', n, m('VIRT', 'F', '"a"', 'Str'), m('', 'POR_THIS', 'this.Fcc_F()', 'Str'), m('', 'FIXO', '"fixo"', 'Str'))+cls('B EXTENDS A', m('OVRD', 'F', '"b"', 'Str'), m('', 'DE_B', 'this.Fcc_F()+"!"', 'Str'))
              + cls('C EXTENDS B', 'Int $VR_M;')+cls('D EXTENDS C', m('OVRD', 'F', '"d"', 'Str'))+cls('E EXTENDS A', m('OVRD', 'F', '"e"', 'Str')))
    rows(495, niveis+cls('Caixa', 'A $VR_A;', 'Caixa $VR_C;'), 'Str Fcc_USA(A $VR_X) :: ret $VR_X.Fcc_F(); ::EFcc\nA Fcc_FAZ(Int $VR_I) :: IF $VR_I==0 :: ret NEW A(); ::EIF IF $VR_I==1 :: ret NEW C(); ::EIF IF $VR_I==2 :: ret NEW D(); ::EIF ret NEW E(); ::EFcc\nVOID Fcc_TROCA(REF A $VR_X) :: $VR_X=NEW E(); Psh >> $VR_X.Fcc_F(); ::EFcc\n', [
        *[(f'variavel-a-objeto-{o.lower()}', f'A $VR_X=NEW {o}(); Psh >> $VR_X.Fcc_F() >> $VR_X.Fcc_POR_THIS() >> $VR_X.Fcc_FIXO();', out*2+'fixo') for o, out in (('A', 'a'), ('B', 'b'), ('C', 'b'), ('D', 'd'), ('E', 'e'))],
        *[(f'variavel-{v.lower()}-objeto-{o.lower()}', f'{v} $VR_X=NEW {o}(); Psh >> $VR_X.Fcc_F() >> $VR_X.Fcc_DE_B();', out*2+'!') for v, o, out in (('B', 'B', 'b'), ('B', 'C', 'b'), ('B', 'D', 'd'), ('C', 'D', 'd'), ('D', 'D', 'd'))],
        ('troca-de-objeto', 'A $VR_X=NEW A(); Psh >> $VR_X.Fcc_F(); $VR_X=NEW D(); Psh >> $VR_X.Fcc_F(); $VR_X=NEW E(); Psh >> $VR_X.Fcc_F();', 'ade'),
        ('atributo', 'Caixa $VR_C=NEW Caixa(); $VR_C.$VR_C=NEW Caixa(); $VR_C.$VR_C.$VR_A=NEW D(); $VR_C.$VR_A=NEW B(); Psh >> $VR_C.$VR_C.$VR_A.Fcc_F() >> $VR_C.$VR_A.Fcc_F();', 'db'),
        ('parametro', 'Psh >> Fcc_USA(NEW A()) >> Fcc_USA(NEW C()) >> Fcc_USA(NEW D()) >> Fcc_USA(NEW E());', 'abde'), ('retorno', 'Int $VR_I; FOR $VR_I=0; $VR_I<4; $VR_I++ :: A $VR_X=Fcc_FAZ($VR_I); Psh >> $VR_X.Fcc_F(); ::EFOR', 'abde'),
        ('ref', 'A $VR_X=NEW A(); Fcc_TROCA(REF $VR_X); Psh >> $VR_X.Fcc_F();', 'ee'), ('instrucao', 'A $VR_X=NEW D(); $VR_X.Fcc_F(); Psh >> "ok";', 'ok'),
        ('condicao', 'A $VR_X=NEW D(); Int $VR_I; IF $VR_X.Fcc_F()=="d" :: Psh >> "sim"; ::EIF WHILE $VR_X.Fcc_F()!="e" :: $VR_X=NEW E(); $VR_I++; ::EWHILE Psh >> $VR_I;', 'sim1')])
    check(495, 'exemplo-do-contrato', contrato, 'Forma $VR_F=NEW Retangulo(3,2); $VR_F.Fcc_MOSTRAR(); $VR_F=NEW Quadrado(4); $VR_F.Fcc_MOSTRAR();', 'forma: 6\nquadrado, uma forma: 16\n')
    funda = cls('N0', m('VIRT', 'F', '0'))+''.join(cls(f'N{i} EXTENDS N{i-1}', *([m('OVRD', 'F', f'SUPER.Fcc_F()+{i}')] if i % 3 == 0 else [f'Int $VR_P{i};'])) for i in range(1, 40))
    check(495, 'quarenta-niveis', funda, 'N0 $VR_X=NEW N39(); N0 $VR_Y=NEW N38(); N5 $VR_Z=NEW N5(); Psh >> $VR_X.Fcc_F() >> " " >> $VR_Y.Fcc_F() >> " " >> $VR_Z.Fcc_F();', f'{sum(range(3, 40, 3))} {sum(range(3, 39, 3))} 3')

    # Every type, as parameter and result, through the base.
    tipos = 'ENUM Cor :: AZUL, VERDE ::EENUM\nSTRUCT Par :: Int $VR_X; Str $VR_Y; ::ESTRUCT\nLIVE STRUCT Item :: Int $VR_V; ::ESTRUCT\nCLASS Obj :: PUBLIC Int $VR_N; ::ECLASS\nFBACK Int Conta(Int $VR_X);\n'
    for ty, value, shown in [('Int', '5', '$VR_R'), ('Float', '2.5', '$VR_R'), ('Double', '2.5', '$VR_R'), ('Bool', 'TRUE', 'Int($VR_R)'), ('Byte', 'Byte(200)', '$VR_R'), ('Char', "'x'", '$VR_R'), ('Str', '"t"', '$VR_R'), ('Cor', 'VERDE', 'Str($VR_R)')]:
        out = {'Bool': '1', 'Char': 'x', 'Str': 't', 'Cor': 'VERDE', 'Byte': '200', 'Int': '5'}.get(ty, '2.5')
        check(496, 'tipo-'+ty.lower(), tipos+cls('A', f'VIRT {ty} Fcc_F({ty} $VR_X, Int $VR_Y) :: Psh >> "erro"; ret $VR_X; ::EFcc')+cls('B EXTENDS A', f'OVRD {ty} Fcc_F({ty} $VR_X, Int $VR_Y) :: Psh >> $VR_Y; ret $VR_X; ::EFcc'),
              f'A $VR_A=NEW B(); {ty} $VR_R=$VR_A.Fcc_F({value},7); Psh >> " " >> {shown};', '7 '+out)
    rows(496, tipos+cls('A', n, 'VIRT Par Fcc_PAR(Par $VR_X, Int $VR_Y) :: ret $VR_X; ::EFcc', 'VIRT Item Fcc_ITEM(Item $VR_X) :: ret NULL; ::EFcc', 'VIRT Obj Fcc_OBJ(Obj $VR_X) :: ret NULL; ::EFcc', 'VIRT VOID Fcc_REF(REF Int $VR_X, REF Par $VR_Y) :: ::EFcc',
                          'VIRT Int Fcc_ARR(Int $VR_X[], Double $VR_Y[][], Int $VR_Z) :: ret 0; ::EFcc', 'VIRT Int Fcc_FB(Conta $VR_F, Int $VR_X) :: ret 0; ::EFcc', 'VIRT Int Fcc_REC(Int $VR_X) :: ret 0; ::EFcc', 'VIRT A Fcc_EU() :: ret NULL; ::EFcc', 'VIRT Int Fcc_MUITOS(Int $VR_A, Int $VR_B, Int $VR_C, Int $VR_D, Int $VR_E, Int $VR_F, Int $VR_G, Int $VR_H) :: ret 0; ::EFcc')
         + cls('B EXTENDS A', 'OVRD Par Fcc_PAR(Par $VR_X, Int $VR_Y) :: Par $VR_R=$VR_X; $VR_R.$VR_X+=$VR_Y+this.$VR_N; $VR_R.$VR_Y=$VR_R.$VR_Y+"!"; ret $VR_R; ::EFcc', 'OVRD Item Fcc_ITEM(Item $VR_X) :: $VR_X.$VR_V++; ret $VR_X; ::EFcc', 'OVRD Obj Fcc_OBJ(Obj $VR_X) :: $VR_X.$VR_N+=2; ret $VR_X; ::EFcc',
               'OVRD VOID Fcc_REF(REF Int $VR_Q, REF Par $VR_W) :: $VR_Q=8; $VR_W.$VR_X=9; ::EFcc', 'OVRD Int Fcc_ARR(Int $VR_X[], Double $VR_Y[][], Int $VR_Z) :: $VR_X[0]=$VR_Z; ret $VR_X[1]+Int($VR_Y[1][0]); ::EFcc', 'OVRD Int Fcc_FB(Conta $VR_F, Int $VR_X) :: ret $VR_F($VR_X)+1; ::EFcc',
               'OVRD Int Fcc_REC(Int $VR_X) :: IF $VR_X<2 :: ret 1; ::EIF ret $VR_X*this.Fcc_REC($VR_X-1); ::EFcc', 'OVRD A Fcc_EU() :: ret this; ::EFcc', 'OVRD Int Fcc_MUITOS(Int $VR_A, Int $VR_B, Int $VR_C, Int $VR_D, Int $VR_E, Int $VR_F, Int $VR_G, Int $VR_H) :: ret $VR_A*10000000+$VR_B*1000000+$VR_C*100000+$VR_D*10000+$VR_E*1000+$VR_F*100+$VR_G*10+$VR_H; ::EFcc'),
         'Int Fcc_DOBRO(Int $VR_X) :: ret $VR_X*2; ::EFcc\n', [
        ('struct', 'A $VR_A=NEW B(); $VR_A.$VR_N=3; Par $VR_P; $VR_P.$VR_X=1; $VR_P.$VR_Y="p"; Par $VR_R=$VR_A.Fcc_PAR($VR_P,10); Psh >> $VR_R.$VR_X >> $VR_R.$VR_Y >> $VR_P.$VR_X >> $VR_P.$VR_Y;', '14p!1p'),
        ('struct-aninhada', 'A $VR_A=NEW B(); Par $VR_P; $VR_P.$VR_X=1; Par $VR_R=$VR_A.Fcc_PAR($VR_A.Fcc_PAR($VR_P,10),100); Psh >> $VR_R.$VR_X >> $VR_R.$VR_Y;', '111!!'),
        ('live-struct', 'A $VR_A=NEW B(); Item $VR_I; $VR_I.$VR_V=4; Item $VR_J=$VR_A.Fcc_ITEM($VR_I); Psh >> $VR_J.$VR_V >> $VR_I.$VR_V;', '55'), ('objeto', 'A $VR_A=NEW B(); Obj $VR_O=NEW Obj(); Obj $VR_P=$VR_A.Fcc_OBJ($VR_O); Psh >> $VR_P.$VR_N >> ($VR_P==$VR_O);', '21'),
        ('ref', 'A $VR_A=NEW B(); Int $VR_X; Par $VR_P; $VR_A.Fcc_REF(REF $VR_X,REF $VR_P); $VR_A.Fcc_REF(REF $VR_A.$VR_N,REF $VR_P); Psh >> $VR_X >> $VR_P.$VR_X >> $VR_A.$VR_N;', '898'),
        ('array', 'A $VR_A=NEW B(); Int $VR_X[2]={1,2}; Double $VR_Y[2][1]; $VR_Y[1][0]=30; Psh >> $VR_A.Fcc_ARR($VR_X,$VR_Y,7) >> $VR_X[0];', '327'), ('fback', 'A $VR_A=NEW B(); Psh >> $VR_A.Fcc_FB(Fcc_DOBRO,4);', '9'),
        ('recursao', 'A $VR_A=NEW B(); Psh >> $VR_A.Fcc_REC(10);', '3628800'), ('this-como-ancestral', 'A $VR_A=NEW B(); A $VR_B=$VR_A.Fcc_EU(); Psh >> ($VR_A==$VR_B);', '1'), ('oito-parametros', 'A $VR_A=NEW B(); Psh >> $VR_A.Fcc_MUITOS(1,2,3,4,5,6,7,8);', '12345678')])

    # Positions of the table.
    muitos = cls('A', *[m('VIRT', f'V{i}', f'{i}') for i in range(12)])
    muitos += cls('B EXTENDS A', *[m('OVRD', f'V{i}', f'{100+i}') for i in (11, 0, 5)], *[m('VIRT', f'W{i}', f'{200+i}') for i in range(5)])+cls('C EXTENDS A', *[m('VIRT', f'W{i}', f'{300+i}') for i in range(5)], m('OVRD', 'V7', '407'))+cls('D EXTENDS B', m('OVRD', 'W4', '504'), m('OVRD', 'V0', '500'), m('VIRT', 'Z', '600'))
    todos = lambda x, extra=(): ' >> " " >> '.join(f'$VR_X.Fcc_{v}()' for v in [f'V{i}' for i in range(12)]+list(extra))
    w = [f'W{i}' for i in range(5)]
    va = dict(enumerate(range(12)))
    vb = {**va, 0: 100, 5: 105, 11: 111}
    linha = lambda *parts: ' '.join(str(x) for part in parts for x in part)
    rows(497, muitos, '', [
        ('base', f'A $VR_X=NEW A(); Psh >> {todos("A")};', linha(va.values())), ('derivada-pela-base', f'A $VR_X=NEW B(); Psh >> {todos("A")};', linha(vb.values())), ('derivada', f'B $VR_X=NEW B(); Psh >> {todos("B", w)};', linha(vb.values(), range(200, 205))),
        ('irma', f'C $VR_X=NEW C(); Psh >> {todos("C", w)};', linha({**va, 7: 407}.values(), range(300, 305))), ('terceiro-nivel', f'D $VR_X=NEW D(); Psh >> {todos("D", w+["Z"])};', linha({**vb, 0: 500}.values(), [200, 201, 202, 203, 504, 600])),
        ('terceiro-nivel-pela-base', f'A $VR_X=NEW D(); Psh >> {todos("A")};', linha({**vb, 0: 500}.values())), ('terceiro-nivel-pelo-meio', f'B $VR_X=NEW D(); Psh >> {todos("B", w)};', linha({**vb, 0: 500}.values(), [200, 201, 202, 203, 504]))])
    check(497, 'so-na-derivada', cls('A', n, m('', 'G', '1'))+cls('B EXTENDS A', m('VIRT', 'F', '2'))+cls('C EXTENDS B', m('OVRD', 'F', '3')), 'A $VR_A=NEW C(); B $VR_B=NEW C(); $VR_B.$VR_N=5; Psh >> $VR_A.Fcc_G() >> $VR_B.Fcc_F() >> $VR_B.Fcc_G() >> $VR_B.$VR_N;', '1315')
    check(497, 'atributos-e-tabela', cls('A', *[f'Int $VR_A{i};' for i in range(9)], m('VIRT', 'S', 'this.$VR_A0+this.$VR_A8'))+cls('B EXTENDS A', *[f'Int $VR_B{i};' for i in range(8)], 'Str $VR_T;', m('OVRD', 'S', 'SUPER.Fcc_S()+this.$VR_B7')),
          'A $VR_A=NEW B(); B $VR_B=NEW B(); $VR_B.$VR_A0=1; $VR_B.$VR_A8=20; $VR_B.$VR_B7=300; $VR_B.$VR_T="t"; Psh >> $VR_A.Fcc_S() >> $VR_B.Fcc_S() >> $VR_B.$VR_T; $VR_A=$VR_B; Psh >> $VR_A.Fcc_S();', '0321t321')
    check(497, 'mesmo-nome-em-outra-classe', cls('A', m('VIRT', 'F', '1'))+cls('Z', m('VIRT', 'G', '2'), m('VIRT', 'F', '3'))+cls('B EXTENDS A', m('OVRD', 'F', '4')), 'A $VR_A=NEW B(); Z $VR_Z=NEW Z(); Psh >> $VR_A.Fcc_F() >> $VR_Z.Fcc_F() >> $VR_Z.Fcc_G() >> Fcc_F();', '4325', helper='Int Fcc_F() :: ret 5; ::EFcc\n')
    for seed in range(30):
        source, body, out = hierarchy(seed)
        check(497, f'hierarquia-{seed}', source, body, out)

    # SUPER.Fcc_NOME().
    cadeia = (cls('A', 'Str $VR_S;', 'VIRT Str Fcc_F(Str $VR_X) :: this.$VR_S=this.$VR_S+"a"; ret "A("+$VR_X+")"; ::EFcc', m('', 'COMUM', '"comum"', 'Str'), 'VIRT VOID Fcc_V() :: Psh >> "va"; ::EFcc')
              + cls('B EXTENDS A', 'OVRD Str Fcc_F(Str $VR_X) :: this.$VR_S=this.$VR_S+"b"; ret "B"+SUPER.Fcc_F($VR_X+"b"); ::EFcc', 'OVRD VOID Fcc_V() :: SUPER.Fcc_V(); Psh >> "vb"; ::EFcc', m('', 'OUTRO', 'SUPER.Fcc_COMUM()+SUPER.Fcc_F("o")', 'Str'))
              + cls('C EXTENDS B', 'Int $VR_K;')+cls('D EXTENDS C', 'D() :: SUPER(); SUPER.Fcc_V(); Psh >> SUPER.Fcc_F("n") >> ";"; ::EFcc', 'OVRD Str Fcc_F(Str $VR_X) :: this.$VR_S=this.$VR_S+"d"; ret "D"+SUPER.Fcc_F($VR_X+"d"); ::EFcc', 'OVRD VOID Fcc_V() :: Psh >> "vd"; SUPER.Fcc_V(); ::EFcc'))
    rows(498, cadeia, '', [
        ('cadeia-de-tres', 'A $VR_X=NEW D(); $VR_X.$VR_S=""; Psh >> $VR_X.Fcc_F("x") >> $VR_X.$VR_S;', 'vavbBA(nb);DBA(xdb)dba'), ('nivel-do-meio-sem-metodo', 'A $VR_X=NEW C(); Psh >> $VR_X.Fcc_F("x") >> $VR_X.$VR_S;', 'BA(xb)ba'),
        ('instrucao-void', 'A $VR_X=NEW D(); Psh >> "|"; $VR_X.Fcc_V();', 'vavbBA(nb);|vdvavb'), ('fora-da-substituicao', 'B $VR_X=NEW B(); Psh >> $VR_X.Fcc_OUTRO();', 'comumA(o)'), ('nao-muda-com-o-objeto', 'B $VR_X=NEW D(); Psh >> $VR_X.Fcc_OUTRO();', 'vavbBA(nb);comumA(o)')])
    rows(498, 'STRUCT Par :: Int $VR_X; Int $VR_Y; ::ESTRUCT\n'+cls('A', 'VIRT Par Fcc_P(Int $VR_X, REF Int $VR_Z) :: Par $VR_P; $VR_P.$VR_X=$VR_X; $VR_Z+=1; ret $VR_P; ::EFcc')+cls('B EXTENDS A', 'OVRD Par Fcc_P(Int $VR_X, REF Int $VR_Z) :: Par $VR_P=SUPER.Fcc_P($VR_X*2,REF $VR_Z); $VR_P.$VR_Y=$VR_Z; ret $VR_P; ::EFcc'), '', [
        ('struct-e-ref', 'A $VR_A=NEW B(); Int $VR_Z=5; Par $VR_P=$VR_A.Fcc_P(4,REF $VR_Z); Psh >> $VR_P.$VR_X >> $VR_P.$VR_Y >> $VR_Z;', '866')])
    check(498, 'condicao-e-laco', cls('A', 'Int $VR_I;', 'VIRT Int Fcc_F() :: this.$VR_I++; ret this.$VR_I; ::EFcc')+cls('B EXTENDS A', 'OVRD Int Fcc_F() :: IF SUPER.Fcc_F()==1 :: Psh >> "um"; ::EIF WHILE SUPER.Fcc_F()<5 :: Psh >> "."; ::EWHILE Int $VR_J; FOR $VR_J=SUPER.Fcc_F(); $VR_J<8; $VR_J+=SUPER.Fcc_F() :: Psh >> "f"; ::EFOR ret this.$VR_I; ::EFcc'),
          'A $VR_A=NEW B(); Psh >> $VR_A.Fcc_F();', 'um...f7')

    # Constructors: the version of the real object, with the defaults of its attributes.
    inicio = cls('A', 'A() :: Psh >> "A" >> this.Fcc_F() >> ";"; ::EFcc', m('VIRT', 'F', '"a"', 'Str'))+cls('B EXTENDS A', 'Str $VR_S;', 'B() :: SUPER(); this.$VR_S="pronto"; Psh >> "B" >> this.Fcc_F() >> ";"; ::EFcc', m('OVRD', 'F', '"b["+this.$VR_S+"]"', 'Str'))
    inicio += cls('C EXTENDS B', 'Int $VR_K;', 'C() :: this.$VR_K=3; Psh >> "C" >> this.Fcc_F() >> ";"; ::EFcc', m('OVRD', 'F', '"c"+Str(this.$VR_K)+SUPER.Fcc_F()', 'Str'))+cls('D EXTENDS A', 'Int $VR_Q;')
    rows(499, inicio, '', [('base', 'A $VR_X=NEW A();', 'Aa;'), ('derivada', 'A $VR_X=NEW B();', 'Ab[];Bb[pronto];'), ('tres-niveis', 'A $VR_X=NEW C();', 'Ac0b[];Bc0b[pronto];Cc3b[pronto];'), ('sem-construtor', 'A $VR_X=NEW D();', 'Aa;')])
    check(499, 'metodo-abstrato', cls('A', 'Int $VR_T;', 'A(Int $VR_X) :: this.$VR_T=this.Fcc_CALC($VR_X); ::EFcc', 'ABSTRACT Int Fcc_CALC(Int $VR_X);', before='ABSTRACT ')+cls('B EXTENDS A', 'Int $VR_D;', 'B() :: SUPER(5); this.$VR_D=100; ::EFcc', 'OVRD Int Fcc_CALC(Int $VR_X) :: ret $VR_X*3+this.$VR_D; ::EFcc'),
          'A $VR_A=NEW B(); Psh >> $VR_A.$VR_T >> " " >> $VR_A.Fcc_CALC(1);', '15 103')
    check(499, 'exemplo-do-contrato', 'CLASS Base ::\n PUBLIC Base() :: this.Fcc_INICIAR(); ::EFcc\n PUBLIC VIRT VOID Fcc_INICIAR() :: Psh >> "base" \\L; ::EFcc\n::ECLASS\nCLASS Filha EXTENDS Base ::\n PUBLIC Str $VR_S;\n PUBLIC Filha() :: SUPER(); this.$VR_S = "pronto"; ::EFcc\n PUBLIC OVRD VOID Fcc_INICIAR() :: Psh >> "filha[" >> this.$VR_S >> "]" \\L; ::EFcc\n::ECLASS\n', 'Filha $VR_F=NEW Filha(); $VR_F.Fcc_INICIAR();', 'filha[]\nfilha[pronto]\n')

    # ABSTRACT and FINAL, accepted.
    forma = cls('A', n, 'A(Int $VR_X) :: this.$VR_N=$VR_X; ::EFcc', 'ABSTRACT Int Fcc_F();', 'ABSTRACT VOID Fcc_G(REF Int $VR_X, Int $VR_Y[]);', m('', 'H', 'this.Fcc_F()+this.$VR_N'), before='ABSTRACT ')
    forma += cls('M EXTENDS A', 'M() :: SUPER(10); ::EFcc', m('OVRD', 'F', '1'), before='ABSTRACT ')+cls('C EXTENDS M', 'OVRD VOID Fcc_G(REF Int $VR_X, Int $VR_Y[]) :: $VR_X=$VR_Y[0]+SUPER.Fcc_F(); ::EFcc', before='FINAL ')+cls('D EXTENDS M', 'OVRD FINAL Int Fcc_F() :: ret 2; ::EFcc', 'OVRD VOID Fcc_G(REF Int $VR_X, Int $VR_Y[]) :: ::EFcc')+cls('E EXTENDS D', 'Int $VR_Z;')
    rows(500, forma+cls('Caixa', 'A $VR_A;'), 'Int Fcc_USA(A $VR_X) :: ret $VR_X.Fcc_H(); ::EFcc\nA Fcc_NOVO() :: ret NEW D(); ::EFcc\n', [
        ('por-classe-intermediaria', 'A $VR_A=NEW C(); Int $VR_X; Int $VR_Y[1]={40}; $VR_A.Fcc_G(REF $VR_X,$VR_Y); Psh >> $VR_A.Fcc_F() >> " " >> $VR_X >> " " >> $VR_A.Fcc_H();', '1 41 11'), ('metodo-final-herdado', 'A $VR_A=NEW E(); M $VR_M=NEW E(); Psh >> $VR_A.Fcc_F() >> $VR_M.Fcc_H();', '212'),
        ('tipo-abstrato', 'Caixa $VR_C=NEW Caixa(); $VR_C.$VR_A=Fcc_NOVO(); A $VR_N; Psh >> Fcc_USA($VR_C.$VR_A) >> ($VR_N==NULL);', '121'), ('variavel-da-classe-final', 'C $VR_C=NEW C(); Psh >> $VR_C.Fcc_F() >> $VR_C.Fcc_H();', '111')])
    check(500, 'abstrata-sem-metodo-abstrato', cls('A', n, before='ABSTRACT ')+cls('B EXTENDS A'), 'A $VR_A=NEW B(); $VR_A.$VR_N=4; Psh >> $VR_A.$VR_N;', '4')
    check(500, 'final-sem-base', cls('A', n, m('VIRT', 'F', '3'), before='FINAL '), 'A $VR_A=NEW A(); Psh >> $VR_A.Fcc_F();', '3')
    check(500, 'alias', 'DEFINITION Numero = Int;\n'+cls('A', 'ABSTRACT Numero Fcc_F(Int $VR_X);', before='ABSTRACT ')+'DEFINITION Base = A;\n'+cls('B EXTENDS Base', 'OVRD Int Fcc_F(Numero $VR_OUTRO) :: ret $VR_OUTRO+1; ::EFcc'), 'Base $VR_A=NEW B(); Psh >> $VR_A.Fcc_F(4);', '5')
    check(500, 'tipo-declarado-depois', cls('A', 'ABSTRACT Z Fcc_F(Z $VR_X);', before='ABSTRACT ')+cls('B EXTENDS A', 'OVRD Z Fcc_F(Z $VR_X) :: ret $VR_X; ::EFcc')+cls('Z', n), 'A $VR_A=NEW B(); Z $VR_Z=NEW Z(); $VR_Z.$VR_N=6; $VR_Z=$VR_A.Fcc_F($VR_Z); Psh >> $VR_Z.$VR_N;', '6')
    check(500, 'metodo-usado-antes-de-declarado', cls('A', m('', 'G', 'this.Fcc_F()'), 'ABSTRACT Int Fcc_F();', before='ABSTRACT ')+cls('B EXTENDS A', m('', 'K', 'this.Fcc_F()+SUPER.Fcc_G()'), m('OVRD', 'F', '7')), 'B $VR_B=NEW B(); Psh >> $VR_B.Fcc_K();', '14')

    # Order of evaluation and NULL.
    ordem = cls('A', 'VIRT Int Fcc_F(Int $VR_X) :: ret 100+$VR_X; ::EFcc')+cls('B EXTENDS A', 'OVRD Int Fcc_F(Int $VR_X) :: ret 200+$VR_X; ::EFcc')+cls('Caixa', 'A $VR_A;')
    ajuda = 'Int Fcc_TROCA(REF A $VR_X) :: $VR_X=NEW A(); ret 1; ::EFcc\nInt Fcc_SOLTA(REF A $VR_X) :: $VR_X=NULL; ret 2; ::EFcc\nInt Fcc_AVISA() :: Psh >> "arg"; ret 3; ::EFcc\n'
    rows(501, ordem, ajuda, [('troca-pelo-argumento', 'A $VR_A=NEW B(); Psh >> $VR_A.Fcc_F(Fcc_TROCA(REF $VR_A)) >> " " >> $VR_A.Fcc_F(0);', '201 100'), ('solta-pelo-argumento', 'A $VR_A=NEW B(); Psh >> $VR_A.Fcc_F(Fcc_SOLTA(REF $VR_A)) >> ($VR_A==NULL);', '2021'),
        ('chamada-dentro-de-chamada', 'A $VR_A=NEW A(); A $VR_B=NEW B(); Psh >> $VR_A.Fcc_F($VR_B.Fcc_F($VR_A.Fcc_F(1)));', '401')])
    for key, body, line in [('variavel', 'A $VR_A;\nPsh >> $VR_A.Fcc_F(Fcc_AVISA());', 13), ('atributo', 'Caixa $VR_C=NEW Caixa();\n\n$VR_C.$VR_A.Fcc_F(Fcc_AVISA());', 14)]:
        check(501, 'null-em-'+key, ordem, body, error=f'case.akdl:{line}: chamada de metodo em objeto NULL: Fcc_F', rc=2, helper=ajuda)

    # Collector.
    vivo = cls('No', 'Str $VR_S;', 'No $VR_P;', 'No(Str $VR_X) :: this.$VR_S=$VR_X+"n"; Fcc_LIXO(); this.Fcc_PREPARA(); ::EFcc', 'VIRT VOID Fcc_PREPARA() :: Fcc_LIXO(); ::EFcc', 'VIRT Str Fcc_S(Int $VR_X) :: Fcc_LIXO(); ret this.$VR_S; ::EFcc')
    vivo += cls('Rico EXTENDS No', *[f'Int $VR_K{i};' for i in range(8)], 'Str $VR_T;', 'No $VR_Q;', 'Rico(Str $VR_X) :: SUPER($VR_X); ::EFcc', 'OVRD VOID Fcc_PREPARA() :: this.$VR_T="t"+this.$VR_S; Fcc_LIXO(); this.$VR_Q=NEW No("q"); ::EFcc', 'OVRD Str Fcc_S(Int $VR_X) :: Str $VR_L="l"+Str($VR_X); Fcc_LIXO(); ret SUPER.Fcc_S(0)+this.$VR_T+this.$VR_Q.Fcc_S(0)+$VR_L; ::EFcc')
    rows(502, vivo, lixo+'No Fcc_FAZ() :: ret NEW Rico("f"); ::EFcc\nInt Fcc_SOLTA(REF No $VR_X) :: $VR_X=NULL; Fcc_LIXO(); ret 5; ::EFcc\n', [
        ('objeto-em-construcao', 'No $VR_N=NEW Rico("a"); Fcc_LIXO(); Psh >> $VR_N.Fcc_S(1);', 'antanqnl1'), ('so-na-chamada', 'No $VR_N=NEW Rico("a"); Psh >> $VR_N.Fcc_S(Fcc_SOLTA(REF $VR_N)) >> ($VR_N==NULL);', 'antanqnl51'),
        ('retorno', 'No $VR_N=Fcc_FAZ(); Fcc_LIXO(); Psh >> $VR_N.Fcc_S(2);', 'fntfnqnl2'), ('muitos', 'No $VR_N; Int $VR_I; FOR $VR_I=0; $VR_I<20; $VR_I++ :: No $VR_A=NEW Rico(Str($VR_I)); $VR_A.$VR_P=$VR_N; $VR_N=$VR_A; ::EFOR Psh >> $VR_N.Fcc_S(3) >> $VR_N.$VR_P.$VR_P.Fcc_S(4);', '19nt19nqnl317nt17nqnl4')])

    # Underflow marks in a numerical callback: the tracked version of the real object.
    libs = 'CALL_LIB AKMATH; CALL_LIB AKSOLVER; CALL_LIB AKFLUX;\nSTRUCT Duplo :: Double $VR_X; Double $VR_Y; ::ESTRUCT\n'
    lose = 'Fcc_DERIV("Fcc_IN",0,0.25)'
    marcas = libs+cls('A', 'Double $VR_V;', 'VIRT Double Fcc_G(Double $VR_X) :: ret 0; ::EFcc', 'VIRT Double Fcc_ARG(Double $VR_X, Double $VR_Y) :: ret $VR_X; ::EFcc', 'VIRT Duplo Fcc_PAR(Double $VR_X) :: Duplo $VR_D; ret $VR_D; ::EFcc', 'VIRT VOID Fcc_POE(REF Double $VR_X) :: ::EFcc', 'Double Fcc_THIS() :: ret this.Fcc_G(0); ::EFcc', 'VIRT VOID Fcc_GRAVA() :: ::EFcc')
    marcas += cls('B EXTENDS A', f'OVRD Double Fcc_G(Double $VR_X) :: ret {lose}; ::EFcc', 'OVRD Double Fcc_ARG(Double $VR_X, Double $VR_Y) :: ret $VR_Y; ::EFcc', 'OVRD Duplo Fcc_PAR(Double $VR_X) :: Duplo $VR_D; $VR_D.$VR_Y=$VR_X; ret $VR_D; ::EFcc', f'OVRD VOID Fcc_POE(REF Double $VR_X) :: $VR_X={lose}; ::EFcc', f'OVRD VOID Fcc_GRAVA() :: this.$VR_V={lose}; ::EFcc')
    marcas += cls('C EXTENDS B', 'OVRD Double Fcc_G(Double $VR_X) :: SUPER.Fcc_G(0); ret 0; ::EFcc')+cls('D EXTENDS C', 'OVRD Double Fcc_G(Double $VR_X) :: ret SUPER.Fcc_G(0)+$VR_X; ::EFcc')+cls('H EXTENDS B', 'Int $VR_K;')+cls('F EXTENDS B', 'OVRD Double Fcc_G(Double $VR_X) :: ret SUPER.Fcc_G(0); ::EFcc')
    marcas += cls('Outra', 'VIRT Double Fcc_G(Double $VR_X) :: ret 1; ::EFcc')  # not of the same line
    for key, body, bad in [
            *[(f'versao-de-{o.lower()}', f'A $VR_A=NEW {o}(); ret $VR_X+$VR_A.Fcc_G(0);', bad) for o, bad in (('A', False), ('B', True), ('C', False), ('D', False), ('H', True), ('F', True))],
            ('por-this-com-perda', 'A $VR_A=NEW B(); ret $VR_X+$VR_A.Fcc_THIS();', True), ('por-this-sem-perda', 'A $VR_A=NEW C(); ret $VR_X+$VR_A.Fcc_THIS();', False),
            ('argumento-usado', f'A $VR_A=NEW B(); ret $VR_X+$VR_A.Fcc_ARG(0,{lose});', True), ('argumento-ignorado', f'A $VR_A=NEW B(); ret $VR_X+$VR_A.Fcc_ARG({lose},0);', False), ('argumento-usado-na-base', f'A $VR_A=NEW A(); ret $VR_X+$VR_A.Fcc_ARG({lose},0);', True), ('argumento-ignorado-na-base', f'A $VR_A=NEW A(); ret $VR_X+$VR_A.Fcc_ARG(0,{lose});', False),
            ('struct-campo-com-perda', f'A $VR_A=NEW B(); Duplo $VR_D=$VR_A.Fcc_PAR({lose}); ret $VR_X+$VR_D.$VR_Y;', True), ('struct-outro-campo', f'A $VR_A=NEW B(); Duplo $VR_D=$VR_A.Fcc_PAR({lose}); ret $VR_X+$VR_D.$VR_X;', False),
            ('ref-com-perda', 'A $VR_A=NEW B(); Double $VR_R; $VR_A.Fcc_POE(REF $VR_R); ret $VR_X+$VR_R;', True), ('ref-sem-perda', 'A $VR_A=NEW A(); Double $VR_R; $VR_A.Fcc_POE(REF $VR_R); ret $VR_X+$VR_R;', False),
            ('atributo-com-perda', 'A $VR_A=NEW B(); $VR_A.Fcc_GRAVA(); ret $VR_X+$VR_A.$VR_V;', True), ('atributo-sem-perda', 'A $VR_A=NEW A(); $VR_A.Fcc_GRAVA(); ret $VR_X+$VR_A.$VR_V;', False)]:
        check(503, 'underflow-'+key, marcas, 'Psh >> Fcc_NEWTON("Fcc_F",0,1e-8,10);', '' if bad else '0', 'underflow' if bad else None, 2 if bad else 0,
              'Double Fcc_F(Double $VR_X) :: '+body+' ::EFcc\nDouble Fcc_IN(Double $VR_T) :: ret 1e300*Fcc_EXP($VR_T-800.0)+1e-120; ::EFcc\n')
    check(503, 'normal-e-rastreada', marcas, 'A $VR_A=NEW B(); Psh >> ($VR_A.Fcc_ARG(1,2)==2) >> Fcc_NEWTON("Fcc_F",0,1e-8,10) >> ($VR_A.Fcc_ARG(1,3)==3);', '101', helper='Double Fcc_F(Double $VR_X) :: A $VR_A=NEW B(); ret $VR_X+$VR_A.Fcc_ARG(1,0); ::EFcc\nDouble Fcc_IN(Double $VR_T) :: ret 1; ::EFcc\n')

    # IMPORT.
    base = cls('Base', 'ABSTRACT Int Fcc_F(Int $VR_X);', m('VIRT', 'G', '1'), m('', 'H', 'this.Fcc_F(1)*100+this.Fcc_G()'), before='ABSTRACT ')
    meio = 'IMPORT "base.akdl";\n'+cls('Meio EXTENDS Base', m('OVRD', 'F', '$VR_X+4', args='Int $VR_X'), 'OVRD FINAL Int Fcc_G() :: ret SUPER.Fcc_G()+6; ::EFcc')
    folha = cls('Folha EXTENDS Meio', m('OVRD', 'F', 'SUPER.Fcc_F($VR_X)*2', args='Int $VR_X'))
    check(504, 'tres-arquivos', 'IMPORT "meio.akdl";\n'+folha, 'Meio $VR_M=NEW Folha(); Psh >> $VR_M.Fcc_H() >> " "; $VR_M=NEW Meio(); Psh >> $VR_M.Fcc_H();', '1007 507', files={'base.akdl': base, 'meio.akdl': meio})
    check(504, 'chamada-no-modulo-da-base', 'IMPORT "base.akdl"; IMPORT "usa.akdl";\n'+cls('X EXTENDS Base', m('OVRD', 'F', '3', args='Int $VR_X')), 'Psh >> Fcc_USA(NEW X());', '301', files={'base.akdl': base, 'usa.akdl': 'IMPORT "base.akdl";\nInt Fcc_USA(Base $VR_B) :: ret $VR_B.Fcc_H(); ::EFcc\n'})
    check(504, 'por-import-lib', 'IMPORT_LIB "base.akdl";\n'+cls('X EXTENDS Base', m('OVRD', 'F', '4', args='Int $VR_X')), 'Base $VR_B=NEW X(); Psh >> $VR_B.Fcc_H();', '401', files={'base.akdl': 'LIB Formas ::\n'+base+'::ELIB\n'})
    for key, o, bad in (('com-perda', 'B', True), ('sem-perda', 'C', False)):
        check(504, 'underflow-'+key, 'IMPORT "forma.akdl";\n'+libs+cls('B EXTENDS A', f'OVRD Double Fcc_G(Double $VR_X) :: ret {lose}; ::EFcc')+cls('C EXTENDS B', 'OVRD Double Fcc_G(Double $VR_X) :: ret 0; ::EFcc'), 'Psh >> Fcc_NEWTON("Fcc_F",0,1e-8,10);', '' if bad else '0', 'underflow' if bad else None, 2 if bad else 0,
              f'Double Fcc_F(Double $VR_X) :: ret $VR_X+Fcc_USA(NEW {o}()); ::EFcc\nDouble Fcc_IN(Double $VR_T) :: ret 1e300*Fcc_EXP($VR_T-800.0)+1e-120; ::EFcc\n',
              {'forma.akdl': cls('A', 'ABSTRACT Double Fcc_G(Double $VR_X);', before='ABSTRACT ')+'Double Fcc_USA(A $VR_A) :: ret $VR_A.Fcc_G(0); ::EFcc\n'})
    check(504, 'falta-abstrato-de-outro-arquivo', 'IMPORT "base.akdl";\n'+cls('X EXTENDS Base', n), error=at(2, 'CLASS X precisa de OVRD para o metodo ABSTRACT de Base: Fcc_F'), rc=1, files={'base.akdl': base})
    check(504, 'final-de-outro-arquivo', 'IMPORT "meio.akdl";\n'+cls('X EXTENDS Meio', m('OVRD', 'G', '3')), error=at(3, 'metodo FINAL na classe Meio: Fcc_G'), rc=1, files={'base.akdl': base, 'meio.akdl': meio})
    check(504, 'new-de-abstrata-de-outro-arquivo', 'IMPORT "base.akdl";', 'Base $VR_B=NEW Base();', error=at(3, 'CLASS ABSTRACT nao aceita NEW: Base'), rc=1, files={'base.akdl': base})
    check(504, 'erro-no-modulo', 'IMPORT "meio.akdl";', error=at(3, 'assinatura de OVRD diferente da base Base: Fcc_F', 'meio.akdl'), rc=1, files={'base.akdl': base, 'meio.akdl': 'IMPORT "base.akdl";\nCLASS Meio EXTENDS Base ::\n PUBLIC OVRD Int Fcc_F() :: ret 1; ::EFcc\n::ECLASS\n'})

    # Refused, with the file and the line.
    a = 'CLASS A :: PUBLIC Int $VR_N; PUBLIC VIRT Int Fcc_V(Int $VR_X) :: ret 1; ::EFcc PUBLIC Int Fcc_C() :: ret 2; ::EFcc ::ECLASS\n'
    z = 'ABSTRACT CLASS A :: PUBLIC ABSTRACT Int Fcc_Z(Int $VR_X); PUBLIC VIRT Int Fcc_V(Int $VR_X) :: ret 1; ::EFcc ::ECLASS\n'
    b = 'CLASS B EXTENDS A ::\n PUBLIC '
    corpo = ' :: ret 1; ::EFcc\n::ECLASS'
    outra = 'assinatura de OVRD diferente da base A: Fcc_V'
    for key, header, error in [
        ('virt-sem-ovrd', a+b+'Int Fcc_V(Int $VR_X)'+corpo, at(3, 'metodo VIRT ja existe na base A: Fcc_V; use OVRD')), ('virt-outra-vez', a+b+'VIRT Int Fcc_V(Int $VR_X)'+corpo, at(3, 'metodo VIRT ja existe na base A: Fcc_V; use OVRD')), ('abstrato-sem-ovrd', z+b+'Int Fcc_Z(Int $VR_X)'+corpo, at(3, 'metodo ABSTRACT ja existe na base A: Fcc_Z; use OVRD')),
        ('ovrd-sem-ovrd-na-neta', a+b+'OVRD Int Fcc_V(Int $VR_X)'+corpo+'\nCLASS C EXTENDS B ::\n PUBLIC Int Fcc_V(Int $VR_X)'+corpo, at(6, 'metodo OVRD ja existe na base B: Fcc_V; use OVRD')), ('abstrato-sobre-virtual', a+'ABSTRACT '+b+'ABSTRACT Int Fcc_V(Int $VR_X);\n::ECLASS', at(3, 'metodo VIRT ja existe na base A: Fcc_V; use OVRD')),
        ('metodo-comum', a+b+'Int Fcc_C()'+corpo, at(3, 'metodo ja existe na base A: Fcc_C')), ('ovrd-de-metodo-comum', a+b+'OVRD Int Fcc_C()'+corpo, at(3, 'metodo ja existe na base A: Fcc_C')), ('ovrd-de-nome-errado', a+b+'OVRD Int Fcc_W(Int $VR_X)'+corpo, at(3, 'OVRD sem metodo VIRT ou ABSTRACT na base: Fcc_W')), ('ovrd-sem-base', '\nCLASS B ::\n PUBLIC OVRD Int Fcc_V()'+corpo, at(3, 'OVRD sem metodo VIRT ou ABSTRACT na base: Fcc_V')),
        *[('assinatura-'+key, a+b+'OVRD '+text, at(3, outra)) for key, text in (('falta-parametro', 'Int Fcc_V()'+corpo), ('parametro-a-mais', 'Int Fcc_V(Int $VR_X, Int $VR_Y)'+corpo), ('tipo', 'Int Fcc_V(Double $VR_X)'+corpo), ('ref', 'Int Fcc_V(REF Int $VR_X)'+corpo), ('array', 'Int Fcc_V(Int $VR_X[])'+corpo), ('retorno', 'Double Fcc_V(Int $VR_X)'+corpo), ('retorno-void', 'VOID Fcc_V(Int $VR_X) :: ::EFcc\n::ECLASS'))],
        ('assinatura-retorno-derivado', 'CLASS A ::\n PUBLIC VIRT A Fcc_V() :: ret this; ::EFcc\n::ECLASS\nCLASS B EXTENDS A ::\n PUBLIC OVRD B Fcc_V() :: ret this; ::EFcc\n::ECLASS', at(5, outra)), ('assinatura-diferente-da-neta', a+'CLASS B EXTENDS A :: ::ECLASS\nCLASS C EXTENDS B ::\n PUBLIC OVRD Int Fcc_V()'+corpo, at(4, outra)),
        ('metodo-final', a+b+'OVRD FINAL Int Fcc_V(Int $VR_X)'+corpo+'\nCLASS C EXTENDS B :: ::ECLASS\nCLASS D EXTENDS C ::\n PUBLIC OVRD Int Fcc_V(Int $VR_X)'+corpo, at(7, 'metodo FINAL na classe B: Fcc_V')), ('classe-final', 'FINAL '+a+b+'Int $VR_Z;\n::ECLASS', at(2, 'CLASS FINAL nao aceita EXTENDS: A')),
        ('falta-abstrato', z+b+'Int $VR_Z;\n::ECLASS', at(2, 'CLASS B precisa de OVRD para o metodo ABSTRACT de A: Fcc_Z')), ('falta-abstrato-na-neta', z+'ABSTRACT CLASS B EXTENDS A :: ::ECLASS\nCLASS C EXTENDS B ::\n PUBLIC OVRD Int Fcc_V(Int $VR_X)'+corpo, at(3, 'CLASS C precisa de OVRD para o metodo ABSTRACT de A: Fcc_Z')),
        ('abstrato-em-classe-comum', '\nCLASS B ::\n PUBLIC ABSTRACT Int Fcc_Z();\n::ECLASS', at(3, 'metodo ABSTRACT exige ABSTRACT CLASS: Fcc_Z')), ('abstrato-em-classe-final', '\nFINAL CLASS B ::\n PUBLIC ABSTRACT Int Fcc_Z();\n::ECLASS', at(3, 'metodo ABSTRACT exige ABSTRACT CLASS: Fcc_Z')),
        ('abstrato-com-corpo', '\nABSTRACT CLASS B ::\n PUBLIC ABSTRACT Int Fcc_Z() :: ret 1; ::EFcc\n::ECLASS', at(3, 'metodo ABSTRACT nao tem corpo: Fcc_Z')), ('abstrato-sem-ponto-e-virgula', '\nABSTRACT CLASS B ::\n PUBLIC ABSTRACT Int Fcc_Z()\n::ECLASS', at(3, "esperado ';'")),
        *[(f'{w.lower()}-em-atributo', f'\nCLASS B ::\n PUBLIC {w} Int $VR_X;\n::ECLASS', at(3, w+' apenas em metodo de CLASS')) for w in ('VIRT', 'OVRD', 'ABSTRACT', 'FINAL')], *[(f'{w.lower()}-em-construtor', f'\nCLASS B ::\n PUBLIC {w} B() :: ::EFcc\n::ECLASS', at(3, w+' apenas em metodo de CLASS')) for w in ('VIRT', 'OVRD', 'ABSTRACT', 'FINAL')],
        ('final-sem-ovrd', '\nCLASS B ::\n PUBLIC FINAL Int Fcc_X()'+corpo, at(3, 'FINAL em metodo exige OVRD: Fcc_X')), *[('combinacao-'+w.lower().replace(' ', '-'), f'\nABSTRACT CLASS B ::\n PUBLIC {w} Int Fcc_X()'+corpo, at(3, 'combinacao invalida de modificadores: '+w)) for w in ('VIRT OVRD', 'VIRT VIRT', 'FINAL OVRD', 'VIRT FINAL', 'ABSTRACT FINAL', 'ABSTRACT VIRT', 'OVRD FINAL FINAL')],
        ('abstrato-com-parametro-repetido', '\nABSTRACT CLASS B ::\n PUBLIC ABSTRACT Int Fcc_Z(Int $VR_X,\n Str $VR_X);\n::ECLASS', at(4, 'variavel duplicada: $VR_X')),
        *[('fora-de-ordem-'+w.split()[-1].lower()+f'-{i}', f'\nCLASS B ::\n PUBLIC {w} Fcc_X()'+corpo, at(3, 'combinacao invalida de modificadores: '+w)) for i, w in enumerate(('Int VIRT', 'OVRD Int FINAL', 'VOID OVRD'))], *[('fora-de-ordem-na-classe-'+w.lower(), f'\nCLASS {w} B :: PUBLIC Int $VR_N; ::ECLASS', at(2, 'combinacao invalida de modificadores: CLASS '+w)) for w in ('ABSTRACT', 'FINAL')],
        ('grafia-da-segunda-palavra', '\nABSTRACT Final CLASS B :: PUBLIC Int $VR_N; ::ECLASS', at(2, 'grafia invalida: Final; use FINAL')), ('super-sem-ponto', a+b+'Int Fcc_X() :: ret SUPER; ::EFcc\n::ECLASS', "linha 3: esperado '.'"),
        *[(f'{w.lower()}-antes-de-texto', f'\nCLASS B ::\n PUBLIC {w} "x";\n::ECLASS', at(3, w+' apenas em metodo de CLASS')) for w in ('VIRT', 'OVRD')], ('tipo-virt-antes-de-texto', 'DEFINITION VIRT = Int;\nCLASS B ::\n PUBLIC VIRT "x";\n::ECLASS', at(3, 'VIRT apenas em metodo de CLASS')),
        ('abstract-antes-de-texto', '\nABSTRACT "a"', at(2, 'ABSTRACT apenas em CLASS ou metodo de CLASS')), ('virt-depois-do-tipo-em-atributo', '\nCLASS B ::\n PUBLIC Int VIRT $VR_X;\n::ECLASS', at(3, 'identificador esperado: $VR_')),
        *[(f'abstrato-com-parenteses-abertos-{i}', f'\nABSTRACT CLASS B ::\n PUBLIC ABSTRACT Int Fcc_Z({text}', at(3, "esperado ')'")) for i, text in enumerate((';\n::ECLASS', ' :: ret 1; ::EFcc\n::ECLASS'))],
        ('fora-de-ordem-na-classe-derivada', a+'CLASS FINAL B EXTENDS A :: ::ECLASS', at(2, 'combinacao invalida de modificadores: CLASS FINAL')), *[(f'classe-final-e-{key}', f'\nCLASS FINAL {text}', at(2, "esperado '::'")) for key, text in (('texto', '"a" ::'), ('minuscula', 'ola ::'), ('ponto-e-virgula', 'B ;'))],
        *[(f'super-sem-base-{key}', f'\nCLASS B ::\n PUBLIC Int Fcc_X() :: ret {text}; ::EFcc\n::ECLASS', at(3, 'SUPER apenas em construtor de CLASS com EXTENDS')) for key, text in (('sozinho', 'SUPER'), ('com-parenteses', 'SUPER(1)'))], ('super-com-parenteses-em-metodo', a+b+'Int Fcc_X() :: ret SUPER(1); ::EFcc\n::ECLASS', at(3, 'SUPER apenas em construtor de CLASS com EXTENDS')),
        ('modificador-antes-de-public', '\nCLASS B ::\n VIRT PUBLIC Int Fcc_X()'+corpo, at(3, 'combinacao invalida de modificadores: VIRT PUBLIC')), ('sem-public', '\nCLASS B ::\n VIRT Int Fcc_X()'+corpo, at(3, 'metodo de CLASS exige PUBLIC, PRIVATE ou PROTECTED: Fcc_X')),
        *[('classe-'+w.lower().replace(' ', '-'), f'\n{w} CLASS B :: PUBLIC Int $VR_N; ::ECLASS', at(2, 'combinacao invalida de modificadores: '+w)) for w in ('ABSTRACT FINAL', 'FINAL ABSTRACT', 'FINAL FINAL')], *[('classe-'+w.lower(), f'\n{w} CLASS B :: PUBLIC Int $VR_N; ::ECLASS', at(2, w+' apenas em metodo de CLASS')) for w in ('VIRT', 'OVRD')],
        ('super-abstrato', z+b+'OVRD Int Fcc_Z(Int $VR_X) :: ret SUPER.Fcc_Z(1); ::EFcc\n::ECLASS', at(3, 'metodo ABSTRACT nao pode ser chamado com SUPER: Fcc_Z')), ('super-sem-base', '\nCLASS B ::\n PUBLIC Int Fcc_X() :: ret SUPER.Fcc_X(); ::EFcc\n::ECLASS', at(3, 'SUPER.Fcc_ apenas em CLASS com EXTENDS')),
        ('super-metodo-inexistente', a+b+'Int Fcc_X() :: ret SUPER.Fcc_X(); ::EFcc\n::ECLASS', at(3, 'metodo inexistente em A: Fcc_X')), ('super-atributo', a+b+'Int Fcc_X() :: ret SUPER.$VR_N; ::EFcc\n::ECLASS', at(3, 'SUPER nao da acesso a atributo; use this')), ('super-atributo-instrucao', a+b+'VOID Fcc_X() :: SUPER.$VR_N=1; ::EFcc\n::ECLASS', at(3, 'SUPER nao da acesso a atributo; use this')),
        ('super-void-em-expressao', 'CLASS A :: PUBLIC VIRT VOID Fcc_V() :: ::EFcc ::ECLASS\n'+b+'Int Fcc_X() :: ret SUPER.Fcc_V(); ::EFcc\n::ECLASS', 'linha 3: chamada VOID sem valor: use como instrucao'), ('super-tipo-de-argumento', a+b+'Int Fcc_X() :: ret SUPER.Fcc_V("a"); ::EFcc\n::ECLASS', 'tipos incompativeis: esperado Int, recebido Str'),
        *[(f'grafia-{w}', f'\nCLASS B ::\n PUBLIC {w} Int Fcc_X()'+corpo, at(3, f'grafia invalida: {w}; use {use}')) for w, use in (('VIRTUAL', 'VIRT'), ('Virtual', 'VIRT'), ('virt', 'VIRT'), ('OVERRIDE', 'OVRD'), ('Ovrd', 'OVRD'), ('Final', 'FINAL'), ('abstract', 'ABSTRACT'))], ('grafia-em-classe', '\nAbstract CLASS B :: PUBLIC Int $VR_N; ::ECLASS', at(2, 'grafia invalida: Abstract; use ABSTRACT')),
        ('grafia-de-class', '\nABSTRACT class B :: PUBLIC Int $VR_N; ::ECLASS', at(2, 'grafia invalida: class; use CLASS')), *[('sem-retorno-'+w.lower().replace(' ', '-'), f'\nCLASS B ::\n PUBLIC {w} Fcc_X()'+corpo, at(3, 'tipo esperado')) for w in ('VIRT', 'OVRD', 'OVRD FINAL')],
        ('classe-aberta', 'CLASS B ::\n PUBLIC Int $VR_X;\nABSTRACT CLASS C :: PUBLIC Int $VR_N; ::ECLASS', at(1, 'CLASS sem fechamento: B; esperado ::ECLASS')), ('classe-dentro', 'CLASS B ::\n PUBLIC Int $VR_X;\n FINAL CLASS C :: PUBLIC Int $VR_N; ::ECLASS\n::ECLASS', at(3, 'declaracao dentro de CLASS nao e aceita: CLASS')),
        ('classe-depois-de-funcao', 'VOID Fcc_X() :: ::EFcc\nABSTRACT CLASS B :: PUBLIC Int $VR_N; ::ECLASS', at(2, 'CLASS antes das funcoes')), ('virt-em-funcao', '\nVIRT Int Fcc_X() :: ret 1; ::EFcc', at(2, 'VIRT apenas em metodo de CLASS')), ('final-em-funcao', '\nFINAL Int Fcc_X() :: ret 1; ::EFcc', at(2, 'FINAL apenas em CLASS ou metodo de CLASS'))]:
        check(505, key, header, error=error, rc=1)
    check(505, 'new-de-abstrata', z, 'A $VR_A=NEW A();', error=at(4, 'CLASS ABSTRACT nao aceita NEW: A'), rc=1)
    check(505, 'super-em-funcao', a, 'SUPER.Fcc_V(1);', error=at(4, 'SUPER.Fcc_ apenas em CLASS com EXTENDS'), rc=1)
    check(505, 'super-em-funcao-em-expressao', a, 'Psh >> SUPER.Fcc_V(1);', error=at(4, 'SUPER.Fcc_ apenas em CLASS com EXTENDS'), rc=1)

    case('CLASS505', 'abstrato-sem-fim', source='ABSTRACT CLASS B ::\n PUBLIC ABSTRACT Int Fcc_Z(', compile_error=True, rc=1, err=at(2, "esperado ')'"))

    # The words are not reserved.
    for word in ('VIRT', 'OVRD', 'ABSTRACT', 'FINAL', 'VIRTUAL', 'OVERRIDE'):
        check(506, 'tipo-'+word, f'DEFINITION {word} = Int;\nCLASS A :: PUBLIC {word} $VR_X; PUBLIC {word} Fcc_F({word} $VR_Y) :: ret $VR_Y+1; ::EFcc ::ECLASS', f'A $VR_A=NEW A(); $VR_A.$VR_X=4; {word} $VR_Z=$VR_A.Fcc_F($VR_A.$VR_X); Psh >> $VR_Z;', '5')
        check(506, 'classe-'+word, cls(word, n, f'{word}() :: this.$VR_N=3; ::EFcc', f'VIRT {word} Fcc_EU() :: ret this; ::EFcc')+cls('B EXTENDS '+word, f'{word} $VR_P;', f'OVRD {word} Fcc_EU() :: ret this.$VR_P; ::EFcc'), f'B $VR_B=NEW B(); $VR_B.$VR_P=NEW {word}(); {word} $VR_A=$VR_B; $VR_A.$VR_N=8; $VR_A=$VR_A.Fcc_EU(); Psh >> $VR_A.$VR_N;', '3')
        check(506, 'enum-'+word, f'ENUM Tom :: {word}, OUTRO ::EENUM\n'+cls('A', 'Tom $VR_T;', m('VIRT', 'F', word, 'Tom')), 'A $VR_A=NEW A(); $VR_A.$VR_T=OUTRO; Psh >> Str($VR_A.$VR_T) >> Str($VR_A.Fcc_F());', 'OUTRO'+word)
    check(506, 'classe-e-base-com-nomes-novos', cls('EXTENDS', n)+cls('FINAL EXTENDS EXTENDS')+cls('B EXTENDS FINAL', before='FINAL '), 'EXTENDS $VR_A=NEW B(); $VR_A.$VR_N=2; Psh >> $VR_A.$VR_N;', '2')
    check(506, 'modificador-e-tipo-iguais', 'DEFINITION VIRT = Int;\nDEFINITION FINAL = Str;\n'+cls('A', 'VIRT VIRT Fcc_F() :: ret 1; ::EFcc', 'VIRT FINAL Fcc_G() :: ret "g"; ::EFcc')+cls('B EXTENDS A', 'OVRD VIRT Fcc_F() :: ret 2; ::EFcc', 'OVRD FINAL FINAL Fcc_G() :: ret "h"; ::EFcc'), 'A $VR_A=NEW B(); Psh >> $VR_A.Fcc_F() >> $VR_A.Fcc_G();', '2h')


if __name__ == '__main__':
    folder = Path(sys.argv[1])
    folder.mkdir()

    def save(group, name, source, files=None, **_):
        if not files and len(source) < 2000:
            (folder/f'{group}-{name}.akdl').write_text(source)
    register(save)
