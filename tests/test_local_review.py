from pathlib import Path
import os
import secrets
import shutil
import string
import subprocess
import sys
import tempfile
import unittest

RUNNER = Path(__file__).resolve().parents[1] / "skills/software-security-review/scripts/local_review.py"

def available(name):
    p = Path.home() / ".local/bin" / name
    return bool(shutil.which(name) or (p.is_file() and os.access(p, os.X_OK)))

@unittest.skipUnless(available("gitleaks") and available("semgrep"), "Local Gitleaks and Semgrep required")
class Review(unittest.TestCase):
    def setup_repo(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        root = Path(temp.name)
        self.git(root, "init", "-q")
        self.git(root, "config", "user.email", "fixture@example.invalid")
        self.git(root, "config", "user.name", "Fixture")
        return root

    def git(self, root, *args):
        subprocess.run(["git", "-C", str(root), *args], check=True,
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

    def scan(self, root, *args):
        return subprocess.run([sys.executable, str(RUNNER), str(root), *args],
                              text=True, capture_output=True, timeout=700)

    def test_local_multistack_and_redaction(self):
        root = self.setup_repo()
        (root / "safe.py").write_text('def safe(db, v):\n    db.execute("SELECT * FROM t WHERE id = ?", (v,))\n')
        (root / "safe.js").write_text('function safe(db, v) { return db.query("SELECT * FROM t WHERE id = $1", [v]); }\n')
        (root / "Safe.java").write_text('class Safe { void f(DB db) { db.prepareStatement("SELECT * FROM t WHERE id=?"); }}')
        self.git(root, "add", ".")
        self.git(root, "commit", "-qm", "safe")
        result = self.scan(root)
        self.assertEqual(result.returncode, 0, result.stdout)
        fake = "ghp_" + "".join(secrets.choice(string.ascii_letters + string.digits) for _ in range(36))
        (root / "sample.env").write_text("GITHUB_TOKEN=" + fake)
        (root / "risky.py").write_text('def risky(db, v):\n    db.execute("SELECT * FROM t WHERE id = " + v)\n    eval(v)\n')
        (root / "risky.js").write_text('function risky(db,v) { db.query("SELECT * FROM t WHERE id = " + v); eval(v); }')
        (root / "Risky.java").write_text('class Risky { void f(DB db,String v) { db.prepareStatement("SELECT * FROM t WHERE id=" + v); }}')
        result = self.scan(root)
        self.assertEqual(result.returncode, 1, result.stdout)
        for name in ("github-pat","software-python-dynamic-sql","software-python-unsafe-execution",
                     "software-js-dynamic-sql","software-js-dynamic-code","software-java-dynamic-sql"):
            self.assertIn(name, result.stdout)
        self.assertNotIn(fake, result.stdout + result.stderr)
        self.assertNotIn("SELECT * FROM", result.stdout + result.stderr)

    def test_history_detection_after_removal(self):
        root = self.setup_repo()
        fake = "ghp_" + "".join(secrets.choice(string.ascii_letters + string.digits) for _ in range(36))
        (root / "sample.env").write_text("GITHUB_TOKEN=" + fake)
        self.git(root, "add", ".")
        self.git(root, "commit", "-qm", "fixture")
        self.git(root, "rm", "sample.env")
        (root / "safe.py").write_text('print("example")')
        self.git(root, "add", ".")
        self.git(root, "commit", "-qm", "clean")
        current = self.scan(root)
        self.assertEqual(current.returncode, 0, current.stdout)
        history = self.scan(root, "--history")
        self.assertEqual(history.returncode, 1, history.stdout)
        self.assertIn("Gitleaks/git: github-pat", history.stdout)
        self.assertNotIn(fake, history.stdout + history.stderr)

if __name__ == "__main__":
    unittest.main()
