from __future__ import annotations

from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

from .analyzer import run_analysis_and_update
from .downloader import download_html
from .extractor import extract_video_page
from .markdown import write_video_markdown


def extract_to_markdown(
    url: str,
    html_path: str | Path,
    output_root: str | Path = "data/videos",
) -> Path:
    html_text = Path(html_path).read_text(encoding="utf-8")
    video = extract_video_page(html_text, url)
    return write_video_markdown(video, output_root=output_root)


def process_video(
    url: str,
    data_dir: str | Path = "data",
    force_download: bool = False,
) -> Path:
    data_root = Path(data_dir)
    html_path = download_html(url, output_dir=data_root / "raw_html", force=force_download)
    return extract_to_markdown(url, html_path, output_root=data_root / "videos")


def orchestrate_urls(
    urls: list[str],
    workspace: str | Path,
    data_dir: str | Path = "data",
    jobs: int = 2,
    analyze: bool = True,
    force_download: bool = False,
    codex_command: list[str] | None = None,
) -> list[Path]:
    markdown_paths = [process_video(url, data_dir=data_dir, force_download=force_download) for url in urls]
    if not analyze:
        return markdown_paths

    max_workers = max(1, jobs)
    with ThreadPoolExecutor(max_workers=max_workers) as executor:
        future_to_path = {
            executor.submit(run_analysis_and_update, path, workspace, codex_command): path
            for path in markdown_paths
        }
        for future in as_completed(future_to_path):
            future.result()
    return markdown_paths
