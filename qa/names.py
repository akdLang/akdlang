"""Function names cannot repeat the Fcc_ prefix.
Expected values are derived from the rule in README.md, not from the output."""


def register(case):
    message = 'nome de funcao nao pode repetir o prefixo Fcc_: '

    def rejects(*names):
        for name in names:
            case('NOM391', 'rejeita-'+name, source=f'Int {name}() :: ret 7; ::EFcc\nInt Fcc_MAIN() ::\nPsh >> {name}();\nret 0;\n::EFcc\n', compile_error=True, rc=1, err='linha 1: '+message+name+' (encontrado: '+name+')')

    def accepts(*names):
        for name in names:
            case('NOM391', 'aceita-'+name, source=f'Int {name}() :: ret 7; ::EFcc\nInt Fcc_MAIN() ::\nPsh >> {name}();\nret 0;\n::EFcc\n', expected='7')

    # The order keeps the identifiers of the catalog.
    rejects('Fcc_Fcc', 'Fcc_Fcc_', 'Fcc_Fcc_SOMAR', 'Fcc_FCC', 'Fcc_fcc', 'Fcc_fCC_X', 'Fcc_EFcc', 'Fcc_efcc_X')
    # Fcc elsewhere in the name does not repeat the prefix.
    accepts('Fcc_MeuFcc', 'Fcc_FccX', 'Fcc_SOMAR_Fcc', 'Fcc_X_EFcc')
    # Extra underscores do not hide the repetition.
    rejects('Fcc__Fcc')
    accepts('Fcc_F')
    case('NOM391', 'rejeita-em-void', source='Int Fcc_MAIN() ::\nret 0;\n::EFcc\nVoid Fcc_Fcc(Int $VR_X) :: ::EFcc\n', compile_error=True, rc=1, err='linha 4: '+message+'Fcc_Fcc')
    case('NOM391', 'chamada-sem-declaracao', source='Int Fcc_MAIN() ::\nPsh >> Fcc_Fcc();\nret 0;\n::EFcc\n', compile_error=True, rc=1, err='funcao inexistente: Fcc_Fcc')
    rejects('Fcc___fcc_X', 'Fcc__EFcc')
    accepts('Fcc__SOMAR', 'Fcc__')
