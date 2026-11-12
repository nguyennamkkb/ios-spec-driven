"""One sample spec proves the chain for both platforms: it scans clean and is ready to build
with the ios profile and, with Android's larger touch target, with the android profile."""

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import test_ios_spec_trace as base  # noqa: E402
from test_vocabulary import neutral, with_prd  # noqa: E402


def sample(platform):
    files = neutral(base.build())
    if platform == "android":
        files = with_prd(files, "targets:", "platforms: android\ntargets:")
        files["02-design-direction.md"] = files["02-design-direction.md"].replace(
            "| Touch target | 44 px |", "| Touch target | 48 px |")
    return files


class MobileSample(unittest.TestCase):
    scan = base.TraceScan.scan

    def check(self, platform, *cmd):
        res = self.scan(sample(platform), *cmd)
        self.assertEqual(0, res.returncode, res.stdout)
        self.assertNotIn("[deprecated]", res.stdout)
        return res

    def test_ios_sample_scans_clean(self):
        self.check("ios")

    def test_android_sample_scans_clean(self):
        self.check("android")

    def test_ios_sample_is_ready(self):
        self.assertIn("READY", self.check("ios", "ready").stdout)

    def test_android_sample_is_ready(self):
        self.assertIn("READY", self.check("android", "ready").stdout)


if __name__ == "__main__":
    unittest.main()
