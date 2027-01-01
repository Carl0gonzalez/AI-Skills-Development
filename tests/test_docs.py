from pathlib import Path
import re
import unittest
from urllib.parse import unquote, urlsplit
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]

class Documentation(unittest.TestCase):
    def test_relative_markdown_links_resolve(self):
        files = [ROOT / "README.md", ROOT / "README.es.md", ROOT / "NOTICE.md",
                 ROOT / "AGENTS.template.md", *ROOT.glob("skills/**/*.md"),
                 *ROOT.glob("docs/*.md")]
        for doc in files:
            body = re.sub(r"```.*?```", "", doc.read_text(encoding="utf-8"), flags=re.S)
            for link in re.findall(r"\[[^\]\n]+\]\(([^)\s]+)\)", body):
                path = urlsplit(link)
                if path.scheme or path.netloc or not path.path:
                    continue
                with self.subTest(doc=doc.relative_to(ROOT), link=link):
                    self.assertTrue((doc.parent / unquote(path.path)).exists())

    def test_current_banner_is_valid_svg(self):
        banner = ROOT / "docs/assets/ai-skills-development-banner.svg"
        tree = ET.parse(banner)
        self.assertEqual(tree.getroot().tag, "{http://www.w3.org/2000/svg}svg")

if __name__ == "__main__":
    unittest.main()
