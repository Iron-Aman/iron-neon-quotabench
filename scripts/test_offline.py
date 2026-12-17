"""Offline regression checks. No account, network, or agent needed."""
import json
import subprocess
import sys
import unittest

from common import DIGEST, MODEL, ROOT, STARTER, metrics, remaining, starter_files
from report import delta


class Pilot(unittest.TestCase):
    def test_template(self):
        self.assertEqual(len(starter_files()), 12)
        run = subprocess.run([sys.executable, "-B", "-m", "unittest", "discover", "-s", "tests", "-q"],
                             cwd=STARTER, text=True, capture_output=True)
        self.assertEqual(run.returncode, 1)
        self.assertIn("Ran 200 tests", run.stderr)
        self.assertEqual(run.stderr.count("raise NotImplementedError"), 200)

    def test_pilot(self):
        data = json.loads((ROOT / "results" / "pilot.json").read_text())
        self.assertEqual((data["starter_sha256"], data["requested_model"]), (DIGEST, MODEL))
        self.assertEqual([r["plan"] for r in data["runs"]], ["paid", "trial", "free"])
        for row, weekly, five in zip(data["runs"], [0.0986, 0.1905, 5.3902], [0.3945, 0.7621, None]):
            self.assertEqual(round(100 * delta(row, "weekly"), 4), weekly)
            value = delta(row, "5h")
            self.assertEqual(None if value is None else round(100 * value, 4), five)
            self.assertEqual(row["input_tokens"] + row["output_tokens"], row["total_tokens"])

    def test_sanitization(self):
        snapshot = {"status": "SUCCESS", "command": {"data": {"groups": [{"buckets": [
            {"id": "gemini-weekly", "remaining_fraction": 0.9, "reset_time": "private"}]}]}}}
        result = {"status": "SUCCESS", "conversation_id": "private", "response": "private",
                  "duration_seconds": 1, "num_turns": 1, "usage": {
                      "total_tokens": 5, "input_tokens": 4, "output_tokens": 1,
                      "cache_read_tokens": 0, "thinking_tokens": 0, "extra": "private"}}
        self.assertNotIn("private", json.dumps(metrics(snapshot, snapshot, result, 2)))
        result["usage"]["input_tokens"] = "private"
        with self.assertRaises(ValueError):
            metrics(snapshot, snapshot, result, 2)
        with self.assertRaises(ValueError):
            remaining({"status": "ERROR"})


if __name__ == "__main__":
    unittest.main()
