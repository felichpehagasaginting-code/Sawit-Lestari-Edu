# Catatan Observasi & Wawancara Singkat (5 Peserta Simulasi — V1)

**Pelaksana:** Felich Pehagasa Ginting (`202515026` — Teknologi Rekayasa Perangkat Lunak)  
**Metode:** Moderated Usability Testing (*Think Aloud*) + Kuesioner SUS (10 item)  
**Catatan Transparansi Metodologi:** Sesuai Langkah 7 Modul 9 (*"atau mahasiswa/kerabat berperan sebagai petani simulasi"*), pengujian ini dilaksanakan menggunakan **5 peserta uji simulasi** (`P1`–`P5`) yang merepresentasikan rentang usia 38–58 tahun dan tingkat literasi smartphone dasar hingga menengah.

---

## Ringkasan Observasi per Peserta

### P1 (42 tahun — Simulasi Petani Swadaya, Literasi HP Dasar)
- **Tugas 1 (Berhasil, 42 dtk, 4 klik, 1 error):** Sempat mengetuk kartu *Modul Pelatihan* dulu sebelum melihat kartu *Jadwal Pemupukan* dan banner kuning di bawah.
- **Tugas 2 (Berhasil, 78 dtk, 7 klik, 2 error):** Berhasil masuk ke *Pemupukan Berkelanjutan*, sempat berhenti 10 detik sebelum menekan `Tandai Selesai` dan konfirmasi `Ya, Selesai`.
- **Tugas 3 (Berhasil, 46 dtk, 5 klik, 1 error):** Memilih opsi B dengan benar dan langsung menekan `Kirim Jawaban`.
- **Kutipan Penting:** *"Warnanya enak dilihat, tidak silau. Cuma tombol Kembali di pojok kiri atas agak kecil untuk jempol saya."*

### P2 (54 tahun — Simulasi Petani Swadaya, Pengguna WhatsApp Harian)
- **Tugas 1 (Berhasil, 55 dtk, 5 klik, 1 error):** Menemukan jadwal pupuk lewat banner pengingat *Lihat Jadwal*.
- **Tugas 2 (Gagal/Dibantu, 124 dtk, 11 klik, 4 error):** Membaca poin 1–3 tetapi tidak langsung sadar tombol `Tandai Selesai` berada di paling bawah; menekan ikon centang kecil dan judul modul berkali-kali.
- **Tugas 3 (Berhasil, 58 dtk, 6 klik, 1 error):** Berhasil menyelesaikan kuis setelah membaca ulang pertanyaan.
- **Kutipan Penting:** *"Huruf isi bacaannya kalau dibaca di luar ruangan mending dibesarkan sedikit lagi biar tidak perlu dekat-dekat layar."*

### P3 (38 tahun — Simulasi Petani Muda, Terbiasa Android)
- **Tugas 1 (Berhasil, 34 dtk, 3 klik, 0 error):** Langsung mengetuk *Jadwal Pemupukan* dan membaca dosis NPK 2 kg/pokok.
- **Tugas 2 (Berhasil, 62 dtk, 6 klik, 1 error):** Lancar sampai pop-up konfirmasi `Ya, Selesai`.
- **Tugas 3 (Berhasil, 39 dtk, 4 klik, 0 error):** Langsung paham alur kuis hingga layar skor 100/100.
- **Kutipan Penting:** *"Alurnya sudah cepat. Akan lebih membantu kalau pertama kali buka Beranda ada petunjuk singkat 'Mulai dari sini'."*

### P4 (58 tahun — Simulasi Petani Senior, Literasi HP Rendah)
- **Tugas 1 (Gagal/Dibantu, 86 dtk, 8 klik, 3 error):** Sempat bingung membedakan ikon *Modul Pelatihan* dan *Catatan Kebun* karena ukuran ikon serupa; butuh bantuan ringan untuk menemukan *Jadwal Pemupukan*.
- **Tugas 2 (Gagal/Dibantu, 132 dtk, 12 klik, 4 error):** Kesulitan kembali ke daftar modul karena tombol `← Kembali` menyatu dengan teks header hijau tanpa kotak tombol yang tegas.
- **Tugas 3 (Gagal/Dibantu, 79 dtk, 8 klik, 3 error):** Bingung apakah pilihannya sudah aktif atau belum sebelum menekan `Kirim Jawaban`.
- **Kutipan Penting:** *"Kalau tombol Kembali dikasih kotak yang jelas dan tulisan di bawah gambar lebih besar, saya lebih berani pencet."*

### P5 (47 tahun — Simulasi Anggota Kelompok Tani, Android Dasar)
- **Tugas 1 (Berhasil, 48 dtk, 4 klik, 1 error):** Menemukan jadwal bulan Desember dengan cukup cepat.
- **Tugas 2 (Berhasil, 84 dtk, 8 klik, 2 error):** Berhasil menandai selesai, sempat ragu apakah harus menekan `Tandai Selesai` setelah membaca.
- **Tugas 3 (Berhasil, 53 dtk, 5 klik, 1 error):** Mengetuk opsi B dua kali karena ingin memastikan jawaban sudah terpilih.
- **Kutipan Penting:** *"Pop-up konfirmasi sebelum selesai itu bagus, jadi tidak takut kepencet."*

---

## Pola Masalah Prioritas (Aturan Modul 9: ≥3 dari 5 Peserta)

| No | Masalah yang Ditemukan | Frekuensi | Prioritas | Layar Terdampak |
|---|---|---|---|---|
| 1 | **Tombol `← Kembali` kurang mencolok** (menyatu di header hijau tanpa bentuk tombol/pil tegas, sulit disentuh jempol) | **4 / 5 peserta** (`P1, P2, P4, P5`) | **High** | Semua sub-screen (`Detail Modul`, `List Modul`, `Jadwal`, `Kuis`) |
| 2 | **Ukuran teks isi materi & label kartu belum cukup besar untuk petani usia 50+** (peserta mengernyit / membaca terlalu dekat) | **3 / 5 peserta** (`P2, P4, P5`) | **High** | `04_Home_Dashboard`, `06_Detail_Modul` |
| 3 | **CTA `Tandai Selesai` & penanda langkah di Detail Modul kurang menonjol / kurang jelas statusnya** | **3 / 5 peserta** (`P1, P2, P4`) | **High** | `06_Detail_Modul` |
| 4 | **Tidak ada petunjuk pertama kali (tooltip / panduan singkat)** di Beranda untuk pengguna baru | **3 / 5 peserta** (`P1, P3, P4`) | **Medium** | `04_Home_Dashboard` |
| 5 | **Umpan balik status pilihan jawaban di Kuis** belum cukup tegas sehingga pengguna mengetuk ulang | **2 / 5 peserta** (`P4, P5`) | **Medium** | `08_Kuis_Budidaya` |
