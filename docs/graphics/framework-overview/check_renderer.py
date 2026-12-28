"""Regression checks for the optional documentation renderer (MPL-2.0).

Run: python docs/graphics/framework-overview/check_renderer.py
Requires the same optional Pillow dependency as render.py. All output and
intentional tampering stay in a temporary directory, which is cleaned up.
Normal and optimized Python must reject mismatched artifacts. These checks
cover this documentation tool only; they do not restore METAPAT's removed
runtime test suite or establish any semantic/empirical claim.
"""
from __future__ import annotations

from io import BytesIO
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

from PIL import Image

RENDERER = Path(__file__).resolve().with_name("render.py")


class RendererChecks(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.temporary = tempfile.TemporaryDirectory(prefix="metapat-gif-check-")
        cls.addClassCleanup(cls.temporary.cleanup)
        cls.out = Path(cls.temporary.name)
        result = subprocess.run(
            [sys.executable, str(RENDERER), "--out-dir", str(cls.out)],
            text=True, capture_output=True,
        )
        if result.returncode != 0:
            raise RuntimeError(result.stdout + result.stderr)

    def check(self, optimized: bool) -> subprocess.CompletedProcess[str]:
        flags = ["-O"] if optimized else []
        return subprocess.run(
            [sys.executable, *flags, str(RENDERER), "--out-dir", str(self.out), "--check"],
            text=True, capture_output=True,
        )

    def rejects(self, filename: str, changed: bytes, expected_error: str) -> None:
        path = self.out / filename
        original = path.read_bytes()
        try:
            path.write_bytes(changed)
            for optimized in (False, True):
                with self.subTest(file=filename, optimized=optimized):
                    result = self.check(optimized)
                    self.assertNotEqual(result.returncode, 0, "Damaged artifact was accepted")
                    self.assertTrue(
                        expected_error in result.stderr or "AssertionError" in result.stderr,
                        "Unexpected rejection: " + result.stderr,
                    )
        finally:
            path.write_bytes(original)

    def test_valid_assets(self) -> None:
        for optimized in (False, True):
            with self.subTest(optimized=optimized):
                result = self.check(optimized)
                self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_transcript_mismatch(self) -> None:
        data = (self.out / "transcript.md").read_bytes() + b"Unexpected content.\n"
        self.rejects("transcript.md", data, "Transcript does not match the storyboard")

    def test_stale_validation_record(self) -> None:
        data = json.loads((self.out / "validation.json").read_text())
        data["total_duration_ms"] += 1
        self.rejects("validation.json", (json.dumps(data) + "\n").encode(), "Validation record is stale")

    def test_changed_png(self) -> None:
        with Image.open(self.out / "panel-01.png") as image:
            changed = image.convert("RGB")
        changed.putpixel((0, 0), (255, 0, 255))
        data = BytesIO()
        changed.save(data, format="PNG")
        self.rejects("panel-01.png", data.getvalue(), "PNG panel 0 does not match its render")

    def test_loop_extension(self) -> None:
        frames = []
        durations = []
        with Image.open(self.out / "overview.gif") as image:
            for index in range(image.n_frames):
                image.seek(index)
                frames.append(image.convert("RGB"))
                durations.append(image.info["duration"])
        data = BytesIO()
        frames[0].save(data, format="GIF", save_all=True, append_images=frames[1:],
                       duration=durations, loop=0, disposal=2)
        self.rejects("overview.gif", data.getvalue(), "GIF unexpectedly repeats automatically")


if __name__ == "__main__":
    unittest.main(verbosity=2)
