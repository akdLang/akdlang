def register(case):
    base = """INTF Tipo :: Int Fcc_ID(); ::EINTF
CLASS A :: PUBLIC Int $VR_X; ::ECLASS
CLASS B EXTENDS A IMPL Tipo :: PUBLIC Int Fcc_ID() :: ret 8; ::EFcc ::ECLASS
CLASS C EXTENDS B :: PUBLIC Int $VR_Y; ::ECLASS
"""
    def test(name,body,expected='1',error=None):
        case('CLASS518',name,source=base+'Int Fcc_MAIN() :: A $VR_A=NEW C(); '+body+' ret 0; ::EFcc\n',
             expected=None if error else expected,compile_error=bool(error),err=error,rc=1 if error else 0)
    test('ancestral','IF $VR_A is B :: Psh >> 1; ::EIF')
    test('contrato','Tipo $VR_T=$VR_A as Tipo; Psh >> $VR_T.Fcc_ID();','8')
    test('identidade','B $VR_B=$VR_A as B; IF $VR_A==$VR_B :: Psh >> 1; ::EIF')
    test('falha','A $VR_X=NEW A(); B $VR_B=$VR_X as B; IF $VR_B==NULL :: Psh >> 1; ::EIF')
    test('nulo','A $VR_X=NULL; IF !($VR_X is B) :: Psh >> 1; ::EIF')
    test('escalar','Psh >> 1 is B;',error='operador incompativel')
