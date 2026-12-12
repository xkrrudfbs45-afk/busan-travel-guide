# Go2Busan SNS Audit — 2026-12-12

## Scope
- Account-local publishing window: 2026-12-12 through 2026-12-26.
- Priority: Traditional Chinese (Taiwan), then Japanese, then English (US).
- Read-only sources: main Instagram and Threads schedules; `instagram-state/publish-log.json`; `threads-state/publish-log.json`.
- No schedule, approval, state log, LIVE setting, external account, or production deployment was changed.

## Schedule inventory
- Instagram: 45 slots in the window, 15 per market. 42 approved and 3 draft (the three Dec 12 Hamilton variants). All 45 are marked verified; all have five cards and AI illustration credit.
- Threads: 90 slots, 30 per market; all approved. 35 verified and 55 evergreen. No exact duplicate text found.
- Instagram guide URLs are localized (root, /ja/, /zh-tw/) and captions contain profile-link CTAs. The `guide_url` field itself has no UTM query string; `bio_link_url` is a separate field and must be validated against the actual live profile before claiming attribution.
- Threads: 64 of 90 posts have link replies with UTM; 26 have no link reply. The no-link entries should be checked as intentional conversation-first posts, not automatically treated as errors.
- Instagram local-noon slots map to 03:00 UTC (JP), 04:00 UTC (TW), and 17:00 UTC (US, EST). Threads uses JP/TW 08:00 and 20:00, US 08:00 and 18:00 local.

## Publish-log reconciliation
- Instagram state log: 67 entries total; 55 published, 12 missed, 0 failed. For Dec 12–26, no slot is yet due at the audit time and none has a log entry.
- Threads state log: 222 entries total; 185 published, 37 missed, 0 failed.
- In the current window, `d39-jp-1` is published at 2026-12-11T23:00:50Z (08:00 JST Dec 12), permalink https://www.threads.com/@go2busan.jp/post/Dg03DPXGU2g; reply_status=done.
- Other Dec 12–26 Threads slots have no log entry at the audit time and are not classified as missed or failed.
- Instagram Dec 11 US slot `ig-dec20-1211-us` is approved and scheduled for 2026-12-11T17:00Z, but no corresponding state-log entry exists at 2026-12-12 08:36 KST. This is overdue relative to its scheduled time; confirm the next state-branch update and workflow execution before classifying it missed. Do not replay it.

## Editorial / visual QA
- Dec 12 Hamilton Instagram variants (US/JP/TW) remain draft; this is appropriate until the final card render and price typography are visually approved. The factual note was checked Dec 3 against Dream Theatre's notice; recheck show availability before publication.
- The previously reported Danubi operating-status conflict remains a hold until the operator's current notice is confirmed.
- The Instagram art-review registry was not fetched in this run, so image-by-image human approval cannot be claimed. AI credit metadata is present on the sampled scheduled items; licensing for any non-AI assets must be evidenced separately.
- Full 320/360/390px rendered-card review was not completed.
- The active Instagram schedule contains 162 historical/future entries; the 45-item window is Dec 12–26. No expired event was recommended for replay.

## Recommended follow-up
1. Inspect the Dec 11 US Instagram workflow run and state-branch update for `ig-dec20-1211-us`; preserve the no-replay rule.
2. Validate `bio_link_url` against the live profile and add campaign-level UTM only through an approved proposal.
3. Complete Taiwan-first human visual review and record image/prompt hashes before enabling any mandatory art gate.
4. Keep Hamilton and Danubi posts draft until final visual and operational checks are recorded.

## Change / deployment status
- This PR adds only this audit report.
- No active schedule or publish-log was modified.
- No external publication or re-publication was performed.
- CI and production deployment are not claimed; verify PR checks after creation.
