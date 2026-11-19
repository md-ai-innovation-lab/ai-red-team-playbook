#!/usr/bin/env python3
"""Split a Google Doc Markdown export into the playbook's subsection files.

One-time migration tool. In Google Docs, use File > Download > Markdown (.md), then:

    python scripts/split_gdoc.py playbook.md --dry-run      # show the plan
    python scripts/split_gdoc.py playbook.md                # write pages

How it works:

* Each subsection file under docs/ is matched to a heading in the export by its title
  (the file's first heading). Matching ignores case, punctuation, and a leading "A."
  style label. Where the doc's heading differs from the title, pass --map with a JSON
  file of {"Heading text in the doc": "docs/path/to/file.md"}.
* A matched heading and everything under it, up to the next matched heading, goes into
  that file. Headings are shifted to sit under the file's title level (## or ###).
* Section pages (the files in mkdocs.yml nav that only pull subsections in with --8<--)
  are never written. Their headings just end the previous subsection; any text under
  them is reported so you can place it by hand.
* Footnotes ([^id]: ...) and reference links/images ([id]: ...) are moved to the files
  that use them. Embedded base64 images are saved under docs/assets/images/<file>/.
* Only files that are still stubs are overwritten, unless you pass --force. A file's
  Draft box is kept.

Anything before the first matched heading, and any file with no matching heading, is
reported so you can place it by hand.
"""

from __future__ import annotations

import argparse
import base64
import json
import re
import sys
from dataclasses import dataclass, field
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
DOCS = REPO / "docs"
SKIP_DIRS = {"includes", "overrides", "assets", "templates"}
STUB_MARKER = '!!! info "Stub"'
DRAFT_BOX = '!!! warning "Draft"'
# Lines kept right after the title when a page is filled in.
KEEP_AFTER_TITLE = {"index.md": ['--8<-- "disclaimer-not-policy.md"']}

INCLUDE = re.compile(r'^--8<--\s+"([^"]+)"')
HEADING = re.compile(r"^(#{1,6})\s+(.*?)\s*#*\s*$")
FENCE = re.compile(r"^\s*(```|~~~)")
REF_DEF = re.compile(r"^\[(\^?[^\]]+)\]:\s?(.*)$")
FOOTNOTE_USE = re.compile(r"\[\^([^\]]+)\](?!:)")
REF_USE = re.compile(r"\]\[([^\]^][^\]]*)\]")
DATA_URI = re.compile(r"^<?data:image/(\w+);base64,([A-Za-z0-9+/=\s]+)>?$")


def normalize(text: str) -> str:
    text = re.sub(r"\s*\{[^}]*\}\s*$", "", text)          # attr_list, e.g. { .group-heading }
    text = re.sub(r"\\(.)", r"\1", text)                  # Google Docs escapes
    text = re.sub(r"[*_`]", "", text)                     # emphasis
    text = re.sub(r"^(appendix\s+)?[a-z]\.\s+", "", text, flags=re.I)  # "A. ..." labels
    text = re.sub(r"[^\w\s]", " ", text.lower())
    return " ".join(text.split())


@dataclass
class Page:
    path: Path
    title: str
    front_matter: str = ""
    is_stub: bool = True
    is_draft: bool = False
    title_level: int = 1
    is_section: bool = False
    level: int = 0
    lines: list[str] = field(default_factory=list)


def load_pages() -> list[Page]:
    pages = []
    for path in sorted(DOCS.rglob("*.md")):
        if SKIP_DIRS & set(path.relative_to(DOCS).parts):
            continue
        text = path.read_text(encoding="utf-8")
        front = ""
        body = text
        if text.startswith("---\n"):
            end = text.find("\n---\n", 4)
            if end != -1:
                front, body = text[: end + 5], text[end + 5 :]
        headings = [m for m in map(HEADING.match, body.splitlines()) if m]
        if not headings:
            continue
        title, title_level = headings[0].group(2), len(headings[0].group(1))
        # A section page pulls in subsection files that live under docs/ (not includes/).
        is_section = any((m := INCLUDE.match(l)) and (DOCS / m.group(1)).is_file()
                         for l in body.splitlines())
        is_draft = "status: draft" in front or DRAFT_BOX in body
        # A draft placeholder has a Draft box instead of a Stub box, and no sections yet.
        placeholder = (is_draft and len(headings) == 1
                       and sum(1 for l in body.splitlines() if l.strip()) <= 4)
        pages.append(Page(path, title, front, STUB_MARKER in body or placeholder, is_draft,
                          title_level, is_section))
    return pages


def split_definitions(lines: list[str]) -> tuple[list[str], dict[str, list[str]]]:
    """Pull out [^id]: and [id]: definitions, including indented continuation lines."""
    body, defs, current, in_fence = [], {}, None, False
    for line in lines:
        if FENCE.match(line):
            in_fence = not in_fence
        m = None if in_fence else REF_DEF.match(line)
        if m:
            current = m.group(1)
            defs[current] = [line]
        elif current and line.startswith(("    ", "\t")):
            defs[current].append(line)
        else:
            if current and line.strip():
                current = None
            body.append(line)
    return body, defs


def save_image(ref: str, def_lines: list[str], page: Page, write: bool) -> list[str]:
    m = REF_DEF.match(def_lines[0])
    data = DATA_URI.match((m.group(2) + "".join(def_lines[1:])).strip()) if m else None
    if not data:
        return def_lines
    ext, payload = data.group(1).replace("jpeg", "jpg"), data.group(2)
    stem = page.path.relative_to(DOCS).with_suffix("").as_posix().replace("/", "-")
    out = DOCS / "assets" / "images" / stem / f"{ref}.{ext}"
    if write:
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_bytes(base64.b64decode("".join(payload.split())))
    rel = Path("../" * (len(page.path.relative_to(DOCS).parts) - 1)) / out.relative_to(DOCS)
    return [f"[{ref}]: {rel.as_posix()}"]


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("export", type=Path, help="Markdown file exported from Google Docs")
    ap.add_argument("--map", type=Path, help="JSON file mapping doc headings to page paths")
    ap.add_argument("--dry-run", action="store_true", help="show the plan; write nothing")
    ap.add_argument("--force", action="store_true", help="overwrite pages that aren't stubs")
    args = ap.parse_args()

    pages = load_pages()
    by_key = {normalize(p.title): p for p in pages}
    by_path = {p.path.resolve(): p for p in pages}
    if args.map:
        for heading, rel in json.loads(args.map.read_text(encoding="utf-8")).items():
            page = by_path.get((REPO / rel).resolve())
            if page is None:
                sys.exit(f"--map: {rel} is not a page under docs/")
            by_key[normalize(heading)] = page

    lines, defs = split_definitions(
        args.export.read_text(encoding="utf-8").replace("\r\n", "\n").splitlines())

    unassigned: list[str] = []
    current: Page | None = None
    in_fence = False
    for line in lines:
        if FENCE.match(line):
            in_fence = not in_fence
        m = None if in_fence else HEADING.match(line)
        page = by_key.get(normalize(m.group(2))) if m else None
        if page is not None and not page.lines:
            current, current.level = page, len(m.group(1))
            current.lines.append(f"{'#' * page.title_level} {page.title}")
            continue
        if current is None:
            unassigned.append(line)
            continue
        if m:
            base = current.title_level
            depth = min(6, max(base + 1, len(m.group(1)) - current.level + base))
            line = f"{'#' * depth} {m.group(2)}"
        current.lines.append(line)

    write = not args.dry_run
    filled = [p for p in pages if p.lines]
    for page in filled:
        rel = page.path.relative_to(REPO).as_posix()
        if page.is_section:
            extra = [l for l in page.lines[1:] if l.strip()]
            if extra:
                print(f"place  {rel}: {len(extra)} lines under \"{page.title}\" before its first "
                      f"subsection were not placed. First: {extra[0][:80]}")
            continue
        if not page.is_stub and not args.force:
            print(f"skip   {rel} (not a stub; use --force)")
            continue
        body = "\n".join(page.lines).strip("\n").split("\n")
        for keep in reversed(KEEP_AFTER_TITLE.get(page.path.relative_to(DOCS).as_posix(), [])):
            body[1:1] = ["", keep]
        if page.is_draft:
            body[1:1] = ["", DRAFT_BOX,
                         "    This section is a draft and has not been reviewed. Do not rely on it yet."]
        text = "\n".join(body)
        used_fn = list(dict.fromkeys("^" + f for f in FOOTNOTE_USE.findall(text)))
        used_ref = list(dict.fromkeys(REF_USE.findall(text)))
        tail = []
        for ref in used_ref + used_fn:
            if ref in defs:
                tail += save_image(ref, defs[ref], page, write) if not ref.startswith("^") else defs[ref]
            else:
                print(f"warn   {rel}: [{ref}] is used but not defined")
        if tail:
            text += "\n\n" + "\n".join(tail)
        text = page.front_matter + ("\n" if page.front_matter else "") + text.rstrip() + "\n"
        print(f"{'write' if write else 'plan '}  {rel} ({len(page.lines)} lines)")
        if write:
            page.path.write_text(text, encoding="utf-8", newline="\n")

    missing = [p for p in pages if not p.lines and not p.is_section]
    if missing:
        print("\nNo heading in the doc matched these pages (use --map):")
        for p in missing:
            print(f"  {p.path.relative_to(REPO).as_posix()}  \"{p.title}\"")
    leftover = [l for l in unassigned if l.strip()]
    if leftover:
        print(f"\n{len(leftover)} non-blank lines came before the first matched heading and were "
              "not placed. First few:")
        for l in leftover[:5]:
            print(f"  {l[:100]}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
