#!/usr/bin/env python3
"""Keep assets/data/search-index.json in step with sitemap.xml.

Usage:
    python3 scripts/search_index_coverage.py --write   add an entry for every sitemap guide page that has none
    python3 scripts/search_index_coverage.py           CI: exit 1 when a sitemap guide page is not searchable

Entry text comes from the page itself: <title> (without the " | Go2Busan" suffix),
<meta name="description">, the JSON-LD breadcrumb section and the <h1>.
Entries already in the file are never rewritten, so hand-written summaries stay as they are.
"""
from __future__ import annotations

import html as htmllib
import json
import re
import sys
from pathlib import Path

WRITE = "--write" in sys.argv[1:]
SITEMAP = Path("sitemap.xml")
INDEX = Path("assets/data/search-index.json")
SITE = "https://go2busan.com"
LOCALES = ["en", "ja", "zh-tw", "zh-cn", "ko"]

# Words that carry no search value in a Busan travel guide index.
STOP = {
    word
    for word in """
    a an and are as at be before busan by can do does for from guide guides how in into is it its
    of on or our the their there this to travel trip what when where which who why with you your
    best more than about after first time times new day days
    """.split()
}


def squash(text: str) -> str:
    return re.sub(r"\s+", " ", htmllib.unescape(text or "")).strip()


def locale_of(path: str) -> str:
    match = re.match(r"^/(ja|zh-tw|zh-cn|ko)/", path)
    return match.group(1) if match else "en"


def sitemap_guide_paths() -> list[str]:
    """Localized guide pages the sitemap lists. Hub and locale roots stay out of search."""
    xml = SITEMAP.read_text(encoding="utf-8")
    paths = []
    for loc in re.findall(r"<loc>([^<]+)</loc>", xml):
        loc = loc.strip().replace(SITE, "")
        if not loc.endswith("/"):
            continue
        if not re.match(r"^/(?:ja|zh-tw|zh-cn|ko)?/?guides/.+", loc):
            continue
        paths.append(loc)
    return paths


def page_file(path: str) -> Path:
    return Path(path.lstrip("/")) / "index.html"


def tags_for(path: str, title: str, h1: str, section: str) -> list[str]:
    tags: list[str] = []

    def push(value: str) -> None:
        value = squash(value)
        # A segment longer than a short phrase is a headline, not a keyword: CJK titles have no
        # spaces to split on, so they would otherwise arrive whole.
        if value and 1 < len(value) <= 24 and value not in tags:
            tags.append(value)

    if section:
        push(section)
    for word in re.split(r"""[\s|,·:;!?()\[\]"“”'’—–/]+""", title or h1 or ""):
        word = word.strip()
        if len(tags) >= 6:
            break
        if len(word) > 2 and word.lower() not in STOP:
            push(word)
    if h1 and h1 != title:
        push(h1)
    return tags[:8]


def entry_for(path: str) -> tuple[dict | None, str | None]:
    file = page_file(path)
    if not file.exists():
        return None, f"{path}: page file {file} missing"
    html = file.read_text(encoding="utf-8")

    title_match = re.search(r"<title>([^<]*)</title>", html)
    title = squash(title_match.group(1) if title_match else "")
    title = re.sub(r"\s*\|\s*Go2Busan\s*$", "", title, flags=re.I).strip()

    desc_match = re.search(r'<meta name="description" content="([^"]*)"', html)
    summary = squash(desc_match.group(1) if desc_match else "")

    h1_match = re.search(r"<h1[^>]*>([\s\S]*?)</h1>", html)
    h1 = squash(re.sub(r"<[^>]+>", "", h1_match.group(1) if h1_match else ""))

    section = ""
    crumb_match = re.search(r'"@type":"BreadcrumbList","itemListElement":(\[[\s\S]*?\])', html)
    if crumb_match:
        try:
            items = json.loads(crumb_match.group(1))
            section = squash(items[1].get("name", "") if len(items) > 1 else "")
            if re.fullmatch(r"(travel guides|ガイド|旅遊指南|旅游指南)", section, re.I):
                section = ""
        except (ValueError, AttributeError, KeyError):
            section = ""

    if not title:
        return None, f"{path}: <title> missing"
    if not summary:
        return None, f"{path}: meta description missing"
    return {"title": title, "url": path, "summary": summary,
            "tags": tags_for(path, title, h1, section)}, None


def main() -> int:
    paths = sitemap_guide_paths()
    index = json.loads(INDEX.read_text(encoding="utf-8"))
    known = {entry["url"] for entry in index}
    problems: list[str] = []

    # An entry that points nowhere is as harmful as a missing one: search would return a 404.
    # Hubs such as /guides/ are searchable without being in the sitemap, so test the page itself.
    for entry in index:
        if not page_file(entry["url"]).exists():
            problems.append(f"index entry has no page: {entry['url']}")
        if not entry.get("title") or not entry.get("summary"):
            problems.append(f"incomplete index entry: {entry['url']}")

    added: list[dict] = []
    for path in paths:
        if path in known:
            continue
        entry, problem = entry_for(path)
        if problem:
            problems.append(problem)
            continue
        if not WRITE:
            problems.append(f"no search-index entry for {path}")
        added.append(entry)

    if WRITE and added:
        # Group the new entries by guide slug so the locales of one guide sit together.
        def sort_key(entry: dict) -> tuple[str, int]:
            slug = re.sub(r"^/(?:ja|zh-tw|zh-cn|ko)?/?guides/", "", entry["url"])
            return slug, LOCALES.index(locale_of(entry["url"]))

        added.sort(key=sort_key)
        INDEX.write_text(
            json.dumps(index + added, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
        )

    for problem in problems:
        print(f"search-index: {problem}", file=sys.stderr)
    if problems:
        return 1

    if WRITE:
        print(f"search-index: {len(index)} entries, added {len(added)}, total {len(index) + len(added)}")
    else:
        print(f"search-index coverage ok: {len(index)} entries cover {len(paths)} sitemap guide pages")
    return 0


if __name__ == "__main__":
    sys.exit(main())
