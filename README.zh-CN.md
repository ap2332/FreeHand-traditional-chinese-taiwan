# FreeHand · 繁體中文（台灣）

[English](README.md) · [繁體中文（台灣）](README.zh-TW.md) · [简体中文](README.zh-CN.md) · [Español](README.es.md) · [Deutsch](README.de.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Français](README.fr.md) · [Português](README.pt.md) · [Русский](README.ru.md) · [Italiano](README.it.md) · [Bahasa Indonesia](README.id.md)

FreeHand AI 编程助手的非官方繁体中文（台湾）版。

官方 0.2.2 预览版已内置繁体中文。本分支改良台湾用语，默认采用 zh-TW，并保留官方全部 16 种界面语言。

桌面和网页的新用户配置默认使用繁体中文。已有配置保留所选语言。可在“设置 → 外观 → 语言”中切换语言。代码、消息和终端输出均保留原文。

## Windows · [English](README.md) / [繁體中文](README.zh-TW.md)

1. 关闭 FreeHand 0.2.2。
2. 备份下方路径中的 web 文件夹。
3. 将发布压缩包中 web 文件夹内的文件解压至已安装的 web 文件夹。
4. 重新打开 FreeHand。

若要撤销补丁，请恢复备份。上游更新可能覆盖这些文件。

[FreeHand zh-TW 0.2.2.1](https://github.com/ap2332/FreeHand-traditional-chinese-taiwan/releases/tag/zh-tw-hotfix-v0.2.2.1) · [0.2.2](https://github.com/ap2332/FreeHand-traditional-chinese-taiwan/releases/tag/zh-tw-v0.2.2)

[Windows x64 安装程序](https://github.com/ap2332/FreeHand-traditional-chinese-taiwan/releases/download/zh-tw-hotfix-v0.2.2.1/FreeHand-zh-TW-0.2.2-windows-x64-setup.exe) · [Windows x64 免安装 ZIP](https://github.com/ap2332/FreeHand-traditional-chinese-taiwan/releases/download/zh-tw-hotfix-v0.2.2.1/FreeHand-zh-TW-0.2.2-windows-x64-portable.zip) · [界面补丁 ZIP](https://github.com/ap2332/FreeHand-traditional-chinese-taiwan/releases/download/zh-tw-hotfix-v0.2.2.1/FreeHand-zh-TW-0.2.2.zip)

    %LOCALAPPDATA%\Programs\freehand-desktop\resources\freehand\_internal\freehand\web

在 macOS、Linux 或 Windows x64 从源码构建桌面版时，请使用 Node 22.12 或更高版本。官方 CLI 自 0.2.0 起原生支持 Windows。

使用官方 CLI 时，请先安装 [Git for Windows](https://git-scm.com/download/win) 和 uv。请参阅 [Windows 安装说明](docs/windows.md) 和上游 [install.ps1](install.ps1) 脚本。

    uv tool install --python 3.12 freehand-ai

## Web · uv

    uv run freehand web

包含 AI 生成的内容。请遵守第三方署名要求。

[Microsoft FreeHand](https://github.com/microsoft/FreeHand) · [MIT](THIRD_PARTY_NOTICES.md#microsoft-freehand) · [MIT-0 / 0BSD](LICENSE.md) · [Third-party notices](THIRD_PARTY_NOTICES.md)
