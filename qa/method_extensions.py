def register(case):
    head = '''FBACK Int Operacao(Int $VR_N);
CLASS A ::
 PUBLIC Int $VR_X;
 PUBLIC A() :: this.$VR_X=4; ::EFcc
 PUBLIC A(Int $VR_N) :: this.$VR_X=$VR_N; ::EFcc
 PUBLIC A Fcc_SELF() :: ret this; ::EFcc
 PUBLIC Int Fcc_V() :: ret this.$VR_X; ::EFcc
 PUBLIC Int Fcc_V(Int $VR_N) :: ret this.$VR_X+$VR_N; ::EFcc
 PUBLIC STATIC Int Fcc_DUPLO(Int $VR_N) :: ret $VR_N*2; ::EFcc
::ECLASS
Int Fcc_APLICAR(Operacao $VR_FN) :: ret $VR_FN(3); ::EFcc
'''
    def test(name,body,expected):
        case('CLASS519',name,source=head+'Int Fcc_MAIN() :: '+body+' ret 0; ::EFcc\n',expected=expected)
    test('construtor','A $VR_A=NEW A(); A $VR_B=NEW A(8); Psh >> $VR_A.Fcc_V() >> $VR_B.Fcc_V();','48')
    test('metodo','A $VR_A=NEW A(); Psh >> $VR_A.Fcc_V(7);','11')
    test('encadear','Psh >> NEW A(9).Fcc_SELF().Fcc_SELF().Fcc_V(3);','12')
    test('callback','Psh >> Fcc_APLICAR(A.Fcc_DUPLO);','6')
