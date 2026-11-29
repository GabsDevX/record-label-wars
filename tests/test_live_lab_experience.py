import unittest
from html.parser import HTMLParser
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]

class Page(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.ids = []
        self.refs = []
        self.feed(path.read_text(encoding="utf-8"))

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if "id" in attrs:
            self.ids.append(attrs["id"])
        if tag in ("script", "link", "a"):
            ref = attrs.get("src", attrs.get("href"))
            if ref and not ref.startswith(("https:", "http:", "#")):
                self.refs.append(ref)

class ExperienceTests(unittest.TestCase):
    def test_local_assets_and_unique_ids(self):
        for name in ("index.html", "technical.html"):
            page = Page(ROOT / "docs" / name)
            self.assertEqual(len(page.ids), len(set(page.ids)))
            for ref in page.refs:
                self.assertTrue((ROOT / "docs" / ref).is_file(), ref)

    def test_script_ids_exist(self):
        page = Page(ROOT / "docs" / "index.html")
        script = (ROOT / "docs" / "experience.mjs").read_text(encoding="utf-8")
        for id_ in re.findall(r"\$\('([^']+)'\)", script):
            self.assertIn(id_, page.ids)

    def test_no_embedded_audio_or_external_art(self):
        html = (ROOT / "docs" / "index.html").read_text(encoding="utf-8")
        self.assertNotRegex(html, r"<(?:audio|iframe|img)\b")

if __name__ == "__main__":
    unittest.main()
