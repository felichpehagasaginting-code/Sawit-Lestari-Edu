# Paket Instrumen Usability Testing — Langkah 5 sampai 8

**Pelaksana (Individu):** Felich Pehagasa Ginting (NIM `202515026` — Teknologi Rekayasa Perangkat Lunak)  
**Objek Uji:** Prototype Figma V1 — **Sawit Lestari Edu** (iPhone 15, `393 × 852`)

> **Tip Figma:** Salin bagian **3 Skenario Tugas**, **Kuesioner SUS**, dan nanti **Tabel Ringkasan Hasil** ke Page **`Usability Test Assets`** di file Figma agar memenuhi kelengkapan Format Pengumpulan Modul 9.

---

## Langkah 5 — Skenario Tugas & Kuesioner SUS (±20 menit)

### A. Tiga Skenario Tugas (Bahasa Petani, Tanpa Jargon Teknis)

#### Tugas 1 — Mencari Jadwal Pemupukan Bulan Ini
- **Instruksi untuk Peserta:**  
  *"Bayangkan Bapak/Ibu sedang bersiap memupuk kebun sawit bulan ini. Coba buka aplikasi ini dan cari tahu jenis pupuk serta takaran yang harus dipakai bulan ini."*
- **Titik Mulai:** Layar `04_Home_Dashboard` (atau dari `01_Splash` jika sekaligus menguji alur masuk).
- **Success Criteria (Berhasil):** Peserta berhasil membuka layar `07_Jadwal_Pemupukan` dan menyebutkan jenis pupuk (`NPK 15-15-15`) serta dosis (`2 kg per pokok`) tanpa bantuan moderator.
- **Metrik Dicatat:** Status selesai (`1` = berhasil mandiri, `0` = gagal/dibantu), waktu (detik), jumlah klik/sentuhan, jumlah salah klik (*error*).

#### Tugas 2 — Membaca Modul & Menandai Selesai
- **Instruksi untuk Peserta:**  
  *"Bapak/Ibu ingin belajar cara pemupukan yang baik sesuai aturan sawit lestari. Silakan cari bacaan berjudul 'Pemupukan Berkelanjutan', baca isinya sebentar, lalu tandai bahwa bacaan itu sudah selesai dibaca."*
- **Titik Mulai:** Layar `04_Home_Dashboard`.
- **Success Criteria (Berhasil):** Peserta masuk ke `05_List_Modul` → buka `06_Detail_Modul` ("Pemupukan Berkelanjutan") → tekan `Tandai Selesai` → tekan `Ya, Selesai` pada pop-up konfirmasi.
- **Metrik Dicatat:** Status selesai (`1`/`0`), waktu (detik), jumlah klik/sentuhan, jumlah *error*.

#### Tugas 3 — Mengikuti Kuis Pengetahuan Budidaya Sawit
- **Instruksi untuk Peserta:**  
  *"Setelah membaca materi, sekarang Bapak/Ibu ingin menguji pemahaman sendiri. Coba cari menu kuis di aplikasi ini, jawab pertanyaannya, lalu kirim jawaban sampai melihat hasilnya."*
- **Titik Mulai:** Layar `04_Home_Dashboard`.
- **Success Criteria (Berhasil):** Peserta masuk ke `08_Kuis_Budidaya`, memilih jawaban, menekan `Kirim Jawaban`, dan sampai di layar `08b_Hasil_Kuis`.
- **Metrik Dicatat:** Status selesai (`1`/`0`), waktu (detik), jumlah klik/sentuhan, jumlah *error*.

---

### B. Kuesioner System Usability Scale (SUS) — 10 Item Bahasa Indonesia

Minta peserta menilai setiap pernyataan dengan skala **1 sampai 5**:  
`1 = Sangat Tidak Setuju` · `2 = Tidak Setuju` · `3 = Netral` · `4 = Setuju` · `5 = Sangat Setuju`

| No | Pernyataan (Bahasa Indonesia) | Jenis Item | Skor (1–5) |
|---|---|---|---|
| Q1 | Saya rasa saya akan sering menggunakan aplikasi ini. | Positif (Ganjil) | [ ] |
| Q2 | Saya merasa aplikasi ini terlalu rumit padahal seharusnya bisa lebih sederhana. | Negatif (Genap) | [ ] |
| Q3 | Saya merasa aplikasi ini mudah digunakan. | Positif (Ganjil) | [ ] |
| Q4 | Saya rasa saya butuh bantuan orang yang paham teknologi untuk memakai aplikasi ini. | Negatif (Genap) | [ ] |
| Q5 | Saya merasa berbagai fitur di aplikasi ini berjalan dan tersusun dengan baik. | Positif (Ganjil) | [ ] |
| Q6 | Saya rasa ada terlalu banyak hal yang tidak konsisten (berubah-ubah) di aplikasi ini. | Negatif (Genap) | [ ] |
| Q7 | Saya yakin kebanyakan orang akan cepat belajar menggunakan aplikasi ini. | Positif (Ganjil) | [ ] |
| Q8 | Saya merasa aplikasi ini membingungkan atau merepotkan saat dipakai. | Negatif (Genap) | [ ] |
| Q9 | Saya merasa sangat percaya diri saat menggunakan aplikasi ini. | Positif (Ganjil) | [ ] |
| Q10 | Saya perlu belajar banyak hal dulu sebelum bisa memakai aplikasi ini. | Negatif (Genap) | [ ] |

> **Rumus Skor SUS (Brooke, 1996):**  
> - Item ganjil (`Q1, Q3, Q5, Q7, Q9`): kontribusi = `skor - 1`  
> - Item genap (`Q2, Q4, Q6, Q8, Q10`): kontribusi = `5 - skor`  
> - `Skor SUS = (Total kontribusi 10 item) × 2.5` (rentang 0–100; **≥68** = *above average*).  
> Gunakan `python scripts/analyze_ut.py` agar perhitungan otomatis dan bebas salah hitung.

---

## Langkah 6 — Mengaktifkan Figma Prototype Testing (±15 menit)

1. Buka Page **`Prototype`** di Figma, klik tombol **Present (▶)** di kanan atas untuk mengecek seluruh alur.
2. Klik tombol **Share prototype** (kanan atas) → ubah akses menjadi **`Anyone with the link` → `can view`**.
3. Klik **Copy link**.
4. **Verifikasi di HP:** Buka link tersebut di browser HP (atau buat QR Code dari link prototype agar peserta tinggal scan), pastikan:
   - Semua tombol bisa disentuh dengan jari tanpa salah pencet.
   - Tidak ada teks terpotong di layar HP.
   - Tombol `← Kembali` berfungsi di setiap layar.
5. *(Opsional)* Jika ingin data klik/heatmap otomatis: buka **Plugins → Browse → Maze** di Figma, hubungkan link prototype ke 3 misi sesuai Tugas 1–3.

---

## Langkah 7 — Persiapan & Rekrutmen 5 Peserta Uji (±120 menit)

### Kriteria Peserta (5 Orang — Kode `P1` s.d. `P5`)
- Prioritas: petani / anggota kelompok tani sawit (usia 35–60 tahun, pengguna smartphone dasar).
- Alternatif sesuai modul: kerabat atau rekan yang berperan sebagai petani simulasi jika akses ke kebun terbatas (catat profil sebenarnya secara jujur di laporan!).

### Checklist Peralatan Sebelum Sesi
- [ ] HP layar ≥5.5 inch, baterai penuh + charger.
- [ ] Link prototype V1 sudah terbuka siap pakai di browser HP (atau aplikasi Figma Mobile).
- [ ] Aplikasi **Screen Recorder** (bawaan Android/iPhone atau AZ Screen Recorder) sudah dicoba **dengan mikrofon aktif** agar suara *Think Aloud* terekam.
- [ ] Stopwatch (bisa pakai HP kedua/laptop) + Lembar Observasi / file [data-peserta-template.csv](file:///F:/Projects/Usability%20Testing_UI_UX/docs/ut-assets/data-peserta-template.csv).
- [ ] Ruangan tenang, pencahayaan cukup, koneksi internet stabil.

### Lembar Persetujuan Peserta (Informed Consent)
> *"Halo Bapak/Ibu [Nama/Kode], terima kasih sudah bersedia membantu. Saya Felich Pehagasa Ginting, mahasiswa Teknologi Rekayasa Perangkat Lunak. Hari ini saya ingin menguji rancangan aplikasi edukasi kebun sawit bernama Sawit Lestari Edu. Yang diuji adalah **rancangan aplikasinya, bukan kemampuan Bapak/Ibu**. Tidak ada jawaban benar atau salah. Selama sesi sekitar 30 menit, layar HP dan suara akan direkam hanya untuk keperluan tugas kuliah, dan nama asli Bapak/Ibu tidak akan dicantumkan di laporan. Bapak/Ibu boleh beristirahat atau berhenti kapan saja. Apakah Bapak/Ibu bersedia melanjutkan?"*
>
> - [ ] Peserta menyetujui secara lisan / tertulis. Tanggal: `[ISI]`

---

## Langkah 8 — Panduan Pelaksanaan Sesi (30 Menit × 5 Peserta)

| Waktu | Tahap | Yang Dilakukan Moderator (Felich) |
|---|---|---|
| 0–3 mnt | **Pembukaan & Consent** | Sapa ramah, bacakan Informed Consent, tekankan *"yang diuji aplikasinya, bukan Bapak/Ibu"*. |
| 3–5 mnt | **Latihan Think Aloud** | Jelaskan: *"Sambil menekan layar, tolong ceritakan apa yang Bapak/Ibu lihat, cari, atau bingungkan."* |
| 5–6 mnt | **Mulai Rekam Layar** | Nyalakan Screen Recording + mikrofon. Berikan HP ke peserta. |
| 6–11 mnt | **Tugas 1** | Bacakan instruksi Tugas 1. Mulai stopwatch. Catat klik, salah tekan, dan komentar verbal. **Jangan bantu kecuali stuck >2 menit.** |
| 11–16 mnt | **Tugas 2** | Kembali ke Home, bacakan instruksi Tugas 2. Catat waktu, klik, error, dan ekspresi/komentar. |
| 16–21 mnt | **Tugas 3** | Kembali ke Home, bacakan instruksi Tugas 3. Catat waktu, klik, error, dan komentar. |
| 21–26 mnt | **Kuesioner SUS** | Hentikan screen recording (atau lanjutkan). Bacakan/bantu isi 10 item SUS (skala 1–5). |
| 26–29 mnt | **Wawancara Singkat** | Tanyakan 3 pertanyaan penutup di bawah ini. |
| 29–30 mnt | **Penutup** | Ucapkan terima kasih dan berikan apresiasi/souvenir jika ada. |

### 3 Pertanyaan Wawancara Singkat Pasca-Tes
1. *"Dari semua layar tadi, bagian mana yang paling membingungkan atau paling sulit dicari?"*
2. *"Apakah ukuran huruf, warna, dan gambar ikonnya sudah cukup jelas dibaca?"*
3. *"Kalau aplikasi ini dipakai sehari-hari di kebun, ada saran perbaikan apa menurut Bapak/Ibu?"*

### Format Catatan Observasi Cepat (Per Peserta)
Setelah setiap sesi selesai, langsung isi:
1. Angka kuantitatif ke [data-peserta-template.csv](file:///F:/Projects/Usability%20Testing_UI_UX/docs/ut-assets/data-peserta-template.csv) (1 baris per peserta `P1`–`P5`).
2. Catatan kualitatif di bawah ini (atau salin ke file baru `docs/ut-assets/catatan-observasi.md`):
   - **Kode Peserta (`P1`–`P5`):** `[ISI]` | **Usia & Profil:** `[ISI]` | **Tanggal:** `[ISI]`
   - **Kendala Tugas 1:** `[ISI]`
   - **Kendala Tugas 2:** `[ISI]`
   - **Kendala Tugas 3:** `[ISI]`
   - **Kutipan Penting Peserta:** `"[ISI]"`
   - **Jawaban Wawancara Singkat:** `[ISI]`
