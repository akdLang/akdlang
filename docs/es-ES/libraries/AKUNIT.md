# AKUNIT

[🇺🇸 English](../../en/libraries/AKUNIT.md) · [🇧🇷 Português (Brasil)](../../libraries/AKUNIT.md) · [🇪🇸 Español](AKUNIT.md) · [🇫🇷 Français](../../fr-FR/libraries/AKUNIT.md) · [🇩🇪 Deutsch](../../de-DE/libraries/AKUNIT.md) · [🇯🇵 日本語](../../ja-JP/libraries/AKUNIT.md) · [🇨🇳 简体中文](../../zh-CN/libraries/AKUNIT.md)

Conversión de unidades con comprobación de dimensiones.

- Una unidad es un producto de símbolos con potencias enteras: `kg*m/s^2`, `km/h`, `m^-1`.
- `m/s/s` es lo mismo que `m/s^2`: cada barra divide solo el símbolo siguiente.
- Los prefijos del SI son válidos para las unidades del SI, de `y` a `Y`. Un símbolo exacto prevalece sobre un prefijo: `min` es minuto y `cd`, candela.
- `degC` y `degF` tienen su propio cero y solo son válidas por sí solas. Para diferencias de temperatura, utilice `K` o `degR`.
- El radián y la vuelta no tienen dimensión, así que `rad/s` y `Hz` son compatibles. Compruebe el sentido.
- `kn` es nudo. Los factores son los exactos del SI, de CODATA 2022 y de la IAU.

**Errores.** Unidad desconocida, dimensiones diferentes y temperatura inferior al cero absoluto. `UNITVALID` y `UNITCOMPATIBLE` comprueban antes.

[Ejemplo ejecutable](../../../examples/libraries/akunit.akdl) · [Todas las bibliotecas](../libraries.md)

## Funciones

<!-- funcoes -->
| Función | Devuelve | Descripción |
|---|---|---|
| `Fcc_UNITCONVERT(Double Valor, Str De, Str Para)` | Double | Convierte entre unidades de la misma magnitud |
| `Fcc_UNITCOMPATIBLE(Str A, Str B)` | Bool | Indica si las unidades miden la misma magnitud |
| `Fcc_UNITVALID(Str Unidade)` | Bool | Indica si se reconoce la unidad |
| `Fcc_UNITFACTOR(Str Unidade)` | Double | Valor de la unidad en el SI |
| `Fcc_UNITDIMENSION(Str Unidade)` | Str | Unidades de base del SI, como m*kg*s^-2 |
| `Fcc_UNITERR()` | Str | Motivo de la última unidad no válida |
<!-- fim -->

## Ejemplos resueltos

### Fcc_UNITCONVERT

$$
\begin{gathered}v_{\mathrm{SI}}=a_xv_x+b_x,\quad v_y=(v_{\mathrm{SI}}-b_y)/a_y\\72\,\mathrm{km/h}=72(1000/3600)\,\mathrm{m/s}=20\,\mathrm{m/s}\\25\,^\circ\mathrm C=25(9/5)+32=77\,^\circ\mathrm F\end{gathered}
$$

Convierte valores finitos entre vectores de dimensiones del SI iguales. El factor es a y el desplazamiento es b (cero para unidades lineales). El ejemplo convierte velocidad y temperatura absoluta. Las unidades desconocidas, las dimensiones incompatibles y los resultados fuera de rango provocan un error. La comprobación del cero absoluto se aplica a conversiones con desplazamiento entre símbolos diferentes; no es un validador general de temperatura.

Salida esperada:

```akdlang
CALL_LIB AKUNIT;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_UNITCONVERT(72, "km/h", "m/s"), 6) \L;
    Psh >> Fcc_FMTFIXED(Fcc_UNITCONVERT(25, "degC", "degF"), 6) \L;
    ret 0;
::EFcc
```
```output
20.000000
77.000000
```

### Fcc_UNITCOMPATIBLE

$$
\begin{gathered}[U]=(d_m,d_{kg},d_s,d_A,d_K,d_{mol},d_{cd})\\{}[N\,m]=[J]=(2,1,-2,0,0,0,0),\quad[W]=(2,1,-3,0,0,0,0)\\{}[N\,m]=[J],\quad[N\,m]\ne[W]\end{gathered}
$$

Compara los siete exponentes del SI en el orden m, kg, s, A, K, mol, cd. Las dimensiones iguales no implican el mismo significado físico (por ejemplo, par de fuerzas y energía). Devuelve 1 para dimensiones iguales y 0 en caso contrario; las unidades desconocidas provocan un error.

Salida esperada:

```akdlang
CALL_LIB AKUNIT;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_UNITCOMPATIBLE("N*m", "J") >> " " >> Fcc_UNITCOMPATIBLE("N*m", "W") \L;
    ret 0;
::EFcc
```
```output
1 0
```

### Fcc_UNITVALID

$$
\begin{gathered}[kg\,m/s^2]=(1,1,-2,0,0,0,0)\\\operatorname{valid}(\mathrm{kg*m/s^2})=1,\quad\operatorname{valid}(\mathrm{unknown})=0\end{gathered}
$$

Comprueba el reconocimiento y la sintaxis sin terminar el programa. Los símbolos distinguen mayúsculas de minúsculas; los exponentes enteros deben ser distintos de cero y estar entre −20 y 20. Las unidades con desplazamiento degC y degF están destinadas a usarse por separado.

Salida esperada:

```akdlang
CALL_LIB AKUNIT;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_UNITVALID("kg*m/s^2") >> " " >> Fcc_UNITVALID("unknown") \L;
    ret 0;
::EFcc
```
```output
1 0
```

### Fcc_UNITFACTOR

$$
\begin{gathered}a_{\mathrm{km/h}}=10^3/3600=5/18\\1\,\mathrm{km/h}=(5/18)\,\mathrm{m/s}\approx0.277778\,\mathrm{m/s}\end{gathered}
$$

Devuelve el multiplicador hacia la unidad correspondiente del SI como Double, no el desplazamiento de temperatura. El resultado para km/h se redondea a seis decimales al mostrarlo. Las unidades no válidas provocan un error.

Salida esperada:

```akdlang
CALL_LIB AKUNIT;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_UNITFACTOR("km/h"), 6) \L;
    ret 0;
::EFcc
```
```output
0.277778
```

### Fcc_UNITDIMENSION

$$
\begin{gathered}F=ma,\quad[N]=[kg][m][s]^{-2}\\d_N=(1,1,-2,0,0,0,0)\end{gathered}
$$

Devuelve el producto canónico de las unidades básicas del SI con exponentes distintos de cero; una magnitud adimensional devuelve `1`. El ejemplo representa la dimensión de la fuerza. Las unidades no válidas provocan un error.

Salida esperada:

```akdlang
CALL_LIB AKUNIT;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_UNITDIMENSION("N") \L;
    ret 0;
::EFcc
```
```output
m*kg*s^-2
```

### Fcc_UNITERR

$$
\operatorname{valid}(\mathrm{unknown})=0\ \Longrightarrow\ \operatorname{len}(\mathrm{error})>0
$$

Cuando UNITVALID rechaza una unidad, UNITERR proporciona el motivo en forma de texto. El ejemplo comprueba que el texto no esté vacío, independientemente del idioma del mensaje. Léalo inmediatamente después del fallo; un análisis correcto posterior no garantiza que se borre el error almacenado.

Salida esperada:

```akdlang
CALL_LIB AKUNIT;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_UNITVALID("unknown") \L;
    Psh >> (Fcc_UNITERR() != "") \L;
    ret 0;
::EFcc
```
```output
0
1
```
