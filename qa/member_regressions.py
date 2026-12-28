def register(case):
    head = """CALL_LIB AKMATH; CALL_LIB AKSOLVER; CALL_LIB AKFLUX;
CLASS Obj :: PUBLIC STATIC Double $VR_A; ::ECLASS
Int Fcc_MAIN() :: Psh >> Fcc_NEWTON("Fcc_F",0,1e-8,10); ret 0; ::EFcc
Double Fcc_F(Double $VR_X) :: Obj.$VR_A=Fcc_DERIV("Fcc_IN",0,0.25); ret $VR_X+Obj.$VR_A; ::EFcc
Double Fcc_IN(Double $VR_T) :: ret 1e300*Fcc_EXP($VR_T-800.0)+1e-120; ::EFcc
"""
    case('CLASS520','underflow-estatico',source=head,rc=2,err='underflow')
    case('CLASS520','limpa-marca',source=head.replace('ret $VR_X+', 'Obj.$VR_A=0; ret $VR_X+'),expected='0')
    for key,static in [('fabrica-estatica',True),('fabrica-livre',False)]:
        factory='A Fcc_A() :: ret NEW A(); ::EFcc\n'
        source='CLASS A :: PUBLIC VOID Fcc_M() :: ::EFcc\n'
        source+=('PUBLIC STATIC '+factory if static else '')+'::ECLASS\n'
        source+=('' if static else factory)+'Int Fcc_MAIN() :: Psh >> '+('A.' if static else '')+'Fcc_A().Fcc_M(); ret 0; ::EFcc\n'
        case('CLASS520',key,source=source,rc=1,compile_error=True,err='chamada VOID sem valor')
