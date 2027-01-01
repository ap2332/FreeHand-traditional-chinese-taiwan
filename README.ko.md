# FreeHand · 繁體中文（台灣）

[English](README.md) · [繁體中文（台灣）](README.zh-TW.md) · [简体中文](README.zh-CN.md) · [Español](README.es.md) · [Deutsch](README.de.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Français](README.fr.md) · [Português](README.pt.md) · [Русский](README.ru.md) · [Italiano](README.it.md) · [Bahasa Indonesia](README.id.md)

FreeHand의 비공식 중국어 번체(대만) 버전입니다.

공식 0.2.2 미리 보기에는 번체 중국어가 포함되어 있습니다. 이 포크는 대만 용어를 개선하고 zh-TW를 기본값으로 사용하며 공식 16개 언어를 유지합니다.

새 데스크톱 및 웹 프로필은 중국어 번체를 사용합니다. 기존 프로필은 선택한 언어를 유지합니다. 설정 → 모양 → 언어에서 변경하세요. 코드, 메시지, 터미널 출력은 원문을 유지합니다.

## Windows · [English](README.md) / [繁體中文](README.zh-TW.md)

1. FreeHand 0.2.2을 종료하세요.
2. 아래의 web 폴더를 백업하세요.
3. 릴리스 압축 파일의 web 폴더에 있는 파일를 설치된 web 폴더에 풀어 넣으세요.
4. FreeHand를 다시 여세요.

패치를 제거하려면 백업을 복원하세요. 원본 프로젝트의 업데이트가 이 파일을 덮어쓸 수 있습니다.

[FreeHand zh-TW 0.2.2.1](https://github.com/ap2332/FreeHand-traditional-chinese-taiwan/releases/tag/zh-tw-hotfix-v0.2.2.1) · [0.2.2](https://github.com/ap2332/FreeHand-traditional-chinese-taiwan/releases/tag/zh-tw-v0.2.2)

[Windows x64 설치 파일](https://github.com/ap2332/FreeHand-traditional-chinese-taiwan/releases/download/zh-tw-hotfix-v0.2.2.1/FreeHand-zh-TW-0.2.2-windows-x64-setup.exe) · [Windows x64 무설치 ZIP](https://github.com/ap2332/FreeHand-traditional-chinese-taiwan/releases/download/zh-tw-hotfix-v0.2.2.1/FreeHand-zh-TW-0.2.2-windows-x64-portable.zip) · [인터페이스 패치 ZIP](https://github.com/ap2332/FreeHand-traditional-chinese-taiwan/releases/download/zh-tw-hotfix-v0.2.2.1/FreeHand-zh-TW-0.2.2.zip)

    %LOCALAPPDATA%\Programs\freehand-desktop\resources\freehand\_internal\freehand\web

macOS, Linux 또는 Windows x64에서 소스로 데스크톱 앱을 빌드하려면 Node 22.12 이상을 사용하세요. 공식 CLI는 0.2.0부터 Windows 네이티브 실행을 지원합니다.

공식 CLI의 경우 [Git for Windows](https://git-scm.com/download/win)와 uv를 설치하세요. [Windows 안내](docs/windows.md)와 [install.ps1](install.ps1)을 참조하세요.

    uv tool install --python 3.12 freehand-ai

## Web · uv

    uv run freehand web

AI 생성 콘텐츠가 포함됩니다. 타사 저작자 표시 조건을 확인하세요.

[Microsoft FreeHand](https://github.com/microsoft/FreeHand) · [MIT](THIRD_PARTY_NOTICES.md#microsoft-freehand) · [MIT-0 / 0BSD](LICENSE.md) · [Third-party notices](THIRD_PARTY_NOTICES.md)
