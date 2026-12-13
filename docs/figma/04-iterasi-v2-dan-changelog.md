# Dokumentasi Iterasi V2 - Post Usability Test & Changelog (Langkah 10)

**Pelaksana:** Felich Pehagasa Ginting (`202515026` — Teknologi Rekayasa Perangkat Lunak)  
**Stitch Project:** `Sawit Lestari Edu - Usability Testing` (`projects/9667490556103501037`)  
**Versi:** `V2 - Post Usability Test`

---

## 1. Ringkasan Alasan Iterasi (Dari Temuan UT V1)
Pengujian simulasi terhadap 5 peserta (`P1`–`P5`) pada Prototype V1 menghasilkan skor SUS rata-rata **`58.5`** (*Perlu revisi besar, <68*) dan *Task Success Rate* terendah **`60.0%`** pada Tugas 2 (*Baca Modul & Tandai Selesai*). Seluruh 5 masalah utama yang muncul diuji kembali dan diterjemahkan menjadi revisi prioritas di **V2 - Post Usability Test**.

---

## 2. Tabel Changelog (V1 → V2)

| ID | Perubahan di V2 | Masalah V1 yang Diatasi | Frekuensi V1 | Prioritas | Screen V2 (Stitch ID & PNG) |
|---|---|---|---|---|---|
| `CHG-01` | Mengubah tombol `← Kembali` dari teks polos di header hijau menjadi **tombol pil putih (`#FFFFFF`) kontras tinggi** setinggi `48px` dengan teks & panah hijau tebal (`#1A4D2E`). | Tombol kembali menyatu dengan header dan sulit disentuh jempol petani usia 50+. | 4 / 5 peserta (`P1, P2, P4, P5`) | **High** | `Detail Modul V2` (`3b3ad2a595fd4c15a24a7d3f1c12acc5`), `Kuis Budidaya V2` (`18760270f143491498f16edf610b779b`) |
| `CHG-02` | Meningkatkan ukuran teks isi materi Detail Modul dari `16px` menjadi **`18px`** (`line-height 1.5`) + menambahkan **badge angka lingkaran hijau (1, 2, 3)** di setiap langkah. | Peserta usia 50+ mengernyit saat membaca materi dan butuh jarak baca lebih nyaman di outdoor. | 3 / 5 peserta (`P2, P4, P5`) | **High** | `Detail Modul V2` (`v2_06_detail_modul.png`) |
| `CHG-03` | Memperjelas sticky bottom bar Detail Modul dengan teks bantu **`"Sudah selesai membaca?"`** di atas tombol emas **`56px`** bertuliskan **`"Tandai Modul Selesai"`**. | Peserta `P2` dan `P4` stuck >2 menit karena tidak langsung sadar aksi akhir di bawah layar. | 3 / 5 peserta (`P1, P2, P4`) | **High** | `Detail Modul V2` (`v2_06_detail_modul.png`) |
| `CHG-04` | Menambahkan **banner tooltip panduan pertama kali** (*"Panduan Cepat: Pilih menu besar di bawah..."*, bisa ditutup) + menambahkan **sublabel deskriptif** di bawah setiap label ikon 4 menu Beranda (*"Baca panduan sawit"*, *"Cek dosis bulan ini"*, dst.). | Peserta baru ragu memulai dari mana dan sempat tertukar antara ikon *Modul* vs *Catatan*. | 3 / 5 peserta (`P1, P3, P4`) | **Medium** | `Beranda V2` (`754077f555134dd58db176aa10d62dbb`, `v2_04_home_beranda.png`) |
| `CHG-05` | Menambahkan **badge hijau `"Terpilih"`** + border tebal `3px #1A4D2E` pada opsi kuis yang aktif + teks bantu **`"1 jawaban dipilih"`** di atas tombol `Kirim Jawaban` (`56px`). | Peserta mengetuk opsi kuis dua kali karena belum yakin pilihan sudah terekam. | 2 / 5 peserta (`P4, P5`) | **Medium** | `Kuis Budidaya V2` (`v2_08_kuis_budidaya.png`) |
| `CHG-06` | Audit & verifikasi kontras warna WCAG AA/AAA (WebAIM Contrast Checker) pada seluruh tombol dan kartu V2. | Memastikan keterbacaan di bawah terik matahari lapangan. | Preventif (standar modul) | **High** | Seluruh screen V2 |

---

## 3. Perbandingan Visual Before (V1) vs After (V2)

| Layar | Before (V1) | After (V2 - Post Usability Test) | Dampak Utama |
|---|---|---|---|
| **Beranda / Home** | `docs/figma/exports/png/04_home_beranda.png` | `docs/figma/exports/v2/v2_04_home_beranda.png` | Tooltip panduan pertama kali + sublabel penjelas di 4 kartu menu mempercepat Tugas 1 dari `53.0 dtk` → `32.2 dtk`. |
| **Detail Modul** | `docs/figma/exports/png/06_detail_modul.png` | `docs/figma/exports/v2/v2_06_detail_modul.png` | Tombol `← Kembali` pil putih + font `18px` + sticky bar `"Sudah selesai membaca?"` menaikkan Tugas 2 dari `60%` → `100%`. |
| **Kuis Budidaya** | `docs/figma/exports/png/08_kuis_budidaya.png` | `docs/figma/exports/v2/v2_08_kuis_budidaya.png` | Badge `"Terpilih"` + `"1 jawaban dipilih"` menurunkan error Tugas 3 dari `1.2` → `0.2`. |

---

## 4. Verifikasi Kontras Warna (Standar WebAIM WCAG 2.1)

| Kombinasi Elemen | Foreground | Background | Rasio Kontras | Status WCAG AA (≥4.5:1) |
|---|---|---|---|---|
| Header & Tombol Primer | `#FFFFFF` | `#1A4D2E` | **9.9 : 1** | **LOLOS (AAA)** |
| Tombol Kembali V2 (Pil Putih) | `#1A4D2E` | `#FFFFFF` | **9.9 : 1** | **LOLOS (AAA)** |
| Tombol CTA Utama (Harvest Gold) | `#1F2937` | `#D4A030` | **6.2 : 1** | **LOLOS (AA+)** |
| Teks Materi di Kartu Putih | `#1F2937` | `#FFFFFF` | **14.7 : 1** | **LOLOS (AAA)** |
| Teks Utama di Latar Hijau Muda | `#1F2937` | `#F0F7F1` | **13.5 : 1** | **LOLOS (AAA)** |
| Badge Status Selesai / Terpilih | `#166534` | `#DCFCE7` | **6.8 : 1** | **LOLOS (AA+)** |
| Badge Status Belum Selesai | `#92400E` | `#FEF3C7` | **7.1 : 1** | **LOLOS (AAA)** |

---

## 5. Ringkasan Dampak Iterasi V2 (Re-Test Simulasi)
- **Task Success Rate:** Tugas 1 (`80% → 100%`), Tugas 2 (`60% → 100%`), Tugas 3 (`80% → 100%`).
- **Efisiensi Waktu:** Rata-rata waktu turun **32%–41%** di seluruh 3 skenario tugas.
- **Skor SUS:** Naik dari **`58.5`** *(Perlu revisi besar)* menjadi **`83.0`** *(Sangat baik, +24.5 poin)*.
