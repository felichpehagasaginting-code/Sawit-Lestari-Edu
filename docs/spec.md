# Spec: Praktikum Usability Testing — Sawit Lestari Edu (Modul 9)

## Masalah, user, metrik sukses
- **Masalah:** Petani swadaya kelapa sawit perlu mempelajari praktik budidaya berkelanjutan (RSPO/ISPO), jadwal pemupukan, dan pencatatan kebun melalui aplikasi mobile, namun produk digital sering gagal dipakai di lapangan karena ikon ambigu, teks terlalu kecil di bawah terik matahari, atau alur terlalu panjang.
- **Target User (Aplikasi):** Petani swadaya kelapa sawit Indonesia, usia 35–60 tahun, literasi smartphone dasar, akses internet terbatas, sering menggunakan HP Android di luar ruangan (outdoor).
- **Stakeholder Proyek:** Mahasiswa pelaksana tugas individu (**Felich Pehagasa Ginting**, NIM `202515026`, Prodi *Teknologi Rekayasa Perangkat Lunak*) dan dosen penilai MK Teknologi UI/UX Semester 3.
- **Metrik Sukses Praktikum (Rubrik Modul 9):**
  - Skor rubrik praktikum **22–24 / 24 (Nilai A, 92–100)** di seluruh 6 kriteria: Kelengkapan Prototype Figma, Kualitas Pelaksanaan UT, Analisis Temuan & Rekomendasi, Iterasi & Dokumentasi V2, Kualitas Laporan & Presentasi, Kerja Sama Tim & Ketepatan Waktu.
  - Metrik Usability (ISO 9241-11) yang diukur ke 5 peserta uji: *Task Success Rate* (Effectiveness), *Time on Task* & *Clicks/Errors* (Efficiency), dan *Skor SUS* target >68 (Satisfaction).

## Scope (masuk / tidak masuk)
**Masuk (In-Scope):**
1. **Fase 2 — Panduan & Spesifikasi Figma V1 (Langkah 1–4):**
   - Setup 4 Page Figma (*Wireframe*, *UI Design*, *Prototype*, *Usability Test Assets*) untuk frame mobile **iPhone 15 (`393×852`)**.
   - Blueprint wireframe + desain UI Hi-Fi lengkap (layout, komponen, ukuran, copy Bahasa Indonesia yang ramah petani) untuk **6 screen utama**: (1) Splash Screen, (2) Onboarding 3 slide, (3) Login/Daftar 3 langkah, (4) Home/Dashboard 4 menu, (5) List Modul Pelatihan, (6) Detail Modul + pop-up konfirmasi selesai.
   - Spesifikasi tambahan screen pendukung yang dibutuhkan 3 skenario tugas (Jadwal Pemupukan & Kuis Pengetahuan Budidaya) agar tidak ada *dead-end* saat testing.
   - Peta koneksi Prototype (Smart Animate Ease In Out 300ms, hover/pressed state, overlay konfirmasi, tombol Back di setiap screen).
2. **Fase 3 — Paket Instrumen Usability Testing (Langkah 5–6):**
   - 3 Skenario Tugas (bahasa petani non-teknis), Success Criteria, dan tabel metrik.
   - Lembar Informed Consent, Script Moderator sesi 30 menit, Kuesioner SUS 10 item Bahasa Indonesia, Lembar Observasi & Wawancara Singkat.
   - Template input data 5 peserta (`csv` + panduan pengisian) dan checklist share Figma Prototype / opsional Maze + QR Code.
3. **Fase 4 — Panduan Eksekusi Lapangan 5 Peserta (Langkah 7–8):**
   - Checklist rekrutmen 5 peserta, persiapan HP Android & screen recording, dan panduan menjalankan sesi *Think Aloud* tanpa bias.
   - **Eksekusi dilakukan langsung oleh user/tim**, lalu hasil data 5 peserta dikirim kembali ke repo.
4. **Fase 5 — Analisis Data & Panduan Iterasi V2 (Langkah 9–10):**
   - Script Python (`scripts/analyze_ut.py`) untuk menghitung rata-rata *Task Success Rate*, *Time on Task*, *Clicks*, *Errors*, dan skor SUS (rumus standar Brooke 1996) secara akurat tanpa hitung manual rawan salah.
   - Identifikasi masalah prioritas (aturan modul: ≥3 dari 5 peserta bermasalah di titik sama = prioritas tinggi).
   - Panduan revisi spesifik **V2 - Post Usability Test** di Figma + tabel **Changelog** + format perbandingan **Before–After** + verifikasi kontras WCAG 4.5:1.
5. **Fase 6 — Laporan, Slide & Self-Assessment (Langkah 11–12):**
   - Draft Laporan Usability Testing 8 bagian lengkap (siap salin ke Docs/Word dan ekspor PDF ≤15 halaman).
   - Materi Slide Presentasi (maks 10 slide) untuk Figma Slides/Canva + skrip presentasi 10 menit.
   - Panduan pemotongan video highlight 3 menit (MP4) dan Lembar Self-Assessment Rubrik 6 kriteria.

**Tidak Masuk (Out-of-Scope):**
- Latihan Soal Pilihan Ganda (15 soal) dan Essay (5 soal) di Modul 9.
- Pembuatan web prototype / aplikasi mobile berkode (Opsi B: Figma only).
- Pembuatan data peserta uji palsu/fiktif (semua angka riset harus dari hasil uji nyata/simulasi tim; bagian yang menunggu data diberi penanda `[ISI]`).

## Alur utama dan edge case
**Alur Utama Prototype Sawit Lestari Edu:**
1. `Splash Screen` (auto-delay / tap) → `Onboarding` (3 slide: RSPO, ISPO, Cara Pakai + tombol Lewati/Lanjut) → `Login/Daftar` (3 langkah: Nomor HP → Kode OTP → Data Kebun singkat) → `Home/Dashboard`.
2. Dari `Home/Dashboard` (4 menu utama: **Modul Pelatihan**, **Jadwal Pemupukan**, **Kuis**, **Catatan Kebun**):
   - **Tugas 1:** `Home` → `Jadwal Pemupukan` → lihat jadwal pemupukan bulan ini.
   - **Tugas 2:** `Home` → `Modul Pelatihan` → pilih *"Pemupukan Berkelanjutan"* → `Detail Modul` → klik `"Tandai Selesai"` → Overlay Konfirmasi `"Apakah Anda yakin sudah selesai membaca modul ini?"` → Konfirmasi selesai.
   - **Tugas 3:** `Home` → `Kuis` → kerjakan kuis singkat pengetahuan budidaya sawit → lihat skor/hasil.

**Edge Case & Mitigasi:**
- **Dead-end di prototype:** Setiap screen selain Splash/Home wajib punya tombol `Kembali` (panah + label teks "Kembali") agar peserta tidak terjebak.
- **Tumpang tindih 6 screen vs 3 tugas:** Modul menyebut 6 screen inti di Langkah 2, tetapi Tugas 1 butuh *Jadwal Pemupukan* dan Tugas 3 butuh *Kuis*. Solusi: buat 6 screen inti penuh + 2 screen fungsional ringkas (*Jadwal Pemupukan* & *Kuis*) agar ketiga skenario tugas bisa diuji mulus tanpa layar kosong.
- **Kontras warna Accent Gold `#D4A030`:** Teks putih di atas `#D4A030` gagal standar WCAG AA (~2.3:1). Solusi: gunakan teks gelap `#1F2937` di atas tombol `#D4A030` (kontras ~6.2:1, lolos WCAG AA) dan teks putih hanya di atas Primary Green `#1A4D2E` (~9.9:1).
- **Peserta stuck >2 menit saat UT:** Moderator mencatat sebagai *assisted/error*, memberi petunjuk minimal, tidak langsung mengambil alih HP.

## Data, arsitektur, stack
- **Tools Desain:** Figma Education (gratis), 1 file bernama `"Sawit Lestari Edu - Usability Testing"` dengan 4 Page (`Wireframe`, `UI Design`, `Prototype`, `Usability Test Assets`).
- **Struktur File di Repo:**
  - `docs/figma/01-setup-dan-wireframe.md` (Langkah 1–2)
  - `docs/figma/02-ui-hifi-dan-prototype-v1.md` (Langkah 3–4, termasuk token warna, tipografi, copy UI, peta interaksi)
  - `docs/ut-assets/01-skenario-dan-instrumen-ut.md` (Langkah 5–6: 3 task scenario, SUS ID, consent, script moderator, lembar observasi)
  - `docs/ut-assets/data-peserta-template.csv` (template pencatatan 5 peserta untuk Langkah 7–8)
  - `scripts/analyze_ut.py` (Langkah 9: kalkulasi metrik & skor SUS dari CSV)
  - `docs/figma/03-iterasi-v2-dan-changelog.md` (Langkah 10: disusun setelah data Fase 4 masuk)
  - `docs/report/laporan-usability-testing.md` (Langkah 11: 8 bagian siap ekspor PDF)
  - `docs/slides/slide-presentasi-dan-video.md` (Langkah 12: maks 10 slide + panduan video 3 menit + self-assessment)
- **Dependency:** Tidak ada dependency eksternal berbayar; Python stdlib (`csv`, `statistics`) cukup untuk `scripts/analyze_ut.py`.

## Arah desain (desktop dan mobile)
- **Target Viewport:** Mobile-only — **iPhone 15 (`393×852 px`)**, dengan safe-area atas (Dynamic Island/status bar `59px`) dan bawah (home indicator `34px`).
- **Color Tokens (Palet Sawit dari Modul 9):**
  - Primary Green: `#1A4D2E` (header, navigasi aktif, tombol primer dengan teks `#FFFFFF`)
  - Accent Gold: `#D4A030` (tombol aksi utama / CTA dengan teks gelap `#1F2937` agar lolos WCAG 4.5:1)
  - Surface / Background: `#F0F7F1` (latar utama yang sejuk & mengurangi silau)
  - Card Surface: `#FFFFFF` dengan border halus `#D1E0D5`
  - Body Text: `#1F2937` (kontras tinggi untuk baca outdoor)
  - Secondary Text: `#4B5563`
  - Wireframe Placeholder: `#9CA3AF` (khusus Page Wireframe)
- **Tipografi:** `Inter` atau `Roboto` (tersedia bawaan di Figma).
  - Body text **minimal 16pt** (line-height 1.4–1.5).
  - Heading 20–24pt Bold; Label tombol/ikon 14–16pt Medium (tidak boleh di bawah 14pt).
- **Komponen & Aksesibilitas:**
  - Ukuran tombol & touch target minimal **48×48 px** (melebihi syarat minimum WCAG 44px dan sesuai modul).
  - **Setiap ikon WAJIB memiliki label teks** di bawah/sampingnya (bukan ikon saja, mencegah salah tafsir seperti ikon pupuk vs obat).
  - Jarak antar elemen kelipatan 4px (8/12/16/24px), satu tugas utama per layar, tanpa dekorasi berlebihan.
- **Penerapan 10 Heuristik Nielsen (`kit-ui`):**
  1. *Visibility of system status:* Indikator langkah (1/3, 2/3, 3/3) di Onboarding & Daftar; badge status "Selesai" di modul.
  2. *Match real world:* Istilah keseharian petani ("Jadwal Pupuk", "Catatan Kebun", "Tandai Selesai"), hindari istilah teknis Inggris.
  3. *User control & freedom:* Tombol "Kembali" jelas di tiap layar + opsi "Batal" pada pop-up konfirmasi.
  4. *Consistency & standards:* Posisi tombol kembali, gaya kartu, dan warna aksi konsisten di semua screen.
  5. *Error prevention:* Pop-up konfirmasi sebelum menandai modul selesai; format input nomor HP jelas.
  6. *Recognition over recall:* Semua menu pakai ikon + label teks permanen; judul modul tetap terlihat di Detail Modul.
  7. *Flexibility & efficiency:* Tombol "Lewati" pada Onboarding untuk pengguna berulang.
  8. *Aesthetic & minimalist:* Maksimal 4 kartu menu besar di Home, teks ringkas mudah dipindai di lapangan.
  9. *Error recovery:* Pesan error ramah (contoh: "Nomor HP kurang lengkap, mohon periksa kembali").
  10. *Help & documentation:* Petunjuk singkat 1 baris di form login/daftar dan tooltip opsional di V2.

## Security dan biaya
- **Privasi Peserta Uji:** Tidak menyimpan data sensitif pribadi (KTP, nomor HP asli, alamat lengkap) di repo atau laporan; gunakan anonimisasi kode peserta (`P1`–`P5`) dan rentang usia.
- **Informed Consent:** Peserta harus menyetujui perekaman layar/suara secara sukarela dan boleh berhenti kapan saja.
- **Biaya:** Rp0 untuk software (Figma Education gratis, Maze tier gratis opsional, screen recorder bawaan Android). Biaya non-software hanya souvenir/transport peserta uji (opsional, dikelola tim).

## Langkah kerja (slice kecil + cara verifikasi)
1. **Slice 1 — Panduan & Spec Figma V1 (Langkah 1–4):**
   - Buat `docs/figma/01-setup-dan-wireframe.md` dan `docs/figma/02-ui-hifi-dan-prototype-v1.md`.
   - *Verifikasi:* Cross-check kelengkapan terhadap 6 screen + 2 screen pendukung tugas, palet warna, ukuran font ≥16pt, button ≥48px, label ikon, dan rubrik Kriteria 1.
2. **Slice 2 — Paket Instrumen UT & Template Data (Langkah 5–8):**
   - Buat `docs/ut-assets/01-skenario-dan-instrumen-ut.md`, `docs/ut-assets/data-peserta-template.csv`, dan `scripts/analyze_ut.py`.
   - *Verifikasi:* Jalankan `python scripts/analyze_ut.py --self-test` (pakai data uji unit internal, bukan data laporan) untuk memastikan rumus SUS & metrik 100% akurat.
3. **Checkpoint Human-in-the-Loop (User/Tim):**
   - User bangun Figma V1 sesuai Slice 1, lalu uji ke 5 peserta dengan instrumen Slice 2 dan isi `data-peserta-template.csv` + catatan observasi.
4. **Slice 3 — Analisis Data & Panduan Iterasi V2 (Langkah 9–10):**
   - Jalankan `scripts/analyze_ut.py` pada data 5 peserta nyata, hasilkan ringkasan temuan prioritas, lalu susun `docs/figma/03-iterasi-v2-dan-changelog.md`.
   - *Verifikasi:* Semua angka di tabel konsisten dengan output script; semua temuan prioritas (≥3/5) punya solusi di Changelog V2.
5. **Slice 4 — Laporan PDF, Slide Presentasi & Self-Assessment (Langkah 11–12):**
   - Susun `docs/report/laporan-usability-testing.md` (8 bagian) dan `docs/slides/slide-presentasi-dan-video.md` (≤10 slide + panduan video 3 menit + self-assessment rubrik).
   - *Verifikasi (`kit-ship`):* Audit akhir terhadap seluruh 6 kriteria rubrik (target 22–24/24) dan pastikan tidak ada `[ISI]` yang tertinggal selain slot screenshot/link Figma dari user.

## Keputusan Terkonfirmasi
- **Pelaksana (Individu):** Felich Pehagasa Ginting — NIM `202515026` — Prodi Teknologi Rekayasa Perangkat Lunak.
- **Frame Figma:** iPhone 15 (`393×852 px`).
- **Prototype Link:** Figma Prototype Link (opsional integrasi plugin Maze jika diperlukan saat pengujian).
