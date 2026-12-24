"""Sprint 09: short forms shared by the tests of the libraries in bibliotecas/.
Expected values come from Python, published tables or the contract in docs,
never from the output of the program."""
import json


def text(value):
    """The akdLang literal of a text."""
    return '"' + value.replace('\\', '\\\\').replace('"', '\\"').replace('\n', '\\n').replace('\t', '\\t') + '"'


def forms(case, group, libs):
    header = ''.join(f'CALL_LIB {lib};\n' for lib in libs.split())

    def body(name, code, expected='', extra='', **kw):
        """A whole body. With err, the program must stop with status 2."""
        if 'err' in kw:
            kw.setdefault('rc', 2)
        case(f'LIB{group}', name, code, lib=header, extra=extra, expected=expected, **kw)

    def show(name, *pairs, setup='', **kw):
        """Each expression and its text, one per line."""
        code = setup + ''.join(f' Psh >> {expr} \\L;' for expr, _ in pairs)
        body(name, code, ''.join(f'{value}\n' for _, value in pairs), **kw)

    def close(name, expr, value, setup='', **kw):
        """A Double, by relative distance."""
        case(f'LIB{group}', name, f'{setup} Psh >> {expr} \\L;', lib=header, number=value, **kw)

    def near(name, *triples, setup='', extra=''):
        """Expression, value and absolute tolerance. The program itself compares."""
        code = setup + ''.join(f' ASSERT Fcc_ABS(({expr})-({value!r}))<={tol!r}, {text(expr[:150])};' for expr, value, tol in triples)
        case(f'LIB{group}', name, code + ' Psh >> "ok";', lib=header + ('' if 'AKMATH' in libs else 'CALL_LIB AKMATH;\n'), extra=extra, expected='ok')

    def stops(name, code, err, **kw):
        body(name, code, kw.pop('expected', ''), err=err, **kw)

    def rejects(name, code, err, header=header, extra=''):
        case(f'LIB{group}', name, code, lib=header, extra=extra, compile_error=True, rc=1, err=err)

    return body, show, close, near, stops, rejects


def hidden(case, group, name, lib, code, expected, files, err=None, stub='int falta(void); int usa(void) { return falta(); }\n'):
    """A program that finds, in place of each component, a library that does not load."""
    case(f'LIB{group}', name, source=f'// LD_LIBRARY_PATH=.\nCALL_LIB {lib};\nInt Fcc_MAIN() ::\n {code}\n ret 0;\n::EFcc\n', expected=expected, err=err, rc=2 if err else 0, native={file: stub for file in files.split()})
