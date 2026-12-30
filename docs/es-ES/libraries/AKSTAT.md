# AKSTAT

[🇺🇸 English](../../en/libraries/AKSTAT.md) · [🇧🇷 Português (Brasil)](../../libraries/AKSTAT.md) · [🇪🇸 Español](AKSTAT.md) · [🇫🇷 Français](../../fr-FR/libraries/AKSTAT.md) · [🇩🇪 Deutsch](../../de-DE/libraries/AKSTAT.md) · [🇯🇵 日本語](../../ja-JP/libraries/AKSTAT.md) · [🇨🇳 简体中文](../../zh-CN/libraries/AKSTAT.md)

Medidas estadísticas de muestras en Vector.

[Ejemplo ejecutable](../../../examples/estatistica.akdl) · [Todas las bibliotecas](../libraries.md)

## Funciones

<!-- funcoes -->
| Función | Devuelve | Descripción |
|---|---|---|
| `Fcc_MEAN(Vector)` | Double | Media aritmética: Double |
| `Fcc_MEDIAN(Vector)` | Double | Mediana: Double |
| `Fcc_MODE(Vector)` | Double | Moda: Double; en empate, el menor valor (aunque todos sean únicos) |
| `Fcc_VARIANCE(Vector)` | Double | Varianza poblacional (divisor n): Double |
| `Fcc_STDDEV(Vector)` | Double | Desviación estándar poblacional: Double |
| `Fcc_MIN(Vector)` | Double | Valor menor: Double |
| `Fcc_MAX(Vector)` | Double | Valor mayor: Double |
| `Fcc_SUM(Vector)` | Double | Suma compensada: Double |
| `Fcc_PERCENTILE(Vector, Double)` | Double | Percentil p entre 0 y 100; interpolación lineal h=(n-1)p/100 |
| `Fcc_COVARIANCE(Vector, Vector)` | Double | Covarianza poblacional: Double |
| `Fcc_CORRELATION(Vector, Vector)` | Double | Correlación de Pearson: Double; ninguno constante |
| `Fcc_REGRESSION(Vector, Vector)` | Vector | Regresión lineal y=a*x+b; devuelve Vector [a,b]; x no constante |
| `Fcc_GEOMEAN(Vector)` | Double | Media geométrica; valores estrictamente positivos |
| `Fcc_HARMEAN(Vector)` | Double | Media armónica; valores estrictamente positivos |
| `Fcc_QUARTILE(Vector, Int)` | Double | Cuartil 0 a 4, equivale al percentil 25q |
| `Fcc_SAMPLEVAR(Vector)` | Double | Varianza muestral (n-1): Double; n>=2 |
| `Fcc_SAMPLESTD(Vector)` | Double | Desviación estándar muestral: Double; n>=2 |
<!-- fim -->

## Ejemplos resueltos

Todos los ejemplos usan datos finitos y adimensionales. La varianza y la covarianza poblacionales dividen por n; la varianza muestral divide por n−1. Si los datos tienen unidades, la media y la desviación típica conservan dichas unidades, la varianza tiene la unidad al cuadrado, la covarianza tiene el producto de ambas unidades y la correlación de Pearson es adimensional. La regresión devuelve [pendiente, ordenada en el origen]. En caso de empate, la moda selecciona el menor valor. Los seis decimales corresponden al formato de visualización, no a una garantía de exactitud.

En las fórmulas, los paréntesis en un índice indican el orden ascendente: x₍₁₎ ≤ … ≤ x₍ₙ₎. Los símbolos xᵢ e yᵢ sin paréntesis representan observaciones emparejadas en su orden original.

### Fcc_MEAN

$$
\begin{gathered}
\bar x=\frac1n\sum_{i=1}^{n}x_i \\
\bar x=\frac{1+2+3+4}{4}=2.5 
\end{gathered}
$$

- **Cálculo:** (1+2+3+4)/4 = 2.5.
- **Dominio del ejemplo:** Vector no vacío de valores reales finitos.

Salida esperada:

```akdlang
CALL_LIB AKSTAT;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Vector $VT_X[4] = {1, 2, 3, 4};
    Psh >> Fcc_FMTFIXED(Fcc_MEAN($VT_X), 6) \L;
    ret 0;
::EFcc
```
```output
2.500000
```

### Fcc_MEDIAN

$$
\begin{gathered}
\operatorname{Md}(x)=\begin{cases}x_{((n+1)/2)}&n\equiv1\pmod2\\\frac{x_{(n/2)}+x_{(n/2+1)}}2&n\equiv0\pmod2\end{cases} \\
\operatorname{Md}(1,2,4,8)=\frac{2+4}2=3 
\end{gathered}
$$

- **Cálculo:** (2+4)/2 = 3.
- **Dominio del ejemplo:** Vector no vacío de valores reales finitos.

Salida esperada:

```akdlang
CALL_LIB AKSTAT;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Vector $VT_X[4] = {1, 2, 4, 8};
    Psh >> Fcc_FMTFIXED(Fcc_MEDIAN($VT_X), 6) \L;
    ret 0;
::EFcc
```
```output
3.000000
```

### Fcc_MODE

$$
\begin{gathered}
\operatorname{Mo}(x)=\min\left\{v:\#\{i:x_i=v\}=\max_{u\in x}\#\{i:x_i=u\}\right\} \\
\operatorname{Mo}(3,2,3,2)=2 
\end{gathered}
$$

- **Cálculo:** freq(2)=freq(3)=2; min{2,3}=2.
- **Dominio del ejemplo:** Vector no vacío de valores reales finitos.

Salida esperada:

```akdlang
CALL_LIB AKSTAT;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Vector $VT_X[4] = {3, 2, 3, 2};
    Psh >> Fcc_FMTFIXED(Fcc_MODE($VT_X), 6) \L;
    ret 0;
::EFcc
```
```output
2.000000
```

### Fcc_VARIANCE

$$
\begin{gathered}
\sigma^2=\frac1n\sum_{i=1}^n(x_i-\bar x)^2 \\
\sigma^2(1,2,3)=\frac{1+0+1}3=\frac23 
\end{gathered}
$$

- **Cálculo:** μ=2; σ²=((1−2)²+(2−2)²+(3−2)²)/3=2/3.
- **Dominio del ejemplo:** Vector no vacío de valores reales finitos.

Salida esperada:

```akdlang
CALL_LIB AKSTAT;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Vector $VT_X[3] = {1, 2, 3};
    Psh >> Fcc_FMTFIXED(Fcc_VARIANCE($VT_X), 6) \L;
    ret 0;
::EFcc
```
```output
0.666667
```

### Fcc_STDDEV

$$
\begin{gathered}
\sigma=\sqrt{\frac1n\sum_{i=1}^n(x_i-\bar x)^2} \\
\sigma(1,2,3)=\sqrt{\frac23} 
\end{gathered}
$$

- **Cálculo:** σ=√(2/3)≈0.816497.
- **Dominio del ejemplo:** Vector no vacío de valores reales finitos.

Salida esperada:

```akdlang
CALL_LIB AKSTAT;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Vector $VT_X[3] = {1, 2, 3};
    Psh >> Fcc_FMTFIXED(Fcc_STDDEV($VT_X), 6) \L;
    ret 0;
::EFcc
```
```output
0.816497
```

### Fcc_MIN

$$
\begin{gathered}
m=\min_{1\le i\le n}x_i \\
\min(4,-2,7)=-2 
\end{gathered}
$$

- **Cálculo:** min{4,−2,7}=−2.
- **Dominio del ejemplo:** Vector no vacío de valores reales finitos.

Salida esperada:

```akdlang
CALL_LIB AKSTAT;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Vector $VT_X[3] = {4, -2, 7};
    Psh >> Fcc_FMTFIXED(Fcc_MIN($VT_X), 6) \L;
    ret 0;
::EFcc
```
```output
-2.000000
```

### Fcc_MAX

$$
\begin{gathered}
m=\max_{1\le i\le n}x_i \\
\max(4,-2,7)=7 
\end{gathered}
$$

- **Cálculo:** max{4,−2,7}=7.
- **Dominio del ejemplo:** Vector no vacío de valores reales finitos.

Salida esperada:

```akdlang
CALL_LIB AKSTAT;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Vector $VT_X[3] = {4, -2, 7};
    Psh >> Fcc_FMTFIXED(Fcc_MAX($VT_X), 6) \L;
    ret 0;
::EFcc
```
```output
7.000000
```

### Fcc_SUM

$$
\begin{gathered}
S=\sum_{i=1}^n x_i \\
1.5+2.25-0.5=3.25 
\end{gathered}
$$

- **Cálculo:** 1.5+2.25−0.5=3.25.
- **Dominio del ejemplo:** Vector no vacío de valores reales finitos.

Salida esperada:

```akdlang
CALL_LIB AKSTAT;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Vector $VT_X[3] = {1.5, 2.25, -0.5};
    Psh >> Fcc_FMTFIXED(Fcc_SUM($VT_X), 6) \L;
    ret 0;
::EFcc
```
```output
3.250000
```

### Fcc_PERCENTILE

$$
\begin{gathered}
h=(n-1)p/100,\ j=\lfloor h\rfloor,\ t=h-j;\quad Q(p)=(1-t)x_{(j+1)}+t x_{(\min(j+2,n))} \\
 Q(25)=10+0.75(20-10)=17.5 
\end{gathered}
$$

- **Cálculo:** h=(4−1)·25/100=0.75; 10+0.75(20−10)=17.5.
- **Dominio del ejemplo:** Vector no vacío; 0 ≤ p ≤ 100.

Salida esperada:

```akdlang
CALL_LIB AKSTAT;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Vector $VT_X[4] = {10, 20, 30, 40};
    Psh >> Fcc_FMTFIXED(Fcc_PERCENTILE($VT_X, 25.0), 6) \L;
    ret 0;
::EFcc
```
```output
17.500000
```

### Fcc_COVARIANCE

$$
\begin{gathered}
\operatorname{cov}(X,Y)=\frac1n\sum_{i=1}^n(x_i-\bar x)(y_i-\bar y) \\
\operatorname{cov}(X,Y)=\frac{2+0+2}{3}=\frac43 
\end{gathered}
$$

- **Cálculo:** μₓ=2; μᵧ=4; cov(X,Y)=((−1)(−2)+0+1·2)/3=4/3.
- **Dominio del ejemplo:** Dos vectores no vacíos de la misma longitud.

Salida esperada:

```akdlang
CALL_LIB AKSTAT;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Vector $VT_X[3] = {1, 2, 3};
    Vector $VT_Y[3] = {2, 4, 6};
    Psh >> Fcc_FMTFIXED(Fcc_COVARIANCE($VT_X, $VT_Y), 6) \L;
    ret 0;
::EFcc
```
```output
1.333333
```

### Fcc_CORRELATION

$$
\begin{gathered}
r=\frac{\operatorname{cov}(X,Y)}{\sigma_X\sigma_Y} \\
 r=\frac{-2/3}{2/3}=-1 
\end{gathered}
$$

- **Cálculo:** cov(X,Y)=−2/3; σₓ=σᵧ=√(2/3); r=−1.
- **Dominio del ejemplo:** Dos vectores de la misma longitud; ninguno es constante.

Salida esperada:

```akdlang
CALL_LIB AKSTAT;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Vector $VT_X[3] = {1, 2, 3};
    Vector $VT_Y[3] = {3, 2, 1};
    Psh >> Fcc_FMTFIXED(Fcc_CORRELATION($VT_X, $VT_Y), 6) \L;
    ret 0;
::EFcc
```
```output
-1.000000
```

### Fcc_REGRESSION

$$
\begin{gathered}
a=\frac{\sum_i(x_i-\bar x)(y_i-\bar y)}{\sum_i(x_i-\bar x)^2},\quad b=\bar y-a\bar x \\
 (a,b)=(2,1) 
\end{gathered}
$$

- **Cálculo:** Y=2X+1; a=2; b=1.
- **Dominio del ejemplo:** Dos vectores de la misma longitud; X no es constante.

Salida esperada:

```akdlang
CALL_LIB AKSTAT;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Vector $VT_X[3] = {1, 2, 3};
    Vector $VT_Y[3] = {3, 5, 7};
    Vector $VT_MODEL = Fcc_REGRESSION($VT_X, $VT_Y);
    Psh >> Fcc_FMTFIXED($VT_MODEL[0], 6) \L;
    Psh >> Fcc_FMTFIXED($VT_MODEL[1], 6) \L;
    ret 0;
::EFcc
```
```output
2.000000
1.000000
```

### Fcc_GEOMEAN

$$
\begin{gathered}
G=\left(\prod_{i=1}^n x_i\right)^{1/n} \\
 G(1,4,16)=\sqrt[3]{64}=4 
\end{gathered}
$$

- **Cálculo:** (1·4·16)^(1/3)=4.
- **Dominio del ejemplo:** Todos los valores son estrictamente positivos.

Salida esperada:

```akdlang
CALL_LIB AKSTAT;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Vector $VT_X[3] = {1, 4, 16};
    Psh >> Fcc_FMTFIXED(Fcc_GEOMEAN($VT_X), 6) \L;
    ret 0;
::EFcc
```
```output
4.000000
```

### Fcc_HARMEAN

$$
\begin{gathered}
H=\frac n{\sum_{i=1}^n 1/x_i} \\
 H(2,4)=\frac2{1/2+1/4}=\frac83 
\end{gathered}
$$

- **Cálculo:** 2/(1/2+1/4)=8/3.
- **Dominio del ejemplo:** Todos los valores son estrictamente positivos.

Salida esperada:

```akdlang
CALL_LIB AKSTAT;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Vector $VT_X[2] = {2, 4};
    Psh >> Fcc_FMTFIXED(Fcc_HARMEAN($VT_X), 6) \L;
    ret 0;
::EFcc
```
```output
2.666667
```

### Fcc_QUARTILE

$$
\begin{gathered}
Q_q=Q(25q) \\
 Q_3=30+0.25(40-30)=32.5 
\end{gathered}
$$

- **Cálculo:** p=25·3=75; h=2.25; 30+0.25(40−30)=32.5.
- **Dominio del ejemplo:** Vector no vacío; q ∈ ℤ, 0 ≤ q ≤ 4.

Salida esperada:

```akdlang
CALL_LIB AKSTAT;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Vector $VT_X[4] = {10, 20, 30, 40};
    Psh >> Fcc_FMTFIXED(Fcc_QUARTILE($VT_X, 3), 6) \L;
    ret 0;
::EFcc
```
```output
32.500000
```

### Fcc_SAMPLEVAR

$$
\begin{gathered}
s^2=\frac1{n-1}\sum_{i=1}^n(x_i-\bar x)^2 \\
 s^2(1,2,3)=\frac{1+0+1}{2}=1 
\end{gathered}
$$

- **Cálculo:** s²=(1+0+1)/(3−1)=1.
- **Dominio del ejemplo:** n ≥ 2.

Salida esperada:

```akdlang
CALL_LIB AKSTAT;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Vector $VT_X[3] = {1, 2, 3};
    Psh >> Fcc_FMTFIXED(Fcc_SAMPLEVAR($VT_X), 6) \L;
    ret 0;
::EFcc
```
```output
1.000000
```

### Fcc_SAMPLESTD

$$
\begin{gathered}
s=\sqrt{\frac1{n-1}\sum_{i=1}^n(x_i-\bar x)^2} \\
 s(1,2,3)=1 
\end{gathered}
$$

- **Cálculo:** s=√((1+0+1)/(3−1))=1.
- **Dominio del ejemplo:** n ≥ 2.

Salida esperada:

```akdlang
CALL_LIB AKSTAT;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Vector $VT_X[3] = {1, 2, 3};
    Psh >> Fcc_FMTFIXED(Fcc_SAMPLESTD($VT_X), 6) \L;
    ret 0;
::EFcc
```
```output
1.000000
```
