# akdLang · POO-03: métodos, `this` e construtores

**Situação: contrato aprovado pelo responsável e implementado.** Parte da [POO-02](POO-02.md), que cria objetos só com atributos. Esta parte dá comportamento a eles e é a base da herança. Exemplo completo: [metodos.akdl](../examples/poo/metodos.akdl). Testes: [evidências](testes/poo-03.md).

> **Atualização:** a [POO-05](POO-05.md) implementou `EXTENDS` e `SUPER(...)`. A [POO-06](POO-06.md) implementou `VIRT`, `OVRD`, `ABSTRACT` e `FINAL`.

```akdl
CLASS Conta ::
    PUBLIC Str $VR_TITULAR;
    PUBLIC Double $VR_SALDO;

    PUBLIC Conta(Str $VR_NOME, Double $VR_INICIAL) ::
        this.$VR_TITULAR = $VR_NOME;
        this.$VR_SALDO = $VR_INICIAL;
    ::EFcc

    PUBLIC VOID Fcc_DEPOSITAR(Double $VR_VALOR) ::
        this.$VR_SALDO += $VR_VALOR;
    ::EFcc

    PUBLIC Double Fcc_DOBRO() ::
        ret this.$VR_SALDO * 2;
    ::EFcc
::ECLASS

Int Fcc_MAIN() ::
    Conta $VR_C = NEW Conta("Ana", 100);
    $VR_C.Fcc_DEPOSITAR(50);
    Psh >> $VR_C.$VR_TITULAR >> " " >> $VR_C.Fcc_DOBRO() \L;
    ret 0;
::EFcc
```

Saída esperada: `Ana 300`.

## Decisões aprovadas

| Nº | Questão | Decisão | Alternativa descartada |
|---|---|---|---|
| D1 | Escrita do método | Como uma função: prefixo `Fcc_` e fim em `::EFcc` | Prefixo e fechamento próprios |
| D2 | Escrita do construtor | O nome da classe, sem tipo de retorno: `PUBLIC Conta(...)` | Palavra `CONSTRUCTOR(...)` |
| D3 | Objeto atual | `this`, em minúsculas | `THIS`, como as outras palavras |
| D4 | Atributo dentro do método | Sempre `this.$VR_SALDO` | Aceitar também só `$VR_SALDO` |
| D5 | Quantidade de construtores | No máximo um por classe | Vários, escolhidos pelos argumentos |
| D6 | Classe sem atributos | Aceita, se tiver método ou construtor | Continuar exigindo um atributo |
| D7 | Método sem `VIRT` | Escolhido na compilação, pelo tipo da variável | Todo método ser virtual |

- **D1.** Quem conhece funções já conhece métodos, e as regras de parâmetros, `REF`, `FBACK` e `ret` são as mesmas.
- **D2.** Com herança, `SUPER(...)` chamaria o construtor da classe base sem repetir o nome dela.
- **D3.** `this` já aparece nas mensagens e testes desde a POO-01. Não quebra programas: um nome de tipo já precisa começar com maiúscula.
- **D4.** Com a forma curta, criar um atributo na classe poderia mudar o sentido de um método que usa uma variável local de mesmo nome.
- **D5.** As funções da akdLang também não têm sobrecarga. Permitir depois não quebra programas.
- **D6.** Uma classe abstrata pode ter só métodos.
- **D7.** É o que dá sentido a `VIRT` na herança. Um método comum não paga o custo da tabela.

## Sintaxe

```text
membro     = "PUBLIC" ( atributo | metodo | construtor )
metodo     = ( tipo | "VOID" ) Fcc_NOME "(" [ parametros ] ")" "::" instrucoes "::EFcc"
construtor = NomeDaClasse "(" [ parametros ] ")" "::" instrucoes "::EFcc"
objeto     = ( variavel | "this" ) { "." atributo }
chamada    = objeto "." Fcc_NOME "(" [ argumentos ] ")"
criacao    = "NEW" NomeDeClasse "(" [ argumentos ] ")"
```

1. Atributos, métodos e construtor vêm em qualquer ordem. Um método pode usar outro declarado depois, funções do programa e outras classes.
2. Desde a [POO-04](POO-04.md), atributos e métodos também aceitam `PRIVATE` e `PROTECTED`. Construtores exigem `PUBLIC`.
3. O nome do método não se repete na mesma classe. Pode ser igual ao de outra classe, de uma função do programa ou de uma função de biblioteca. `Fcc_MAIN` não é aceito como método.
4. Dentro de um método, `Fcc_X()` chama a função do programa e `this.Fcc_X()` chama o método.
5. A chamada parte de uma variável ou de `this`. `NEW Conta("Ana", 0).Fcc_DOBRO()` e `$VR_A.Fcc_F().Fcc_G()` são rejeitados, como já ocorre com atributos.
6. O nome da classe nos tipos dos parâmetros e do retorno pode ser o da própria classe ou o de uma classe declarada depois.

## Semântica

### Métodos

- O método recebe a referência ao objeto. Alterar `this.$VR_X` altera o objeto de quem chamou.
- Parâmetros, conversões, `REF`, arrays, `FBACK`, retorno e recursão seguem as regras das funções, inclusive a exigência de `ret` em todos os caminhos nos tipos em que ela já existe.
- Uma chamada vale em expressão ou como instrução. Um método `VOID` só vale como instrução.
- O objeto é avaliado e verificado **antes** dos argumentos. Chamar método de `NULL` encerra o programa com código 2 e a linha do fonte, mesmo que o método não use `this`.
- Se um argumento ou o próprio método trocar a variável, a chamada continua no objeto original.

### `this`

- Existe em métodos e no construtor, com o tipo da classe. Nunca é `NULL`.
- Pode ser lido, comparado, guardado, retornado e passado como argumento.
- Não pode receber valor nem ser passado com `REF`. Os atributos podem: `REF this.$VR_SALDO`.

### Construtor

- `NEW` cria o objeto com os padrões da POO-02, executa o construtor e entrega a referência.
- Sem construtor declarado, vale `NEW Conta()`, como hoje. Com construtor, os argumentos precisam corresponder aos parâmetros dele.
- Não tem tipo de retorno. Aceita `ret;` para terminar antes, mas não `ret` com valor.
- Só `NEW` o executa. `Conta(...)` e `this.Conta(...)` são rejeitados.
- `this` pode sair do construtor antes do fim. Quem o recebe vê os atributos como estiverem naquele momento.
- `NEW Conta("Ana", 0);` como instrução continua rejeitado.

### Memória

O objeto de uma chamada em andamento é preservado pelo coletor, mesmo que nenhuma variável o indique mais. O mesmo vale para o objeto em construção.

## Erros

| Uso | Mensagem de referência |
|---|---|
| Método que não existe | `metodo inexistente em Conta: Fcc_X` |
| Método repetido | `metodo de CLASS repetido: Fcc_X` |
| Segundo construtor | `CLASS aceita um so construtor: Conta` |
| Método ou construtor sem `PUBLIC` | `metodo de CLASS exige PUBLIC: Fcc_X` |
| `Fcc_MAIN` na classe | `Fcc_MAIN nao pode ser metodo de CLASS` |
| `this` fora de método e construtor | `this apenas em metodo ou construtor de CLASS` |
| `this = ...` ou `REF this` | `this nao pode ser alterado` |
| Tipo antes do construtor, ou `ret` com valor nele | `construtor de CLASS nao tem retorno: Conta` |
| Quantidade ou tipo de argumentos | As mensagens das funções |
| Chamada sobre `NEW` ou sobre outro retorno | `chamada de metodo requer variavel ou this` |
| Método como argumento `FBACK` | `metodo nao pode ser passado como FBACK: Fcc_X` |
| Método sobre valor que não é objeto: `$VR_N.Fcc_X()` com `Int` | `chamada de metodo requer objeto de CLASS, recebido Int` |
| `this.Conta(...)` ou `Conta(...)` | `nome de CLASS nao e um valor: Conta; use NEW para criar o objeto` |
| Classe vazia | `CLASS exige ao menos um atributo, metodo ou construtor` |
| `This` ou `THIS` | `grafia invalida: THIS; use this` |
| Execução: método de `NULL` | `chamada de metodo em objeto NULL: Fcc_X` |

As mensagens informam arquivo e linha e existem nos sete idiomas, de C267 a C279 e R507. As de quantidade e tipo de argumentos continuam a mostrar só a linha no arquivo principal, como nas funções. Saíram as que recusavam método, construtor e argumentos de `NEW` (C253, C254 e C264) e as de `PUBLIC` fora de lugar e de classe vazia (C244 e C256), que só citavam atributos. Os números não são reutilizados.

`THIS` só é apontado como grafia inválida onde o programa já estaria errado. Um programa com `DEFINITION THIS = Int;` continua válido.

## Implementação

- **Chamada:** `this` é o primeiro argumento, em uma palavra, com a convenção das funções. O endereço é fixo na compilação, sem tabela.
- **Layout e descritor:** sem mudança. A tabela de métodos entra com `VIRT`.
- **Callbacks numéricos:** um método chamado dentro de um callback mantém as marcas de underflow, como uma função.
- **Editor e depurador:** sugestões e navegação de métodos, assinatura na chamada, realce de `this` e snippets. O depurador mostra `Conta.Fcc_DEPOSITAR`.
- **Binários:** um programa sem método nem construtor gera o mesmo código de antes.

## Critérios de aceite

| Nº | Critério | Verificação |
|---:|---|---|
| 1 | Métodos | Cada tipo de parâmetro e de retorno, `VOID`, recursão e chamada a método declarado depois |
| 2 | `this` | Leitura, escrita, identidade, retorno, argumento e as recusas |
| 3 | Isolamento | O mesmo método em dois objetos altera só o objeto da chamada |
| 4 | Construtor | Com e sem parâmetros, ausente, `ret;`, padrões dos atributos e criação de outros objetos dentro dele |
| 5 | Nomes | Mesmo nome em duas classes, em função do programa e em biblioteca |
| 6 | Referência nula | Variável e meio do caminho, e verificação antes dos argumentos |
| 7 | Ordem de avaliação | Argumento e método que trocam a variável do objeto |
| 8 | Coletor | Normal e com `AKDLANG_GC_STRESS=1`: objeto só alcançado por `this` e objeto em construção |
| 9 | Underflow | Método chamado em callback numérico |
| 10 | `IMPORT` | Métodos e construtor de classe de outro arquivo |
| 11 | Preservação | Funções, `STRUCT`, `LIVE STRUCT` e classes da POO-02 sem mudança |

Os casos da POO-01 e da POO-02 que esperam a recusa de método, construtor, `this`, classe sem atributos ou argumentos de `NEW` mudam de resultado. Cada um mantém o ID e recebe justificativa nas evidências.

## Fora desta parte

- **Herança, na entrega seguinte:** `EXTENDS`, `SUPER`, `VIRT`, `OVRD`, `FINAL`, abstratos e tabela de métodos. As palavras serão `VIRT` e `OVRD`, no lugar de `VIRTUAL` e `OVERRIDE`, que as mensagens atuais ainda citam.
- `PRIVATE`, `PROTECTED`, `STATIC`, sobrecarga, valor padrão de parâmetro, destrutor, chamadas encadeadas e método como `FBACK`.

## Reproduzir

```bash
./build.sh
python3 qa/suite.py --seed 20261215   # grupos CLASS466 a CLASS475
python3 qa/test-memory.py             # metodo_*
./testar-memoria-sanitizada.sh
./testar-ferramentas.sh               # editor
python3 qa/test-idiomas.py ./akdlangc
```
