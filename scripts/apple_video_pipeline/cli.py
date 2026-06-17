from __future__ import annotations

import argparse
import json
from pathlib import Path
import sys

from .analyzer import run_analysis_and_update
from .downloader import download_html, raw_html_path_for_url
from .orchestrator import extract_to_markdown, orchestrate_urls


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Apple Developer video scraper and analyzer pipeline")
    subparsers = parser.add_subparsers(dest="command", required=True)

    download_parser = subparsers.add_parser("download", help="Download one Apple Developer video HTML page")
    download_parser.add_argument("--url", required=True)
    download_parser.add_argument("--output-dir", default="data/raw_html")
    download_parser.add_argument("--force", action="store_true")

    extract_parser = subparsers.add_parser("extract", help="Extract a video HTML page into markdown")
    extract_parser.add_argument("--url", required=True)
    extract_parser.add_argument("--html", required=True)
    extract_parser.add_argument("--output-root", default="data/videos")

    analyze_parser = subparsers.add_parser("analyze", help="Append Codex analysis to a markdown file")
    analyze_parser.add_argument("--markdown", required=True)
    analyze_parser.add_argument("--workspace", default=str(Path.cwd()))
    analyze_parser.add_argument("--codex-bin", default="codex")

    orchestrate_parser = subparsers.add_parser("orchestrate", help="Run download, extract, and analysis")
    orchestrate_parser.add_argument("--url", action="append", default=[])
    orchestrate_parser.add_argument("--urls-file")
    orchestrate_parser.add_argument("--json-file")
    orchestrate_parser.add_argument("--year", type=int, help="Filter --json-file records by released_year")
    orchestrate_parser.add_argument("--data-dir", default="data")
    orchestrate_parser.add_argument("--workspace", default=str(Path.cwd()))
    orchestrate_parser.add_argument("--jobs", type=int, default=2)
    orchestrate_parser.add_argument("--force", action="store_true")
    orchestrate_parser.add_argument("--skip-analysis", action="store_true")
    orchestrate_parser.add_argument("--codex-bin", default="codex")

    args = parser.parse_args(argv)

    if args.command == "download":
        print(download_html(args.url, output_dir=args.output_dir, force=args.force))
        return 0

    if args.command == "extract":
        print(extract_to_markdown(args.url, args.html, output_root=args.output_root))
        return 0

    if args.command == "analyze":
        run_analysis_and_update(args.markdown, args.workspace, codex_command=[args.codex_bin])
        print(args.markdown)
        return 0

    if args.command == "orchestrate":
        urls = _collect_urls(args)
        if not urls:
            parser.error("orchestrate requires --url, --urls-file, or --json-file")
        reused_html_count = _count_reused_raw_html(urls, args.data_dir, force=args.force)
        markdown_paths = orchestrate_urls(
            urls,
            workspace=args.workspace,
            data_dir=args.data_dir,
            jobs=args.jobs,
            analyze=not args.skip_analysis,
            force_download=args.force,
            codex_command=[args.codex_bin],
        )
        for path in markdown_paths:
            print(path)
        print(
            "Batch summary: "
            f"total URLs selected={len(urls)}, "
            f"markdown files written={len(markdown_paths)}, "
            f"raw HTML reused={reused_html_count}",
            file=sys.stderr,
        )
        return 0

    return 1


def _collect_urls(args) -> list[str]:
    urls = list(args.url or [])
    if args.urls_file:
        urls.extend(
            line.strip()
            for line in Path(args.urls_file).read_text(encoding="utf-8").splitlines()
            if line.strip() and not line.strip().startswith("#")
        )
    if args.json_file:
        data = json.loads(Path(args.json_file).read_text(encoding="utf-8"))
        if not isinstance(data, list):
            raise ValueError("--json-file must contain a JSON array")
        for item in data:
            if isinstance(item, str):
                if args.year is not None:
                    continue
                urls.append(item)
            elif isinstance(item, dict) and item.get("url") and _matches_year(item, args.year):
                urls.append(item["url"])
    return list(dict.fromkeys(urls))


def _matches_year(item: dict, year: int | None) -> bool:
    if year is None:
        return True
    return item.get("released_year") == year


def _count_reused_raw_html(urls: list[str], data_dir: str | Path, force: bool = False) -> int:
    if force:
        return 0
    raw_dir = Path(data_dir) / "raw_html"
    count = 0
    for url in urls:
        try:
            if raw_html_path_for_url(url, raw_dir).exists():
                count += 1
        except ValueError:
            continue
    return count


if __name__ == "__main__":
    sys.exit(main())
