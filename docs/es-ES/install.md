# Instalación

[🇺🇸 English](../en/install.md) · [🇧🇷 Português (Brasil)](../pt-BR/install.md) · [🇪🇸 Español](../es-ES/install.md) · [🇫🇷 Français](../fr-FR/install.md) · [🇩🇪 Deutsch](../de-DE/install.md) · [🇯🇵 日本語](../ja-JP/install.md) · [🇨🇳 简体中文](../zh-CN/install.md)

akdLang Standard Edition es un compilador nativo para Linux x86-64. El paquete Debian se ha probado en Ubuntu 24.04 LTS (amd64). No necesita un compilador C/C++ ni una copia local del repositorio de desarrollo para utilizar el paquete.

## Elija su versión

- **Candidato SE 1.0.0-alpha.2:** utilice el artefacto release-candidate de una ejecución correcta de [GitHub Actions](https://github.com/akdLang/akdlang/actions) para el PR correspondiente, o compile el paquete desde el código fuente siguiendo las instrucciones de abajo. Se trata de una versión preliminar candidata, no de una versión oficial publicada.
- **Versión anterior publicada:** [v1.0.0-alpha.1](https://github.com/akdLang/akdlang/releases/tag/v1.0.0-alpha.1) (SV). Su paquete y su extensión tienen otros números de versión. No mezcle las dos versiones.

El repositorio es privado: necesita acceso para descargar los archivos. No se ha publicado ningún PPA.

## Instalar el candidato alpha.2

Extraiga el archivo release-candidate o coloque los archivos de la versión equivalentes en una carpeta:

- `akdlang_1.0.0-alpha.2_amd64.deb`
- `akdlang-0.9.102.vsix` (extensión opcional de VS Code)
- `SHA256SUMS` (sumas de comprobación de ambos archivos)

Mantenga ambos archivos en la carpeta cuando compruebe el manifiesto. Abra allí un terminal:

```bash
uname -m
sha256sum -c SHA256SUMS
sudo apt update
sudo apt install ./akdlang_1.0.0-alpha.2_amd64.deb
```

La arquitectura debe ser `x86_64` y ambas sumas de comprobación deben indicar OK antes de instalar. Si ha compilado el paquete localmente, utilice el nombre de archivo de `dist/` (con `~alpha.2` en lugar de `-alpha.2`) y compruebe el manifiesto generado.

El instalador solicita que elija el idioma de los diagnósticos mediante un mensaje en inglés; el inglés está seleccionado de forma predeterminada. Una instalación desatendida también utiliza el inglés:

```bash
sudo DEBIAN_FRONTEND=noninteractive apt install -y ./akdlang_1.0.0-alpha.2_amd64.deb
```

Las siete opciones conservan sus nombres nativos. El idioma seleccionado controla los diagnósticos de akdLang, no el sistema operativo. La interfaz del gestor de paquetes sigue la configuración regional del sistema.

## Verificar la instalación

```bash
command -v akdlang
command -v akdlangc
akdlang --version
akdlang config get language
dpkg-query -W akdlang
```

Ambos comandos deberían resolverse en `/usr/bin/`. La versión alpha.2 es:

```text
akdLang SE 1.0.0-alpha.2
Standard Edition
Academic Knowledge Development Language
Target: x86_64-linux
```

Guarde como `hello.akdl`:

```akdlang
Int Fcc_MAIN() ::
    Int $VR_A = 20, $VR_B = 22, $VR_TOTAL = $VR_A + $VR_B;
    Psh >> $VR_TOTAL \L;
    ret 0;
::EFcc
```
```output
42
```

```bash
akdlang exec hello.akdl
akdlang hello.akdl -o hello
./hello
```

Ambas ejecuciones deben imprimir `42`. Solo se admiten archivos fuente `.akdl`. Compruebe que se rechaza la extensión anterior:

```bash
cp hello.akdl legado.akd
akdlang --lang pt-BR exec legado.akd
echo $?
```

Diagnóstico esperado: `o arquivo fonte deve usar a extensão .akdl` y código de salida `2`. Para verificar SQLite sin ejecutar un servidor de bases de datos:

```bash
akdlang exec /usr/share/doc/akdlang/examples/libraries/akdb.akdl
```

Resultado esperado: dos filas de productos (`café` y `d'água`). Para cambiar los mensajes más adelante:

```bash
akdlang config set language pt-BR
akdlang config get language
```

Para VS Code (si está instalado), utilice la extensión correspondiente:

```bash
code --install-extension akdlang-0.9.102.vsix
```

Consulte la [depuración y configuración del editor](debugging.md).

## Dependencias

SQLite viene con el paquete. Las bibliotecas de HTTP, imágenes, criptografía y expresiones regulares son paquetes recomendados, que `apt` instala de forma predeterminada. Los clientes de otras bases de datos son paquetes sugeridos, no obligatorios: instale el que utilice. **No se instala ningún servidor de bases de datos.**

| Biblioteca | Necesita |
|---|---|
| AKDB con SQLite | `libsqlite3-0`, siempre instalado |
| AKDB con otras bases de datos | `libpq5`, `libmariadb3`, `libmongoc-1.0-0t64` o `libhiredis1.1.0` |
| AKNET, para HTTP | `libcurl4t64` |
| AKREGEX | `libpcre2-8-0` |
| AKCRYPTO | `libssl3t64` |
| AKPIXEL, para PNG y JPEG | `libpng16-16t64`, `libturbojpeg` |

## Compilar desde el código fuente

En Ubuntu 24.04, autentíquese con GitHub si es necesario acceder al repositorio privado.

```bash
sudo apt update
sudo apt install git build-essential binutils python3 libgmp-dev
git clone https://github.com/akdLang/akdlang.git
cd akdlang
./build.sh
./akdlang --version
```

Esto escribe `akdlangc` en la misma carpeta. Ejecute programas con `./akdlang exec program.akdl`. Vuelva a compilar después de incorporar cambios al repositorio; puede que un compilador que ya esté en `PATH` o en la copia del repositorio sea anterior al código fuente.

Para compilar e instalar el paquete Debian propiamente dicho:

```bash
sudo apt install debhelper po-debconf fakeroot
./empacotar.sh
(cd dist && sha256sum -c SHA256SUMS)
sudo apt install ./dist/akdlang_1.0.0~alpha.2_amd64.deb
```

Para pruebas automatizadas en un entorno Ubuntu limpio con Docker disponible, ejecute `sh qa/test-pacote.sh dist/akdlang_1.0.0~alpha.2_amd64.deb`. Consulte el [procedimiento de publicación](../PUBLICACAO.md) (documento original).

## Actualización y desinstalación

Instale el paquete local más reciente con `sudo apt install ./akdlang_1.0.0-alpha.2_amd64.deb` para actualizar una versión alpha anterior. Una actualización conserva el idioma elegido.

```bash
sudo apt remove akdlang
```

Esto elimina el compilador y los archivos del paquete instalado, pero conserva la configuración del sistema. Para eliminar también la configuración del sistema:

```bash
sudo apt purge akdlang
```

La purga elimina `/etc/akdlang`, pero deja intactos los proyectos, los programas compilados, la extensión VS Code y la configuración del usuario en `~/.config/akdlang`. Para tener una preferencia de idioma completamente nueva al reinstalar, utilice una cuenta de usuario nueva (o realice por separado una copia de seguridad de la configuración antigua del usuario).
