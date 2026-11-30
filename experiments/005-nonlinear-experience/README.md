# EXP-005 — Nonlinear Experience

Satu bentuk, tiga cara membaca. Mulai dari jalur mana pun, lalu ikuti tautan di dalam panel atau kembali untuk membuka jalur lain.

<a name="exp005-routes"></a>

[Observe](#exp005-observe) · [Deconstruct](#exp005-deconstruct) · [Reconstruct](#exp005-reconstruct) · [Langsung ke titik sambung](#exp005-joint-map)

Ketiga ringkasan di bawah juga bisa dibuka langsung. Tautan terakhir mengarah ke panel bersarang yang mula-mula tertutup.

<details>

<summary><img src="assets/observe.svg" width="56" height="24" alt=""> <strong>Observe</strong> · Lihat bentuk utuh</summary>

<a name="exp005-observe"></a>

### Bentuk utuh

<img src="assets/observe.svg" width="100%" alt="Tiga fragmen berwarna bertemu pada satu pusat dan membentuk simpul asimetris.">

Ikuti lengkung ungu ke pusat, lalu perhatikan **ruang kosong** yang tertinggal di antara tiga bagian.

[Urai bentuk → Deconstruct](#exp005-deconstruct) · [Kembali ke jalur](#exp005-routes)

</details>

<details>

<summary><strong>Deconstruct</strong> · Pisahkan fragmennya</summary>

<a name="exp005-deconstruct"></a>

### Tiga fragmen

![Lengkung ungu, garis patah mint, dan busur kuning terpisah pada tiga sumbu.](assets/deconstruct.svg)

1. **Lengkung** mengarahkan mata ke pusat.
2. **Garis patah** memberi perubahan arah.
3. **Busur pendek** menetapkan batas bentuk.

<details>

<summary><strong>Peta sambungan</strong> · Buka lapisan kedua</summary>

<a name="exp005-joint-map"></a>

#### Titik sambung

Gunakan pusat sebagai titik `(0, 0)`. Pertahankan jarak antarujung agar bentuk masih terbaca ketika salah satu fragmen dipindahkan.

[Susun kembali → Reconstruct](#exp005-reconstruct) · [Kembali ke jalur](#exp005-routes)

</details>

[Lihat bentuk utuh → Observe](#exp005-observe)

</details>

<details>

<summary><strong>Reconstruct</strong> · Ubah susunannya</summary>

<a name="exp005-reconstruct"></a>

### Susunan baru

![Tiga fragmen yang sama disusun ulang dari kiri bawah ke kanan atas.](assets/reconstruct.svg)

Pertahankan lengkung. Pindahkan garis patah ke sisi berlawanan, lalu putar busur hingga ritmenya berpindah dari pusat ke diagonal.

[Periksa sambungan](#exp005-joint-map) · [Bandingkan dengan Observe](#exp005-observe) · [Kembali ke jalur](#exp005-routes)

</details>

## Uji lokal

Uji memakai hasil render cmark-gfm di Chrome 158.0.8127.88, dengan viewport 900, 390, dan 360 px. Panel utama dan panel bersarang dapat dibuka dan ditutup dengan klik atau sentuhan. Judul, daftar, penekanan, kode sebaris, dan artwork dirender di dalam panel. Thumbnail di dalam summary juga membuka dan menutup Observe.

Di desktop, Tab melewati empat tautan indeks lalu mencapai summary Observe. Enter membuka panel dan Spasi menutupnya. Tautan kembali mengarah ke indeks. Tidak terdeteksi overflow horizontal pada ukuran yang diuji.

| Viewport | Tautan ke panel tertutup | Tautan ke target bersarang | URL langsung ke target bersarang |
| ---: | --- | --- | --- |
| 900 px | Membuka panel | Membuka kedua panel | Membuka kedua panel |
| 390 px | Membuka panel | Membuka kedua panel | Membuka kedua panel |
| 360 px | Membuka panel | Membuka kedua panel | Membuka kedua panel |

Jika host atau browser tidak membuka target tertutup dari tautannya, gunakan judul panel yang sesuai. Hasil di atas berasal dari fixture lokal dan belum mencakup sanitasi atau navigasi GitHub.

Uji GitHub berikutnya perlu memeriksa hasil penyaringan HTML, gambar di dalam `summary`, dan perilaku tautan ketika target berada di dalam dua panel tertutup. [Dokumentasi panel lipat GitHub](https://docs.github.com/en/get-started/writing-on-github/working-with-advanced-formatting/organizing-information-with-collapsed-sections) · [Dokumentasi anchor kustom GitHub](https://docs.github.com/en/get-started/writing-on-github/getting-started-with-writing-and-formatting/basic-writing-and-formatting-syntax#custom-anchors)
