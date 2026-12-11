"""Run browser helper fixtures locally and on GitHub runners with Node.js."""

import shutil
import subprocess
import unittest

from scripts.solutions import ROOT


class BrowserFixtureTests(unittest.TestCase):
    @unittest.skipUnless(shutil.which("node"), "Optional browser tests require Node.js 18+")
    def test_browser_outcomes(self):
        version = subprocess.check_output(["node", "--version"], text=True)
        if int(version.lstrip("v").split(".")[0]) < 18:
            self.skipTest("Optional browser tests require Node.js 18+")
        run = subprocess.run(["node", "--test", "tests/browser_judge.test.js"], cwd=ROOT,
                             text=True, capture_output=True)
        self.assertEqual(run.returncode, 0, run.stdout + run.stderr)
