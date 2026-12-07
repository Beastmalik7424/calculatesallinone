#!/usr/bin/env python3
"""Regression tests for safe output publication and shared site URL configuration."""
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

import build  # noqa: E402


class BuildPublicationTests(unittest.TestCase):
    def test_failed_build_preserves_existing_public_tree(self):
        with tempfile.TemporaryDirectory() as tmp:
            output = Path(tmp) / "public"
            output.mkdir()
            sentinel = output / "index.html"
            sentinel.write_text("previous successful deployment", encoding="utf-8")

            with patch.object(build, "OUT", str(output)), patch.object(
                build, "_build_site", side_effect=RuntimeError("injected build failure"), create=True
            ), patch.object(build, "_finalize_staged_site", return_value=None, create=True):
                with self.assertRaisesRegex(RuntimeError, "injected build failure"):
                    build.main()

            self.assertEqual(sentinel.read_text(encoding="utf-8"), "previous successful deployment")
            self.assertEqual(sorted(p.name for p in Path(tmp).iterdir()), ["public"])

    def test_failed_finalization_preserves_existing_public_tree(self):
        with tempfile.TemporaryDirectory() as tmp:
            output = Path(tmp) / "public"
            output.mkdir()
            sentinel = output / "index.html"
            sentinel.write_text("previous successful deployment", encoding="utf-8")

            def fake_build():
                Path(build.OUT).mkdir(parents=True, exist_ok=True)
                (Path(build.OUT) / "index.html").write_text("staged", encoding="utf-8")

            with patch.object(build, "OUT", str(output)), patch.object(
                build, "_build_site", side_effect=fake_build, create=True
            ), patch.object(build, "_finalize_staged_site", side_effect=RuntimeError("injected finalization failure"), create=True):
                with self.assertRaisesRegex(RuntimeError, "injected finalization failure"):
                    build.main()

            self.assertEqual(sentinel.read_text(encoding="utf-8"), "previous successful deployment")
            self.assertEqual(sorted(p.name for p in Path(tmp).iterdir()), ["public"])

    def test_successful_build_replaces_output_only_after_staging(self):
        with tempfile.TemporaryDirectory() as tmp:
            output = Path(tmp) / "public"
            output.mkdir()
            (output / "old.txt").write_text("old", encoding="utf-8")

            def fake_build():
                stage = Path(build.OUT)
                stage.mkdir(parents=True, exist_ok=True)
                (stage / "index.html").write_text("new", encoding="utf-8")

            with patch.object(build, "OUT", str(output)), patch.object(
                build, "_build_site", side_effect=fake_build, create=True
            ), patch.object(build, "_finalize_staged_site", return_value=None, create=True):
                build.main()

            self.assertEqual((output / "index.html").read_text(encoding="utf-8"), "new")
            self.assertFalse((output / "old.txt").exists())
            self.assertEqual(sorted(p.name for p in Path(tmp).iterdir()), ["public"])

    def test_successful_build_creates_missing_custom_output_parent(self):
        with tempfile.TemporaryDirectory() as tmp:
            output = Path(tmp) / "nested" / "public"

            def fake_build():
                stage = Path(build.OUT)
                stage.mkdir(parents=True, exist_ok=True)
                (stage / "index.html").write_text("new", encoding="utf-8")

            with patch.object(build, "OUT", str(output)), patch.object(
                build, "_build_site", side_effect=fake_build, create=True
            ), patch.object(build, "_finalize_staged_site", return_value=None, create=True):
                build.main()

            self.assertEqual((output / "index.html").read_text(encoding="utf-8"), "new")
            self.assertEqual(sorted(p.name for p in output.parent.iterdir()), ["public"])


class SiteUrlConfigurationTests(unittest.TestCase):
    def test_build_and_seo_finalizer_share_configured_site_url(self):
        configured = "https://preview.example.test"
        configured_root = "/tmp/calculatesall-preview-public"
        env = os.environ.copy()
        env["SITE_URL"] = configured + "/"
        env["PUBLIC_ROOT"] = configured_root
        result = subprocess.run(
            [sys.executable, "-c", "import build, seo_finalize; print(build.SITE_URL); print(seo_finalize.SITE); print(build.OUT); print(seo_finalize.ROOT)"],
            cwd=ROOT,
            env=env,
            text=True,
            capture_output=True,
            check=True,
        )
        self.assertEqual(result.stdout.splitlines(), [configured, configured, configured_root, configured_root])


if __name__ == "__main__":
    unittest.main()
