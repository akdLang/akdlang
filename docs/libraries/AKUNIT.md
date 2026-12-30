# AKUNIT

[🇺🇸 English](../en/libraries/AKUNIT.md) · [🇧🇷 Português (Brasil)](AKUNIT.md) · [🇪🇸 Español](../es-ES/libraries/AKUNIT.md) · [🇫🇷 Français](../fr-FR/libraries/AKUNIT.md) · [🇩🇪 Deutsch](../de-DE/libraries/AKUNIT.md) · [🇯🇵 日本語](../ja-JP/libraries/AKUNIT.md) · [🇨🇳 简体中文](../zh-CN/libraries/AKUNIT.md)

Conversão de unidades com conferência de dimensões.

- Uma unidade é um produto de símbolos com potências inteiras: `kg*m/s^2`, `km/h`, `m^-1`.
- `m/s/s` é o mesmo que `m/s^2`: cada barra divide só o símbolo seguinte.
- Prefixos do SI valem para as unidades do SI, de `y` a `Y`. Um símbolo exato vence um prefixo: `min` é minuto, e `cd`, candela.
- `degC` e `degF` têm zero próprio e só valem sozinhas. Para diferenças de temperatura, use `K` ou `degR`.
- Radiano e volta não têm dimensão, então `rad/s` e `Hz` são compatíveis. Confira o sentido.
- `kn` é nó. Os fatores são os exatos do SI, do CODATA 2022 e da IAU.

**Erros.** Unidade desconhecida, dimensões diferentes e temperatura abaixo do zero absoluto. `UNITVALID` e `UNITCOMPATIBLE` conferem antes.

[Exemplo executável](../../examples/libraries/akunit.akdl) · [Todas as bibliotecas](README.md)

## Funções

<!-- funcoes -->
| Função | Devolve | Descrição |
|---|---|---|
| `Fcc_UNITCONVERT(Double Valor, Str De, Str Para)` | Double | Converte entre unidades da mesma grandeza |
| `Fcc_UNITCOMPATIBLE(Str A, Str B)` | Bool | Informa se as unidades medem a mesma grandeza |
| `Fcc_UNITVALID(Str Unidade)` | Bool | Informa se a unidade é reconhecida |
| `Fcc_UNITFACTOR(Str Unidade)` | Double | Valor da unidade no SI |
| `Fcc_UNITDIMENSION(Str Unidade)` | Str | Unidades de base do SI, como m*kg*s^-2 |
| `Fcc_UNITERR()` | Str | Motivo da última unidade inválida |
<!-- fim -->
