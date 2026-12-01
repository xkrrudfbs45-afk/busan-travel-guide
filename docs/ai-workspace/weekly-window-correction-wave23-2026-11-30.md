# Weekly event-window correction — Wave23 (2026-11-30)

## Purpose
Correct the localized weekly hub's focus period. As of 2026-11-30, the current next-7-day window is **Dec 7–14**, not Dec 14–21.

## Changes proposed
- Reorder the existing event callouts so Dec 7–14 is the current-week content, followed by the Dec 8–13 supplement, then the Dec 14–21 preview.
- Correct localized SEO title/description, OG/Twitter metadata, hero date and edition note across EN / JA / zh-TW.
- Preserve existing event facts, URLs, image and canonical/hreflang structure. Dec 14 is a boundary date and may appear in both windows where useful.

## QA boundary
- Exact-source files retrieved from main before editing.
- Three existing callouts per language were verified and reordered without rewriting their event details.
- Exact-head Technical SEO audit run #2879 passed: build, dependency-free audit, browser-script syntax, and rendered-layout checks at 1280/390/360px all completed successfully (https://github.com/xkrrudfbs45-afk/busan-travel-guide/actions/runs/46421340035).
- No booking, public posting, merge or production deployment performed.
