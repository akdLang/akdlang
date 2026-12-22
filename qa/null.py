"""T05. NULL remains specific to File. Matrix cases stay in their original suites."""


def register(case):
    def check(group, name, body, expected='', helper='', *, error=None, reject=False):
        fixture = {'fixture': b'abc'}
        case(f'NULL{group}', name, body, lib='CALL_LIB AKFILE;', extra=helper,
             files=fixture, after=fixture, expected=None if reject else expected,
             compile_error=reject, err=error, rc=2 if error and not reject else 0)

    # The default File == NULL comparison is already CT-5834.
    for key, lhs, rhs, equal in [
        ('null', 'NULL', 'NULL', True), ('left', 'NULL', '$VR_F', True),
        ('right', '$VR_F', 'NULL', True), ('files', '$VR_F', '$VR_G', True),
        ('same', '$VR_A', '$VR_B', True), ('distinct', '$VR_A', '$VR_C', False),
        ('open-left', '$VR_A', 'NULL', False), ('open-right', 'NULL', '$VR_A', False)
    ]:
        for suffix, op, result in [('eq', '==', equal), ('ne', '!=', not equal)]:
            if key == 'right' and suffix == 'eq':
                continue
            check(301, key+'-'+suffix, f'''File $VR_F; File $VR_G=NULL;
File $VR_A=Fcc_OPEN("fixture","r"); File $VR_B=$VR_A;
File $VR_C=Fcc_OPEN("fixture","r");
Bool $VR_CHECK={lhs}{op}{rhs}; Psh >> $VR_CHECK;
Fcc_CLOSE($VR_A); Fcc_CLOSE($VR_C);''', str(int(result)))

    opened = 'File $VR_F=Fcc_OPEN("fixture","r"); File $VR_G=$VR_F; '
    check(302, 'by-value', 'File $VR_F=Fcc_OPEN("fixture","r"); Psh >> Fcc_CLEAR($VR_F) >> Fcc_READ($VR_F); Fcc_CLOSE($VR_F);',
          '1abc', 'Bool Fcc_CLEAR(File $VR_X) :: $VR_X=NULL; ret $VR_X==NULL; ::EFcc')
    check(302, 'null-chain', 'Psh >> (Fcc_ECHO(Fcc_NONE())==NULL);', '1',
          'File Fcc_NONE() :: ret NULL; ::EFcc\nFile Fcc_ECHO(File $VR_X) :: ret $VR_X; ::EFcc')
    check(302, 'missing', 'File $VR_F=Fcc_OPEN("absent","r"); Psh >> ($VR_F==NULL);', '1')
    check(302, 'drop-copy', opened+'$VR_F=NULL; Str $VR_T="x"+"y"; Psh >> Fcc_READ($VR_G); Fcc_CLOSE($VR_G);', 'abc')
    check(302, 'closed-id', opened+'Fcc_CLOSE($VR_F); Psh >> ($VR_G!=NULL) >> ($VR_G==$VR_F);', '11')
    check(302, 'reopen', opened+'Fcc_CLOSE($VR_F); $VR_F=Fcc_OPEN("fixture","r"); Psh >> ($VR_F!=$VR_G); Fcc_CLOSE($VR_F);', '1')
    check(302, 'loop-reset', '''FOR Int $VR_I=0; $VR_I<3; $VR_I++ ::
 File $VR_H; Psh >> ($VR_H==NULL);
 $VR_H=Fcc_OPEN("fixture","r"); Fcc_CLOSE($VR_H);
::EFOR''', '111')
    check(302, 'void-parameter', opened+'Fcc_CLEAR(NULL); Fcc_CLEAR($VR_F); Psh >> Fcc_READ($VR_G); Fcc_CLOSE($VR_F);',
          '1101abc', 'VOID Fcc_CLEAR(File $VR_X) :: Psh >> ($VR_X==NULL); $VR_X=NULL; Psh >> ($VR_X==NULL); ::EFcc')

    # CT-0363 already rejects READ after CLOSE through another alias.
    for fn in ('READ', 'CLOSE', 'EOF', 'WRITE', 'READLINE'):
        args = {'WRITE': ',"z"', 'READLINE': ',$VR_S'}.get(fn, '')
        for state, init in [('null', 'File $VR_G=NULL;'), ('closed', opened+'Fcc_CLOSE($VR_F);')]:
            if state == 'closed' and fn == 'READ':
                continue
            check(303, state+'-'+fn, init+f' Str $VR_S; Fcc_{fn}($VR_G{args});', error='File nulo ou fechado')
    check(303, 'direct-null', 'Fcc_CLOSE(NULL);', error='File nulo ou fechado')
    check(303, 'stale-after-reopen', opened+'Fcc_CLOSE($VR_F); $VR_F=Fcc_OPEN("fixture","r"); Fcc_READ($VR_G);',
          error='File nulo ou fechado')

    for key, body, message in [
        ('int-zero', 'File $VR_F=0;', 'esperado File'),
        ('print', 'Psh >> NULL;', 'Psh nao imprime'),
        ('if', 'IF NULL :: ret 1; ::EIF', 'condicao numerica'),
        ('sum', 'Psh >> (NULL+1);', 'operador incompativel'),
        ('order', 'File $VR_F; Psh >> ($VR_F<NULL);', 'operador incompativel'),
        ('number', 'Psh >> Int(NULL);', 'Int requer Char'),
        ('string', 'Psh >> Str(NULL);', 'Str requer Char'),
        ('comparison-zero', 'Psh >> (NULL==0);', 'operador incompativel'),
        ('file-condition', 'File $VR_F; IF $VR_F :: ret 1; ::EIF', 'condicao numerica'),
        ('null-declaration', 'NULL $VR_X;', 'instrucao nao suportada'),
        ('empty-literal', 'File $VR_F=EMPTY;', 'expressao numerica'),
        ('empty-type', 'EMPTY $VR_X;', 'instrucao nao suportada')
    ]:
        check(304, key, body, error=message, reject=True)
