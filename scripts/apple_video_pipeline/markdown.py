from __future__ import annotations

from pathlib import Path
import re


def write_video_markdown(video: dict, output_root: str | Path = "data/videos") -> Path:
    root = Path(output_root)
    year = str(video.get("year") or "unknown")
    filename = f"{video['slug']}__{video['video_id']}.md"
    output_path = root / year / filename
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(render_video_markdown(video), encoding="utf-8")
    return output_path


def render_video_markdown(video: dict) -> str:
    lines = [
        "---",
        f'source_url: "{_yaml_quote(video.get("source_url", ""))}"',
        f'video_id: "{_yaml_quote(video.get("video_id", ""))}"',
        f'title: "{_yaml_quote(video.get("title", ""))}"',
        f"year: {video.get('year') or 'null'}",
        f'fetched_at: "{_yaml_quote(video.get("fetched_at", ""))}"',
        "---",
        "",
        f"# {video.get('title') or 'Untitled Apple Developer Video'}",
        "",
        "## Title",
        "",
        video.get("title") or "Not available on page",
        "",
        "## Description",
        "",
        video.get("description") or "Not available on page",
        "",
        "## Video Link",
        "",
        video.get("video_link") or "Not available on page",
        "",
        "## Chapters",
        "",
    ]
    lines.extend(_chapters(video.get("chapters", [])))
    lines.extend(["", "## Resources", ""])
    lines.extend(_links(video.get("resources", []), empty="Not available on page"))
    lines.extend(["", "## Related Video Links", ""])
    lines.extend(_related(video.get("related_videos", [])))
    lines.extend(["", "## Summary", ""])
    lines.extend(_summary(video.get("summary", [])))
    lines.extend(["", "## Transcript", ""])
    lines.extend(_transcript(video.get("transcript", [])))
    lines.extend(["", "## Code", ""])
    lines.extend(_code(video.get("code", [])))
    return "\n".join(lines).rstrip() + "\n"


def _yaml_quote(value: str) -> str:
    return str(value).replace("\\", "\\\\").replace('"', '\\"')


def _chapters(chapters: list[dict]) -> list[str]:
    if not chapters:
        return ["Not available on page"]
    lines = ["| Time | Chapter | Start | End | Link |", "| --- | --- | ---: | ---: | --- |"]
    for chapter in chapters:
        lines.append(
            "| {time} | {title} | {start} | {end} | [Open]({url}) |".format(
                time=chapter.get("timestamp") or "",
                title=_table_text(chapter.get("title") or ""),
                start=_blank_none(chapter.get("start_time_seconds")),
                end=_blank_none(chapter.get("end_time_seconds")),
                url=chapter.get("url") or "",
            )
        )
    return lines


def _links(items: list[dict], empty: str) -> list[str]:
    if not items:
        return [empty]
    return [f"- [{item.get('title') or item.get('url')}]({item.get('url')})" for item in items]


def _related(items: list[dict]) -> list[str]:
    if not items:
        return ["Not available on page"]
    lines = []
    for item in items:
        prefix = f"**{item.get('collection')}**: " if item.get("collection") else ""
        lines.append(f"- {prefix}[{item.get('title')}]({item.get('url')})")
    return lines


def _summary(items: list[dict]) -> list[str]:
    if not items:
        return ["Not available on page"]
    lines = []
    for item in items:
        heading = " - ".join(part for part in [item.get("timestamp"), item.get("title")] if part)
        lines.extend([f"### {heading}", "", item.get("summary") or "", ""])
    return lines[:-1]


def _transcript(items: list[dict]) -> list[str]:
    if not items:
        return ["Not available on page"]
    return [f"[{item.get('timestamp')}] {item.get('text')}" for item in items]


def _code(items: list[dict]) -> list[str]:
    if not items:
        return ["Not available on page"]
    lines = []
    for item in items:
        heading = " - ".join(part for part in [item.get("timestamp"), item.get("title")] if part)
        lines.extend([f"### {heading}", ""])
        if item.get("url"):
            lines.extend([f"[Jump to snippet]({item['url']})", ""])
        lines.extend(["```swift", _safe_fence(item.get("code") or ""), "```", ""])
    return lines[:-1]


def _safe_fence(value: str) -> str:
    return re.sub(r"```", "`\u200b``", value).rstrip()


def _blank_none(value) -> str:
    return "" if value is None else str(value)


def _table_text(value: str) -> str:
    return value.replace("|", "\\|").replace("\n", " ")
