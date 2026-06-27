import sys
from pathlib import Path
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from container_baseline_linter.cli import lint_dockerfile, lint_kubernetes_manifest


class ContainerBaselineTests(unittest.TestCase):
    def test_dockerfile_flags_root_and_latest(self):
        titles = {finding["title"] for finding in lint_dockerfile("FROM python:latest\nCMD true\n")}
        self.assertIn("Unpinned base image", titles)
        self.assertIn("Container runs as root", titles)

    def test_kubernetes_flags_privileged(self):
        findings = lint_kubernetes_manifest({"spec": {"containers": [{"securityContext": {"privileged": True}}]}})
        self.assertEqual(findings[0]["title"], "Privileged container")


if __name__ == "__main__":
    unittest.main()
