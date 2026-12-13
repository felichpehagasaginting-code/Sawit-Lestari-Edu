# Panduan Figma — Langkah 3 & 4: UI Design Hi-Fi & Prototype V1

**Identitas Praktikum**
- **Nama:** Felich Pehagasa Ginting | **NIM:** 202515026 | **Prodi:** Teknologi Rekayasa Perangkat Lunak
- **Frame:** iPhone 15 (`393 × 852 px`)

---

## Langkah 3 — Desain UI High-Fidelity dengan Palet Sawit (±60 menit)

Duplikat seluruh frame dari page **`Wireframe`** ke page **`UI Design`**, lalu terapkan token desain berikut agar seragam, mudah dibaca petani di bawah sinar matahari, dan lolos **WCAG AA (4.5:1)**.

### 1. Color Tokens (Buat sebagai Color Styles di Figma)
| Nama Style di Figma | Kode Hex | Penggunaan | Catatan Kontras |
|---|---|---|---|
| `Primary/Green` | `#1A4D2E` | Header, tombol primer, status aktif, ikon utama | Dengan teks `#FFFFFF` = **9.9:1 (AAA)** |
| `Primary/Green-Hover` | `#143B23` | Hover/Pressed state tombol hijau | Kontras lebih tinggi |
| `Accent/Gold` | `#D4A030` | Tombol CTA utama (*Mulai*, *Tandai Selesai*, *Kirim*) | **WAJIB pakai teks gelap `#1F2937`** (6.2:1, lolos AA). Jangan pakai teks putih (2.3:1, gagal) |
| `Accent/Gold-Hover` | `#B88622` | Hover/Pressed state tombol emas | Tetap pakai teks `#1F2937` |
| `Neutral/Bg` | `#F0F7F1` | Latar belakang utama semua screen | Mengurangi silau layar di outdoor |
| `Neutral/Surface` | `#FFFFFF` | Latar kartu, input field, pop-up overlay | Border `1 px solid #D1E0D5` |
| `Text/Body` | `#1F2937` | Judul, isi materi, label utama | Di atas `#F0F7F1` = **13.5:1 (AAA)** |
| `Text/Muted` | `#4B5563` | Subjudul, durasi baca, petunjuk input | Di atas `#FFFFFF` = **7.5:1 (AAA)** |
| `Status/Success-Bg` | `#DCFCE7` | Badge modul selesai (teks `#166534`) | Lolos AAA |
| `Status/Warning-Bg` | `#FEF3C7` | Badge modul belum selesai (teks `#92400E`) | Lolos AAA |

### 2. Typography Tokens (Font: `Inter` atau `Roboto`)
> **Aturan Keras Modul 9:** Ukuran font body **MINIMAL 16pt** agar nyaman dibaca petani usia 35–60 tahun di luar ruangan.

| Nama Style | Ukuran | Weight | Line Height | Penggunaan |
|---|---|---|---|---|
| `Heading/H1` | `24 pt` | Bold (700) | `32 px` | Judul Splash, Onboarding, Judul Layar Utama |
| `Heading/H2` | `20 pt` | Bold (700) | `28 px` | Judul Header, Judul Detail Modul, Judul Pop-up |
| `Heading/H3` | `18 pt` | SemiBold (600) | `24 px` | Judul Kartu Modul, Nama Menu Home |
| `Body/Regular` | `16 pt` | Regular (400) | `24 px` | Paragraf isi modul, deskripsi, instruksi form |
| `Body/Bold` | `16 pt` | SemiBold (600) | `24 px` | Label tombol utama, label input, highlight jadwal |
| `Label/Icon` | `14 pt` | Medium (500) | `20 px` | Label di bawah ikon & badge (jangan di bawah 14pt) |

### 3. Komponen Dasar (Buat di Luar Frame lalu Jadikan Component)
- **Tombol Utama (`Button/Primary` & `Button/Gold`):**
  - Ukuran: lebar `353 px`, tinggi **`52 px`** (melebihi batas minimum `48 × 48 px` modul).
  - Corner radius: `12 px`.
  - Buat **Variant `State=Default`** dan **`State=Hover`** (warna lebih gelap saat disentuh/hover — syarat rubrik Kriteria 1!).
- **Tombol Kembali (`Button/Back`):**
  - Ukuran area sentuh minimal **`48 × 48 px`** (atau pil `110 × 48 px` berisi ikon panah `←` + teks **`Kembali`**).
  - Taruh konsisten di pojok kiri atas header (di bawah safe area `59 px`).
- **Ikon + Label (Plugin `Iconify` — pilih set `Material Symbols` atau `Lucide`, stroke tebal `2px`):**
  - **WAJIB** selalu pasangkan ikon dengan label teks di bawahnya:
    - `Modul Pelatihan` → ikon buku terbuka (`book-open`)
    - `Jadwal Pemupukan` → ikon kalender + daun (`calendar` / `sprout`)
    - `Kuis Budidaya` → ikon tanda centang/daftar (`clipboard-check`)
    - `Catatan Kebun` → ikon buku catatan (`notebook-pen`)
  - Ukuran ikon `32 × 32 px` di dalam kotak lingkaran/tumpul `56 × 56 px` berlatar `#E6F2E9` dengan warna ikon `#1A4D2E`.

### 4. Copy UI Siap Pakai (Bahasa Indonesia Ramah Petani, Register "Anda")

**Screen 1 — `01_Splash`**
- Background: `#1A4D2E` (Primary Green) dengan logo daun sawit berwarna `#D4A030` (Gold).
- Judul (`#FFFFFF`): **Sawit Lestari Edu**
- Subjudul (`#E6F2E9`): *Panduan Praktis Petani Sawit Berkelanjutan*
- Footer (`#D4A030`): *Standar RSPO & ISPO*

**Screen 2 — `02_Onboarding` (3 Slide)**
- Slide 1 (`02a`): Judul **Apa Itu RSPO?** · Isi: *Standar dunia untuk berkebun sawit yang ramah lingkungan dan meningkatkan hasil panen Anda.* · Tombol: **Lanjut**
- Slide 2 (`02b`): Judul **Apa Itu ISPO?** · Isi: *Standar resmi pemerintah Indonesia agar kebun sawit legal, lestari, dan harga tandan lebih baik.* · Tombol: **Lanjut**
- Slide 3 (`02c`): Judul **Belajar Praktis di Kebun** · Isi: *Baca panduan pemupukan, cek jadwal kebun, dan ikuti kuis singkat langsung dari HP Anda.* · Tombol: **Mulai Sekarang** (Accent Gold `#D4A030`, teks `#1F2937`)

**Screen 3 — `03_Login_Daftar` (3 Langkah)**
- `03a` (Langkah 1/3): Judul **Masuk dengan Nomor HP** · Label: *Nomor HP / WhatsApp* · Placeholder: `Contoh: 0812 3456 7890` · Tombol: **Kirim Kode SMS**
- `03b` (Langkah 2/3): Judul **Masukkan Kode SMS** · Keterangan: *Kode 4 angka sudah dikirim ke nomor Anda.* · Tombol: **Verifikasi Kode**
- `03c` (Langkah 3/3): Judul **Lengkapi Data Kebun** · Input 1: *Nama Lengkap* · Input 2: *Luas Kebun (Hektar)* · Tombol: **Simpan & Masuk**

**Screen 4 — `04_Home_Dashboard`**
- Header (`#1A4D2E`, teks putih): **Halo, Bapak/Ibu Petani** · Subteks: *Bulan Ini — Musim Pemupukan*
- Kartu Progres (`#FFFFFF`): **Progres Belajar Anda** · `1 dari 3 Modul Selesai`
- Grid 2×2 Menu Utama (`#FFFFFF`, border `#D1E0D5`, radius `16 px`, tinggi `144 px`):
  1. Ikon buku + **Modul Pelatihan**
  2. Ikon kalender + **Jadwal Pemupukan**
  3. Ikon centang + **Kuis Budidaya**
  4. Ikon catatan + **Catatan Kebun**
- Kartu Pengingat Bawah (latar `#FEF3C7` tipis / border `#D4A030`): **Pengingat Bulan Ini:** *Waktunya pupuk NPK di piringan pohon.* + tombol **Lihat Jadwal**

**Screen 5 — `05_List_Modul`**
- Header (`#1A4D2E`): `← Kembali` + **Modul Pelatihan**
- 3 Kartu Modul (`#FFFFFF`, padding `16 px`, radius `12 px`):
  1. **Pemupukan Berkelanjutan** · *5 menit baca · Standar RSPO/ISPO* · Badge: `Belum Selesai`
  2. **Pengendalian Hama Terpadu** · *6 menit baca · Ramah Lingkungan* · Badge: `Belum Selesai`
  3. **Teknik Panen Tepat Matang** · *5 menit baca · Mutu TBS Tinggi* · Badge: `Selesai`

**Screen 6 — `06_Detail_Modul` + Overlay `06b_Popup_Konfirmasi`**
- Header (`#1A4D2E`): `← Kembali` + **Detail Modul**
- Judul: **Pemupukan Berkelanjutan**
- Poin Materi (16pt, mudah dibaca cepat):
  - **1. Bersihkan Piringan:** Pastikan gulma di sekitar batang sudah bersih sebelum menabur pupuk.
  - **2. Dosis Tepat:** Gunakan pupuk NPK sesuai umur tanaman (rata-rata 1,5–2 kg per pokok).
  - **3. Waktu Terbaik:** Tabur pupuk saat tanah lembap, hindari saat hujan deras agar tidak hanyut.
- Tombol Bawah (Sticky, Accent Gold `#D4A030`, teks `#1F2937`, tinggi `52 px`): **Tandai Selesai**
- **Overlay `06b_Popup_Konfirmasi`:**
  - Judul: **Tandai Modul Selesai?**
  - Isi: *Apakah Anda yakin sudah selesai membaca modul Pemupukan Berkelanjutan?*
  - Tombol kiri: **Batal** (outline `#1A4D2E`, teks `#1A4D2E`)
  - Tombol kanan: **Ya, Selesai** (solid `#1A4D2E`, teks `#FFFFFF`)

**Screen 7 — `07_Jadwal_Pemupukan` (Pendukung Tugas 1)**
- Header (`#1A4D2E`): `← Kembali` + **Jadwal Pemupukan**
- Kartu Utama (**Bulan Ini — Desember**, border kiri tebal `#1A4D2E`):
  - Jenis Pupuk: **NPK 15-15-15**
  - Dosis: **2 kg per pokok**
  - Waktu: **Minggu ke-2 (Pagi hari, tanah lembap)**
  - Catatan RSPO/ISPO: *Jangan menabur dekat aliran parit/sungai.*
- Kartu Berikutnya: **Bulan Depan — Januari:** *Pupuk Dolomit (1,5 kg per pokok)*.

**Screen 8 — `08_Kuis_Budidaya` & `08b_Hasil_Kuis` (Pendukung Tugas 3)**
- Header (`#1A4D2E`): `← Kembali` + **Kuis Budidaya**
- Pertanyaan (`18pt SemiBold`): *Kapan waktu terbaik untuk menabur pupuk kelapa sawit agar nutrisi terserap optimal?*
- 3 Pilihan Jawaban (tombol kartu tinggi `56 px`, border `#D1E0D5`, hover/selected `#DCFCE7`):
  - **A.** Saat hujan deras turun
  - **B.** Saat tanah lembap dan tidak hujan deras *(Benar)*
  - **C.** Saat kemarau panjang dan tanah retak
- Tombol Bawah: **Kirim Jawaban** → menuju `08b_Hasil_Kuis`:
  - Ikon centang besar + **Hebat! Jawaban Anda Benar** + *Anda memahami waktu pemupukan standar RSPO/ISPO.* + Tombol **Kembali ke Beranda**.

---

## Langkah 4 — Membuat Prototype Interaktif V1 (±40 menit)

Duplikat seluruh frame final dari page **`UI Design`** ke page **`Prototype`** (tujuannya agar page `UI Design` tetap bersih dan V1 tersimpan rapi sebelum nanti direvisi di V2).

1. Klik tab **Prototype** di panel kanan atas Figma.
2. Pilih **Prototype Settings → Device: iPhone 15**.
3. Set **Flow Starting Point** pada frame `01_Splash` dan beri nama flow: **`V1 - Sawit Lestari Edu`**.
4. Hubungkan interaksi berikut dengan pengaturan default:
   - **Animation:** `Smart Animate`
   - **Easing:** `Ease In And Out`
   - **Duration:** `300 ms`

### Peta Koneksi Prototype V1
| Dari Frame | Elemen Pemicu | Trigger | Aksi | Tujuan |
|---|---|---|---|---|
| `01_Splash` | Frame `01_Splash` | `After Delay (1800ms)` *(atau `On Tap`)* | Navigate to | `02a_Onboarding_RSPO` |
| `02a_Onboarding_RSPO` | Tombol `Lanjut` | `On Tap` | Navigate to | `02b_Onboarding_ISPO` |
| `02a` / `02b` / `02c` | Tombol `Lewati` | `On Tap` | Navigate to | `03a_Daftar_HP` |
| `02b_Onboarding_ISPO` | Tombol `Lanjut` | `On Tap` | Navigate to | `02c_Onboarding_CaraPakai` |
| `02c_Onboarding_CaraPakai` | Tombol `Mulai Sekarang` | `On Tap` | Navigate to | `03a_Daftar_HP` |
| `03a_Daftar_HP` | Tombol `Kirim Kode SMS` | `On Tap` | Navigate to | `03b_Daftar_OTP` |
| `03b_Daftar_OTP` | Tombol `Verifikasi Kode` | `On Tap` | Navigate to | `03c_Daftar_Kebun` |
| `03c_Daftar_Kebun` | Tombol `Simpan & Masuk` | `On Tap` | Navigate to | `04_Home_Dashboard` |
| `04_Home_Dashboard` | Kartu `Modul Pelatihan` | `On Tap` | Navigate to | `05_List_Modul` |
| `04_Home_Dashboard` | Kartu `Jadwal Pemupukan` & tombol `Lihat Jadwal` | `On Tap` | Navigate to | `07_Jadwal_Pemupukan` |
| `04_Home_Dashboard` | Kartu `Kuis Budidaya` | `On Tap` | Navigate to | `08_Kuis_Budidaya` |
| `04_Home_Dashboard` | Kartu `Catatan Kebun` | `On Tap` | Open overlay *(opsional info "Segera Hadir" dengan tombol Tutup)* | Anti dead-end |
| `05_List_Modul` | Kartu `Pemupukan Berkelanjutan` | `On Tap` | Navigate to | `06_Detail_Modul` |
| `06_Detail_Modul` | Tombol `Tandai Selesai` | `On Tap` | **Open Overlay** (Centered, Dim background 40%) | `06b_Popup_Konfirmasi` |
| `06b_Popup_Konfirmasi` | Tombol `Batal` | `On Tap` | **Close Overlay** | — |
| `06b_Popup_Konfirmasi` | Tombol `Ya, Selesai` | `On Tap` | Navigate to | `05_List_Modul` *(atau versi dengan badge "Selesai")* |
| `08_Kuis_Budidaya` | Pilihan `B` → Tombol `Kirim Jawaban` | `On Tap` | Navigate to | `08b_Hasil_Kuis` |
| `08b_Hasil_Kuis` | Tombol `Kembali ke Beranda` | `On Tap` | Navigate to | `04_Home_Dashboard` |
| **Semua Screen (`03`–`08`)** | Tombol `← Kembali` | `On Tap` | **Back** | Layar sebelumnya |

### Cara Menambahkan Hover State pada Component Tombol
1. Di Component Set `Button/Primary` dan `Button/Gold` (yang memiliki variant `Default` dan `Hover`):
2. Masuk ke tab **Prototype**, tarik panah dari variant `Default` ke variant `Hover`.
3. Pilih trigger **`While Hovering`** → Action **`Change to` → `Hover`** (`Smart Animate`, `150 ms`).
4. Otomatis semua tombol yang memakai instance component ini akan punya hover state saat dites!

---

## Checklist Verifikasi Langkah 3 & 4 (Target Skor 4 Rubrik Kriteria 1)
- [ ] Semua 6 screen utama + 2 screen pendukung + overlay konfirmasi sudah lengkap & konsisten.
- [ ] Palet warna sawit (`#1A4D2E`, `#D4A030`, `#F0F7F1`, `#1F2937`) diterapkan rapi; tombol `#D4A030` memakai teks gelap `#1F2937`.
- [ ] Ukuran font body minimal **16pt**, tombol minimal **48×48 px**, semua ikon memiliki **label teks**.
- [ ] Semua tombol memiliki **hover state** (`While Hovering → Change to`).
- [ ] Semua transisi memakai **Smart Animate (Ease In And Out, 300ms)** dan **tidak ada dead-end** (setiap layar punya tombol `← Kembali`).
