#!/usr/bin/env python3
"""Build the offline EDS Research Atlas from tracked repository documents."""

from __future__ import annotations

import csv
import html
import json
import re
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SITE_SOURCE = ROOT / "site" / "src"
SITE_OUTPUT = ROOT / "site" / "dist" / "index.html"
TRACK_SHORT_NAMES = {
    "T01": "Restoration",
    "T02": "Repurposing",
    "T03": "Compensation",
    "T04": "RNA medicine",
    "T05": "Regeneration",
}


def _inline(markdown: str) -> str:
    tokens: list[str] = []

    def save(value: str) -> str:
        tokens.append(value)
        return f"\x00{len(tokens) - 1}\x00"

    markdown = re.sub(
        r"\[([^\]]+)\]\(([^)]+)\)",
        lambda match: save(_link(match.group(1), match.group(2))),
        markdown,
    )
    text = html.escape(markdown, quote=False)
    text = re.sub(r"`([^`]+)`", r"<code>\1</code>", text)
    text = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", text)
    text = re.sub(r"(?<!\*)\*([^*]+)\*(?!\*)", r"<em>\1</em>", text)
    for index, value in enumerate(tokens):
        text = text.replace(f"\x00{index}\x00", value)
    return text


def _link(label: str, target: str) -> str:
    safe_label = html.escape(label, quote=False)
    safe_target = html.escape(target, quote=True)
    if target.startswith(("https://", "http://", "mailto:")):
        return f'<a href="{safe_target}" target="_blank" rel="noreferrer">{safe_label}</a>'
    repo_path = target.split("#", 1)[0].lstrip("./")
    fragment = f"#{target.split('#', 1)[1]}" if "#" in target else ""
    return (f'<a href="https://github.com/lurifaxel/eds/blob/main/{html.escape(repo_path, quote=True)}'
            f'{html.escape(fragment, quote=True)}" target="_blank" rel="noreferrer">{safe_label}</a>')


def markdown_to_html(markdown: str) -> str:
    """Render the Markdown blocks used by the bundled repository documents."""
    lines = markdown.replace("\r\n", "\n").split("\n")
    output: list[str] = []
    paragraph: list[str] = []
    list_kind: str | None = None
    table_rows: list[str] = []
    in_code = False
    code_lines: list[str] = []

    def flush_paragraph() -> None:
        if paragraph:
            output.append(f"<p>{_inline(' '.join(line.strip() for line in paragraph))}</p>")
            paragraph.clear()

    def close_list() -> None:
        nonlocal list_kind
        if list_kind:
            output.append(f"</{list_kind}>")
            list_kind = None

    def flush_table() -> None:
        nonlocal table_rows
        if not table_rows:
            return
        rows = [row for row in table_rows if not re.fullmatch(r"\s*\|?\s*:?-{2,}.*", row)]
        cells = [[cell.strip() for cell in row.strip().strip("|").split("|")] for row in rows]
        if cells:
            rendered = ["<table><thead><tr>" + "".join(f"<th>{_inline(cell)}</th>" for cell in cells[0]) + "</tr></thead><tbody>"]
            for row in cells[1:]:
                rendered.append("<tr>" + "".join(f"<td>{_inline(cell)}</td>" for cell in row) + "</tr>")
            rendered.append("</tbody></table>")
            output.extend(rendered)
        table_rows = []

    for line in lines:
        stripped = line.strip()
        if stripped.startswith("```"):
            flush_paragraph()
            close_list()
            flush_table()
            if in_code:
                output.append(f"<pre><code>{html.escape(chr(10).join(code_lines))}</code></pre>")
                code_lines.clear()
            in_code = not in_code
            continue
        if in_code:
            code_lines.append(line)
            continue
        if not stripped:
            flush_paragraph()
            close_list()
            flush_table()
            continue
        heading = re.match(r"^(#{1,4})\s+(.+)$", stripped)
        if heading:
            flush_paragraph()
            close_list()
            flush_table()
            level = min(len(heading.group(1)) + 1, 5)
            output.append(f"<h{level}>{_inline(heading.group(2))}</h{level}>")
            continue
        if stripped.startswith("|") and stripped.endswith("|"):
            flush_paragraph()
            close_list()
            table_rows.append(stripped)
            continue
        item = re.match(r"^\s*(?:[-*+]\s+|\d+[.)]\s+)(.+)$", line)
        if item:
            flush_paragraph()
            kind = "ol" if re.match(r"^\s*\d", line) else "ul"
            if list_kind != kind:
                close_list()
                output.append(f"<{kind}>")
                list_kind = kind
            output.append(f"<li>{_inline(item.group(1))}</li>")
            continue
        if stripped.startswith("> "):
            flush_paragraph()
            close_list()
            flush_table()
            output.append(f"<blockquote>{_inline(stripped[2:])}</blockquote>")
            continue
        flush_table()
        paragraph.append(line)
    flush_paragraph()
    close_list()
    flush_table()
    if in_code:
        output.append(f"<pre><code>{html.escape(chr(10).join(code_lines))}</code></pre>")
    return "\n".join(output)


def _sections(markdown: str, heading_pattern: str) -> list[tuple[str, str]]:
    matches = list(re.finditer(heading_pattern, markdown, flags=re.MULTILINE))
    sections = []
    for index, match in enumerate(matches):
        stop = matches[index + 1].start() if index + 1 < len(matches) else len(markdown)
        sections.append((match.group(1), markdown[match.end():stop].strip()))
    return sections


def _track_objective(markdown: str) -> str:
    match = re.search(r"\*\*Objective and scope:\*\*\s*(.+?)(?=\s+\*\*Evidence:|\n|$)", markdown, re.S)
    raw = match.group(1).strip() if match else "See the full research track description below."
    plain = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", raw)
    plain = re.sub(r"[*`]", "", plain)
    plain = re.sub(r"\s+", " ", plain)
    if len(plain) > 280:
        plain = plain[:277].rsplit(" ", 1)[0] + "…"
    return plain


def _recent_decisions(markdown: str, count: int = 8) -> str:
    sections = _sections(markdown, r"^## (D\d{3}: .+)$")[-count:]
    return "\n".join(f"## {title}\n\n{body}" for title, body in sections)


def build(output: Path = SITE_OUTPUT, root: Path = ROOT) -> Path:
    source = root / "site" / "src"
    track_markdown = (root / "TRACKS.md").read_text(encoding="utf-8")
    track_sections = dict(_sections(track_markdown, r"^## (T0\d): .+$"))
    with (root / "registries" / "tracks.csv").open(encoding="utf-8", newline="") as handle:
        registry = {row["id"]: row for row in csv.DictReader(handle)}

    tracks = []
    for track_id in ("T01", "T02", "T03", "T04", "T05"):
        if track_id not in registry or track_id not in track_sections:
            raise ValueError(f"Missing registry row or track document for {track_id}")
        row = registry[track_id]
        body = track_sections[track_id]
        tracks.append({
            "id": track_id,
            "name": row["name"],
            "shortName": TRACK_SHORT_NAMES[track_id],
            "allocation": row["allocation"],
            "effort": row["effort_percent"],
            "total": row["total"],
            "objective": _track_objective(body),
            "detailText": re.sub(r"\W+", " ", body),
            "content": markdown_to_html(body),
        })

    status_text = (root / "STATUS.md").read_text(encoding="utf-8")
    status_text = status_text.split("## Historical updates", 1)[0].strip()
    status_text = re.sub(r"^# Status\s*", "", status_text, count=1)
    status_text = re.sub(r"^Updated ([^.\n]+)\.\s*", "Updated \1.\n\n", status_text, count=1)

    data = {
        "tracks": tracks,
        "mission": markdown_to_html((root / "MISSION.md").read_text(encoding="utf-8")),
        "status": markdown_to_html(status_text),
        "roadmap": markdown_to_html((root / "ROADMAP.md").read_text(encoding="utf-8")),
        "decisions": markdown_to_html(_recent_decisions((root / "research" / "decisions.md").read_text(encoding="utf-8"))),
    }
    serialized = json.dumps(data, ensure_ascii=False, separators=(",", ":"))
    serialized = serialized.replace("</", "<\\/").replace("\u2028", "\\u2028").replace("\u2029", "\\u2029")
    template = (source / "template.html").read_text(encoding="utf-8")
    result = (template.replace("@@CSS@@", (source / "atlas.css").read_text(encoding="utf-8"))
              .replace("@@JS@@", (source / "atlas.js").read_text(encoding="utf-8"))
              .replace("@@DATA@@", serialized))
    if "@@CSS@@" in result or "@@JS@@" in result or "@@DATA@@" in result:
        raise ValueError("A template placeholder was not replaced")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(result, encoding="utf-8")
    return output


def main() -> None:
    import argparse

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=SITE_OUTPUT, help="HTML output path")
    args = parser.parse_args()
    path = build(args.output)
    print(f"Built {path.relative_to(ROOT) if path.is_relative_to(ROOT) else path} ({path.stat().st_size:,} bytes)")


if __name__ == "__main__":
    main()
