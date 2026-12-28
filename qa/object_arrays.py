"""POO-08: references in arrays, including heap arrays under GC stress."""
def register(case):
    header = """INTF IValor :: Int Fcc_V(); ::EINTF
CLASS A IMPL IValor ::
 PUBLIC Int $VR_N;
 PUBLIC Int Fcc_V() :: ret this.$VR_N; ::EFcc
 PUBLIC VOID Fcc_SET(Int $VR_X) :: this.$VR_N=$VR_X; ::EFcc
::ECLASS
CLASS B EXTENDS A :: PUBLIC Int $VR_Z; ::ECLASS
VOID Fcc_P(A $VR_X[]) :: $VR_X[0]=NEW B(); ::EFcc
"""
    def test(name,body,expected='',error=None):
        case('CLASS515',name,source=header+'Int Fcc_MAIN() :: '+body+' ret 0; ::EFcc\n',
             expected=None if error else expected,compile_error=bool(error),err=error,rc=1 if error else 0)
    test('inicial','A $VR_X[3]={NEW A()}; IF $VR_X[1]==NULL :: Psh >> 1; ::EIF','1')
    test('referencia','A $VR_X[2]; Fcc_P($VR_X); $VR_X[0].Fcc_SET(3); Psh >> $VR_X[0].$VR_N;','3')
    test('contrato','IValor $VR_X[2]={NEW B()}; Psh >> $VR_X[0].Fcc_V();','0')
    test('duas-dimensoes','A $VR_X[2][3]; $VR_X[1][2]=NEW A(); $VR_X[1][2].$VR_N=9; Psh >> $VR_X[1][2].Fcc_V();','9')
    test('gc','Int $VR_N=500; A $VR_X[$VR_N]; FOR Int $VR_I=0; $VR_I<$VR_N; $VR_I+=1 :: $VR_X[$VR_I]=NEW A(); $VR_X[$VR_I].Fcc_SET($VR_I); ::EFOR Psh >> $VR_X[100].Fcc_V() >> $VR_X[499].Fcc_V();','100499')
    test('invariancia','B $VR_X[2]; Fcc_P($VR_X);',error='tipos incompativeis')
    test('indice','A $VR_X[2]; $VR_X.Fcc_SET(1);',error="esperado '['")
