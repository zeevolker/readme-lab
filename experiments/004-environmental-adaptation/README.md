# EXP-004 — Environmental Adaptation

Bisakah README memilih pengalaman visual yang berbeda berdasarkan preferensi tema?

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="light.svg">
  <img src="light.svg" width="100%" alt="Komposisi abstrak bertema lingkungan: cakram biru pada kisi krem di tema terang, atau arus ungu dan orbit miring di tema gelap.">
</picture>

[Terang · Solar Survey](light.svg) memakai kisi, cakram berarsir, dan bidang warna yang tersusun tegak lurus. [Gelap · Night Current](dark.svg) memakai ruang biru gelap, arus diagonal, dan orbit elips. Kedua SVG statis memakai rasio 9:4.

## Uji lokal

Chrome 158.0.8127.88 menampilkan blok HTML README di halaman lokal. Aset yang dipilih diperiksa melalui currentSrc.

| Viewport | Terang → gelap → terang | Ukuran tampilan |
| ---: | --- | ---: |
| 900 px | light.svg → dark.svg → light.svg | 884 × 393 px |
| 390 px | light.svg → dark.svg → light.svg | 374 × 166 px |
| 360 px | light.svg → dark.svg → light.svg | 344 × 153 px |

Perubahan terjadi tanpa memuat ulang halaman atau mengubah markup. Saat kedua elemen source sengaja dibuat tidak cocok pada halaman uji terpisah, img memuat light.svg pada kedua preferensi. Ukuran file light.svg 1.657 byte dan dark.svg 1.840 byte.

Untuk pengujian di GitHub, catat preferensi warna browser atau sistem dan pengaturan tema akun sebagai dua hal terpisah. Uji mode yang mengikuti sistem dan, bila tersedia, tema akun tetap yang berlawanan dengan sistem. Bandingkan tema antarmuka GitHub dengan file gambar yang benar-benar dipilih. [Dokumentasi pengaturan tema GitHub](https://docs.github.com/en/get-started/accessibility/managing-your-theme-settings)

## Verifikasi project owner di GitHub

| Preferensi sistem | Tema GitHub | Artwork |
| --- | --- | --- |
| Light | Light | Solar Survey |
| Light | Dark | Solar Survey |
| Dark | Light | Night Current |
| Dark | Dark | Night Current |

Perubahan tema GitHub tidak mengganti artwork. Pada lingkungan yang diuji, pilihan mengikuti preferensi warna sistem atau browser.
