# FreeHand · 繁體中文（台灣）

[English](README.md) · [繁體中文（台灣）](README.zh-TW.md) · [简体中文](README.zh-CN.md) · [Español](README.es.md) · [Deutsch](README.de.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Français](README.fr.md) · [Português](README.pt.md) · [Русский](README.ru.md) · [Italiano](README.it.md) · [Bahasa Indonesia](README.id.md)

FreeHand AI 程式設計助手的非官方繁體中文（台灣）版。

官方 0.2.2 預覽版已內建繁體中文。本分支以官方語系架構為基礎，改良台灣用語、預設採用 zh-TW，並保留全部 16 種介面語言。

桌面版與網頁版的新使用者設定檔預設使用繁體中文；既有設定檔會保留已選取的語言。可在「設定 → 外觀 → 語言」切換至全部 16 種語言中的任一語言。程式碼、對話內容與終端機輸出均保留原文。

## Windows 安裝方式

使用安裝檔或免安裝 ZIP 即可執行完整程式，另需安裝 [Git for Windows](https://git-scm.com/download/win)。安裝檔尚未經過程式碼簽章。

本分支的獨立桌面程式只檢查本分支發行版本，不會自行改裝官方版。

原始 0.2.2 免安裝版應先關閉自動更新，再檢查新版。修正版免安裝版只能手動更新，並只提供 ZIP。下列介面更新包是官方預覽版的選用修補程式。

1. 安裝官方 FreeHand 0.2.2 預覽版。
2. 關閉 FreeHand。
3. 備份下方路徑中的 web 資料夾。
4. 將發布壓縮檔內 web 資料夾中的檔案解壓縮至已安裝的 web 資料夾。
5. 重新開啟 FreeHand。

此更新包僅相容 FreeHand 0.2.2。若要移除修補程式，請還原備份。官方更新可能覆寫這些檔案。

[FreeHand zh-TW 0.2.2.1](https://github.com/ap2332/FreeHand-traditional-chinese-taiwan/releases/tag/zh-tw-hotfix-v0.2.2.1) · [0.2.2](https://github.com/ap2332/FreeHand-traditional-chinese-taiwan/releases/tag/zh-tw-v0.2.2)

[Windows x64 安裝檔](https://github.com/ap2332/FreeHand-traditional-chinese-taiwan/releases/download/zh-tw-hotfix-v0.2.2.1/FreeHand-zh-TW-0.2.2-windows-x64-setup.exe) · [Windows x64 免安裝 ZIP](https://github.com/ap2332/FreeHand-traditional-chinese-taiwan/releases/download/zh-tw-hotfix-v0.2.2.1/FreeHand-zh-TW-0.2.2-windows-x64-portable.zip) · [介面更新包 ZIP](https://github.com/ap2332/FreeHand-traditional-chinese-taiwan/releases/download/zh-tw-hotfix-v0.2.2.1/FreeHand-zh-TW-0.2.2.zip)

    %LOCALAPPDATA%\Programs\freehand-desktop\resources\freehand\_internal\freehand\web

若要在 macOS、Linux 或 Windows x64 由原始碼建置桌面版，請使用 Node 22.12 或更新版本。官方 CLI 自 0.2.0 起原生支援 Windows。

使用官方 CLI 時，請先安裝 [Git for Windows](https://git-scm.com/download/win) 與 uv。請參閱 [Windows 安裝說明](docs/windows.md) 與上游 [install.ps1](install.ps1) 指令碼。

    uv tool install --python 3.12 freehand-ai

## Web · uv

    uv run freehand web

本專案含 AI 產生的內容，另須留意第三方署名要求。

[Microsoft FreeHand](https://github.com/microsoft/FreeHand) · [MIT](THIRD_PARTY_NOTICES.md#microsoft-freehand) · [MIT-0 / 0BSD](LICENSE.md) · [Third-party notices](THIRD_PARTY_NOTICES.md)
