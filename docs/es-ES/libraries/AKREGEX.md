# AKREGEX

[🇺🇸 English](../../en/libraries/AKREGEX.md) · [🇧🇷 Português (Brasil)](../../libraries/AKREGEX.md) · [🇪🇸 Español](AKREGEX.md) · [🇫🇷 Français](../../fr-FR/libraries/AKREGEX.md) · [🇩🇪 Deutsch](../../de-DE/libraries/AKREGEX.md) · [🇯🇵 日本語](../../ja-JP/libraries/AKREGEX.md) · [🇨🇳 简体中文](../../zh-CN/libraries/AKREGEX.md)

Expresiones regulares mediante PCRE2, con Unicode.

- `REGEXTEST` busca en cualquier punto. `REGEXMATCH` exige el texto completo.
- `REGEXGROUPS` devuelve la coincidencia y los grupos. Un grupo que no participó viene vacío.
- `REGEXREPLACE` sustituye todas las apariciones. En la sustitución, `$1` es un grupo, `${nome}` es un grupo con nombre y `$$` es un signo de dólar.
- En akdLang, la barra invertida se escribe dos veces: `"\\d+"`.

**Límites.** Una expresión que supera 1.000.000 de pasos termina con error, lo que protege de expresiones con crecimiento combinatorio explosivo.

**Depende de** `libpcre2-8.so.0`.

[Ejemplo ejecutable](../../../examples/libraries/akregex.akdl) · [Todas las bibliotecas](../libraries.md)

## Funciones

<!-- funcoes -->
| Función | Devuelve | Descripción |
|---|---|---|
| `Fcc_REGEXVALID(Str Expressao)` | Bool | Indica si la expresión es válida |
| `Fcc_REGEXERR()` | Str | Posición y motivo de la última expresión no válida |
| `Fcc_REGEXTEST(Str Expressao, Str Texto)` | Bool | Indica si la expresión aparece en el texto |
| `Fcc_REGEXMATCH(Str Expressao, Str Texto)` | Bool | Indica si la expresión describe todo el texto |
| `Fcc_REGEXFIND(Str Expressao, Str Texto, Int Inicio)` | Int | Posición de la primera aparición, o -1 |
| `Fcc_REGEXGROUPS(Str Expressao, Str Texto)` | StrList | Coincidencia completa y sus grupos, o NULL |
| `Fcc_REGEXALL(Str Expressao, Str Texto)` | StrList | Todas las apariciones |
| `Fcc_REGEXREPLACE(Str Expressao, Str Texto, Str Novo)` | Str | Sustituye las apariciones. $1 es el primer grupo y $ un signo de dólar |
<!-- fim -->
