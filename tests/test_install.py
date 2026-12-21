import contextlib
import io
from pathlib import Path
import tempfile
import unittest

import install


class InstallerTests(unittest.TestCase):
    def setUp(self):
        self.tempdir = tempfile.TemporaryDirectory()
        self.root = Path(self.tempdir.name)
        self.package = self.root / "package"
        (self.package / "claude" / "skills" / "alpha").mkdir(parents=True)
        (self.package / "claude" / "agents").mkdir(parents=True)
        (self.package / "claude" / "CLAUDE.md").write_text("instructions\n")
        (self.package / "claude" / "skills" / "alpha" / "SKILL.md").write_text(
            "skill\n"
        )
        (self.package / "claude" / "agents" / "review.md").write_text("agent\n")
        self.target = self.root / "target"
        self.manifest = install.load_manifest(self.package / "claude")

    def tearDown(self):
        self.tempdir.cleanup()

    def run_install(self, target=None, apply=False, check=False):
        stream = io.StringIO()
        with contextlib.redirect_stdout(stream), contextlib.redirect_stderr(stream):
            code = (
                install.install(target or self.target, self.manifest, apply)
                if not check
                else install.check(target or self.target, self.manifest)
            )
        return code, stream.getvalue()

    def test_preview_is_read_only_then_apply_is_idempotent(self):
        code, output = self.run_install()
        self.assertEqual(code, 0)
        self.assertIn("WOULD COPY", output)
        self.assertFalse(self.target.exists())
        self.assertEqual(self.run_install(apply=True)[0], 0)
        self.assertEqual(self.run_install(check=True)[0], 0)
        self.assertEqual(self.run_install(apply=True)[0], 0)
        self.assertEqual((self.target / "CLAUDE.md").read_text(), "instructions\n")

    def test_conflict_preflight_does_not_partially_copy(self):
        (self.target / "skills" / "alpha").mkdir(parents=True)
        (self.target / "skills" / "alpha" / "SKILL.md").write_text("local\n")
        code, output = self.run_install(apply=True)
        self.assertEqual(code, 2)
        self.assertIn("CONFLICT", output)
        self.assertFalse((self.target / "CLAUDE.md").exists())
        self.assertFalse((self.target / "agents" / "review.md").exists())

    def test_skip_instructions(self):
        manifest = install.load_manifest(
            self.package / "claude", skip_instructions=True
        )
        self.assertEqual(
            {entry.relative.as_posix() for entry in manifest},
            {"skills/alpha/SKILL.md", "agents/review.md"},
        )
        self.assertEqual(install.install(self.target, manifest, True), 0)
        self.assertFalse((self.target / "CLAUDE.md").exists())

    def test_source_symlink_is_rejected(self):
        link = self.package / "claude" / "skills" / "alpha" / "link.md"
        try:
            link.symlink_to(self.package / "claude" / "CLAUDE.md")
        except OSError as exc:
            self.skipTest(str(exc))
        with self.assertRaises(install.InstallError):
            install.load_manifest(self.package / "claude")

    def test_target_symlink_is_rejected(self):
        self.target.mkdir()
        try:
            (self.target / "skills").symlink_to(
                self.root / "elsewhere", target_is_directory=True
            )
        except OSError as exc:
            self.skipTest(str(exc))
        with self.assertRaises(install.InstallError):
            install.install(self.target, self.manifest, False)

    def test_existing_partial_or_extended_skill_refuses_merge(self):
        skill = self.target / "skills" / "alpha"
        skill.mkdir(parents=True)
        self.assertEqual(self.run_install(apply=True)[0], 2)
        (skill / "SKILL.md").write_text("skill\n")
        (skill / "custom.md").write_text("local\n")
        self.assertEqual(self.run_install(apply=True)[0], 2)
        self.assertFalse((self.target / "CLAUDE.md").exists())

    def test_unrelated_settings_survive(self):
        self.target.mkdir()
        settings = self.target / "settings.json"
        settings.write_bytes(b"{}")
        self.assertEqual(self.run_install(apply=True)[0], 0)
        self.assertEqual(settings.read_bytes(), b"{}")

    def test_non_directory_parent_fails_before_any_write(self):
        self.target.mkdir()
        (self.target / "agents").write_bytes(b"occupied")
        self.assertEqual(self.run_install(apply=True)[0], 2)
        self.assertFalse((self.target / "CLAUDE.md").exists())

    def test_check_reports_missing_and_different(self):
        self.assertEqual(self.run_install(check=True)[0], 1)
        self.target.mkdir()
        (self.target / "CLAUDE.md").write_text("changed\n")
        self.assertEqual(self.run_install(check=True)[0], 1)


if __name__ == "__main__":
    unittest.main()
