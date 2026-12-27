# FreeHand · 繁體中文（台灣）

[English](README.md) · [繁體中文（台灣）](README.zh-TW.md) · [简体中文](README.zh-CN.md) · [Español](README.es.md) · [Deutsch](README.de.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Français](README.fr.md) · [Português](README.pt.md) · [Русский](README.ru.md) · [Italiano](README.it.md) · [Bahasa Indonesia](README.id.md)

This project supplies an unofficial Traditional Chinese (Taiwan) interface for the FreeHand AI coding assistant.

New desktop and web profiles use Traditional Chinese. Existing profiles keep their selected language. Switch languages in Settings → Appearance → Language. Your code, messages and terminal output stay in their original language.

## Windows installation

1. Install the official FreeHand 0.2.0 preview.
2. Close FreeHand.
3. Make a backup of the web folder at the path below.
4. Extract the five files from the web folder in the release archive into the installed web folder.
5. Open FreeHand again.

Use this package only with FreeHand 0.2.0. To remove the patch, restore the backup. An upstream update can overwrite these files.

[FreeHand zh-TW 0.2.0](https://github.com/ap2332/FreeHand-traditional-chinese-taiwan/releases/tag/zh-tw-v0.2.0)

    %LOCALAPPDATA%\Programs\freehand-desktop\resources\freehand\_internal\freehand\web

## Web · uv

    uv run freehand web

This project includes AI-generated content. Third-party attribution requirements may apply.

[Microsoft FreeHand](https://github.com/microsoft/FreeHand) · [MIT](THIRD_PARTY_NOTICES.md#microsoft-freehand) · [MIT-0 / 0BSD](LICENSE.md) · [Third-party notices](THIRD_PARTY_NOTICES.md)
