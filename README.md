# FreeHand · 繁體中文（台灣）

[English](README.md) · [繁體中文（台灣）](README.zh-TW.md) · [简体中文](README.zh-CN.md) · [Español](README.es.md) · [Deutsch](README.de.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Français](README.fr.md) · [Português](README.pt.md) · [Русский](README.ru.md) · [Italiano](README.it.md) · [Bahasa Indonesia](README.id.md)

This project supplies an unofficial Traditional Chinese (Taiwan) interface for the FreeHand AI coding assistant.

The official 0.2.2 preview now includes Traditional Chinese. This fork uses Taiwan terminology, defaults to zh-TW and keeps all 16 upstream interface languages.

New desktop and web profiles use Traditional Chinese. Existing profiles keep their selected language. Switch languages in Settings → Appearance → Language. Your code, messages and terminal output stay in their original language.

## Windows installation

Use the installer or the no-install ZIP for a complete application. Install [Git for Windows](https://git-scm.com/download/win). The installer is unsigned.

The standalone build checks updates from this fork only.

For the original 0.2.2 no-install ZIP, disable automatic updates before checking for a new version.
In the corrected ZIP, updates are manual and only offer another ZIP. The interface patch below is optional for the official preview.

1. Install the official FreeHand 0.2.2 preview.
2. Close FreeHand.
3. Make a backup of the web folder at the path below.
4. Extract the files from the web folder in the release archive into the installed web folder.
5. Open FreeHand again.

Use this package only with FreeHand 0.2.2. To remove the patch, restore the backup. An upstream update can overwrite these files.

[FreeHand zh-TW 0.2.2.1](https://github.com/ap2332/FreeHand-traditional-chinese-taiwan/releases/tag/zh-tw-hotfix-v0.2.2.1) · [0.2.2](https://github.com/ap2332/FreeHand-traditional-chinese-taiwan/releases/tag/zh-tw-v0.2.2)

[Windows x64 Installer](https://github.com/ap2332/FreeHand-traditional-chinese-taiwan/releases/download/zh-tw-hotfix-v0.2.2.1/FreeHand-zh-TW-0.2.2-windows-x64-setup.exe) · [Windows x64 no-install ZIP](https://github.com/ap2332/FreeHand-traditional-chinese-taiwan/releases/download/zh-tw-hotfix-v0.2.2.1/FreeHand-zh-TW-0.2.2-windows-x64-portable.zip) · [Interface patch ZIP](https://github.com/ap2332/FreeHand-traditional-chinese-taiwan/releases/download/zh-tw-hotfix-v0.2.2.1/FreeHand-zh-TW-0.2.2.zip)

    %LOCALAPPDATA%\Programs\freehand-desktop\resources\freehand\_internal\freehand\web

For a source desktop build on macOS, Linux or Windows x64, use Node 22.12 or later. The upstream CLI first supports native Windows in version 0.2.0.

For the official CLI, install [Git for Windows](https://git-scm.com/download/win) and uv. See [Windows instructions](docs/windows.md) and the upstream [install.ps1](install.ps1) script.

    uv tool install --python 3.12 freehand-ai

## Web · uv

    uv run freehand web

This project includes AI-generated content. Third-party attribution requirements may apply.

[Microsoft FreeHand](https://github.com/microsoft/FreeHand) · [MIT](THIRD_PARTY_NOTICES.md#microsoft-freehand) · [MIT-0 / 0BSD](LICENSE.md) · [Third-party notices](THIRD_PARTY_NOTICES.md)
