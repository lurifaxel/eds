import tempfile
import unittest
from pathlib import Path

from scripts.build_static_atlas import build, markdown_to_html


ROOT = Path(__file__).resolve().parents[1]


class StaticAtlasTests(unittest.TestCase):
    def test_build_embeds_portfolio_content_and_all_five_tracks(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            output = build(Path(temp_dir) / "index.html", ROOT)
            rendered = output.read_text(encoding="utf-8")

        self.assertIn("EDS Research Atlas", rendered)
        self.assertIn("The mission", rendered)
        self.assertIn("Current handoff", rendered)
        self.assertIn("Recent portfolio decisions", rendered)
        for track in ("T01", "T02", "T03", "T04", "T05"):
            self.assertIn(f'"id":"{track}"', rendered)
        self.assertNotIn("@@CSS@@", rendered)
        self.assertNotIn("@@JS@@", rendered)
        self.assertNotIn("@@DATA@@", rendered)

    def test_output_has_no_remote_runtime_assets(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            rendered = build(Path(temp_dir) / "index.html", ROOT).read_text(encoding="utf-8")

        self.assertNotRegex(rendered, r"<script\b[^>]*\bsrc=")
        self.assertNotRegex(rendered, r'<link\b[^>]*\bhref="https?://')
        self.assertIn("window.EDS_ATLAS", rendered)

    def test_markdown_text_is_escaped_and_links_are_safe(self):
        rendered = markdown_to_html("<script>alert(1)</script> [repo](research/a.md) [source](https://example.org)")

        self.assertNotIn("<script>", rendered)
        self.assertIn("&lt;script&gt;", rendered)
        self.assertIn("github.com/lurifaxel/eds/blob/main/research/a.md", rendered)
        self.assertIn('target="_blank" rel="noreferrer"', rendered)

    def test_generated_document_is_one_html_file(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            output = build(Path(temp_dir) / "index.html", ROOT)
            self.assertGreater(output.stat().st_size, 20_000)
            self.assertRegex(output.read_text(encoding="utf-8"), r"</html>\s*$")


if __name__ == "__main__":
    unittest.main()
