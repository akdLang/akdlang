# AKODE

[🇺🇸 English](../../en/libraries/AKODE.md) · [🇧🇷 Português (Brasil)](../../libraries/AKODE.md) · [🇪🇸 Español](AKODE.md) · [🇫🇷 Français](../../fr-FR/libraries/AKODE.md) · [🇩🇪 Deutsch](../../de-DE/libraries/AKODE.md) · [🇯🇵 日本語](../../ja-JP/libraries/AKODE.md) · [🇨🇳 简体中文](../../zh-CN/libraries/AKODE.md)

Problemas de valor inicial, y' = f(t, y).

| Método | Una ecuación | Sistema | Orden |
|---|---|---|---:|
| Euler | `ODEEULER` | `ODEEULERSYS` | 1 |
| Euler mejorado (Heun) | `ODEHEUN` | `ODEHEUNSYS` | 2 |
| Runge-Kutta clásico | `ODERK4` | `ODERK4SYS` | 4 |
| Dormand-Prince con paso adaptativo | – | `ODEADAPT` | 5 |

- El tiempo final puede ser anterior al inicial.
- `ODEPATH` devuelve toda la trayectoria, con el tiempo en la primera columna. Una Matrix tiene hasta 8.192 elementos, por lo que (pasos + 1) × (componentes + 1) no puede superar esa cantidad.
- En `ODEADAPT`, la tolerancia es el error por paso, relativo a max(1, |y|). El error acumulado puede ser mayor.
- `ODESTEPS` informa de los pasos aceptados y `ODEREFUSED`, de los repetidos.

**Limitaciones.** Los métodos son explícitos. Los problemas rígidos requieren pasos muy pequeños y pueden detenerse en el límite.

**Errores.** Una solución que sale del intervalo de Double, paso menor que la precisión del tiempo, límite de pasos alcanzado y derivada con otra dimensión.

[Ejemplo ejecutable](../../../examples/libraries/akode.akdl) · [Todas las bibliotecas](../libraries.md)

## Funciones

<!-- funcoes -->
| Función | Devuelve | Descripción |
|---|---|---|
| `Fcc_ODEEULER(FBACK Double(Double, Double) Funcao, Double T0, Double Y0, Double T1, Int Passos)` | Double | Solución en T1 por el método de Euler |
| `Fcc_ODEHEUN(FBACK Double(Double, Double) Funcao, Double T0, Double Y0, Double T1, Int Passos)` | Double | Solución en T1 por el método de Euler mejorado |
| `Fcc_ODERK4(FBACK Double(Double, Double) Funcao, Double T0, Double Y0, Double T1, Int Passos)` | Double | Solución en T1 por Runge-Kutta de cuarto orden |
| `Fcc_ODEEULERSYS(FBACK Vector(Double, Vector) Funcao, Double T0, Vector Y0, Double T1, Int Passos)` | Vector | Sistema por el método de Euler |
| `Fcc_ODEHEUNSYS(FBACK Vector(Double, Vector) Funcao, Double T0, Vector Y0, Double T1, Int Passos)` | Vector | Sistema por el método de Euler mejorado |
| `Fcc_ODERK4SYS(FBACK Vector(Double, Vector) Funcao, Double T0, Vector Y0, Double T1, Int Passos)` | Vector | Sistema por Runge-Kutta de cuarto orden |
| `Fcc_ODEPATH(FBACK Vector(Double, Vector) Funcao, Double T0, Vector Y0, Double T1, Int Passos)` | Matrix | Trayectoria por Runge-Kutta: t y estado en cada fila |
| `Fcc_ODEADAPT(FBACK Vector(Double, Vector) Funcao, Double T0, Vector Y0, Double T1, Double Tolerancia, Int Limite)` | Vector | Sistema con paso adaptativo (Dormand-Prince 5(4)) |
| `Fcc_ODESTEPS()` | Int | Pasos aceptados en la última solución |
| `Fcc_ODEREFUSED()` | Int | Pasos repetidos por la última solución adaptativa |
<!-- fim -->

## Ejemplos resueltos

Los métodos de paso fijo aceptan entre 1 y 10 000 000 de pasos; `ODEADAPT` admite tolerancias de `1e-14` a `1`. La matriz de `ODEPATH` no puede superar 8192 elementos, incluida la columna de tiempo. La derivada debe tener la misma dimensión que el estado. Los ejemplos usan magnitudes adimensionales; seis decimales son un formato, no una garantía de precisión.

### Fcc_ODEEULER

$$
h=\frac12,\quad y_{n+1}=y_n+h y_n,\quad y_2=(1+h)^2=\frac94
$$

Para el problema adimensional de valor inicial $y'=y,\ y(0)=1$, se dan dos pasos iguales de 0 a 1. El valor exacto es $e$; los resultados son aproximaciones numéricas.

Salida esperada:

```akdlang
CALL_LIB AKODE;
CALL_LIB AKFORMAT;

Double Fcc_RATE(Double $VR_T, Double $VR_Y) ::
    ret $VR_Y;
::EFcc

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_ODEEULER(Fcc_RATE, 0, 1, 1, 2), 6) \L;
    ret 0;
::EFcc
```
```output
2.250000
```

### Fcc_ODEHEUN

$$
h=\frac12,\quad y_{n+1}=y_n\left(1+h+\frac{h^2}{2}\right),\quad y_2=\left(\frac{13}{8}\right)^2=\frac{169}{64}
$$

Para el problema adimensional de valor inicial $y'=y,\ y(0)=1$, se dan dos pasos iguales de 0 a 1. El valor exacto es $e$; los resultados son aproximaciones numéricas.

Salida esperada:

```akdlang
CALL_LIB AKODE;
CALL_LIB AKFORMAT;

Double Fcc_RATE(Double $VR_T, Double $VR_Y) ::
    ret $VR_Y;
::EFcc

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_ODEHEUN(Fcc_RATE, 0, 1, 1, 2), 6) \L;
    ret 0;
::EFcc
```
```output
2.640625
```

### Fcc_ODERK4

$$
h=\frac12,\quad R(z)=1+z+\frac{z^2}{2}+\frac{z^3}{6}+\frac{z^4}{24},\quad y_2=R(h)^2=\left(\frac{211}{128}\right)^2\approx2.717346
$$

Para el problema adimensional de valor inicial $y'=y,\ y(0)=1$, se dan dos pasos iguales de 0 a 1. El valor exacto es $e$; los resultados son aproximaciones numéricas.

Salida esperada:

```akdlang
CALL_LIB AKODE;
CALL_LIB AKFORMAT;

Double Fcc_RATE(Double $VR_T, Double $VR_Y) ::
    ret $VR_Y;
::EFcc

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_ODERK4(Fcc_RATE, 0, 1, 1, 2), 6) \L;
    ret 0;
::EFcc
```
```output
2.717346
```

### Fcc_ODEEULERSYS

$$
A=\begin{pmatrix}0&1\\-1&0\end{pmatrix},\quad h=\frac12,\quad y_2=(I+hA)^2\binom10=\binom{3/4}{-1}
$$

Para el oscilador adimensional $x'=v,\ v'=-x$, se parte de $(1,0)$ y se dan dos pasos iguales hasta el instante 1. El estado exacto es $(\cos 1,-\sin 1)$.

Salida esperada:

```akdlang
CALL_LIB AKODE;
CALL_LIB AKFORMAT;

Vector Fcc_RATE(Double $VR_T, Vector $VT_Y) ::
    Vector $VT_D[2];
    $VT_D[0] = $VT_Y[1];
    $VT_D[1] = -$VT_Y[0];
    ret $VT_D;
::EFcc

Int Fcc_MAIN() ::
    Vector $VT_Y0[2] = {1, 0};
    Vector $VT_R[1];
    $VT_R = Fcc_ODEEULERSYS(Fcc_RATE, 0, $VT_Y0, 1, 2);
    Psh >> Fcc_FMTFIXED($VT_R[0], 6) >> " " >> Fcc_FMTFIXED($VT_R[1], 6) \L;
    ret 0;
::EFcc
```
```output
0.750000 -1.000000
```

### Fcc_ODEHEUNSYS

$$
A=\begin{pmatrix}0&1\\-1&0\end{pmatrix},\quad h=\frac12,\quad y_2=\left(I+hA+\frac{h^2A^2}{2}\right)^2\binom10=\binom{33/64}{-7/8}
$$

Para el oscilador adimensional $x'=v,\ v'=-x$, se parte de $(1,0)$ y se dan dos pasos iguales hasta el instante 1. El estado exacto es $(\cos 1,-\sin 1)$.

Salida esperada:

```akdlang
CALL_LIB AKODE;
CALL_LIB AKFORMAT;

Vector Fcc_RATE(Double $VR_T, Vector $VT_Y) ::
    Vector $VT_D[2];
    $VT_D[0] = $VT_Y[1];
    $VT_D[1] = -$VT_Y[0];
    ret $VT_D;
::EFcc

Int Fcc_MAIN() ::
    Vector $VT_Y0[2] = {1, 0};
    Vector $VT_R[1];
    $VT_R = Fcc_ODEHEUNSYS(Fcc_RATE, 0, $VT_Y0, 1, 2);
    Psh >> Fcc_FMTFIXED($VT_R[0], 6) >> " " >> Fcc_FMTFIXED($VT_R[1], 6) \L;
    ret 0;
::EFcc
```
```output
0.515625 -0.875000
```

### Fcc_ODERK4SYS

$$
A=\begin{pmatrix}0&1\\-1&0\end{pmatrix},\quad h=\frac12,\quad R(Z)=I+Z+\frac{Z^2}{2}+\frac{Z^3}{6}+\frac{Z^4}{24},\quad y_2=R(hA)^2\binom10\approx\binom{0.540588}{-0.841037}
$$

Para el oscilador adimensional $x'=v,\ v'=-x$, se parte de $(1,0)$ y se dan dos pasos iguales hasta el instante 1. El estado exacto es $(\cos 1,-\sin 1)$.

Salida esperada:

```akdlang
CALL_LIB AKODE;
CALL_LIB AKFORMAT;

Vector Fcc_RATE(Double $VR_T, Vector $VT_Y) ::
    Vector $VT_D[2];
    $VT_D[0] = $VT_Y[1];
    $VT_D[1] = -$VT_Y[0];
    ret $VT_D;
::EFcc

Int Fcc_MAIN() ::
    Vector $VT_Y0[2] = {1, 0};
    Vector $VT_R[1];
    $VT_R = Fcc_ODERK4SYS(Fcc_RATE, 0, $VT_Y0, 1, 2);
    Psh >> Fcc_FMTFIXED($VT_R[0], 6) >> " " >> Fcc_FMTFIXED($VT_R[1], 6) \L;
    ret 0;
::EFcc
```
```output
0.540588 -0.841037
```

### Fcc_ODEPATH

$$
A=\begin{pmatrix}0&1\\-1&0\end{pmatrix},\quad R(Z)=I+Z+\frac{Z^2}{2}+\frac{Z^3}{6}+\frac{Z^4}{24},\quad h=\frac12,\quad P_n=(nh,x_n,v_n),\quad y_{n+1}=R(hA)y_n
$$

La trayectoria por el RK4 clásico tiene tres filas, incluido el estado inicial. Se muestran el tiempo, la posición y la velocidad en cada fila, redondeados a seis decimales.

Salida esperada:

```akdlang
CALL_LIB AKODE;
CALL_LIB AKFORMAT;

Vector Fcc_RATE(Double $VR_T, Vector $VT_Y) ::
    Vector $VT_D[2];
    $VT_D[0] = $VT_Y[1];
    $VT_D[1] = -$VT_Y[0];
    ret $VT_D;
::EFcc

Int Fcc_MAIN() ::
    Vector $VT_Y0[2] = {1, 0};
    Matrix $VT_R[1][1];
    $VT_R = Fcc_ODEPATH(Fcc_RATE, 0, $VT_Y0, 1, 2);
    Psh >> Fcc_FMTFIXED($VT_R[0][0], 6) >> " " >> Fcc_FMTFIXED($VT_R[0][1], 6) >> " " >> Fcc_FMTFIXED($VT_R[0][2], 6) \L;
    Psh >> Fcc_FMTFIXED($VT_R[1][0], 6) >> " " >> Fcc_FMTFIXED($VT_R[1][1], 6) >> " " >> Fcc_FMTFIXED($VT_R[1][2], 6) \L;
    Psh >> Fcc_FMTFIXED($VT_R[2][0], 6) >> " " >> Fcc_FMTFIXED($VT_R[2][1], 6) >> " " >> Fcc_FMTFIXED($VT_R[2][2], 6) \L;
    ret 0;
::EFcc
```
```output
0.000000 1.000000 0.000000
0.500000 0.877604 -0.479167
1.000000 0.540588 -0.841037
```

### Fcc_ODEADAPT

$$
x'=v,\quad v'=-x,\quad (x(0),v(0))=(1,0),\quad (x(1),v(1))=(\cos 1,-\sin 1)\approx(0.540302,-0.841471)
$$

El método adaptativo de Dormand–Prince utiliza una tolerancia local de `1e-10` y un límite de 1000 pasos. La tolerancia no acota el error global.

Salida esperada:

```akdlang
CALL_LIB AKODE;
CALL_LIB AKFORMAT;

Vector Fcc_RATE(Double $VR_T, Vector $VT_Y) ::
    Vector $VT_D[2];
    $VT_D[0] = $VT_Y[1];
    $VT_D[1] = -$VT_Y[0];
    ret $VT_D;
::EFcc

Int Fcc_MAIN() ::
    Vector $VT_Y0[2] = {1, 0};
    Vector $VT_R[1];
    $VT_R = Fcc_ODEADAPT(Fcc_RATE, 0, $VT_Y0, 1, 1e-10, 1000);
    Psh >> Fcc_FMTFIXED($VT_R[0], 6) >> " " >> Fcc_FMTFIXED($VT_R[1], 6) \L;
    ret 0;
::EFcc
```
```output
0.540302 -0.841471
```

### Fcc_ODESTEPS

$$
h=\frac{1-0}{4}=\frac14,\quad N_{\mathrm{accepted}}=4
$$

Tras resolver correctamente con RK4 y cuatro pasos fijos, se consulta el contador de pasos aceptados.

Salida esperada:

```akdlang
CALL_LIB AKODE;

Double Fcc_RATE(Double $VR_T, Double $VR_Y) ::
    ret $VR_Y;
::EFcc

Int Fcc_MAIN() ::
    Double $VR_R = Fcc_ODERK4(Fcc_RATE, 0, 1, 1, 4);
    Psh >> Fcc_ODESTEPS() \L;
    ret 0;
::EFcc
```
```output
4
```

### Fcc_ODEREFUSED

$$
y'=1,\quad y(0)=0,\quad y(t)=t,\quad N_{\mathrm{retried}}=0
$$

Una derivada constante no produce error de truncamiento en este ejemplo; el método adaptativo no necesita rechazar ningún paso de prueba.

Salida esperada:

```akdlang
CALL_LIB AKODE;

Vector Fcc_RATE(Double $VR_T, Vector $VT_Y) ::
    Vector $VT_D[1] = {1};
    ret $VT_D;
::EFcc

Int Fcc_MAIN() ::
    Vector $VT_Y0[1] = {0};
    Vector $VT_R[1];
    $VT_R = Fcc_ODEADAPT(Fcc_RATE, 0, $VT_Y0, 1, 1e-8, 1000);
    Psh >> Fcc_ODEREFUSED() \L;
    ret 0;
::EFcc
```
```output
0
```
