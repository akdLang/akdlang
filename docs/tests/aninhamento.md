# Limite de aninhamento no compilador

O parser é recursivo. Antes desta correção, um fonte com aninhamento excessivo esgotava a pilha e encerrava o `akdlangc` com SIGSEGV, sem diagnóstico. Na base `f3eec9e`, com pilha de 8 MiB, isso acontecia a partir de cerca de 4.200 parênteses, 13.100 blocos `IF` ou 29.100 operadores unários.

## Contrato

- O limite é de 256 níveis simultâneos, somando blocos, parênteses, sinais, `!`, `^`, índices, chamadas e métodos encadeados. A instrução e o operando mais interno também contam. Assim, uma instrução fora de blocos aceita 254 parênteses.
- Acima dele, a compilação termina com código 1, a mensagem `C315` (`aninhamento acima do limite de 256 niveis`) e nenhum executável. Vale para compilar, `--check`, `--check-all`, `--check-editor` e `--debug`.
- `ELSE IF` em sequência não é aninhamento: o parser trata os ramos em um laço, sem limite de quantidade. Somas e outras operações em sequência também não contam.
- Blocos `NAMESPACE` têm uma contagem própria, também de 256 níveis, com a mesma mensagem. Eles não usam a pilha, mas a memória crescia de forma quadrática: 15.000 níveis usavam 331 MB.

**Compatibilidade:** um programa com mais de 256 níveis, que antes compilava se coubesse na pilha, passa a ser recusado.

## Validação

`python3 qa/test-nesting.py ./akdlangc`, também executado pelo workflow, confere 158 verificações:

| Grupo | O que confere |
|---|---|
| 13 formas de aninhamento | No limite, compila e a saída está correta. Um nível acima e 100.000 níveis, recusa nos cinco modos |
| Mistura | Blocos e expressões dividem a contagem, e os níveis voltam ao fim de cada construção |
| Sequências longas | Soma de 20.001 termos, 5.000 ramos `ELSE IF` e 2.000 blocos `NAMESPACE` seguidos |
| `ELSE IF` | Retorno por ramo, inclusive quando um ramo não tem `ret` |
| Recuperação | `--check-all` continua a mostrar os erros das instruções seguintes |

O runner é adicional ao catálogo de CTs, como o de namespaces.
