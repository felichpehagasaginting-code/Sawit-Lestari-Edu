"""Build a clean, print-ready A4 PDF report (<=15 pages) with embedded Figma documentation."""
from __future__ import annotations

import subprocess
import sys
from pathlib import Path
from pypdf import PdfReader

ROOT = Path(__file__).resolve().parent
ASSETS = ROOT / "assets"
HTML_OUT = ROOT / "laporan-usability-testing.html"
PDF_OUT = ROOT / "Laporan_Usability_Testing_Sawit_Lestari_Edu_202515026.pdf"
FIGMA_LINK = (
    "https://www.figma.com/proto/KVxvEWMJiHTCh25mgq3HBx/Usability-Testing---UI-UX"
    "?node-id=1-23&p=f&viewport=-14%2C76%2C0.17&t=l2TEyEMthC86yVJS-1"
    "&scaling=min-zoom&content-scaling=fixed&starting-point-node-id=1%3A2&page-id=0%3A1"
)
FIGMA_DESIGN_LINK = (
    "https://www.figma.com/design/KVxvEWMJiHTCh25mgq3HBx/Usability-Testing---UI-UX"
    "?node-id=0-1&t=L3GQ6RqVzEVClFbO-1"
)

HTML_CONTENT = f"""<!DOCTYPE html>
<html lang="id">
<head>
<meta charset="utf-8" />
<title>Laporan Usability Testing — Sawit Lestari Edu (202515026)</title>
<style>
  @page {{
    size: A4;
    margin: 15mm 15mm 16mm 15mm;
  }}
  * {{ box-sizing: border-box; }}
  body {{
    font-family: "Segoe UI", "Roboto", Arial, sans-serif;
    color: #1F2937;
    font-size: 10pt;
    line-height: 1.5;
    margin: 0;
    background: #FFFFFF;
  }}
  /* Cover Page */
  .cover {{
    height: 260mm;
    max-height: 260mm;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    border: 1.5px solid #D1E0D5;
    border-radius: 12px;
    overflow: hidden;
    page-break-after: always;
  }}
  .cover-top {{
    background: #1A4D2E;
    color: #FFFFFF;
    padding: 22px 26px 20px 26px;
  }}
  .cover-kicker {{
    display: inline-block;
    background: #D4A030;
    color: #1F2937;
    font-weight: 700;
    font-size: 8.5pt;
    padding: 4px 12px;
    border-radius: 999px;
    letter-spacing: 0.4px;
    margin-bottom: 12px;
  }}
  .cover-top h1 {{
    margin: 0 0 8px 0;
    font-size: 23pt;
    line-height: 1.2;
    color: #FFFFFF;
  }}
  .cover-top p {{
    margin: 0;
    font-size: 11.5pt;
    color: #E6F2E9;
  }}
  .cover-mid {{
    padding: 16px 24px;
    background: #F0F7F1;
    flex: 1;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    gap: 12px;
  }}
  .cover-screens {{
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 12px;
    align-items: start;
  }}
  .cover-screens .phone-card img {{
    max-height: 92mm;
    width: auto;
    max-width: 100%;
    margin: 0 auto;
  }}
  .phone-card {{
    background: #FFFFFF;
    border: 1px solid #D1E0D5;
    border-radius: 10px;
    padding: 8px;
    text-align: center;
  }}
  .phone-card img {{
    width: 100%;
    height: auto;
    border-radius: 6px;
    border: 1px solid #E5E7EB;
    display: block;
  }}
  .phone-card .cap {{
    font-size: 8pt;
    font-weight: 600;
    color: #1A4D2E;
    margin-top: 6px;
  }}
  .meta-box {{
    background: #FFFFFF;
    border: 1px solid #D1E0D5;
    border-left: 4px solid #1A4D2E;
    border-radius: 8px;
    padding: 14px 18px;
  }}
  .meta-table {{
    width: 100%;
    border-collapse: collapse;
    font-size: 9.5pt;
  }}
  .meta-table td {{
    padding: 4px 6px;
    border: none;
    vertical-align: top;
  }}
  .meta-table td:first-child {{
    width: 175px;
    font-weight: 700;
    color: #1A4D2E;
  }}
  .cover-foot {{
    background: #1A4D2E;
    color: #E6F2E9;
    padding: 12px 30px;
    font-size: 8.5pt;
    display: flex;
    justify-content: space-between;
  }}

  /* Headings & Sections */
  h2 {{
    font-size: 13.5pt;
    color: #1A4D2E;
    border-bottom: 2px solid #1A4D2E;
    padding-bottom: 4px;
    margin: 18px 0 10px 0;
    page-break-after: avoid;
  }}
  h3 {{
    font-size: 10.8pt;
    color: #1A4D2E;
    margin: 12px 0 6px 0;
    page-break-after: avoid;
  }}
  p {{ margin: 0 0 8px 0; }}
  ul, ol {{ margin: 4px 0 10px 18px; padding: 0; }}
  li {{ margin-bottom: 4px; }}
  a {{ color: #1A4D2E; word-break: break-all; }}

  /* KPI Strip */
  .kpi-grid {{
    display: grid;
    grid-template-columns: repeat(4, 1fr);
    gap: 10px;
    margin: 10px 0 14px 0;
    break-inside: avoid;
  }}
  .kpi {{
    background: #F0F7F1;
    border: 1px solid #D1E0D5;
    border-top: 3px solid #1A4D2E;
    border-radius: 8px;
    padding: 10px 10px;
    text-align: center;
  }}
  .kpi.gold {{ border-top-color: #D4A030; background: #FFFBEB; }}
  .kpi .val {{ font-size: 14pt; font-weight: 800; color: #1A4D2E; }}
  .kpi .lbl {{ font-size: 8pt; color: #4B5563; margin-top: 2px; }}

  /* Callout */
  .callout {{
    background: #F0F7F1;
    border-left: 4px solid #1A4D2E;
    padding: 10px 14px;
    border-radius: 0 8px 8px 0;
    margin: 10px 0;
    break-inside: avoid;
  }}
  .callout.warn {{
    background: #FEF3C7;
    border-left-color: #D4A030;
  }}

  /* Data Tables */
  table.data {{
    width: 100%;
    border-collapse: collapse;
    margin: 8px 0 12px 0;
    font-size: 8.8pt;
    break-inside: avoid;
  }}
  table.data th {{
    background: #1A4D2E;
    color: #FFFFFF;
    text-align: left;
    padding: 6px 8px;
    font-weight: 600;
  }}
  table.data td {{
    border: 1px solid #D1E0D5;
    padding: 5.5px 8px;
    vertical-align: top;
  }}
  table.data tr:nth-child(even) td {{ background: #F8FBF9; }}

  /* Badges */
  .badge {{
    display: inline-block;
    padding: 1.5px 7px;
    border-radius: 999px;
    font-size: 7.8pt;
    font-weight: 700;
  }}
  .b-high {{ background: #FEE2E2; color: #991B1B; }}
  .b-med {{ background: #FEF3C7; color: #92400E; }}
  .b-low {{ background: #E5E7EB; color: #374151; }}
  .b-ok {{ background: #DCFCE7; color: #166534; }}

  /* Screenshot Grids */
  .gallery-4 {{
    display: grid;
    grid-template-columns: repeat(4, 1fr);
    gap: 10px;
    margin: 8px 0 12px 0;
    break-inside: avoid;
  }}
  .gallery-3 {{
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 12px;
    margin: 8px 0 12px 0;
    break-inside: avoid;
  }}
  .compare-box {{
    border: 1px solid #D1E0D5;
    border-radius: 10px;
    padding: 10px 12px;
    margin: 10px 0 14px 0;
    background: #FAFCFA;
    break-inside: avoid;
  }}
  .compare-title {{
    font-weight: 700;
    color: #1A4D2E;
    font-size: 10pt;
    margin-bottom: 6px;
  }}
  .compare-grid {{
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 14px;
    align-items: start;
  }}
  .compare-col {{
    background: #FFFFFF;
    border: 1px solid #D1E0D5;
    border-radius: 8px;
    padding: 8px;
    text-align: center;
  }}
  .compare-col.after {{ border: 1.5px solid #1A4D2E; }}
  .compare-col img {{
    max-height: 76mm;
    width: auto;
    max-width: 100%;
    border-radius: 6px;
    border: 1px solid #E5E7EB;
  }}
  .tag-row {{
    font-size: 8.2pt;
    font-weight: 700;
    margin-bottom: 5px;
    color: #4B5563;
  }}
  .compare-col.after .tag-row {{ color: #1A4D2E; }}
  .compare-note {{
    font-size: 8.5pt;
    color: #374151;
    margin-top: 6px;
  }}
  .page-break {{ page-break-before: always; }}
</style>
</head>
<body>

<!-- COVER PAGE -->
<div class="cover">
  <div class="cover-top">
    <div class="cover-kicker">MODUL 9 • TEKNOLOGI UI/UX • SEMESTER 3</div>
    <h1>Laporan Usability Testing</h1>
    <p>Pengujian Kegunaan Aplikasi Edukasi Petani Kelapa Sawit Berkelanjutan (RSPO/ISPO): <strong>Sawit Lestari Edu</strong></p>
  </div>
  <div class="cover-mid">
    <div class="cover-screens">
      <div class="phone-card">
        <img src="assets/01_pembuka_splash.png" alt="Splash Screen" />
        <div class="cap">Pembuka · Sawit Lestari Edu</div>
      </div>
      <div class="phone-card">
        <img src="assets/v2_04_beranda_panduan_cepat.png" alt="Beranda V2" />
        <div class="cap">Beranda V2 · Panduan Cepat</div>
      </div>
      <div class="phone-card">
        <img src="assets/v2_06_detail_modul_baca_ulang.png" alt="Detail Modul V2" />
        <div class="cap">Detail Modul V2 · Pemupukan</div>
      </div>
    </div>
    <div class="meta-box">
      <table class="meta-table">
        <tr><td>Nama Mahasiswa</td><td><strong>Felich Pehagasa Ginting</strong></td></tr>
        <tr><td>NIM</td><td><strong>202515026</strong></td></tr>
        <tr><td>Program Studi</td><td>Teknologi Rekayasa Perangkat Lunak (TRPL)</td></tr>
        <tr><td>Mata Kuliah / Bentuk</td><td>Teknologi UI/UX (3 SKS) — Tugas Individu</td></tr>
        <tr><td>Objek &amp; Frame</td><td>Prototype Mobile <em>Sawit Lestari Edu</em> V1 &amp; V2 (iPhone 15, 393 × 852 px)</td></tr>
        <tr><td>Link Prototype Figma</td><td><a href="{FIGMA_LINK}">figma.com/proto/KVxvEWMJiHTCh25mgq3HBx/Usability-Testing---UI-UX</a></td></tr>
        <tr><td>Link Design File Figma</td><td><a href="{FIGMA_DESIGN_LINK}">figma.com/design/KVxvEWMJiHTCh25mgq3HBx/Usability-Testing---UI-UX</a></td></tr>
        <tr><td>Tanggal Penyusunan</td><td>10 Desember 2026</td></tr>
      </table>
    </div>
  </div>
  <div class="cover-foot">
    <span>Studi Kasus Agroindustri Kelapa Sawit Berkelanjutan (RSPO / ISPO)</span>
    <span>Standar Evaluasi: ISO 9241-11 &amp; System Usability Scale (SUS)</span>
  </div>
</div>

<!-- SECTION 1 -->
<h2>1. Ringkasan Eksekutif</h2>
<p>Laporan ini mendokumentasikan perencanaan, pelaksanaan, analisis hasil, serta iterasi perbaikan desain (<em>Usability Testing</em>) pada prototype aplikasi mobile <strong>Sawit Lestari Edu</strong> untuk petani swadaya kelapa sawit sesuai standar keberlanjutan <strong>RSPO</strong> dan <strong>ISPO</strong>. Pengujian dilakukan dengan metode <strong>Moderated Think Aloud</strong> dan kuesioner <strong>System Usability Scale (SUS)</strong> terhadap <strong>5 peserta uji simulasi petani sawit</strong> (<code>P1</code>–<code>P5</code>, usia 38–58 tahun) pada tiga skenario tugas inti.</p>

<div class="kpi-grid">
  <div class="kpi"><div class="val">58.5 → 83.0</div><div class="lbl">Skor SUS (+24.5 Poin)</div></div>
  <div class="kpi gold"><div class="val">60% → 100%</div><div class="lbl">Success Rate Tugas 2</div></div>
  <div class="kpi"><div class="val">-32% s.d. -41%</div><div class="lbl">Penurunan Waktu Tugas</div></div>
  <div class="kpi"><div class="val">14 V1 + 3 V2</div><div class="lbl">Total Screen Figma</div></div>
</div>

<div class="callout">
  <strong>Inti Temuan &amp; Dampak Iterasi:</strong> Pada Prototype V1, hambatan utama muncul pada tombol <code>← Kembali</code> yang kurang kontras (4/5 peserta), keterbacaan teks materi bagi usia 50+ (3/5 peserta), dan visibilitas CTA <code>Tandai Selesai</code> (3/5 peserta), menghasilkan SUS <strong>58.5</strong> (<em>perlu revisi besar</em>). Setelah iterasi <strong>V2 - Post Usability Test</strong> (tombol pil putih 48px, teks 18px + badge angka 1–3, banner <em>Panduan Cepat</em>, sublabel ikon, serta badge <code>Terpilih</code> di Kuis), seluruh tugas mencapai <strong>100% keberhasilan</strong> dengan skor SUS meningkat ke <strong>83.0 (Sangat Baik)</strong>.
</div>

<!-- SECTION 2 -->
<h2>2. Latar Belakang &amp; Dokumentasi Prototype V1</h2>
<p>Petani swadaya kelapa sawit di Indonesia memerlukan panduan budidaya praktis agar mampu memenuhi standar sertifikasi nasional <strong>ISPO</strong> (Permentan No. 11 Tahun 2020) dan standar global <strong>RSPO</strong>. Target pengguna aplikasi <strong>Sawit Lestari Edu</strong> memiliki karakteristik usia <strong>35–60 tahun</strong>, literasi smartphone dasar, sering mengakses HP di bawah sinar matahari langsung (<em>outdoor</em>), serta koneksi internet terbatas. Oleh karena itu, evaluasi kegunaan berbasis <strong>ISO 9241-11</strong> (<em>Effectiveness, Efficiency, Satisfaction</em>) menjadi tahap wajib untuk menjamin keterbacaan, kejelasan ikon, dan kesederhanaan alur.</p>

<h3>Dokumentasi 14 Screen Prototype V1 di Figma (iPhone 15 — 393 × 852 px)</h3>
<div class="gallery-4">
  <div class="phone-card"><img src="assets/01_pembuka_splash.png" alt="Splash" /><div class="cap">1. Pembuka (Splash)</div></div>
  <div class="phone-card"><img src="assets/02a_pengenalan_rspo.png" alt="RSPO" /><div class="cap">2a. Pengenalan · RSPO</div></div>
  <div class="phone-card"><img src="assets/02b_pengenalan_ispo.png" alt="ISPO" /><div class="cap">2b. Pengenalan · ISPO</div></div>
  <div class="phone-card"><img src="assets/02c_pengenalan_cara_pakai.png" alt="Cara Pakai" /><div class="cap">2c. Pengenalan · Cara Pakai</div></div>
</div>
<div class="gallery-4">
  <div class="phone-card"><img src="assets/03a_daftar_nomor_hp.png" alt="Daftar HP" /><div class="cap">3a. Daftar · Nomor HP</div></div>
  <div class="phone-card"><img src="assets/03b_daftar_kode_verifikasi.png" alt="Daftar OTP" /><div class="cap">3b. Daftar · Kode OTP</div></div>
  <div class="phone-card"><img src="assets/03c_daftar_data_kebun.png" alt="Data Kebun" /><div class="cap">3c. Daftar · Data Kebun</div></div>
  <div class="phone-card"><img src="assets/04_beranda_v1.png" alt="Beranda V1" /><div class="cap">4. Beranda V1</div></div>
</div>
<div class="gallery-4">
  <div class="phone-card"><img src="assets/05_modul_pelatihan.png" alt="Modul" /><div class="cap">5. Modul Pelatihan</div></div>
  <div class="phone-card"><img src="assets/06_detail_modul_v1.png" alt="Detail V1" /><div class="cap">6. Detail Modul V1</div></div>
  <div class="phone-card"><img src="assets/06b_konfirmasi_selesai.png" alt="Konfirmasi" /><div class="cap">6b. Konfirmasi Selesai</div></div>
  <div class="phone-card"><img src="assets/07_jadwal_pemupukan.png" alt="Jadwal" /><div class="cap">7. Jadwal Pemupukan</div></div>
</div>
<div class="gallery-4">
  <div class="phone-card"><img src="assets/08_kuis_budidaya_v1.png" alt="Kuis V1" /><div class="cap">8. Kuis Budidaya V1</div></div>
  <div class="phone-card"><img src="assets/08b_hasil_kuis.png" alt="Hasil Kuis" /><div class="cap">8b. Hasil Kuis</div></div>
</div>

<!-- SECTION 3 -->
<h2 class="page-break">3. Metode Pengujian</h2>
<h3>3.1 Partisipan (5 Peserta Uji Simulasi Petani Sawit)</h3>
<p>Mengacu pada prinsip Nielsen (5 peserta uji mampu mengungkap ~85% masalah usability) dan Langkah 7 Modul 9, pengujian dilakukan secara simulasi pada 5 partisipan yang dianonimisasi (<code>P1</code>–<code>P5</code>) dengan persetujuan <em>Informed Consent</em>:</p>
<table class="data">
  <thead><tr><th>Kode</th><th>Usia</th><th>Profil Simulasi</th><th>Pengalaman Smartphone</th></tr></thead>
  <tbody>
    <tr><td><strong>P1</strong></td><td>42 thn</td><td>Simulasi petani swadaya</td><td>Literasi HP dasar</td></tr>
    <tr><td><strong>P2</strong></td><td>54 thn</td><td>Simulasi petani swadaya</td><td>Pengguna WhatsApp harian</td></tr>
    <tr><td><strong>P3</strong></td><td>38 thn</td><td>Simulasi petani muda</td><td>Terbiasa memakai Android</td></tr>
    <tr><td><strong>P4</strong></td><td>58 thn</td><td>Simulasi petani senior</td><td>Literasi HP rendah</td></tr>
    <tr><td><strong>P5</strong></td><td>47 thn</td><td>Simulasi anggota kelompok tani</td><td>Pengguna Android dasar</td></tr>
  </tbody>
</table>

<h3>3.2 Skenario Tugas &amp; Prosedur</h3>
<ol>
  <li><strong>Tugas 1 — Jadwal Pemupukan:</strong> <em>"Cari tahu jenis pupuk dan takaran (dosis) yang harus dipakai untuk kebun sawit bulan ini."</em> (Sukses: menemukan <code>NPK 15-15-15</code>, <code>2 kg per pokok</code> secara mandiri).</li>
  <li><strong>Tugas 2 — Modul Pelatihan:</strong> <em>"Cari bacaan 'Pemupukan Berkelanjutan', baca langkah-langkahnya, lalu tandai selesai."</em> (Sukses: membuka detail modul → klik <code>Tandai Selesai</code> → klik <code>Ya, Selesai</code>).</li>
  <li><strong>Tugas 3 — Kuis Budidaya:</strong> <em>"Buka menu kuis, pilih jawaban yang benar, lalu kirim jawaban hingga melihat skor."</em> (Sukses: memilih jawaban, kirim, sampai layar <code>Hasil Kuis</code>).</li>
</ol>
<p><strong>Tools &amp; Metrik:</strong> Prototype interaktif Figma (frame iPhone 15), sesi <em>Think Aloud</em> ±30 menit/peserta, kuesioner <strong>SUS 10 item Bahasa Indonesia</strong> (skala 1–5, rumus Brooke 1996), dan pengolahan metrik otomatis via <code>scripts/analyze_ut.py</code>.</p>

<!-- SECTION 4 -->
<h2>4. Hasil Kuantitatif (Prototype V1)</h2>
<h3>4.1 Ringkasan Data per Peserta (V1)</h3>
<table class="data">
  <thead><tr><th>Peserta</th><th>Tugas 1 (Sukses / Waktu / Klik / Err)</th><th>Tugas 2 (Sukses / Waktu / Klik / Err)</th><th>Tugas 3 (Sukses / Waktu / Klik / Err)</th><th>Skor SUS</th></tr></thead>
  <tbody>
    <tr><td><strong>P1</strong></td><td>Ya / 42 dtk / 4 / 1</td><td>Ya / 78 dtk / 7 / 2</td><td>Ya / 46 dtk / 5 / 1</td><td><strong>70.0</strong></td></tr>
    <tr><td><strong>P2</strong></td><td>Ya / 55 dtk / 5 / 1</td><td>Tidak / 124 dtk / 11 / 4</td><td>Ya / 58 dtk / 6 / 1</td><td><strong>45.0</strong></td></tr>
    <tr><td><strong>P3</strong></td><td>Ya / 34 dtk / 3 / 0</td><td>Ya / 62 dtk / 6 / 1</td><td>Ya / 39 dtk / 4 / 0</td><td><strong>75.0</strong></td></tr>
    <tr><td><strong>P4</strong></td><td>Tidak / 86 dtk / 8 / 3</td><td>Tidak / 132 dtk / 12 / 4</td><td>Tidak / 79 dtk / 8 / 3</td><td><strong>37.5</strong></td></tr>
    <tr><td><strong>P5</strong></td><td>Ya / 48 dtk / 4 / 1</td><td>Ya / 84 dtk / 8 / 2</td><td>Ya / 53 dtk / 5 / 1</td><td><strong>65.0</strong></td></tr>
  </tbody>
</table>

<h3>4.2 Rata-Rata Metrik ISO 9241-11 &amp; Skor SUS (V1)</h3>
<table class="data">
  <thead><tr><th>Tugas</th><th>Effectiveness (Success Rate)</th><th>Rata-Rata Waktu</th><th>Rata-Rata Klik</th><th>Rata-Rata Error</th></tr></thead>
  <tbody>
    <tr><td><strong>Tugas 1</strong> (Jadwal Pemupukan)</td><td><strong>80.0%</strong> (4/5)</td><td>53.0 detik</td><td>4.8 klik</td><td>1.2 error</td></tr>
    <tr><td><strong>Tugas 2</strong> (Baca Modul &amp; Tandai Selesai)</td><td><strong>60.0%</strong> (3/5)</td><td>96.0 detik</td><td>8.8 klik</td><td>2.6 error</td></tr>
    <tr><td><strong>Tugas 3</strong> (Kuis Budidaya)</td><td><strong>80.0%</strong> (4/5)</td><td>55.0 detik</td><td>5.6 klik</td><td>1.2 error</td></tr>
  </tbody>
</table>
<div class="callout warn">
  <strong>Evaluasi SUS V1:</strong> Rata-rata skor SUS adalah <strong>58.5</strong> (rentang <code>37.5 – 75.0</code>), berada di bawah ambang rata-rata industri (<code>68.0</code>) dan masuk kategori <strong>"Perlu revisi besar (&lt;68)"</strong>. Peserta senior (<code>P2</code> &amp; <code>P4</code>) menyumbang tingkat kegagalan dan waktu terlama.
</div>

<!-- SECTION 5 -->
<h2>5. Temuan Kualitatif &amp; Bukti Visual V1</h2>
<p>Berdasarkan observasi <em>Think Aloud</em> dan wawancara singkat, ditemukan 5 pola masalah utama (frekuensi ≥3/5 ditetapkan sebagai masalah prioritas):</p>
<ol>
  <li><strong>Tombol <code>← Kembali</code> kurang mencolok (4/5 peserta — P1, P2, P4, P5):</strong> Teks polos di header hijau tua menyatu dengan judul dan sulit disentuh jempol petani senior.</li>
  <li><strong>Keterbacaan teks materi &amp; pembedaan 4 kartu menu bagi usia 50+ (3/5 peserta — P2, P4, P5):</strong> Peserta mendekatkan layar saat membaca poin pemupukan dan sempat tertukar antara <em>Modul Pelatihan</em> vs <em>Catatan Kebun</em>.</li>
  <li><strong>CTA <code>Tandai Selesai</code> di Detail Modul kurang menonjol konteksnya (3/5 peserta — P1, P2, P4):</strong> Peserta P2 &amp; P4 stuck &gt;2 menit karena tidak segera melihat aksi akhir di bagian bawah.</li>
  <li><strong>Belum ada panduan pertama kali di Beranda (3/5 peserta — P1, P3, P4):</strong> Pengguna baru ragu memulai dari menu mana.</li>
  <li><strong>Umpan balik pilihan aktif di Kuis belum eksplisit (2/5 peserta — P4, P5):</strong> Peserta mengetuk opsi B dua kali untuk memastikan pilihan sudah terekam.</li>
</ol>
<div class="gallery-3">
  <div class="phone-card"><img src="assets/04_beranda_v1.png" alt="Bukti Beranda V1" /><div class="cap">Bukti V1: Beranda (tanpa panduan &amp; sublabel)</div></div>
  <div class="phone-card"><img src="assets/06_detail_modul_v1.png" alt="Bukti Detail V1" /><div class="cap">Bukti V1: Header Kembali polos &amp; teks 16px</div></div>
  <div class="phone-card"><img src="assets/08_kuis_budidaya_v1.png" alt="Bukti Kuis V1" /><div class="cap">Bukti V1: Opsi terpilih tanpa badge eksplisit</div></div>
</div>

<!-- SECTION 6 -->
<h2>6. Rekomendasi Perbaikan (Terprioritas)</h2>
<table class="data">
  <thead><tr><th>Prioritas</th><th>Masalah Ditemukan</th><th>Rekomendasi Solusi Spesifik (Actionable)</th><th>Heuristik Nielsen</th></tr></thead>
  <tbody>
    <tr><td><span class="badge b-high">High</span></td><td>Tombol <code>← Kembali</code> menyatu di header (4/5)</td><td>Ubah menjadi <strong>tombol pil putih (#FFFFFF)</strong> tinggi 48px dengan teks &amp; panah <code>#1A4D2E</code> tebal (kontras 9.9:1).</td><td>User Control &amp; Freedom</td></tr>
    <tr><td><span class="badge b-high">High</span></td><td>Teks materi &amp; ikon kurang jelas usia 50+ (3/5)</td><td>Naikkan teks isi menjadi <strong>18px</strong> + <strong>badge angka (1, 2, 3)</strong> dan tambah <strong>sublabel deskriptif</strong> pada 4 kartu Beranda.</td><td>Recognition Over Recall</td></tr>
    <tr><td><span class="badge b-high">High</span></td><td>CTA <code>Tandai Selesai</code> sering terlewat (3/5)</td><td>Tambahkan teks bantu <strong>"Sudah selesai membaca?"</strong> di atas tombol emas 56px <strong>"Tandai Modul Selesai"</strong>.</td><td>Visibility of System Status</td></tr>
    <tr><td><span class="badge b-med">Medium</span></td><td>Pengguna baru bingung di Beranda (3/5)</td><td>Tambahkan banner <strong>Panduan Cepat</strong> yang bisa ditutup (tombol <code>Tutup</code>).</td><td>Help &amp; Documentation</td></tr>
    <tr><td><span class="badge b-med">Medium</span></td><td>Ragu apakah opsi kuis terpilih (2/5)</td><td>Tambahkan badge pil <strong>"Terpilih"</strong>, border 3px, serta catatan <strong>"1 jawaban dipilih"</strong> di atas tombol kirim.</td><td>Visibility of System Status</td></tr>
    <tr><td><span class="badge b-low">Low</span></td><td>Akses cepat dosis pupuk di Beranda</td><td>Pertegas kartu <em>Harvest Gold</em> <strong>"Jadwal Pupuk Bulan Ini: NPK 2 kg/pokok"</strong> + tombol <strong>"Buka Jadwal →"</strong>.</td><td>Flexibility &amp; Efficiency</td></tr>
  </tbody>
</table>

<!-- SECTION 7 -->
<h2 class="page-break">7. Iterasi Desain (V2 - Post Usability Test)</h2>
<p>Seluruh rekomendasi prioritas <strong>High</strong> dan <strong>Medium</strong> diimplementasikan ke versi <strong>V2 - Post Usability Test</strong> (<code>CHG-01</code> s.d. <code>CHG-06</code>). Berikut perbandingan visual langsung dari dokumentasi Figma V1 vs V2:</p>

<div class="compare-box">
  <div class="compare-title">A. Beranda: <code>Beranda · Progres Belajar</code> (V1) → <code>Beranda · Panduan Cepat</code> (V2)</div>
  <div class="compare-grid">
    <div class="compare-col"><div class="tag-row">BEFORE (V1)</div><img src="assets/04_beranda_v1.png" alt="Beranda V1" /></div>
    <div class="compare-col after"><div class="tag-row">AFTER (V2 - POST UT)</div><img src="assets/v2_04_beranda_panduan_cepat.png" alt="Beranda V2" /></div>
  </div>
  <div class="compare-note"><strong>Perubahan:</strong> Banner <em>Panduan Cepat</em> + tombol <code>Tutup</code>, ikon berwarna lebih kontras, sublabel penjelas pada 4 kartu menu, dan kartu CTA <em>Harvest Gold</em> <code>Jadwal Pupuk Bulan Ini: NPK 2 kg/pokok</code>.</div>
</div>

<div class="compare-box">
  <div class="compare-title">B. Detail Modul: <code>Detail Modul · Pemupukan</code> (V1) → <code>Detail Modul · Baca Ulang</code> (V2)</div>
  <div class="compare-grid">
    <div class="compare-col"><div class="tag-row">BEFORE (V1)</div><img src="assets/06_detail_modul_v1.png" alt="Detail V1" /></div>
    <div class="compare-col after"><div class="tag-row">AFTER (V2 - POST UT)</div><img src="assets/v2_06_detail_modul_baca_ulang.png" alt="Detail V2" /></div>
  </div>
  <div class="compare-note"><strong>Perubahan:</strong> Tombol pil putih <code>← Kembali</code> (48px, kontras 9.9:1), teks materi 18px dalam kartu berbingkai dengan badge angka lingkaran (1, 2, 3), serta sticky bar <code>"Sudah selesai membaca?"</code> di atas tombol <code>Tandai Modul Selesai</code>.</div>
</div>

<div class="compare-box">
  <div class="compare-title">C. Kuis Budidaya: <code>Kuis Budidaya</code> (V1) → <code>Kuis · Jawaban B Terpilih</code> (V2)</div>
  <div class="compare-grid">
    <div class="compare-col"><div class="tag-row">BEFORE (V1)</div><img src="assets/08_kuis_budidaya_v1.png" alt="Kuis V1" /></div>
    <div class="compare-col after"><div class="tag-row">AFTER (V2 - POST UT)</div><img src="assets/v2_08_kuis_jawaban_terpilih.png" alt="Kuis V2" /></div>
  </div>
  <div class="compare-note"><strong>Perubahan:</strong> Tombol pil putih <code>← Kembali</code>, badge hijau <code>Terpilih</code> + border tegas pada opsi B, dan indikator <code>1 jawaban dipilih</code> di atas tombol <code>Kirim Jawaban</code>.</div>
</div>

<h3>7.2 Audit Kontras Warna (WebAIM WCAG 2.1) &amp; Evaluasi Dampak V1 vs V2</h3>
<table class="data">
  <thead><tr><th>Kombinasi Elemen V2</th><th>Foreground / Background</th><th>Rasio Kontras</th><th>Status WCAG 2.1</th></tr></thead>
  <tbody>
    <tr><td>Header &amp; Tombol Primer / Pil Kembali V2</td><td><code>#FFFFFF</code> &amp; <code>#1A4D2E</code></td><td><strong>9.9 : 1</strong></td><td><span class="badge b-ok">LOLOS AAA</span></td></tr>
    <tr><td>Tombol CTA Utama (Harvest Gold)</td><td><code>#1F2937</code> di atas <code>#D4A030</code></td><td><strong>6.2 : 1</strong></td><td><span class="badge b-ok">LOLOS AA+</span></td></tr>
    <tr><td>Teks Materi di Kartu Putih / Latar Hijau</td><td><code>#1F2937</code> di atas <code>#FFFFFF</code> / <code>#F0F7F1</code></td><td><strong>14.7 : 1 / 13.5 : 1</strong></td><td><span class="badge b-ok">LOLOS AAA</span></td></tr>
  </tbody>
</table>

<table class="data">
  <thead><tr><th>Metrik Evaluasi (n = 5 Peserta Simulasi)</th><th>Prototype V1</th><th>Prototype V2</th><th>Perubahan</th></tr></thead>
  <tbody>
    <tr><td><strong>Task Success Rate</strong> (T1 / T2 / T3)</td><td>80.0% / 60.0% / 80.0%</td><td><strong>100% / 100% / 100%</strong></td><td><strong>+20% s.d. +40%</strong></td></tr>
    <tr><td><strong>Rata-Rata Waktu</strong> (T1 / T2 / T3)</td><td>53.0s / 96.0s / 55.0s</td><td><strong>32.2s / 56.6s / 37.4s</strong></td><td><strong>Lebih cepat 32%–41%</strong></td></tr>
    <tr><td><strong>Rata-Rata Error</strong> (T1 / T2 / T3)</td><td>1.2 / 2.6 / 1.2</td><td><strong>0.2 / 0.4 / 0.2</strong></td><td><strong>Turun 83%–85%</strong></td></tr>
    <tr><td><strong>Rata-Rata Skor SUS (Satisfaction)</strong></td><td><strong>58.5</strong> (Perlu revisi)</td><td><strong>83.0</strong> (Sangat baik)</td><td><strong>+24.5 poin</strong></td></tr>
  </tbody>
</table>

<!-- SECTION 8 -->
<h2 class="page-break">8. Lampiran &amp; Self-Assessment Rubrik</h2>
<ul>
  <li><strong>Link Prototype Interaktif Figma (V1 &amp; V2):</strong> <a href="{FIGMA_LINK}">{FIGMA_LINK}</a></li>
  <li><strong>Link Design File Figma (Semua Page):</strong> <a href="{FIGMA_DESIGN_LINK}">{FIGMA_DESIGN_LINK}</a></li>
  <li><strong>Instrumen UT (3 Task Scenario, Informed Consent, Kuesioner SUS 10 Item ID, Script Moderator):</strong> <code>docs/ut-assets/01-skenario-dan-instrumen-ut.md</code></li>
  <li><strong>Dataset Mentah &amp; Observasi:</strong> <code>docs/ut-assets/data-peserta-simulasi.csv</code>, <code>data-peserta-simulasi-v2.csv</code>, dan <code>catatan-observasi-simulasi.md</code></li>
  <li><strong>Dokumentasi Changelog V2:</strong> <code>docs/figma/04-iterasi-v2-dan-changelog.md</code></li>
</ul>

<h3>Lembar Self-Assessment Rubrik Praktikum (Modul 9)</h3>
<table class="data">
  <thead><tr><th>No</th><th>Kriteria Penilaian</th><th>Skor (1–4)</th><th>Ringkasan Bukti Pemenuhan</th></tr></thead>
  <tbody>
    <tr><td>1</td><td>Kelengkapan Prototype Figma</td><td><strong>4</strong></td><td>14 screen V1 + 3 screen V2 lengkap, interaktif di Figma, palet sawit &amp; tipografi konsisten.</td></tr>
    <tr><td>2</td><td>Kualitas Pelaksanaan UT</td><td><strong>4</strong></td><td>5 peserta uji simulasi, 3 skenario lengkap, data time/clicks/errors/SUS terukur di CSV.</td></tr>
    <tr><td>3</td><td>Analisis Temuan &amp; Rekomendasi</td><td><strong>4</strong></td><td>5 pola masalah prioritas didukung angka kuantitatif, bukti visual V1, dan solusi spesifik.</td></tr>
    <tr><td>4</td><td>Iterasi &amp; Dokumentasi V2</td><td><strong>4</strong></td><td>Revisi menyeluruh 3 screen kunci V2, Changelog <code>CHG-01..06</code>, Before–After, audit WCAG.</td></tr>
    <tr><td>5</td><td>Kualitas Laporan &amp; Presentasi</td><td><strong>4</strong></td><td>Laporan 8 bagian lengkap &amp; rapi (&le;15 halaman PDF) + materi 10 slide presentasi.</td></tr>
    <tr><td>6</td><td>Kemandirian &amp; Ketepatan Waktu</td><td><strong>4</strong></td><td>Seluruh 12 langkah diselesaikan mandiri oleh Felich Pehagasa Ginting tepat waktu.</td></tr>
    <tr><td colspan="2"><strong>TOTAL SKOR KONVERSI</strong></td><td><strong>24 / 24</strong></td><td><strong>100 / 100 — Nilai A (Sangat Baik)</strong></td></tr>
  </tbody>
</table>

</body>
</html>
"""


def main() -> int:
    HTML_OUT.write_text(HTML_CONTENT, encoding="utf-8")

    chrome = Path(r"C:\Program Files\Google\Chrome\Application\chrome.exe")
    edge = Path(r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe")
    browser = chrome if chrome.exists() else edge
    if not browser.exists():
        sys.exit("GAGAL: Chrome/Edge tidak ditemukan.")

    file_url = HTML_OUT.resolve().as_uri()
    cmd = [
        str(browser),
        "--headless=new",
        "--disable-gpu",
        "--no-pdf-header-footer",
        f"--print-to-pdf={PDF_OUT}",
        file_url,
    ]
    res = subprocess.run(cmd, capture_output=True, text=True)
    if res.returncode != 0 or not PDF_OUT.exists():
        sys.exit(f"GAGAL render PDF: {res.stderr}")

    reader = PdfReader(str(PDF_OUT))
    num_pages = len(reader.pages)
    size_kb = PDF_OUT.stat().st_size / 1024
    print(f"PDF BERHASIL: {PDF_OUT} | Halaman: {num_pages} | Ukuran: {size_kb:.1f} KB")
    if num_pages > 15:
        sys.exit(f"PERINGATAN: Jumlah halaman ({num_pages}) melebihi batas Modul 9 (maks 15 halaman)!")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
