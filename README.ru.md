# FreeHand · 繁體中文（台灣）

[English](README.md) · [繁體中文（台灣）](README.zh-TW.md) · [简体中文](README.zh-CN.md) · [Español](README.es.md) · [Deutsch](README.de.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Français](README.fr.md) · [Português](README.pt.md) · [Русский](README.ru.md) · [Italiano](README.it.md) · [Bahasa Indonesia](README.id.md)

Неофициальный интерфейс FreeHand на традиционном китайском языке (Тайвань).

Официальная предварительная версия 0.2.2 уже поддерживает традиционный китайский. Этот форк улучшает тайваньскую терминологию, по умолчанию использует zh-TW и сохраняет все 16 языков.

Новые профили настольной и веб-версии используют традиционный китайский язык. Существующие профили сохраняют выбранный язык. Выберите язык в разделе Настройки → Внешний вид → Язык. Код, сообщения и вывод терминала сохраняются на исходном языке.

## Windows · [English](README.md) / [繁體中文](README.zh-TW.md)

1. Закройте FreeHand 0.2.2.
2. Создайте резервную копию папки web по указанному ниже пути.
3. Извлеките файлы из папки web в архиве выпуска в установленную папку web.
4. Снова откройте FreeHand.

Чтобы удалить исправление, восстановите резервную копию. Обновление исходного проекта может перезаписать эти файлы.

[FreeHand zh-TW 0.2.2.1](https://github.com/ap2332/FreeHand-traditional-chinese-taiwan/releases/tag/zh-tw-hotfix-v0.2.2.1) · [0.2.2](https://github.com/ap2332/FreeHand-traditional-chinese-taiwan/releases/tag/zh-tw-v0.2.2)

[Установщик Windows x64](https://github.com/ap2332/FreeHand-traditional-chinese-taiwan/releases/download/zh-tw-hotfix-v0.2.2.1/FreeHand-zh-TW-0.2.2-windows-x64-setup.exe) · [ZIP Windows x64 без установки](https://github.com/ap2332/FreeHand-traditional-chinese-taiwan/releases/download/zh-tw-hotfix-v0.2.2.1/FreeHand-zh-TW-0.2.2-windows-x64-portable.zip) · [ZIP-пакет интерфейса](https://github.com/ap2332/FreeHand-traditional-chinese-taiwan/releases/download/zh-tw-hotfix-v0.2.2.1/FreeHand-zh-TW-0.2.2.zip)

    %LOCALAPPDATA%\Programs\freehand-desktop\resources\freehand\_internal\freehand\web

Для сборки настольного приложения из исходников в macOS, Linux или Windows x64 используйте Node 22.12 или новее. Официальная CLI поддерживает Windows без WSL начиная с версии 0.2.0.

Для официальной CLI установите [Git for Windows](https://git-scm.com/download/win) и uv. См. [руководство Windows](docs/windows.md) и [install.ps1](install.ps1).

    uv tool install --python 3.12 freehand-ai

## Web · uv

    uv run freehand web

Есть материалы, созданные ИИ. Учитывайте требования об указании авторства.

[Microsoft FreeHand](https://github.com/microsoft/FreeHand) · [MIT](THIRD_PARTY_NOTICES.md#microsoft-freehand) · [MIT-0 / 0BSD](LICENSE.md) · [Third-party notices](THIRD_PARTY_NOTICES.md)
