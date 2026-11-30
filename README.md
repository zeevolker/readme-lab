# EXP-001 — Motion Without JavaScript

Tiga gambar 240 × 144 px dengan komposisi yang sama. Titik hijau mengorbit, bentuk di tengah berputar dan membesar hingga 135%, lalu kembali ke skala awal. Satu siklus berlangsung 3,6 detik tanpa kedipan.

| SVG · SMIL | SVG · CSS keyframes | Animated GIF |
| --- | --- | --- |
| ![Belah ketupat berputar dan berubah skala dengan titik hijau mengorbit, versi SMIL](assets/motion-smil.svg) | ![Belah ketupat berputar dan berubah skala dengan titik hijau mengorbit, versi CSS](assets/motion-css.svg) | ![Belah ketupat berputar dan berubah skala dengan titik hijau mengorbit, versi GIF](assets/motion.gif) |
| 1.144 byte | 1.148 byte | 133.761 byte |

[Alternatif statis (SVG, 732 byte)](assets/motion-static.svg)

## Pengujian lokal

Chrome 158.0.8127.88, halaman HTML lokal dengan tag img. Keempat aset tampil. SMIL, CSS, dan GIF bergerak pada pengaturan standar. Alternatif statis tetap diam. Saat pengurangan gerak diemulasikan pada halaman, ketiga gambar tetap bergerak. Gunakan tautan alternatif statis untuk melihat komposisi tanpa gerak. GIF menyimpan 60 frame di dalam satu file.

Project owner telah memverifikasi bahwa SVG SMIL, SVG CSS keyframes, dan GIF animasi bergerak saat tampil langsung pada README GitHub.

## Reproduksi

Jalankan dari root laboratorium dengan Python dan Pillow.

    python -m pip install Pillow
    python generators/generate.py

## Eksperimen lanjutan

- [EXP-002 — Morphogenesis](experiments/002-morphogenesis/README.md)
- [EXP-003 — Breaking the Grid](experiments/003-breaking-the-grid/README.md)
- [EXP-004 — Environmental Adaptation](experiments/004-environmental-adaptation/README.md)
- [EXP-005 — Nonlinear Experience](experiments/005-nonlinear-experience/README.md)
