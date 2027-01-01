# FreeHand · 繁體中文（台灣）

[English](README.md) · [繁體中文（台灣）](README.zh-TW.md) · [简体中文](README.zh-CN.md) · [Español](README.es.md) · [Deutsch](README.de.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Français](README.fr.md) · [Português](README.pt.md) · [Русский](README.ru.md) · [Italiano](README.it.md) · [Bahasa Indonesia](README.id.md)

Interfaz no oficial en chino tradicional de Taiwán para FreeHand.

La versión oficial preliminar 0.2.2 ya incluye chino tradicional. Esta variante mejora la terminología de Taiwán, usa zh-TW de forma predeterminada y conserva los 16 idiomas.

Los perfiles nuevos de escritorio y web usan chino tradicional. Los perfiles existentes conservan el idioma seleccionado. Cambia el idioma en Ajustes → Apariencia → Idioma. El código, los mensajes y la salida del terminal conservan su idioma original.

## Windows · [English](README.md) / [繁體中文](README.zh-TW.md)

1. Cierra FreeHand 0.2.2.
2. Haz una copia de seguridad de la carpeta web indicada abajo.
3. Extrae los archivos de la carpeta web del archivo de la versión en la carpeta web instalada.
4. Vuelve a abrir FreeHand.

Restaura la copia de seguridad para quitar el parche. Una actualización del proyecto original puede sobrescribir estos archivos.

[FreeHand zh-TW 0.2.2.1](https://github.com/ap2332/FreeHand-traditional-chinese-taiwan/releases/tag/zh-tw-hotfix-v0.2.2.1) · [0.2.2](https://github.com/ap2332/FreeHand-traditional-chinese-taiwan/releases/tag/zh-tw-v0.2.2)

[Instalador Windows x64](https://github.com/ap2332/FreeHand-traditional-chinese-taiwan/releases/download/zh-tw-hotfix-v0.2.2.1/FreeHand-zh-TW-0.2.2-windows-x64-setup.exe) · [ZIP Windows x64 sin instalación](https://github.com/ap2332/FreeHand-traditional-chinese-taiwan/releases/download/zh-tw-hotfix-v0.2.2.1/FreeHand-zh-TW-0.2.2-windows-x64-portable.zip) · [Parche de interfaz ZIP](https://github.com/ap2332/FreeHand-traditional-chinese-taiwan/releases/download/zh-tw-hotfix-v0.2.2.1/FreeHand-zh-TW-0.2.2.zip)

    %LOCALAPPDATA%\Programs\freehand-desktop\resources\freehand\_internal\freehand\web

Para compilar la aplicación de escritorio desde el código en macOS, Linux o Windows x64, usa Node 22.12 o posterior. La CLI oficial admite Windows nativo desde la versión 0.2.0.

Para la CLI oficial, instala [Git for Windows](https://git-scm.com/download/win) y uv. Consulta la [guía de Windows](docs/windows.md) y [install.ps1](install.ps1).

    uv tool install --python 3.12 freehand-ai

## Web · uv

    uv run freehand web

Incluye contenido generado por IA. Pueden aplicarse requisitos de atribución.

[Microsoft FreeHand](https://github.com/microsoft/FreeHand) · [MIT](THIRD_PARTY_NOTICES.md#microsoft-freehand) · [MIT-0 / 0BSD](LICENSE.md) · [Third-party notices](THIRD_PARTY_NOTICES.md)
