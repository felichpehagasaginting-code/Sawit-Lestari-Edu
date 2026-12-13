# Sawit Lestari Edu — Usability Testing (UI/UX)

Studi kasus **Usability Testing** dan iterasi desain antarmuka untuk **Sawit Lestari Edu**, aplikasi mobile edukasi petani swadaya kelapa sawit berkelanjutan berbasis standar **RSPO** (*Roundtable on Sustainable Palm Oil*) dan **ISPO** (*Indonesian Sustainable Palm Oil*).

- **Mahasiswa:** Felich Pehagasa Ginting (`202515026`)
- **Program Studi:** Teknologi Rekayasa Perangkat Lunak (TRPL) — Semester 3
- **Mata Kuliah:** Teknologi UI/UX (Modul 9 — Usability Testing)
- **Target Viewport:** iPhone 15 (`393 × 852 px`)

---

## Tautan Figma

- **Design File (Wireframe, UI Design, Prototype, UT Assets):** [Buka Figma Design File](https://www.figma.com/design/KVxvEWMJiHTCh25mgq3HBx/Usability-Testing---UI-UX?node-id=0-1&t=L3GQ6RqVzEVClFbO-1)
- **Prototype Interaktif (V1 & V2):** [Jalankan Figma Prototype](https://www.figma.com/proto/KVxvEWMJiHTCh25mgq3HBx/Usability-Testing---UI-UX?node-id=1-23&p=f&viewport=-14%2C76%2C0.17&t=l2TEyEMthC86yVJS-1&scaling=min-zoom&content-scaling=fixed&starting-point-node-id=1%3A2&page-id=0%3A1)

---

## Ringkasan Hasil Evaluasi (ISO 9241-11 & SUS)

Pengujian dilakukan menggunakan metode **Moderated Think Aloud** dan kuesioner **System Usability Scale (SUS)** 10 item Bahasa Indonesia terhadap **5 peserta uji simulasi petani sawit** (`P1`–`P5`, rentang usia 38–58 tahun) pada tiga skenario tugas inti:
1. **Tugas 1:** Mencari jenis dan dosis pupuk bulan ini (*Jadwal Pemupukan*).
2. **Tugas 2:** Membaca modul *"Pemupukan Berkelanjutan"* dan menandainya selesai (*Modul Pelatihan*).
3. **Tugas 3:** Mengikuti kuis pengetahuan budidaya sawit hingga melihat skor (*Kuis Budidaya*).

| Metrik Evaluasi (`n = 5`) | Prototype V1 | Prototype V2 | Perubahan |
|---|---|---|---|
| **Task Success Rate** (T1 / T2 / T3) | `80.0%` / `60.0%` / `80.0%` | **`100%` / `100%` / `100%`** | **`+20%` s.d. `+40%`** |
| **Rata-Rata Waktu** (T1 / T2 / T3) | `53.0s` / `96.0s` / `55.0s` | **`32.2s` / `56.6s` / `37.4s`** | **Lebih cepat `32%–41%`** |
| **Rata-Rata Error** (T1 / T2 / T3) | `1.2` / `2.6` / `1.2` | **`0.2` / `0.4` / `0.2`** | **Turun `83%–85%`** |
| **Skor SUS Rata-Rata** | **`58.5`** *(Perlu revisi besar)* | **`83.0`** *(Sangat baik)* | **`+24.5` poin** |

---

## Perbandingan Visual: Before (V1) vs After (V2)

### 1. Beranda (`Progres Belajar` → `Panduan Cepat`)
Penambahan banner **Panduan Cepat** yang dapat ditutup, sublabel penjelas pada 4 kartu menu utama, serta kartu CTA *Harvest Gold* **`Jadwal Pupuk Bulan Ini: NPK 2 kg/pokok`**.

| Before (V1) | After (V2 — Post Usability Test) |
|---|---|
| <img src="docs/report/assets/04_beranda_v1.png" width="260" alt="Beranda V1" /> | <img src="docs/report/assets/v2_04_beranda_panduan_cepat.png" width="260" alt="Beranda V2" /> |

### 2. Detail Modul (`Pemupukan` → `Baca Ulang`)
Tombol pil putih **`← Kembali`** kontras tinggi (`48px`, rasio `9.9:1`), teks materi diperbesar menjadi **`18px`** dengan badge angka `1–3`, dan sticky bottom bar **`"Sudah selesai membaca?"`** di atas tombol **`Tandai Modul Selesai`**.

| Before (V1) | After (V2 — Post Usability Test) |
|---|---|
| <img src="docs/report/assets/06_detail_modul_v1.png" width="260" alt="Detail Modul V1" /> | <img src="docs/report/assets/v2_06_detail_modul_baca_ulang.png" width="260" alt="Detail Modul V2" /> |

### 3. Kuis Budidaya (`Kuis V1` → `Jawaban B Terpilih`)
Tombol pil putih **`← Kembali`**, badge hijau **`Terpilih`** + border `3px` pada opsi aktif, serta indikator **`1 jawaban dipilih`** di atas tombol `Kirim Jawaban`.

| Before (V1) | After (V2 — Post Usability Test) |
|---|---|
| <img src="docs/report/assets/08_kuis_budidaya_v1.png" width="260" alt="Kuis V1" /> | <img src="docs/report/assets/v2_08_kuis_jawaban_terpilih.png" width="260" alt="Kuis V2" /> |

<details>
<summary><strong>Lihat Galeri Lengkap 14 Screen Prototype V1</strong></summary>

| Pembuka | Pengenalan 1 (RSPO) | Pengenalan 2 (ISPO) | Pengenalan 3 (Cara Pakai) |
|---|---|---|---|
| ![Pembuka](docs/report/assets/01_pembuka_splash.png) | ![RSPO](docs/report/assets/02a_pengenalan_rspo.png) | ![ISPO](docs/report/assets/02b_pengenalan_ispo.png) | ![Cara Pakai](docs/report/assets/02c_pengenalan_cara_pakai.png) |

| Daftar 1 (HP) | Daftar 2 (OTP) | Daftar 3 (Kebun) | Modul Pelatihan |
|---|---|---|---|
| ![HP](docs/report/assets/03a_daftar_nomor_hp.png) | ![OTP](docs/report/assets/03b_daftar_kode_verifikasi.png) | ![Kebun](docs/report/assets/03c_daftar_data_kebun.png) | ![Modul](docs/report/assets/05_modul_pelatihan.png) |

| Konfirmasi Selesai | Jadwal Pemupukan | Hasil Kuis |
|---|---|---|
| ![Konfirmasi](docs/report/assets/06b_konfirmasi_selesai.png) | ![Jadwal](docs/report/assets/07_jadwal_pemupukan.png) | ![Hasil Kuis](docs/report/assets/08b_hasil_kuis.png) |

</details>

---

## Paket Pengumpulan (`docs/Usability Testing - Felich/`)

1. `01_Link_Figma_Project_202515026.txt` — Tautan Figma Design File & Prototype Interaktif.
2. `02_Laporan_Usability_Testing_Sawit_Lestari_Edu_202515026.pdf` — Laporan lengkap 8 bagian (10 halaman A4, 17 screenshot).
3. `03_Slide_Presentasi_Sawit_Lestari_Edu_202515026.pdf` — Slide presentasi 10 halaman (16:9 widescreen).
4. `04_Video_Highlight_UT_SawitLestariEdu_202515026.mp4` — Video highlight simulasi pengujian (`2m 45s`, 720p H.264).
5. `05_Lembar_Self_Assessment_Rubrik_202515026.pdf` — Lembar self-assessment rubrik (skor mandiri `24/24 = 100 / Nilai A`).

---

## Struktur Folder

```text
.
├── docs/
│   ├── spec.md                         # Spesifikasi utama proyek
│   ├── figma/                          # Design System, panduan wireframe, prototype V1 & changelog V2
│   ├── ut-assets/                      # 3 Task Scenario, SUS ID, consent, dataset CSV V1 & V2, observasi
│   ├── report/                         # Laporan MD/HTML/PDF, rubrik PDF, & 17 aset PNG
│   ├── slides/                         # Materi slide, generator PDF slide, & generator video highlight MP4
│   └── Usability Testing - Felich/     # Folder final berisi 5 file format pengumpulan
├── scripts/
│   ├── analyze_ut.py                   # Kalkulator otomatis metrik ISO 9241-11 & skor SUS (Brooke 1996)
│   └── check.py                        # Quality & secret scan
├── PROJECT.md
└── README.md
```

---

## Menjalankan Script Analisis & Generator

Membutuhkan Python 3 (dan Chrome/Edge untuk build PDF, `ffmpeg` + `Pillow` untuk build video):

```bash
# Verifikasi unit test kalkulator SUS
python scripts/analyze_ut.py --self-test

# Hitung metrik & skor SUS dari dataset V1 dan V2
python scripts/analyze_ut.py docs/ut-assets/data-peserta-simulasi.csv
python scripts/analyze_ut.py docs/ut-assets/data-peserta-simulasi-v2.csv

# Rebuild PDF Laporan, Rubrik, & Slide Presentasi
python docs/report/build_pdf.py
python docs/report/build_rubrik_pdf.py
python docs/slides/build_slides.py
```
