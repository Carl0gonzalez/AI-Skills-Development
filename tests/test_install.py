from pathlib import Path
import importlib.util
import tempfile
import unittest

spec = importlib.util.spec_from_file_location("installer", Path(__file__).resolve().parents[1] / "install.py")
installer = importlib.util.module_from_spec(spec)
spec.loader.exec_module(installer)

class Installer(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.home = Path(self.temp.name)

    def test_dry_run_install_repeat_and_uninstall(self):
        installer.run(self.home)
        self.assertFalse((self.home / ".agents").exists())
        installer.run(self.home, apply=True)
        entries = installer.plan(self.home)
        self.assertEqual(len(entries), 7)
        times = {dest: dest.lstat().st_mtime_ns for _,dest in entries}
        installer.run(self.home, apply=True)
        self.assertEqual(times, {dest: dest.lstat().st_mtime_ns for _,dest in entries})
        installer.run(self.home, apply=True, uninstall=True)
        self.assertTrue(all(not dest.is_symlink() for _,dest in entries))

    def test_upgrade_preserves_previous_five_or_six_links(self):
        old = ("software-architecture", "backend-development", "frontend-development",
               "software-quality-gate", "software-security-review")
        for prior in (old, old + ("web-release-gate",)):
            with self.subTest(prior=prior), tempfile.TemporaryDirectory() as temp:
                home = Path(temp)
                base = home / ".agents/skills"
                base.mkdir(parents=True)
                for name in prior:
                    (base / name).symlink_to(installer.ROOT / "skills" / name, target_is_directory=True)
                previous = {name: (base / name).lstat().st_mtime_ns for name in prior}
                installer.run(home, apply=True)
                self.assertEqual(set(installer.NAMES), {p.name for p in base.iterdir()})
                self.assertEqual((base / "ui-design-system").resolve(),
                                 (installer.ROOT / "skills/ui-design-system").resolve())
                self.assertEqual(previous, {name: (base / name).lstat().st_mtime_ns for name in prior})

    def test_new_skill_conflict_preserves_existing_links_and_blocks_upgrade(self):
        base = self.home / ".agents/skills"
        base.mkdir(parents=True)
        for name in installer.NAMES[:-1]:
            (base / name).symlink_to(installer.ROOT / "skills" / name, target_is_directory=True)
        before = {name: (base / name).lstat().st_mtime_ns for name in installer.NAMES[:-1]}
        collision = base / "ui-design-system"
        collision.mkdir()
        (collision / "SKILL.md").write_text("personal")
        with self.assertRaises(ValueError):
            installer.run(self.home, apply=True)
        self.assertEqual((collision / "SKILL.md").read_text(), "personal")
        self.assertEqual(before, {name: (base / name).lstat().st_mtime_ns for name in installer.NAMES[:-1]})

    def test_installer_inventory_matches_skill_directories(self):
        available = {p.parent.name for p in (installer.ROOT / "skills").glob("*/SKILL.md")}
        self.assertEqual(set(installer.NAMES), available)
        self.assertEqual(len(installer.NAMES), len(set(installer.NAMES)))

    def test_conflict_blocks_all_creations(self):
        collision = self.home / ".agents/skills" / installer.NAMES[2]
        collision.mkdir(parents=True)
        (collision / "SKILL.md").write_text("personal")
        with self.assertRaises(ValueError):
            installer.run(self.home, apply=True)
        self.assertEqual((collision / "SKILL.md").read_text(), "personal")
        self.assertFalse((collision.parent / installer.NAMES[0]).exists())

    def test_legacy_duplicate_refused(self):
        legacy = self.home / ".codex/skills" / installer.NAMES[0]
        legacy.parent.mkdir(parents=True)
        legacy.symlink_to(self.home / "missing")
        with self.assertRaises(ValueError):
            installer.run(self.home, apply=True)
        self.assertTrue(legacy.is_symlink())

    def test_symlink_directory_refused(self):
        (self.home / ".agents").symlink_to(self.home / "external")
        with self.assertRaises(ValueError):
            installer.run(self.home, apply=True)
        self.assertFalse((self.home / "external").exists())

if __name__ == "__main__":
    unittest.main()
