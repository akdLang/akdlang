# akdLang · POO-06: polimorfismo

**Situação: contrato aprovado pelo responsável e implementado.** Parte da [POO-05](POO-05.md), que deu `EXTENDS`, `SUPER(...)` e a compatibilidade entre ancestral e derivada. Encerra a Sprint 2. A [POO-04](POO-04.md) define a visibilidade dos membros. Exemplo completo: [polimorfismo.akdl](../examples/poo/polimorfismo.akdl). Testes: [evidências](testes/poo-06.md).

Na POO-05 o método é escolhido na compilação, pelo tipo da variável, e uma classe derivada não pode repetir o nome de um método herdado. Com esta parte, a base marca com `VIRT` ou `ABSTRACT` o que pode ser substituído, a derivada substitui com `OVRD`, e o programa escolhe a versão pelo objeto real.

```akdl
ABSTRACT CLASS Forma ::
    PUBLIC ABSTRACT Int Fcc_AREA();

    PUBLIC VIRT Str Fcc_NOME() ::
        ret "forma";
    ::EFcc

    PUBLIC VOID Fcc_MOSTRAR() ::
        Psh >> this.Fcc_NOME() >> ": " >> this.Fcc_AREA() \L;
    ::EFcc
::ECLASS

CLASS Retangulo EXTENDS Forma ::
    PUBLIC Int $VR_L;
    PUBLIC Int $VR_A;

    PUBLIC Retangulo(Int $VR_X, Int $VR_Y) ::
        this.$VR_L = $VR_X;
        this.$VR_A = $VR_Y;
    ::EFcc

    PUBLIC OVRD Int Fcc_AREA() ::
        ret this.$VR_L * this.$VR_A;
    ::EFcc
::ECLASS

FINAL CLASS Quadrado EXTENDS Retangulo ::
    PUBLIC Quadrado(Int $VR_X) ::
        SUPER($VR_X, $VR_X);
    ::EFcc

    PUBLIC OVRD Str Fcc_NOME() ::
        ret "quadrado, uma " + SUPER.Fcc_NOME();
    ::EFcc
::ECLASS

Int Fcc_MAIN() ::
    Forma $VR_F = NEW Retangulo(3, 2);
    $VR_F.Fcc_MOSTRAR();
    $VR_F = NEW Quadrado(4);
    $VR_F.Fcc_MOSTRAR();
    ret 0;
::EFcc
```

Saída esperada: `forma: 6` e `quadrado, uma forma: 16`.

## Decisões aprovadas

| Nº | Questão | Decisão | Alternativa recusada |
|---|---|---|---|
| D1 | Lugar das palavras | Depois de `PUBLIC` no método, antes de `CLASS` na classe | Antes de `PUBLIC`, ou em qualquer ordem |
| D2 | Substituir um método | `OVRD` obrigatório, e só para método `VIRT` ou `ABSTRACT` | `OVRD` opcional |
| D3 | Assinatura do método novo | Exatamente a mesma: parâmetros e retorno | Aceitar retorno de uma classe derivada |
| D4 | Método virtual chamado no construtor da base | Vale a versão do objeto real, como em Java e C# | Vale a versão da base, como em C++ |
| D5 | Abstratos | Método sem corpo, só em `ABSTRACT CLASS`. A classe abstrata não aceita `NEW` | Método abstrato tornar a classe abstrata sem avisar |
| D6 | `FINAL` | Na classe, ou no método junto de `OVRD` | Também em método comum |
| D7 | `SUPER.Fcc_X()` | Em método ou construtor da derivada, para qualquer método herdado | Só dentro do método que substitui `Fcc_X` |
| D8 | Palavras `VIRT`, `OVRD`, `ABSTRACT` e `FINAL` | Reconhecidas só no lugar delas, sem reservar | Reservar, como `NEW` |

- **D1.** Uma só ordem deixa a leitura uniforme: `PUBLIC VIRT Int Fcc_X()`, `PUBLIC OVRD FINAL Int Fcc_X()`, `ABSTRACT CLASS Forma`.
- **D2.** Sem a palavra, um nome repetido por engano mudaria o comportamento da base em silêncio. Um `OVRD` que não substitui nada também é erro, o que pega nomes digitados errado.
- **D3.** Quem chama pela base conhece só a assinatura dela. Aceitar o retorno derivado depois não quebra programas.
- **D4.** É a decisão mais importante. Veja [Construtores](#construtores).
- **D5.** Quem lê a primeira linha da classe já sabe que ela não aceita `NEW`.
- **D6.** Um método comum já não pode ser substituído, então `FINAL` nele não diria nada. Aceitar depois não quebra programas.
- **D7.** A chamada é direta e útil também fora da substituição, como em um construtor.
- **D8.** Essas palavras já podiam ser nomes de tipos do programa, e continuam podendo. `PUBLIC VIRT $VR_X;` ainda declara um atributo do tipo `VIRT`, se ele existir.

## Sintaxe

```text
classe       = [ "ABSTRACT" | "FINAL" ] "CLASS" NomeDaClasse [ "EXTENDS" NomeDaBase ] "::" { membro } "::ECLASS"
metodo       = "PUBLIC" [ "VIRT" | "OVRD" [ "FINAL" ] ] retorno Fcc_NOME "(" [ parametros ] ")" "::" instrucoes "::EFcc"
abstrato     = "PUBLIC" "ABSTRACT" retorno Fcc_NOME "(" [ parametros ] ")" ";"
chamada_base = "SUPER" "." Fcc_NOME "(" [ argumentos ] ")"
```

1. `VIRT` cria um método que pode ser substituído. `ABSTRACT` faz o mesmo, sem corpo.
2. `OVRD` substitui, e o método continua substituível nas classes abaixo, salvo com `FINAL`.
3. Atributos e construtores não aceitam essas palavras.
4. Uma classe abstrata pode ter atributos, construtor e métodos comuns, e pode não ter método abstrato.
5. `ABSTRACT` e `FINAL` não valem juntos na mesma classe.
6. Um método sem `VIRT` continua como na POO-05: não pode ser substituído, e a chamada não paga o custo da tabela.

## Semântica

### Escolha do método

| Chamada | Versão executada |
|---|---|
| `$VR_F.Fcc_AREA()`, com método `VIRT`, `ABSTRACT` ou `OVRD` | A da classe do objeto, ou a herdada mais próxima |
| `this.Fcc_AREA()`, inclusive em método da base | A mesma regra |
| `SUPER.Fcc_AREA()` | A da base, ou a herdada mais próxima acima dela. Sempre a mesma, qualquer que seja o objeto |
| Método sem `VIRT` | A única que existe, como hoje |

- O tipo da variável decide **quais** métodos podem ser chamados. O objeto decide **qual versão** executa.
- O objeto é avaliado e verificado antes dos argumentos, como hoje. A versão é a desse objeto, mesmo que um argumento troque a variável. Chamar método de `NULL` continua encerrando o programa com código 2 e a linha.
- Dentro do método novo, `this` tem o tipo da classe derivada.
- `REF`, arrays, `STRUCT`, `FBACK` e recursão seguem as regras dos métodos comuns.

### Assinatura

A quantidade, a ordem e os tipos dos parâmetros, `REF` e o tipo de retorno precisam ser iguais. Um alias de `DEFINITION` equivale ao tipo dele. Os nomes dos parâmetros podem mudar.

### Abstratos

- Uma variável, um parâmetro, um atributo ou um retorno pode ter o tipo de uma classe abstrata. Só `NEW` é recusado.
- O construtor dela existe para as derivadas, que o chamam com `SUPER(...)`.
- Uma classe comum precisa ter uma versão com corpo de cada método abstrato herdado. O erro cita o primeiro que falta.
- Uma classe abstrata derivada pode deixar os métodos para as classes abaixo.
- `SUPER.Fcc_X()` é recusado se a versão da base é abstrata.

### Construtores

```akdl
CLASS Base ::
    PUBLIC Base() :: this.Fcc_INICIAR(); ::EFcc
    PUBLIC VIRT VOID Fcc_INICIAR() :: Psh >> "base" \L; ::EFcc
::ECLASS

CLASS Filha EXTENDS Base ::
    PUBLIC Str $VR_S;
    PUBLIC Filha() :: SUPER(); this.$VR_S = "pronto"; ::EFcc
    PUBLIC OVRD VOID Fcc_INICIAR() :: Psh >> "filha[" >> this.$VR_S >> "]" \L; ::EFcc
::ECLASS
```

Pela D4, `NEW Filha()` mostra `filha[]`: executa a versão de `Filha`, mas `$VR_S` ainda tem o valor padrão. Com a alternativa, mostraria `base`.

- **A favor:** a regra é uma só em todo o programa, e um método abstrato chamado no construtor sempre tem uma versão para executar. Os atributos já têm os padrões da POO-02, então nunca há lixo de memória.
- **Contra:** o método novo pode ver atributos que o construtor da derivada ainda não preencheu.
- **Custo da alternativa:** o objeto mudaria de classe durante a construção, e chamar um método abstrato no construtor passaria a ser um erro de execução.

### Memória e marcas de underflow

O coletor não muda. Em cálculos com callback numérico, a chamada virtual executa a versão que acompanha a perda de precisão, seja qual for a classe do objeto.

## Erros

| Uso | Mensagem de referência |
|---|---|
| Mesmo nome de um método `VIRT` herdado, sem `OVRD` | `metodo VIRT ja existe na base Forma: Fcc_NOME; use OVRD` |
| Mesmo nome de um método comum herdado, com ou sem `OVRD` | `metodo ja existe na base Pessoa: Fcc_SAUDAR` |
| `OVRD` sem método herdado com esse nome | `OVRD sem metodo VIRT ou ABSTRACT na base: Fcc_ARAE` |
| Assinatura diferente | `assinatura de OVRD diferente da base Forma: Fcc_AREA` |
| Método `OVRD FINAL` substituído | `metodo FINAL na classe Retangulo: Fcc_AREA` |
| `EXTENDS` de classe final | `CLASS FINAL nao aceita EXTENDS: Quadrado` |
| `NEW` de classe abstrata | `CLASS ABSTRACT nao aceita NEW: Forma` |
| Falta escrever um método abstrato | `CLASS Retangulo precisa de OVRD para o metodo ABSTRACT de Forma: Fcc_AREA` |
| Método abstrato em classe comum | `metodo ABSTRACT exige ABSTRACT CLASS: Fcc_AREA` |
| Método abstrato com corpo | `metodo ABSTRACT nao tem corpo: Fcc_AREA` |
| `VIRT`, `OVRD`, `ABSTRACT` ou `FINAL` em atributo ou construtor | `VIRT apenas em metodo de CLASS` |
| `ABSTRACT` ou `FINAL` em função comum | `FINAL apenas em CLASS ou metodo de CLASS` |
| Dois parâmetros com o mesmo nome em método abstrato | `variavel duplicada: $VR_X` |
| `FINAL` em método sem `OVRD` | `FINAL em metodo exige OVRD: Fcc_X` |
| Palavras repetidas, fora de ordem ou que não combinam | `combinacao invalida de modificadores: VIRT OVRD` |
| `SUPER.Fcc_X()` de método abstrato | `metodo ABSTRACT nao pode ser chamado com SUPER: Fcc_AREA` |
| `SUPER.Fcc_X()` fora de método ou construtor de classe com base | `SUPER.Fcc_ apenas em CLASS com EXTENDS` |
| `SUPER.Fcc_X()` de método que a base não tem | `metodo inexistente em Forma: Fcc_X` |
| `SUPER.$VR_X` | `SUPER nao da acesso a atributo; use this` |
| `VIRTUAL` ou `OVERRIDE` | `grafia invalida: VIRTUAL; use VIRT` |
| `virt`, `Ovrd`, `Final` e semelhantes | `grafia invalida: virt; use VIRT` |

As mensagens novas informam arquivo e linha, existem nos sete idiomas e usam os números C289 a C304. A de `ABSTRACT` ou `FINAL` em função comum não estava na proposta: a mensagem de `VIRT` diria que `FINAL` não vale antes de `CLASS`. Uma palavra só é apontada onde o programa já estaria errado.

## Implementação

- **Tabela de métodos:** uma por classe que tenha método virtual, próprio ou herdado, antes do descritor, como previsto na [POO-01](POO-01.md#disposição-dos-objetos). O objeto já guarda o endereço do descritor, então não cresce e nenhum atributo muda de lugar.
- **Posições:** a derivada repete as da base e acrescenta as suas no fim. A mesma posição serve para qualquer objeto da linha de herança.
- **Duas versões:** o compilador já gera uma segunda versão das funções alcançadas por callbacks numéricos, com as marcas de underflow. Cada posição da tabela tem 8 bytes: a distância até a versão comum e até essa. A chamada usa a que corresponde a quem chama. Se um método virtual é chamado nesse contexto, todas as substituições dele ganham a segunda versão.
- **Chamadas diretas:** `SUPER.Fcc_X()` e métodos sem `VIRT` mantêm o endereço fixo.
- **Editor e depurador:** palavras novas no realce, nas sugestões e em um snippet. A navegação leva ao método da classe da variável. O depurador mostra a versão que executa: `Quadrado.Fcc_NOME`.
- **Binários:** um programa sem método virtual gera o mesmo arquivo de antes, byte a byte, mesmo com `EXTENDS`.

## Critérios de aceite

| Nº | Critério | Verificação |
|---:|---|---|
| 1 | Despacho | Por variável, atributo, parâmetro, retorno guardado e `this`, em três ou mais níveis, com substituição em cada nível e em nenhum |
| 2 | Tipos | Parâmetros e retornos de cada tipo, com `REF`, arrays, `STRUCT`, `FBACK` e recursão |
| 3 | Posições da tabela | Vários métodos virtuais por classe, novos em cada nível, e classes irmãs com substituições diferentes |
| 4 | `SUPER.Fcc_X()` | Em método e em construtor, com versão da base e da base dela, em cadeia de três níveis |
| 5 | Construtores | O exemplo deste documento, em três níveis e com método abstrato |
| 6 | Abstratos | Cada linha das regras, aceita e recusada, com classe intermediária abstrata |
| 7 | `FINAL` | Em classe e em método, com a recusa em classe distante |
| 8 | Ordem | Objeto antes dos argumentos, `NULL` e troca da variável durante a chamada |
| 9 | Coletor | Normal e com `AKDLANG_GC_STRESS=1`, com objeto só alcançável pela chamada em andamento |
| 10 | Underflow | Callback numérico que chama método virtual, com a perda em cada substituição e em nenhuma |
| 11 | `IMPORT` | Base, substituição e método abstrato em arquivos diferentes, com base não importada diretamente |
| 12 | Recusas | Todas as mensagens da tabela, com arquivo e linha, nos sete idiomas |
| 13 | Preservação | Programas sem método virtual sem mudança, e tipos chamados `VIRT`, `OVRD`, `ABSTRACT` e `FINAL` ainda aceitos |
| 14 | Hierarquias aleatórias | Programas gerados e comparados com um modelo independente, no modo normal e no de estresse |

Os casos das partes anteriores que esperam a recusa dessas palavras ou de `SUPER.Fcc_X()` mudam de resultado. Cada um mantém o nome, o ID e o programa, e recebe justificativa nas evidências.

## Reproduzir

```bash
python3 qa/suite.py --seed 20261215      # inclui qa/polymorphism.py
python3 qa/test-memory.py                # contadores do coletor
python3 qa/test-idiomas.py ./akdlangc    # mensagens nos sete idiomas
./testar-ferramentas.sh                  # editor e depurador
./testar-memoria-sanitizada.sh           # ASan, UBSan e falhas simuladas
```

## Fora desta parte

- [POO-04](POO-04.md) implementa `PRIVATE` e `PROTECTED`.
- Interfaces, herança múltipla, arrays de objetos, `STATIC`, sobrecarga e chamadas encadeadas.
- Conversão de ancestral para derivada, pergunta da classe de um objeto e método como `FBACK`.
