# Sprint 10.1 · Auditoria de completude funcional

As 611 funções das 30 bibliotecas foram comparadas com o que C, C++, Java, Python, Julia e Fortran oferecem para uso comum. Uma função só entrou quando faltava em um uso básico e não tinha substituta sem perda.

| Área | Situação | Decisão |
|---|---|---|
| Matemática fundamental | Faltavam seno, cosseno e tangente inversos, presentes nas seis linguagens | **Incluídos:** `Fcc_ASIN`, `Fcc_ACOS`, `Fcc_ATAN`, `Fcc_ATAN2` |
| Arredondamento | Faltava arredondar para N casas e continuar a conta | **Incluído:** `Fcc_ROUND`, TECH-009 |
| Truncamento | `Int(x)` corta a parte decimal. `Fcc_FLOOR` e `Fcc_CEIL` cobrem os dois sentidos | `Fcc_TRUNC` não incluído, veja abaixo |
| Hiperbólicas | Saem de `Fcc_EXP`, com perda perto de zero | Backlog da Beta, severidade baixa |
| Textos | Busca, troca, divisão, Unicode, comparação e alinhamento | Completo para a Alpha |
| Conversões | Texto, bases 2 a 36, bits e verificação antes de converter | Completo |
| Decimal e dinheiro | Casas fixas, separadores, percentual e centavos exatos | Completo |
| Vetores e matrizes | Álgebra linear, estatística e arrays dinâmicos | Sem ordenação pronta. Backlog da Beta |
| Datas | UTC, fuso local, leitura, formato e soma de dias e meses | Completo |
| Arquivos e pastas | Texto, bytes, posição, cópia, permissões e listagem | Completo |
| Erros | Erro de programação para com mensagem. Falha do ambiente devolve valor e motivo | Consistente nas bibliotecas novas |
| Integração | Csv para Vector, Json em banco e HTTP, Image para Matrix | Coberta pelos exemplos |

## Por que não `Fcc_TRUNC`

Cortar casas decimais de um Double engana. O Double mais próximo de 0.29 é 0.28999999999999998, e o corte exato em duas casas daria 0.28. Quem precisa cortar casas costuma tratar dinheiro, e para isso a linguagem já tem centavos em Int e `BigRat`, sem esse problema. Mostrar menos casas é formatação, com `Fcc_FMTFIXED`.

## Diferenças de nome mantidas

Mudar um nome quebraria programas existentes. Ficam registradas:

- `Fcc_LOG` é o logaritmo de base 10. O natural é `Fcc_LN`. Em C, Python e Julia, `log` é o natural.
- `Fcc_WRITE` para o programa quando a gravação falha, enquanto as funções novas da AKFILE devolvem `FALSE`. Na abertura, `Fcc_OPEN` e `Fcc_FILEOPEN` devolvem `NULL`.
- `Fcc_STDDEV` e `Fcc_VARIANCE` são da população. As da amostra são `Fcc_SAMPLESTD` e `Fcc_SAMPLEVAR`.
