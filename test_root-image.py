import subprocess, sys, tempfile, unittest
from pathlib import Path

class T(unittest.TestCase):
    def test_both(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            (root / "Dockerfile").write_text("FROM python:3.12\nCOPY . .\n", encoding="utf-8")
            (root / "compose.yml").write_text("services:\n  a:\n    ports:\n      - 0.0.0.0:80:80\n", encoding="utf-8")
            p = subprocess.run([sys.executable, "root-image.py", str(root / "Dockerfile"), str(root / "compose.yml")], capture_output=True, text=True, cwd=Path(__file__).parent)
            self.assertEqual(p.returncode, 1)
            self.assertIn("no USER", p.stdout)
            self.assertIn("0.0.0.0:80:80", p.stdout)

if __name__ == "__main__":
    unittest.main()
