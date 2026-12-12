import os
from pathlib import Path
import subprocess
import tempfile
import unittest


class PinnedInputs(unittest.TestCase):
    def test_listing_uses_historical_tree(self):
        with tempfile.TemporaryDirectory() as tmp:
            gh = Path(tmp) / "gh"
            gh.write_text('#!/bin/sh\necho "$@" >> "$LOG"\nexit 1\n')
            gh.chmod(0o700)
            log = Path(tmp) / "log"
            subprocess.run(
                ["scripts/fetch_kit.sh"],
                cwd=Path(__file__).resolve().parents[1],
                env=dict(os.environ, PATH=tmp + ":" + os.environ["PATH"], LOG=str(log)),
                capture_output=True,
                check=False,
            )
            self.assertIn(
                "/git/trees/afc26fdd2199844bf7dff23879739e941fa81107?", log.read_text()
            )
