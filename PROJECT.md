# Project context (isi per project; AI wajib baca)
Tujuan: Mengeksekusi Praktikum 12 Langkah Usability Testing (Modul 9 MK Teknologi UI/UX TRPL Semester 3 — Tugas Individu oleh Felich Pehagasa Ginting, NIM 202515026, Prodi Teknologi Rekayasa Perangkat Lunak) untuk studi kasus aplikasi mobile edukasi petani kelapa sawit berkelanjutan (RSPO/ISPO) "Sawit Lestari Edu", termasuk spesifikasi & panduan Figma V1/V2 (frame iPhone 15: 393x852), instrumen pengujian, analisis data 5 peserta uji, Laporan PDF, dan Slide Presentasi.
Stack dan versi: Desain & Prototype di Figma (Opsi B, tanpa web prototype); Dokumen & aset kerja dalam Markdown/CSV di repo lokal; Analisis data & kalkulator SUS menggunakan Python 3 (stdlib, opsional tanpa dependency berat).
Command: install=N/A | dev=N/A | lint=N/A | test=python scripts/analyze_ut.py (akan dibuat di Fase 5) | build=N/A
Struktur folder penting:
- `docs/spec.md` — Spesifikasi utama proyek (Size L)
- `docs/figma/` — Panduan step-by-step Figma, spesifikasi 6 screen V1, copy UI, dan panduan iterasi V2 + Changelog
- `docs/ut-assets/` — 3 Task Scenario, Informed Consent, Script Moderator, Kuesioner SUS (ID), Lembar Observasi, dan template input data 5 peserta (CSV/MD)
- `docs/report/` — Draft Laporan Usability Testing (8 bagian, siap ekspor PDF <=15 halaman) & Lembar Self-Assessment Rubrik
- `docs/slides/` — Materi & struktur Slide Presentasi (<=10 slide) + panduan potong video highlight 3 menit
- `scripts/` — `check.py` (template repo) + script analisis metrik & skor SUS (Fase 5)
Keputusan penting (dan alasannya):
- Fokus Praktikum 12 langkah + Laporan + Slide saja (Latihan PG/Essay di luar scope sesuai arahan user).
- Prototype hanya di Figma (Opsi B): AI menyusun spesifikasi visual, copy, alur interaksi, dan checklist Figma; user/tim mengeksekusi canvas Figma dan menguji ke 5 peserta.
- AI tidak boleh mengarang data pengujian pengguna (`kit-product`); analisis Fase 5 menunggu data nyata/simulasi dari 5 peserta yang diinput user.
- Register bahasa UI aplikasi: sapaan sopan dan hangat untuk petani ("Bapak/Ibu" atau "Anda", konsisten di seluruh screen, tanpa jargon teknis).
Jangan disentuh:
- `Materi 9 - Usability Testing - Share.docx` (dokumen referensi asli dari mata kuliah).
- `.agents/`, `.claude/`, `AGENTS.md`, `scripts/check.py` (konfigurasi workflow kit).
