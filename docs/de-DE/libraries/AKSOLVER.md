# AKSOLVER

[🇺🇸 English](../../en/libraries/AKSOLVER.md) · [🇧🇷 Português (Brasil)](../../libraries/AKSOLVER.md) · [🇪🇸 Español](../../es-ES/libraries/AKSOLVER.md) · [🇫🇷 Français](../../fr-FR/libraries/AKSOLVER.md) · [🇩🇪 Deutsch](AKSOLVER.md) · [🇯🇵 日本語](../../ja-JP/libraries/AKSOLVER.md) · [🇨🇳 简体中文](../../zh-CN/libraries/AKSOLVER.md)

Nullstellen von Funktionen sowie lineare und nichtlineare Gleichungssysteme. Der Vertrag des jeweiligen Verfahrens ist in [AKSOLVER.md (Original)](../../../AKSOLVER.md) dokumentiert.

[Ausführbares Beispiel](../../../examples/gauss.akdl) · [Alle Bibliotheken](../libraries.md)

## Funktionen

| Funktion | Rückgabewert | Beschreibung |
|---|---|---|
| `Fcc_LUDET(Matrix)` | Double | Berechnet die Determinante aus Fcc_LU, einschließlich des Vorzeichens der Permutationen. |
| `Fcc_LUSOLVE(Matrix, Vector)` | Vector | Löst Ax=b mit der von Fcc_LU gelieferten Faktormatrix. |
| `Fcc_JACOBI(Matrix A, Vector B, Vector X0, Double Tol, Int MaxIter)` | Vector | Löst Ax=B nach Jacobi ab X0. Verlangt eine positive endliche Toleranz, ein positives MaxIter und eine sichere Diagonale. Prüft das Residuum in Double. |
| `Fcc_GAUSSSEIDEL(Matrix A, Vector B, Vector X0, Double Tol, Int MaxIter)` | Vector | Löst Ax=B nach dem sequenziellen Gauß-Seidel-Verfahren ab X0. Verlangt eine positive endliche Toleranz, ein positives MaxIter und eine sichere Diagonale. Prüft das Residuum in Double. |
| `Fcc_LU(Matrix)` | Matrix | Zerlegt PA=LU mit partieller Pivotisierung. Die letzte Spalte enthält die Permutation. |
| `Fcc_RANK(Matrix)` | Int | Numerischer Rang mit relativer Schwelle je Spalte. |
| `Fcc_RREF(Matrix)` | Matrix | Reduzierte Stufenform einer quadratischen oder rechteckigen Matrix. |
| `Fcc_GAUSSJORDAN(Matrix, Vector)` | Vector | Löst Ax=b nach Gauß-Jordan mit partieller Pivotisierung und eindeutiger Lösung. |
| `Fcc_NEWTONSYSTEM(Str Func, Vector X0, Double Tol, Int MaxIter)` | Vector | Mehrdimensionales Newton-Verfahren mit dem wörtlichen Namen einer Vector(Vector)-Funktion, zentraler Jacobi-Matrix und absoluter Toleranz je Gleichung. |
| `Fcc_NEWTON(Str, Number, Number, Int)` | Double | Newton-Raphson mit Double(Double)-Funktion, Toleranz und Iterationsgrenze |
| `Fcc_BISECTION(Str, Number, Number, Number, Int)` | Double | Bisektion mit Double(Double)-Funktion, Toleranz und Iterationsgrenze |
| `Fcc_SECANT(Str, Number, Number, Number, Int)` | Double | Sekantenverfahren mit Double(Double)-Funktion, zwei Schätzwerten, Toleranz und Iterationsgrenze |

## Durchgerechnete Beispiele

### Fcc_LUDET

$$
\begin{gathered}PA=LU,\quad \det(A)=(-1)^s\prod_{i=1}^n U_{ii}\\A=\begin{pmatrix}0&2\\3&4\end{pmatrix},\ s=1,\ U_{11}=3,\ U_{22}=2\\\det(A)=-6\end{gathered}
$$

Determinante aus einer unveränderten, von Fcc_LU zurückgegebenen Faktorisierung; s ist die Zahl der Zeilenvertauschungen. Die ungerade Permutation führt zu einem negativen Vorzeichen. Singuläre oder numerisch singuläre Matrizen führen bei der Faktorisierung zu einem Fehler; ebenso eine Determinante außerhalb des Wertebereichs oder veränderte Faktoren.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKSOLVER;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Matrix $VT_A[2][2] = {{0,2},{3,4}};
    Psh >> Fcc_FMTFIXED(Fcc_LUDET(Fcc_LU($VT_A)), 6) \L;
    ret 0;
::EFcc
```
```output
-6.000000
```

### Fcc_LUSOLVE

$$
\begin{gathered}PA=LU,\quad Ly=Pb,\quad Ux=y\\A=\begin{pmatrix}0&2\\3&4\end{pmatrix},\ b=\begin{pmatrix}4\\11\end{pmatrix}\\x=\begin{pmatrix}1\\2\end{pmatrix},\quad Ax=b\end{gathered}
$$

Verwenden Sie ein echtes, unverändertes Fcc_LU-Faktorisierungsobjekt mit einer endlichen rechten Seite passender Länge wieder. Die ursprüngliche Matrix bleibt intern erhalten; das Residuum der Lösung wird geprüft. Ein kleines Residuum garantiert bei schlecht konditionierten Systemen keine Genauigkeit.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKSOLVER;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Matrix $VT_A[2][2] = {{0,2},{3,4}};
    Vector $VT_B[2] = {4,11};
    Vector $VT_X = Fcc_LUSOLVE(Fcc_LU($VT_A), $VT_B);
    Psh >> Fcc_FMTFIXED($VT_X[0], 6) >> " " >> Fcc_FMTFIXED($VT_X[1], 6) \L;
    ret 0;
::EFcc
```
```output
1.000000 2.000000
```

### Fcc_JACOBI

$$
\begin{gathered}x_i^{(k+1)}=\frac{b_i-\sum_{j\ne i}a_{ij}x_j^{(k)}}{a_{ii}}\\A=\begin{pmatrix}4&1\\1&3\end{pmatrix},\ b=(6,7)^T,\ x^{(0)}=(0,0)^T\\x^{(1)}=(3/2,7/3)^T,\quad x^{(k)}\to(1,2)^T\end{gathered}
$$

Alle neuen Komponenten verwenden die vorherige Iteration. A muss quadratisch sein (Ordnung 1–90) und eine numerisch sichere Diagonale haben; die Vektorgrößen müssen übereinstimmen. Endliche positive Toleranz und positive Iterationsgrenze. Strikte Diagonaldominanz ist hinreichend, aber nicht notwendig. Bei fehlender Konvergenz wird ein Fehler statt einer Teillösung ausgegeben.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKSOLVER;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Matrix $VT_A[2][2] = {{4,1},{1,3}};
    Vector $VT_B[2] = {6,7};
    Vector $VT_X0[2] = {0,0};
    Vector $VT_X = Fcc_JACOBI($VT_A, $VT_B, $VT_X0, 1e-12, 1000);
    Psh >> Fcc_FMTFIXED($VT_X[0], 6) >> " " >> Fcc_FMTFIXED($VT_X[1], 6) \L;
    ret 0;
::EFcc
```
```output
1.000000 2.000000
```

### Fcc_GAUSSSEIDEL

$$
\begin{gathered}x_i^{(k+1)}=\frac{b_i-\sum_{j<i}a_{ij}x_j^{(k+1)}-\sum_{j>i}a_{ij}x_j^{(k)}}{a_{ii}}\\A=\begin{pmatrix}4&1\\1&3\end{pmatrix},\ b=(6,7)^T,\ x^{(0)}=(0,0)^T\\x^{(1)}=(3/2,11/6)^T,\quad x^{(k)}\to(1,2)^T\end{gathered}
$$

Aktualisiert die Komponenten der Reihe nach und verwendet neue Werte sofort. Dieselben Dimensions-, Diagonal- und Toleranzanforderungen wie bei Jacobi. Konvergenz hängt von A und der Reihenfolge ab; Residuum und Änderung werden geprüft, außer ein exakt berechnetes Nullresiduum genügt.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKSOLVER;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Matrix $VT_A[2][2] = {{4,1},{1,3}};
    Vector $VT_B[2] = {6,7};
    Vector $VT_X0[2] = {0,0};
    Vector $VT_X = Fcc_GAUSSSEIDEL($VT_A, $VT_B, $VT_X0, 1e-12, 1000);
    Psh >> Fcc_FMTFIXED($VT_X[0], 6) >> " " >> Fcc_FMTFIXED($VT_X[1], 6) \L;
    ret 0;
::EFcc
```
```output
1.000000 2.000000
```

### Fcc_LU

$$
\begin{gathered}PA=LU,\quad A=\begin{pmatrix}0&2\\3&4\end{pmatrix},\ P=\begin{pmatrix}0&1\\1&0\end{pmatrix}\\L=I_2,\quad U=\begin{pmatrix}3&4\\0&2\end{pmatrix},\quad p=(1,0)\\F=\begin{pmatrix}3&4&1\\0&2&0\end{pmatrix}\end{gathered}
$$

Partielle Pivotisierung liefert n mal n+1 Zellen (Ordnung 1–90). Untere Einträge speichern L ohne Einheitsdiagonale; Diagonale und obere Einträge speichern U; die letzte Spalte enthält nullbasierte Permutationsindizes. Die Faktorisierung enthält private Metadaten; nicht bearbeiten oder rekonstruieren. Singuläre oder unsichere Pivots verursachen einen Fehler.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKSOLVER;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Matrix $VT_A[2][2] = {{0,2},{3,4}};
    Psh >> Fcc_LU($VT_A) \L;
    ret 0;
::EFcc
```
```output
[[3, 4, 1], [0, 2, 0]]
```

### Fcc_RANK

$$
\begin{gathered}\operatorname{rank}(A)=\#\{\text{pivots}\}\\A=\begin{pmatrix}1&2&3\\2&4&6\end{pmatrix},\quad R_2=2R_1\\\operatorname{rank}(A)=1\end{gathered}
$$

Der numerische Rang ist die Anzahl akzeptierter Pivots, nicht unbedingt der exakte algebraische Rang nahe der relativen Schwelle. Endliche, auch rechteckige Matrix mit höchstens 8192 Einträgen. Ein kleiner von null verschiedener Pivot kann verworfen werden.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKSOLVER;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Matrix $VT_A[2][3] = {{1,2,3},{2,4,6}};
    Psh >> Fcc_RANK($VT_A) \L;
    ret 0;
::EFcc
```
```output
1
```

### Fcc_RREF

$$
\begin{gathered}A=\begin{pmatrix}1&2&3\\2&4&6\end{pmatrix}\\R_2\gets R_2-2R_1\quad\Longrightarrow\quad\operatorname{rref}(A)=\begin{pmatrix}1&2&3\\0&0&0\end{pmatrix}\end{gathered}
$$

Die reduzierte Zeilenstufenform behält das Matrixformat bei, mit partieller Pivotisierung und relativer numerischer Schwelle. Endliche rechteckige Matrizen mit höchstens 8192 Einträgen. Nahe der Schwelle können numerischer Rang und Idempotenz unzuverlässig sein.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKSOLVER;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Matrix $VT_A[2][3] = {{1,2,3},{2,4,6}};
    Psh >> Fcc_RREF($VT_A) \L;
    ret 0;
::EFcc
```
```output
[[1, 2, 3], [0, 0, 0]]
```

### Fcc_GAUSSJORDAN

$$
\begin{gathered}[A\mid b]=\left(\begin{array}{cc|c}0&2&4\\3&4&11\end{array}\right)\\\operatorname{rref}([A\mid b])=\left(\begin{array}{cc|c}1&0&1\\0&1&2\end{array}\right),\quad x=(1,2)^T\end{gathered}
$$

Reduziert ein erweitertes Gleichungssystem zur Bestimmung seiner eindeutigen Lösung. A darf rechteckig sein (höchstens 8192 Einträge); b muss zu den Zeilen passen. Widersprüchliche oder unterbestimmte Systeme und numerisch unsichere Ergebnisse verursachen einen Fehler. Ein kleines Residuum allein begrenzt den Fehler nicht.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKSOLVER;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Matrix $VT_A[2][2] = {{0,2},{3,4}};
    Vector $VT_B[2] = {4,11};
    Vector $VT_X = Fcc_GAUSSJORDAN($VT_A, $VT_B);
    Psh >> Fcc_FMTFIXED($VT_X[0], 6) >> " " >> Fcc_FMTFIXED($VT_X[1], 6) \L;
    ret 0;
::EFcc
```
```output
1.000000 2.000000
```

### Fcc_NEWTONSYSTEM

$$
\begin{gathered}J(x_k)\Delta_k=-F(x_k),\quad x_{k+1}=x_k+\Delta_k\\F(x,y)=\begin{pmatrix}x^2+y^2-25\\x-y-1\end{pmatrix}\\F(4,3)=(0,0)^T,\quad x_0=(3,2)^T\end{gathered}
$$

Newton löst ein lineares System mit numerisch geschätzter Jacobi-Matrix (keine explizite Inverse). Ein literaler Name bezeichnet eine deterministische Vector(Vector)-Rückruffunktion passender Größe (1–90); endliche positive Toleranz und positive Iterationsgrenze. Der Startpunkt ist entscheidend; keine Garantie für eine eindeutige Nullstelle. Gleichungen mit unterschiedlichen Einheiten skalieren.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKSOLVER;
CALL_LIB AKFORMAT;

Vector Fcc_SYSTEM(Vector $VT_X) ::
    Vector $VT_F[2];
    $VT_F[0] = $VT_X[0]*$VT_X[0] + $VT_X[1]*$VT_X[1] - 25;
    $VT_F[1] = $VT_X[0] - $VT_X[1] - 1;
    ret $VT_F;
::EFcc

Int Fcc_MAIN() ::
    Vector $VT_X0[2] = {3,2};
    Vector $VT_X = Fcc_NEWTONSYSTEM("Fcc_SYSTEM", $VT_X0, 1e-12, 100);
    Psh >> Fcc_FMTFIXED($VT_X[0], 6) >> " " >> Fcc_FMTFIXED($VT_X[1], 6) \L;
    ret 0;
::EFcc
```
```output
4.000000 3.000000
```

### Fcc_NEWTON

$$
\begin{gathered}D_hf(x)\approx\frac{f(x+h)-f(x-h)}{2h},\quad x_{k+1}=x_k-\frac{f(x_k)}{D_hf(x_k)}\\f(x)=x^2-2,\quad x_0=1,\quad x_k\to\sqrt2\approx1.414214\end{gathered}
$$

Newton verwendet eine zentrale numerische Ableitung (tatsächlicher Abstand darstellbarer Stützstellen) einer deterministischen Double(Double)-Rückruffunktion mit literalem Namen. Endliche positive Toleranz und 1–100.000 Iterationen. Erfordert Glattheit nahe der gesuchten Nullstelle und sichere Auswertungen; kann scheitern oder zu einer anderen Nullstelle konvergieren. Ergebnis auf sechs Nachkommastellen gerundet.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKSOLVER;
CALL_LIB AKFORMAT;

Double Fcc_F(Double $VR_X) ::
    ret $VR_X * $VR_X - 2;
::EFcc

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_NEWTON("Fcc_F", 1, 1e-12, 50), 6) \L;
    ret 0;
::EFcc
```
```output
1.414214
```

### Fcc_BISECTION

$$
\begin{gathered}f(a_k)f(b_k)<0,\quad m_k=a_k+(b_k-a_k)/2\\f(x)=x^2-2,\quad [a_0,b_0]=[0,2],\quad m_0=1\\{}[a_1,b_1]=[1,2],\quad m_k\to\sqrt2\approx1.414214\end{gathered}
$$

Wählt in jeder Iteration die Hälfte mit Vorzeichenwechsel oder gibt eine exakt berechnete Nullstelle zurück. Double(Double)-Rückruffunktion mit literalem Namen, geordnete endliche Intervallgrenzen, stetige Funktion und endliche positive Toleranz; 1–100.000 Iterationen. Ein Vorzeichenwechsel an einer Unstetigkeitsstelle beweist keine Nullstelle. Vorzeichen werden ohne Multiplikation verglichen.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKSOLVER;
CALL_LIB AKFORMAT;

Double Fcc_F(Double $VR_X) ::
    ret $VR_X * $VR_X - 2;
::EFcc

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_BISECTION("Fcc_F", 0, 2, 1e-12, 100), 6) \L;
    ret 0;
::EFcc
```
```output
1.414214
```

### Fcc_SECANT

$$
\begin{gathered}x_{k+1}=x_k-f(x_k)\frac{x_k-x_{k-1}}{f(x_k)-f(x_{k-1})}\\f(x)=x^2-2,\quad x_0=0,\ x_1=2,\ x_2=1\\x_k\to\sqrt2\approx1.414214\end{gathered}
$$

Schätzt die Steigung aus zwei verschiedenen Punkten, ohne einen Vorzeichenwechsel zu verlangen. Double(Double)-Rückruffunktion mit literalem Namen, endliche Startpunkte, endliche positive Toleranz und 1–100.000 Iterationen. Kann das Intervall verlassen; schlecht konditionierte Steigungen, fehlende Konvergenz oder ungültige Auswertungen verursachen einen Fehler.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKSOLVER;
CALL_LIB AKFORMAT;

Double Fcc_F(Double $VR_X) ::
    ret $VR_X * $VR_X - 2;
::EFcc

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_SECANT("Fcc_F", 0, 2, 1e-12, 100), 6) \L;
    ret 0;
::EFcc
```
```output
1.414214
```
