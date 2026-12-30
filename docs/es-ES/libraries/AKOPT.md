# AKOPT

[🇺🇸 English](../../en/libraries/AKOPT.md) · [🇧🇷 Português (Brasil)](../../libraries/AKOPT.md) · [🇪🇸 Español](AKOPT.md) · [🇫🇷 Français](../../fr-FR/libraries/AKOPT.md) · [🇩🇪 Deutsch](../../de-DE/libraries/AKOPT.md) · [🇯🇵 日本語](../../ja-JP/libraries/AKOPT.md) · [🇨🇳 简体中文](../../zh-CN/libraries/AKOPT.md)

Mínimos y máximos de funciones del programa.

| Función | Método | Cuándo utilizar |
|---|---|---|
| `MINIMIZE1`, `MAXIMIZE1` | Brent | Una variable, en un intervalo |
| `GOLDEN` | Sección áurea | Una variable, convergencia previsible |
| `MINIMIZE`, `MAXIMIZE` | Nelder-Mead | Sin gradiente, hasta unas 10 variables |
| `GRADMIN` | BFGS con gradiente numérico | Función suave |
| `GRADMINWITH` | BFGS con gradiente del programa | Función suave, mayor precisión |

- La función se pasa por nombre, como `Fcc_CUSTO`, o mediante un parámetro FBACK.
- Todos encuentran un mínimo **local**. En un intervalo con varios, el resultado puede ser cualquiera de ellos.
- **Compruebe `OPTCONVERGED` después de cada búsqueda.** Si es falso, el resultado es el mejor punto encontrado, y `OPTSTATUS` indica por qué terminó la búsqueda.
- En `GRADMIN`, la tolerancia se aplica al gradiente. El gradiente numérico rara vez permite menos de 1e-7.

**Errores.** Intervalo invertido, tolerancia no positiva, función que devuelve NaN o infinito y gradiente con otra dimensión.

[Ejemplo ejecutable](../../../examples/libraries/akopt.akdl) · [Todas las bibliotecas](../libraries.md)

## Funciones

<!-- funcoes -->
| Función | Devuelve | Descripción |
|---|---|---|
| `Fcc_MINIMIZE1(FBACK Double(Double) Funcao, Double A, Double B, Double Tolerancia, Int Limite)` | Double | Mínimo en el intervalo por el método de Brent |
| `Fcc_MAXIMIZE1(FBACK Double(Double) Funcao, Double A, Double B, Double Tolerancia, Int Limite)` | Double | Máximo en el intervalo por el método de Brent |
| `Fcc_GOLDEN(FBACK Double(Double) Funcao, Double A, Double B, Double Tolerancia, Int Limite)` | Double | Mínimo en el intervalo por la sección áurea |
| `Fcc_MINIMIZE(FBACK Double(Vector) Funcao, Vector Inicio, Double Tolerancia, Int Limite)` | Vector | Mínimo sin derivadas por el método de Nelder-Mead |
| `Fcc_MAXIMIZE(FBACK Double(Vector) Funcao, Vector Inicio, Double Tolerancia, Int Limite)` | Vector | Máximo sin derivadas por el método de Nelder-Mead |
| `Fcc_GRADMIN(FBACK Double(Vector) Funcao, Vector Inicio, Double Tolerancia, Int Limite)` | Vector | Mínimo por BFGS con gradiente numérico |
| `Fcc_GRADMINWITH(FBACK Double(Vector) Funcao, FBACK Vector(Vector) Gradiente, Vector Inicio, Double Tolerancia, Int Limite)` | Vector | Mínimo por BFGS con el gradiente del programa |
| `Fcc_GRADIENT(FBACK Double(Vector) Funcao, Vector Ponto)` | Vector | Gradiente numérico |
| `Fcc_OPTCONVERGED()` | Bool | Indica si la última búsqueda alcanzó la tolerancia |
| `Fcc_OPTITER()` | Int | Iteraciones de la última búsqueda |
| `Fcc_OPTVALUE()` | Double | Valor de la función en el punto encontrado |
| `Fcc_OPTSTATUS()` | Str | Motivo del fin de la última búsqueda |
<!-- fim -->

## Ejemplos resueltos

Todos los ejemplos son adimensionales. Las búsquedas requieren una tolerancia positiva y finita y un límite de 1 a 10.000.000 iteraciones. El intervalo escalar debe ser creciente. Compruebe la convergencia antes de usar el resultado; los métodos locales no garantizan, en general, un óptimo global.

### Fcc_MINIMIZE1

$$
f(x)=(x-3)^2+5,\quad \underset{0\le x\le6}{\arg\min}\, f(x)=3
$$

El método de Brent busca en el intervalo [0, 6]. El término cuadrático positivo demuestra que el mínimo se alcanza en 3. Muestre la convergencia y la coordenada.

Salida esperada:

```akdlang
CALL_LIB AKOPT;
CALL_LIB AKFORMAT;

Double Fcc_COST(Double $VR_X) ::
    ret ($VR_X - 3)^2 + 5;
::EFcc

Int Fcc_MAIN() ::
    Double $VR_R = Fcc_MINIMIZE1(Fcc_COST, 0, 6, 1e-8, 1000);
    Psh >> Fcc_OPTCONVERGED() >> " " >> Fcc_FMTFIXED($VR_R, 4) \L;
    ret 0;
::EFcc
```
```output
1 3.0000
```

### Fcc_MAXIMIZE1

$$
f(x)=5-(x-3)^2,\quad \underset{0\le x\le6}{\arg\max}\, f(x)=3
$$

El método de Brent busca en el intervalo [0, 6]. El término cuadrático negativo demuestra que el máximo se alcanza en 3. Muestre la convergencia y la coordenada.

Salida esperada:

```akdlang
CALL_LIB AKOPT;
CALL_LIB AKFORMAT;

Double Fcc_COST(Double $VR_X) ::
    ret 5 - ($VR_X - 3)^2;
::EFcc

Int Fcc_MAIN() ::
    Double $VR_R = Fcc_MAXIMIZE1(Fcc_COST, 0, 6, 1e-8, 1000);
    Psh >> Fcc_OPTCONVERGED() >> " " >> Fcc_FMTFIXED($VR_R, 4) \L;
    ret 0;
::EFcc
```
```output
1 3.0000
```

### Fcc_GOLDEN

$$
\varphi=\frac{1+\sqrt5}{2},\quad f(x)=(x-3)^2+5,\quad x_* =3
$$

El método de la sección áurea reduce el intervalo [0, 6] hacia el mínimo en 3. Muestre la convergencia y la coordenada.

Salida esperada:

```akdlang
CALL_LIB AKOPT;
CALL_LIB AKFORMAT;

Double Fcc_COST(Double $VR_X) ::
    ret ($VR_X - 3)^2 + 5;
::EFcc

Int Fcc_MAIN() ::
    Double $VR_R = Fcc_GOLDEN(Fcc_COST, 0, 6, 1e-8, 1000);
    Psh >> Fcc_OPTCONVERGED() >> " " >> Fcc_FMTFIXED($VR_R, 4) \L;
    ret 0;
::EFcc
```
```output
1 3.0000
```

### Fcc_MINIMIZE

$$
f(x,y)=(x-3)^2+2(y+1)^2+5,\quad \arg\min f=(3,-1)
$$

Desde (0, 0), Nelder–Mead realiza la búsqueda sin derivadas. Ambos términos cuadráticos se anulan en (3, −1); muestre la convergencia y las coordenadas.

Salida esperada:

```akdlang
CALL_LIB AKOPT;
CALL_LIB AKFORMAT;

Double Fcc_COST(Vector $VT_X) ::
    ret ($VT_X[0] - 3)^2 + 2*($VT_X[1] + 1)^2 + 5;
::EFcc

Int Fcc_MAIN() ::
    Vector $VT_X[2] = {0, 0};
    Vector $VT_R[1];
    $VT_R = Fcc_MINIMIZE(Fcc_COST, $VT_X, 1e-7, 1000);
    Psh >> Fcc_OPTCONVERGED() >> " " >> Fcc_FMTFIXED($VT_R[0], 4) >> " " >> Fcc_FMTFIXED($VT_R[1], 4) \L;
    ret 0;
::EFcc
```
```output
1 3.0000 -1.0000
```

### Fcc_MAXIMIZE

$$
f(x,y)=5-(x-3)^2-2(y+1)^2,\quad \arg\max f=(3,-1)
$$

Desde (0, 0), Nelder–Mead maximiza una función cuadrática cóncava. Ambos términos cuadráticos se anulan en (3, −1); muestre la convergencia y las coordenadas.

Salida esperada:

```akdlang
CALL_LIB AKOPT;
CALL_LIB AKFORMAT;

Double Fcc_COST(Vector $VT_X) ::
    ret 5 - ($VT_X[0] - 3)^2 - 2*($VT_X[1] + 1)^2;
::EFcc

Int Fcc_MAIN() ::
    Vector $VT_X[2] = {0, 0};
    Vector $VT_R[1];
    $VT_R = Fcc_MAXIMIZE(Fcc_COST, $VT_X, 1e-7, 1000);
    Psh >> Fcc_OPTCONVERGED() >> " " >> Fcc_FMTFIXED($VT_R[0], 4) >> " " >> Fcc_FMTFIXED($VT_R[1], 4) \L;
    ret 0;
::EFcc
```
```output
1 3.0000 -1.0000
```

### Fcc_GRADMIN

$$
\nabla f=(2(x-3),4(y+1)),\quad \nabla f(3,-1)=(0,0),\quad \nabla^2 f=\operatorname{diag}(2,4)
$$

BFGS estima numéricamente el gradiente. La matriz hessiana definida positiva demuestra que el mínimo es único y se encuentra en (3, −1). Muestre la convergencia y las coordenadas.

Salida esperada:

```akdlang
CALL_LIB AKOPT;
CALL_LIB AKFORMAT;

Double Fcc_COST(Vector $VT_X) ::
    ret ($VT_X[0] - 3)^2 + 2*($VT_X[1] + 1)^2 + 5;
::EFcc

Int Fcc_MAIN() ::
    Vector $VT_X[2] = {0, 0};
    Vector $VT_R[1];
    $VT_R = Fcc_GRADMIN(Fcc_COST, $VT_X, 1e-7, 1000);
    Psh >> Fcc_OPTCONVERGED() >> " " >> Fcc_FMTFIXED($VT_R[0], 4) >> " " >> Fcc_FMTFIXED($VT_R[1], 4) \L;
    ret 0;
::EFcc
```
```output
1 3.0000 -1.0000
```

### Fcc_GRADMINWITH

$$
\nabla f=(2(x-3),4(y+1)),\quad \nabla f(3,-1)=(0,0),\quad \nabla^2 f=\operatorname{diag}(2,4)
$$

Proporcione el gradiente analítico a BFGS. La matriz hessiana definida positiva demuestra que el mínimo es único y se encuentra en (3, −1). Muestre la convergencia y las coordenadas.

Salida esperada:

```akdlang
CALL_LIB AKOPT;
CALL_LIB AKFORMAT;

Double Fcc_COST(Vector $VT_X) ::
    ret ($VT_X[0] - 3)^2 + 2*($VT_X[1] + 1)^2 + 5;
::EFcc

Vector Fcc_GRAD(Vector $VT_X) ::
    Vector $VT_G[2];
    $VT_G[0] = 2*($VT_X[0] - 3);
    $VT_G[1] = 4*($VT_X[1] + 1);
    ret $VT_G;
::EFcc

Int Fcc_MAIN() ::
    Vector $VT_X[2] = {0, 0};
    Vector $VT_R[1];
    $VT_R = Fcc_GRADMINWITH(Fcc_COST, Fcc_GRAD, $VT_X, 1e-7, 1000);
    Psh >> Fcc_OPTCONVERGED() >> " " >> Fcc_FMTFIXED($VT_R[0], 4) >> " " >> Fcc_FMTFIXED($VT_R[1], 4) \L;
    ret 0;
::EFcc
```
```output
1 3.0000 -1.0000
```

### Fcc_GRADIENT

$$
\nabla f(0,0)=(2(0-3),4(0+1))=(-6,4)
$$

Estime el gradiente en (0, 0) de la función cuadrática anterior. Las derivadas parciales exactas son −6 y 4.

Salida esperada:

```akdlang
CALL_LIB AKOPT;
CALL_LIB AKFORMAT;

Double Fcc_COST(Vector $VT_X) ::
    ret ($VT_X[0] - 3)^2 + 2*($VT_X[1] + 1)^2 + 5;
::EFcc

Int Fcc_MAIN() ::
    Vector $VT_X[2] = {0, 0};
    Vector $VT_R[1];
    $VT_R = Fcc_GRADIENT(Fcc_COST, $VT_X);
    Psh >> Fcc_FMTFIXED($VT_R[0], 4) >> " " >> Fcc_FMTFIXED($VT_R[1], 4) \L;
    ret 0;
::EFcc
```
```output
-6.0000 4.0000
```

### Fcc_OPTCONVERGED

$$
x_*=3,\quad f(x_*)=5,\quad \varepsilon=10^{-8}
$$

Tras la minimización escalar, compruebe que se alcanzó la tolerancia solicitada; 1 representa verdadero.

Salida esperada:

```akdlang
CALL_LIB AKOPT;
CALL_LIB AKFORMAT;

Double Fcc_COST(Double $VR_X) ::
    ret ($VR_X - 3)^2 + 5;
::EFcc

Int Fcc_MAIN() ::
    Double $VR_R = Fcc_MINIMIZE1(Fcc_COST, 0, 6, 1e-8, 1000);
    Psh >> (Fcc_OPTCONVERGED()) \L;
    ret 0;
::EFcc
```
```output
1
```

### Fcc_OPTITER

$$
1\le n_{\mathrm{iter}}\le1000
$$

Tras la minimización escalar, compruebe que el número de iteraciones es positivo y no supera el límite. El recuento exacto depende de la implementación.

Salida esperada:

```akdlang
CALL_LIB AKOPT;
CALL_LIB AKFORMAT;

Double Fcc_COST(Double $VR_X) ::
    ret ($VR_X - 3)^2 + 5;
::EFcc

Int Fcc_MAIN() ::
    Double $VR_R = Fcc_MINIMIZE1(Fcc_COST, 0, 6, 1e-8, 1000);
    Psh >> (Fcc_OPTITER() > 0 && Fcc_OPTITER() <= 1000) \L;
    ret 0;
::EFcc
```
```output
1
```

### Fcc_OPTVALUE

$$
f(x_*)=f(3)=(3-3)^2+5=5
$$

Tras la minimización escalar, consulte el valor de la función objetivo, no la coordenada del mínimo.

Salida esperada:

```akdlang
CALL_LIB AKOPT;
CALL_LIB AKFORMAT;

Double Fcc_COST(Double $VR_X) ::
    ret ($VR_X - 3)^2 + 5;
::EFcc

Int Fcc_MAIN() ::
    Double $VR_R = Fcc_MINIMIZE1(Fcc_COST, 0, 6, 1e-8, 1000);
    Psh >> (Fcc_FMTFIXED(Fcc_OPTVALUE(), 4)) \L;
    ret 0;
::EFcc
```
```output
5.0000
```

### Fcc_OPTSTATUS

$$
x_*=3,\quad f(x_*)=5
$$

Tras la minimización escalar, compruebe que el mensaje de estado no esté vacío. El texto puede variar según el idioma configurado.

Salida esperada:

```akdlang
CALL_LIB AKOPT;
CALL_LIB AKFORMAT;

Double Fcc_COST(Double $VR_X) ::
    ret ($VR_X - 3)^2 + 5;
::EFcc

Int Fcc_MAIN() ::
    Double $VR_R = Fcc_MINIMIZE1(Fcc_COST, 0, 6, 1e-8, 1000);
    Psh >> (Fcc_OPTSTATUS() != "") \L;
    ret 0;
::EFcc
```
```output
1
```
