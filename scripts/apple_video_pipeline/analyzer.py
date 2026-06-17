from __future__ import annotations

from pathlib import Path
import re
import subprocess
import tempfile


ANALYSIS_START = "<!-- CODEX_ANALYSIS_START -->"
ANALYSIS_END = "<!-- CODEX_ANALYSIS_END -->"


def build_analysis_prompt(markdown_path: str | Path) -> str:
    path = Path(markdown_path).resolve()
    return f"""Read the Apple Developer video markdown file at:
{path}

Analyze it thoroughly by using the title, description, summary, transcript, and code snippets.
Return only Markdown analysis text. Do not edit files. Use exactly these headings:

## Purpose and Audience
## Technologies and APIs
## Developer Experience Impact
## User Experience or Product Impact
## Code Review and Adoption Guidance
## App Integration Ideas
## Risks and Migration Notes
## Actionable Takeaways

Focus on what the video is for, what technology it discusses, how it improves developer or user experience, and how the code can be applied in real apps.
"""


def run_codex_analysis(
    markdown_path: str | Path,
    workspace: str | Path,
    codex_command: list[str] | None = None,
) -> str:
    codex_command = codex_command or ["codex"]
    prompt = build_analysis_prompt(markdown_path)
    with tempfile.NamedTemporaryFile("w+", encoding="utf-8", delete=False) as handle:
        output_path = Path(handle.name)

    command = [
        *codex_command,
        "--ask-for-approval",
        "never",
        "exec",
        "-C",
        str(Path(workspace).resolve()),
        "--sandbox",
        "workspace-write",
        "--skip-git-repo-check",
        "--output-last-message",
        str(output_path),
        "-",
    ]
    result = subprocess.run(command, input=prompt, text=True, capture_output=True, check=False)
    output = output_path.read_text(encoding="utf-8").strip() if output_path.exists() else ""
    output_path.unlink(missing_ok=True)
    if result.returncode != 0:
        stderr = result.stderr.strip()
        stdout = result.stdout.strip()
        raise RuntimeError(f"Codex analysis failed with exit code {result.returncode}.\nSTDOUT:\n{stdout}\nSTDERR:\n{stderr}")
    return output or result.stdout.strip()


def append_or_replace_analysis(markdown_path: str | Path, analysis_text: str) -> None:
    path = Path(markdown_path)
    existing = path.read_text(encoding="utf-8")
    block = f"\n\n{ANALYSIS_START}\n## Codex Analysis\n\n{analysis_text.strip()}\n{ANALYSIS_END}\n"
    pattern = re.compile(
        rf"\n*{re.escape(ANALYSIS_START)}.*?{re.escape(ANALYSIS_END)}\n*",
        re.DOTALL,
    )
    if pattern.search(existing):
        updated = pattern.sub(block, existing).rstrip() + "\n"
    else:
        updated = existing.rstrip() + block
    path.write_text(updated, encoding="utf-8")


def run_analysis_and_update(
    markdown_path: str | Path,
    workspace: str | Path,
    codex_command: list[str] | None = None,
) -> str:
    analysis = run_codex_analysis(markdown_path, workspace, codex_command=codex_command)
    append_or_replace_analysis(markdown_path, analysis)
    return analysis
