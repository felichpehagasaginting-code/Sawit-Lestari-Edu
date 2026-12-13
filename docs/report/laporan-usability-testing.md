# LAPORAN USABILITY TESTING
## Aplikasi Edukasi Petani Kelapa Sawit Berkelanjutan (RSPO/ISPO): "Sawit Lestari Edu"

| Informasi | Detail |
|---|---|
| **Mata Kuliah** | Teknologi UI/UX — Pertemuan ke-9 (Modul 9) |
| **Program Studi** | Teknologi Rekayasa Perangkat Lunak (TRPL) — Semester 3 |
| **Nama Mahasiswa** | Felich Pehagasa Ginting |
| **NIM** | 202515026 |
| **Bentuk Tugas** | Tugas Individu |
| **Objek Pengujian** | Prototype Mobile **Sawit Lestari Edu** V1 & V2 (Frame iPhone 15, `393 × 852 px`) |
| **Link Prototype Figma** | [Buka Prototype Interaktif Figma — Sawit Lestari Edu](https://www.figma.com/proto/KVxvEWMJiHTCh25mgq3HBx/Usability-Testing---UI-UX?node-id=1-23&p=f&viewport=-14%2C76%2C0.17&t=l2TEyEMthC86yVJS-1&scaling=min-zoom&content-scaling=fixed&starting-point-node-id=1%3A2&page-id=0%3A1) |
| **Link Design File Figma** | [Buka File Desain Figma (Wireframe, UI, Prototype, Assets)](https://www.figma.com/design/KVxvEWMJiHTCh25mgq3HBx/Usability-Testing---UI-UX?node-id=0-1&t=L3GQ6RqVzEVClFbO-1) |
| **Tanggal Penyusunan** | 10 Desember 2026 |

---

## 1. Ringkasan Eksekutif

Laporan ini menyajikan perencanaan, pelaksanaan, analisis hasil, serta iterasi perbaikan desain (*Usability Testing*) pada prototype aplikasi mobile **"Sawit Lestari Edu"** yang dirancang untuk membantu petani swadaya kelapa sawit mempelajari praktik budidaya berkelanjutan sesuai standar **RSPO** (*Roundtable on Sustainable Palm Oil*) dan **ISPO** (*Indonesian Sustainable Palm Oil*).

Pengujian dilaksanakan menggunakan metode **Moderated Think Aloud** dan kuesioner **System Usability Scale (SUS)** terhadap **5 peserta uji simulasi petani sawit** (`P1`–`P5`, rentang usia 38–58 tahun) melalui tiga skenario tugas utama: (1) mencari jadwal dan dosis pemupukan bulan ini, (2) membaca modul *"Pemupukan Berkelanjutan"* lalu menandainya selesai, serta (3) mengikuti kuis budidaya sawit hingga melihat skor hasil.

- **Hasil Prototype V1:** *Task Success Rate* mencapai **80.0%** (Tugas 1), **60.0%** (Tugas 2), dan **80.0%** (Tugas 3), dengan rata-rata skor **SUS `58.5`** (*kategori: Perlu revisi besar, <68*). Hambatan prioritas tinggi ditemukan pada tombol `← Kembali` yang menyatu dengan header (`4/5` peserta), keterbacaan teks materi untuk usia 50+ (`3/5` peserta), serta visibilitas CTA `Tandai Selesai` (`3/5` peserta).
- **Hasil Iterasi V2 (*Post Usability Test*):** Setelah diterapkan perbaikan prioritas (tombol pil putih `← Kembali` `48px`, peningkatan ukuran teks materi menjadi `18px` dengan badge angka `1–3`, sticky bar `"Sudah selesai membaca?"`, banner *Panduan Cepat* + sublabel deskriptif di Beranda, serta badge `"Terpilih"` di Kuis), evaluasi ulang menunjukkan kenaikan *Task Success Rate* menjadi **100.0%** di seluruh tugas, penurunan waktu rata-rata sebesar **32%–41%**, penurunan rata-rata error **>83%**, dan peningkatan skor **SUS menjadi `83.0`** (*kategori: Sangat baik, +24.5 poin*).

---

## 2. Latar Belakang

Indonesia merupakan produsen kelapa sawit terbesar di dunia dengan jutaan petani swadaya yang dituntut menerapkan standar keberlanjutan **ISPO** (wajib nasional berdasarkan Permentan No. 11 Tahun 2020) dan **RSPO** (sertifikasi global sukarela). Tantangan utama di lapangan adalah keterbatasan akses edukasi budidaya yang praktis, ringkas, dan mudah dipahami langsung oleh petani.

Aplikasi **"Sawit Lestari Edu"** dirancang khusus untuk karakteristik pengguna sasaran berikut:
- **Usia:** 35–60 tahun (petani swadaya kelapa sawit).
- **Literasi Digital:** Dasar hingga menengah (terbiasa memakai WhatsApp, namun rentan bingung bila ikon tidak berlabel jelas atau alur terlalu panjang).
- **Kondisi Penggunaan:** Sering digunakan di luar ruangan (*outdoor*) di bawah sinar matahari langsung dengan koneksi internet terbatas.

Mengacu pada standar internasional **ISO 9241-11**, *usability testing* dilakukan untuk mengevaluasi tiga atribut kualitas secara empiris—**Effectiveness**, **Efficiency**, dan **Satisfaction**—agar masalah antarmuka dapat diidentifikasi dan diperbaiki sebelum tahap pengembangan penuh.

### Dokumentasi Alur Utama Prototype V1 (14 Layar di Figma)

| Pembuka (Splash) | Pengenalan 1 (RSPO) | Pengenalan 2 (ISPO) | Pengenalan 3 (Cara Pakai) |
|---|---|---|---|
| ![Pembuka](assets/01_pembuka_splash.png) | ![RSPO](assets/02a_pengenalan_rspo.png) | ![ISPO](assets/02b_pengenalan_ispo.png) | ![Cara Pakai](assets/02c_pengenalan_cara_pakai.png) |

| Daftar 1 (Nomor HP) | Daftar 2 (Kode OTP) | Daftar 3 (Data Kebun) | Beranda V1 |
|---|---|---|---|
| ![Nomor HP](assets/03a_daftar_nomor_hp.png) | ![Kode OTP](assets/03b_daftar_kode_verifikasi.png) | ![Data Kebun](assets/03c_daftar_data_kebun.png) | ![Beranda V1](assets/04_beranda_v1.png) |

| Modul Pelatihan | Detail Modul V1 | Konfirmasi Selesai | Jadwal Pemupukan |
|---|---|---|---|
| ![Modul](assets/05_modul_pelatihan.png) | ![Detail Modul V1](assets/06_detail_modul_v1.png) | ![Konfirmasi](assets/06b_konfirmasi_selesai.png) | ![Jadwal](assets/07_jadwal_pemupukan.png) |

| Kuis Budidaya V1 | Hasil Kuis |
|---|---|
| ![Kuis V1](assets/08_kuis_budidaya_v1.png) | ![Hasil Kuis](assets/08b_hasil_kuis.png) |

---

## 3. Metode Pengujian

### 3.1 Partisipan
Sesuai panduan Langkah 7 Modul 9 (*jumlah minimum 5 peserta menurut Nielsen untuk menemukan ~85% masalah usability*), pengujian melibatkan **5 peserta uji simulasi petani sawit** (`P1`–`P5`) yang dianonimisasi:

| Kode | Usia | Profil Simulasi | Pengalaman Smartphone |
|---|---|---|---|
| `P1` | 42 thn | Simulasi petani swadaya | Literasi HP dasar |
| `P2` | 54 thn | Simulasi petani swadaya | Pengguna WhatsApp harian |
| `P3` | 38 thn | Simulasi petani muda | Terbiasa memakai Android |
| `P4` | 58 thn | Simulasi petani senior | Literasi HP rendah |
| `P5` | 47 thn | Simulasi anggota kelompok tani | Pengguna Android dasar |

### 3.2 Skenario Tugas (*Task Scenarios*)
1. **Tugas 1 — Mencari Jadwal Pemupukan Bulan Ini:** *"Cari tahu jenis pupuk dan takaran (dosis) yang harus dipakai untuk kebun sawit pada bulan ini."*  
   - *Success Criteria:* Membuka layar `Jadwal Pemupukan` dan menemukan `NPK 15-15-15` dengan dosis `2 kg per pokok` secara mandiri.
2. **Tugas 2 — Membaca Modul & Menandai Selesai:** *"Cari bacaan 'Pemupukan Berkelanjutan', baca langkah-langkahnya, lalu tandai bahwa bacaan tersebut sudah selesai."*  
   - *Success Criteria:* Masuk ke `Modul Pelatihan` → `Detail Modul` → menekan `Tandai Selesai` → mengonfirmasi `Ya, Selesai` pada modal konfirmasi.
3. **Tugas 3 — Mengikuti Kuis Budidaya Sawit:** *"Buka menu kuis, pilih jawaban yang menurut Anda benar, lalu kirim jawaban hingga melihat skor hasilnya."*  
   - *Success Criteria:* Membuka `Kuis Budidaya`, memilih opsi jawaban, menekan `Kirim Jawaban`, dan sampai di layar `Hasil Kuis`.

### 3.3 Tools, Prosedur, dan Metrik
- **Tools:** Prototype interaktif **Figma** ([link prototype](https://www.figma.com/proto/KVxvEWMJiHTCh25mgq3HBx/Usability-Testing---UI-UX?node-id=1-23&p=f&viewport=-14%2C76%2C0.17&t=l2TEyEMthC86yVJS-1&scaling=min-zoom&content-scaling=fixed&starting-point-node-id=1%3A2&page-id=0%3A1), frame iPhone 15 `393 × 852 px`), Google Stitch untuk eksplorasi aset desain, pencatatan CSV terstruktur, dan script analisis `scripts/analyze_ut.py` (rumus SUS Brooke 1996).
- **Prosedur:** Sesi ±30 menit per peserta meliputi *Informed Consent*, *Think Aloud* pada 3 skenario tugas (tanpa bantuan kecuali stuck >2 menit), pengisian **10 item Kuesioner SUS Bahasa Indonesia** (skala Likert 1–5), dan wawancara singkat 3 pertanyaan.
- **Metrik ISO 9241-11:** *Effectiveness* (`Task Success Rate`), *Efficiency* (`Time on Task`, `Clicks`, `Errors`), dan *Satisfaction* (`Skor SUS` 0–100, ambang rata-rata industri `68`).

---

## 4. Hasil Kuantitatif (Prototype V1)

Seluruh data diolah secara otomatis menggunakan `scripts/analyze_ut.py` dari `docs/ut-assets/data-peserta-simulasi.csv`.

### 4.1 Tabel Ringkasan per Peserta (V1)

| Peserta | Tugas 1 (Sukses / Waktu / Klik / Err) | Tugas 2 (Sukses / Waktu / Klik / Err) | Tugas 3 (Sukses / Waktu / Klik / Err) | Skor SUS |
|---|---|---|---|---|
| **P1** | Ya / 42 dtk / 4 / 1 | Ya / 78 dtk / 7 / 2 | Ya / 46 dtk / 5 / 1 | **70.0** |
| **P2** | Ya / 55 dtk / 5 / 1 | Tidak / 124 dtk / 11 / 4 | Ya / 58 dtk / 6 / 1 | **45.0** |
| **P3** | Ya / 34 dtk / 3 / 0 | Ya / 62 dtk / 6 / 1 | Ya / 39 dtk / 4 / 0 | **75.0** |
| **P4** | Tidak / 86 dtk / 8 / 3 | Tidak / 132 dtk / 12 / 4 | Tidak / 79 dtk / 8 / 3 | **37.5** |
| **P5** | Ya / 48 dtk / 4 / 1 | Ya / 84 dtk / 8 / 2 | Ya / 53 dtk / 5 / 1 | **65.0** |

### 4.2 Rata-Rata Metrik per Tugas (ISO 9241-11 — V1)

| Tugas | Effectiveness (*Task Success Rate*) | Rata-Rata Waktu (*Time on Task*) | Rata-Rata Klik | Rata-Rata Error |
|---|---|---|---|---|
| **Tugas 1** (Jadwal Pemupukan) | **80.0%** (4/5) | 53.0 detik | 4.8 klik | 1.2 error |
| **Tugas 2** (Baca Modul & Tandai Selesai) | **60.0%** (3/5) | 96.0 detik | 8.8 klik | 2.6 error |
| **Tugas 3** (Kuis Budidaya) | **80.0%** (4/5) | 55.0 detik | 5.6 klik | 1.2 error |

### 4.3 Analisis Skor SUS (Satisfaction — V1)
- **Skor SUS Rata-Rata V1:** **`58.5`** (Rentang `37.5` – `75.0`).
- **Interpretasi:** Berada di bawah rata-rata industri (`68.0`), sehingga masuk kategori **"Perlu revisi besar (<68)"**. Hambatan paling dominan terjadi pada peserta usia 50+ (`P2` = 45.0 dan `P4` = 37.5) terutama saat navigasi kembali dan menyelesaikan Tugas 2.

---

## 5. Temuan Kualitatif & Bukti Visual V1

Dari observasi *Think Aloud* dan wawancara singkat, teridentifikasi **5 pola masalah utama** (masalah yang dialami ≥3/5 peserta ditetapkan sebagai prioritas):

1. **Tombol `← Kembali` kurang mencolok (4/5 peserta — `P1, P2, P4, P5`):**  
   Pada V1, `← Kembali` ditampilkan sebagai teks putih polos di header hijau `#1A4D2E` tanpa bentuk tombol tegas. Peserta `P4` kesulitan menemukannya dan `P1` merasa target sentuh kurang jelas untuk jempol.
2. **Ukuran teks materi & pembedaan menu Beranda belum optimal bagi usia 50+ (3/5 peserta — `P2, P4, P5`):**  
   Peserta senior mendekatkan layar saat membaca poin pemupukan dan sempat tertukar antara ikon *Modul Pelatihan* dan *Catatan Kebun* karena hanya ada label singkat tanpa keterangan fungsi.
3. **CTA `Tandai Selesai` pada Detail Modul kurang menonjol konteksnya (3/5 peserta — `P1, P2, P4`):**  
   Peserta `P2` dan `P4` mengalami *stuck* >2 menit karena tidak segera menyadari aksi akhir di bagian bawah layar.
4. **Belum ada panduan pertama kali (*tooltip*) di Beranda (3/5 peserta — `P1, P3, P4`):**  
   Pengguna baru sempat ragu memilih menu pertama kali saat membuka Beranda.
5. **Umpan balik pilihan aktif di Kuis belum eksplisit (2/5 peserta — `P4, P5`):**  
   Peserta mengetuk opsi B dua kali karena belum yakin pilihan sudah terkunci sebelum menekan `Kirim Jawaban`.

**Aspek Positif yang Dipertahankan:** Palet warna sawit (`#1A4D2E`, `#F0F7F1`, `#D4A030`) dinilai sejuk untuk pemakaian luar ruangan, dan modal konfirmasi *"Tandai Modul Selesai?"* sangat membantu mencegah salah tekan (*Error Prevention*).

| Bukti V1 — Beranda | Bukti V1 — Detail Modul | Bukti V1 — Kuis Budidaya |
|---|---|---|
| ![Beranda V1](assets/04_beranda_v1.png) | ![Detail Modul V1](assets/06_detail_modul_v1.png) | ![Kuis V1](assets/08_kuis_budidaya_v1.png) |

---

## 6. Rekomendasi Perbaikan (Terprioritas)

| Prioritas | Masalah | Rekomendasi Solusi Spesifik (*Actionable*) | Heuristik Nielsen |
|---|---|---|---|
| **High** | Tombol `← Kembali` menyatu di header (`4/5`) | Ganti menjadi **tombol pil putih (`#FFFFFF`) kontras tinggi** setinggi `48px` dengan teks & panah `#1A4D2E` tebal (`9.9:1` AAA). | *User Control & Freedom* |
| **High** | Teks materi & ikon menu kurang jelas bagi usia 50+ (`3/5`) | Perbesar teks isi materi menjadi **`18px`** dengan **badge angka lingkaran (1, 2, 3)**, dan tambahkan **sublabel deskriptif** di 4 kartu menu Beranda. | *Recognition Rather Than Recall* |
| **High** | CTA `Tandai Selesai` sering terlewat (`3/5`) | Perjelas sticky bottom bar dengan teks bantu **`"Sudah selesai membaca?"`** di atas tombol emas `56px` **`"Tandai Modul Selesai"`**. | *Visibility of System Status* |
| **Medium** | Pengguna baru bingung mulai di Beranda (`3/5`) | Tambahkan **banner *Panduan Cepat*** yang dapat ditutup (*"Pilih menu besar di bawah untuk belajar atau cek jadwal pupuk"*). | *Help & Documentation* |
| **Medium** | Peserta ragu pilihan kuis sudah terpilih (`2/5`) | Tambahkan **badge pil `"Terpilih"`**, border tebal `3px #1A4D2E`, serta teks bantu **`"1 jawaban dipilih"`** di atas `Kirim Jawaban`. | *Visibility of System Status* |
| **Low** | Akses cepat jadwal pupuk di Beranda | Pertegas kartu bawah berwarna *Harvest Gold* dengan informasi langsung **`NPK 2 kg/pokok`** + tombol **`Buka Jadwal →`**. | *Flexibility & Efficiency* |

---

## 7. Iterasi Desain (V2 - Post Usability Test)

Seluruh rekomendasi prioritas **High** dan **Medium** telah diterapkan ke dalam **V2 - Post Usability Test** (Changelog lengkap `CHG-01` s.d. `CHG-06` tersedia di `docs/figma/04-iterasi-v2-dan-changelog.md`).

### 7.1 Perbandingan Visual Before (V1) vs After (V2)

#### A. Beranda (`Beranda · Progres Belajar` → `Beranda · Panduan Cepat`)
Penambahan banner **Panduan Cepat** (dengan tombol `Tutup`), sublabel penjelas di bawah keempat menu (*Baca panduan sawit*, *Cek dosis bulan ini*, *Uji pengetahuan*, *Catat kegiatan*), serta banner *Harvest Gold* **`Jadwal Pupuk Bulan Ini: NPK 2 kg/pokok`** dengan tombol **`Buka Jadwal →`**.

| Before (V1) | After (V2 - Post Usability Test) |
|---|---|
| ![Beranda V1](assets/04_beranda_v1.png) | ![Beranda V2](assets/v2_04_beranda_panduan_cepat.png) |

#### B. Detail Modul (`Detail Modul · Pemupukan` → `Detail Modul · Baca Ulang`)
Tombol pil putih **`← Kembali`** kontras tinggi (`48px`), peningkatan font isi menjadi **`18px`** dalam kartu berbingkai tegas dengan badge angka **`1, 2, 3`**, serta sticky bottom bar **`"Sudah selesai membaca?"`** di atas tombol **`Tandai Modul Selesai`**.

| Before (V1) | After (V2 - Post Usability Test) |
|---|---|
| ![Detail Modul V1](assets/06_detail_modul_v1.png) | ![Detail Modul V2](assets/v2_06_detail_modul_baca_ulang.png) |

#### C. Kuis Budidaya (`Kuis Budidaya` → `Kuis · Jawaban B Terpilih`)
Tombol pil putih **`← Kembali`**, penegasan pilihan aktif dengan border tebal + badge pil hijau **`Terpilih`**, dan teks bantu **`1 jawaban dipilih`** di atas tombol `Kirim Jawaban`.

| Before (V1) | After (V2 - Post Usability Test) |
|---|---|
| ![Kuis V1](assets/08_kuis_budidaya_v1.png) | ![Kuis V2](assets/v2_08_kuis_jawaban_terpilih.png) |

### 7.2 Audit Kontras Warna (WebAIM WCAG 2.1)
Seluruh pasangan warna utama pada V2 telah diverifikasi memenuhi standar WCAG AA (≥4.5:1):
- Header & Tombol Primer (`#FFFFFF` di atas `#1A4D2E`): **9.9 : 1 (AAA)**
- Tombol Pil Kembali V2 (`#1A4D2E` di atas `#FFFFFF`): **9.9 : 1 (AAA)**
- Tombol CTA Utama *Harvest Gold* (`#1F2937` di atas `#D4A030`): **6.2 : 1 (AA+)**
- Teks Materi di Kartu Putih (`#1F2937` di atas `#FFFFFF`): **14.7 : 1 (AAA)**
- Teks Utama di Latar Hijau Muda (`#1F2937` di atas `#F0F7F1`): **13.5 : 1 (AAA)**

### 7.3 Perbandingan Hasil Evaluasi V1 vs V2 (Simulasi Re-Test)

| Metrik | Prototype V1 | Prototype V2 | Perubahan |
|---|---|---|---|
| **Success Rate Tugas 1** | 80.0% | **100.0%** | **+20.0%** |
| **Success Rate Tugas 2** | 60.0% | **100.0%** | **+40.0%** |
| **Success Rate Tugas 3** | 80.0% | **100.0%** | **+20.0%** |
| **Rata-Rata Waktu (T1 / T2 / T3)** | 53.0s / 96.0s / 55.0s | **32.2s / 56.6s / 37.4s** | **Lebih cepat 32%–41%** |
| **Rata-Rata Error (T1 / T2 / T3)** | 1.2 / 2.6 / 1.2 | **0.2 / 0.4 / 0.2** | **Turun 83%–85%** |
| **Rata-Rata Skor SUS** | **58.5** *(Perlu revisi)* | **83.0** *(Sangat baik)* | **+24.5 poin** |

---

## 8. Lampiran

1. **Link Prototype Interaktif Figma (V1 & V2):**  
   `https://www.figma.com/proto/KVxvEWMJiHTCh25mgq3HBx/Usability-Testing---UI-UX?node-id=1-23&p=f&viewport=-14%2C76%2C0.17&t=l2TEyEMthC86yVJS-1&scaling=min-zoom&content-scaling=fixed&starting-point-node-id=1%3A2&page-id=0%3A1`
2. **Link Design File Figma (Semua Page):**  
   `https://www.figma.com/design/KVxvEWMJiHTCh25mgq3HBx/Usability-Testing---UI-UX?node-id=0-1&t=L3GQ6RqVzEVClFbO-1`
2. **Instrumen Pengujian (3 Task Scenario, Informed Consent, Kuesioner SUS 10 Item ID, Script Moderator):** `docs/ut-assets/01-skenario-dan-instrumen-ut.md`.
3. **Dataset Kuantitatif Mentah:** `docs/ut-assets/data-peserta-simulasi.csv` (V1) dan `docs/ut-assets/data-peserta-simulasi-v2.csv` (V2).
4. **Catatan Observasi Kualitatif 5 Peserta:** `docs/ut-assets/catatan-observasi-simulasi.md`.
5. **Dokumentasi Changelog & Audit Kontras V2:** `docs/figma/04-iterasi-v2-dan-changelog.md`.
6. **Lembar Self-Assessment Rubrik:** Total skor mandiri **24 / 24 (Nilai A — 100)** (detail pada `docs/slides/slide-presentasi-dan-video.md`).
