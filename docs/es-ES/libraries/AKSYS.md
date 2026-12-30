# AKSYS

[🇺🇸 English](../../en/libraries/AKSYS.md) · [🇧🇷 Português (Brasil)](../../libraries/AKSYS.md) · [🇪🇸 Español](AKSYS.md) · [🇫🇷 Français](../../fr-FR/libraries/AKSYS.md) · [🇩🇪 Deutsch](../../de-DE/libraries/AKSYS.md) · [🇯🇵 日本語](../../ja-JP/libraries/AKSYS.md) · [🇨🇳 简体中文](../../zh-CN/libraries/AKSYS.md)

Información del sistema y del proceso.

- Ninguna función ejecuta otro programa. `SETENV` y `CHDIR` modifican solo el proceso.
- `ARG(0)` es el primer argumento. El nombre del programa no cuenta: utilice `PROGRAMPATH`.
- `ENV` de una variable ausente devuelve texto vacío. `HASENV` distingue entre ausente y vacía.
- La memoria y el disco se expresan en bytes, `UPTIME` en segundos y `CPUTIME` en segundos de procesador.
- En un contenedor, los valores son los del sistema, no los límites del contenedor.

**Errores.** Argumento fuera de los límites y nombre de variable no válido. Los demás fallos quedan en `SYSERR`.

[Ejemplo ejecutable](../../../examples/libraries/aksys.akdl) · [Todas las bibliotecas](../libraries.md)

## Funciones

<!-- funcoes -->
| Función | Devuelve | Descripción |
|---|---|---|
| `Fcc_OSNAME()` | Str | Nombre del sistema operativo |
| `Fcc_OSVERSION()` | Str | Versión del núcleo |
| `Fcc_OSARCH()` | Str | Arquitectura de la máquina |
| `Fcc_HOSTNAME()` | Str | Nombre de la máquina |
| `Fcc_CPUCOUNT()` | Int | Procesadores activos |
| `Fcc_PAGESIZE()` | Int | Bytes de una página de memoria |
| `Fcc_MEMTOTAL()` | Int | Bytes de memoria de la máquina |
| `Fcc_MEMFREE()` | Int | Bytes de memoria disponibles |
| `Fcc_MEMUSED()` | Int | Bytes de memoria del programa |
| `Fcc_DISKFREE(Str Caminho)` | Int | Bytes libres en el disco de la ruta, o -1 |
| `Fcc_UPTIME()` | Int | Segundos desde el inicio de la máquina |
| `Fcc_CPUTIME()` | Double | Segundos de procesador usados por el programa |
| `Fcc_PID()` | Int | Número del proceso |
| `Fcc_PARENTPID()` | Int | Número del proceso padre |
| `Fcc_USERID()` | Int | Número del usuario |
| `Fcc_PROGRAMPATH()` | Str | Ruta del programa |
| `Fcc_ARGCOUNT()` | Int | Cantidad de argumentos, sin el nombre del programa |
| `Fcc_ARG(Int Indice)` | Str | Argumento en la posición, desde 0 |
| `Fcc_HASENV(Str Nome)` | Bool | Indica si la variable de entorno existe |
| `Fcc_ENV(Str Nome)` | Str | Variable de entorno, o texto vacío |
| `Fcc_SETENV(Str Nome, Str Valor)` | Bool | Cambia la variable solo en este programa |
| `Fcc_CWD()` | Str | Carpeta actual |
| `Fcc_CHDIR(Str Caminho)` | Bool | Cambia la carpeta actual |
| `Fcc_SYSERR()` | Str | Motivo del último fallo |
<!-- fim -->
