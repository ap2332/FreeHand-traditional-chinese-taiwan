# FreeHand · 繁體中文（台灣）

[English](README.md) · [繁體中文（台灣）](README.zh-TW.md) · [简体中文](README.zh-CN.md) · [Español](README.es.md) · [Deutsch](README.de.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Français](README.fr.md) · [Português](README.pt.md) · [Русский](README.ru.md) · [Italiano](README.it.md) · [Bahasa Indonesia](README.id.md)

Interface non officielle de FreeHand en chinois traditionnel de Taïwan.

La version officielle 0.2.2 en préversion inclut déjà le chinois traditionnel. Ce fork améliore la terminologie taïwanaise, utilise zh-TW par défaut et conserve les 16 langues.

Les nouveaux profils de bureau et web utilisent le chinois traditionnel. Les profils existants conservent la langue sélectionnée. Changez la langue dans Paramètres → Apparence → Langue. Le code, les messages et les sorties du terminal restent dans leur langue d’origine.

## Windows · [English](README.md) / [繁體中文](README.zh-TW.md)

1. Fermez FreeHand 0.2.2.
2. Sauvegardez le dossier web indiqué ci-dessous.
3. Extrayez les fichiers du dossier web de l’archive de la version dans le dossier web installé.
4. Rouvrez FreeHand.

Pour supprimer le correctif, restaurez la sauvegarde. Une mise à jour du projet d’origine peut écraser ces fichiers.

[FreeHand zh-TW 0.2.2.1](https://github.com/ap2332/FreeHand-traditional-chinese-taiwan/releases/tag/zh-tw-hotfix-v0.2.2.1) · [0.2.2](https://github.com/ap2332/FreeHand-traditional-chinese-taiwan/releases/tag/zh-tw-v0.2.2)

[Programme d’installation Windows x64](https://github.com/ap2332/FreeHand-traditional-chinese-taiwan/releases/download/zh-tw-hotfix-v0.2.2.1/FreeHand-zh-TW-0.2.2-windows-x64-setup.exe) · [ZIP Windows x64 sans installation](https://github.com/ap2332/FreeHand-traditional-chinese-taiwan/releases/download/zh-tw-hotfix-v0.2.2.1/FreeHand-zh-TW-0.2.2-windows-x64-portable.zip) · [Correctif d’interface ZIP](https://github.com/ap2332/FreeHand-traditional-chinese-taiwan/releases/download/zh-tw-hotfix-v0.2.2.1/FreeHand-zh-TW-0.2.2.zip)

    %LOCALAPPDATA%\Programs\freehand-desktop\resources\freehand\_internal\freehand\web

Pour compiler l’application de bureau à partir des sources sur macOS, Linux ou Windows x64, utilisez Node 22.12 ou ultérieur. L’interface CLI officielle prend en charge Windows en natif depuis la version 0.2.0.

Pour la CLI officielle, installez [Git for Windows](https://git-scm.com/download/win) et uv. Consultez la [documentation Windows](docs/windows.md) et [install.ps1](install.ps1).

    uv tool install --python 3.12 freehand-ai

## Web · uv

    uv run freehand web

Contient du contenu généré par IA. Vérifiez les obligations d’attribution.

[Microsoft FreeHand](https://github.com/microsoft/FreeHand) · [MIT](THIRD_PARTY_NOTICES.md#microsoft-freehand) · [MIT-0 / 0BSD](LICENSE.md) · [Third-party notices](THIRD_PARTY_NOTICES.md)
