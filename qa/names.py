"""Function names cannot repeat the Fcc_ prefix.
Expected values are derived from the rule in README.md, not from the output."""


def register(case):
    message = 'nome de funcao nao pode repetir o prefixo Fcc_: '
    for name in ('Fcc_Fcc', 'Fcc_Fcc_', 'Fcc_Fcc_SOMAR', 'Fcc_FCC', 'Fcc_fcc', 'Fcc_fCC_X', 'Fcc_EFcc', 'Fcc_efcc_X'):
        case('NOM391', 'rejeita-'+name, source=f'Int {name}() :: ret 7; ::EFcc\nInt Fcc_MAIN() ::\nPsh >> {name}();\nret 0;\n::EFcc\n', compile_error=True, rc=1, err='linha 1: '+message+name+' (encontrado: '+name+')')
    # Fcc elsewhere in the name does not repeat the prefix.
    for name in ('Fcc_MeuFcc', 'Fcc_FccX', 'Fcc_SOMAR_Fcc', 'Fcc_X_EFcc', 'Fcc__Fcc', 'Fcc_F'):
        case('NOM391', 'aceita-'+name, source=f'Int {name}() :: ret 7; ::EFcc\nInt Fcc_MAIN() ::\nPsh >> {name}();\nret 0;\n::EFcc\n', expected='7')
    case('NOM391', 'rejeita-em-void', source='Int Fcc_MAIN() ::\nret 0;\n::EFcc\nVOID Fcc_Fcc(Int $VR_X) :: ::EFcc\n', compile_error=True, rc=1, err='linha 4: '+message+'Fcc_Fcc')
    case('NOM391', 'chamada-sem-declaracao', source='Int Fcc_MAIN() ::\nPsh >> Fcc_Fcc();\nret 0;\n::EFcc\n', compile_error=True, rc=1, err='funcao inexistente: Fcc_Fcc')
