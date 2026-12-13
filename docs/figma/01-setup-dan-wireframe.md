# Panduan Figma — Langkah 1 & 2: Setup Project & Wireframe (iPhone 15)

**Identitas Praktikum**
- **Nama:** Felich Pehagasa Ginting
- **NIM:** 202515026
- **Program Studi:** Teknologi Rekayasa Perangkat Lunak
- **Studi Kasus:** Aplikasi Edukasi Petani Kelapa Sawit Berkelanjutan (RSPO/ISPO) — **Sawit Lestari Edu**

---

## Langkah 1 — Persiapan Project Figma (±10 menit)

1. Buka [figma.com](https://www.figma.com) dan login dengan akun **Figma Education**.
2. Klik **New Design File**, ubah judul file menjadi:
   `Sawit Lestari Edu - Usability Testing`
3. Buat **4 Page** di panel kiri (*Pages*) dengan nama persis seperti modul:
   1. `Wireframe`
   2. `UI Design`
   3. `Prototype`
   4. `Usability Test Assets`
4. Di setiap page desain (`Wireframe`, `UI Design`, `Prototype`), gunakan preset frame:
   - **Device:** `iPhone 15` (`393 × 852 px`)
   - **Layout Grid (opsional tapi sangat membantu kerapian):**
     - Columns: `4`, Margin: `20 px`, Gutter: `16 px`
   - **Safe Area iPhone 15:**
     - Atas (Status Bar + Dynamic Island): sisakan ruang minimal `59 px` dari tepi atas sebelum header.
     - Bawah (Home Indicator): sisakan ruang minimal `34 px` dari tepi bawah sebelum tombol utama/navigasi bawah.

---

## Langkah 2 — Membuat Wireframe Low-Fidelity (±30 menit)

Pindah ke page **`Wireframe`**. Gunakan **hanya skala abu-abu** (jangan pakai warna hijau/emas dulu):
- Background frame: `#FFFFFF`
- Placeholder gambar/kotak/tombol: `#9CA3AF`
- Kartu / surface sekunder: `#E5E7EB` atau `#F3F4F6`
- Teks wireframe: `#374151` dan `#6B7280`
- Font: `Inter` (Regular & SemiBold)

### Daftar Frame yang Dibuat di Page `Wireframe`
Buat **6 screen utama** sesuai Langkah 2 modul, ditambah **2 screen pendukung** agar 3 skenario tugas di Langkah 5 nanti punya alur lengkap tanpa *dead-end*. Susun sejajar dari kiri ke kanan dengan jarak `80 px` antar frame.

---

### Screen 1: `01_Splash` (393 × 852)
- **Tengah layar:** Kotak lingkaran/persegi tumpul `120 × 120 px` (`#9CA3AF`) berlabel `[Logo Sawit]`.
- **Di bawah logo (jarak 16px):** Teks judul `Sawit Lestari Edu` (24pt Bold).
- **Di bawah judul (jarak 8px):** Subjudul 1 baris `Panduan Praktis Petani Sawit Berkelanjutan` (16pt).
- **Bagian bawah (jarak 48px dari bawah):** Teks kecil `Standar RSPO & ISPO` + indikator loading sederhana (3 titik / bar abu-abu).

---

### Screen 2: `02_Onboarding` (393 × 852)
Buat 3 variasi frame berjejer (`02a_Onboarding_RSPO`, `02b_Onboarding_ISPO`, `02c_Onboarding_CaraPakai`):
- **Pojok kanan atas (di bawah safe area 59px):** Teks tombol `Lewati` (tinggi area sentuh minimal `48 px`).
- **Area ilustrasi (tengah atas):** Kotak placeholder `313 × 240 px` (`#9CA3AF`, radius `16 px`) dengan label `[Ilustrasi Slide 1/2/3]`.
- **Judul & Deskripsi (tengah bawah):**
  - Slide 1: `Kenali Standar RSPO` + 2 baris teks penjelasan singkat.
  - Slide 2: `Pahami Sertifikasi ISPO` + 2 baris teks penjelasan singkat.
  - Slide 3: `Belajar Mudah di Kebun` + 2 baris teks cara pakai aplikasi.
- **Indikator halaman:** 3 titik (1 titik aktif lebih panjang/gelap, 2 titik abu-abu).
- **Bawah (jarak 40px dari tepi bawah):** Tombol penuh lebar `353 × 52 px` (`#9CA3AF`):
  - Slide 1 & 2: `Lanjut`
  - Slide 3: `Mulai Sekarang`

---

### Screen 3: `03_Login_Daftar` (393 × 852)
Modul mensyaratkan **3 langkah singkat** (Nomor HP → OTP → Data Kebun). Buat 3 frame sederhana (`03a_Daftar_HP`, `03b_Daftar_OTP`, `03c_Daftar_Kebun`):
- **Header:** Tombol `← Kembali` (`48 × 48 px` area sentuh) + indikator langkah `Langkah 1 dari 3` (dan bar progres 3 ruas).
- **Konten per langkah:**
  - `03a_Daftar_HP`: Judul `Masuk / Daftar`, label `Nomor HP (WhatsApp)`, 1 kotak input tinggi `52 px`, tombol `Kirim Kode SMS` (`353 × 52 px`).
  - `03b_Daftar_OTP`: Judul `Masukkan Kode 4 Angka`, 4 kotak angka (`64 × 64 px`), teks `Kirim ulang kode`, tombol `Verifikasi`.
  - `03c_Daftar_Kebun`: Judul `Data Kebun Anda`, 2 input saja agar ringkas (`Nama Lengkap` dan `Luas Kebun (Hektar)`), tombol `Selesai & Masuk`.

---

### Screen 4: `04_Home_Dashboard` (393 × 852)
- **Header atas:** Sapaan `Halo, Pak/Bu Petani` + teks tanggal/bulan berjalan.
- **Kartu Ringkasan Cepat (opsional 1 kartu):** `Progres Belajar Anda: 1 dari 4 Modul` + bar progres abu-abu.
- **Grid 4 Menu Utama (2 kolom × 2 baris, gap `16 px`, tiap kartu minimal `168 × 140 px`):**
  1. Kotak ikon `48 × 48 px` (`#9CA3AF`) + label **`Modul Pelatihan`**
  2. Kotak ikon `48 × 48 px` (`#9CA3AF`) + label **`Jadwal Pemupukan`**
  3. Kotak ikon `48 × 48 px` (`#9CA3AF`) + label **`Kuis Budidaya`**
  4. Kotak ikon `48 × 48 px` (`#9CA3AF`) + label **`Catatan Kebun`**
- **Banner Info Bawah:** 1 kartu pengingat singkat `Jadwal Pupuk Bulan Ini: NPK 15-15-15` dengan tombol kecil `Lihat Jadwal`.

---

### Screen 5: `05_List_Modul` (393 × 852)
- **Header:** Tombol `← Kembali` + judul `Modul Pelatihan`.
- **Filter kategori sederhana (opsional):** Pil `Semua` | `Pemupukan` | `Hama` | `Panen` (tinggi minimal `44 px`).
- **Daftar 3 Kartu Modul (stack vertikal, gap `16 px`):**
  1. **Pemupukan Berkelanjutan** — durasi `5 menit baca` — badge `Belum Selesai` — tombol/panah `Buka`.
  2. **Pengendalian Hama Terpadu** — durasi `6 menit baca` — badge `Belum Selesai` — tombol/panah `Buka`.
  3. **Teknik Panen Tepat Matang** — durasi `5 menit baca` — badge `Selesai` — tombol/panah `Buka`.

---

### Screen 6: `06_Detail_Modul` (393 × 852)
- **Header:** Tombol `← Kembali` + judul ringkas `Detail Modul`.
- **Gambar Ilustrasi Modul:** Kotak `353 × 180 px` (`#9CA3AF`, radius `12 px`).
- **Judul Modul:** `Pemupukan Berkelanjutan (RSPO/ISPO)` (20pt Bold).
- **Badge info:** `5 menit baca` · `Standar RSPO/ISPO`.
- **Isi Materi (ringkas, bullet poin besar):** 3 blok teks placeholder (16pt) tentang dosis, waktu, dan cara tabur pupuk di piringan.
- **Sticky Bottom Action:** Tombol lebar penuh `353 × 52 px` (`#9CA3AF`) berlabel **`Tandai Selesai`**.
- **Frame Overlay Tambahan (`06b_Popup_Konfirmasi` — ukuran `333 × 220 px`):**
  - Judul: `Tandai Modul Selesai?`
  - Teks: `Apakah Anda yakin sudah selesai membaca modul ini?`
  - 2 tombol sejajar (tinggi `48 px`): `Batal` (outline) dan `Ya, Selesai` (solid).

---

### Screen Pendukung Tugas UT (Agar Tugas 1 & 3 Tidak Dead-End)
Buat 2 frame wireframe ringkas di sebelah kanan Screen 6:
- **Screen 7: `07_Jadwal_Pemupukan` (untuk Tugas 1):**
  - Header `← Kembali` + judul `Jadwal Pemupukan`.
  - Kartu sorotan **`Bulan Ini`** (misal: Jenis Pupuk, Dosis per Pokok, Waktu Terbaik, Status).
  - Daftar 2 bulan berikutnya (ringkas).
- **Screen 8: `08_Kuis_Budidaya` (untuk Tugas 3):**
  - Header `← Kembali` + judul `Kuis Budidaya (1/3)`.
  - 1 kotak pertanyaan singkat + 3 tombol pilihan jawaban (tinggi masing-masing `52 px`) + tombol bawah `Lanjut / Lihat Hasil`.
  - Frame hasil mini (`08b_Hasil_Kuis`): Skor `100/100` + tombol `Kembali ke Beranda`.

---

## Checklist Verifikasi Langkah 1 & 2
- [ ] Nama file Figma: `Sawit Lestari Edu - Usability Testing`.
- [ ] 4 Page sudah dibuat: `Wireframe`, `UI Design`, `Prototype`, `Usability Test Assets`.
- [ ] Semua frame memakai ukuran **iPhone 15 (`393 × 852`)**.
- [ ] Semua 6 screen utama + 2 screen pendukung + 1 overlay konfirmasi sudah ada di page `Wireframe`.
- [ ] Warna di page `Wireframe` murni skala abu-abu (`#9CA3AF` untuk placeholder, tanpa warna merek dulu).
