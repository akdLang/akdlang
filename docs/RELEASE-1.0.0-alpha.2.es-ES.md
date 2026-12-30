# akdLang SE 1.0.0-alpha.2 — versión candidata

[🇺🇸 English](RELEASE-1.0.0-alpha.2.md) · [🇧🇷 Português (Brasil)](RELEASE-1.0.0-alpha.2.pt-BR.md) · [🇪🇸 Español](RELEASE-1.0.0-alpha.2.es-ES.md) · [🇫🇷 Français](RELEASE-1.0.0-alpha.2.fr-FR.md) · [🇩🇪 Deutsch](RELEASE-1.0.0-alpha.2.de-DE.md) · [🇯🇵 日本語](RELEASE-1.0.0-alpha.2.ja-JP.md) · [🇨🇳 简体中文](RELEASE-1.0.0-alpha.2.zh-CN.md)

**Estado:** versión preliminar candidata, en pruebas de aceptación. Última versión publicada: alpha.1.  
**Plataforma de destino:** Linux x86-64 / Ubuntu 24.04 LTS (amd64).

## Cambios desde alpha.1

- **Standard Edition (SE)** sustituye a Standard Version (SV); `--version` incluye la plataforma de destino.
- CLI oficial: `akdlang`; `akdlangc` sigue siendo compatible. Solo se admiten archivos fuente y módulos `.akdl`.
- Múltiples declaraciones de variables escalares locales con inicializadores opcionales evaluados de izquierda a derecha; véanse la [gramática y los ejemplos (original en portugués)](DECLARACOES-MULTIPLAS.md).
- AKQUALY: conjuntos de pruebas nativos, aserciones e informes JSON/JUnit.
- La extensión de VS Code 0.9.102 reconoce la gramática y el catálogo de bibliotecas actualizados.
- El instalador muestra la versión SE y un aviso de selección de idioma en inglés, incluso en un terminal de 80×24.
- Repositorio canónico: [akdLang/akdlang](https://github.com/akdLang/akdlang).

## Lista de comprobación de aceptación

Ejecute las comprobaciones en una instalación limpia de Ubuntu 24.04 amd64, con un usuario normal y utilizando los artefactos de la ejecución de CI satisfactoria.

| Comprobación | Resultado esperado |
|---|---|
| Verificar `SHA256SUMS` | Ambos artefactos correctos |
| Instalar con `apt install ./akdlang_1.0.0-alpha.2_amd64.deb` | Sin errores; selección de idioma en inglés |
| `akdlang --version` | SE 1.0.0-alpha.2, Target: x86_64-linux |
| `dpkg-query -W akdlang` | 1.0.0~alpha.2 |
| Ejecutar y compilar el ejemplo hello de la [guía de instalación](es-ES/install.md) | Ambas ejecuciones imprimen 42 |
| Cambiar la extensión de una copia de hello a .akd e intentar ejecutarla | Código de salida 2, diagnóstico de extensión del archivo |
| `akdlang config set language pt-BR` | Los diagnósticos siguientes aparecen en portugués |
| `akdlang exec /usr/share/doc/akdlang/examples/libraries/akdb.akdl` | SQLite funciona sin servidor independiente |
| Instalar el VSIX correspondiente en VS Code | Reconoce .akdl, AKQUALY y las declaraciones múltiples |
| Desinstalar, reinstalar y purgar | Se elimina el paquete; la purga elimina la configuración del sistema y conserva la configuración y los proyectos del usuario |

Registre la versión de Ubuntu, la arquitectura, la revisión exacta del código fuente y los resultados de ejecución. Incluya capturas de pantalla del instalador y de VS Code y capture la salida de los comandos en caso de error.

## Publicación

El responsable aprueba la versión solo después de superar el Quality Gate del PR y las pruebas de aceptación en una máquina limpia. Compile desde la revisión final de main y siga el [procedimiento de publicación (original en portugués)](PUBLICACAO.md). No reutilice los binarios de alpha.1 ni cambie la etiqueta de un paquete anterior. No se afirma que exista un PPA ni una versión firmada.
