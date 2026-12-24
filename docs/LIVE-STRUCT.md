# akdLang · LIVE STRUCT · Contrato e desenho do coletor

**Ainda não implementada.** Este documento registra o que o responsável aprovou em 24/12/2026 e propõe o desenho do coletor. O runtime só muda depois da aprovação desse desenho. A [STRUCT](STRUCT.md) é entregue primeiro. Hoje o compilador apenas reserva a palavra `LIVE`.

## Situação

| Parte | Estado |
|---|---|
| [Finalidade](#finalidade) e [critérios de aceite](#critérios-de-aceite) | Recebidos do responsável em 24/12/2026 |
| [Regras](#regras) | Aprovadas, com duas aguardando confirmação |
| [Desenho do coletor](#desenho-do-coletor) | Proposto, aguarda aprovação |
| [Decisões em aberto](#decisões-em-aberto) | Aguardam resposta |

## Finalidade

Representar entidades com identidade própria, estado mutável e referências compartilhadas, sem que o programador manipule ponteiros. A linguagem continua procedural, sem orientação a objetos. A LIVE STRUCT é obrigatória na V1.

```akdl
LIVE STRUCT Particula ::
    Double $VR_X;
    Double $VR_Y;
    Double $VR_Z;
    Double $VR_MASSA;
::ESTRUCT
```

São usos previstos: simulações astronômicas, robótica, jogos, grafos, computação científica, automação industrial e monitoramento.

| Característica | STRUCT | LIVE STRUCT | REF |
|---|---|---|---|
| Representa uma estrutura | Sim | Sim | Não necessariamente |
| Semântica de valor | Sim | Não | Não |
| Referência compartilhada | Não | Sim | Sim |
| Identidade própria do objeto | Não compartilhada | Sim | Depende do objeto |
| Alteração indireta | Não por simples cópia | Sim | Sim |
| Manipulação de endereços brutos | Não | Não | Não |

REF referencia uma variável existente. A LIVE STRUCT estabelece o compartilhamento na declaração do tipo. **REF fica para outra entrega.**

## Regras

### Aprovadas

1. **Declaração.** `LIVE STRUCT Nome :: ... ::ESTRUCT`, com campos na forma da STRUCT.
2. **Atribuição.** Compartilha a referência. Uma alteração feita por uma variável aparece na outra.
3. **Funções.** Instâncias podem ser passadas a funções e retornadas por elas.
4. **NULL.** Uma LIVE STRUCT aceita `NULL`. Acessar um campo de `NULL` encerra o programa com mensagem de erro.
5. **Igualdade.** `==` compara a identidade: é verdadeiro quando os dois lados indicam a mesma instância, e não quando os campos são iguais.
6. **Próprio tipo.** Uma LIVE STRUCT pode ter campo do próprio tipo.
7. **Campo LIVE em STRUCT.** É permitido. Copiar a STRUCT compartilha a instância, e os demais campos são copiados por valor.
8. **Matrix e Vector.** São permitidos como campo só na LIVE STRUCT. Na STRUCT continuam rejeitados.
9. **Ciclos.** O coletor deve liberar ciclos abandonados. A primeira opção é evoluir o atual, sem criar outro só para a LIVE STRUCT.
10. **Sem vazamentos.** Significa recolher os objetos abandonados nos cenários controlados de teste. Não é uma garantia para qualquer programa, pois o coletor é [conservador nas raízes](#limites).

### Aguardam confirmação

A decisão anterior previa criar a instância com `NEW` e iniciar a variável em `NULL`. O responsável observou que `NEW` não fazia parte do planejamento, e a proposta original não o contém. As duas regras abaixo o substituem:

- **A declaração cria a instância.** `Particula $VR_A;` cria um objeto com o padrão de cada campo. `Particula $VR_B = $VR_A;` compartilha o objeto, sem criar outro. `Particula $VR_C = NULL;` não cria nenhum. Em um laço, a declaração sem valor cria um objeto a cada passagem.
- **Um campo LIVE começa em `NULL`.** Se ele criasse um objeto, um campo do próprio tipo repetiria a criação sem fim. O `NULL` também marca o fim de uma lista.

| | STRUCT | LIVE STRUCT |
|---|---|---|
| Atribuição | Copia os campos | Compartilha a instância |
| `==` | Só nos campos | Identidade |
| `NULL` | Não | Sim |
| Campo do próprio tipo | Não | Sim |
| Campo Matrix ou Vector | Não | Sim |

## Critérios de aceite

Os textos da segunda coluna são os da proposta do responsável. A terceira coluna é a verificação sugerida.

| Nº | Critério | Verificação sugerida |
|---:|---|---|
| 1 | Declaração e instanciação | Declaração, valores padrão, `NULL` explícito e rejeições na compilação |
| 2 | Acesso e alteração de campos | As operações de campo já cobertas na STRUCT, aplicadas a uma instância |
| 3 | Atribuição por referência compartilhada | Alteração visível pelas duas variáveis, nos dois sentidos |
| 4 | Passagem de instâncias para funções | Alteração feita na função visível em quem chamou |
| 5 | Retorno de instâncias por funções | Mesma identidade antes e depois da chamada |
| 6 | Isolamento entre instâncias distintas | Duas declarações e um laço, sem efeito de uma instância em outra |
| 7 | Integração com NULL | Variável, campo, parâmetro, retorno, comparação e erro de acesso |
| 8 | Integração com o Garbage Collector | Coleta normal e com `AKDLANG_GC_STRESS=1`, com Str, Matrix e Vector em campos |
| 9 | Referências aninhadas e circulares | Lista, instância que aponta para si, par, anel e ciclo por campo de STRUCT |
| 10 | Ausência de coleta prematura | Objeto alcançado só por campo, operando, argumento ou endereço interno |
| 11 | Ausência de vazamentos de memória nos testes essenciais | Contagem de objetos vivos após abandonar cada cenário |
| 12 | Preservação integral do comportamento de STRUCT | Os 133 casos da STRUCT sem alteração e o mesmo executável para programas sem LIVE STRUCT, fora o runtime |

**Situação: 0 de 12.** Campanhas extensivas de memória, estresse e desempenho ficam para a Beta.

### Exemplo de memória da proposta

A proposta compara dez cópias de uma estrutura com Matrix de 1.000 × 1.000, 80 MB, com uma instância compartilhada, 8 MB. É uma estimativa teórica, e a linguagem atual não a reproduz por dois motivos:

- Uma Matrix aceita no máximo 8.192 elementos, e o exemplo tem 1.000.000.
- Matrix já é compartilhada na atribuição, e a STRUCT não a aceita como campo. Portanto, as dez cópias não existiriam.

O ganho da LIVE STRUCT aparece em estruturas com muitos campos e no compartilhamento do estado. Ampliar o limite de Matrix seria outra entrega.

## Desenho do coletor

### Situação atual

O coletor marca e varre, não move objetos e roda só entre instruções. Ele procura endereços nas posições de 64 bits dos quadros ativos e marca os objetos encontrados. Não examina o conteúdo deles, pois hoje nenhum objeto guarda referência a outro. A LIVE STRUCT muda essa premissa.

### Objeto e descritor

Cada instância é um objeto do novo tipo `GC_LIVE`:

```text
[ descritor ][ palavra 0 ][ palavra 1 ] ... [ marcas de underflow ]
```

- As palavras seguem a mesma ordem da STRUCT, com as STRUCTs internas em sequência.
- O descritor é uma tabela fixa que o compilador grava no executável, uma por tipo: quantidade de palavras e posições que guardam referência. São referências os campos Str, Matrix, Vector e LIVE, inclusive os que estão em uma STRUCT interna.
- Com o descritor, um campo Int cujo valor coincide com um endereço não retém outro objeto.
- As marcas de underflow dos callbacks numéricos ocupam um bit por palavra, no fim do objeto.

### Marcação

1. As raízes continuam as mesmas: quadros ativos e entradas dos callbacks. Um endereço no interior de uma instância também a mantém viva, como já ocorre com Matrix. Isso protege `$VR_A.$VR_X = Fcc_F();` durante a chamada.
2. Ao marcar uma instância pela primeira vez, o coletor a põe em uma lista de trabalho.
3. Enquanto a lista não esvazia, ele retira uma instância e marca o que os campos de referência indicam.
4. A varredura libera o que não foi marcado.

Um ciclo abandonado não é alcançado no passo 1, portanto é liberado no passo 4 sem tratamento especial. Um ciclo em uso termina porque cada instância entra na lista uma única vez.

A lista usa um índice dentro da tabela de objetos que já existe. **Não há recursão nem alocação durante a coleta**, portanto uma lista encadeada longa não esgota a pilha. A tabela passa de 24 para 32 bytes por objeto.

### Quando coletar

Hoje a coleta ocorre após 256 alocações ou 1 MiB. Com muitas instâncias vivas, repetir a marcação completa a cada 256 alocações faz o custo crescer com o quadrado do tamanho da estrutura. A proposta é esperar o maior valor entre 256 e o número de instâncias LIVE que sobreviveram à última coleta. O critério de 1 MiB não muda. **Um programa sem LIVE STRUCT coleta nos mesmos momentos de hoje.**

### Medição do protótipo

Protótipo descartável sobre uma cópia de `runtime.c`, compilado com `gcc -O2`. Cada caso cria uma lista encadeada, mantida viva até o fim. Uma execução por caso, só para comparar ordens de grandeza.

| Instâncias | Limiar atual | Limiar proposto |
|---:|---:|---:|
| 100.000 | 2,32 s, 391 coletas | 0,05 s, 11 coletas |
| 300.000 | 27,04 s, 1.172 coletas | não medido |
| 1.000.000 | não medido | 3,02 s, 45 coletas |

O protótipo também recolheu um objeto que aponta para si, um par e um anel de 1.000 instâncias, manteve o par vivo por um endereço interno e liberou os objetos Str e Vector de uma instância abandonada. A lista de 1.000.000 passou com a pilha limitada a 256 KiB. ASan e UBSan não acusaram erro com 20.000 instâncias. O protótipo não inclui as marcas de underflow, o limite de memória nem o código gerado pelo compilador.

### Alternativas descartadas

| Alternativa | Motivo |
|---|---|
| Contagem de referências | Não libera ciclos sem um segundo coletor |
| Marcação recursiva | Uma lista longa esgota a pilha |
| Procurar endereços em todos os campos | Um Int ou Double poderia reter objetos abandonados |
| Coletor que move objetos | O código gerado guarda endereços nos quadros |

### Limites

- As raízes são conservadoras. Um número em um quadro ativo que coincida com um endereço retém o objeto, e tudo o que ele alcança.
- Uma variável mantém a instância até receber outro valor ou a função terminar, mesmo que não seja mais usada.
- A coleta depende de novas alocações. O programa pode terminar sem recolher os últimos objetos abandonados. Nesse caso, a limpeza final os libera.

### Mudanças previstas no runtime

- Tipo `GC_LIVE`, índice da lista de trabalho e limiar proporcional.
- Criação de instância com o padrão de cada campo, com limite próprio de memória.
- Erro ao acessar um campo de `NULL`, com código de saída 2 e linha do fonte, como os demais erros de execução.
- Leitura e gravação das marcas de underflow na instância.

O formato de Str, Matrix, Vector e dos números exatos não muda.

### Validação do coletor

Cada cenário abandona os objetos em uma função que já retornou ou com `NULL`, força a coleta com `AKDLANG_GC_STRESS=1` e confere os objetos vivos com `AKDLANG_GC_STATS=1`:

- instância que aponta para si, par e anel longo;
- ciclo com Str, Matrix e Vector em campos;
- ciclo que passa por um campo LIVE dentro de STRUCT;
- ciclo em uso preservado, inclusive por um endereço interno;
- lista longa com pilha reduzida;
- muitos ciclos criados e abandonados, com pico de memória limitado;
- os mesmos grupos no harness C, com ASan, UBSan e LeakSanitizer;
- programas sem LIVE STRUCT com a mesma quantidade de coletas de antes.

## Decisões em aberto

A coluna da direita é uma proposta, não uma regra aprovada.

| Questão | Proposta |
|---|---|
| Parâmetro e retorno | Compartilham a referência, como a atribuição. Os critérios 4 e 5 pedem a passagem e o retorno, sem dizer se compartilham |
| Campo Matrix ou Vector sem valor | Começa sem instância, e o uso falha como em uma variável |
| `!=` | Negação de `==`. Os dois valem com `NULL` |
| Nome de campo Matrix e Vector | Prefixo `$VT_`, como nas variáveis |
| Dimensões no campo, como `Matrix $VT_M[2][2];` | Rejeitadas. O campo recebe uma Matrix existente e compartilha a referência |
| Dois tipos LIVE que apontam um para o outro | Exige aceitar um tipo declarado depois. Sem isso, só há ciclos no próprio tipo |
| Campos File, Complex, BigInt e BigRat | Rejeitados nesta entrega |
| Memória LIVE simultânea | 64 MiB, como Str e Matrix |
| Mensagem do acesso a `NULL` | `acesso a campo de LIVE STRUCT NULL: $VR_X` |
