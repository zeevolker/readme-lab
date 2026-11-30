# EXP-002 — Morphogenesis

Bisakah kontur berubah bentuk secara kontinu dalam gambar SVG yang tersemat di GitHub README?

![Tiga belas kontur berlapis berubah dari elips menjadi persegi membulat, bentuk tiga cuping, dan bentuk lima cuping](morphogenesis.svg)

[Alternatif statis](static.svg) menampilkan bentuk tiga cuping.

Tiga belas kontur memakai 24 segmen Bézier kubik dengan urutan titik yang sama pada setiap keyframe. SMIL menginterpolasi atribut `d`. Kurva easing memperlambat perubahan di setiap simpul, dan keyframe terakhir identik dengan keyframe pertama untuk menutup siklus 12 detik. Warna dan latar tetap sepanjang siklus.

**Uji lokal.** Kedua aset tampil sebagai gambar tersemat di Chrome 158.0.8127.88. Pada 12 cuplikan melintasi batas siklus, rasio sebaran jari-jari kontur luar berubah ketika siluet berubah. Tepat di sekitar batas siklus, kontur kembali ke bentuk awal tanpa loncatan teramati. Aset statis tetap diam. Ukuran aset animasi 69.028 byte dan aset statis 11.766 byte. Project owner telah memverifikasi di GitHub bahwa geometri berubah dengan halus dan siklusnya berulang tanpa loncatan yang terlihat.

Jalankan `python generate.py` dari direktori ini untuk menghasilkan kedua SVG. Generator memakai pustaka standar Python.
