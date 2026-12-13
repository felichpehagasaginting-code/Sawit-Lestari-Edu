"""Build a 10-slide 16:9 widescreen PDF presentation for Sawit Lestari Edu UT."""
from __future__ import annotations

import subprocess
import sys
from pathlib import Path
from pypdf import PdfReader

ROOT = Path(__file__).resolve().parent
ASSETS = ROOT.parent / "report" / "assets"
HTML_OUT = ROOT / "slide-presentasi.html"
PDF_OUT = ROOT / "03_Slide_Presentasi_Sawit_Lestari_Edu_202515026.pdf"

FIGMA_DESIGN = (
    "https://www.figma.com/design/KVxvEWMJiHTCh25mgq3HBx/Usability-Testing---UI-UX"
    "?node-id=0-1&t=L3GQ6RqVzEVClFbO-1"
)
FIGMA_PROTO = (
    "https://www.figma.com/proto/KVxvEWMJiHTCh25mgq3HBx/Usability-Testing---UI-UX"
    "?node-id=1-23&p=f&viewport=-14%2C76%2C0.17&t=l2TEyEMthC86yVJS-1"
    "&scaling=min-zoom&content-scaling=fixed&starting-point-node-id=1%3A2&page-id=0%3A1"
)


def img(name: str) -> str:
    return (ASSETS / name).resolve().as_uri()


HTML_CONTENT = f"""<!DOCTYPE html>
<html lang="id">
<head>
<meta charset="utf-8" />
<title>Slide Presentasi Usability Testing — Sawit Lestari Edu</title>
<style>
  @page {{
    size: 338.67mm 190.5mm; /* 16:9 widescreen (1280x720 eq) */
    margin: 0;
  }}
  * {{ box-sizing: border-box; }}
  body {{
    margin: 0;
    font-family: "Segoe UI", "Roboto", Arial, sans-serif;
    color: #1F2937;
    background: #FFFFFF;
  }}
  .slide {{
    width: 338.67mm;
    height: 190.5mm;
    padding: 14mm 16mm;
    page-break-after: always;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    position: relative;
    overflow: hidden;
    background: #F0F7F1;
  }}
  .slide:last-child {{ page-break-after: auto; }}
  .slide.dark {{
    background: #1A4D2E;
    color: #FFFFFF;
  }}

  /* Header & Footer */
  .s-head {{
    display: flex;
    justify-content: space-between;
    align-items: center;
    border-bottom: 2px solid #1A4D2E;
    padding-bottom: 3.5mm;
    margin-bottom: 5mm;
  }}
  .slide.dark .s-head {{ border-bottom-color: rgba(255,255,255,0.25); }}
  .s-title {{
    font-size: 22pt;
    font-weight: 800;
    color: #1A4D2E;
    margin: 0;
  }}
  .slide.dark .s-title {{ color: #FFFFFF; }}
  .s-kicker {{
    font-size: 9.5pt;
    font-weight: 700;
    background: #1A4D2E;
    color: #FFFFFF;
    padding: 3px 11px;
    border-radius: 999px;
  }}
  .slide.dark .s-kicker {{ background: #D4A030; color: #1F2937; }}
  .s-foot {{
    display: flex;
    justify-content: space-between;
    font-size: 9pt;
    color: #4B5563;
    border-top: 1px solid #D1E0D5;
    padding-top: 2.5mm;
    margin-top: 4mm;
  }}
  .slide.dark .s-foot {{ color: #E6F2E9; border-top-color: rgba(255,255,255,0.2); }}

  .s-body {{
    flex: 1;
    display: flex;
    flex-direction: column;
    justify-content: center;
  }}

  /* Layouts */
  .grid-2 {{ display: grid; grid-template-columns: 1fr 1fr; gap: 10mm; align-items: center; }}
  .grid-3 {{ display: grid; grid-template-columns: repeat(3, 1fr); gap: 7mm; align-items: stretch; }}
  .grid-60-40 {{ display: grid; grid-template-columns: 1.35fr 1fr; gap: 9mm; align-items: center; }}

  .card {{
    background: #FFFFFF;
    border: 1.5px solid #D1E0D5;
    border-radius: 12px;
    padding: 6mm 7mm;
  }}
  .card.accent {{ border-left: 5px solid #1A4D2E; }}
  .card.gold {{ border-left: 5px solid #D4A030; background: #FFFBEB; }}
  .card h3 {{
    margin: 0 0 3mm 0;
    font-size: 13.5pt;
    color: #1A4D2E;
  }}
  .card p, .card li {{ font-size: 11.5pt; line-height: 1.48; margin: 0 0 2.5mm 0; }}
  ul {{ margin: 0 0 0 5mm; padding: 0; }}

  .kpi-row {{ display: grid; grid-template-columns: repeat(3, 1fr); gap: 6mm; margin-bottom: 5mm; }}
  .kpi {{
    background: #FFFFFF;
    border: 1.5px solid #D1E0D5;
    border-top: 4px solid #1A4D2E;
    border-radius: 10px;
    padding: 5mm;
    text-align: center;
  }}
  .kpi.gold {{ border-top-color: #D4A030; background: #FFFBEB; }}
  .kpi .num {{ font-size: 24pt; font-weight: 800; color: #1A4D2E; }}
  .kpi .lbl {{ font-size: 10.5pt; color: #4B5563; margin-top: 1.5mm; }}

  .phone-pair {{
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 5mm;
    align-items: start;
  }}
  .phone {{
    background: #FFFFFF;
    border: 1.5px solid #D1E0D5;
    border-radius: 10px;
    padding: 3mm;
    text-align: center;
  }}
  .phone.after {{ border: 2px solid #1A4D2E; }}
  .phone img {{
    max-height: 102mm;
    width: auto;
    max-width: 100%;
    border-radius: 6px;
    border: 1px solid #E5E7EB;
    display: block;
    margin: 0 auto;
  }}
  .phone .tag {{
    font-size: 9pt;
    font-weight: 700;
    margin-bottom: 2mm;
    color: #4B5563;
  }}
  .phone.after .tag {{ color: #1A4D2E; }}
  .phone .cap {{
    font-size: 9pt;
    font-weight: 600;
    color: #1F2937;
    margin-top: 2mm;
  }}

  table.t {{
    width: 100%;
    border-collapse: collapse;
    background: #FFFFFF;
    font-size: 10.5pt;
    border-radius: 8px;
    overflow: hidden;
  }}
  table.t th {{
    background: #1A4D2E;
    color: #FFFFFF;
    padding: 3.5mm 4.5mm;
    text-align: left;
  }}
  table.t td {{
    padding: 3.2mm 4.5mm;
    border: 1px solid #D1E0D5;
  }}
  table.t tr:nth-child(even) td {{ background: #F8FBF9; }}
  .pill {{
    display: inline-block;
    padding: 2px 9px;
    border-radius: 999px;
    font-size: 9pt;
    font-weight: 700;
    background: #DCFCE7;
    color: #166534;
  }}
  .pill.warn {{ background: #FEF3C7; color: #92400E; }}
</style>
</head>
<body>

<!-- SLIDE 1: JUDUL -->
<section class="slide dark">
  <div class="s-head">
    <span class="s-kicker">MODUL 9 • TEKNOLOGI UI/UX • TRPL SEMESTER 3</span>
    <span style="font-size:10.5pt; color:#E6F2E9;">10 Desember 2026</span>
  </div>
  <div class="s-body">
    <div class="grid-60-40">
      <div>
        <h1 style="font-size:31pt; line-height:1.15; margin:0 0 5mm 0;">Usability Testing:<br/>Sawit Lestari Edu</h1>
        <p style="font-size:14pt; color:#E6F2E9; line-height:1.45; margin:0 0 8mm 0;">Evaluasi Kegunaan (ISO 9241-11) &amp; Iterasi Desain Berbasis Data pada Aplikasi Edukasi Petani Kelapa Sawit Berkelanjutan (RSPO/ISPO)</p>
        <div style="background:rgba(255,255,255,0.1); border-left:4px solid #D4A030; padding:4.5mm 6mm; border-radius:0 10px 10px 0;">
          <div style="font-size:13pt; font-weight:700; color:#FFFFFF;">Felich Pehagasa Ginting</div>
          <div style="font-size:11pt; color:#E6F2E9; margin-top:1mm;">NIM: 202515026 • Prodi Teknologi Rekayasa Perangkat Lunak</div>
          <div style="font-size:10pt; color:#D4A030; margin-top:1.5mm;">Tugas Individu • Frame iPhone 15 (393 × 852 px)</div>
        </div>
      </div>
      <div class="phone-pair">
        <div class="phone"><img src="{img('01_pembuka_splash.png')}" alt="Splash" /><div class="cap">Pembuka</div></div>
        <div class="phone after"><img src="{img('v2_04_beranda_panduan_cepat.png')}" alt="Beranda V2" /><div class="cap">Beranda V2</div></div>
      </div>
    </div>
  </div>
  <div class="s-foot">
    <span>Sawit Lestari Edu — Studi Kasus Agroindustri Kelapa Sawit (RSPO/ISPO)</span>
    <span>Slide 1 / 10</span>
  </div>
</section>

<!-- SLIDE 2: LATAR BELAKANG & TARGET PENGGUNA -->
<section class="slide">
  <div class="s-head">
    <h2 class="s-title">Latar Belakang &amp; Target Pengguna</h2>
    <span class="s-kicker">KONTEKS MASALAH</span>
  </div>
  <div class="s-body">
    <div class="grid-3">
      <div class="card accent">
        <h3>1. Kebutuhan Lapangan</h3>
        <p>Petani swadaya kelapa sawit wajib memahami praktik budidaya berkelanjutan standar <strong>ISPO</strong> (Permentan 11/2020) dan <strong>RSPO</strong> untuk meningkatkan mutu panen dan legalitas kebun.</p>
      </div>
      <div class="card accent">
        <h3>2. Profil Pengguna Target</h3>
        <ul>
          <li>Usia <strong>35–60 tahun</strong> (petani swadaya).</li>
          <li>Literasi smartphone dasar–menengah.</li>
          <li>Pemakaian di <strong>luar ruangan</strong> (terik matahari).</li>
          <li>Akses internet terbatas di area kebun.</li>
        </ul>
      </div>
      <div class="card gold">
        <h3>3. Tujuan Usability Testing</h3>
        <p>Mengukur 3 atribut <strong>ISO 9241-11</strong> (<em>Effectiveness, Efficiency, Satisfaction</em>) pada prototype V1 dan memvalidasi efektivitas perbaikan desain pada iterasi <strong>V2</strong>.</p>
      </div>
    </div>
  </div>
  <div class="s-foot"><span>Felich Pehagasa Ginting (202515026) — Teknologi UI/UX</span><span>Slide 2 / 10</span></div>
</section>

<!-- SLIDE 3: METODE & SKENARIO PENGUJIAN -->
<section class="slide">
  <div class="s-head">
    <h2 class="s-title">Metode &amp; Skenario Pengujian</h2>
    <span class="s-kicker">DESAIN EVALUASI</span>
  </div>
  <div class="s-body">
    <div class="grid-2">
      <div class="card accent">
        <h3>Metode &amp; Partisipan</h3>
        <ul>
          <li><strong>Metode:</strong> Moderated <em>Think Aloud</em> (±30 menit/sesi) + Kuesioner <strong>SUS 10 Item</strong> Bahasa Indonesia + Wawancara singkat.</li>
          <li><strong>Partisipan:</strong> <strong>5 peserta uji simulasi</strong> (<code>P1</code>–<code>P5</code>, rentang usia 38–58 tahun) sesuai standar minimum Nielsen.</li>
          <li><strong>Objek Uji:</strong> Prototype Figma <em>Sawit Lestari Edu</em> (14 screen V1, frame iPhone 15).</li>
        </ul>
      </div>
      <div class="card accent">
        <h3>3 Skenario Tugas Inti</h3>
        <ul>
          <li><strong>Tugas 1 (Jadwal Pemupukan):</strong> Cari jenis pupuk &amp; dosis bulan ini (<code>NPK 15-15-15</code>, <code>2 kg/pokok</code>).</li>
          <li><strong>Tugas 2 (Modul Pelatihan):</strong> Baca modul <em>"Pemupukan Berkelanjutan"</em> lalu tandai selesai.</li>
          <li><strong>Tugas 3 (Kuis Budidaya):</strong> Jawab kuis dan kirim hingga melihat skor hasil.</li>
        </ul>
      </div>
    </div>
  </div>
  <div class="s-foot"><span>Felich Pehagasa Ginting (202515026) — Teknologi UI/UX</span><span>Slide 3 / 10</span></div>
</section>

<!-- SLIDE 4: HASIL KUANTITATIF V1 -->
<section class="slide">
  <div class="s-head">
    <h2 class="s-title">Hasil Kuantitatif Baseline (Prototype V1)</h2>
    <span class="s-kicker">ISO 9241-11 &amp; SUS V1</span>
  </div>
  <div class="s-body">
    <div class="kpi-row">
      <div class="kpi gold"><div class="num" style="color:#92400E;">58.5 / 100</div><div class="lbl">Rata-Rata Skor SUS V1 (&lt;68: Perlu Revisi Besar)</div></div>
      <div class="kpi"><div class="num">60.0%</div><div class="lbl">Success Rate Terendah (Tugas 2 — Detail Modul)</div></div>
      <div class="kpi"><div class="num">96.0 dtk</div><div class="lbl">Rata-Rata Waktu Tugas 2 (8.8 Klik · 2.6 Error)</div></div>
    </div>
    <table class="t">
      <thead><tr><th>Tugas</th><th>Success Rate</th><th>Rata-Rata Waktu</th><th>Rata-Rata Klik</th><th>Rata-Rata Error</th></tr></thead>
      <tbody>
        <tr><td><strong>Tugas 1</strong> — Jadwal Pemupukan</td><td><strong>80.0%</strong> (4/5)</td><td>53.0 detik</td><td>4.8 klik</td><td>1.2 error</td></tr>
        <tr><td><strong>Tugas 2</strong> — Baca Modul &amp; Tandai Selesai</td><td><strong>60.0%</strong> (3/5)</td><td>96.0 detik</td><td>8.8 klik</td><td>2.6 error</td></tr>
        <tr><td><strong>Tugas 3</strong> — Kuis Budidaya</td><td><strong>80.0%</strong> (4/5)</td><td>55.0 detik</td><td>5.6 klik</td><td>1.2 error</td></tr>
      </tbody>
    </table>
  </div>
  <div class="s-foot"><span>Felich Pehagasa Ginting (202515026) — Teknologi UI/UX</span><span>Slide 4 / 10</span></div>
</section>

<!-- SLIDE 5: 3 TEMUAN UTAMA V1 -->
<section class="slide">
  <div class="s-head">
    <h2 class="s-title">3 Temuan Masalah Prioritas (Prototype V1)</h2>
    <span class="s-kicker">TEMUAN KUALITATIF</span>
  </div>
  <div class="s-body">
    <div class="grid-3">
      <div class="card">
        <img src="{img('06_detail_modul_v1.png')}" alt="Detail V1" style="max-height:76mm; display:block; margin:0 auto 3mm auto; border-radius:6px; border:1px solid #D1E0D5;" />
        <h3>1. Tombol Kembali Polos (4/5)</h3>
        <p style="font-size:10pt;">Teks <code>← Kembali</code> menyatu dengan header hijau tua, sulit terlihat dan disentuh jempol petani usia 50+.</p>
      </div>
      <div class="card">
        <img src="{img('04_beranda_v1.png')}" alt="Beranda V1" style="max-height:76mm; display:block; margin:0 auto 3mm auto; border-radius:6px; border:1px solid #D1E0D5;" />
        <h3>2. Teks &amp; Menu Kurang Jelas (3/5)</h3>
        <p style="font-size:10pt;">Belum ada panduan awal di Beranda, sublabel menu belum ada, dan teks materi 16px terasa kecil bagi peserta senior.</p>
      </div>
      <div class="card">
        <img src="{img('06_detail_modul_v1.png')}" alt="CTA Detail V1" style="max-height:76mm; display:block; margin:0 auto 3mm auto; border-radius:6px; border:1px solid #D1E0D5;" />
        <h3>3. CTA Selesai Terlewat (3/5)</h3>
        <p style="font-size:10pt;">2 peserta stuck &gt;2 menit karena tidak segera menyadari tombol <code>Tandai Selesai</code> di bagian bawah layar.</p>
      </div>
    </div>
  </div>
  <div class="s-foot"><span>Felich Pehagasa Ginting (202515026) — Teknologi UI/UX</span><span>Slide 5 / 10</span></div>
</section>

<!-- SLIDE 6: PERBAIKAN V2 (BERANDA & DETAIL MODUL) -->
<section class="slide">
  <div class="s-head">
    <h2 class="s-title">Iterasi V2: Beranda &amp; Detail Modul (Before vs After)</h2>
    <span class="s-kicker">PERBAIKAN PRIORITAS HIGH</span>
  </div>
  <div class="s-body">
    <div class="grid-2">
      <div class="card">
        <h3 style="margin-bottom:3mm;">A. Beranda: Tambah Panduan Cepat &amp; Sublabel</h3>
        <div class="phone-pair">
          <div class="phone"><div class="tag">BEFORE (V1)</div><img src="{img('04_beranda_v1.png')}" alt="Beranda V1" /></div>
          <div class="phone after"><div class="tag">AFTER (V2)</div><img src="{img('v2_04_beranda_panduan_cepat.png')}" alt="Beranda V2" /></div>
        </div>
      </div>
      <div class="card">
        <h3 style="margin-bottom:3mm;">B. Detail Modul: Pil Kembali 48px &amp; Teks 18px</h3>
        <div class="phone-pair">
          <div class="phone"><div class="tag">BEFORE (V1)</div><img src="{img('06_detail_modul_v1.png')}" alt="Detail V1" /></div>
          <div class="phone after"><div class="tag">AFTER (V2)</div><img src="{img('v2_06_detail_modul_baca_ulang.png')}" alt="Detail V2" /></div>
        </div>
      </div>
    </div>
  </div>
  <div class="s-foot"><span>Felich Pehagasa Ginting (202515026) — Teknologi UI/UX</span><span>Slide 6 / 10</span></div>
</section>

<!-- SLIDE 7: PERBAIKAN V2 (KUIS & AUDIT WCAG) -->
<section class="slide">
  <div class="s-head">
    <h2 class="s-title">Iterasi V2: Kuis Budidaya &amp; Audit Kontras WCAG</h2>
    <span class="s-kicker">PERBAIKAN &amp; AKSESIBILITAS</span>
  </div>
  <div class="s-body">
    <div class="grid-2">
      <div class="card">
        <h3 style="margin-bottom:3mm;">C. Kuis Budidaya: Badge "Terpilih" &amp; Pil Kembali</h3>
        <div class="phone-pair">
          <div class="phone"><div class="tag">BEFORE (V1)</div><img src="{img('08_kuis_budidaya_v1.png')}" alt="Kuis V1" /></div>
          <div class="phone after"><div class="tag">AFTER (V2)</div><img src="{img('v2_08_kuis_jawaban_terpilih.png')}" alt="Kuis V2" /></div>
        </div>
      </div>
      <div style="display:flex; flex-direction:column; gap:5mm;">
        <div class="card accent">
          <h3>Perbaikan Kunci di Kuis V2</h3>
          <ul>
            <li>Tombol pil putih <code>← Kembali</code> kontras tinggi (9.9:1).</li>
            <li>Badge hijau <strong>"Terpilih"</strong> + border tegas 3px pada opsi aktif.</li>
            <li>Indikator <strong>"1 jawaban dipilih"</strong> di atas tombol kirim.</li>
          </ul>
        </div>
        <table class="t">
          <thead><tr><th>Elemen Warna V2</th><th>Kontras</th><th>WCAG 2.1</th></tr></thead>
          <tbody>
            <tr><td>Header &amp; Pil Kembali (<code>#1A4D2E</code> / <code>#FFF</code>)</td><td><strong>9.9 : 1</strong></td><td><span class="pill">AAA</span></td></tr>
            <tr><td>Tombol Emas (<code>#1F2937</code> / <code>#D4A030</code>)</td><td><strong>6.2 : 1</strong></td><td><span class="pill">AA+</span></td></tr>
            <tr><td>Teks Materi (<code>#1F2937</code> / <code>#FFFFFF</code>)</td><td><strong>14.7 : 1</strong></td><td><span class="pill">AAA</span></td></tr>
          </tbody>
        </table>
      </div>
    </div>
  </div>
  <div class="s-foot"><span>Felich Pehagasa Ginting (202515026) — Teknologi UI/UX</span><span>Slide 7 / 10</span></div>
</section>

<!-- SLIDE 8: PERBANDINGAN SKOR SUS & METRIK -->
<section class="slide">
  <div class="s-head">
    <h2 class="s-title">Perbandingan Dampak Evaluasi: V1 vs V2</h2>
    <span class="s-kicker">HASIL RE-TEST SIMULASI</span>
  </div>
  <div class="s-body">
    <div class="kpi-row">
      <div class="kpi"><div class="num">58.5 → 83.0</div><div class="lbl">Skor SUS (+24.5 Poin · Sangat Baik)</div></div>
      <div class="kpi"><div class="num">100.0%</div><div class="lbl">Task Success Rate di Seluruh 3 Tugas</div></div>
      <div class="kpi gold"><div class="num">-83% s.d. -85%</div><div class="lbl">Penurunan Rata-Rata Error Klik</div></div>
    </div>
    <table class="t">
      <thead><tr><th>Metrik Evaluasi (n = 5 Peserta Simulasi)</th><th>Prototype V1</th><th>Prototype V2</th><th>Dampak Perbaikan</th></tr></thead>
      <tbody>
        <tr><td><strong>Success Rate</strong> (Tugas 1 / 2 / 3)</td><td>80% / 60% / 80%</td><td><strong>100% / 100% / 100%</strong></td><td><span class="pill">+20% s.d. +40%</span></td></tr>
        <tr><td><strong>Rata-Rata Waktu</strong> (Tugas 1 / 2 / 3)</td><td>53.0s / 96.0s / 55.0s</td><td><strong>32.2s / 56.6s / 37.4s</strong></td><td><span class="pill">Lebih cepat 32%–41%</span></td></tr>
        <tr><td><strong>Rata-Rata Error</strong> (Tugas 1 / 2 / 3)</td><td>1.2 / 2.6 / 1.2</td><td><strong>0.2 / 0.4 / 0.2</strong></td><td><span class="pill">Turun &gt;83%</span></td></tr>
        <tr><td><strong>Skor SUS Rata-Rata</strong></td><td>58.5 <span class="pill warn">Perlu Revisi</span></td><td><strong>83.0</strong> <span class="pill">Sangat Baik</span></td><td><strong>+24.5 poin</strong></td></tr>
      </tbody>
    </table>
  </div>
  <div class="s-foot"><span>Felich Pehagasa Ginting (202515026) — Teknologi UI/UX</span><span>Slide 8 / 10</span></div>
</section>

<!-- SLIDE 9: REFLEKSI PEMBELAJARAN -->
<section class="slide">
  <div class="s-head">
    <h2 class="s-title">Refleksi Pembelajaran</h2>
    <span class="s-kicker">INSIGHT UTAMA</span>
  </div>
  <div class="s-body">
    <div class="grid-3">
      <div class="card accent">
        <h3>1. Empati Kondisi Nyata</h3>
        <p>Antarmuka yang tampak rapi di layar desainer belum tentu nyaman bagi petani usia 50+ di luar ruangan. Ukuran font 18px dan kontras ≥6.2:1 sangat menentukan.</p>
      </div>
      <div class="card accent">
        <h3>2. Perubahan Kecil, Dampak Besar</h3>
        <p>Mengubah tombol <code>← Kembali</code> menjadi pil putih kontras tinggi dan menambah badge <code>Terpilih</code> langsung memangkas error lebih dari 83%.</p>
      </div>
      <div class="card gold">
        <h3>3. Evaluasi Berbasis Data</h3>
        <p>Kombinasi metrik kuantitatif (ISO 9241-11 &amp; SUS) dan observasi kualitatif (<em>Think Aloud</em>) memastikan setiap revisi desain tepat sasaran.</p>
      </div>
    </div>
  </div>
  <div class="s-foot"><span>Felich Pehagasa Ginting (202515026) — Teknologi UI/UX</span><span>Slide 9 / 10</span></div>
</section>

<!-- SLIDE 10: PENUTUP -->
<section class="slide dark">
  <div class="s-head">
    <h2 class="s-title">Terima Kasih &amp; Lampiran Tautan</h2>
    <span class="s-kicker">PENUTUP</span>
  </div>
  <div class="s-body">
    <div class="card" style="background:rgba(255,255,255,0.1); border-color:rgba(255,255,255,0.25); color:#FFFFFF;">
      <h3 style="color:#D4A030; font-size:16pt; margin-bottom:4mm;">Ringkasan Deliverable Praktikum (Sawit Lestari Edu)</h3>
      <ul style="font-size:11.5pt; line-height:1.65;">
        <li><strong>Link Design File Figma:</strong> <span style="color:#E6F2E9;">{FIGMA_DESIGN}</span></li>
        <li><strong>Link Prototype Interaktif Figma:</strong> <span style="color:#E6F2E9;">{FIGMA_PROTO}</span></li>
        <li><strong>Laporan Usability Testing PDF:</strong> 10 Halaman (8 Bagian Lengkap + 17 Screenshot)</li>
        <li><strong>Lembar Self-Assessment Rubrik:</strong> 24 / 24 (Nilai A — 100)</li>
      </ul>
      <p style="margin-top:5mm; font-size:13pt; color:#D4A030; font-weight:700;">Felich Pehagasa Ginting • NIM 202515026 • Teknologi Rekayasa Perangkat Lunak</p>
    </div>
  </div>
  <div class="s-foot"><span>Silakan beri masukan: 1 hal positif &amp; 1 saran perbaikan</span><span>Slide 10 / 10</span></div>
</section>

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
        sys.exit(f"GAGAL render slide PDF: {res.stderr}")

    reader = PdfReader(str(PDF_OUT))
    print(f"SLIDE PDF BERHASIL: {PDF_OUT} | Halaman: {len(reader.pages)} | Ukuran: {PDF_OUT.stat().st_size/1024:.1f} KB")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
