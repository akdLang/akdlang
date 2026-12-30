# AKQUALY

[🇺🇸 English](../../en/libraries/AKQUALY.md) · [🇧🇷 Português (Brasil)](../../libraries/AKQUALY.md) · [🇪🇸 Español](AKQUALY.md) · [🇫🇷 Français](../../fr-FR/libraries/AKQUALY.md) · [🇩🇪 Deutsch](../../de-DE/libraries/AKQUALY.md) · [🇯🇵 日本語](../../ja-JP/libraries/AKQUALY.md) · [🇨🇳 简体中文](../../zh-CN/libraries/AKQUALY.md)

Pruebas y evidencias de calidad escritas en akdLang. Importe con `CALL_LIB AKQUALY;`.

- `Qualy` es un objeto de biblioteca con semántica de referencia, gestionado por el recolector. Cada `Fcc_SUITE` crea una suite independiente; asignar una variable a otra comparte la misma suite.
- `CHECK` registra la condición, que el programa ya ha evaluado. Las funciones `ASSERT...` devuelven Bool sin interrumpir el proceso; para registrarlas, utilice `CHECK` o devuelva el Bool de una callback de `TEST`. La instrucción del lenguaje `ASSERT` conserva su comportamiento original: un fallo fatal termina con código 2 y AKQUALY no lo captura.
- `TEST` recibe el nombre de la función Bool() sin paréntesis (FBACK); la ejecuta inmediatamente y mide su tiempo monotónico. `TESTWITH` recibe tres callbacks Bool(), ejecutando antes, caso y después en ese orden. Si antes falla, no ejecuta el caso; después todavía se llama. Cualquier retorno falso hace que el caso falle. Un fallo fatal de ejecución interrumpe todas las llamadas.
- `CHECK` y `SKIP` registran duración 0, puesto que no ejecutan código de prueba. `TESTDURATION` solo mide la suma de las llamadas en nanosegundos. Los informes JUnit utilizan segundos con nueve decimales.
- `TESTEXIT` devuelve 0 si hay al menos un aprobado y ningún fallo; devuelve 1 para cualquier fallo, suite vacía o exclusivamente omitida. Devuelva ese código en `Fcc_MAIN`. Para prohibir casos omitidos en CI, compruebe también `TESTSKIPPED`.
- Las comparaciones Int son exactas (64 bits); Str compara bytes UTF-8, sin normalización. `ASSERTNEAR` utiliza diferencia absoluta en precisión extendida, admite tolerancia finita no negativa y rechaza NaN, infinito y tolerancia no válida. Para comparar referencias nulas, utilice `ASSERTTRUE(Objeto==NULL)`.
- Límites: 1024 casos por suite, nombres únicos no vacíos de hasta 256 bytes, motivos de hasta 1024 bytes. `SKIP` exige un motivo no vacío. Los nombres y motivos deben ser UTF-8 representable en XML 1.0, sin caracteres de control prohibidos. Las infracciones son errores de ejecución; un `Qualy` nulo también es un error.
- `REPORTJSON` y `REPORTJUNIT` escriben instantáneas atómicas en la ruta indicada y devuelven Bool. Después de un fallo, `QUALYERR` indica el motivo; cualquier escritura correcta limpia ese error. El JSON incluye casos, estado, motivo y duración en nanosegundos. El XML escapa contenido no confiable; los informes no se generan automáticamente y el programa debe comprobar los errores de escritura.
- Esta primera API no implementa descubrimiento de archivos, ejecución paralela, mocks automáticos, interceptación de errores fatales, aislamiento de procesos ni tiempo límite. Para pruebas de procesos con fallo fatal, utilice un ejecutor externo. Para parametrizar, itere con FOR y asigne nombres diferentes a los casos.

[Ejemplo ejecutable](../../../examples/quality/akqualy.akdl) · [Todas las bibliotecas](../libraries.md)

## Funciones

<!-- funcoes -->
| Función | Devuelve | Descripción |
|---|---|---|
| `Fcc_SUITE(Str Nome)` | Qualy | Crea una suite independiente |
| `Fcc_CHECK(Qualy Suite, Str Nome, Bool Condicao, Str Mensagem)` | Bool | Registra un caso y devuelve la condición |
| `Fcc_TEST(Qualy Suite, Str Nome, FBACK Bool() Caso)` | Bool | Ejecuta un callback Bool y registra el resultado |
| `Fcc_TESTWITH(Qualy Suite, Str Nome, FBACK Bool() Antes, FBACK Bool() Caso, FBACK Bool() Depois)` | Bool | Ejecuta preparación, prueba y cierre |
| `Fcc_SKIP(Qualy Suite, Str Nome, Str Motivo)` | Void | Registra un caso omitido con motivo |
| `Fcc_TESTCOUNT(Qualy Suite)` | Int | Número de casos registrados |
| `Fcc_TESTPASSED(Qualy Suite)` | Int | Número de casos aprobados |
| `Fcc_TESTFAILED(Qualy Suite)` | Int | Número de casos fallidos |
| `Fcc_TESTSKIPPED(Qualy Suite)` | Int | Número de casos omitidos |
| `Fcc_TESTEXIT(Qualy Suite)` | Int | Cero si hay al menos un caso aprobado y ninguno fallido; uno en otro caso |
| `Fcc_TESTDURATION(Qualy Suite)` | Int | Duración total en nanosegundos |
| `Fcc_ASSERTEQUALINT(Int Obtido, Int Esperado)` | Bool | Compara enteros exactamente |
| `Fcc_ASSERTNOTEQUALINT(Int Obtido, Int Esperado)` | Bool | Comprueba desigualdad de enteros |
| `Fcc_ASSERTEQUALSTR(Str Obtido, Str Esperado)` | Bool | Compara textos exactamente |
| `Fcc_ASSERTNOTEQUALSTR(Str Obtido, Str Esperado)` | Bool | Comprueba desigualdad de textos |
| `Fcc_ASSERTTRUE(Bool Condicao)` | Bool | Comprueba una condición verdadera |
| `Fcc_ASSERTFALSE(Bool Condicao)` | Bool | Comprueba una condición falsa |
| `Fcc_ASSERTNEAR(Double Obtido, Double Esperado, Double Tolerancia)` | Bool | Compara valores finitos con tolerancia absoluta |
| `Fcc_ASSERTCONTAINS(Str Texto, Str Procurado)` | Bool | Comprueba si un texto contiene una subcadena |
| `Fcc_REPORTJSON(Qualy Suite, Str Arquivo)` | Bool | Escribe el informe JSON de forma atómica |
| `Fcc_REPORTJUNIT(Qualy Suite, Str Arquivo)` | Bool | Escribe el informe JUnit XML de forma atómica |
| `Fcc_QUALYERR()` | Str | Motivo del último fallo de escritura |
<!-- fim -->
