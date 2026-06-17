from __future__ import annotations

from pathlib import Path
from urllib.request import Request, urlopen

from .extractor import video_identity_from_url


USER_AGENT = "WWDC26VideoPipeline/1.0 (+https://developer.apple.com/videos/)"


def raw_html_path_for_url(url: str, output_dir: str | Path = "data/raw_html") -> Path:
    identity = video_identity_from_url(url)
    return Path(output_dir) / f"{identity.video_id}.html"


def download_html(
    url: str,
    output_dir: str | Path = "data/raw_html",
    force: bool = False,
    timeout: int = 30,
) -> Path:
    output_path = raw_html_path_for_url(url, output_dir)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    if output_path.exists() and not force:
        return output_path

    request = Request(url, headers={"User-Agent": USER_AGENT})
    with urlopen(request, timeout=timeout) as response:
        body = response.read()
    output_path.write_bytes(body)
    return output_path
