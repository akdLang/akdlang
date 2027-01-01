# Limitaciones conocidas

[🇺🇸 English](../en/limitations.md) · [🇧🇷 Português (Brasil)](../pt-BR/limitations.md) · [🇪🇸 Español](../es-ES/limitations.md) · [🇫🇷 Français](../fr-FR/limitations.md) · [🇩🇪 Deutsch](../de-DE/limitations.md) · [🇯🇵 日本語](../ja-JP/limitations.md) · [🇨🇳 简体中文](../zh-CN/limitations.md)

La última versión preliminar publicada es [beta.1](https://github.com/akdLang/akdlang/releases/tag/v1.0.0-beta.1). No la utilice en producción.

**Archivos fuente**

- `.akdl` es la única extensión de código fuente admitida. Los antiguos archivos `.akd` deben cambiar de nombre y hay que actualizar las importaciones.

**Lenguaje**

- [Orientación a objetos](language.md#clases): se admiten modificadores `PUBLIC`, `PROTECTED` y `PRIVATE`, interfaces, sobrecargas de métodos comunes y constructores por cantidad de argumentos, y arrays de una o dos dimensiones con elementos de clase o interfaz, en declaraciones locales o parámetros. No se admite la sobrecarga por tipo con igual número de argumentos ni los campos de array.
- Los bloques, paréntesis, signos, llamadas y métodos encadenados se pueden anidar hasta un total de 256 niveles. Una cadena larga de `ELSE IF` o una suma larga no cuenta como anidamiento. Los bloques `NAMESPACE` se cuentan aparte, también hasta 256 niveles.

**Plataforma**

- Solo Linux x86-64. El paquete se ha probado en Ubuntu 24.04.
- Un solo hilo. No hay garantía de tiempo real.
- Los programas compilados son estáticos, pero las bibliotecas que utilizan SQLite, HTTP, imágenes, criptografía o expresiones regulares necesitan los paquetes del sistema.
- `TRY` no captura los errores de las bibliotecas, la falta de memoria ni `ASSERT`: el programa termina con el código 2. No existe `FINALLY`.

**Tamaños**

- `Matrix`, `Vector` y arrays con tamaño literal: 8192 elementos. Un espectro tiene hasta 4096 muestras.
- Textos: 1 GiB en uso simultáneo. Matrices y vectores: lo mismo.
- `AKDLANG_MEMORY`, una variable de entorno del programa compilado, cambia estos límites, en MiB: `AKDLANG_MEMORY=4096 ./programa` da 4 GiB a cada grupo. Los objetos de las bibliotecas tienen cuatro veces más. Un texto tiene hasta 1 GiB. Cerca del límite, un texto u objeto muy grande puede rechazarse aunque haya memoria que el programa ya no usa y que aún no se ha liberado.
- `List`: 1 GiB de elementos, junto con los arrays de tamaño calculado. `AKDLANG_MEMORY` también cambia este límite. `Fcc_SORT` usa 16 bytes más por elemento mientras ordena, fuera del límite.
- `Map`: usa el mismo límite que `List`, con 40 bytes por lugar. Los lugares se duplican cuando faltan, por lo que el límite predeterminado admite 16.777.216 claves. Cerca del límite, el mapa aún aprovecha los lugares de las claves quitadas.
- `BigInt`, `BigRat` y `Complex`: 262144 objetos simultáneos. `BigInt`: 16384 bits.

**Números**

- `Double` presenta redondeos, como en cualquier lenguaje que utiliza IEEE 754. Para dinero exacto, utilice céntimos como `Int` o `BigRat`.
- `Psh` muestra un `Double` con hasta 17 dígitos: 33.21 aparece como 33.210000000000001. Utilice `Fcc_FMTFIXED` o `Fcc_DOUBLESTR`.
- `Fcc_BIGDECIMAL` redondea los casos de empate al dígito par.

**Bibliotecas**

- AKODE carece de un método para problemas rígidos.
- AKASTRO solo tiene dos cuerpos y órbitas elípticas. Es para estudio, no para navegación.
- AKNET atiende una conexión cada vez. IPv6 no se ha probado en una red real.
- AKDB lee todo el resultado en memoria y Redis no tiene TLS.

**Herramientas**

- Consulte los [límites del depurador](debugging.md#límites).
- Las traducciones [no han sido revisadas por hablantes nativos](languages.md#estado-de-las-traducciones).
- Si el repositorio es privado, se requiere acceso para descargar los paquetes. Todavía no existe un PPA y los archivos no están firmados digitalmente.
