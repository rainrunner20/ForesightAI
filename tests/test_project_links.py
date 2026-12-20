"""Guard the main reading paths in an offline copy of the project."""

import re
import unittest
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]


class ProjectLinkTests(unittest.TestCase):
    def test_local_links_and_images(self):
        for name in (
            "README.md", "docs/presentation/README.md", "notebooks/README.md",
            "datasets/README.md", "docs/CLASSROOM_DEMO.md", "tests/README.md",
        ):
            page = ROOT / name
            links = re.findall(r"\[[^\]]*\]\(([^)]+)\)", page.read_text(encoding="utf-8"))
            for link in links:
                url = urlsplit(link)
                if url.scheme or url.netloc or not url.path:
                    continue
                with self.subTest(page=name, link=link):
                    target = (page.parent / unquote(url.path)).resolve()
                    self.assertTrue(target.is_relative_to(ROOT), target)
                    self.assertTrue(target.exists(), target)
