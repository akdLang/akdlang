# AKFORMAT

[🇺🇸 English](../../en/libraries/AKFORMAT.md) · [🇧🇷 Português (Brasil)](../../libraries/AKFORMAT.md) · [🇪🇸 Español](AKFORMAT.md) · [🇫🇷 Français](../../fr-FR/libraries/AKFORMAT.md) · [🇩🇪 Deutsch](../../de-DE/libraries/AKFORMAT.md) · [🇯🇵 日本語](../../ja-JP/libraries/AKFORMAT.md) · [🇨🇳 简体中文](../../zh-CN/libraries/AKFORMAT.md)

Números y textos para su presentación.

- Los separadores siempre se especifican. El idioma del sistema no influye.
- `FMTMONEY` recibe el valor en céntimos, como Int, y por eso es exacto.
- Los empates se resuelven según el valor binario exacto, como en `printf`: 2,675 con dos posiciones decimales da 2.67, porque el Double está por debajo de 2,675.
- `PADLEFT`, `PADRIGHT` y `CENTER` cuentan caracteres y nunca cortan el texto.
- `ZEROFILL` cuenta solo los dígitos, sin el signo.

**Errores.** Más de 100 posiciones decimales, anchura negativa o relleno con más de un carácter.

[Ejemplo ejecutable](../../../examples/libraries/akformat.akdl) · [Todas las bibliotecas](../libraries.md)

## Funciones

<!-- funcoes -->
| Función | Devuelve | Descripción |
|---|---|---|
| `Fcc_FMTFIXED(Double Valor, Int Casas)` | Str | Número con decimales fijos |
| `Fcc_FMTSCI(Double Valor, Int Casas)` | Str | Notación científica |
| `Fcc_FMTINT(Int Valor, Str Milhar)` | Str | Int con separador de miles |
| `Fcc_FMTNUM(Double Valor, Int Casas, Str Decimal, Str Milhar)` | Str | Número con los separadores indicados |
| `Fcc_FMTPERCENT(Double Fracao, Int Casas)` | Str | Porcentaje: 0.125 con 1 decimal es 12.5% |
| `Fcc_FMTMONEY(Int Centavos, Str Simbolo, Str Decimal, Str Milhar)` | Str | Valor monetario exacto, en céntimos |
| `Fcc_PADLEFT(Str Texto, Int Largura, Str Caractere)` | Str | Alinea a la derecha, rellenando el inicio |
| `Fcc_PADRIGHT(Str Texto, Int Largura, Str Caractere)` | Str | Alinea a la izquierda, rellenando el final |
| `Fcc_CENTER(Str Texto, Int Largura, Str Caractere)` | Str | Centra el texto |
| `Fcc_ZEROFILL(Int Valor, Int Digitos)` | Str | Int con ceros a la izquierda |
<!-- fim -->
