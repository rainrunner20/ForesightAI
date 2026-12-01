import contextlib
import io
import json
import os
from pathlib import Path
import tempfile
import time
import unittest

import run_pilot


class TestPilotRunner(unittest.TestCase):
    def test_cells_share_state_and_restore_environment(self):
        cwd = Path.cwd()
        original = os.environ.get("FORESIGHT_TERMINAL")
        with tempfile.TemporaryDirectory() as tmp:
            nb = Path(tmp) / "fixture.ipynb"
            nb.write_text(json.dumps({"cells": [
                {"cell_type": "markdown", "source": "ignore"},
                {"cell_type": "code", "source": ["#@title Configuration (defaults are recommended)\n", "x = 40\n"]},
                {"cell_type": "code", "source": "x += 2"},
            ]}), encoding="utf-8")
            with contextlib.redirect_stdout(io.StringIO()):
                state = run_pilot.run_notebook(nb)
            self.assertEqual(state["x"], 42)
        self.assertEqual(Path.cwd(), cwd)
        self.assertEqual(os.environ.get("FORESIGHT_TERMINAL"), original)

    def test_progress_reflects_saved_rows(self):
        rows = [{"suite": "A", "case_id": "test", "condition": "neutral", "turn": 1, "seconds": 2}] * 28
        output = run_pilot.snapshot(Path("."), rows, time.time())
        self.assertIn("28/56 (50%)", output)
        self.assertIn("rough inference ETA", output)
        self.assertIn("last saved: A | test", output)
        self.assertIn("0/56", run_pilot.snapshot(Path("."), [], time.time()))


if __name__ == "__main__":
    unittest.main()
