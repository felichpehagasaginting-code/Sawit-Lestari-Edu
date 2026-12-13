"""Analyze Usability Testing metrics (ISO 9241-11 & SUS Brooke 1996) from CSV."""
from __future__ import annotations

import argparse
import csv
import statistics
import sys
from pathlib import Path

SUS_KEYS = [f"sus_q{i}" for i in range(1, 11)]
TASK_PREFIXES = ("t1", "t2", "t3")
TASK_LABELS = {
    "t1": "Tugas 1 (Jadwal Pemupukan)",
    "t2": "Tugas 2 (Baca Modul & Tandai Selesai)",
    "t3": "Tugas 3 (Kuis Budidaya)",
}


def compute_sus(answers: list[int]) -> float:
    """Compute standard SUS score (0-100) from 10 Likert answers (1-5)."""
    if len(answers) != 10:
        raise ValueError(f"Expected 10 SUS answers, got {len(answers)}")
    total = 0
    for idx, val in enumerate(answers, start=1):
        if not 1 <= val <= 5:
            raise ValueError(f"SUS Q{idx} must be between 1 and 5, got {val}")
        # Odd items are positively worded (score - 1); even items are negatively worded (5 - score).
        total += (val - 1) if idx % 2 == 1 else (5 - val)
    return total * 2.5


def interpret_sus(score: float) -> str:
    """Categorize SUS score using Modul 9 thresholds."""
    if score < 68:
        return "Perlu revisi besar (<68)"
    if score <= 80:
        return "Baik dengan minor fix (68-80)"
    return "Sangat baik (>80)"


def parse_non_negative_float(raw: str, field: str, pid: str) -> float:
    value = float(raw)
    if value < 0:
        raise ValueError(f"{pid}.{field} cannot be negative: {value}")
    return value


def parse_binary(raw: str, field: str, pid: str) -> int:
    value = int(raw)
    if value not in (0, 1):
        raise ValueError(f"{pid}.{field} must be 0 or 1, got {value}")
    return value


def load_rows(csv_path: Path) -> list[dict]:
    if not csv_path.exists():
        raise FileNotFoundError(f"File tidak ditemukan: {csv_path}")

    records: list[dict] = []
    with csv_path.open(encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        for row_num, row in enumerate(reader, start=2):
            pid = (row.get("participant_id") or "").strip()
            if not pid:
                continue
            # Skip unfilled template rows cleanly.
            if all((row.get(k) or "").strip() == "" for k in SUS_KEYS):
                continue

            try:
                tasks = {}
                for prefix in TASK_PREFIXES:
                    tasks[prefix] = {
                        "success": parse_binary(row[f"{prefix}_success"], f"{prefix}_success", pid),
                        "time_sec": parse_non_negative_float(row[f"{prefix}_time_sec"], f"{prefix}_time_sec", pid),
                        "clicks": parse_non_negative_float(row[f"{prefix}_clicks"], f"{prefix}_clicks", pid),
                        "errors": parse_non_negative_float(row[f"{prefix}_errors"], f"{prefix}_errors", pid),
                    }
                sus_answers = [int(row[k]) for k in SUS_KEYS]
                sus_score = compute_sus(sus_answers)
            except (KeyError, ValueError) as exc:
                raise ValueError(f"Error pada baris {row_num} ({pid}): {exc}") from exc

            records.append(
                {
                    "participant_id": pid,
                    "age": (row.get("age") or "").strip(),
                    "profile": (row.get("profile") or "").strip(),
                    "tasks": tasks,
                    "sus_score": sus_score,
                    "notes": (row.get("notes") or "").strip(),
                }
            )

    if not records:
        raise ValueError("Belum ada baris peserta yang terisi di file CSV.")
    return records


def format_markdown_report(records: list[dict]) -> str:
    lines: list[str] = []
    lines.append(f"# Ringkasan Hasil Kuantitatif Usability Testing (n = {len(records)} Peserta)\n")

    lines.append("## 1. Ringkasan per Peserta")
    lines.append("| Peserta | T1 (Sukses/Waktu/Klik/Err) | T2 (Sukses/Waktu/Klik/Err) | T3 (Sukses/Waktu/Klik/Err) | Skor SUS |")
    lines.append("|---|---|---|---|---|")
    for r in records:
        cells = []
        for p in TASK_PREFIXES:
            t = r["tasks"][p]
            status = "Ya" if t["success"] == 1 else "Tidak"
            cells.append(f"{status} / {t['time_sec']:.0f}s / {t['clicks']:.0f} / {t['errors']:.0f}")
        lines.append(f"| {r['participant_id']} | {cells[0]} | {cells[1]} | {cells[2]} | {r['sus_score']:.1f} |")

    lines.append("\n## 2. Rata-Rata Metrik per Tugas (ISO 9241-11)")
    lines.append("| Tugas | Task Success Rate | Rata-Rata Waktu | Rata-Rata Klik | Rata-Rata Error |")
    lines.append("|---|---|---|---|---|")
    for p in TASK_PREFIXES:
        success_rate = statistics.mean(r["tasks"][p]["success"] for r in records) * 100
        avg_time = statistics.mean(r["tasks"][p]["time_sec"] for r in records)
        avg_clicks = statistics.mean(r["tasks"][p]["clicks"] for r in records)
        avg_errors = statistics.mean(r["tasks"][p]["errors"] for r in records)
        lines.append(
            f"| {TASK_LABELS[p]} | {success_rate:.1f}% | {avg_time:.1f} detik | {avg_clicks:.1f} | {avg_errors:.1f} |"
        )

    avg_sus = statistics.mean(r["sus_score"] for r in records)
    min_sus = min(r["sus_score"] for r in records)
    max_sus = max(r["sus_score"] for r in records)
    lines.append("\n## 3. Ringkasan Skor SUS (Satisfaction)")
    lines.append(f"- **Rata-rata SUS:** `{avg_sus:.1f}` — **{interpret_sus(avg_sus)}**")
    lines.append(f"- **Rentang Skor:** `{min_sus:.1f}` s.d. `{max_sus:.1f}` (standar industri: `68.0`)")

    return "\n".join(lines)


def run_self_test() -> None:
    # All best answers (odd=5, even=1) -> 100.0
    assert compute_sus([5, 1, 5, 1, 5, 1, 5, 1, 5, 1]) == 100.0
    # All worst answers (odd=1, even=5) -> 0.0
    assert compute_sus([1, 5, 1, 5, 1, 5, 1, 5, 1, 5]) == 0.0
    # All neutral answers (3) -> 50.0
    assert compute_sus([3] * 10) == 50.0
    # Mixed realistic score: odd=[4,4,4,4,4] (15), even=[2,2,2,2,2] (15) -> 30 * 2.5 = 75.0
    assert compute_sus([4, 2, 4, 2, 4, 2, 4, 2, 4, 2]) == 75.0
    assert interpret_sus(67.5).startswith("Perlu revisi besar")
    assert interpret_sus(75.0).startswith("Baik")
    assert interpret_sus(85.0).startswith("Sangat baik")
    print("Self-test analyze_ut.py LOLOS (semua rumus SUS & kategori terverifikasi).")


def main() -> int:
    parser = argparse.ArgumentParser(description="Hitung metrik Usability Testing dan skor SUS.")
    parser.add_argument("csv_file", nargs="?", type=Path, help="Path ke file CSV data peserta uji")
    parser.add_argument("--self-test", action="store_true", help="Jalankan unit test rumus internal")
    args = parser.parse_args()

    if args.self_test:
        run_self_test()
        return 0

    if not args.csv_file:
        parser.print_help()
        return 1

    try:
        records = load_rows(args.csv_file)
    except (FileNotFoundError, ValueError) as exc:
        print(f"GAGAL: {exc}", file=sys.stderr)
        return 1

    print(format_markdown_report(records))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
