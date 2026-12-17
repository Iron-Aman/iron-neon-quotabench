"""ALGO-20 workload identity and public measurement fields."""
import hashlib
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
STARTER = ROOT / "ALGO-20"
MODEL = "gemini-4-hydrogen-medium"
DIGEST = "ddfe988342eaf6184955799da18458cf3356c87e88ba6c91b99d3ba7a4c739e9"
LABELS = ("free", "trial", "paid")
TOKENS = ("input_tokens", "output_tokens", "thinking_tokens", "cache_read_tokens", "total_tokens")


def starter_files():
    digest = hashlib.sha256()
    files = {}
    for path in sorted(STARTER.rglob("*")):
        if path.is_symlink():
            raise ValueError("Unexpected symlink in template")
        if not path.is_file() or path.name == ".DS_Store" or "__pycache__" in path.parts:
            continue
        rel = path.relative_to(STARTER)
        files[rel] = path.read_bytes()
        digest.update(rel.as_posix().encode() + b"\0" + hashlib.sha256(files[rel]).digest())
    if digest.hexdigest() != DIGEST:
        raise ValueError("Starter differs from the ALGO-20 v1 template")
    return files


def remaining(snapshot):
    """Extract only Gemini percentages. Never export account details or reset times."""
    if snapshot.get("status") != "SUCCESS":
        raise ValueError("No successful quota snapshot")
    values = {}
    for group in snapshot["command"]["data"]["groups"]:
        for bucket in group["buckets"]:
            key = bucket["id"]
            if key in ("gemini-weekly", "gemini-5h"):
                value = bucket["remaining_fraction"]
                if type(value) not in (int, float) or not 0 <= value <= 1 or key in values:
                    raise ValueError("Invalid or duplicate quota bucket")
                values[key] = value
    if "gemini-weekly" not in values:
        raise ValueError("Missing Gemini weekly quota")
    return values


def metrics(before, after, result, elapsed):
    """Allowlist numeric values only. No free-form CLI output in public results."""
    start, end = remaining(before), remaining(after)
    if start.keys() != end.keys() or result.get("status") != "SUCCESS":
        raise ValueError("Incomplete run or mismatched quota windows")
    data = {"elapsed_seconds": elapsed, "cli_seconds": result["duration_seconds"],
            "turns": result["num_turns"]}
    for key in TOKENS:
        data[key] = result["usage"][key]
    for window in ("weekly", "5h"):
        key = "gemini-" + window
        if key in start:
            data[window + "_before"] = start[key]
            data[window + "_after"] = end[key]
    if any(type(v) not in (int, float) or not math.isfinite(v) or v < 0 for v in data.values()):
        raise ValueError("Expected nonnegative numeric measurements")
    return data
