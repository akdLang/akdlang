"""Arithmetic in the generated code and its rare paths, which follow the last
instruction of each function. Expected values come from the rules of Int and of
IEEE 754, not from the output."""
import math
import struct

MAX = 2**63-1
MIN = f'(-{MAX}-1)'


def register(case):
    def main(body, header='', functions=''):
        return f'{header}{functions}Int Fcc_MAIN() ::\n{body}\nret 0;\n::EFcc\n'

    def check(group, name, source, expected='', error=None, **more):
        case(f'GEN{group}', name, source=source, expected=expected, rc=2 if error else 0, err=error, **more)

    # The body starts on line 2. Variables, so that nothing is a literal.
    over, zero = ': overflow Int', ': divisao Int por zero'
    for name, op, x, y, error in [
        ('soma', '+', MAX, 1, over), ('soma-negativa', '+', MIN, '(-1)', over), ('subtracao', '-', MIN, 1, over), ('subtracao-do-minimo', '-', 0, MIN, over),
        ('produto', '*', 3037000500, 3037000500, over), ('produto-do-minimo', '*', MIN, '(-1)', over), ('divisao', '/', MIN, '(-1)', over), ('resto', '%', MIN, '(-1)', over),
        ('divisao-por-zero', '/', 5, 0, zero), ('resto-por-zero', '%', 5, 0, zero)]:
        check(528, 'erro-'+name, main(f'Int $VR_X={x};\nInt $VR_Y={y};\nPsh >> "a";\nInt $VR_Z=1+\n($VR_X{op}$VR_Y);\nPsh >> "b";'), 'a', f'/case.akdl:5{error}')
    for op, name in [('+', 'soma'), ('-', 'subtracao'), ('*', 'produto'), ('/', 'divisao'), ('%', 'resto')]:
        def value(x, y):
            q = abs(x)//abs(y)*(1 if x*y >= 0 else -1) if y else 0
            return {'+': x+y, '-': x-y, '*': x*y, '/': q, '%': x-q*y}[op]
        pairs = [(x, y) for x in (0, 1, -1, 7, -7, 2**31, 2**62, MAX, -MAX, MAX-1) for y in (0, 1, -1, 2, -2, 3, 2**32, MAX, -MAX)
                 if (y or op in '+-*') and abs(value(x, y)) <= MAX]
        check(528, 'limites-'+name, main('Int $VR_X; Int $VR_Y;\n'+'\n'.join(f'$VR_X={x}; $VR_Y={y}; Psh >> $VR_X{op}$VR_Y >> " ";' for x, y in pairs)), ''.join(f'{value(x, y)} ' for x, y in pairs))
    check(528, 'minimo-exato', main(f'Int $VR_X=-{MAX}; Int $VR_Y=-4611686018427387904; $VR_X--; Psh >> ($VR_X=={MIN}) >> ($VR_Y*2==$VR_X) >> ($VR_X/1==$VR_X) >> $VR_X%2;'), '1110')
    check(528, 'continua-depois-do-caminho-raro', main('Int $VR_S=0;\nFOR Int $VR_I=1; $VR_I<=1000; $VR_I++ :: $VR_S=$VR_S*(-1)+$VR_I/(-1)-$VR_I%(-1); ::EFOR\nPsh >> $VR_S;'), '-500')
    check(528, 'cada-instrucao-sua-linha', main('Int $VR_V[3]; Int $VR_X=0;\nFOR Int $VR_I=0; $VR_I<3; $VR_I++ ::\n$VR_V[$VR_I]=10/(2-$VR_I)\n+1/(5-$VR_I);\n$VR_X=$VR_X+1/(9-$VR_I);\nPsh >> $VR_V[$VR_I];\n::EFOR'), '510', '/case.akdl:4'+zero)
    for name, index in [('igual-ao-tamanho', '3'), ('negativo', '(-1)'), ('minimo', MIN), ('maximo', str(MAX))]:
        check(528, 'indice-'+name, main(f'Int $VR_V[3]={{4,5,6}}; Int $VR_I={index};\nPsh >> $VR_V[0] >> $VR_V[2];\nPsh >> $VR_V[$VR_I];'), '46', '/case.akdl:4: indice de array fora dos limites')
        check(528, 'gravacao-indice-'+name, main(f'Int $VR_V[3]={{4,5,6}}; Int $VR_I={index};\nPsh >> $VR_V[1];\n$VR_V[$VR_I]=1;'), '5', '/case.akdl:4: indice de array fora dos limites')
    # The rare path of a function of another file has the name of that file.
    util = {'util.akdl': b'Int Fcc_SOMA(Int $VR_A, Int $VR_B) ::\n\n ret $VR_A+$VR_B;\n::EFcc\nStr Fcc_TEXTO(Int $VR_N) ::\n Str $VR_T="";\n FOR Int $VR_I=0; $VR_I<$VR_N; $VR_I++ :: $VR_T=$VR_T+"x"; ::EFOR\n ret $VR_T;\n::EFcc\n'}
    imported = 'IMPORT "util.akdl";\n'
    check(528, 'arquivo-importado', main(f'Psh >> Fcc_SOMA(2,3);\nPsh >> Fcc_SOMA({MAX},1);', imported), '5', '/util.akdl:3'+over, files=util)
    check(528, 'arquivo-principal-depois-do-importado', main(f'Int $VR_X=Fcc_SOMA({MAX},0);\nPsh >> $VR_X+1;', imported), '', '/case.akdl:4'+over, files=util)
    # The collector runs between two statements, with live operands on the stack.
    check(528, 'coletor-no-arquivo-importado', main('Str $VR_A=Fcc_TEXTO(3)+Fcc_TEXTO(2);\nStr $VR_B=Fcc_TEXTO(3000);\nPsh >> $VR_A >> ($VR_B==Fcc_TEXTO(3000));', imported), 'xxxxx1', files=util)
    check(528, 'coletor-em-chamadas-aninhadas', main('Psh >> Fcc_R("a",400)==Fcc_R("a",400);', functions='Str Fcc_R(Str $VR_T, Int $VR_N) ::\n IF $VR_N==0 :: ret ""; ::EIF\n Str $VR_U=$VR_T+"b";\n ret $VR_U+Fcc_R($VR_T,$VR_N-1);\n::EFcc\n'), '1')
    # Thousands of texts, so that the collector runs without the stress mode. Only
    # the attribute refers to the first one.
    check(528, 'coletor-preserva-atributo-static', main('CAIXA.Fcc_GUARDA(12);\nFOR Int $VR_I=0; $VR_I<20000; $VR_I++ :: Str $VR_T="a"+"b"; ::EFOR\nPsh >> CAIXA.Fcc_LE();', functions='CLASS CAIXA ::\n PRIVATE STATIC Str $VR_S = "";\n PUBLIC STATIC Void Fcc_GUARDA(Int $VR_N) :: CAIXA.$VR_S="x"; FOR Int $VR_I=1; $VR_I<$VR_N; $VR_I++ :: CAIXA.$VR_S=CAIXA.$VR_S+"y"; ::EFOR ::EFcc\n PUBLIC STATIC Str Fcc_LE() :: ret CAIXA.$VR_S; ::EFcc\n::ECLASS\n'), 'xyyyyyyyyyyy')
    check(528, 'funcao-em-uma-linha', main(f'Psh >> Fcc_MAIS({MAX}-1);\nPsh >> Fcc_MAIS({MAX});', functions='Int Fcc_MAIS(Int $VR_A) :: ret $VR_A+1; ::EFcc\n'), str(MAX), '/case.akdl:1'+over)

    # Double and Float. The variants with underflow marks calculate in the runtime,
    # and both must give the same value.
    inf, nan = math.inf, math.nan
    single = lambda x: struct.unpack('f', struct.pack('f', x))[0]
    start = 'Double $VR_INF=1e308*10.0; Double $VR_NAN=$VR_INF-$VR_INF;\n'
    values = [('$VR_NAN', nan), ('$VR_INF', inf), ('(-$VR_INF)', -inf), ('0.0', 0.0), ('(-0.0)', -0.0), ('1.5', 1.5), ('2', 2)]
    for name, op, f in [('igual', '==', lambda x, y: x == y), ('diferente', '!=', lambda x, y: x != y), ('menor', '<', lambda x, y: x < y),
                        ('menor-igual', '<=', lambda x, y: x <= y), ('maior', '>', lambda x, y: x > y), ('maior-igual', '>=', lambda x, y: x >= y)]:
        pairs = [(x, y) for x in values for y in values]
        body = start+'\n'.join(f'$VR_T=$VR_T*2+({x}{op}{y}); IF $VR_T>1000000 :: Psh >> $VR_T >> " "; $VR_T=1; ::EIF' for (x, _), (y, _) in pairs)
        expected, bits = '', 1
        for (_, x), (_, y) in pairs:
            bits = bits*2+f(x, y)
            if bits > 1000000:
                expected += f'{bits} '
                bits = 1
        check(529, 'comparacao-'+name, main('Int $VR_T=1;\n'+body+'\nPsh >> $VR_T;'), expected+str(bits))
        # Zero of X-3 at the end of the interval: one call for each end, no iteration.
        check(529, 'comparacao-'+name+'-em-callback', main('Psh >> Fcc_BISECTION("Fcc_F",0.0,3.0,1e-9,9);', 'CALL_LIB AKSOLVER;\n', f'Double Fcc_F(Double $VR_X) ::\nInt $VR_T=1;\n{body}\nPsh >> $VR_T >> ";";\nret $VR_X-3.0;\n::EFcc\n'), (expected+str(bits)+';')*2+'3')
    show = lambda pairs, before='': main(start+before+'\n'.join(f'ASSERT ({x})==({y!r}), "{i}";' for i, (x, y) in enumerate(pairs))+'\nPsh >> "ok";')
    check(529, 'operacoes-double', show([('$VR_X+$VR_Y', .1+.2), ('$VR_X-$VR_Y', .1-.2), ('$VR_X*$VR_Y', .1*.2), ('$VR_X/$VR_Y', .1/.2), ('$VR_X-$VR_Y-$VR_X', .1-.2-.1), ('$VR_X/$VR_Y/$VR_X', .1/.2/.1), ('$VR_X+$VR_Y*$VR_X-$VR_Y/$VR_X', .1+.2*.1-.2/.1)], 'Double $VR_X=0.1; Double $VR_Y=0.2;\n'), 'ok')
    check(529, 'int-com-double', show([('$VR_I+$VR_X', 7.1), ('$VR_X-$VR_I', .1-7), ('$VR_I-$VR_X', 7-.1), ('$VR_I/$VR_X', 7/.1), ('$VR_X/$VR_I', .1/7), ('$VR_G*1.0', 9007199254740992.0), (f'{MAX}*1.0', 2.0**63), ('($VR_I/2)*1.0', 3.0)], 'Int $VR_I=7; Int $VR_G=9007199254740993; Double $VR_X=0.1;\n'), 'ok')
    a, b = single(.1), single(.7)
    check(529, 'arredonda-float', show([('$VR_F+$VR_G', single(a+b)), ('$VR_F-$VR_G', single(a-b)), ('$VR_F*$VR_G', single(a*b)), ('$VR_F/$VR_G', single(a/b)), ('$VR_F+$VR_I', single(a+16777216)), ('$VR_K+$VR_F-$VR_F', single(single(16777216+a)-a)), ('$VR_F*1.0', a), ('$VR_F+0.7', a+.7)], 'Float $VR_F=0.1; Float $VR_G=0.7; Int $VR_I=16777217; Int $VR_K=16777217;\n'), 'ok')
    check(529, 'nao-finitos', main(start+'Psh >> Fcc_ISNAN($VR_NAN+1.0) >> Fcc_ISNAN($VR_INF*0.0) >> Fcc_ISNAN(0.0/0.0) >> ($VR_INF+1==$VR_INF) >> (1.0/$VR_INF==0.0) >> (1/(-0.0)==-$VR_INF) >> (1e308+1e308==$VR_INF) >> (1e-300/1e20>0.0);', 'CALL_LIB MATH;\n'), '11111111')
    check(529, 'float-acima-do-limite', main('Float $VR_F=3e38; Double $VR_D=$VR_F; $VR_F=$VR_F*10; Psh >> ($VR_F>1e300) >> ($VR_D*10<1e40);'), '11')
    # The solver marks underflow, and the program outside it does not.
    body = 'Double $VR_A=$VR_X*0.1; Float $VR_B=$VR_A/3; Int $VR_I=7; ret ($VR_A+$VR_B-$VR_I/2)*1.5;'
    check(529, 'mesmo-valor-com-e-sem-marcas', main('Double $VR_R=Fcc_BISECTION("Fcc_F",0.0,100.0,1e-12,200);\nPsh >> (Fcc_ABS(Fcc_F($VR_R))<1e-6) >> (Fcc_ABS($VR_R-22.5)<1e-4);', 'CALL_LIB AKMATH;\nCALL_LIB AKSOLVER;\n', f'Double Fcc_F(Double $VR_X) :: {body} ::EFcc\n'), '11')
    check(529, 'underflow-continua-marcado', main('Psh >> Fcc_BISECTION("Fcc_F",0.0,3.0,1e-9,50);', 'CALL_LIB AKSOLVER;\n', 'Double Fcc_F(Double $VR_X) :: Double $VR_A=1e-200; ret $VR_X-1.0+$VR_A*$VR_A; ::EFcc\n'), '', 'underflow')
    check(529, 'erro-int-em-callback', main('Psh >> Fcc_BISECTION("Fcc_F",0.0,3.0,1e-9,50);', 'CALL_LIB AKSOLVER;\n', f'Double Fcc_F(Double $VR_X) ::\nInt $VR_I={MAX};\n$VR_I++;\nret $VR_X;\n::EFcc\n'), '', '/case.akdl:4'+over)
