"""Unit tests for the protected dependency install."""

import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

from django_kickstart import venv_utils


class TestProtectedInstall(unittest.TestCase):
    """The automatic install skips brand-new releases whenever pip can."""

    def _install_command(self, pip_help):
        with tempfile.TemporaryDirectory() as tmp:
            project = Path(tmp)
            (project / "requirements.txt").write_text("Django\n", encoding="utf-8")
            python = venv_utils._get_venv_python(project / "venv")
            python.parent.mkdir(parents=True)
            python.touch()
            with patch.object(venv_utils.subprocess, "run", return_value=SimpleNamespace(stdout=pip_help)) as run:
                self.assertTrue(venv_utils.create_virtualenv(project))
            return run.call_args_list[-1].args[0]

    def test_skips_new_releases(self):
        command = self._install_command("  --uploaded-prior-to <datetime>")
        self.assertIn("--uploaded-prior-to", command)

    def test_old_pip_still_installs(self):
        command = self._install_command("")
        self.assertNotIn("--uploaded-prior-to", command)
        self.assertIn("-r", command)


if __name__ == "__main__":
    unittest.main()
