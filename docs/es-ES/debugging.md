# Depuración y la extensión de VS Code

[🇺🇸 English](../en/debugging.md) · [🇧🇷 Português (Brasil)](../pt-BR/debugging.md) · [🇪🇸 Español](../es-ES/debugging.md) · [🇫🇷 Français](../fr-FR/debugging.md) · [🇩🇪 Deutsch](../de-DE/debugging.md) · [🇯🇵 日本語](../ja-JP/debugging.md) · [🇨🇳 简体中文](../zh-CN/debugging.md)

Instale el VSIX correspondiente a su compilador; para el candidato alpha.2, obténgalo junto con el paquete Debian desde la [guía de instalación](install.md). También puede generar el VSIX mediante `extension/empacotar.sh`:

```bash
code --install-extension akdlang-0.9.102.vsix
```

La extensión alpha.1 (`0.9.101`) es anterior. Vuelva a instalar el VSIX correspondiente después de actualizar el compilador y ejecute **Developer: Reload Window** en VS Code.

La extensión busca el binario compatible del compilador `akdlangc` en `PATH`. Para utilizar el compilador recién generado en la raíz del repositorio, configure `akdlang.compilerPath` en el archivo `.vscode/settings.json` del espacio de trabajo:

```json
{
  "akdlang.compilerPath": "./akdlangc"
}
```

Si la configuración no se resuelve en su espacio de trabajo, utilice la ruta absoluta al compilador recién compilado. Vuelva a cargar la ventana de VS Code después de cambiarla. Recompile y reinstale la extensión cuando cambie su catálogo.

## Mientras escribe

- Colores, fragmentos de código, autocompletado y parámetros de cada función.
- Los errores se subrayan mientras escribe, con una explicación. **Ctrl+.** ofrece una corrección para los más frecuentes.
- Coloque el puntero del ratón sobre un nombre para ver qué es. **F12** lleva a su definición, incluso en un archivo importado.

## Ejecutar y depurar

**Run File** y **Debug File** están en la parte superior derecha del editor. Para depurar:

1. Haga clic a la izquierda de un número de línea o pulse **F9** para establecer un punto de interrupción.
2. Seleccione **akdLang: Debug File**. El programa se detiene en la primera instrucción.
3. **F5** continúa, **F10** ejecuta una línea, **F11** entra en una función y **Shift+F11** sale de ella.
4. Las variables locales están en **Variables**.

Si el programa lee con `Scn`, escriba `input 42` en la Consola de depuración mientras se ejecuta o utilice **akdLang: Send Input to Scn**.

## Idioma de los mensajes

Haga clic en la bandera de la barra de estado o utilice **akdLang: Select Message Language**. Los nombres de los comandos siguen el idioma de VS Code.

## Límites

- Linux x86-64, en un espacio de trabajo de confianza.
- La pila muestra solo la función actual y las variables no se pueden cambiar mientras el programa está detenido.
- Para detenerse dentro de un archivo importado, la configuración de arranque necesita `"modules": true`, que es el valor predeterminado.
