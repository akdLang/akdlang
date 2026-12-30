# Idiomas de los mensajes

[🇺🇸 English](../en/languages.md) · [🇧🇷 Português (Brasil)](../pt-BR/languages.md) · [🇪🇸 Español](../es-ES/languages.md) · [🇫🇷 Français](../fr-FR/languages.md) · [🇩🇪 Deutsch](../de-DE/languages.md) · [🇯🇵 日本語](../ja-JP/languages.md) · [🇨🇳 简体中文](../zh-CN/languages.md)

Los errores y mensajes del compilador, de los programas compilados y de la extensión existen en siete idiomas: `en-US`, `pt-BR`, `es-ES`, `fr-FR`, `de-DE`, `ja-JP` y `zh-CN`.

**El lenguaje en el que programa no cambia.** Las palabras clave, los tipos, las funciones, las bibliotecas y los textos de su propio código son iguales en todas partes. El mismo código fuente genera el mismo ejecutable y los mismos resultados en todos los idiomas.

## Qué idioma se utiliza

La primera opción disponible en este orden:

1. `--lang`, para un solo comando. La extensión también utiliza este nivel.
2. La elección del usuario: `akdlang config set language de-DE`.
3. La elección realizada durante la instalación.
4. Inglés.

Nunca se utiliza el idioma del sistema. Se admite `pt_BR` como `pt-BR`.

Un programa compilado lleva los siete idiomas y sigue el mismo orden en la máquina en la que se ejecuta, de modo que puede responder en el idioma de quien lo ejecuta.

## En sus programas

Funciones como `Fcc_DBERR()` devuelven un texto en el idioma seleccionado. Muestre ese texto a las personas, pero no lo compare en el código: compruebe el valor que devuelve la función, como `NULL`, `-1` o `FALSE`.

Los textos del sistema operativo, las bases de datos y otras bibliotecas se muestran tal como llegan, sin traducción.

## Estado de las traducciones

Se redactaron con la ayuda de inteligencia artificial y se comprobaron de forma automática: todos los mensajes existen en los siete idiomas, con los mismos parámetros. **Todavía no han sido revisados por hablantes nativos**; esta revisión está prevista para la beta. Se agradecen las correcciones en `locales/`: cada idioma tiene un archivo y `python3 locales/gerar.py --check` lo comprueba.
