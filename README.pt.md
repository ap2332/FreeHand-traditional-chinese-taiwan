# FreeHand · 繁體中文（台灣）

[English](README.md) · [繁體中文（台灣）](README.zh-TW.md) · [简体中文](README.zh-CN.md) · [Español](README.es.md) · [Deutsch](README.de.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Français](README.fr.md) · [Português](README.pt.md) · [Русский](README.ru.md) · [Italiano](README.it.md) · [Bahasa Indonesia](README.id.md)

Interface não oficial do FreeHand em chinês tradicional de Taiwan.

A prévia oficial 0.2.2 já inclui chinês tradicional. Este fork melhora a terminologia de Taiwan, usa zh-TW por padrão e preserva os 16 idiomas.

Os novos perfis de desktop e web usam chinês tradicional. Os perfis existentes mantêm o idioma selecionado. Altere o idioma em Configurações → Aparência → Idioma. O código, as mensagens e a saída do terminal permanecem no idioma original.

## Windows · [English](README.md) / [繁體中文](README.zh-TW.md)

1. Feche o FreeHand 0.2.2.
2. Faça uma cópia de segurança da pasta web indicada abaixo.
3. Extraia os arquivos da pasta web do pacote da versão para a pasta web instalada.
4. Abra o FreeHand novamente.

Restaure a cópia de segurança para remover a correção. Uma atualização do projeto original pode sobrescrever esses arquivos.

[FreeHand zh-TW 0.2.2.1](https://github.com/ap2332/FreeHand-traditional-chinese-taiwan/releases/tag/zh-tw-hotfix-v0.2.2.1) · [0.2.2](https://github.com/ap2332/FreeHand-traditional-chinese-taiwan/releases/tag/zh-tw-v0.2.2)

[Instalador Windows x64](https://github.com/ap2332/FreeHand-traditional-chinese-taiwan/releases/download/zh-tw-hotfix-v0.2.2.1/FreeHand-zh-TW-0.2.2-windows-x64-setup.exe) · [ZIP Windows x64 sem instalação](https://github.com/ap2332/FreeHand-traditional-chinese-taiwan/releases/download/zh-tw-hotfix-v0.2.2.1/FreeHand-zh-TW-0.2.2-windows-x64-portable.zip) · [Patch de interface ZIP](https://github.com/ap2332/FreeHand-traditional-chinese-taiwan/releases/download/zh-tw-hotfix-v0.2.2.1/FreeHand-zh-TW-0.2.2.zip)

    %LOCALAPPDATA%\Programs\freehand-desktop\resources\freehand\_internal\freehand\web

Para compilar a aplicação de desktop a partir do código-fonte no macOS, Linux ou Windows x64, use Node 22.12 ou posterior. A CLI oficial oferece suporte nativo ao Windows desde a versão 0.2.0.

Para a CLI oficial, instale [Git for Windows](https://git-scm.com/download/win) e uv. Consulte as [instruções do Windows](docs/windows.md) e [install.ps1](install.ps1).

    uv tool install --python 3.12 freehand-ai

## Web · uv

    uv run freehand web

Inclui conteúdo gerado por IA. Verifique as exigências de atribuição.

[Microsoft FreeHand](https://github.com/microsoft/FreeHand) · [MIT](THIRD_PARTY_NOTICES.md#microsoft-freehand) · [MIT-0 / 0BSD](LICENSE.md) · [Third-party notices](THIRD_PARTY_NOTICES.md)
