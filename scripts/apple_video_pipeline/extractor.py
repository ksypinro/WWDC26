from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path
import html
import re
from urllib.parse import urljoin

from .html_dom import (
    Element,
    by_id,
    element_children,
    find_with_class,
    first,
    has_class,
    iter_elements,
    normalized_text,
    parse_html,
    text_content,
)


APPLE_BASE_URL = "https://developer.apple.com"


@dataclass(frozen=True)
class VideoIdentity:
    collection: str
    session: str

    @property
    def video_id(self) -> str:
        return f"{self.collection}-{self.session}"

    @property
    def year(self) -> int | None:
        match = re.search(r"wwdc(20\d{2})", self.collection, re.IGNORECASE)
        if match:
            return int(match.group(1))
        match = re.search(r"wwdc(\d{2})", self.collection, re.IGNORECASE)
        if match:
            return 2000 + int(match.group(1))
        return None


def video_identity_from_url(url: str) -> VideoIdentity:
    match = re.search(r"/videos/play/([^/]+)/([^/?#]+)/?", url)
    if not match:
        raise ValueError(f"Not an Apple Developer video URL: {url}")
    return VideoIdentity(collection=match.group(1), session=match.group(2))


def slugify(value: str) -> str:
    value = html.unescape(value).lower()
    value = re.sub(r"[^a-z0-9]+", "-", value)
    value = re.sub(r"-+", "-", value).strip("-")
    return value or "apple-video"


def seconds_to_timestamp(value: str | int | float | None) -> str:
    if value is None or value == "":
        return ""
    total = int(float(value))
    hours, remainder = divmod(total, 3600)
    minutes, seconds = divmod(remainder, 60)
    if hours:
        return f"{hours:02d}:{minutes:02d}:{seconds:02d}"
    return f"{minutes:02d}:{seconds:02d}"


def extract_video_page(
    html_text: str,
    source_url: str,
    fetched_at: str | None = None,
) -> dict:
    root = parse_html(html_text)
    identity = video_identity_from_url(source_url)
    fetched_at = fetched_at or datetime.now(timezone.utc).replace(microsecond=0).isoformat()

    title = _extract_title(root)
    published_year = _extract_published_year(root) or identity.year
    details = _supplement(root, "details")
    summary = _supplement(root, "summary")
    sample_code = _supplement(root, "sample-code")

    return {
        "source_url": source_url,
        "video_id": identity.video_id,
        "collection": identity.collection,
        "session": identity.session,
        "title": title,
        "slug": slugify(title),
        "year": published_year,
        "fetched_at": fetched_at,
        "description": _extract_description(root, details),
        "video_link": _meta_content(root, "og:video") or _extract_video_src(root),
        "chapters": _extract_chapters(details, source_url),
        "resources": _extract_resources(details, source_url),
        "related_videos": _extract_related_videos(details, source_url),
        "summary": _extract_summary(summary, source_url),
        "transcript": _extract_transcript(html_text),
        "code": _extract_code(sample_code, source_url),
    }


def extract_video_page_from_file(html_path: str | Path, source_url: str) -> dict:
    path = Path(html_path)
    return extract_video_page(path.read_text(encoding="utf-8"), source_url)


def _meta_content(root: Element, name: str) -> str | None:
    for element in iter_elements(root, "meta"):
        if (
            element.get("property") == name
            or element.get("name") == name
            or element.get("itemprop") == name
        ):
            content = element.get("content")
            if content:
                return html.unescape(content).strip()
    return None


def _extract_title(root: Element) -> str:
    details = _supplement(root, "details")
    heading = first(details, "h1") if details else None
    if heading:
        title = normalized_text(heading)
        if title:
            return title
    og_title = _meta_content(root, "og:title") or _meta_content(root, "title")
    if og_title:
        return re.sub(r"\s+-\s+Videos\s+-\s+Apple Developer$", "", og_title).strip()
    document_title = first(root, "title")
    return normalized_text(document_title) if document_title else "Untitled Apple Developer Video"


def _extract_description(root: Element, details: Element | None) -> str:
    if details:
        for child in element_children(details):
            if child.tag == "p":
                value = normalized_text(child)
                if value:
                    return value
        paragraph = first(details, "p")
        if paragraph:
            value = normalized_text(paragraph)
            if value:
                return value
    return _meta_content(root, "description") or _meta_content(root, "og:description") or ""


def _extract_published_year(root: Element) -> int | None:
    date = _meta_content(root, "datePublished") or _meta_content(root, "uploadDate")
    if not date:
        return None
    match = re.match(r"(20\d{2})", date)
    return int(match.group(1)) if match else None


def _extract_video_src(root: Element) -> str:
    video = first(root, "video", lambda element: bool(element.get("src")))
    return video.get("src", "") if video else ""


def _supplement(root: Element, supplement_id: str) -> Element | None:
    return first(
        root,
        "li",
        lambda element: has_class(element, "supplement")
        and element.get("data-supplement-id") == supplement_id,
    )


def _to_int(value: str | None) -> int | None:
    if value is None or value == "":
        return None
    try:
        return int(float(value))
    except ValueError:
        return None


def _link_record(anchor: Element, base_url: str, label: str | None = None) -> dict:
    href = anchor.get("href") or ""
    return {
        "title": label or normalized_text(anchor),
        "url": urljoin(base_url, href),
    }


def _extract_chapters(details: Element | None, source_url: str) -> list[dict]:
    if not details:
        return []
    chapters = []
    for item in find_with_class(details, "chapter-item", "li"):
        anchor = first(item, "a")
        if not anchor:
            continue
        item_text = normalized_text(item)
        timestamp_match = re.match(r"(\d+:\d{2}(?::\d{2})?)\s+-", item_text)
        chapters.append(
            {
                "timestamp": timestamp_match.group(1) if timestamp_match else seconds_to_timestamp(anchor.get("data-start-time")),
                "title": normalized_text(anchor),
                "start_time_seconds": _to_int(item.get("data-start-time") or anchor.get("data-start-time")),
                "end_time_seconds": _to_int(anchor.get("data-chapter-end-time")),
                "duration_seconds": _to_int(anchor.get("data-chapter-lenght")),
                "index": _to_int(anchor.get("data-chapter-index")),
                "url": urljoin(source_url, anchor.get("href") or ""),
            }
        )
    return chapters


def _extract_resources(details: Element | None, source_url: str) -> list[dict]:
    if not details:
        return []
    resources = []
    active = False
    for child in element_children(details):
        if child.tag == "h2":
            heading = normalized_text(child).lower()
            if heading == "resources":
                active = True
                continue
            if active:
                break
        if not active:
            continue
        for anchor in iter_elements(child, "a"):
            title = normalized_text(anchor)
            if title:
                resources.append(_link_record(anchor, source_url, title))
    return resources


def _extract_related_videos(details: Element | None, source_url: str) -> list[dict]:
    if not details:
        return []
    related = []
    active = False
    collection = ""
    for child in element_children(details):
        if child.tag == "h2":
            heading = normalized_text(child).lower()
            if heading == "related videos":
                active = True
                continue
            if active:
                break
        if not active:
            continue
        if child.tag == "h4":
            collection = normalized_text(child)
            continue
        for item in find_with_class(child, "video", "li"):
            anchor = first(item, "a")
            if not anchor:
                continue
            record = _link_record(anchor, source_url)
            record["collection"] = collection
            related.append(record)
    return related


def _extract_summary(summary: Element | None, source_url: str) -> list[dict]:
    if not summary:
        return []
    items = list(iter_elements(summary, "li"))
    records = []
    index = 0
    while index < len(items):
        item = items[index]
        if has_class(item, "chapter-summary"):
            index += 1
            continue
        anchor = first(item, "a")
        next_item = items[index + 1] if index + 1 < len(items) else None
        if anchor and next_item and has_class(next_item, "chapter-summary"):
            item_text = normalized_text(item)
            timestamp_match = re.match(r"(\d+:\d{2}(?::\d{2})?)\s+-", item_text)
            records.append(
                {
                    "timestamp": timestamp_match.group(1) if timestamp_match else seconds_to_timestamp(anchor.get("data-start-time")),
                    "title": normalized_text(anchor),
                    "summary": normalized_text(next_item),
                    "start_time_seconds": _to_int(anchor.get("data-start-time")),
                    "end_time_seconds": _to_int(anchor.get("data-chapter-end-time")),
                    "duration_seconds": _to_int(anchor.get("data-chapter-lenght")),
                    "index": _to_int(anchor.get("data-chapter-index")),
                    "url": urljoin(source_url, anchor.get("href") or ""),
                }
            )
            index += 2
            continue
        index += 1
    return records


def _extract_transcript(html_text: str) -> list[dict]:
    match = re.search(r'<section\s+id="transcript-content"[^>]*>(.*?)</section>', html_text, re.DOTALL | re.IGNORECASE)
    if not match:
        return []
    section = match.group(1)
    transcript = []
    for sentence in re.finditer(r'<span\s+data-start="([^"]+)"[^>]*>(.*?)</span>', section, re.DOTALL | re.IGNORECASE):
        text = re.sub(r"<[^>]+>", " ", sentence.group(2))
        text = re.sub(r"\s+", " ", html.unescape(text)).strip()
        if not text:
            continue
        start = sentence.group(1)
        transcript.append(
            {
                "timestamp": seconds_to_timestamp(start),
                "start_time_seconds": _to_int(start),
                "text": text,
            }
        )
    return transcript


def _extract_code(sample_code: Element | None, source_url: str) -> list[dict]:
    if not sample_code:
        return []
    records = []
    for item in find_with_class(sample_code, "sample-code-main-container", "li"):
        anchor = first(item, "a")
        code = first(item, "code")
        if not code:
            continue
        label = normalized_text(anchor) if anchor else "Code snippet"
        parent_text = ""
        if anchor and anchor.parent:
            parent_text = normalized_text(anchor.parent)
        timestamp_match = re.match(r"(\d+:\d{2}(?::\d{2})?)\s+-", parent_text)
        records.append(
            {
                "timestamp": timestamp_match.group(1) if timestamp_match else seconds_to_timestamp(anchor.get("data-start-time") if anchor else None),
                "title": label,
                "start_time_seconds": _to_int(anchor.get("data-start-time") if anchor else None),
                "url": urljoin(source_url, anchor.get("href") or "") if anchor else "",
                "code": text_content(code).strip(),
            }
        )
    return records
