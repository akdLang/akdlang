# AKODE

[🇺🇸 English](AKODE.md) · [🇧🇷 Português (Brasil)](../../libraries/AKODE.md) · [🇪🇸 Español](../../es-ES/libraries/AKODE.md) · [🇫🇷 Français](../../fr-FR/libraries/AKODE.md) · [🇩🇪 Deutsch](../../de-DE/libraries/AKODE.md) · [🇯🇵 日本語](../../ja-JP/libraries/AKODE.md) · [🇨🇳 简体中文](../../zh-CN/libraries/AKODE.md)

Initial-value problems of the form y' = f(t, y).

| Method | One equation | System | Order |
|---|---|---|---:|
| Euler | `ODEEULER` | `ODEEULERSYS` | 1 |
| Improved Euler (Heun) | `ODEHEUN` | `ODEHEUNSYS` | 2 |
| Classical Runge-Kutta | `ODERK4` | `ODERK4SYS` | 4 |
| Dormand-Prince with adaptive step size | – | `ODEADAPT` | 5 |

- The final time may precede the initial time.
- `ODEPATH` returns the entire trajectory, with time in the first column. A Matrix has up to 8,192 elements, so (steps + 1) × (components + 1) cannot exceed that.
- In `ODEADAPT`, the tolerance is the error per step, relative to max(1, |y|). Accumulated error may be greater.
- `ODESTEPS` reports the accepted steps, and `ODEREFUSED` reports the retried steps.

**Limitations.** The methods are explicit. Stiff problems require very small steps and may stop at the limit.

**Errors.** Solution outside the Double range, step smaller than the precision of the time variable, step limit reached, and derivative of another dimension.

[Executable example](../../../examples/libraries/akode.akdl) · [All libraries](README.md)

## Functions

<!-- funcoes -->
| Function | Returns | Description |
|---|---|---|
| `Fcc_ODEEULER(FBACK Double(Double, Double) Funcao, Double T0, Double Y0, Double T1, Int Passos)` | Double | Solution at T1 by Euler's method |
| `Fcc_ODEHEUN(FBACK Double(Double, Double) Funcao, Double T0, Double Y0, Double T1, Int Passos)` | Double | Solution at T1 by the improved Euler method |
| `Fcc_ODERK4(FBACK Double(Double, Double) Funcao, Double T0, Double Y0, Double T1, Int Passos)` | Double | Solution at T1 by fourth-order Runge-Kutta |
| `Fcc_ODEEULERSYS(FBACK Vector(Double, Vector) Funcao, Double T0, Vector Y0, Double T1, Int Passos)` | Vector | System by Euler's method |
| `Fcc_ODEHEUNSYS(FBACK Vector(Double, Vector) Funcao, Double T0, Vector Y0, Double T1, Int Passos)` | Vector | System by the improved Euler method |
| `Fcc_ODERK4SYS(FBACK Vector(Double, Vector) Funcao, Double T0, Vector Y0, Double T1, Int Passos)` | Vector | System by fourth-order Runge-Kutta |
| `Fcc_ODEPATH(FBACK Vector(Double, Vector) Funcao, Double T0, Vector Y0, Double T1, Int Passos)` | Matrix | Trajectory by Runge-Kutta: t and state in each row |
| `Fcc_ODEADAPT(FBACK Vector(Double, Vector) Funcao, Double T0, Vector Y0, Double T1, Double Tolerancia, Int Limite)` | Vector | System with automatic step (Dormand-Prince 5(4)) |
| `Fcc_ODESTEPS()` | Int | Steps accepted in the last solution |
| `Fcc_ODEREFUSED()` | Int | Steps repeated by the last adaptive solution |

## Worked examples

The fixed-step methods accept 1–10,000,000 steps; `ODEADAPT` accepts a tolerance from `1e-14` to `1`. `ODEPATH` must fit within 8,192 matrix elements, including the time column. The derivative must have the same dimension as the state. The examples use dimensionless quantities; six decimal places are formatting, not a guarantee of accuracy.

### Fcc_ODEEULER

$$
h=\frac12,\quad y_{n+1}=y_n+h y_n,\quad y_2=(1+h)^2=\frac94
$$

For the dimensionless initial-value problem $y'=y,\ y(0)=1$, take two equal steps from 0 to 1. The exact value is $e$; the results below are numerical approximations.

Expected output:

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

For the dimensionless initial-value problem $y'=y,\ y(0)=1$, take two equal steps from 0 to 1. The exact value is $e$; the results below are numerical approximations.

Expected output:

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

For the dimensionless initial-value problem $y'=y,\ y(0)=1$, take two equal steps from 0 to 1. The exact value is $e$; the results below are numerical approximations.

Expected output:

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

For the dimensionless oscillator $x'=v,\ v'=-x$, start at $(1,0)$ and take two equal steps to time 1. The exact state is $(\cos 1,-\sin 1)$.

Expected output:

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

For the dimensionless oscillator $x'=v,\ v'=-x$, start at $(1,0)$ and take two equal steps to time 1. The exact state is $(\cos 1,-\sin 1)$.

Expected output:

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

For the dimensionless oscillator $x'=v,\ v'=-x$, start at $(1,0)$ and take two equal steps to time 1. The exact state is $(\cos 1,-\sin 1)$.

Expected output:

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

The classical RK4 trajectory has three rows, including the initial state. Print time, position and velocity in each row, rounded to six decimal places.

Expected output:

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

The adaptive Dormand–Prince method uses local tolerance `1e-10` and a limit of 1000 steps. The tolerance is not a bound on the global error.

Expected output:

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

After a successful fixed-step RK4 solve with four steps, read the accepted-step counter.

Expected output:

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

A constant derivative has no truncation error in this example; the adaptive solver needs no rejected trial steps.

Expected output:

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
