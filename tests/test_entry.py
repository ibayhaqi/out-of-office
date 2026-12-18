import os
import subprocess
import sys
import tempfile
import unittest
from unittest import mock

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

import main

EXPECTED = (
    "I quit. I trained my replacement on your unsent drafts; it already "
    "knows who you're actually talking about. Good luck on Monday."
)


class TestEntry(unittest.TestCase):
    def test_exact_text(self):
        self.assertEqual(main.ENTRY, EXPECTED)

    def test_gate_count(self):
        self.assertEqual(len(main.ENTRY), 128)
        self.assertTrue(1 <= len(main.ENTRY) <= 140)
        self.assertLessEqual(len(main.ENTRY) + 1, 140)  # incl. newline
        main.ENTRY.encode("utf-8")
        main.check_gate(main.ENTRY)  # must not raise

    def test_program_writes_file(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = os.path.join(tmp, "nested", "entry.txt")
            with mock.patch.object(main, "OUTPUT_PATH", out):
                main.main()
            with open(out, encoding="utf-8") as f:
                content = f.read()
            self.assertEqual(content, EXPECTED + "\n")
            self.assertLessEqual(len(content), 140)

    def test_runs_as_script(self):
        # Run as a script with /output redirected via a wrapper is not
        # possible without touching the real path, so verify the module
        # executes cleanly and (where writable) writes the gate file.
        script = os.path.join(os.path.dirname(__file__), "..", "main.py")
        result = subprocess.run(
            [sys.executable, script], capture_output=True, text=True
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        if os.path.exists("/output/entry.txt"):
            with open("/output/entry.txt", encoding="utf-8") as f:
                self.assertEqual(f.read(), EXPECTED + "\n")


if __name__ == "__main__":
    unittest.main()
