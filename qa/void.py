"""CORE-003 T03. Executable contracts for procedures and legacy functions."""

def register(case):
    def check(group, name, body, want='', helper='', error=None, lib='', runtime=False):
        case(f'VOID{group}', name, body, extra=helper, lib=lib,
             expected=None if error and not runtime else want,
             compile_error=bool(error and not runtime), err=error,
             rc=2 if runtime else 0)

    def proc(body='', args=''):
        return f'Void Fcc_P({args}) :: {body} ::EFcc'

    for name, body, want in [
        ('empty', '', ''),
        ('bare', 'ret;', ''),
        ('natural', 'Psh >> "A";', 'A'),
        ('early', 'Psh >> "A"; ret; Psh >> "B";', 'A'),
        ('while', 'WHILE TRUE :: Psh >> "A"; ret; ::EWHILE Psh >> "B";', 'A'),
        ('for', 'FOR Int $VR_I=0; $VR_I<5; $VR_I++ :: IF $VR_I==2 :: ret; ::EIF Psh >> $VR_I; ::EFOR', '01'),
        ('literal', 'Psh >> "VOID";', 'VOID'),
    ]:
        check(295, name, 'Fcc_P(); Psh >> "!";', want+'!', proc(body))
    check(295, 'both-paths', 'Fcc_P(TRUE); Fcc_P(FALSE);', '10',
          proc('IF $VR_B :: Psh >> 1; ret; ELSE :: Psh >> 0; ::EIF', 'Bool $VR_B'))
    check(295, 'nested', 'Fcc_P();', 'abc', proc('Psh >> "a"; Fcc_Q(); Psh >> "c";')+
          '\nVoid Fcc_Q() :: Psh >> "b"; ret; ::EFcc')
    check(295, 'recursion', 'Fcc_P(3);', '321123',
          proc('IF $VR_N==0 :: ret; ::EIF Psh >> $VR_N; Fcc_P($VR_N-1); Psh >> $VR_N;', 'Int $VR_N'))
    check(295, 'argument-order', 'Fcc_P(Fcc_A(1),Fcc_A(2));', '1221',
          proc('Psh >> $VR_B >> $VR_A;', 'Int $VR_A,Int $VR_B')+
          '\nInt Fcc_A(Int $VR_X) :: Psh >> $VR_X; ret $VR_X; ::EFcc')
    check(295, 'scalar-types', 'Fcc_P(TRUE,Byte(255),Char(65),"!");', '1255A!',
          proc('Psh >> $VR_B >> $VR_N >> $VR_C >> $VR_S;', 'Bool $VR_B,Byte $VR_N,Char $VR_C,Str $VR_S'))
    check(295, 'legacy-discard', 'Fcc_A(); Fcc_P(); Psh >> Fcc_A();', 'aax',
          proc()+'\nStr Fcc_A() :: Psh >> "a"; ret "x"; ::EFcc')
    check(295, 'legacy-fallthrough', 'Fcc_P(); Psh >> Fcc_OLD();', '0', proc()+'\nInt Fcc_OLD() :: ::EFcc')
    check(295, 'before-main', 'Fcc_P();', 'v', lib=proc('Psh >> "v";'))
    check(296, 'vector-alias', 'Vector $VT_X[1]={3}; Vector $VT_Y=$VT_X; Fcc_P($VT_X); Psh >> $VT_Y[0];',
          '7', proc('$VT_A[0]=7; ret;', 'Vector $VT_A'))
    check(296, 'matrix', 'Matrix $VT_X[1][1]={{2}}; Fcc_P($VT_X); Psh >> $VT_X[0][0];',
          '9', proc('$VT_A[0][0]=9;', 'Matrix $VT_A'))
    for mode, end in [('natural',''),('early','ret; $VT_A[0]=0;')]:
        check(296, 'temporaries-'+mode,
              'Vector $VT_X[1]={0}; FOR Int $VR_I=0; $VR_I<512; $VR_I++ :: Fcc_P("a"+"b",$VT_X); ::EFOR Psh >> $VT_X[0];',
              '512',proc('Str $VR_T=$VR_S+"c"; IF $VR_T=="abc" :: $VT_A[0]=$VT_A[0]+1; ::EIF '+end,
                         'Str $VR_S,Vector $VT_A'))
    check(296, 'stack', 'FOR Int $VR_I=0; $VR_I<200000; $VR_I++ :: Fcc_P(1,2,3,4,5,6); ::EFOR Psh >> 7;',
          '7', proc('ret;',','.join('Int $VR_'+k for k in 'ABCDEF')))
    for name, body in [
        ('assign','Int $VR_X=Fcc_P();'),('print','Psh >> Fcc_P();'),
        ('condition','IF Fcc_P() :: ::EIF'),('loop','WHILE Fcc_P() :: ::EWHILE'),
        ('argument','Fcc_Q(Fcc_P());'),('arithmetic','Int $VR_X=1+Fcc_P();'),
        ('compare','Bool $VR_X=Fcc_P()==0;'),('logical','Bool $VR_X=FALSE && Fcc_P();'),
        ('cast','Psh >> Byte(Fcc_P());'),('group','Psh >> (Fcc_P());'),
        ('index','Int $VR_A[2]; Psh >> $VR_A[Fcc_P()];'),('return','ret Fcc_P();'),
        ('vector','Vector $VT_X[1]={Fcc_P()};'),('native','Psh >> Fcc_EXP(Fcc_P());'),
    ]:
        check(297,name,body,helper=proc()+'\nVoid Fcc_Q(Int $VR_X) :: ret; ::EFcc',
              error='chamada Void sem valor', lib='CALL_LIB AKMATH;')
    for name, expr in [('number','0'),('null','NULL'),('nested','Fcc_P()'),('bool','TRUE')]:
        check(298,'value-'+name,'Fcc_P();',helper=proc('ret '+expr+';'),error='ret em Void')
    for ty in ('Int','Float','Double','Bool','Byte','Char','Str','Vector','Matrix','File','BigInt','BigRat','Complex'):
        check(298,'bare-'+ty,'',helper=ty+' Fcc_X() :: ret; ::EFcc',error='ret sem valor')
    for name,body in [('local','Void $VR_X;'),('array','Void $VR_X[2];')]:
        check(298,name,body,error='Void apenas')
    check(298,'parameter','',helper=proc('', 'Void $VR_X'),error='Void apenas')
    case('VOID298','entry',source='Void Fcc_MAIN() :: ret; ::EFcc',compile_error=True,err='Int Fcc_MAIN')
    check(298,'duplicate','',helper=proc()+'\n'+proc(),error='duplicada')
    check(298,'wrong-type','Fcc_P(1);',helper=proc('', 'Bool $VR_B'),error='esperado Bool')
    check(298,'extra-argument','Fcc_P(1);',helper=proc(),error="esperado ')'")
    check(298,'missing-argument','Fcc_P();',helper=proc('', 'Int $VR_I'),error='expressao')
    for method, args, param, signature in [
        ('DERIV','0,0.25','Double $VR_X','Double(Double)'),
        ('NEWTON','0,1e-8,10','Double $VR_X','Double(Double)'),
        ('NEWTONSYSTEM','$VT_X,1e-8,10','Vector $VT_X','Vector(Vector)')]:
        check(299,method,'Vector $VT_X[1]={0}; Fcc_'+method+'("Fcc_P",'+args+');',
              helper=proc('',param),error=signature,lib='CALL_LIB AKFLUX; CALL_LIB AKSOLVER;')
    for key, action, bad in [
        ('store','Fcc_P($VT_A,$VR_Y);',True),
        ('overwrite','Fcc_P($VT_A,$VR_Y); Fcc_P($VT_A,0);',False),
        ('discard','Fcc_Q($VR_Y);',False),
        ('control','Fcc_R($VR_Y);',True),
        ('empty','Fcc_Z();',False)]:
        helper='''Double Fcc_IN(Double $VR_T) :: ret 1e300*Fcc_EXP($VR_T-800.0)+1e-120; ::EFcc
Void Fcc_P(Vector $VT_V,Double $VR_T) :: $VT_V[0]=$VR_T; ret; ::EFcc
Void Fcc_Q(Double $VR_T) :: ret; ::EFcc
Void Fcc_R(Double $VR_T) :: IF $VR_T==0 :: ret; ::EIF ::EFcc
Void Fcc_Z() :: ::EFcc
Double Fcc_OUT(Double $VR_X) :: Vector $VT_A[1]={0};
Double $VR_Y=Fcc_DERIV("Fcc_IN",0,0.25);
'''+action+' ret $VT_A[0]; ::EFcc'
        check(299,'uf-'+key,'Psh >> Fcc_NEWTON("Fcc_OUT",0,1e-8,10);','' if bad else '0',helper,
              'underflow' if bad else None,'CALL_LIB AKFLUX; CALL_LIB AKSOLVER; CALL_LIB AKMATH;',bad)
