#!/usr/bin/env python3
"""Helper to log an autoresearch iteration and update progress.png."""
import csv
import datetime
import sys
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parent
TSV = ROOT / "autoresearch-results.tsv"
RES_MD = ROOT / "research.md"
LOG_MD = ROOT / "research_log.md"
PNG = ROOT / "progress.png"

def main():
    # args: iter_num hypothesis score status notes
    it = int(sys.argv[1])
    hyp = sys.argv[2]
    score = float(sys.argv[3])
    status = sys.argv[4]  # baseline | kept | reverted | guard_violation
    notes = sys.argv[5] if len(sys.argv) > 5 else ""
    now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M")

    # 1. TSV
    header = ["iteration", "hypothesis", "score", "status", "timestamp", "notes"]
    rows = []
    if TSV.exists():
        with TSV.open("r", encoding="utf-8", newline="") as f:
            rows = list(csv.DictReader(f, delimiter="\t"))
    rows.append({
        "iteration": str(it),
        "hypothesis": hyp,
        "score": f"{score:.2f}",
        "status": status,
        "timestamp": now,
        "notes": notes,
    })
    with TSV.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=header, delimiter="\t")
        w.writeheader()
        w.writerows(rows)

    # 2. research.md History table
    md_text = RES_MD.read_text(encoding="utf-8")
    row_line = f"| {it} | {hyp} | {score:.2f} | {status} | {now} |\n"
    RES_MD.write_text(md_text + row_line, encoding="utf-8")

    # 3. research_log.md
    log_entry = f"## Iteration {it} — {status.upper()} (score: {score:.2f})\n- **Time:** {now}\n- **Hypothesis / Change:** {hyp}\n- **Notes:** {notes}\n\n"
    with LOG_MD.open("a", encoding="utf-8") as f:
        f.write(log_entry)

    # 4. progress.png
    xs = [int(r["iteration"]) for r in rows]
    ys = [float(r["score"]) for r in rows]
    statuses = [r["status"] for r in rows]

    best_env = []
    cur_best = -1e9
    for y, st in zip(ys, statuses):
        if st in ("baseline", "kept"):
            cur_best = max(cur_best, y)
        best_env.append(cur_best if cur_best > -1e8 else y)

    plt.figure(figsize=(8, 4.2), dpi=140)
    plt.style.use("dark_background")
    plt.plot(xs, best_env, color="#22C55E", linewidth=2.0, label="Best-so-far")
    for x, y, st in zip(xs, ys, statuses):
        if st in ("baseline", "kept"):
            plt.scatter([x], [y], color="#22C55E", s=65, zorder=5)
        else:
            plt.scatter([x], [y], facecolors="none", edgecolors="#F97316", s=65, linewidths=1.8, zorder=5)
    plt.axhline(90.0, color="#38BDF8", linestyle="--", linewidth=1.2, label="Target (90.0)")
    plt.title("Autoresearch: Choice Bar Ergonomic & Cognitive-Load Score")
    plt.xlabel("Iteration")
    plt.ylabel("Score (0–100)")
    plt.ylim(0, 105)
    plt.xticks(xs)
    plt.grid(alpha=0.2)
    plt.legend(loc="lower right")
    plt.tight_layout()
    plt.savefig(PNG)
    plt.close()

if __name__ == "__main__":
    main()
