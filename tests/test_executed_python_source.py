"""Exercise the executed-source audit with a disposable timestamp cache."""

import hashlib
import json
import os
from pathlib import Path
import py_compile
import subprocess
import sys
import tempfile
import unittest


RUN_REPLAY = """
import hashlib
import json
from pathlib import Path
import sys

root = Path(sys.argv[1])
sys.path.insert(0, str(root))
import replay_case

selected = root / "replay_case.py"
if Path(replay_case.__file__) != selected:
    raise SystemExit("unexpected module import path")
actual = replay_case.evaluate()
expected = int(sys.argv[2])
if actual != expected:
    raise SystemExit(f"expected {expected}, observed {actual}")
print(json.dumps({
    "checked_value": actual,
    "reported_source_sha256": hashlib.sha256(selected.read_bytes()).hexdigest(),
}))
"""


class ExecutedPythonSourceTests(unittest.TestCase):
    def run_replay(self, root, expected):
        return subprocess.run(
            [sys.executable, "-I", "-B", "-c", RUN_REPLAY, str(root), str(expected)],
            capture_output=True,
            text=True,
        )

    @unittest.skipUnless(sys.implementation.name == "cpython", "CPython cache control")
    def test_same_timestamp_cache_and_source_only_control(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory).resolve()
            source = root / "replay_case.py"
            source.write_bytes(b"def evaluate():\n    return 7\n")
            cache = root / "__pycache__" / f"replay_case.{sys.implementation.cache_tag}.pyc"
            py_compile.compile(
                str(source), cfile=str(cache), optimize=0, doraise=True,
                invalidation_mode=py_compile.PycInvalidationMode.TIMESTAMP,
            )
            saved_stat = source.stat()
            changed = b"def evaluate():\n    return 9\n"
            self.assertEqual(len(changed), saved_stat.st_size)
            source.write_bytes(changed)
            os.utime(source, ns=(saved_stat.st_atime_ns, saved_stat.st_mtime_ns))

            naive = self.run_replay(root, 7)
            self.assertEqual(naive.returncode, 0, naive.stderr)
            receipt = json.loads(naive.stdout)
            reported = hashlib.sha256(changed).hexdigest()
            self.assertEqual(receipt["reported_source_sha256"], reported)
            self.assertEqual(receipt["checked_value"], 7)

            selected = root / "source-only"
            selected.mkdir()
            (selected / source.name).write_bytes(source.read_bytes())
            self.assertFalse((selected / "__pycache__").exists())

            adverse = self.run_replay(selected, 7)
            self.assertEqual(adverse.returncode, 1, adverse.stderr)
            self.assertEqual(adverse.stdout, "")
            self.assertIn("expected 7, observed 9", adverse.stderr)

            positive = self.run_replay(selected, 9)
            self.assertEqual(positive.returncode, 0, positive.stderr)
            self.assertEqual(
                json.loads(positive.stdout),
                {"checked_value": 9, "reported_source_sha256": reported},
            )
