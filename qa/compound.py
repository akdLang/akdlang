"""CORE-004 O3. Each generated combination has its own source and oracle."""


def register(case):
    def check(group, name, body, out='', rc=0, error=None, header='', helper=''):
        src = header + 'Int Fcc_MAIN() ::\n' + body + '\nret 0;\n::EFcc\n' + helper
        case(f'CMP{group}', name, source=src, expected=None if rc == 1 else out,
             rc=rc, compile_error=rc == 1, err=error)

    # Fixed answers for 6 op 2 and 6 op TRUE. All accepted values are exact.
    for dest in ('Int', 'Float', 'Double'):
        for right, value in [('Int','2'), ('Float','2.0'), ('Double','2.0'),
                             ('Bool','TRUE'), ('Byte','Byte(2)')]:
            for op, label, two, one in [
                ('+=','add','8','7'), ('-=','sub','4','5'), ('*=','mul','12','6'),
                ('/=','div','3','6'), ('%=','rem','0','0'), ('^=','pow','36','6')]:
                bad = op == '%=' and (dest != 'Int' or right in ('Float','Double'))
                check(311, f'{label}-{dest}-{right}',
                      f'{dest} $VR_X=6; {right} $VR_Y={value};\n$VR_X{op}$VR_Y; Psh >> $VR_X;',
                      one if right == 'Bool' else two, 1 if bad else 0,
                      'operador % requer Int' if bad else None)

    for key, body, out in [
        ('trunc','Int $VR_I=3; $VR_I+=1.9; Psh >> $VR_I;','4'),
        ('negative','Int $VR_I=-7; $VR_I/=2.0; Psh >> $VR_I;','-3'),
        ('rem-sign','Int $VR_I=-7; $VR_I%=3; Psh >> $VR_I;','-1'),
        ('float-round','Float $VR_X=16777216; $VR_X+=1.0; Psh >> ($VR_X==16777216);','1'),
        ('precedence','Int $VR_I=2; $VR_I^=1+2*2; Psh >> $VR_I;','32'),
        ('self','Int $VR_I=5; $VR_I+=$VR_I*2; Psh >> $VR_I;','15'),
        ('rhs-logic','Int $VR_I=2; $VR_I+=TRUE || 1/0; Psh >> $VR_I;','3'),
        ('for-step','FOR Int $VR_I=0; $VR_I<6; $VR_I+=2 :: Psh >> $VR_I; ::EFOR','024'),
        ('tokens','Int $VR_X=3; // /= ignored\n$VR_X-=-2; Psh >> "+=" >> $VR_X;','+=5'),
        ('array','Int $VR_A[2]={8,9}; $VR_A[0]%=3; Psh >> $VR_A[0] >> $VR_A[1];','29'),
        ('matrix','Matrix $VT_M[1][2]={{1,3}}; $VT_M[0][1]^=2; Psh >> $VT_M[0][1];','9'),
        ('vector','Vector $VT_V[1]={5}; $VT_V[0]/=2; Psh >> $VT_V[0];','2.5')]:
        check(312,key,body,out)
    check(312,'alias','Count $VR_N=4; $VR_N*=3; Psh >> $VR_N;','12',header='DEFINITION Count = Int;\n')

    for ty,init in [('Bool','FALSE'),('Byte','Byte(1)'),('Char',"'a'"),('Str','"a"'),('File','NULL')]:
        check(313,'target-'+ty,f'{ty} $VR_X={init}; $VR_X+=1;',rc=1,error='alvo numerico')
    for key, body, error in [
        ('decl','Int $VR_X+=1;','declaracao'),
        ('vector-object','Vector $VT_V[1]={1}; $VT_V+=1;','alvo numerico'),
        ('matrix-object','Matrix $VT_M[1][1]={{1}}; $VT_M*=1;','alvo numerico'),
        ('string-rhs','Int $VR_X=2; $VR_X+="x";','operador incompativel'),
        ('char-rhs',"Int $VR_X=2; $VR_X+='a';",'operador incompativel'),
        ('expression','Int $VR_X=0; Psh >> ($VR_X+=1);',"esperado ')'"),
        ('chain','Int $VR_X=1; Int $VR_Y=2; $VR_X+=$VR_Y*=2;',"esperado ';'"),
        ('for-init','Int $VR_X=0; FOR $VR_X+=1; FALSE; $VR_X++ :: ::EFOR','inicializacao'),
        ('split','Int $VR_X=0; $VR_X+ =2;','atribuicao esperada'),
        ('missing','Int $VR_X=0; $VR_X+=;','expressao numerica esperada')]:
        check(313,key,body,rc=1,error=error)

    for key, expr, err in [
        ('add-limit','9223372036854775807; $VR_I+=1','overflow Int'),
        ('sub-limit','-9223372036854775807-1; $VR_I-=1','overflow Int'),
        ('mul-limit','9223372036854775807; $VR_I*=2','overflow Int'),
        ('div-limit','-9223372036854775807-1; $VR_I/=-1','overflow Int'),
        ('rem-limit','-9223372036854775807-1; $VR_I%=-1','overflow Int'),
        ('pow-limit','2; $VR_I^=63','overflow Int'),
        ('neg-power','2; $VR_I^=-1','expoente Int negativo'),
        ('div-zero','1; $VR_I/=0','divisao Int por zero'),
        ('rem-zero','1; $VR_I%=0','divisao Int por zero'),
        ('nan','1; $VR_I*=0.0/0.0','conversao para Int'),
        ('infinity','1; $VR_I/=0.0','conversao para Int')]:
        check(314,key,'Int $VR_I='+expr+'; Psh >> "bad";',rc=2,error=err)

    check(315,'index-order','Matrix $VT_M[1][1]={{4}}; $VT_M[Fcc_I()][Fcc_J()]+=Fcc_R(); Psh >> $VT_M[0][0];',
          'IJR6',helper=''.join(f'Int Fcc_{k}() :: Psh >> "{k}"; ret {v}; ::EFcc\n' for k,v in [('I',0),('J',0),('R',2)]))
    check(315,'snapshot','Vector $VT_A[1]={4}; Vector $VT_B=$VT_A; $VT_A[0]+=Fcc_R($VT_B); Psh >> $VT_B[0];',
          'R6',helper='''Double Fcc_R(Vector $VT_V) ::
$VT_V[0]=8; Vector $VT_NEW[1]={10}; $VT_V=$VT_NEW;
FOR Int $VR_I=0; $VR_I<64; $VR_I++ :: Str $VR_S="a"+"b"; ::EFOR
Psh >> "R"; ret 2;
::EFcc''')
    for key, lhs in [('array-bounds','Int $VR_A[1]; $VR_A[-1]'),('vector-bounds','Vector $VT_V[1]; $VT_V[1]'),
                     ('matrix-bounds','Matrix $VT_M[1][1]; $VT_M[0][1]')]:
        check(315,key,lhs+'+=Fcc_BAD();',rc=2,error='fora dos limites',
              helper='Int Fcc_BAD() :: Psh >> "bad"; ret 1/0; ::EFcc')

    for key, body, bad in [
        ('old','Double $VR_A=Fcc_EXP(-800.0); $VR_A+=0; ret $VR_A;',True),
        ('right','Double $VR_A=0; $VR_A+=Fcc_EXP(-800.0); ret $VR_A;',True),
        ('operation','Double $VR_A=1e-200; $VR_A*=1e-200; ret $VR_A;',True),
        ('narrow','Float $VR_A=1; $VR_A*=1e-100; ret $VR_A;',True),
        ('cell-old','Vector $VT_A[1]={Fcc_EXP(-800.0)}; $VT_A[0]+=0; ret $VT_A[0];',True),
        ('cell-right','Matrix $VT_A[1][1]={{0}}; $VT_A[0][0]+=Fcc_EXP(-800.0); ret $VT_A[0][0];',True),
        ('array-tag','Double $VR_A[1]={0}; $VR_A[0]+=Fcc_EXP(-800.0); ret $VR_A[0];',True),
        ('index','Int $VR_I=Fcc_EXP(-800.0); Vector $VT_A[1]={0}; $VT_A[$VR_I]+=1; ret 0;',True),
        ('discard','Double $VR_A=0; $VR_A+=Fcc_EXP(-800.0); ret 0;',True),
        ('overwrite','Double $VR_A=1e-200; $VR_A*=1e-200; $VR_A=0; ret $VR_A;',True),
        ('exact','Double $VR_A=2; $VR_A-=2; ret $VR_A;',False),
        ('other-cell','Vector $VT_A[2]={0,0}; $VT_A[0]+=Fcc_EXP(-800.0); ret $VT_A[1];',True)]:
        check(316,'uf-'+key,'Psh >> Fcc_NEWTON("Fcc_F",0,1e-8,10);','' if bad else '0',
              2 if bad else 0,'underflow' if bad else None,header='CALL_LIB AKMATH; CALL_LIB AKSOLVER;\n',
              helper='Double Fcc_F(Double $VR_X) :: '+body+' ::EFcc')

    # A nested AKFLUX sample isolates fenv. Only data dependence may carry its mark.
    for key, body, bad in [
        ('old','Double $VR_A=LOSS; $VR_A+=1e-120; ret $VR_A;',True),
        ('rhs','Double $VR_A=0; $VR_A+=LOSS; ret $VR_A;',True),
        ('vector','Vector $VT_A[1]={LOSS}; $VT_A[0]*=2; ret $VT_A[0];',True),
        ('array','Double $VR_A[1]={0}; $VR_A[0]+=LOSS; ret $VR_A[0];',True),
        ('matrix','Matrix $VT_A[1][1]={{0}}; $VT_A[0][0]+=LOSS; ret $VT_A[0][0];',True),
        ('discard','Double $VR_A=0; $VR_A+=LOSS; ret 0;',False),
        ('overwrite','Double $VR_A=0; $VR_A+=LOSS; $VR_A=0; ret $VR_A;',False),
        ('other-cell','Vector $VT_A[2]={0,0}; $VT_A[0]+=LOSS; ret $VT_A[1];',False),
        ('clean-cell','Matrix $VT_A[1][1]={{0}}; $VT_A[0][0]+=LOSS; $VT_A[0][0]=0; ret $VT_A[0][0];',False),
        ('control','Double $VR_A=0; $VR_A+=LOSS; IF $VR_A :: ret 1; ::EIF ret 0;',True)]:
        expr = body.replace('LOSS','Fcc_DERIV("Fcc_IN",0,0.25)')
        check(317,'nested-'+key,'Psh >> Fcc_NEWTON("Fcc_F",0,1e-8,10);','' if bad else '0',
              2 if bad else 0,'underflow' if bad else None,header='CALL_LIB AKMATH; CALL_LIB AKSOLVER; CALL_LIB AKFLUX;\n',
              helper='Double Fcc_IN(Double $VR_T) :: ret 1e300*Fcc_EXP($VR_T-800.0)+1e-120; ::EFcc\n'
                     'Double Fcc_F(Double $VR_X) :: '+expr+' ::EFcc')
