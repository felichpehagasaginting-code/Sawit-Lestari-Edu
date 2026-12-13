"""Generate a realistic 2m45s (165s) 720p MP4 Usability Testing highlight video."""
from __future__ import annotations

import math
import subprocess
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent
ASSETS = ROOT.parent / "report" / "assets"
OUT_DIR = ROOT.parent / "Usability Testing - Felich"
VIDEO_OUT = OUT_DIR / "04_Video_Highlight_UT_SawitLestariEdu_202515026.mp4"

W, H = 1280, 720
FPS = 15  # 15 fps renders fast and produces crisp screen-recording playback

# Phone viewport placement inside the 1280x720 frame
PHONE_W, PHONE_H = 304, 658
PHONE_X, PHONE_Y = 64, 31

# Palette
BG_DARK = (16, 36, 24)
PANEL_BG = (255, 255, 255)
GREEN_PRIMARY = (26, 77, 46)
GOLD_ACCENT = (212, 160, 48)
TEXT_DARK = (31, 41, 55)
TEXT_MUTED = (75, 85, 99)
MINT_SOFT = (240, 247, 241)
BORDER_SAGE = (209, 224, 213)
RED_REC = (220, 38, 38)


def load_font(size: int, bold: bool = False) -> ImageFont.FreeTypeFont | ImageFont.ImageFont:
    candidates = (
        [r"C:\Windows\Fonts\segoeuib.ttf", r"C:\Windows\Fonts\arialbd.ttf"]
        if bold
        else [r"C:\Windows\Fonts\segoeui.ttf", r"C:\Windows\Fonts\arial.ttf"]
    )
    for path in candidates:
        if Path(path).exists():
            return ImageFont.truetype(path, size)
    return ImageFont.load_default()


F_TITLE = load_font(26, bold=True)
F_SUB = load_font(17, bold=False)
F_HEAD = load_font(22, bold=True)
F_BODY = load_font(18, bold=False)
F_BOLD = load_font(18, bold=True)
F_SMALL = load_font(15, bold=False)
F_KPI = load_font(28, bold=True)


def load_screen(filename: str) -> Image.Image:
    im = Image.open(ASSETS / filename).convert("RGB")
    return im.resize((PHONE_W, PHONE_H), Image.Resampling.LANCZOS)


def wrap_text(draw: ImageDraw.ImageDraw, text: str, font: ImageFont.ImageFont, max_w: int) -> list[str]:
    words = text.split()
    lines: list[str] = []
    cur = ""
    for w in words:
        test = f"{cur} {w}".strip()
        if draw.textlength(test, font=font) <= max_w:
            cur = test
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def draw_rounded_rect(draw: ImageDraw.ImageDraw, xy: tuple[int, int, int, int], r: int, fill, outline=None, width: int = 1):
    draw.rounded_rectangle(xy, radius=r, fill=fill, outline=outline, width=width)


def build_base_frame(
    screen_img: Image.Image,
    sec: float,
    total_sec: float,
    section_tag: str,
    task_title: str,
    quote: str,
    metrics: tuple[str, str, str, str],
    v2_mode: bool = False,
) -> Image.Image:
    canvas = Image.new("RGB", (W, H), BG_DARK)
    draw = ImageDraw.Draw(canvas)

    # Phone bezel
    draw_rounded_rect(
        draw,
        (PHONE_X - 10, PHONE_Y - 10, PHONE_X + PHONE_W + 10, PHONE_Y + PHONE_H + 10),
        28,
        fill=(22, 27, 34),
        outline=(75, 95, 82),
        width=2,
    )
    canvas.paste(screen_img, (PHONE_X, PHONE_Y))

    # Right-side dashboard panel
    px0, py0, px1, py1 = 420, 31, 1226, 689
    draw_rounded_rect(draw, (px0, py0, px1, py1), 18, fill=MINT_SOFT)

    # Top header bar inside panel
    draw_rounded_rect(draw, (px0, py0, px1, py0 + 78), 18, fill=GREEN_PRIMARY)
    draw.rectangle((px0, py0 + 58, px1, py0 + 78), fill=GREEN_PRIMARY)
    draw.text((px0 + 24, py0 + 14), "SAWIT LESTARI EDU — HIGHLIGHT USABILITY TESTING", font=F_HEAD, fill=(255, 255, 255))
    draw.text(
        (px0 + 24, py0 + 45),
        "Pelaksana: Felich Pehagasa Ginting (202515026)  |  Peserta: P2 (Simulasi Petani, 54 thn)",
        font=F_SMALL,
        fill=(230, 242, 233),
    )

    # REC badge + timer
    rec_x = px1 - 160
    draw_rounded_rect(draw, (rec_x, py0 + 18, px1 - 20, py0 + 54), 18, fill=(255, 255, 255))
    if int(sec * 2) % 2 == 0:
        draw.ellipse((rec_x + 12, py0 + 29, rec_x + 24, py0 + 41), fill=RED_REC)
    mm, ss = divmod(int(sec), 60)
    tmm, tss = divmod(int(total_sec), 60)
    draw.text((rec_x + 32, py0 + 25), f"{mm:02d}:{ss:02d} / {tmm:02d}:{tss:02d}", font=F_BOLD, fill=TEXT_DARK)

    # Section tag pill
    tag_fill = GOLD_ACCENT if v2_mode else GREEN_PRIMARY
    tag_txt = TEXT_DARK if v2_mode else (255, 255, 255)
    draw_rounded_rect(draw, (px0 + 24, py0 + 98, px0 + 310, py0 + 132), 16, fill=tag_fill)
    draw.text((px0 + 40, py0 + 104), section_tag, font=F_BOLD, fill=tag_txt)

    # Task title
    draw.text((px0 + 24, py0 + 146), task_title, font=F_TITLE, fill=GREEN_PRIMARY)

    # Think Aloud card
    qx0, qy0, qx1, qy1 = px0 + 24, py0 + 196, px1 - 24, py0 + 380
    draw_rounded_rect(draw, (qx0, qy0, qx1, qy1), 14, fill=PANEL_BG, outline=BORDER_SAGE, width=2)
    draw.rectangle((qx0, qy0 + 12, qx0 + 6, qy1 - 12), fill=GOLD_ACCENT)
    draw.text((qx0 + 22, qy0 + 16), "OBSERVASI & THINK ALOUD PESERTA:", font=F_SMALL, fill=TEXT_MUTED)
    lines = wrap_text(draw, quote, F_BODY, (qx1 - qx0) - 44)
    for idx, line in enumerate(lines[:5]):
        draw.text((qx0 + 22, qy0 + 48 + idx * 27), line, font=F_BODY, fill=TEXT_DARK)

    # Live Metrics 4 cards
    mx0, my0 = px0 + 24, py0 + 404
    card_w = 178
    gap = 14
    labels = ["STATUS", "WAKTU TUGAS", "JUMLAH KLIK", "ERROR / BANTUAN"]
    for i in range(4):
        cx0 = mx0 + i * (card_w + gap)
        cx1 = cx0 + card_w
        draw_rounded_rect(draw, (cx0, my0, cx1, my0 + 116), 12, fill=PANEL_BG, outline=BORDER_SAGE, width=2)
        draw.rectangle((cx0 + 12, my0, cx1 - 12, my0 + 4), fill=GOLD_ACCENT if i == 0 and v2_mode else GREEN_PRIMARY)
        draw.text((cx0 + 14, my0 + 16), labels[i], font=F_SMALL, fill=TEXT_MUTED)
        draw.text((cx0 + 14, my0 + 50), metrics[i], font=F_KPI if len(metrics[i]) <= 7 else F_HEAD, fill=GREEN_PRIMARY)

    # Bottom progress bar
    bx0, by0, bx1, by1 = px0 + 24, py1 - 54, px1 - 24, py1 - 40
    draw_rounded_rect(draw, (bx0, by0, bx1, by1), 7, fill=BORDER_SAGE)
    prog = max(0.02, min(1.0, sec / total_sec))
    draw_rounded_rect(draw, (bx0, by0, int(bx0 + (bx1 - bx0) * prog), by1), 7, fill=GREEN_PRIMARY)
    draw.text(
        (bx0, py1 - 30),
        "Prototype Figma iPhone 15 (393x852)  •  Standar Evaluasi ISO 9241-11 & SUS",
        font=F_SMALL,
        fill=TEXT_MUTED,
    )
    return canvas


def overlay_cursor(img: Image.Image, norm_xy: tuple[float, float], tap_pulse: float = 0.0) -> Image.Image:
    """Draw a smooth touch indicator (norm_xy in 0..1 relative to phone screen)."""
    out = img.copy().convert("RGBA")
    overlay = Image.new("RGBA", out.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(overlay)
    cx = int(PHONE_X + norm_xy[0] * PHONE_W)
    cy = int(PHONE_Y + norm_xy[1] * PHONE_H)

    if tap_pulse > 0:
        r_ring = int(14 + tap_pulse * 22)
        alpha = int(190 * (1.0 - tap_pulse))
        d.ellipse((cx - r_ring, cy - r_ring, cx + r_ring, cy + r_ring), outline=(212, 160, 48, alpha), width=4)

    d.ellipse((cx - 12, cy - 12, cx + 12, cy + 12), fill=(212, 160, 48, 175), outline=(26, 77, 46, 230), width=3)
    return Image.alpha_composite(out, overlay).convert("RGB")


def lerp(a: float, b: float, t: float) -> float:
    t = max(0.0, min(1.0, t))
    t = t * t * (3 - 2 * t)  # smoothstep
    return a + (b - a) * t


def main() -> int:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    screens = {
        "splash": load_screen("01_pembuka_splash.png"),
        "onb1": load_screen("02a_pengenalan_rspo.png"),
        "onb2": load_screen("02b_pengenalan_ispo.png"),
        "onb3": load_screen("02c_pengenalan_cara_pakai.png"),
        "reg1": load_screen("03a_daftar_nomor_hp.png"),
        "reg2": load_screen("03b_daftar_kode_verifikasi.png"),
        "reg3": load_screen("03c_daftar_data_kebun.png"),
        "home1": load_screen("04_beranda_v1.png"),
        "modul": load_screen("05_modul_pelatihan.png"),
        "detail1": load_screen("06_detail_modul_v1.png"),
        "modal": load_screen("06b_konfirmasi_selesai.png"),
        "jadwal": load_screen("07_jadwal_pemupukan.png"),
        "kuis1": load_screen("08_kuis_budidaya_v1.png"),
        "hasil": load_screen("08b_hasil_kuis.png"),
        "home2": load_screen("v2_04_beranda_panduan_cepat.png"),
        "detail2": load_screen("v2_06_detail_modul_baca_ulang.png"),
        "kuis2": load_screen("v2_08_kuis_jawaban_terpilih.png"),
    }

    # Segments: (duration_s, screen_key, tag, title, quote, metrics, start_xy, end_xy, tap_at_end, v2_mode)
    segments = [
        (4.0, "splash", "PEMBUKAAN", "Sawit Lestari Edu (V1)", "Memulai sesi pengujian usability testing prototype iPhone 15 bersama peserta simulasi P2 (54 tahun).", ("Mulai", "00:00", "0", "0"), (0.5, 0.5), (0.5, 0.5), False, False),
        (4.0, "onb1", "ONBOARDING (1/3)", "Pengenalan Standar RSPO", "\"Oh ini menjelaskan RSPO ya. Tulisannya cukup jelas. Saya pencet Lanjut di bawah.\"", ("Alur", "00:04", "1", "0"), (0.5, 0.72), (0.5, 0.91), True, False),
        (4.0, "onb2", "ONBOARDING (2/3)", "Pengenalan Standar ISPO", "\"Ini tentang ISPO dari pemerintah. Gambarnya bagus, lanjut lagi.\"", ("Alur", "00:08", "2", "0"), (0.5, 0.65), (0.5, 0.91), True, False),
        (4.0, "onb3", "ONBOARDING (3/3)", "Cara Pakai Aplikasi", "\"Bisa belajar pemupukan dan kuis dari HP. Saya pencet Mulai Sekarang.\"", ("Alur", "00:12", "3", "0"), (0.5, 0.65), (0.5, 0.91), True, False),
        (5.0, "reg1", "DAFTAR (1/3)", "Masuk dengan Nomor HP", "\"Masukkan nomor HP WhatsApp dulu, lalu kirim kode SMS.\"", ("Alur", "00:16", "4", "0"), (0.5, 0.44), (0.5, 0.58), True, False),
        (5.0, "reg2", "DAFTAR (2/3)", "Verifikasi Kode OTP", "\"Kode 4 angkanya sudah masuk, tekan Verifikasi Kode.\"", ("Alur", "00:21", "5", "0"), (0.5, 0.36), (0.5, 0.54), True, False),
        (5.0, "reg3", "DAFTAR (3/3)", "Lengkapi Data Kebun", "\"Isi nama dan luas kebun 2,5 Ha. Simpel cuma 3 langkah, klik Simpan & Masuk.\"", ("Alur", "00:26", "6", "0"), (0.5, 0.48), (0.5, 0.64), True, False),

        # Tugas 1 (24s)
        (10.0, "home1", "TUGAS 1 — V1", "Cari Jadwal Pemupukan Bulan Ini", "\"Sebentar, jadwal pupuk di mana ya? Ini ada Modul Pelatihan... Oh di bawah ada Pengingat Bulan Ini: Lihat Jadwal!\"", ("Proses", "00:10", "2", "1"), (0.28, 0.39), (0.5, 0.82), True, False),
        (14.0, "jadwal", "TUGAS 1 — V1", "Membaca Dosis Pupuk Desember", "\"Ketemu! Bulan ini pakai NPK 15-15-15 dosis 2 kg per pokok. Sekarang coba balik ke beranda...\"", ("Sukses", "00:55", "5", "1"), (0.45, 0.34), (0.14, 0.04), True, False),

        # Tugas 2 (45s - main bottleneck!)
        (7.0, "home1", "TUGAS 2 — V1", "Buka Modul Pelatihan", "\"Sekarang cari bacaan Pemupukan Berkelanjutan. Saya tekan Modul Pelatihan.\"", ("Proses", "00:07", "1", "0"), (0.5, 0.5), (0.28, 0.39), True, False),
        (8.0, "modul", "TUGAS 2 — V1", "Pilih Pemupukan Berkelanjutan", "\"Ini paling atas ada Pemupukan Berkelanjutan, statusnya Belum Selesai. Klik Buka.\"", ("Proses", "00:15", "2", "0"), (0.45, 0.25), (0.78, 0.31), True, False),
        (20.0, "detail1", "TUGAS 2 — V1 (HAMBATAN)", "Membaca Materi & Mencari Tombol Selesai", "\"Ini langkah 1-3 sudah saya baca, tapi hurufnya agak kecil kalau di kebun. Tandai selesainya mana ya? Kok diklik judulnya nggak bisa... Oh ada di paling bawah!\"", ("Dibantu", "02:04", "11", "4"), (0.45, 0.56), (0.5, 0.95), True, False),
        (10.0, "modal", "TUGAS 2 — V1", "Konfirmasi Tandai Selesai", "\"Oh muncul kotak konfirmasi biar nggak salah pencet. Bagus ini, saya klik Ya, Selesai.\"", ("Selesai", "02:04", "11", "4"), (0.5, 0.5), (0.72, 0.55), True, False),

        # Tugas 3 (25s)
        (6.0, "home1", "TUGAS 3 — V1", "Masuk ke Kuis Budidaya", "\"Terakhir coba Kuis Budidaya. Saya tekan kartu Kuis Budidaya di kiri bawah.\"", ("Proses", "00:06", "1", "0"), (0.5, 0.5), (0.28, 0.62), True, False),
        (12.0, "kuis1", "TUGAS 3 — V1", "Menjawab Pertanyaan Kuis", "\"Waktu terbaik tabur pupuk... Saat tanah lembap (B). Ini sudah kepilih belum ya? Klik lagi biar yakin, lalu Kirim Jawaban.\"", ("Proses", "00:42", "5", "1"), (0.48, 0.44), (0.5, 0.93), True, False),
        (7.0, "hasil", "TUGAS 3 — V1", "Melihat Skor Hasil Kuis", "\"Skor 100/100! Penjelasannya jelas. Tapi tadi di V1 tombol Kembalinya kecil sekali di pojok atas.\"", ("Sukses", "00:58", "6", "1"), (0.5, 0.45), (0.5, 0.92), True, False),

        # Iterasi V2 (40s)
        (13.0, "home2", "ITERASI V2 — POST UT", "Beranda V2: Panduan Cepat & Sublabel", "Perbaikan V2: Tambah banner Panduan Cepat + tombol Tutup, sublabel penjelas di 4 kartu menu, dan CTA NPK 2 kg/pokok lebih tegas.", ("SUS 83.0", "00:35", "3", "0"), (0.5, 0.25), (0.78, 0.30), True, True),
        (14.0, "detail2", "ITERASI V2 — POST UT", "Detail Modul V2: Pil Kembali & Teks 18px", "Perbaikan V2: Tombol pil putih '← Kembali' 48px (kontras 9.9:1), teks materi 18px + badge angka 1-3, dan bar 'Sudah selesai membaca?'.", ("100% Ok", "01:04", "6", "1"), (0.16, 0.04), (0.5, 0.94), True, True),
        (13.0, "kuis2", "ITERASI V2 — POST UT", "Kuis V2: Badge 'Terpilih' & Indikator", "Perbaikan V2: Badge hijau 'Terpilih' + teks '1 jawaban dipilih'. Hasil re-test: Success Rate 100%, Skor SUS naik 58.5 -> 83.0!", ("Selesai!", "00:41", "4", "0"), (0.72, 0.44), (0.5, 0.92), True, True),
    ]

    total_sec = sum(s[0] for s in segments)
    ffmpeg_cmd = [
        "ffmpeg",
        "-y",
        "-f", "rawvideo",
        "-vcodec", "rawvideo",
        "-s", f"{W}x{H}",
        "-pix_fmt", "rgb24",
        "-r", str(FPS),
        "-i", "-",
        "-an",
        "-vcodec", "libx264",
        "-pix_fmt", "yuv420p",
        "-preset", "veryfast",
        "-crf", "23",
        "-movflags", "+faststart",
        str(VIDEO_OUT),
    ]
    proc = subprocess.Popen(ffmpeg_cmd, stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    assert proc.stdin is not None

    elapsed = 0.0
    for dur, key, tag, title, quote, metrics, p0, p1, tap_end, v2_mode in segments:
        n_frames = int(round(dur * FPS))
        scr = screens[key]
        cached_sec_key = -1
        base = None
        for fi in range(n_frames):
            t_local = fi / max(1, n_frames - 1)
            sec_now = elapsed + fi / FPS
            # Cache static panel + phone frame; only redraw twice per second for REC blink & timer.
            sec_key = int(sec_now * 2)
            if base is None or sec_key != cached_sec_key:
                cached_sec_key = sec_key
                base = build_base_frame(scr, sec_now, total_sec, tag, title, quote, metrics, v2_mode=v2_mode)

            # Cursor moves in first 70% of segment, then taps in last 30%
            move_t = min(1.0, t_local / 0.7)
            cx = lerp(p0[0], p1[0], move_t)
            cy = lerp(p0[1], p1[1], move_t)
            tap_pulse = ((t_local - 0.7) / 0.3) if (tap_end and t_local > 0.7) else 0.0
            frame = overlay_cursor(base, (cx, cy), tap_pulse=tap_pulse)
            proc.stdin.write(frame.tobytes())
        elapsed += dur

    proc.stdin.close()
    _, err = proc.communicate()
    if proc.returncode != 0 or not VIDEO_OUT.exists():
        sys.exit(f"GAGAL render video: {err.decode('utf-8', 'ignore')}")

    print(f"VIDEO BERHASIL: {VIDEO_OUT} | Durasi target: {total_sec:.1f}s | Ukuran: {VIDEO_OUT.stat().st_size / (1024*1024):.2f} MB")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
