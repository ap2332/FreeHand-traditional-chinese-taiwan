# FreeHand · 繁體中文（台灣）

[English](README.md) · [繁體中文（台灣）](README.zh-TW.md) · [简体中文](README.zh-CN.md) · [Español](README.es.md) · [Deutsch](README.de.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Français](README.fr.md) · [Português](README.pt.md) · [Русский](README.ru.md) · [Italiano](README.it.md) · [Bahasa Indonesia](README.id.md)

FreeHand の非公式繁体字中国語（台湾）版です。

公式プレビュー 0.2.2 は繁体字中国語に対応しています。このフォークは台湾の用語を改善し、zh-TW を既定値に設定し、公式の16言語を保持します。

デスクトップ版とウェブ版の新しいプロファイルは繁体字中国語を使用します。既存のプロファイルは選択済みの言語を維持します。設定 → 外観 → 言語で切り替えてください。コード、メッセージ、ターミナル出力は元の言語のままです。

## Windows · [English](README.md) / [繁體中文](README.zh-TW.md)

1. FreeHand 0.2.2 を終了します。
2. 以下の web フォルダーをバックアップします。
3. リリースアーカイブの web フォルダーにあるファイルを、インストール済みの web フォルダーに展開します。
4. FreeHand を再起動します。

パッチを取り消すには、バックアップを復元してください。元のプロジェクトの更新でこれらのファイルが上書きされる場合があります。

[FreeHand zh-TW 0.2.2.1](https://github.com/ap2332/FreeHand-traditional-chinese-taiwan/releases/tag/zh-tw-hotfix-v0.2.2.1) · [0.2.2](https://github.com/ap2332/FreeHand-traditional-chinese-taiwan/releases/tag/zh-tw-v0.2.2)

[Windows x64 インストーラー](https://github.com/ap2332/FreeHand-traditional-chinese-taiwan/releases/download/zh-tw-hotfix-v0.2.2.1/FreeHand-zh-TW-0.2.2-windows-x64-setup.exe) · [Windows x64 インストール不要 ZIP](https://github.com/ap2332/FreeHand-traditional-chinese-taiwan/releases/download/zh-tw-hotfix-v0.2.2.1/FreeHand-zh-TW-0.2.2-windows-x64-portable.zip) · [UI 更新 ZIP](https://github.com/ap2332/FreeHand-traditional-chinese-taiwan/releases/download/zh-tw-hotfix-v0.2.2.1/FreeHand-zh-TW-0.2.2.zip)

    %LOCALAPPDATA%\Programs\freehand-desktop\resources\freehand\_internal\freehand\web

macOS、Linux、Windows x64 でデスクトップ版をソースからビルドするには Node 22.12 以降を使用します。公式 CLI は 0.2.0 から Windows ネイティブ動作に対応しています。

公式 CLI には [Git for Windows](https://git-scm.com/download/win) と uv が必要です。[Windows 手順](docs/windows.md) と [install.ps1](install.ps1) を参照してください。

    uv tool install --python 3.12 freehand-ai

## Web · uv

    uv run freehand web

AI 生成コンテンツを含みます。第三者の表示義務をご確認ください。

[Microsoft FreeHand](https://github.com/microsoft/FreeHand) · [MIT](THIRD_PARTY_NOTICES.md#microsoft-freehand) · [MIT-0 / 0BSD](LICENSE.md) · [Third-party notices](THIRD_PARTY_NOTICES.md)
