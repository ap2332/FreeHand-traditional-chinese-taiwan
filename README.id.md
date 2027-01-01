# FreeHand · 繁體中文（台灣）

[English](README.md) · [繁體中文（台灣）](README.zh-TW.md) · [简体中文](README.zh-CN.md) · [Español](README.es.md) · [Deutsch](README.de.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Français](README.fr.md) · [Português](README.pt.md) · [Русский](README.ru.md) · [Italiano](README.it.md) · [Bahasa Indonesia](README.id.md)

Antarmuka FreeHand tidak resmi dalam bahasa Mandarin tradisional Taiwan.

Pratinjau resmi 0.2.2 sudah mencakup bahasa Tionghoa tradisional. Fork ini memperbaiki istilah Taiwan, memakai zh-TW secara bawaan, dan mempertahankan 16 bahasa.

Profil desktop dan web baru menggunakan bahasa Tionghoa tradisional. Profil yang ada mempertahankan bahasa yang dipilih. Ubah bahasa melalui Pengaturan → Tampilan → Bahasa. Kode, pesan, dan keluaran terminal tetap dalam bahasa asli.

## Windows · [English](README.md) / [繁體中文](README.zh-TW.md)

1. Tutup FreeHand 0.2.2.
2. Cadangkan folder web yang tercantum di bawah.
3. Ekstrak berkas dari folder web dalam arsip rilis ke folder web yang terpasang.
4. Buka kembali FreeHand.

Pulihkan cadangan untuk menghapus tambalan. Pembaruan dari proyek asal dapat menimpa berkas tersebut.

[FreeHand zh-TW 0.2.2.1](https://github.com/ap2332/FreeHand-traditional-chinese-taiwan/releases/tag/zh-tw-hotfix-v0.2.2.1) · [0.2.2](https://github.com/ap2332/FreeHand-traditional-chinese-taiwan/releases/tag/zh-tw-v0.2.2)

[Pemasang Windows x64](https://github.com/ap2332/FreeHand-traditional-chinese-taiwan/releases/download/zh-tw-hotfix-v0.2.2.1/FreeHand-zh-TW-0.2.2-windows-x64-setup.exe) · [ZIP Windows x64 tanpa instalasi](https://github.com/ap2332/FreeHand-traditional-chinese-taiwan/releases/download/zh-tw-hotfix-v0.2.2.1/FreeHand-zh-TW-0.2.2-windows-x64-portable.zip) · [Patch antarmuka ZIP](https://github.com/ap2332/FreeHand-traditional-chinese-taiwan/releases/download/zh-tw-hotfix-v0.2.2.1/FreeHand-zh-TW-0.2.2.zip)

    %LOCALAPPDATA%\Programs\freehand-desktop\resources\freehand\_internal\freehand\web

Untuk membangun aplikasi desktop dari kode sumber di macOS, Linux, atau Windows x64, gunakan Node 22.12 atau yang lebih baru. CLI resmi mendukung Windows secara native sejak versi 0.2.0.

Untuk CLI resmi, pasang [Git for Windows](https://git-scm.com/download/win) dan uv. Lihat [panduan Windows](docs/windows.md) dan [install.ps1](install.ps1).

    uv tool install --python 3.12 freehand-ai

## Web · uv

    uv run freehand web

Memuat konten buatan AI. Periksa ketentuan atribusi pihak ketiga.

[Microsoft FreeHand](https://github.com/microsoft/FreeHand) · [MIT](THIRD_PARTY_NOTICES.md#microsoft-freehand) · [MIT-0 / 0BSD](LICENSE.md) · [Third-party notices](THIRD_PARTY_NOTICES.md)
