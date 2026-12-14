#!/usr/bin/env python3
"""Keep <lastmod> in sitemap.xml in step with what a page says it was updated.

A guide page prints its own update date ("UPDATED 6 DEC 2026"). When a hand-written <lastmod> is
older than that date, the sitemap tells search engines the page is older than the page itself
claims, and a seasonal page is re-crawled later than it should be. An entry with no <lastmod> is
left alone: the build (scripts/enhance-public.mjs) fills those from git history, which knows the
real last edit.

Usage:
    python3 scripts/sitemap_lastmod.py --write   raise a stale <lastmod> to the date the page shows
    python3 scripts/sitemap_lastmod.py           CI: exit 1 while a page shows a newer date
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

WRITE = "--write" in sys.argv[1:]
SITEMAP = Path("sitemap.xml")
SITE = "https://go2busan.com"
MONTHS = {m: i + 1 for i, m in enumerate(
    ["JAN", "FEB", "MAR", "APR", "MAY", "JUN", "JUL", "AUG", "SEP", "OCT", "NOV", "DEC"])}

BLOCK_RE = re.compile(r"[ \t]*<url>.*?</url>\n", re.S)
LOC_RE = re.compile(r"<loc>([^<]+)</loc>")
LASTMOD_RE = re.compile(r"[ \t]*<lastmod>[^<]*</lastmod>\n?")


def shown_date(html: str) -> str | None:
    """The date a guide prints for itself, as YYYY-MM-DD, if it prints one."""
    match = re.search(r"UPDATED\s+(\d{1,2})\s+([A-Z]{3})[A-Z]*\s+(20\d\d)", html)
    if match:
        day, month, year = match.groups()
        return f"{year}-{MONTHS[month]:02d}-{int(day):02d}"
    match = re.search(r"\bUPDATED[^<]{0,12}?(20\d\d)-(\d\d)-(\d\d)", html)
    if match:
        return "-".join(match.groups())
    return None


def page_file(loc: str) -> Path | None:
    path = loc.replace(SITE, "")
    if path.endswith("/"):
        return Path(path.lstrip("/")) / "index.html"
    if path.endswith(".html"):
        return Path(path.lstrip("/"))
    return None


def main() -> int:
    xml = SITEMAP.read_text(encoding="utf-8")
    stale: list[tuple[str, str, str]] = []

    def fix(match: re.Match[str]) -> str:
        block = match.group(0)
        loc_match = LOC_RE.search(block)
        if not loc_match:
            return block
        loc = loc_match.group(1)
        path = loc.replace(SITE, "")
        file = page_file(loc)
        if file is None or not file.exists():
            return block
        shown = shown_date(file.read_text(encoding="utf-8"))
        if not shown:
            return block
        current_match = LASTMOD_RE.search(block)
        if not current_match:
            # Nothing written: the build fills this one from git history.
            return block
        current = current_match.group(0).strip().replace("<lastmod>", "").replace("</lastmod>", "")
        if current and current >= shown:
            return block
        stale.append((path, current, shown))
        block = LASTMOD_RE.sub(f"    <lastmod>{shown}</lastmod>\n", block, count=1)
        return block

    updated = BLOCK_RE.sub(fix, xml)

    if WRITE and stale:
        SITEMAP.write_text(updated, encoding="utf-8")

    for path, current, shown in stale:
        print(f"sitemap lastmod: {path}: page says {shown}, sitemap says {current}", file=sys.stderr)
    if stale and not WRITE:
        return 1
    if WRITE:
        print(f"sitemap lastmod: raised {len(stale)} stale entr{'y' if len(stale) == 1 else 'ies'}")
    else:
        print("sitemap lastmod ok: no hand-written lastmod is older than the date its page shows")
    return 0


if __name__ == "__main__":
    sys.exit(main())
