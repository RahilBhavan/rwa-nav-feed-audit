import contextlib
from io import StringIO
from pathlib import Path
import sys
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import spiko_ustbl


class SpikoCaptureCliTests(unittest.TestCase):
    def test_capture_defaults_to_ignored_data(self):
        with patch.object(sys, "argv", ["spiko_ustbl", "capture"]), \
                patch.object(spiko_ustbl, "capture") as capture, \
                patch.object(spiko_ustbl, "replay", return_value={}) as replay, \
                contextlib.redirect_stdout(StringIO()):
            spiko_ustbl.main()
        expected = spiko_ustbl.ROOT / "data" / "spiko-ustbl" / "capture.json"
        capture.assert_called_once_with(spiko_ustbl.fh.RPC, expected)
        replay.assert_called_once_with(expected)

    def test_capture_refuses_to_replace_replay_fixture(self):
        with patch.object(sys, "argv", ["spiko_ustbl", "capture", "--fixture", str(spiko_ustbl.FIXTURE)]), \
                patch.object(spiko_ustbl, "capture") as capture, \
                contextlib.redirect_stderr(StringIO()) as errors:
            with self.assertRaises(SystemExit) as result:
                spiko_ustbl.main()
        self.assertEqual(result.exception.code, 2)
        self.assertIn("capture requires a new fixture path", errors.getvalue())
        capture.assert_not_called()
