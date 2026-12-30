# Línea de comandos

[🇺🇸 English](../en/cli.md) · [🇧🇷 Português (Brasil)](../pt-BR/cli.md) · [🇪🇸 Español](../es-ES/cli.md) · [🇫🇷 Français](../fr-FR/cli.md) · [🇩🇪 Deutsch](../de-DE/cli.md) · [🇯🇵 日本語](../ja-JP/cli.md) · [🇨🇳 简体中文](../zh-CN/cli.md)

Utilice `akdlang` para el funcionamiento normal; `akdlangc` sigue siendo el punto de entrada compatible del compilador. El repositorio de código fuente proporciona `./akdlang` tras la compilación y el paquete Debian instala ambos comandos.

| Comando | Qué hace |
|---|---|
| `akdlang prog.akdl -o prog` | Compila y escribe el ejecutable `prog` |
| `akdlang prog.akdl` | Lo mismo, con el nombre del archivo fuente |
| `akdlang exec prog.akdl [arguments]` | Compila y ejecuta, sin dejar archivos |
| `akdlang --check prog.akdl` | Busca el primer error, no escribe nada |
| `akdlang --check-all prog.akdl` | Muestra hasta 20 errores |
| `akdlang --debug prog.akdl -o prog` | Compila para el depurador de VS Code |
| `akdlang --libs` | Enumera las bibliotecas |
| `akdlang --version` | Muestra la edición y la versión |
| `akdlang --help` | Muestra la ayuda |
| `akdlang config set language pt-BR` | Guarda el idioma de los mensajes |
| `akdlang config get language` | Muestra el idioma en uso |
| `akdlang config reset language` | Restablece el idioma de la instalación |
| `akdlang --lang pt-BR …` | Utiliza un idioma solo en este comando |

Para el paquete candidato alpha.2 o una compilación nueva del código fuente actual, `akdlang --version` informa:

```text
akdLang SE 1.0.0-alpha.2
Standard Edition
Academic Knowledge Development Language
Target: x86_64-linux
```

La versión anterior alpha.1 indica `SV` / Standard Version. En un terminal interactivo, el nombre y la versión aparecen en morado y la edición en gris claro. Las salidas redirigidas y `NO_COLOR` permanecen en texto sin formato.

## Códigos de salida

| Código | Significado |
|---|---|
| 0 | Correcto |
| 1 | Error en el programa o en un archivo |
| 2 | Comando no válido |

Con `exec`, el código de salida es el del propio programa. Si una señal lo terminó, el código es 128 más el número de la señal.

## Para herramientas

Los errores de compilación también aparecen como una línea que comienza con `AKD_DIAG`, seguida de JSON: `line`, `offset`, `length`, `token` y `message`, cuyo valor es un texto técnico estable. En los siete idiomas, `id` es el identificador del mensaje y `text` es la traducción. Los errores de ejecución aparecen como `AKD_RUNTIME file:line: message`.
