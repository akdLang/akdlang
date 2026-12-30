# akdLang para Visual Studio Code

[🇺🇸 English](README.md) · [🇧🇷 Português (Brasil)](README.pt-BR.md) · [🇪🇸 Español](README.es-ES.md) · [🇫🇷 Français](README.fr-FR.md) · [🇩🇪 Deutsch](README.de-DE.md) · [🇯🇵 日本語](README.ja-JP.md) · [🇨🇳 简体中文](README.zh-CN.md)

Resaltado de sintaxis, fragmentos de código, autocompletado, ayuda de firma, documentación al pasar el cursor, acceso a definiciones, diagnósticos en tiempo real con correcciones rápidas y depuración con puntos de interrupción, ejecución paso a paso y variables locales para archivos `.akdl`.

Instale el VSIX correspondiente a la versión del compilador (alpha.2 utiliza la extensión 0.9.102). Consulte la [documentación oficial de instalación](../docs/es-ES/install.md).

Necesita el compilador akdLang, `akdlangc`, en Linux x86-64. Instale el paquete `akdlang` o indique su ruta mediante el ajuste `akdlang.compilerPath`.

- **Run File** y **Debug File** están en la barra de título del editor.
- Para `Scn`, escriba `input 42` en Debug Console durante la ejecución o use **Send Input to Scn**.
- **Select Message Language** ofrece 🇺🇸 English · 🇧🇷 Português (Brasil) · 🇪🇸 Español · 🇫🇷 Français · 🇩🇪 Deutsch · 🇯🇵 日本語 · 🇨🇳 简体中文. El idioma predeterminado es el del compilador (`akdlang config get language`). Los nombres de los comandos siguen el idioma de VS Code.

## Iniciar un nuevo archivo fuente

Cree un archivo `.akdl` vacío y pulse **Ctrl+Space** para elegir una estructura completa de `main` o un programa Hello World. También puede escribir `main` o `hello` y aceptar el fragmento con Enter o Tab. Al escribir `Int Fcc_M` también se ofrece la estructura de la función principal. El cursor se desplaza al cuerpo editable; Tab recorre los campos del fragmento. No se inserta nada sin su selección.

Los fragmentos iniciales también incluyen `void`, `namespace`, `var` y `readint`. Use los fragmentos existentes `if`, `for`, `while`, `class` y `ref` para construir el resto del programa. `Void` usa la misma categoría de resaltado de tipos que `Int`, `Float`, `Double` y `Str`; el tema seleccionado de VS Code determina el color efectivo.

## Diagnósticos y correcciones rápidas

Pulse la bandera del idioma en la barra de estado (o ejecute **akdLang: Select Message Language**) para cambiar los diagnósticos, la documentación al pasar el cursor y los títulos de las correcciones. Elija **Same as the compiler** para seguir el idioma almacenado en el compilador; la extensión lo actualiza cuando VS Code recupera el foco. El idioma de reserva es el inglés. Este ajuste no traduce las palabras clave del código fuente.

Sobre un diagnóstico subrayado, pulse **Ctrl+.** y seleccione una acción de akdLang. Por ejemplo, la extensión puede corregir un punto y coma ausente, un operador Psh/Scn incorrecto o una importación de biblioteca ausente. También puede sugerir insertar REF en una llamada cuando el compilador confirme que el argumento pasa a ser válido. Para AKD302 (función duplicada o reservada), el subrayado cubre el nombre de la función, no el paréntesis de apertura. La acción explícita de cambiar el nombre modifica únicamente esa declaración por un nombre libre en el archivo y en los módulos importados; revise los lugares de llamada. Si existen dos funciones similares a MAIN pero ningún punto de entrada real, puede ofrecerse una acción explícita de punto de entrada. Estas acciones semánticas no se aplican automáticamente. La acción **Fix** de VS Code o Copilot es independiente de Quick Fix de akdLang.

El compilador solo se ejecuta en un espacio de trabajo de confianza. Hasta que confíe en él, el idioma automático es inglés y se rechazan la ejecución, la compilación y la depuración.

## Licencia

Copyright 2026 Thiago Alan. Licencia Apache 2.0 con la excepción LLVM.
