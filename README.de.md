# FreeHand · 繁體中文（台灣）

[English](README.md) · [繁體中文（台灣）](README.zh-TW.md) · [简体中文](README.zh-CN.md) · [Español](README.es.md) · [Deutsch](README.de.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Français](README.fr.md) · [Português](README.pt.md) · [Русский](README.ru.md) · [Italiano](README.it.md) · [Bahasa Indonesia](README.id.md)

Inoffizielle FreeHand-Oberfläche auf traditionellem Chinesisch (Taiwan).

Die offizielle Vorschau 0.2.2 enthält bereits traditionelles Chinesisch. Dieser Fork verbessert die taiwanische Terminologie, verwendet standardmäßig zh-TW und behält alle 16 Sprachen bei.

Neue Desktop- und Webprofile verwenden traditionelles Chinesisch. Bestehende Profile behalten ihre gewählte Sprache. Ändere die Sprache unter Einstellungen → Darstellung → Sprache. Code, Nachrichten und Terminalausgaben bleiben in der ursprünglichen Sprache.

## Windows · [English](README.md) / [繁體中文](README.zh-TW.md)

1. Schließe FreeHand 0.2.2.
2. Sichere den unten angegebenen Webordner.
3. Entpacke die Dateien aus dem Webordner des Release-Archivs in den installierten Webordner.
4. Öffne FreeHand erneut.

Stelle die Sicherung wieder her, um den Patch zu entfernen. Ein Update des Originalprojekts kann diese Dateien überschreiben.

[FreeHand zh-TW 0.2.2.1](https://github.com/ap2332/FreeHand-traditional-chinese-taiwan/releases/tag/zh-tw-hotfix-v0.2.2.1) · [0.2.2](https://github.com/ap2332/FreeHand-traditional-chinese-taiwan/releases/tag/zh-tw-v0.2.2)

[Windows x64-Installer](https://github.com/ap2332/FreeHand-traditional-chinese-taiwan/releases/download/zh-tw-hotfix-v0.2.2.1/FreeHand-zh-TW-0.2.2-windows-x64-setup.exe) · [Windows x64-ZIP ohne Installation](https://github.com/ap2332/FreeHand-traditional-chinese-taiwan/releases/download/zh-tw-hotfix-v0.2.2.1/FreeHand-zh-TW-0.2.2-windows-x64-portable.zip) · [Oberflächen-Patch (ZIP)](https://github.com/ap2332/FreeHand-traditional-chinese-taiwan/releases/download/zh-tw-hotfix-v0.2.2.1/FreeHand-zh-TW-0.2.2.zip)

    %LOCALAPPDATA%\Programs\freehand-desktop\resources\freehand\_internal\freehand\web

Verwende für Desktop-Builds aus dem Quellcode unter macOS, Linux oder Windows x64 Node 22.12 oder neuer. Die offizielle CLI unterstützt natives Windows ab Version 0.2.0.

Installiere für die offizielle CLI [Git for Windows](https://git-scm.com/download/win) und uv. Siehe [Windows-Anleitung](docs/windows.md) und [install.ps1](install.ps1).

    uv tool install --python 3.12 freehand-ai

## Web · uv

    uv run freehand web

Enthält KI-generierte Inhalte. Beachte die Lizenzhinweise Dritter.

[Microsoft FreeHand](https://github.com/microsoft/FreeHand) · [MIT](THIRD_PARTY_NOTICES.md#microsoft-freehand) · [MIT-0 / 0BSD](LICENSE.md) · [Third-party notices](THIRD_PARTY_NOTICES.md)
