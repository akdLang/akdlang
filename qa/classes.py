"""CLASS with PUBLIC attributes (POO-01). The cases that POO-02 changed keep
their names, and docs/testes/poo-02.md lists them. Expected values are derived from the
approved rules, not from the compiler output.
  classes.py FOLDER   writes the programs of one file, for the simulated failures"""
from pathlib import Path
import sys


def register(case):
    def check(group, name, header, error=None, expected='', body='', files=None):
        # Every error of CLASS has the file and the line.
        case(f'CLASS{group}', name, source=header+'\nInt Fcc_MAIN() ::\n'+body+'\nret 0;\n::EFcc\n',
             expected=None if error else expected, compile_error=bool(error), rc=1 if error else 0, err=error,
             files={path: text.encode() for path, text in (files or {}).items()})

    def at(line, message, file='case.akdl'):
        return f'/{file}: linha {line}: {message}'

    pessoa = 'CLASS Pessoa ::\n    PUBLIC Str $VR_NOME;\n    PUBLIC Int $VR_IDADE;\n::ECLASS'
    cor = 'ENUM Cor :: VERMELHO, AZUL ::EENUM\n'

    # Accepted declarations. The program around them does not change.
    many = ' '.join(f'PUBLIC Int $VR_A{i};' for i in range(8192))
    for key, header, body, out in [
        ('exemplo-aprovado', pessoa, 'Psh >> "ok";', 'ok'),
        ('um-atributo', 'CLASS P :: PUBLIC Int $VR_X; ::ECLASS', 'Psh >> 1;', '1'),
        ('todos-os-tipos', cor+'STRUCT E :: Int $VR_N; ::ESTRUCT\nLIVE STRUCT L :: Int $VR_N; ::ESTRUCT\nCLASS P :: PUBLIC Int $VR_A; PUBLIC Float $VR_B; PUBLIC Double $VR_C; PUBLIC Bool $VR_D; PUBLIC Byte $VR_E; PUBLIC Char $VR_F; PUBLIC Str $VR_G; PUBLIC String $VR_H; PUBLIC Cor $VR_I; PUBLIC E $VR_J; PUBLIC L $VR_K; ::ECLASS', 'E $VR_E; $VR_E.$VR_N=3; Psh >> $VR_E.$VR_N >> Str(AZUL);', '3AZUL'),
        ('alias', 'DEFINITION Idade = Int;\nCLASS P :: PUBLIC Idade $VR_X; ::ECLASS', 'Idade $VR_I=4; Psh >> $VR_I;', '4'),
        ('live-posterior', 'CLASS P :: PUBLIC No $VR_X; ::ECLASS\nLIVE STRUCT No :: Int $VR_V; ::ESTRUCT', 'No $VR_N; $VR_N.$VR_V=5; Psh >> $VR_N.$VR_V;', '5'),
        ('entre-outros-tipos', 'DEFINITION N = Int;\n'+pessoa+'\n'+cor+'CLASS Carro :: PUBLIC Str $VR_NOME; PUBLIC Cor $VR_COR; ::ECLASS\nSTRUCT E :: N $VR_X; ::ESTRUCT\nFBACK Int Acao();', 'Psh >> Str(AZUL);', 'AZUL'),
        ('nome-de-variavel-igual', pessoa, 'Int $VR_IDADE=7; Str $VR_NOME="a"; Psh >> $VR_NOME >> $VR_IDADE;', 'a7'),
        ('espacos-e-comentarios', '/* a */ CLASS // b\nPessoa\n::PUBLIC/* c */Str\n$VR_NOME ;:: /* d */ ECLASS', 'Psh >> 1;', '1'),
        ('limite-8192', f'CLASS P :: {many} ::ECLASS', 'Psh >> 1;', '1'),
        ('palavras-em-prefixos', '', 'Int $VR_CLASS=1; Int $VR_PUBLIC=2; Int $VR_this=3; Psh >> $VR_CLASS >> $VR_PUBLIC >> $VR_this;', '123'),
        # The words of the next parts are not reserved.
        ('palavras-livres-em-enum', 'ENUM Estado :: PRIVATE, PROTECTED, STATIC, VIRTUAL, ABSTRACT, OVERRIDE, FINAL ::EENUM', 'Estado $VR_E=FINAL; Psh >> Str($VR_E) >> Str(PRIVATE);', 'FINALPRIVATE'),
        ('palavra-livre-como-tipo', 'DEFINITION PRIVATE = Int;\nCLASS P :: PUBLIC PRIVATE $VR_X; ::ECLASS', 'PRIVATE $VR_X=2; Psh >> $VR_X;', '2'),
        *[('live-posterior-de-nome-livre-'+word, f'CLASS P :: PUBLIC {word} $VR_X; ::ECLASS\nLIVE STRUCT {word} :: Int $VR_V; ::ESTRUCT', f'{word} $VR_N; $VR_N.$VR_V=5; Psh >> $VR_N.$VR_V;', '5') for word in ['FINAL', 'Class', 'Public']],
        ('palavra-livre-como-funcao', 'Int Fcc_NEW() :: ret 6; ::EFcc', 'Psh >> Fcc_NEW();', '6')]:
        check(448, key, header, expected=out, body=body)
    # NEW was free until POO-02.
    check(448, 'live-posterior-de-nome-livre-NEW', 'CLASS P :: PUBLIC NEW $VR_X; ::ECLASS\nLIVE STRUCT NEW :: Int $VR_V; ::ESTRUCT', 'linha 2: nome de STRUCT invalido ou reservado: NEW')

    # Rejected declarations.
    open_, public = 'CLASS sem fechamento: Pessoa; esperado ::ECLASS', 'atributo de CLASS exige PUBLIC, PRIVATE ou PROTECTED'
    attribute = 'CLASS P ::\n{} ::ECLASS'
    for key, header, line, message in [
        ('nome-repetido', pessoa+'\n'+pessoa, 5, 'CLASS duplicada: Pessoa'),
        *[('nome-de-'+key, text+'\nCLASS Nome :: PUBLIC Int $VR_X; ::ECLASS', 2, 'nome de CLASS invalido ou reservado: Nome') for key, text in [
            ('definition', 'DEFINITION Nome = Int;'), ('enum', 'ENUM Nome :: A ::EENUM'), ('valor-de-enum', 'ENUM X :: Nome ::EENUM'),
            ('struct', 'STRUCT Nome :: Int $VR_X; ::ESTRUCT'), ('live-struct', 'LIVE STRUCT Nome :: Int $VR_X; ::ESTRUCT'), ('fback', 'FBACK Int Nome();')]],
        *[('nome-'+name, f'CLASS {name} :: PUBLIC Int $VR_X; ::ECLASS', 1, 'nome de CLASS invalido ou reservado: '+name) for name in ['Int', 'pessoa', 'CLASS', 'PUBLIC', 'STRUCT']],
        ('nome-ausente', 'CLASS :: PUBLIC Int $VR_X; ::ECLASS', 1, 'nome de CLASS invalido ou reservado: ::'),
        ('atributo-repetido', attribute.format(' PUBLIC Int $VR_A;\n PUBLIC Str $VR_A;\n'), 3, 'atributo de CLASS repetido: $VR_A'),
        ('sem-public', 'CLASS P ::\n PUBLIC Int $VR_A;\n Int $VR_B;\n::ECLASS', 3, public),
        ('sem-public-e-sem-tipo', attribute.format(' $VR_A;'), 2, public),
        ('public-repetido', attribute.format(' PUBLIC PUBLIC Int $VR_A;'), 2, 'PUBLIC apenas no inicio de um membro de CLASS'),
        ('vazia', 'CLASS P :: ::ECLASS', 1, 'CLASS exige ao menos um atributo, metodo ou construtor'),
        ('array', attribute.format(' PUBLIC Int $VR_A[2];'), 2, 'atributo de CLASS nao aceita array'),
        ('valor-inicial', attribute.format(' PUBLIC Int $VR_A=1;'), 2, 'atributo de CLASS nao aceita valor inicial'),
        ('declaracao-multipla', attribute.format(' PUBLIC Int $VR_A, $VR_B;'), 2, "esperado ';'"),
        ('sem-ponto-e-virgula', attribute.format(' PUBLIC Int $VR_A'), 2, "esperado ';'"),
        ('prefixo', attribute.format(' PUBLIC Int A;'), 2, 'identificador esperado: $VR_'),
        ('nome-literal', attribute.format(' PUBLIC Int "Fcc_A";'), 2, 'identificador esperado: $VR_'),
        ('tipo-desconhecido', attribute.format(' PUBLIC Nada $VR_A;'), 2, 'tipo esperado'),
        ('tipo-literal', attribute.format(' PUBLIC "a" $VR_A;'), 2, 'tipo esperado'),
        *[('tipo-'+ty, attribute.format(f' PUBLIC {ty} $VR_A;'), 2, f'atributo de CLASS requer Int, Float, Double, Bool, Byte, Char, Str, Matrix, Vector, Complex, BigInt, BigRat, ENUM, STRUCT, LIVE STRUCT ou CLASS, recebido {ty}') for ty in ['File']],
        ('acima-de-8192', f'CLASS P :: {many}\nPUBLIC Int $VR_Z; ::ECLASS', 2, 'limite de 8192 atributos por CLASS excedido'),
        *[('declaracao-interna-'+key, 'CLASS A ::\n PUBLIC Int $VR_A;\n '+text+'\n::ECLASS', 3, 'declaracao dentro de CLASS nao e aceita: '+word) for key, word, text in [
            ('struct', 'STRUCT', 'STRUCT B :: Int $VR_X; ::ESTRUCT'), ('class', 'CLASS', 'CLASS B :: PUBLIC Int $VR_X; ::ECLASS'), ('public-struct', 'STRUCT', 'PUBLIC STRUCT B :: Int $VR_X; ::ESTRUCT')]],
        ('sem-abertura', 'CLASS Pessoa\n PUBLIC Str $VR_NOME; ::ECLASS', 2, 'PUBLIC apenas no inicio de um membro de CLASS'),
        ('sem-abertura-e-sem-atributo', 'CLASS Pessoa\n;', 2, "esperado '::'"),
        # Without ::ECLASS, the error is where the CLASS starts.
        ('sem-fechamento-antes-de-funcao', '\n'+pessoa.replace('::ECLASS', ''), 2, open_),
        ('sem-fechamento-antes-de-funcao-e-class', '\n'+pessoa.replace('::ECLASS', 'Int Fcc_F() :: ret "ECLASS"; ::EFcc')+'\nCLASS B :: PUBLIC Int $VR_X; ::ECLASS', 2, open_),
        ('fechamento-de-struct', '\n'+pessoa.replace('::ECLASS', '::ESTRUCT'), 2, open_),
        *[('sem-fechamento-antes-de-'+key, '\n'+pessoa.replace('::ECLASS', text), 2, open_) for key, text in [
            ('class', 'CLASS B :: PUBLIC Int $VR_X; ::ECLASS'), ('struct', 'STRUCT B :: Int $VR_X; ::ESTRUCT'), ('live-struct', 'LIVE STRUCT B :: Int $VR_X; ::ESTRUCT'),
            ('enum', 'ENUM B :: A ::EENUM'), ('definition', 'DEFINITION B = Int;'), ('fback', 'FBACK Int B();')]],
        *[('grafia-'+word, pessoa.replace('CLASS Pessoa', word+' Pessoa'), 1, f'grafia invalida: {word}; use CLASS') for word in ['Class', 'class']],
        *[('grafia-'+word, pessoa.replace('ECLASS', word), 4, f'grafia invalida: {word}; use ECLASS') for word in ['EClass', 'eclass']],
        *[('grafia-'+word, pessoa.replace('PUBLIC Int', word+' Int'), 3, f'grafia invalida: {word}; use PUBLIC') for word in ['Public', 'public']],
        ('public-fora-de-classe', 'PUBLIC Int $VR_X;', 1, 'PUBLIC apenas no inicio de um membro de CLASS'),
        ('depois-de-funcao', 'Int Fcc_F() :: ret 0; ::EFcc\n'+pessoa, 2, 'CLASS antes das funcoes')]:
        check(449, key, header, at(line, message))
    for ty in ['Complex', 'BigInt', 'BigRat', 'Matrix', 'Vector']:
        prefix = '$VT_' if ty in ('Vector','Matrix') else '$VR_'
        check(449, 'tipo-'+ty, attribute.format(f' PUBLIC {ty} {prefix}A;'))
    check(449, 'dentro-de-funcao', '', at(3, 'CLASS antes das funcoes'), body=pessoa)
    check(449, 'grafia-em-definition', 'DEFINITION X = Class;', at(1, 'grafia invalida: Class; use CLASS'))
    # The text "CLASS" declares nothing: these errors are those of a program without CLASS.
    check(449, 'texto-class-em-expressao', '', 'erro: linha 4: expressao numerica esperada (encontrado: ;)', body='Psh >> "CLASS";\nInt $VR_A = ;')
    check(449, 'texto-class-em-instrucao', '', 'erro: linha 4: instrucao nao suportada (encontrado: ;)', body='Psh >> "CLASS";\n;')
    check(449, 'texto-class-em-parametro', 'VOID Fcc_F(;) :: Psh >> "CLASS"; ::EFcc', 'erro: linha 1: tipo esperado (encontrado: ;)')
    # Where a name is expected, the error is about the prefix, as in a program without CLASS.
    for word in ['Class', 'Public', 'FINAL', 'Pessoa']:
        check(449, 'sem-prefixo-'+word, pessoa, f'erro: linha 6: identificador esperado: $VR_ (encontrado: {word})', body=f'Int {word} = 1;')
    check(449, 'sem-prefixo-em-funcao', 'Int NEW() :: ret 1; ::EFcc', 'erro: linha 1: identificador esperado: Fcc_ (encontrado: NEW)')
    # A word that is free and that the program declared is not refused.
    final = 'ENUM Estado :: FINAL, INICIO ::EENUM\nVOID Fcc_F(REF Int $VR_A) :: ::EFcc'
    for key, body, message in [
        ('case', 'SWITCH 1 :: CASE FINAL :: ::ECASE ::ESWITCH', 'CASE requer constante Int'),
        ('scn', 'Scn << FINAL;', 'identificador esperado: $VR_'), ('instrucao', 'FINAL;', 'instrucao nao suportada'),
        ('ref', 'Fcc_F(REF FINAL);', 'REF requer variavel, campo ou elemento de array, sem expressao')]:
        check(449, 'palavra-declarada-em-'+key, final, f'erro: linha 4: {message} (encontrado: FINAL)', body=body)
    check(449, 'alias-declarado-em-case', 'DEFINITION PRIVATE = Int;', 'erro: linha 3: CASE requer constante Int (encontrado: PRIVATE)', body='SWITCH 1 :: CASE PRIVATE :: ::ECASE ::ESWITCH')
    # The same before the declaration: the error is the order.
    order = 'erro: linha 1: base de DEFINITION deve ser tipo declaravel ou alias anterior (encontrado: FINAL)'
    check(449, 'palavra-declarada-depois', 'DEFINITION X = FINAL;\nDEFINITION FINAL = Int;', order)
    check(449, 'palavra-declarada-depois-em-fback', 'DEFINITION X = FINAL;\nFBACK Int FINAL();', order)
    # The end of the file, before and after PUBLIC.
    for key, text in [('no-fim-do-arquivo', ''), ('depois-de-public', ' PUBLIC')]:
        case('CLASS449', 'sem-fechamento-'+key, source='\nCLASS Pessoa ::\n PUBLIC Int $VR_X;\n'+text, compile_error=True, rc=1, err=at(2, open_))
    # Reserved words outside CLASS. These errors belong to the other declarations.
    for word in ['CLASS', 'ECLASS', 'PUBLIC']:
        check(449, 'reservada-em-definition-'+word, f'DEFINITION {word} = Int;', 'linha 1: nome de DEFINITION invalido ou reservado: '+word)
        check(449, 'reservada-em-enum-'+word, f'ENUM X :: {word} ::EENUM', 'linha 1: nome de valor de ENUM invalido ou reservado: '+word)
    for key, text, kind in [('struct', 'STRUCT Pessoa :: Int $VR_X; ::ESTRUCT', 'STRUCT'), ('definition', 'DEFINITION Pessoa = Int;', 'DEFINITION'), ('enum', 'ENUM Pessoa :: A ::EENUM', 'ENUM'), ('fback', 'FBACK Int Pessoa();', 'FBACK')]:
        check(449, 'nome-ja-usado-por-class-em-'+key, pessoa+'\n'+text, f'linha 5: nome de {kind} invalido ou reservado: Pessoa')

    # Out of POO-01: each use still refused says so, with the file and the line.
    # A message of None is a use that POO-02 or POO-03 accepts.
    value = 'nome de CLASS nao e um valor: Pessoa; use NEW para criar o objeto'
    later = ' ainda nao e aceito nesta versao'
    outside = 'this apenas em metodo ou construtor de CLASS'
    for key, header, body, line, message in [
        ('variavel', pessoa, 'Pessoa $VR_P;', 6, None),
        ('variavel-com-new', pessoa, 'Pessoa $VR_P = NEW Pessoa();', 6, None),
        ('new-em-expressao', pessoa, 'Psh >> NEW Pessoa();', 6, 'Psh nao imprime objeto de CLASS: Pessoa'),
        ('new-em-instrucao', pessoa, 'NEW Pessoa();', 6, 'objeto criado por NEW precisa ser guardado: Pessoa'),
        ('new-sem-classe', '', 'Psh >> NEW Nada();', 3, 'NEW requer uma CLASS, recebido Nada'),
        ('nome-em-expressao', pessoa, 'Psh >> Pessoa;', 6, value),
        ('nome-em-instrucao', pessoa.replace('Pessoa', 'Outra')+'\n', 'Outra.$VR_NOME="a";', 7, 'erro: linha 7: identificador esperado: $VR_ (encontrado: .)'),
        ('this-em-instrucao', pessoa, 'this.$VR_NOME="a";', 6, outside),
        ('this-em-scn', pessoa, 'Scn << this.$VR_NOME;', 6, outside),
        ('this-em-ref', pessoa+'\nVOID Fcc_F(REF Int $VR_A) :: ::EFcc', 'Fcc_F(REF this.$VR_IDADE);', 7, outside),
        ('nome-em-case', pessoa, 'SWITCH 1 :: CASE Pessoa :: ::ECASE ::ESWITCH', 6, value),
        ('nome-em-case-char', pessoa, "SWITCH 'a' :: CASE Pessoa :: ::ECASE ::ESWITCH", 6, value),
        ('nome-em-case-enum', cor+pessoa, 'SWITCH AZUL :: CASE Pessoa :: ::ECASE ::ESWITCH', 7, value),
        ('definition-antes-da-classe', 'DEFINITION Gente = Pessoa;\n'+pessoa, '', 1, 'CLASS precisa ser declarada antes deste uso: Pessoa'),
        ('this-em-expressao', pessoa, 'Psh >> this.$VR_NOME;', 6, outside),
        ('parametro', pessoa+'\nVOID Fcc_F(Pessoa $VR_P) :: ::EFcc', '', 5, None),
        ('parametro-ref', pessoa+'\nVOID Fcc_F(REF Pessoa $VR_P) :: ::EFcc', '', 5, None),
        ('retorno', pessoa+'\nPessoa Fcc_F() :: ::EFcc', '', 5, 'erro: linha 5: retorno Pessoa obrigatorio em todos os caminhos'),
        ('fback', pessoa+'\nFBACK Pessoa Acao();', '', 5, None),
        ('definition', pessoa+'\nDEFINITION Gente = Pessoa;', '', 5, None),
        ('campo-de-struct', pessoa+'\nSTRUCT X :: Pessoa $VR_P; ::ESTRUCT', '', 5, 'erro: linha 5: campo de STRUCT requer Int, Float, Double, Bool, Byte, Char, Str, ENUM ou STRUCT, recebido Pessoa'),
        ('atributo', pessoa+'\nCLASS X :: PUBLIC Pessoa $VR_P; ::ECLASS', '', 5, None),
        ('atributo-do-proprio-tipo', 'CLASS Pessoa ::\n PUBLIC Pessoa $VR_P; ::ECLASS', '', 2, None),
        ('atributo-de-classe-posterior', 'CLASS X ::\n PUBLIC Pessoa $VR_P; ::ECLASS\n'+pessoa, '', 2, None),
        ('metodo', 'CLASS X ::\n PUBLIC VOID Fcc_EXIBIR() :: ::EFcc\n::ECLASS', '', 2, None),
        ('metodo-com-tipo', 'CLASS X ::\n PUBLIC Int $VR_A;\n PUBLIC Int Fcc_SOMAR() :: ret 1; ::EFcc\n::ECLASS', '', 3, None),
        ('metodo-sem-modificador', 'CLASS X ::\n PUBLIC Int $VR_A;\n VOID Fcc_EXIBIR() :: Psh >> "ECLASS"; ::EFcc\n::ECLASS', '', 3, 'metodo de CLASS exige PUBLIC, PRIVATE ou PROTECTED: Fcc_EXIBIR'),
        ('construtor', 'CLASS X ::\n PUBLIC X(Int $VR_A) :: ::EFcc\n::ECLASS', '', 2, None),
        ('constructor', 'CLASS X ::\n PUBLIC CONSTRUCTOR() :: ::EFcc\n::ECLASS', '', 2, 'CONSTRUCTOR'+later),
        ('private', 'CLASS X ::\n PRIVATE Int $VR_A;\n::ECLASS', '', 2, None),
        ('metodo-privado', 'CLASS X ::\n PRIVATE VOID Fcc_VALIDAR() :: ::EFcc\n::ECLASS', '', 2, None),
        ('protected', 'CLASS X ::\n PROTECTED VOID Fcc_ATUALIZAR() :: ::EFcc\n::ECLASS', '', 2, None),
        *[('public-'+word.lower(), f'CLASS X ::\n PUBLIC {word} VOID Fcc_EXECUTAR() :: ::EFcc\n::ECLASS', '', 2, message) for word, message in [('STATIC', 'STATIC'+later), ('VIRTUAL', 'grafia invalida: VIRTUAL; use VIRT'), ('ABSTRACT', 'metodo ABSTRACT exige ABSTRACT CLASS: Fcc_EXECUTAR'), ('OVERRIDE', 'grafia invalida: OVERRIDE; use OVRD'), ('FINAL', 'FINAL em metodo exige OVRD: Fcc_EXECUTAR')]],
        ('heranca', pessoa+'\nCLASS Aluno EXTENDS Pessoa :: PUBLIC Int $VR_N; ::ECLASS', '', 5, None),
        ('implements', 'CLASS Aluno IMPLEMENTS Gente :: PUBLIC Int $VR_N; ::ECLASS', '', 1, 'IMPLEMENTS'+later),
        ('interface', 'INTERFACE Gente :: ::EINTERFACE', '', 1, 'INTERFACE'+later),
        ('classe-abstrata', 'ABSTRACT CLASS X :: PUBLIC Int $VR_A; ::ECLASS', '', 1, None)]:
        check(450, key, header, message if not message or message.startswith('erro: ') else at(line, message), body=body)

    # IMPORT: CLASS follows the names of the other types.
    nome = 'CLASS Nome :: PUBLIC Int $VR_X; ::ECLASS\n'
    twice = 'nome repetido entre modulos: Nome em '
    module = 'IMPORT "util.akdl";\n'
    check(451, 'importada', module, expected='3', body='Psh >> Fcc_U();', files={'util.akdl': nome+'Int Fcc_U() :: ret 3; ::EFcc\n'})
    check(451, 'por-import-lib', 'IMPORT_LIB "util.akdl";\n', expected='3', body='Psh >> Fcc_U();', files={'util.akdl': 'LIB UTIL ::\n'+nome+'Int Fcc_U() :: ret 3; ::EFcc\n::ELIB\n'})
    check(451, 'mesmo-atributo-em-dois-arquivos', module+nome.replace('Nome', 'Outra'), files={'util.akdl': nome})
    check(451, 'atributo-de-tipo-importado', module+'CLASS P :: PUBLIC E $VR_E; ::ECLASS', files={'util.akdl': 'STRUCT E :: Int $VR_X; ::ESTRUCT\n'})
    for key, text in [('definition', 'DEFINITION Nome = Int;\n'), ('enum', 'ENUM Nome :: N ::EENUM\n'), ('valor-de-enum', 'ENUM Outro :: Nome ::EENUM\n'), ('struct', 'STRUCT Nome :: Int $VR_X; ::ESTRUCT\n'),
                      ('live-struct', 'LIVE STRUCT Nome :: Int $VR_X; ::ESTRUCT\n'), ('class', nome), ('fback', 'FBACK Int Nome();\n')]:
        check(451, 'repetida-com-'+key, module+nome, at(2, twice+'util.akdl:1 e case.akdl:2'), files={'util.akdl': text})
        if key != 'class':
            check(451, 'modulo-anterior-a-'+key, module+text, twice+'util.akdl:1 e case.akdl:2', files={'util.akdl': nome})
    check(451, 'repetida-entre-modulos', 'IMPORT "a.akdl";\nIMPORT "b.akdl";\n', at(1, twice+'a.akdl:1 e b.akdl:1', 'b.akdl'), files={'a.akdl': nome, 'b.akdl': nome})
    check(451, 'nao-importada-diretamente', module, 'linha 4: Nome esta em c.akdl; importe "c.akdl"', body='Nome $VR_N;', files={'util.akdl': 'IMPORT "c.akdl";\n', 'c.akdl': nome})
    check(451, 'texto-class-em-modulo-indireto', module+'Int Fcc_G(;) :: ::EFcc', 'erro: linha 2: tipo esperado (encontrado: ;)', files={'util.akdl': 'IMPORT "c.akdl";\n', 'c.akdl': 'VOID Fcc_C() :: Psh >> "CLASS"; ::EFcc\n'})
    check(451, 'variavel-de-classe-importada', module, body='Nome $VR_N;', files={'util.akdl': nome})
    check(451, 'erro-no-modulo', module, at(4, 'acesso negado a membro PRIVATE: Nome.$VR_Y'), body='Nome $VR_N=NEW Nome(); Psh >> $VR_N.$VR_Y;', files={'util.akdl': 'CLASS Nome ::\n PUBLIC Int $VR_X;\n PRIVATE Int $VR_Y;\n::ECLASS\n'})
    # The next file does not close the CLASS of this one.
    check(451, 'sem-fechamento-no-modulo', module, at(2, 'CLASS sem fechamento: Nome; esperado ::ECLASS', 'util.akdl'), files={'util.akdl': '\nCLASS Nome ::\n PUBLIC Int $VR_X;\n PUBLIC'})


if __name__ == '__main__':
    folder = Path(sys.argv[1])
    folder.mkdir()

    def save(group, name, source, files=None, **_):
        # The two at the limit of 8192 attributes would only repeat the same places.
        if not files and len(source) < 2000:
            (folder/f'{group}-{name}.akdl').write_text(source)
    register(save)
