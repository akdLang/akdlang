# akdLang · POO-05: herança simples

**Situação: contrato aprovado pelo responsável e implementado.** Parte da [POO-03](POO-03.md), que deu métodos, `this` e construtor às classes. A [POO-04](POO-04.md) define a visibilidade dos membros. Exemplo completo: [heranca.akdl](../examples/poo/heranca.akdl). Testes: [evidências](testes/poo-05.md).

> **Atualização:** a [POO-06](POO-06.md) implementou `VIRT`, `OVRD`, `ABSTRACT`, `FINAL` e `SUPER.Fcc_X()`. Um método `VIRT` ou `ABSTRACT` herdado pode ser substituído com `OVRD`. O que este documento diz sobre a recusa dessas palavras vale para a versão da POO-05.

A herança vem em duas entregas. Esta traz `EXTENDS`, `SUPER(...)` e a compatibilidade entre ancestral e derivado. A seguinte, POO-06, traz `VIRT`, `OVRD`, `FINAL`, classes e métodos abstratos e o despacho dinâmico.

```akdl
CLASS Pessoa ::
    PUBLIC Str $VR_NOME;

    PUBLIC Pessoa(Str $VR_N) ::
        this.$VR_NOME = $VR_N;
    ::EFcc

    PUBLIC VOID Fcc_SAUDAR() ::
        Psh >> "Oi, " >> this.$VR_NOME \L;
    ::EFcc
::ECLASS

CLASS Aluno EXTENDS Pessoa ::
    PUBLIC Str $VR_CURSO;

    PUBLIC Aluno(Str $VR_N, Str $VR_C) ::
        SUPER($VR_N);
        this.$VR_CURSO = $VR_C;
    ::EFcc
::ECLASS

VOID Fcc_RECEBER(Pessoa $VR_P) ::
    $VR_P.Fcc_SAUDAR();
::EFcc

Int Fcc_MAIN() ::
    Aluno $VR_A = NEW Aluno("Ana", "Fisica");
    Fcc_RECEBER($VR_A);
    Psh >> $VR_A.$VR_NOME >> " " >> $VR_A.$VR_CURSO \L;
    ret 0;
::EFcc
```

Saída esperada: `Oi, Ana` e `Ana Fisica`.

## Decisões aprovadas

| Nº | Questão | Decisão | Alternativa descartada |
|---|---|---|---|
| D1 | Ordem das classes | A classe base é declarada antes da derivada | Qualquer ordem |
| D2 | Compatibilidade | Derivado serve onde se espera um ancestral, sem escrever nada. O contrário é recusado | Conversão de volta, verificada na execução |
| D3 | `REF` | Exige exatamente a mesma classe | Aceitar também derivados |
| D4 | Membro com o mesmo nome de um herdado | Recusado, em atributo e em método | O da derivada esconder o herdado |
| D5 | Construtor da base | `SUPER(...)`, como primeira instrução do construtor | Aceitar em qualquer ponto |
| D6 | `SUPER` omitido | Aceito quando nenhum argumento é necessário: a base é iniciada mesmo assim | Exigir `SUPER()` sempre |
| D7 | Palavras `EXTENDS` e `SUPER` | Reconhecidas só no lugar delas, sem reservar | Reservar, como `NEW` |

- **D1.** Impede ciclos e deixa a posição de cada atributo conhecida de imediato. Só vale para `EXTENDS`: o tipo de um atributo ou parâmetro continua podendo ser uma classe posterior.
- **D2.** É seguro porque todo `Aluno` tem o que uma `Pessoa` tem. A volta pode falhar durante a execução e precisa de uma forma própria de perguntar a classe do objeto. Pode vir depois sem quebrar programas.
- **D3.** Com `REF Pessoa`, a função poderia guardar uma `Pessoa` na variável `Aluno` de quem chamou.
- **D4.** Com a escolha pelo tipo da variável (D7 da POO-03), esconder um método faria o mesmo objeto responder de dois jeitos. Na POO-06, `OVRD` abre a exceção de forma explícita. Aceitar depois não quebra programas, e recusar depois quebraria.
- **D5.** Garante que a parte da base está pronta antes do código da derivada.
- **D6.** Evita repetir `SUPER();` sem perder a garantia da D5. Quando a base exige argumentos, a falta de `SUPER(...)` é erro.
- **D7.** Hoje `EXTENDS` e `SUPER` podem ser nomes de tipos do programa. Eles só têm sentido novo em posições que já são erro, então nenhum programa válido muda.

## Sintaxe

```text
classe   = "CLASS" NomeDaClasse [ "EXTENDS" NomeDaBase ] "::" { membro } "::ECLASS"
iniciar  = "SUPER" "(" [ argumentos ] ")" ";"
```

1. Uma classe tem no máximo uma base. A base pode ter a sua própria base, sem limite de níveis além do limite de atributos.
2. A base é uma `CLASS`, ou um alias dela, declarada antes no mesmo arquivo ou em um arquivo importado diretamente. As bases da base não precisam ser importadas.
3. Uma classe derivada pode não acrescentar nada: `CLASS Visitante EXTENDS Pessoa :: ::ECLASS` é aceita se a base não exigir argumentos no construtor.
4. O limite de 8.192 valores por classe conta também os herdados.

## Semântica

### Membros herdados

- O objeto derivado tem todos os atributos da base, com os mesmos padrões, e os próprios. O acesso é igual: `$VR_A.$VR_NOME` e `this.$VR_NOME`.
- Os métodos da base podem ser chamados no objeto derivado e, dentro da classe derivada, com `this.Fcc_SAUDAR()`.
- Dentro de um método herdado, `this` tem o tipo da classe que o declarou, e a referência é a do mesmo objeto.
- Por causa da D4, um nome tem um só significado em toda a linha de herança. Duas classes derivadas da mesma base podem usar o mesmo nome entre si.
- O construtor não é herdado.

### Compatibilidade

| Onde | `Aluno` no lugar de `Pessoa` |
|---|---|
| Declaração, atribuição e atributo | Aceito |
| Argumento comum, `ret` e argumento de `NEW` ou `SUPER` | Aceito |
| `==` e `!=` | Aceito nos dois sentidos, se uma classe for ancestral da outra |
| `REF` | Recusado (D3) |
| Tipos na assinatura de `FBACK` | Precisam ser iguais, como hoje |
| Atributo ou campo `STRUCT`, `LIVE STRUCT` e outros tipos | Sem mudança |

- A conversão não cria nem copia objeto. As duas variáveis indicam o mesmo, e `==` confirma.
- Pela variável `Pessoa` só se alcançam os membros de `Pessoa`, mesmo que o objeto seja um `Aluno`.
- Classes irmãs são incompatíveis entre si, inclusive em `==`.

### Construção

`NEW Aluno(...)` cria o objeto inteiro, com os padrões de todos os atributos, e depois:

1. avalia os argumentos de `NEW` e entra no construtor de `Aluno`;
2. executa `SUPER(...)`: avalia os argumentos dele e executa o construtor da base, que antes inicia a base dela;
3. executa o restante do construtor de `Aluno`.

| Base | Derivada | Resultado |
|---|---|---|
| Sem construtor, ou com construtor sem parâmetros | Sem construtor | A base é iniciada, e vale `NEW Aluno()` |
| Sem construtor, ou com construtor sem parâmetros | Com construtor | `SUPER();` é opcional |
| Construtor com parâmetros | Com construtor | `SUPER(...)` é obrigatório |
| Construtor com parâmetros | Sem construtor | Erro na declaração da derivada |

- "Sem construtor" considera a linha inteira: se a base não declara construtor, vale o que a base dela exigir.
- `SUPER(...)` só aparece uma vez, e só em construtor de classe com `EXTENDS`.
- Os argumentos de `SUPER` podem usar os parâmetros e `this`, cujos atributos ainda têm os valores padrão.
- `ret;` no construtor da base termina só a parte dela. A derivada continua.

### Memória

O coletor vê as referências herdadas e as próprias, qualquer que seja o tipo da variável que indica o objeto. Ciclos entre ancestral e derivado são recolhidos.

## Erros

| Uso | Mensagem de referência |
|---|---|
| Base que não é classe, ou não existe | `EXTENDS requer uma CLASS, recebido Int` |
| Base declarada depois, ou a própria classe | `CLASS base precisa ser declarada antes: Pessoa` |
| Mais de uma base: `EXTENDS A, B` | `CLASS aceita uma so base: Aluno` |
| Atributo com nome herdado | `atributo ja existe na base Pessoa: $VR_NOME` |
| Método com nome herdado | `metodo ja existe na base Pessoa: Fcc_SAUDAR` |
| `SUPER(...)` fora de construtor, ou em classe sem base | `SUPER apenas em construtor de CLASS com EXTENDS` |
| `SUPER(...)` depois de outra instrução, ou repetido | `SUPER precisa ser a primeira instrucao do construtor` |
| Falta `SUPER(...)`, ou falta o construtor | `construtor da base Pessoa exige argumentos: use SUPER(...) no construtor de Aluno` |
| `EXTENDS` em outro lugar | `EXTENDS apenas depois do nome de uma CLASS` |
| `SUPER.Fcc_X()` | `SUPER ainda nao e aceito nesta versao` |
| `Aluno $VR_A = $VR_P;`, com `$VR_P` do tipo `Pessoa` | `tipos incompativeis: esperado Aluno, recebido Pessoa` |
| `Super`, `super` ou `Extends` | `grafia invalida: super; use SUPER` |
| `VIRT`, `OVRD`, `FINAL` e `ABSTRACT` | `VIRT ainda nao e aceito nesta versao` |
| Quantidade ou tipo dos argumentos de `SUPER` | As mensagens das funções |

As mensagens novas informam arquivo e linha, existem nos sete idiomas e usam os números C280 a C288. Como hoje, uma palavra só é apontada como grafia inválida, ou ainda não aceita, onde o programa já estaria errado.

## Implementação

- **Disposição:** a [aprovada na POO-01](POO-01.md#disposição-dos-objetos). O bloco da base vem primeiro, então o endereço do objeto serve sem ajuste para qualquer ancestral. As marcas de underflow ficam em cada bloco.
- **Chamadas:** endereço fixo na compilação. Um método herdado não é copiado.
- **Descritor:** tamanho e referências do objeto inteiro. O runtime não mudou: como ele calcula o tamanho para um só bloco, um objeto derivado pode reservar até 8 bytes a mais. Classe base e tabela de métodos só entram na POO-06, antes dele, sem mover o resto.
- **Editor e depurador:** membros herdados nas sugestões, na navegação e na assinatura, inclusive de `SUPER(`, realce das palavras novas e snippet. O depurador mostra a classe que declarou o método: `Pessoa.Fcc_SAUDAR`.
- **Binários:** um programa sem `EXTENDS` gera o mesmo arquivo de antes, byte a byte.
- **Pendências da POO-03 incluídas:** a mensagem de uma classe chamada `This` ou `THIS` usada antes da declaração e a frase das evidências sobre a numeração das fichas.

## Critérios de aceite

| Nº | Critério | Verificação |
|---:|---|---|
| 1 | Atributos herdados | Cada tipo, com seu padrão, em dois ou mais níveis, com blocos cujo número de palavras é e não é múltiplo de 8 |
| 2 | Métodos herdados | Chamada por variável e por `this`, em vários níveis, com parâmetros e retornos de cada tipo |
| 3 | Compatibilidade | Cada posição da tabela, aceita e recusada, ancestral distante e classes irmãs |
| 4 | Identidade | O mesmo objeto por variáveis dos dois tipos, sem cópia, com alteração vista pelas duas |
| 5 | Construção | Cada linha da tabela, a ordem de execução em três níveis e `ret;` na base |
| 6 | Nomes | Recusa de nome herdado e mesmo nome em classes irmãs, funções e bibliotecas |
| 7 | Isolamento | Objetos da base, da derivada e de classes irmãs não se alteram |
| 8 | Coletor | Normal e com `AKDLANG_GC_STRESS=1`: referência só na parte da base, só na derivada, objeto guardado como ancestral, ciclos e limite |
| 9 | Underflow | Marcas de atributos da base e da derivada em callback numérico |
| 10 | `IMPORT` | Base em outro arquivo, base da base não importada e importação ausente |
| 11 | Recusas | Todas as mensagens da tabela, com arquivo e linha, nos sete idiomas |
| 12 | Preservação | Programas sem `EXTENDS` sem mudança, e tipos chamados `EXTENDS` e `SUPER` ainda aceitos |

O caso da POO-01 que espera a recusa de `EXTENDS` muda de resultado. Ele mantém o ID e recebe justificativa nas evidências.

## Fora desta parte

- **POO-06:** `VIRT`, `OVRD`, `FINAL`, `SUPER.Fcc_X()`, classes e métodos abstratos, tabela de métodos e despacho dinâmico.
- [POO-04](POO-04.md) implementa `PRIVATE` e `PROTECTED`.
- Herança múltipla, interfaces, `VIRTUAL` e `OVERRIDE` por extenso, conversão de ancestral para derivado, pergunta da classe de um objeto e herança em `STRUCT` ou `LIVE STRUCT`.

## Reproduzir

```bash
./build.sh
python3 qa/suite.py --seed 20261215   # grupos CLASS480 a CLASS490
python3 qa/test-memory.py             # heranca_*
./testar-memoria-sanitizada.sh
./testar-ferramentas.sh               # editor
python3 qa/test-idiomas.py ./akdlangc
```
