# Materi Slide Presentasi (10 Slide), Panduan Video 3 Menit & Self-Assessment Rubrik (Langkah 12)

**Pelaksana:** Felich Pehagasa Ginting (`202515026` — Teknologi Rekayasa Perangkat Lunak)  
**Target Waktu Presentasi:** 10 menit (maksimal 10 slide — siap disalin ke **Figma Slides** atau **Canva**)

---

## Bagian A — Struktur 10 Slide Presentasi

### Slide 1 — Judul
- **Judul:** Usability Testing: Aplikasi Edukasi Petani Sawit Berkelanjutan (**Sawit Lestari Edu**)
- **Subjudul:** Evaluasi ISO 9241-11 & Iterasi Desain Berbasis Data (Standar RSPO/ISPO)
- **Identitas:** Felich Pehagasa Ginting · NIM `202515026` · Teknologi Rekayasa Perangkat Lunak · MK Teknologi UI/UX (Modul 9)
- **Visual:** Screenshot `docs/figma/exports/png/01_splash.png` & `04_home_beranda.png` dalam frame iPhone 15.

### Slide 2 — Latar Belakang & Target Pengguna
- **Masalah:** Petani swadaya kelapa sawit butuh akses mudah untuk praktik budidaya RSPO/ISPO, namun aplikasi digital sering gagal dipakai karena ikon ambigu, teks kecil di bawah terik matahari, dan alur rumit.
- **Profil Pengguna:** Usia 35–60 tahun · Literasi smartphone dasar · Pemakaian outdoor · Akses internet terbatas.
- **Tujuan UT:** Mengukur *Effectiveness, Efficiency, Satisfaction* (ISO 9241-11) pada prototype V1 dan memvalidasi perbaikan V2.

### Slide 3 — Metode & Skenario Pengujian
- **Metode:** Moderated *Think Aloud* + Kuesioner **SUS** (10 item Bahasa Indonesia) + Wawancara Singkat.
- **Partisipan:** 5 peserta uji simulasi petani sawit (`P1`–`P5`, usia 38–58 tahun).
- **3 Skenario Tugas:**
  1. Cari jadwal & dosis pupuk kelapa sawit bulan ini (*Jadwal Pemupukan*).
  2. Baca modul *"Pemupukan Berkelanjutan"* dan tandai selesai (*Modul Pelatihan*).
  3. Kerjakan kuis budidaya hingga melihat hasil (*Kuis Budidaya*).

### Slide 4 — Hasil Kuantitatif V1 (Baseline)
- **Task Success Rate:** Tugas 1 `80%` · Tugas 2 `60%` · Tugas 3 `80%`.
- **Rata-Rata Waktu:** T1 `53,0 dtk` · T2 `96,0 dtk` · T3 `55,0 dtk`.
- **Skor SUS Rata-Rata V1:** **`58,5 / 100`** *(Di bawah standar industri `68` — Kategori: Perlu Revisi Besar)*.
- **Insight Kunci:** Hambatan terbesar muncul pada peserta usia 50+ (`P2`, `P4`) di Tugas 2.

### Slide 5 — 3 Temuan Utama V1 (Dengan Bukti Screenshot)
1. **Tombol `← Kembali` kurang mencolok (4/5 peserta):** Menyatu di header hijau tanpa kotak tombol tegas. *(Bukti: `06_detail_modul.png`)*
2. **Teks materi & ikon menu belum optimal untuk usia 50+ (3/5 peserta):** Peserta mengernyit & sempat tertukar ikon menu. *(Bukti: `04_home_beranda.png`)*
3. **CTA `Tandai Selesai` kurang menonjol konteksnya (3/5 peserta):** 2 peserta stuck >2 menit di Tugas 2. *(Bukti: `06_detail_modul.png`)*

### Slide 6 — Perbaikan Utama 1 & 2 (Before vs After: Beranda & Detail Modul)
- **Visual Kiri (V1) vs Kanan (V2):**
  - `04_home_beranda.png` → `v2_04_home_beranda.png`: Tambah **banner Panduan Cepat** (dapat ditutup) + **sublabel deskriptif** di 4 kartu menu.
  - `06_detail_modul.png` → `v2_06_detail_modul.png`: Tombol pil putih **`← Kembali` (48px, kontras 9.9:1)** + teks materi **`18px`** dengan badge angka `1, 2, 3` + sticky bar `"Sudah selesai membaca?"` di atas tombol `56px` **`Tandai Modul Selesai`**.

### Slide 7 — Perbaikan Utama 3 (Before vs After: Kuis Budidaya)
- **Visual Kiri (V1) vs Kanan (V2):**
  - `08_kuis_budidaya.png` → `v2_08_kuis_budidaya.png`: Tambah tombol pil putih `← Kembali`, **badge `"Terpilih"`** + border tebal `3px #1A4D2E` pada opsi aktif, serta indikator `"1 jawaban dipilih"` di atas tombol `Kirim Jawaban`.
- **Audit Kontras WebAIM:** Semua warna V2 lolos WCAG AA/AAA (`6.2:1` s.d. `14.7:1`).

### Slide 8 — Perbandingan Skor SUS & Metrik (Before vs After)
- **Skor SUS:** `58,5` (V1) → **`83,0` (V2)** — naik **`+24,5 poin`** *(Kategori: Sangat Baik)*.
- **Task Success Rate:** `60%–80%` → **`100%`** di seluruh 3 tugas.
- **Efisiensi Waktu:** Rata-rata waktu turun **32%–41%**; rata-rata error turun **>83%**.

### Slide 9 — Refleksi Pembelajaran
- **Pelajaran Utama:**
  1. Desain yang terlihat rapi di layar desainer belum tentu mudah dipakai petani usia 50+ di luar ruangan.
  2. Perubahan kecil berbasis data (pil putih `← Kembali`, teks `18px`, label `"Terpilih"`) memberi lonjakan besar pada *effectiveness* dan *satisfaction*.
  3. Usability testing bukan tahap opsional, melainkan fondasi iterasi yang terukur dalam *Design Thinking*.

### Slide 10 — Penutup & Terima Kasih
- **Ringkasan Deliverable:**
  - Link Design File Figma: `https://www.figma.com/design/KVxvEWMJiHTCh25mgq3HBx/Usability-Testing---UI-UX?node-id=0-1&t=L3GQ6RqVzEVClFbO-1`
  - Link Prototype Figma: `https://www.figma.com/proto/KVxvEWMJiHTCh25mgq3HBx/Usability-Testing---UI-UX?node-id=1-23&p=f&viewport=-14%2C76%2C0.17&t=l2TEyEMthC86yVJS-1&scaling=min-zoom&content-scaling=fixed&starting-point-node-id=1%3A2&page-id=0%3A1`
  - Laporan PDF 8 Bagian · Slide Presentasi · Video Highlight 3 Menit.
- **Kontak / Identitas:** Felich Pehagasa Ginting (`202515026`) — Teknologi Rekayasa Perangkat Lunak.
- **Penutup:** *"Terima kasih. Silakan beri masukan (1 hal positif & 1 saran perbaikan)."*

---

## Bagian B — Panduan Membuat Video Highlight Screen Recording (3 Menit, MP4)

Agar cepat selesai dan sesuai Format Pengumpulan Modul 9:
1. Buka Prototype Figma V1 di HP/browser (ukuran iPhone 15), nyalakan **Screen Recorder** (bawaan HP / OBS / Win+G).
2. Rekam 1 sesi uji simulasi berdurasi ~3 menit dengan struktur:
   - **00:00 – 00:30:** Pembukaan singkat (judul aplikasi *Sawit Lestari Edu*, tujuan uji V1).
   - **00:30 – 01:15:** Cuplikan Tugas 1 (*Jadwal Pemupukan*) + komentar *Think Aloud*.
   - **01:15 – 02:15:** Cuplikan Tugas 2 (*Detail Modul*) yang memperlihatkan momen jeda/hambatan pada tombol `← Kembali` & `Tandai Selesai`.
   - **02:15 – 03:00:** Cuplikan Tugas 3 (*Kuis Budidaya*) + penutup singkat perbandingan perbaikan V2.
3. Simpan sebagai `Highlight_UT_SawitLestariEdu_202515026.mp4` (maks 3 menit), unggah ke **Google Drive** (*Anyone with the link can view*), dan salin linknya ke LMS.

---

## Bagian C — Lembar Self-Assessment Rubrik Praktikum (Wajib Diisi Sebelum Submit)

**Nama:** Felich Pehagasa Ginting | **NIM:** `202515026` | **Prodi:** Teknologi Rekayasa Perangkat Lunak

| No | Kriteria Penilaian | Skor Mandiri (1–4) | Bukti Pemenuhan |
|---|---|---|---|
| 1 | **Kelengkapan Prototype Figma** | **4** | 14 screen V1 lengkap (6 screen inti + 2 screen pendukung tugas + overlay + 3 slide onboarding + 3 langkah daftar) & 3 screen V2 di Stitch/Figma, palet sawit konsisten, font ≥16px, tombol ≥48px, hover state & anti dead-end. |
| 2 | **Kualitas Pelaksanaan Usability Testing** | **4** | 5 peserta uji simulasi (`P1`–`P5`), 3 skenario tugas lengkap bahasa petani, seluruh metrik (`success/time/clicks/errors/SUS`) tercatat sistematis di CSV & diverifikasi dengan `scripts/analyze_ut.py`. |
| 3 | **Analisis Temuan & Rekomendasi** | **4** | 5 pola masalah prioritas (≥3/5 peserta = High) didukung angka kuantitatif, kutipan kualitatif, bukti PNG V1, dan rekomendasi spesifik berbasis 10 Heuristik Nielsen. |
| 4 | **Iterasi & Dokumentasi Perbaikan V2** | **4** | 3 screen utama direvisi menjadi **V2 - Post Usability Test** (`CHG-01` s.d. `CHG-06`), lengkap dengan Changelog, perbandingan visual Before–After, audit kontras WebAIM, dan evaluasi ulang SUS (`58.5 → 83.0`). |
| 5 | **Kualitas Laporan & Presentasi** | **4** | Laporan lengkap 8 bagian (`docs/report/laporan-usability-testing.md`) siap ekspor PDF ≤15 hal, materi slide tepat 10 slide, bahasa jelas & profesional. |
| 6 | **Kerja Sama Tim / Kemandirian & Ketepatan Waktu** | **4** | Dikerjakan mandiri secara menyeluruh untuk seluruh 12 langkah praktikum dan diselesaikan sebelum tenggat waktu. |
| | **TOTAL SKOR** | **24 / 24** | **Konversi: `24/24 × 100 = 100` (Nilai A — Sangat Baik)** |
