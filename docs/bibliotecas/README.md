# Bibliotecas da akdLang

São 14. Importe cada uma com `CALL_LIB NOME;` no início do arquivo. As marcadas com ● são da Sprint 09, assim como a expansão da AKFILE.

| Área | Bibliotecas |
|---|---|
| Texto e dados | [AKSTR](AKSTR.md) ● · [AKCONVERT](AKCONVERT.md) ● · [AKFORMAT](AKFORMAT.md) ● |
| Sistema e comunicação | [AKFILE](AKFILE.md) · [AKTIME](AKTIME.md) ● |
| Matemática | [AKMATH](AKMATH.md) · [AKTRIX](AKTRIX.md) · [AKSOLVER](AKSOLVER.md) · [AKFLUX](AKFLUX.md) · [AKMAG](AKMAG.md) · [AKCOMPLEX](AKCOMPLEX.md) · [AKSTAT](AKSTAT.md) · [AKPROB](AKPROB.md) · [AKRAND](AKRAND.md) |

## Convenções das bibliotecas novas

- **Erro de programação** (índice fora dos limites, argumento sem sentido) termina o programa com mensagem e linha, como no resto da linguagem.
- **Falha que depende do ambiente ou dos dados** (arquivo ausente, JSON inválido, banco fora do ar) devolve `NULL`, `FALSE`, -1 ou texto vazio. A função terminada em `ERR` diz o motivo.
- Ângulos são em radianos.
- `StrList` é um tipo da AKSTR. O nome só existe em um arquivo que importa uma delas.
- Esses objetos são liberados pelo coletor. Juntos, têm limite de 256 MiB.
- Um callback é o nome de uma função do programa ou um parâmetro FBACK.
- Matrix e Vector têm até 8.192 elementos. Esse limite é anterior.
