# EXP-003 — Breaking the Grid

Seberapa jauh README dapat menyusun modul asimetris dengan HTML dan Markdown bawaan?

## A — Inline Composition

<p align="center">
  <img src="assets/inline-wide.svg" width="272" height="112" alt="Tiga kurva terang pada bidang biru">
  <img src="assets/inline-mid.svg" width="132" height="112" alt="Dua segitiga pada bidang krem">
  <img src="assets/inline-small.svg" width="88" height="112" alt="Cincin hitam pada bidang jingga">
</p>

Tiga gambar berbagi tinggi dan memiliki lebar berbeda. Satu paragraf memusatkan susunan, termasuk saat gambar turun ke baris berikutnya.

## B — Table Composition

<table>
  <thead>
    <tr><th colspan="3">Studi lipatan</th></tr>
  </thead>
  <tbody>
    <tr>
      <td rowspan="2" align="center" valign="middle"><img src="assets/table-portrait.svg" width="116" height="166" alt="Bidang jingga miring pada kisi vertikal"></td>
      <td colspan="2" align="center"><img src="assets/table-span.svg" width="210" height="78" alt="Dua garis zig-zag pada bidang biru"></td>
    </tr>
    <tr>
      <td align="left"><strong>Garis lipat</strong><br>Pertemuan dua arah.</td>
      <td align="right">Studi bentuk<br>01 / 02</td>
    </tr>
  </tbody>
</table>

Modul potret memakai `rowspan`. Artwork horizontal dan judul memakai `colspan`. Catatan di baris bawah adalah teks HTML yang bisa dipilih dan disunting.

## C — Asymmetric Composition

<p align="left">
  <img src="assets/asym-field.svg" width="72%" alt="Gelombang jingga pada bidang gelap">
</p>

<p align="right">
  <img src="assets/asym-offset.svg" width="118" height="68" alt="Garis patah biru pada bidang krem">
  <img src="assets/asym-terminal.svg" width="74" height="68" alt="Cincin dengan titik tengah pada bidang biru">
</p>

Bidang utama menempel ke kiri. Dua modul kecil menempel ke kanan pada baris berikutnya. Posisi yang berlawanan menyisakan ruang kosong tanpa sel atau gambar pengganjal. Lebar bidang utama mengikuti lebar paragraf di browser lokal.

## Uji lokal

Chrome 158.0.8127.88, dengan HTML spesimen ditampilkan langsung tanpa stylesheet GitHub. Angka dimensi dalam piksel.

| Viewport | A · gambar per baris | B · lebar tabel / overflow | C · bidang utama |
| ---: | :--- | :--- | :--- |
| 900 | 3 | 342 / 0 | 636 × 223 |
| 390 | 1+2 | 342 / 0 | 269 × 94 |
| 360 | 1+2 | 342 / 0 | 248 × 87 |
| 320 | 1+2 | 336 / 32 | 219 × 77 |

A tetap rata tengah pada setiap baris. B mempertahankan sel gabungan dan ukuran gambar. C mempertahankan bidang kiri, modul kecil rata kanan, dan rasio bidang utama. A dan C tidak melewati area konten pada ukuran yang diuji. Penggantian satu gambar A dengan rasio yang sama mempertahankan posisi dan sumber tujuh gambar lain.

Ganti satu modul di `assets/` dengan mempertahankan rasio SVG dan atribut ukurannya. Setiap posisi menunjuk ke file sendiri. Isi tabel dapat diubah langsung di README.

GitHub memproses dan menyaring HTML sebelum menampilkan README. Periksa apakah `align`, `valign`, `colspan`, `rowspan`, serta `width` dan `height` (terutama `width="72%"`) dipertahankan atau diterapkan berbeda. Periksa juga apakah tabel bergulir secara lokal atau membuat halaman melebar. [Dokumentasi GitHub Markup](https://github.com/github/markup#github-markup)

**Verifikasi project owner di GitHub.** Di desktop, susunan inline, sel tabel gabungan, dan perataan asimetris lulus. Di mobile, wrapping alami, tabel tanpa overflow, serta proporsi dan perataan lulus.
