"""Sprint 02: explicit conversions Tipo(valor). Expected values come from the
approved contract and from Python integers, float() and struct, not from akdlangc."""
import struct


def single(x):
    return struct.unpack('f', struct.pack('f', x))[0]


def register(case):
    def check(group, name, body, expected='', error=None, rc=0, header='', helper=''):
        source = header + 'Int Fcc_MAIN() ::\n' + body + '\nret 0;\n::EFcc\n' + helper
        case(f'CONV{group}', name, source=source, expected=None if rc == 1 else expected,
             compile_error=rc == 1, rc=rc, err=error)

    big = 2**63-1
    show = 'Psh >> %s;'
    # Int: truncation, promotion and strict decimal text.
    for key, e, value in [
        ('double', 'Int(2.9)', 2), ('double-negativo', 'Int(-2.9)', -2), ('double-zero-negativo', 'Int(-0.5)', 0),
        ('double-limite', 'Int(-9223372036854775808.0)', -2**63), ('double-maior-representavel', 'Int(9223372036854774784.0)', 2**63-1024),
        ('float', 'Int(Float(16777217))', int(single(16777217))), ('bool', 'Int(TRUE)', 1), ('byte', 'Int(Byte(255))', 255), ('char', "Int('é')", ord('é')),
        *[(f'str-{i}', f'Int("{text}")', int(text)) for i, text in enumerate(['12', '-7', '+5', '007', '-0', str(big), str(-2**63)])]]:
        check(337, key, show % e, str(value))
    # Float and Double.
    for key, e, value in [
        ('int', '3', 3.0), ('float', 'Float(0.1)', single(0.1)), ('double', '0.1', 0.1), ('bool', 'TRUE', 1.0), ('byte', 'Byte(9)', 9.0),
        ('int-arredonda', '9007199254740993', float(2**53+1)),
        *[(f'str-{i}', f'"{text}"', float(text)) for i, text in enumerate(['2.5', '-.5', '4.', '+1e3', '1.5E-2', '10', '0.1', '1e-37'])]]:
        check(338, 'double-'+key, show % f'Double({e})', '%.17g' % value)
        check(338, 'float-'+key, show % f'Float({e})', '%.9g' % single(value))
    # Direct binary32 rounding of text, just above the tie between 1 and 1+2^-23.
    check(338, 'float-str-arredondamento-unico', 'Psh >> (Float("1.00000005960464477540")==1.00000011920928955078125);', '1')
    check(338, 'divisao-real', 'Psh >> Double(1)/2;', '0.5')
    # Bool: only zero is false.
    for key, e, value in [('zero', '0', 0), ('int', '-3', 1), ('byte-zero', 'Byte(0)', 0), ('byte', 'Byte(2)', 1), ('double-zero', '0.0', 0),
                          ('double-zero-negativo', '-0.0', 0), ('double', '0.5', 1), ('float', 'Float(-1)', 1), ('subnormal', '2.2250738585072014e-308/4', 1),
                          ('nan', '0.0/0.0', 1), ('infinito', '1.0/0.0', 1)]:
        check(339, key, f'Bool $VR_B=Bool({e}); Psh >> $VR_B;', str(value))
    # Str: the text of Psh.
    for key, e, text in [
        ('int', '-42', '-42'), ('int-min', '-9223372036854775807-1', str(-2**63)), ('int-max', str(big), str(big)), ('double', '0.1', '%.17g' % 0.1),
        ('double-extremo', '-1.7976931348623157e308', '%.17g' % -1.7976931348623157e308), ('float', 'Float(0.1)', '%.9g' % single(0.1)),
        ('infinito', '1.0/0.0', 'inf'), ('true', 'TRUE', '1'), ('false', 'FALSE', '0'), ('byte', 'Byte(200)', '200'), ('char', "'é'", 'é')]:
        check(340, key, f'Str $VR_S="["+Str({e})+"]"; Psh >> $VR_S;', f'[{text}]')
    check(340, 'mesmo-texto-de-psh', 'Double $VR_D=2.0/3; Psh >> $VR_D >> "|" >> Str($VR_D);', '|'.join(['%.17g' % (2/3)]*2))
    # ENUM: ordinal and declared name.
    cor = 'ENUM Cor ::\n    VERMELHO, VERDE, AZUL\n::EENUM\nENUM Dia :: TER, SEG ::EENUM\nDEFINITION Tom = Cor;\n'
    for key, body, out in [
        ('int', 'Psh >> Int(VERMELHO) >> Int(VERDE) >> Int(AZUL) >> Int(TER) >> Int(SEG);', '01201'),
        ('str', 'Psh >> Str(VERMELHO) >> "," >> Str(VERDE) >> "," >> Str(AZUL) >> "," >> Str(TER) >> "," >> Str(SEG);', 'VERMELHO,VERDE,AZUL,TER,SEG'),
        ('variavel', 'Cor $VR_C; Psh >> Str($VR_C) >> Int($VR_C); $VR_C=AZUL; Psh >> Str($VR_C) >> Int($VR_C);', 'VERMELHO0AZUL2'),
        ('const-alias', 'CONST Tom $VR_K=VERDE; Psh >> Str($VR_K)+"!" >> Int($VR_K)+1;', 'VERDE!2'),
        ('compara-texto', 'Psh >> (Str(AZUL)=="AZUL") >> (Str(AZUL)=="VERDE");', '10')]:
        check(341, key, body, out, header=cor)
    check(341, 'muitos-valores', 'Psh >> Str(V299) >> Int(V299) >> Str(V10);', 'V299299V10', header='ENUM G :: '+', '.join(f'V{i}' for i in range(300))+' ::EENUM\n')
    # Round trips, single evaluation, garbage collection and callbacks.
    for i, x in enumerate([0.1, -1/3, 1.7976931348623157e308, 2.2250738585072014e-308, 123456789.125]):
        check(342, f'ida-e-volta-double-{i}', f'Double $VR_D={x!r}; Psh >> (Double(Str($VR_D))==$VR_D);', '1')
    for key, body, out in [
        ('ida-e-volta-float', 'Float $VR_F=0.1; Psh >> (Float(Str($VR_F))==$VR_F);', '1'),
        ('ida-e-volta-int', 'Int $VR_I=-9223372036854775807-1; Psh >> (Int(Str($VR_I))==$VR_I);', '1'),
        ('avalia-uma-vez', 'Psh >> Int(Fcc_G()) >> Str(Fcc_G()) >> Bool(Fcc_G());', 'g2g2.5g1'),
        ('aninhada', 'Psh >> Byte(Int("65")) >> Char(Int(65.9)) >> Str(Bool(Double("0.0")));', '65A0'),
        ('gc', 'Str $VR_S; Int $VR_N; Int $VR_I; FOR $VR_I=0; $VR_I<400; $VR_I++ :: $VR_S=Str($VR_I)+Str(0.5); $VR_N+=Int(Str($VR_I)); ::EFOR Psh >> $VR_S >> "|" >> $VR_N;', '3990.5|'+str(sum(range(400)))),
        ('implicita-preservada', 'Int $VR_I=2.9; Double $VR_D=TRUE; Psh >> $VR_I >> $VR_D;', '21')]:
        check(342, key, body, out, helper='Double Fcc_G() :: Psh >> "g"; ret 2.5; ::EFcc')
    libs = 'CALL_LIB AKFLUX; CALL_LIB AKSOLVER; CALL_LIB AKMATH;\n'
    # A lost sample stays marked through every constructor until overwritten.
    for key, use, bad in [('int', 'ret Int($VR_N);', True), ('double', 'ret Double(Float($VR_N));', True), ('bool', 'ret Bool($VR_N);', True),
                          ('str', 'ret Str($VR_N)!="0";', True), ('texto', 'ret Double(Str($VR_N));', True),
                          ('descartada', 'Str $VR_S=Str($VR_N); $VR_S="0"; ret Int($VR_S);', False),
                          ('limpa', 'ret Double(Str($VR_X));', False)]:
        check(342, 'underflow-'+key, 'Psh >> Fcc_NEWTON("Fcc_F",0,1e-8,10);', '' if bad else '0', 'underflow' if bad else None, 2 if bad else 0, libs,
              'Double Fcc_IN(Double $VR_T) :: ret 1e300*Fcc_EXP($VR_T-800.0)+1e-120; ::EFcc\n'
              f'Double Fcc_F(Double $VR_X) :: Double $VR_N=Fcc_DERIV("Fcc_IN",0,0.25); {use} ::EFcc\n')

    # Rejected source types. Identities are not conversions.
    sources = {'Int': '1', 'Float': '$VR_F', 'Double': '1.5', 'Bool': 'TRUE', 'Byte': 'Byte(1)', 'Char': "'a'", 'Str': '"1"', 'Cor': 'VERDE',
               'NULL': 'NULL', 'BigInt': '$VR_B', 'Vector': '$VT_V'}
    accepted = {'Int': {'Float', 'Double', 'Bool', 'Byte', 'Char', 'Str', 'Cor'}, 'Float': {'Int', 'Float', 'Double', 'Bool', 'Byte', 'Str'},
                'Bool': {'Int', 'Float', 'Double', 'Byte'}, 'Str': {'Int', 'Float', 'Double', 'Bool', 'Byte', 'Char', 'Cor'}}
    accepted['Double'] = accepted['Float']
    for target, good in accepted.items():
        for source, value in sources.items():
            if source not in good:
                check(343, f'{target}-de-{source}', f'Float $VR_F=1; BigInt $VR_B; Vector $VT_V[1]; Psh >> {target}({value});',
                      error=f'{target} requer ', rc=1, header='CALL_LIB AKMAG;\n'+cor)
    for key, body, message in [
        ('byte-de-enum', 'Psh >> Byte(VERDE);', 'Byte requer Int'), ('char-de-enum', 'Psh >> Char(VERDE);', 'Char requer Int'),
        ('para-enum', 'Cor $VR_C=Cor(1);', 'expressao numerica esperada'), ('para-alias', 'Tom $VR_C=Tom(1);', 'alias nao e construtor: Tom (Cor)'),
        ('vazia', 'Psh >> Double();', 'expressao numerica esperada'), ('dois-argumentos', 'Psh >> Str(1,2);', "esperado ')'"),
        ('implicita-int-str', 'Str $VR_S=1;', 'tipos incompativeis: esperado Str, recebido Int'),
        ('implicita-str-int', 'Int $VR_I="1";', 'tipos incompativeis: esperado Int, recebido Str'),
        ('implicita-int-bool', 'Bool $VR_B=1;', 'tipos incompativeis: esperado Bool, recebido Int'),
        ('const', 'CONST Int $VR_K=Int("1");', 'CONST exige valor literal Int')]:
        check(343, key, body, error=message, rc=1, header=cor)

    # Domain errors at run time.
    limit = 'conversao para Int fora do intervalo'
    for key, e, message in [
        *[('int-'+k, f'Int({e})', limit) for k, e in [('nan', '0.0/0.0'), ('infinito', '1.0/0.0'), ('limite', '9223372036854775808.0'), ('negativo', '-1e19')]],
        *[('int-str-'+k, f'Int("{t}")', 'texto Int invalido') for k, t in [
            ('vazio', ''), ('espaco', ' 1'), ('espaco-final', '1 '), ('sinal', '-'), ('letras', 'doze'), ('decimal', '1.0'), ('hexadecimal', '0x10'),
            ('sufixo', '12a'), ('sinal-duplo', '--1'), ('linha', '1\\n')]],
        ('int-str-maior', f'Int("{2**63}")', 'texto Int fora do intervalo'), ('int-str-menor', f'Int("{-2**63-1}")', 'texto Int fora do intervalo'),
        *[('double-str-'+k, f'Double("{t}")', 'texto decimal invalido') for k, t in [
            ('vazio', ''), ('espaco', ' 1.5'), ('ponto', '.'), ('expoente', '1e'), ('expoente-sem-digito', 'e5'), ('expoente-sinal', '1e+'), ('virgula', '1,5'),
            ('nan', 'nan'), ('infinito', 'inf'), ('hexadecimal', '0x1p3'), ('dois-pontos', '1.2.3')]],
        ('double-str-overflow', 'Double("1e309")', 'texto decimal fora do intervalo'), ('double-str-underflow', 'Double("1e-400")', 'texto decimal fora do intervalo'),
        ('float-str-overflow', 'Float("1e39")', 'texto decimal fora do intervalo'), ('float-str-invalido', 'Float("x")', 'texto decimal invalido'),
        ('str-char-nul', 'Str(Char(0))', 'Char NUL nao representavel em Str')]:
        check(344, key, show % e, error=message, rc=2)
    check(344, 'str-sem-valor', 'Str $VR_S; Psh >> Int($VR_S);', error='texto Int invalido', rc=2)
    check(344, 'linha', 'Psh >> 1;\nPsh >> Int("x");', '1', error='case.akdl:3: texto Int invalido', rc=2)
    check(344, 'ramo-ignorado', 'Psh >> (FALSE && Int("x"));', '0')
