"""Recompute observed results without invoking Antigravity."""
import argparse
import json
from pathlib import Path

from common import ROOT, DIGEST, MODEL, starter_files


def delta(row, window):
    if window + "_before" not in row:
        return None
    return row[window + "_before"] - row[window + "_after"]


def display(value):
    return "n/a" if value is None else f"{100 * value:.4f}"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("files", nargs="*", type=Path, help="Optional measurement JSON files")
    parser.add_argument("--extrapolate", action="store_true", help="Show hypothetical weekly equivalents")
    args = parser.parse_args()
    starter_files()
    rows = []
    for path in args.files or [ROOT / "results" / "pilot.json"]:
        record = json.loads(path.read_text())
        if record["starter_sha256"] != DIGEST or record["requested_model"] != MODEL:
            raise ValueError("Different starter or requested model")
        rows.extend(record["runs"])
    print("Plan       Wall (s)   CLI (s)     Tokens   Weekly (pp)   Five-hour (pp)")
    for row in rows:
        weekly, five = delta(row, "weekly"), delta(row, "5h")
        print(f"{row['plan']:<10} {row['elapsed_seconds']:8.2f} {row['cli_seconds']:9.2f}"
              f" {row['total_tokens']:10,} {display(weekly):>13} {display(five):>16}")
        if args.extrapolate and weekly is not None and weekly > 0:
            print(f"  Hypothetical only: {1/weekly:.1f} such runs or "
                  f"{row['total_tokens']/weekly/1e6:.2f}M equivalent tokens per full week")
    if len(rows) == 3 and {r["plan"] for r in rows} == {"free", "trial", "paid"}:
        times = {r["plan"]: r["elapsed_seconds"] for r in rows}
        if min(times.values()) > 0:
            for label in ("trial", "paid"):
                print(f"Free elapsed / {label} elapsed = {times['free']/times[label]:.2f}x")


if __name__ == "__main__":
    main()
