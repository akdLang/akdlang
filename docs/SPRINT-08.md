# akdLang · Sprint 08 · IMPORT, LIB e IMPORT_LIB

| Comando | Responsabilidade |
|---|---|
| [`IMPORT`](#import) | Importar arquivos de código-fonte `.akdl` |
| [`IMPORT_LIB`](#lib-e-import_lib) | Importar uma biblioteca escrita em akdLang (`.akdl`) ou [compilada](#bibliotecas-compiladas) (`.so`) |
| [`LIB`](#lib-e-import_lib) | Declarar e implementar uma biblioteca |
| `CALL_LIB` | Disponibilizar uma biblioteca nativa, como AKMATH |

## IMPORT

`IMPORT` divide um programa em vários arquivos. O [exemplo executável](../examples/import.akdl) usa três. A [validação](testes/import.md) lista os casos por regra.

```akdl
// util.akdl
Int Fcc_DOBRAR(Int $VR_X) ::
    ret $VR_X * 2;
::EFcc
```

```akdl
// principal.akdl
IMPORT "util.akdl";

Int Fcc_MAIN () ::
    Psh >> Fcc_DOBRAR(4) \L;      // 8
    ret 0;
::EFcc
```

Compile só o arquivo principal: `./akdlangc principal.akdl -o principal`. O resultado é um executável único.

## Regras

- `IMPORT "caminho";` fica no topo do arquivo, junto com `CALL_LIB`, em qualquer ordem entre os dois.
- O caminho é relativo ao arquivo que faz o IMPORT. Caminho absoluto é erro.
- Cada arquivo entra uma vez só, mesmo importado por dois módulos ou por caminhos diferentes. A comparação usa o caminho canônico, que resolve `..` e links simbólicos.
- Importação circular é erro e mostra a cadeia: `importacao circular: a.akdl -> b.akdl -> a.akdl`.
- Um arquivo importado não pode ter `Fcc_MAIN`.
- Arquivo inexistente ou ilegível é erro na linha do IMPORT.

### O que atravessa

Funções, ENUM com seus valores, STRUCT, LIVE STRUCT, FBACK e DEFINITION. Não há declaração privada.

- **IMPORT não é transitivo.** Se A importa B e B importa C, A só usa os nomes de C se também importar C. A mensagem indica o caminho: `Fcc_X esta em c.akdl; importe "c.akdl"`. A pode receber e repassar um valor de um tipo de C sem escrever o nome do tipo.
- **`CALL_LIB` vale só no arquivo que o declara.** Assim, um IMPORT não muda o comportamento de um módulo. `Fcc_SOLVE`, por exemplo, depende das bibliotecas declaradas no arquivo.

### Nomes

- O programa tem um único espaço de nomes. Um nome repetido entre dois arquivos é erro, mesmo que um não importe o outro: `nome repetido entre modulos: Fcc_X em a.akdl:3 e b.akdl:7`.
- Se um nome importado coincide com um nome de biblioteca que o arquivo declarou em `CALL_LIB`, há erro na linha do IMPORT. Sem essa regra, a versão da biblioteca venceria em silêncio.
- `Fcc_LEN` de array não exige biblioteca. Como em um arquivo só, uma `Fcc_LEN` do programa, agora também a importada diretamente, tem prioridade.

## Mensagens

Os erros de compilação em um arquivo importado trazem o caminho antes da linha:

```text
akdLang: erro: /projeto/util.akdl: linha 3: variavel nao declarada: $VR_X (encontrado: $VR_X)
```

Os erros no arquivo principal não mudam. Com `--check` e `--check-all`, o registro `AKD_DIAG` de um arquivo importado ganha o campo `file`.

Na execução, `AKD_RUNTIME` indica o arquivo e a linha em que a operação falhou, inclusive dentro de callbacks de AKSOLVER e AKFLUX.

## Implementação

O compilador lê os arquivos, ordena cada um depois dos que ele importa e gera um código só. O runtime e a ABI não mudaram. Com mais de um arquivo, cada chamada ao runtime também registra o arquivo atual, o que acrescenta 20 bytes por chamada. Com um arquivo só, o executável é idêntico ao da versão anterior.

O compilador recusa gravar o executável sobre um arquivo importado.

## Fora desta entrega

- LIB/ELIB e IMPORT_LIB, que vieram na [entrega seguinte](#lib-e-import_lib), e interoperabilidade.
- **Depurador:** com `--debug`, a execução para só nas linhas do arquivo principal e passa direto pelos módulos.
- **Editor:** a validação ao vivo resolve IMPORT desde a [Sprint 09](SPRINT-09.md#import-no-editor).

## Compatibilidade

`IMPORT` passa a ser palavra reservada. Um programa que usava `IMPORT` como nome de DEFINITION, ENUM, valor de ENUM, STRUCT ou FBACK precisa trocar esse nome. Os demais programas válidos com um arquivo só não mudam.

## LIB e IMPORT_LIB

`LIB` cria uma biblioteca reutilizável, e `IMPORT_LIB` a disponibiliza para um arquivo. O [exemplo executável](../examples/biblioteca.akdl) usa uma. A [validação](testes/lib.md) lista os casos por regra.

```akdl
// financeiro.akdl
LIB FINANCEIRO ::

    Double Fcc_JUROS(Double $VR_CAPITAL, Double $VR_TAXA) ::
        ret $VR_CAPITAL * $VR_TAXA;
    ::EFcc

::ELIB
```

```akdl
// principal.akdl
IMPORT_LIB "financeiro.akdl";

Int Fcc_MAIN() ::
    Psh >> Fcc_JUROS(1000.0, 0.10) \L;      // 100
    ret 0;
::EFcc
```

### Regras da LIB

- Um arquivo tem no máximo uma `LIB NOME :: ... ::ELIB`. Antes dela, só `IMPORT`, `IMPORT_LIB`, `CALL_LIB` e comentários. Depois, só comentários.
- Dentro dela ficam as [declarações que atravessam no IMPORT](#o-que-atravessa), na mesma ordem de um arquivo comum. `Fcc_MAIN` não é permitida.
- O nome começa com letra maiúscula e não pode repetir o de outra LIB do programa nem o de uma biblioteca nativa. Ele não é um tipo, então não conflita com nomes de tipos.
- Uma LIB não é um programa. Ao compilar ou verificar o arquivo dela diretamente, o compilador confere todo o conteúdo e termina com o erro `LIB nao e um programa`.

### Regras do IMPORT_LIB

- Cada comando tem seu tipo de arquivo. `IMPORT` de um arquivo com LIB e `IMPORT_LIB` de um arquivo sem LIB são erros, e a mensagem indica o comando certo.
- As funções e os tipos são usados pelo nome, sem prefixo da biblioteca.
- Tudo que está dentro da LIB é público. O que ela importa não fica visível para quem a usa, então as partes internas podem ficar em outro arquivo.
- Caminho relativo, arquivo carregado uma vez só, importação circular, conflito com `CALL_LIB` e indicação de arquivo e linha nos erros seguem as [regras do IMPORT](#regras).

### Nomes repetidos entre bibliotecas

O programa tem um único espaço de nomes, que inclui as partes internas das bibliotecas. Duas bibliotecas com `Fcc_JUROS` não podem ser usadas no mesmo programa. O erro mostra os dois locais.

### Fora da entrega da LIB

- Bibliotecas compiladas, que vieram na [entrega seguinte](#bibliotecas-compiladas).
- Chamada com o nome da biblioteca e biblioteca akdLang pré-compilada. A distribuição é pelo código-fonte.
- Editor e depurador, com os mesmos limites do [IMPORT](#fora-desta-entrega).

### Compatibilidade da LIB

`LIB`, `ELIB` e `IMPORT_LIB` passam a ser palavras reservadas. Um programa que usava uma delas como nome de DEFINITION, ENUM, valor de ENUM, STRUCT ou FBACK precisa trocar esse nome. Os demais programas válidos não mudam.

## Bibliotecas compiladas

`IMPORT_LIB` também importa uma biblioteca `.so` com funções em convenção C. Uma `LIB` declara as funções dela, e os programas usam essa `LIB` como qualquer outra. O [exemplo executável](../examples/nativa.akdl) tem os três arquivos. A [validação](testes/nativa.md) lista os casos por regra.

```c
/* financeiro.c: cc -shared -fPIC financeiro.c -o libfinanceiro.so */
double juros(double capital, double taxa) { return capital * taxa; }
```

```akdl
// financeiro.akdl
IMPORT_LIB "libfinanceiro.so";

LIB FINANCEIRO ::
    Double Fcc_JUROS(Double $VR_CAPITAL, Double $VR_TAXA) = "juros";
::ELIB
```

```akdl
// principal.akdl
IMPORT_LIB "financeiro.akdl";

Int Fcc_MAIN() ::
    Psh >> Fcc_JUROS(1000.0, 0.10) \L;      // 100
    ret 0;
::EFcc
```

### Declaração

- `= "nome";` ocupa o lugar do corpo e indica o nome da função em C. A mesma LIB pode ter funções comuns.
- `IMPORT_LIB` de `.so` e funções com `= "nome"` só valem em arquivo com LIB. O caminho é relativo ao arquivo que importa, e o nome termina em `.so` ou em `.so` com versão, como `libx.so.1`.
- A função declarada é uma função comum para o resto do programa. Ela pode ser passada como FBACK e usada por AKSOLVER e AKFLUX. Nesses métodos, um underflow dentro da biblioteca conta como underflow da amostra.

| akdLang | C | Parâmetro | Retorno |
|---|---|---|---|
| `Int` | `int64_t` | Sim | Sim |
| `Double` | `double` | Sim | Sim |
| `Bool` | `bool` | Sim | Sim |
| `Byte` | `uint8_t` | Sim | Sim |
| `Str` | `const char*` | Sim, só leitura | Sim, copiado |
| `VOID` | `void` | – | Sim |

Os demais tipos, inclusive `REF`, arrays e FBACK, são erro de compilação.

### Protótipo C

Desde a [Sprint 09](SPRINT-09.md#int-do-c-em-import_lib), o nome pode vir com o protótipo, copiado do cabeçalho da biblioteca:

```akdl
Int Fcc_SOMA(Int $VR_A, Int $VR_B) = "int soma(int a, int b)";
```

| Protótipo | Declaração |
|---|---|
| `int`, `int32_t`, `int64_t`, `long` | `Int` |
| `double` | `Double` |
| `bool`, `_Bool` | `Bool` |
| `unsigned char`, `uint8_t` | `Byte` |
| `const char *` | `Str` |
| `void` | `VOID`, só no retorno |

- O compilador confere os tipos e a quantidade de parâmetros com a declaração em akdLang.
- Um valor que não cabe no `int` de 32 bits termina o programa antes da chamada.
- Os demais tipos do C são erro de compilação.

### Memória

- A biblioteca não pode alterar um `Str` recebido nem guardar o ponteiro depois de retornar.
- O `Str` devolvido é copiado na hora. A akdLang não libera o original, que continua sob responsabilidade da biblioteca.
- `NULL` no retorno de `Str` termina o programa com erro. Um `Str` sem valor chega ao C como texto vazio.

### Conferência na compilação

O compilador lê a `.so` sem executá-la. São erros, com arquivo e linha: biblioteca inexistente, inválida ou sem funções para Linux x86-64, função ausente, a mesma função em duas bibliotecas importadas pela LIB e bibliotecas diferentes com o mesmo nome de arquivo.

### Carregamento na execução

O programa procura cada biblioteca, pelo nome do arquivo, na pasta do executável. Se não houver, usa o caminho da compilação. Biblioteca não encontrada, dependência ausente ou função removida terminam o programa com erro antes de `Fcc_MAIN`.

Para distribuir, coloque a `.so` na mesma pasta do executável.

### Limites

- **A assinatura não é conferida com a `.so`**, que não informa os tipos. Uma declaração diferente do C dá resultado errado ou derruba o programa.
- **`int` do C tem 32 bits, e `Int`, 64.** Só com o nome, uma função que devolve `int` negativo é lida como um número positivo grande. Declare-a com o [protótipo C](#protótipo-c).
- **Uma falha dentro da biblioteca derruba o programa**, sem indicar a linha.
- C++ participa com `extern "C"` e sem deixar exceções saírem da função.

### Executável

Só os programas que usam `.so` mudam de formato. Eles passam a usar o carregador dinâmico e a glibc do sistema. Com o binário versionado, isso exige glibc 2.35 ou mais nova. Os demais continuam estáticos e idênticos aos anteriores.

O runtime base não mudou. O carregamento está em `runtime_native.c`, que o inclui, e o compilador embute as duas versões.
