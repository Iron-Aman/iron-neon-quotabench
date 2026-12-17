"""Run ALGO-20 once on the currently authenticated CLI account."""
import argparse
import datetime
import json
import os
import re
import shutil
import subprocess
import time

from common import DIGEST, LABELS, MODEL, ROOT, metrics, remaining, starter_files


def capture(exe, work, name, args, timeout):
    out = work.parent
    stdout = out / (name + ".json")
    start = time.monotonic()
    with stdout.open("xb") as output, (out / (name + ".stderr.txt")).open("xb") as errors:
        proc = subprocess.run([exe, *args], cwd=work, stdin=subprocess.DEVNULL,
                              stdout=output, stderr=errors, timeout=timeout)
    elapsed = round(time.monotonic() - start, 2)
    if proc.returncode:
        raise SystemExit(f"{name} failed (exit {proc.returncode}). Inspect the private logs.")
    return json.loads(stdout.read_bytes()), elapsed


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("plan", choices=LABELS, nargs="?")
    parser.add_argument("--check", action="store_true", help="Offline starter check only")
    args = parser.parse_args()
    files = starter_files()
    if args.check:
        print("Verified ALGO-20 v1:", DIGEST)
        return
    if not args.plan:
        parser.error("Specify a plan label or --check")
    exe = shutil.which("agy")
    if not exe:
        raise SystemExit("Antigravity CLI (agy) is required for a live run.")
    print("This label does not switch accounts. Check login, quota billing and overages.")
    print("One sandboxed auto-mode task will use quota and may execute generated code.")
    if input(f"Type {args.plan} to start: ").strip() != args.plan:
        raise SystemExit("Cancelled.")
    os.umask(0o077)
    out = ROOT / "private-runs" / args.plan / datetime.datetime.now().strftime("%Y%m%d-%H%M%S-%f")
    out.mkdir(parents=True)
    work = out / "work"
    for rel, body in files.items():
        dest = work / rel
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_bytes(body)
    print("Private run directory:", out, flush=True)
    version = subprocess.check_output([exe, "--version"], text=True, timeout=20).strip()
    before, _ = capture(exe, work, "before", ["usage", "--json"], 60)
    remaining(before)
    flags = ["--model", MODEL, "--mode", "auto", "--sandbox", "--disable-slash-commands",
             "--print-timeout", "10m", "--output-format", "json", "-p",
             (work / "PROMPT.txt").read_text().strip()]
    try:
        result, elapsed = capture(exe, work, "conversation", flags, 660)
    finally:
        after, _ = capture(exe, work, "after", ["usage", "--json"], 60)
    for rel, body in files.items():
        if len(rel.parts) > 1 or rel.suffix != ".py":
            path = work / rel
            if path.is_symlink() or not path.is_file() or path.read_bytes() != body:
                raise SystemExit("Instructions or tests changed. Inspect the work copy.")
    row = {"plan": args.plan, **metrics(before, after, result, elapsed)}
    report = {"cli_version": version if re.fullmatch(r"[0-9]+\.[0-9]+\.[0-9]+", version) else "unknown",
              "requested_model": MODEL, "starter_sha256": DIGEST, "runs": [row]}
    target = out / "measurement.json"
    with target.open("x") as f:
        json.dump(report, f, indent=2)
        f.write("\n")
    print("Measurement saved. Test outcome still requires independent verification.")
    print(target)


if __name__ == "__main__":
    main()
