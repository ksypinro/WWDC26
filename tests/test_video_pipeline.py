from __future__ import annotations

from pathlib import Path
import sys
import tempfile
import unittest
from unittest import mock


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from apple_video_pipeline import orchestrator
from apple_video_pipeline.analyzer import ANALYSIS_START, append_or_replace_analysis, run_analysis_and_update
from apple_video_pipeline.cli import _collect_urls
from apple_video_pipeline.extractor import extract_video_page
from apple_video_pipeline.markdown import render_video_markdown


SAMPLE_URL = "https://developer.apple.com/videos/play/wwdc2026/267/"
FIXTURE = ROOT / "tests" / "fixtures" / "sample_wwdc2026_267.html"


class ExtractorTests(unittest.TestCase):
    def setUp(self):
        self.html = FIXTURE.read_text(encoding="utf-8")
        self.video = extract_video_page(self.html, SAMPLE_URL, fetched_at="2026-06-17T00:00:00+00:00")

    def test_extracts_expected_sample_counts(self):
        self.assertEqual(self.video["title"], "Migrate to Swift Testing")
        self.assertEqual(self.video["year"], 2026)
        self.assertEqual(self.video["video_link"], "https://devstreaming-cdn.apple.com/videos/wwdc/2026/267/4/example/cmaf.m3u8")
        self.assertEqual(len(self.video["chapters"]), 9)
        self.assertEqual(len(self.video["summary"]), 9)
        self.assertEqual(len(self.video["code"]), 10)
        self.assertEqual(len(self.video["related_videos"]), 3)
        self.assertEqual(len(self.video["resources"]), 2)

    def test_markdown_contains_required_sections_and_decoded_code(self):
        markdown = render_video_markdown(self.video)
        for section in [
            "## Title",
            "## Description",
            "## Video Link",
            "## Chapters",
            "## Resources",
            "## Related Video Links",
            "## Summary",
            "## Transcript",
            "## Code",
        ]:
            self.assertIn(section, markdown)
        self.assertIn("import Testing", markdown)
        self.assertIn("> SWIFT_TESTING_XCTEST_INTEROP_MODE=strict swift test", markdown)
        self.assertNotIn("<span", markdown)


class AnalyzerTests(unittest.TestCase):
    def test_analysis_block_is_replaced_on_rerun(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "video.md"
            path.write_text("# Video\n", encoding="utf-8")
            append_or_replace_analysis(path, "first")
            append_or_replace_analysis(path, "second")
            text = path.read_text(encoding="utf-8")
            self.assertEqual(text.count(ANALYSIS_START), 1)
            self.assertIn("second", text)
            self.assertNotIn("first", text)

    def test_fake_codex_output_is_appended(self):
        with tempfile.TemporaryDirectory() as tmp:
            tmp_path = Path(tmp)
            markdown = tmp_path / "video.md"
            markdown.write_text("# Video\n\n## Transcript\nUseful transcript.", encoding="utf-8")
            fake_codex = tmp_path / "fake_codex.py"
            fake_codex.write_text(
                "from pathlib import Path\n"
                "import sys\n"
                "out = Path(sys.argv[sys.argv.index('--output-last-message') + 1])\n"
                "out.write_text('## Purpose and Audience\\nFake analysis', encoding='utf-8')\n",
                encoding="utf-8",
            )
            run_analysis_and_update(markdown, tmp_path, codex_command=[sys.executable, str(fake_codex)])
            text = markdown.read_text(encoding="utf-8")
            self.assertIn("## Codex Analysis", text)
            self.assertIn("Fake analysis", text)


class OrchestratorTests(unittest.TestCase):
    def test_orchestrator_runs_download_extract_analyze_in_order(self):
        calls = []
        with tempfile.TemporaryDirectory() as tmp:
            tmp_path = Path(tmp)

            def fake_download(url, output_dir, force=False):
                calls.append("download")
                output = Path(output_dir) / "wwdc2026-267.html"
                output.parent.mkdir(parents=True, exist_ok=True)
                output.write_text("html", encoding="utf-8")
                return output

            def fake_extract(url, html_path, output_root):
                calls.append("extract")
                output = Path(output_root) / "2026" / "video.md"
                output.parent.mkdir(parents=True, exist_ok=True)
                output.write_text("# Video\n", encoding="utf-8")
                return output

            def fake_analyze(path, workspace, codex_command=None):
                calls.append("analyze")
                append_or_replace_analysis(path, "analysis")
                return "analysis"

            with mock.patch.object(orchestrator, "download_html", fake_download), mock.patch.object(
                orchestrator, "extract_to_markdown", fake_extract
            ), mock.patch.object(orchestrator, "run_analysis_and_update", fake_analyze):
                paths = orchestrator.orchestrate_urls(
                    [SAMPLE_URL],
                    workspace=tmp_path,
                    data_dir=tmp_path / "data",
                    jobs=2,
                    analyze=True,
                )

            self.assertEqual(calls, ["download", "extract", "analyze"])
            self.assertEqual(len(paths), 1)
            self.assertIn("analysis", paths[0].read_text(encoding="utf-8"))


class CliTests(unittest.TestCase):
    def test_collect_urls_filters_json_records_by_year(self):
        with tempfile.TemporaryDirectory() as tmp:
            json_path = Path(tmp) / "videos.json"
            json_path.write_text(
                """[
                  {"title": "A", "url": "https://developer.apple.com/videos/play/wwdc2026/1/", "released_year": 2026},
                  {"title": "B", "url": "https://developer.apple.com/videos/play/wwdc2025/2/", "released_year": 2025},
                  "https://developer.apple.com/videos/play/wwdc2024/3/"
                ]""",
                encoding="utf-8",
            )
            args = mock.Mock(url=[], urls_file=None, json_file=str(json_path), year=2026)
            self.assertEqual(_collect_urls(args), ["https://developer.apple.com/videos/play/wwdc2026/1/"])

    def test_collect_urls_preserves_existing_json_behavior_without_year(self):
        with tempfile.TemporaryDirectory() as tmp:
            json_path = Path(tmp) / "videos.json"
            json_path.write_text(
                """[
                  {"title": "A", "url": "https://developer.apple.com/videos/play/wwdc2026/1/", "released_year": 2026},
                  {"title": "B", "url": "https://developer.apple.com/videos/play/wwdc2025/2/", "released_year": 2025},
                  "https://developer.apple.com/videos/play/wwdc2024/3/"
                ]""",
                encoding="utf-8",
            )
            args = mock.Mock(url=[], urls_file=None, json_file=str(json_path), year=None)
            self.assertEqual(
                _collect_urls(args),
                [
                    "https://developer.apple.com/videos/play/wwdc2026/1/",
                    "https://developer.apple.com/videos/play/wwdc2025/2/",
                    "https://developer.apple.com/videos/play/wwdc2024/3/",
                ],
            )


if __name__ == "__main__":
    unittest.main()
