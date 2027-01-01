# FreeHand · 繁體中文（台灣）

[English](README.md) · [繁體中文（台灣）](README.zh-TW.md) · [简体中文](README.zh-CN.md) · [Español](README.es.md) · [Deutsch](README.de.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Français](README.fr.md) · [Português](README.pt.md) · [Русский](README.ru.md) · [Italiano](README.it.md) · [Bahasa Indonesia](README.id.md)

Interfaccia non ufficiale di FreeHand in cinese tradizionale di Taiwan.

L’anteprima ufficiale 0.2.2 include già il cinese tradizionale. Questo fork migliora la terminologia taiwanese, usa zh-TW per impostazione predefinita e conserva tutte le 16 lingue.

I nuovi profili desktop e web usano il cinese tradizionale. I profili esistenti mantengono la lingua selezionata. Cambia lingua in Impostazioni → Aspetto → Lingua. Il codice, i messaggi e l'output del terminale mantengono la lingua originale.

## Windows · [English](README.md) / [繁體中文](README.zh-TW.md)

1. Chiudi FreeHand 0.2.2.
2. Esegui una copia di sicurezza della cartella web indicata di seguito.
3. Estrai i file dalla cartella web dell'archivio della versione nella cartella web installata.
4. Riapri FreeHand.

Ripristina la copia di sicurezza per rimuovere la patch. Un aggiornamento del progetto originale può sovrascrivere questi file.

[FreeHand zh-TW 0.2.2.1](https://github.com/ap2332/FreeHand-traditional-chinese-taiwan/releases/tag/zh-tw-hotfix-v0.2.2.1) · [0.2.2](https://github.com/ap2332/FreeHand-traditional-chinese-taiwan/releases/tag/zh-tw-v0.2.2)

[Programma di installazione Windows x64](https://github.com/ap2332/FreeHand-traditional-chinese-taiwan/releases/download/zh-tw-hotfix-v0.2.2.1/FreeHand-zh-TW-0.2.2-windows-x64-setup.exe) · [ZIP Windows x64 senza installazione](https://github.com/ap2332/FreeHand-traditional-chinese-taiwan/releases/download/zh-tw-hotfix-v0.2.2.1/FreeHand-zh-TW-0.2.2-windows-x64-portable.zip) · [Patch dell’interfaccia ZIP](https://github.com/ap2332/FreeHand-traditional-chinese-taiwan/releases/download/zh-tw-hotfix-v0.2.2.1/FreeHand-zh-TW-0.2.2.zip)

    %LOCALAPPDATA%\Programs\freehand-desktop\resources\freehand\_internal\freehand\web

Per compilare il programma desktop da sorgente su macOS, Linux o Windows x64, usa Node 22.12 o una versione successiva. La CLI ufficiale supporta Windows nativo dalla versione 0.2.0.

Per la CLI ufficiale, installa [Git for Windows](https://git-scm.com/download/win) e uv. Consulta la [guida Windows](docs/windows.md) e [install.ps1](install.ps1).

    uv tool install --python 3.12 freehand-ai

## Web · uv

    uv run freehand web

Include contenuti generati da IA. Verifica gli obblighi di attribuzione.

[Microsoft FreeHand](https://github.com/microsoft/FreeHand) · [MIT](THIRD_PARTY_NOTICES.md#microsoft-freehand) · [MIT-0 / 0BSD](LICENSE.md) · [Third-party notices](THIRD_PARTY_NOTICES.md)
