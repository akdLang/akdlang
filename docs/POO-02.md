# akdLang · POO-02: ciclo de vida dos objetos

**Situação: contrato aprovado pelo responsável e implementado.** Parte da [POO-01](POO-01.md), que só declara classes. Esta parte cria objetos, lê e escreve atributos e entrega a memória ao coletor. Exemplo completo: [objetos.akdl](../examples/oop/objetos.akdl). Testes: [evidências](tests/poo-02.md).

> **Atualização:** a [POO-03](POO-03.md) implementou métodos, `this` e construtores, que podem receber os argumentos de `NEW`. O que este documento diz sobre esses pontos vale para a versão da POO-02. A [POO-05](POO-05.md) implementou a herança: um objeto de uma classe derivada serve onde se espera uma ancestral.

```akdl
CLASS Pessoa ::
    PUBLIC Str $VR_NOME;
    PUBLIC Int $VR_IDADE;
::ECLASS

Int Fcc_MAIN() ::
    Pessoa $VR_A = NEW Pessoa();
    Pessoa $VR_B = $VR_A;
    $VR_B.$VR_IDADE = 30;
    Psh >> $VR_A.$VR_IDADE >> " " >> ($VR_A == $VR_B) \L;
    ret 0;
::EFcc
```

Saída esperada: `30 1`.

## Decisões aprovadas

| Nº | Questão | Decisão | Alternativa descartada |
|---|---|---|---|
| D1 | O que `Pessoa $VR_P;` faz | Começa em `NULL`. Só `NEW` cria objeto | Criar o objeto, como a `LIVE STRUCT` |
| D2 | `NEW` como palavra | Reservada, como `CLASS` | Reconhecida só antes de um nome, sem quebrar programas |
| D3 | Atributo cujo tipo é uma classe | Aceito em `CLASS`, inclusive o próprio tipo | Adiar |
| D4 | Objeto em parâmetro, retorno, `REF` e `FBACK` | Aceito, compartilhando a referência | Adiar: só variável local |

- **D1.** A `LIVE STRUCT` cria na declaração, por decisão anterior do responsável, e as duas passam a diferir. Com construtores, `Pessoa $VR_P;` não teria de onde tirar os argumentos. Com classes abstratas, não poderia criar nada.
- **D2.** **Incompatibilidade:** `ENUM E :: NEW ::EENUM`, `STRUCT NEW`, `DEFINITION NEW = Int;`, `FBACK` e `LIB` com esse nome compilavam e deixam de compilar. Nomes com prefixo, como `$VR_NEW` e `Fcc_NEW`, continuam válidos. A regra fica igual à das outras palavras, enquanto a V1 não saiu.
- **D3.** Sem isso não há objeto que aponte para outro, e o teste de ciclos no coletor fica impossível.
- **D4.** Sem isso, um objeto não sai da função que o criou, porque os métodos ainda não existem.

## Sintaxe

```text
criacao   = "NEW" NomeDeClasse "(" ")"
declara   = NomeDeClasse $VR_NOME [ "=" expressao ] ";"
acesso    = variavel { "." atributo }
```

1. `NEW Pessoa()` é uma expressão. Vale onde cabe um valor do tipo `Pessoa`: inicialização, atribuição, comparação, argumento e `ret`.
2. Os parênteses são obrigatórios e vazios. Argumentos ficam para os construtores.
3. O nome pode vir por `DEFINITION`, e a classe precisa ser visível no arquivo, por declaração ou `IMPORT`.
4. A variável usa o prefixo `$VR_`. Cada declaração tem um só nome, sem array e sem `CONST`, como na `LIVE STRUCT`.
5. O acesso parte de uma variável. `NEW Pessoa().$VR_IDADE`, `Fcc_F().$VR_IDADE` e `($VR_P).$VR_IDADE` são rejeitados.
6. `NEW Pessoa();` sozinho, como instrução, é rejeitado: o objeto seria perdido.

## Semântica

### Criação

- Cada execução de `NEW` cria um objeto distinto, inclusive em um laço.
- Os atributos começam no padrão do tipo: zero, `FALSE`, texto vazio, primeiro valor do `ENUM`, `STRUCT` com os padrões dela e `NULL` para `LIVE STRUCT` e para classe. `NEW` não cria os objetos dos atributos.
- Pela D1, uma declaração sem valor atribui `NULL` a cada passagem de um laço. Uma variável cuja declaração não foi executada também vale `NULL`.

### Atributos

- Um atributo aceita as mesmas operações de uma variável do seu tipo, como o campo da `LIVE STRUCT`: atribuição composta, `++`, `--`, `Scn`, `Psh`, comparação, `SWITCH` e `REF $VR_P.$VR_IDADE`.
- Um atributo `STRUCT` pertence ao objeto. Ler ou atribuir a `STRUCT` inteira copia.
- Em `$VR_A.$VR_X = expressao;`, o objeto de destino é escolhido **antes** de avaliar a expressão. Se ela trocar `$VR_A`, a escrita vai para o objeto antigo.

### Identidade e referências

- Atribuir compartilha o objeto, sem copiar. Não há operação de cópia nesta parte.
- `==` e `!=` comparam a identidade, nunca os atributos, e aceitam `NULL` nos dois lados.
- Dois lados de classes diferentes são erro de compilação, mesmo com atributos iguais. A herança poderá ampliar isso.
- `Psh`, `Scn`, condição, conversão, `SWITCH`, `<` e os demais operadores rejeitam o objeto inteiro.

### NULL

- `NULL` pode ser atribuído e comparado. Atribuir `NULL` a uma variável não afeta as outras referências.
- Ler ou escrever atributo de `NULL` encerra o programa com código 2 e a linha do fonte. Em um caminho com vários pontos, cada objeto é verificado, da esquerda para a direita.
- Em uma atribuição, a verificação ocorre antes de avaliar o lado direito.

### Memória

- O objeto vive enquanto for alcançável. Não há `DELETE` nem destrutor, e o momento da coleta não faz parte do contrato.
- O coletor é o mesmo da `LIVE STRUCT`. Ciclos abandonados são recolhidos e as [raízes conservadoras](LIVE-STRUCT.md#limites) continuam valendo.
- Objetos e instâncias de `LIVE STRUCT` dividem o mesmo limite: 64 MiB nesta entrega e, desde 2026-12-30, 1 GiB por padrão. Excedê-lo encerra o programa com código 2.

## Erros

| Uso | Mensagem de referência |
|---|---|
| Atribuir outro tipo ou outra classe | `tipos incompativeis: esperado Pessoa, recebido Curso` (já existe) |
| Atributo que não existe | `atributo inexistente em Pessoa: $VR_X` |
| Nome da classe como valor: `Psh >> Pessoa;`, `Pessoa()` | `nome de CLASS nao e um valor: Pessoa; use NEW para criar o objeto` |
| `DEFINITION` ou `FBACK` antes da classe que usa | `CLASS precisa ser declarada antes deste uso: Pessoa` |
| `Psh >> $VR_P;` | `Psh nao imprime objeto de CLASS: Pessoa` |
| `NEW Int()`, `NEW Aluno()` com `STRUCT`, `NEW Nada()` | `NEW requer uma CLASS, recebido Int` |
| `NEW Pessoa` sem parênteses | `NEW requer parenteses: NEW Pessoa()` |
| `NEW Pessoa("Ana")` | `argumentos de NEW ainda nao sao aceitos: Pessoa` |
| `NEW Pessoa();` como instrução | `objeto criado por NEW precisa ser guardado: Pessoa` |
| `NEW Pessoa().$VR_X` | `acesso a atributo requer variavel` |
| `new` ou `New` | `grafia invalida: new; use NEW` |
| Execução: atributo de `NULL` | `acesso a atributo de objeto NULL: $VR_X` |
| Execução: limite de memória | `limite de memoria de objetos excedido` |

As mensagens novas informam arquivo e linha, como na POO-01, existem nos sete idiomas (C258 a C266, R505 e R506) e no editor usam o AKD318. As que já existiam, como `tipos incompativeis`, continuam a mostrar só a linha quando o erro está no arquivo principal. A C242, que recusava a classe como tipo, saiu, e o número não volta a ser usado.

## Implementação

- **Disposição:** a [aprovada na POO-01](POO-01.md#disposição-dos-objetos), sem mudança. `Pessoa` ocupa 32 bytes.
- **Diferença para a `LIVE STRUCT`:** ela reserva 1 byte de marca por palavra, sem completar até 8. A classe completa, então o tamanho tem cálculo próprio em `runtime.c`. A marcação do coletor é a mesma, porque as posições das referências têm o mesmo formato.
- **Editor e depurador:** sugestões e navegação dos atributos, realce de `NEW` e um snippet. O depurador mostra a variável como `<referencia>` ou `<nulo>`, como na `LIVE STRUCT`.
- **Descritor:** só o tamanho e as referências. Classe base, nome e tabela de métodos entram antes dele quando houver uso, sem mover o que já existe.
- **Binários:** um programa que declara a classe e não cria objetos nem usa variáveis dela gera o mesmo código com ou sem a classe.

## Critérios de aceite

| Nº | Critério | Verificação |
|---:|---|---|
| 1 | Instanciação | Todos os tipos de atributo com seu padrão, `NEW` em cada posição aceita e em laço |
| 2 | Leitura e escrita | Operações por tipo de atributo, `STRUCT` interna e caminho com vários pontos |
| 3 | Isolamento | Mudar um objeto não altera outro da mesma classe, inclusive texto e `STRUCT` |
| 4 | Identidade | Compartilhamento nos dois sentidos, `==` e `!=`, objetos iguais em conteúdo e distintos |
| 5 | Referências nulas | Variável, atributo, meio do caminho, leitura, escrita e ordem da verificação |
| 6 | Tipos incompatíveis | Outra classe, `STRUCT`, `LIVE STRUCT`, número, texto e usos do objeto inteiro |
| 7 | Coletor | Normal e com `AKDLANG_GC_STRESS=1`: objeto em uso preservado, abandonado recolhido, ciclos (D3) e limite |
| 8 | Underflow | Marca de cada atributo em callback numérico, também nas classes cujo número de palavras não é múltiplo de 8 |
| 9 | `IMPORT` | Classe de outro arquivo, com e sem importação direta |
| 10 | Preservação | `STRUCT`, `LIVE STRUCT` e programas sem `CLASS` sem mudança |

Os casos da POO-01 que esperavam `NEW ainda nao e aceito` ou a recusa da classe como tipo mudaram de resultado, com o ID preservado. A lista e a justificativa de cada um estão nas [evidências](tests/poo-02.md).

## Fora desta parte

Métodos, `this`, construtores, herança e encapsulamento. Também ficam recusados: atributo de classe em `STRUCT` ou `LIVE STRUCT`, array de objetos, `CONST` de objeto, cópia de objeto e `Matrix` ou `Vector` como atributo.

## Reproduzir

```bash
./build.sh
python3 qa/suite.py --seed 20261215   # grupos CLASS448 a CLASS461
python3 qa/test-memory.py             # objeto_*
./testar-memoria-sanitizada.sh
./testar-ferramentas.sh               # editor
python3 qa/test-idiomas.py ./akdlangc
```
