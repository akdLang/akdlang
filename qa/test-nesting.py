#!/usr/bin/env python3
"""The limit of nested levels in the compiler. Beyond it the compiler reports
an error, in every mode, instead of exhausting the stack.
  test-nesting.py COMPILER"""
import os
from pathlib import Path
import subprocess
import sys
import tempfile

COMPILER = os.path.realpath(sys.argv[1])
LIMIT = 256
ERROR = f'aninhamento acima do limite de {LIMIT} niveis'
HUGE = 100000
ENV = {**os.environ, 'AKDLANG_LANG': 'C', 'LC_ALL': 'C'}
failures = checks = 0


def main(body, before=''):
    return f'{before}Int Fcc_MAIN() ::\n{body}\n ret 0;\n::EFcc\n'


def show(expression, before=''):
    return main(f' Psh >> {expression};', before)


ONE = 'Int Fcc_ID(Int $VR_X) :: ret $VR_X; ::EFcc\n'
SELF = 'CLASS No ::\n PUBLIC Int $VR_V;\n PUBLIC No() :: this.$VR_V=7; ::EFcc\n PUBLIC No Fcc_EU() :: ret this; ::EFcc\n PUBLIC Int Fcc_V() :: ret this.$VR_V; ::EFcc\n::ECLASS\n'
# Name, source with n repetitions, output, and the most repetitions accepted.
# The statement is one level and its innermost operand is another.
FORMS = [
    ('parenteses', lambda n: show('('*n+'1'+')'*n), lambda n: '1', LIMIT-2),
    ('negativos', lambda n: show('- '*n+'1'), lambda n: '-1' if n % 2 else '1', LIMIT-2),
    ('positivos', lambda n: show('+ '*n+'1'), lambda n: '1', LIMIT-2),
    ('negacoes', lambda n: show('!'*n+'1'), lambda n: '0' if n % 2 else '1', LIMIT-2),
    ('potencias', lambda n: show('1'+'^1'*n), lambda n: '1', LIMIT-2),
    ('conversoes', lambda n: show(''.join(('Int(', 'Double(')[i % 2] for i in range(n, 0, -1))+'1'+')'*n), lambda n: '1', LIMIT-2),
    ('chamadas', lambda n: show('Fcc_ID('*n+'1'+')'*n, ONE), lambda n: '1', LIMIT-2),
    ('indices', lambda n: main(' Int $VR_A[2]; Psh >> '+'$VR_A['*n+'0'+']'*n+';'), lambda n: '0', LIMIT-2),
    ('metodos-encadeados', lambda n: main(' No $VR_N=NEW No(); Psh >> $VR_N'+'.Fcc_EU()'*n+'.Fcc_V();', SELF), lambda n: '7', LIMIT-3),
    ('if', lambda n: main(' IF 1 ::'*n+' Psh >> 5; '+'::EIF '*n), lambda n: '5', LIMIT-2),
    ('while', lambda n: main(' WHILE 1 ::'*n+' Psh >> 5; ret 0; '+'::EWHILE '*n), lambda n: '5', LIMIT-2),
    ('namespace', lambda n: 'NAMESPACE A ::\n'*n+'Int Fcc_F() :: ret 5; ::EFcc\n'+'::ENSPACE\n'*n+show('A::'*n+'Fcc_F()'), lambda n: '5', LIMIT),
    ('switch', lambda n: main(' SWITCH 1 :: CASE 1 ::'*n+' Psh >> 5; '+'::ECASE ::ESWITCH '*n), lambda n: '5', LIMIT-2),
]


def check(name, got, want):
    global failures, checks
    checks += 1
    ok = got == want
    failures += not ok
    print(f'PASS NESTING {name}' if ok else f'FAIL NESTING {name}: {str(got)[:300]}; esperado {str(want)[:300]}')


def compiler(*words, text=None):
    p = subprocess.run([COMPILER, *map(str, words)], input=text, capture_output=True, text=True, env=ENV, timeout=60)
    return p.returncode, p.stdout+p.stderr


with tempfile.TemporaryDirectory(prefix='akd-nesting-') as folder:
    source, program = Path(folder)/'case.akdl', Path(folder)/'case'

    def runs(name, code, output):
        source.write_text(code)
        program.unlink(missing_ok=True)
        status, text = compiler(source, '-o', program)
        if status:
            check(name, (status, text), 'compilado')
            return
        p = subprocess.run([program], capture_output=True, text=True, env=ENV, timeout=60)
        check(name, (p.returncode, p.stdout, p.stderr), (0, output, ''))

    def refused(name, code):
        source.write_text(code)
        program.unlink(missing_ok=True)
        modes = {'build': (source, '-o', program), 'check': ('--check', source), 'check-all': ('--check-all', source), 'editor': ('--check-editor', source), 'debug': ('--debug', source, '-o', program)}
        for mode, words in modes.items():
            status, text = compiler(*words, text=code if mode == 'editor' else None)
            check(f'{name}-{mode}', (status, ERROR in text, program.exists()), (1, True, False))

    for name, make, output, most in FORMS:
        runs(name+'-no-limite', make(most), output(most))
        refused(name+'-acima', make(most+1))
        refused(name+'-enorme', make(HUGE))

    # Expressions and blocks share the count, which goes back at the end of each one.
    mixed = lambda n: main(' IF 1 ::'*100+f' Psh >> {"("*n}1{")"*n}; '+'::EIF '*100)
    runs('blocos-e-parenteses-no-limite', mixed(LIMIT-102), '1')
    refused('blocos-e-parenteses-acima', mixed(LIMIT-101))
    runs('niveis-devolvidos', main(f' Psh >> {"("*200}1{")"*200};'*50+(' IF 1 ::'*200+' Psh >> 2; '+'::EIF '*200)*3), '1'*50+'2'*3)

    # These are long, not deep.
    runs('namespaces-em-sequencia', ''.join(f'NAMESPACE A{i} :: Int Fcc_F() :: ret {i}; ::EFcc ::ENSPACE\n' for i in range(2000))+show('A1999::Fcc_F()'), '1999')
    runs('soma-longa', show('1'+'+1'*20000), '20001')
    chain = main(' Int $VR_X=4999;\n IF $VR_X==0 :: Psh >> 0;'+''.join(f'\n ELSE IF $VR_X=={i} :: Psh >> {i};' for i in range(1, 5000))+'\n ELSE :: Psh >> "outro"; ::EIF')
    runs('else-if-longo', chain, '4999')
    runs('else-if-retorna', 'Int Fcc_F(Int $VR_X) ::\n IF $VR_X==1 :: ret 10;\n ELSE IF $VR_X==2 :: ret 20;\n ELSE :: ret 30; ::EIF\n::EFcc\n'+show('Fcc_F(1) >> Fcc_F(2) >> Fcc_F(3)'), '102030')
    # A path without ret goes on after the block, whichever branch lacks it.
    for name, code in [('ramo-sem-ret', 'IF $VR_X==1 :: ret 10; ELSE IF $VR_X==2 :: $VR_X=0; ELSE :: ret 30; ::EIF'), ('primeiro-sem-ret', 'IF $VR_X==2 :: $VR_X=0; ELSE IF $VR_X==1 :: ret 10; ELSE :: ret 30; ::EIF'), ('sem-else', 'IF $VR_X==1 :: ret 10; ELSE IF $VR_X==3 :: ret 30; ::EIF')]:
        runs('else-if-'+name, 'Int Fcc_F(Int $VR_X) ::\n '+code+'\n ret 7;\n::EFcc\n'+show('Fcc_F(1) >> Fcc_F(2) >> Fcc_F(3)'), '10730')

    # The other statements are still checked after the error.
    source.write_text(main(f' Psh >> {"("*300}1{")"*300};\n Psh >> $VR_NADA;'))
    status, text = compiler('--check-all', source)
    check('demais-erros', (status, ERROR in text, 'variavel nao declarada: $VR_NADA' in text), (1, True, True))

print(f'{checks-failures}/{checks} verificacoes de aninhamento')
sys.exit(bool(failures))
