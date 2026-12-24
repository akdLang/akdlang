# akdLang · LIVE STRUCT · Regras aprovadas

**Ainda não implementada.** Este documento registra as regras que o responsável aprovou em 24/12/2026 para a entrega seguinte à [STRUCT](STRUCT.md). Hoje o compilador só reserva a palavra `LIVE`.

## Regras aprovadas

1. **Atribuir compartilha a referência.** Depois da atribuição, as duas variáveis indicam o mesmo objeto, e uma alteração feita por uma aparece na outra.
2. **Uma STRUCT pode ter campo LIVE.** Copiar a STRUCT copia a referência, portanto o original e a cópia compartilham o objeto. Os demais campos continuam copiados por valor.
3. **LIVE STRUCT aceita `NULL` e campo do próprio tipo.** Isso permite listas, árvores e grafos.
4. **O coletor deve liberar ciclos.** Objetos que só se alcançam entre si são liberados, inclusive um objeto que aponta para si mesmo.

| | STRUCT | LIVE STRUCT |
|---|---|---|
| Atribuição | Copia os campos | Compartilha o objeto |
| `NULL` | Não | Sim |
| Campo do próprio tipo | Não | Sim |

## Decisões em aberto

Estas questões não fazem parte da aprovação e precisam de resposta antes da implementação:

- Sintaxe da declaração e forma de criar um objeto.
- Valor inicial de uma variável sem inicialização: `NULL` ou um objeto novo.
- Passagem como parâmetro e retorno: a regra 1 trata só da atribuição.
- Acesso a um campo por uma referência `NULL`: erro de execução e sua mensagem.
- `==` e `!=`: se comparam a identidade do objeto, e se valem com `NULL`.
- Tipos de campo aceitos, como File, Matrix, Vector e os numéricos exatos.

## Efeito no coletor

O coletor atual marca a partir dos quadros ativos e não examina o conteúdo dos objetos, pois nenhum deles guarda referência a outro. A LIVE STRUCT muda essa premissa. A marcação precisa percorrer os campos que são referências, sem recursão nativa, para que uma lista longa não esgote a pilha. Com essa mudança, a liberação de ciclos decorre do próprio método, porque um ciclo fora do alcance dos quadros não é marcado.

As marcas de underflow dos callbacks numéricos também precisam de lugar no objeto, como já ocorre nas células de Matrix e Vector.

## Validação mínima

- Alteração visível pelas duas referências, inclusive por um campo LIVE em STRUCT copiada.
- `NULL` em variável, campo, parâmetro e retorno.
- Ciclos de um, dois e muitos objetos liberados, com contagem por `AKDLANG_GC_STATS`.
- Lista longa, `AKDLANG_GC_STRESS=1` e sanitizers.
