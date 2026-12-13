"""Build a clean 1-page A4 Self-Assessment Rubric PDF (Item 5)."""
from __future__ import annotations

import subprocess
import sys
from pathlib import Path
from pypdf import PdfReader

ROOT = Path(__file__).resolve().parent
HTML_OUT = ROOT / "self-assessment-rubrik.html"
PDF_OUT = ROOT / "05_Lembar_Self_Assessment_Rubrik_202515026.pdf"

HTML_CONTENT = """<!DOCTYPE html>
<html lang="id">
<head>
<meta charset="utf-8" />
<title>Lembar Self-Assessment Rubrik — 202515026</title>
<style>
  @page { size: A4; margin: 15mm; }
  * { box-sizing: border-box; }
  body {
    font-family: "Segoe UI", "Roboto", Arial, sans-serif;
    color: #1F2937;
    font-size: 9.8pt;
    line-height: 1.45;
    margin: 0;
  }
  .banner {
    background: #1A4D2E;
    color: #FFFFFF;
    padding: 16px 20px;
    border-radius: 10px;
    margin-bottom: 14px;
  }
  .banner .tag {
    display: inline-block;
    background: #D4A030;
    color: #1F2937;
    font-size: 8pt;
    font-weight: 700;
    padding: 2px 10px;
    border-radius: 999px;
    margin-bottom: 6px;
  }
  .banner h1 { margin: 0 0 4px 0; font-size: 16pt; }
  .banner p { margin: 0; font-size: 9.5pt; color: #E6F2E9; }

  .meta {
    width: 100%;
    border-collapse: collapse;
    margin-bottom: 14px;
    background: #F0F7F1;
    border: 1px solid #D1E0D5;
    border-radius: 8px;
  }
  .meta td { padding: 5px 10px; font-size: 9.2pt; }
  .meta td:nth-child(odd) { font-weight: 700; color: #1A4D2E; width: 140px; }

  table.rubrik {
    width: 100%;
    border-collapse: collapse;
    font-size: 9pt;
    margin-bottom: 14px;
  }
  table.rubrik th {
    background: #1A4D2E;
    color: #FFFFFF;
    padding: 7px 8px;
    text-align: left;
  }
  table.rubrik td {
    border: 1px solid #D1E0D5;
    padding: 7px 8px;
    vertical-align: top;
  }
  table.rubrik tr:nth-child(even) td { background: #F8FBF9; }
  .skor-cell { text-align: center; font-weight: 800; font-size: 11pt; color: #1A4D2E; width: 65px; }

  .summary-box {
    display: flex;
    justify-content: space-between;
    align-items: center;
    background: #DCFCE7;
    border: 1.5px solid #1A4D2E;
    border-radius: 8px;
    padding: 12px 16px;
    margin-bottom: 18px;
  }
  .summary-box .big { font-size: 16pt; font-weight: 800; color: #1A4D2E; }
  .scale {
    background: #FFFBEB;
    border-left: 4px solid #D4A030;
    padding: 9px 12px;
    font-size: 8.6pt;
    margin-bottom: 18px;
  }
  .sign {
    display: flex;
    justify-content: flex-end;
    margin-top: 10px;
    font-size: 9.5pt;
  }
  .sign-box { text-align: center; width: 230px; }
  .sign-space { height: 42px; }
</style>
</head>
<body>
  <div class="banner">
    <div class="tag">MODUL 9 • TEKNOLOGI UI/UX • FORMAT PENGUMPULAN NO. 5</div>
    <h1>Lembar Self-Assessment Rubrik Praktikum</h1>
    <p>Usability Testing Prototype Aplikasi Edukasi Petani Sawit Berkelanjutan (Sawit Lestari Edu)</p>
  </div>

  <table class="meta">
    <tr>
      <td>Nama Mahasiswa</td><td><strong>Felich Pehagasa Ginting</strong></td>
      <td>NIM</td><td><strong>202515026</strong></td>
    </tr>
    <tr>
      <td>Program Studi</td><td>Teknologi Rekayasa Perangkat Lunak</td>
      <td>Bentuk Tugas</td><td>Tugas Individu (Semester 3)</td>
    </tr>
    <tr>
      <td>Tanggal Pengisian</td><td>10 Desember 2026</td>
      <td>Objek Uji</td><td>Figma Prototype V1 &amp; V2 (iPhone 15)</td>
    </tr>
  </table>

  <table class="rubrik">
    <thead>
      <tr>
        <th style="width:28px;">No</th>
        <th style="width:155px;">Kriteria Penilaian</th>
        <th style="width:65px; text-align:center;">Skor (1–4)</th>
        <th>Deskripsi Rubrik Skor 4 &amp; Bukti Pemenuhan Mandiri</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td>1</td>
        <td><strong>Kelengkapan Prototype Figma</strong></td>
        <td class="skor-cell">4</td>
        <td>Semua screen lengkap (14 screen V1 + 3 screen V2), interaktif, 4 page Figma (<em>Wireframe, UI Design, Prototype, Usability Test Assets</em>), palet sawit &amp; font konsisten, ada hover state &amp; tombol kembali anti dead-end.</td>
      </tr>
      <tr>
        <td>2</td>
        <td><strong>Kualitas Pelaksanaan Usability Testing</strong></td>
        <td class="skor-cell">4</td>
        <td>5 peserta uji simulasi (<code>P1</code>–<code>P5</code>, rentang usia 38–58 thn), 3 skenario tugas bahasa petani lengkap, seluruh data kuantitatif (<em>success, time, clicks, errors, SUS</em>) tercatat sistematis di CSV &amp; diolah dengan script analisis.</td>
      </tr>
      <tr>
        <td>3</td>
        <td><strong>Analisis Temuan &amp; Rekomendasi</strong></td>
        <td class="skor-cell">4</td>
        <td>Identifikasi 5 masalah prioritas (frekuensi ≥3/5 = High) didukung data kuantitatif (SUS V1 = 58.5, T2 = 60%), kutipan <em>Think Aloud</em>, bukti visual PNG V1, dan rekomendasi spesifik berbasis 10 Heuristik Nielsen.</td>
      </tr>
      <tr>
        <td>4</td>
        <td><strong>Iterasi &amp; Dokumentasi Perbaikan V2</strong></td>
        <td class="skor-cell">4</td>
        <td>Iterasi menyeluruh pada 3 layar kunci (<em>Beranda, Detail Modul, Kuis Budidaya</em>) menjadi V2, dilengkapi Changelog <code>CHG-01..06</code>, perbandingan Before–After visual, audit kontras WebAIM WCAG AA/AAA, dan re-test SUS naik ke 83.0.</td>
      </tr>
      <tr>
        <td>5</td>
        <td><strong>Kualitas Laporan &amp; Presentasi</strong></td>
        <td class="skor-cell">4</td>
        <td>Laporan PDF 8 bagian lengkap &amp; rapi (10 halaman, memenuhi batas ≤15 halaman) beserta dokumentasi 17 screenshot, ditambah Slide Presentasi PDF 10 halaman yang siap dipresentasikan dalam 10 menit.</td>
      </tr>
      <tr>
        <td>6</td>
        <td><strong>Kerja Sama Tim / Kemandirian &amp; Ketepatan Waktu</strong></td>
        <td class="skor-cell">4</td>
        <td>Seluruh 12 langkah praktikum dikerjakan secara mandiri, sistematis, dan selesai tepat waktu oleh Felich Pehagasa Ginting.</td>
      </tr>
    </tbody>
  </table>

  <div class="summary-box">
    <div>
      <div style="font-weight:700; color:#1A4D2E; font-size:10.5pt;">HASIL PENILAIAN MANDIRI (SELF-ASSESSMENT)</div>
      <div style="font-size:9pt; color:#166534;">Rumus Konversi Modul 9: (Skor Total / 24) × 100 = (24 / 24) × 100</div>
    </div>
    <div style="text-align:right;">
      <div class="big">24 / 24 &nbsp;|&nbsp; 100 (Nilai A)</div>
      <div style="font-size:8.5pt; font-weight:700; color:#166534;">Sangat Baik — Di atas standar</div>
    </div>
  </div>

  <div class="scale">
    <strong>Skala Konversi Nilai Akhir Modul 9:</strong> 22–24 (92–100): <strong>A - Sangat Baik</strong> • 19–21 (79–91): B - Baik • 16–18 (67–78): C - Cukup • 12–15 (50–66): D - Kurang • &lt;12 (&lt;50): E - Gagal.
  </div>

  <div class="sign">
    <div class="sign-box">
      <div>10 Desember 2026</div>
      <div>Mahasiswa Pelaksana,</div>
      <div class="sign-space"></div>
      <div><strong>Felich Pehagasa Ginting</strong></div>
      <div>NIM: 202515026</div>
    </div>
  </div>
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

    cmd = [
        str(browser),
        "--headless=new",
        "--disable-gpu",
        "--no-pdf-header-footer",
        f"--print-to-pdf={PDF_OUT}",
        HTML_OUT.resolve().as_uri(),
    ]
    res = subprocess.run(cmd, capture_output=True, text=True)
    if res.returncode != 0 or not PDF_OUT.exists():
        sys.exit(f"GAGAL render rubrik PDF: {res.stderr}")

    reader = PdfReader(str(PDF_OUT))
    print(f"RUBRIK PDF BERHASIL: {PDF_OUT} | Halaman: {len(reader.pages)} | Ukuran: {PDF_OUT.stat().st_size/1024:.1f} KB")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
