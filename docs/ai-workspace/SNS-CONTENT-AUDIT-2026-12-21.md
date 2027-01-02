# Go2Busan SNS 15-day audit — 2026-12-21

## Scope and safety
- Audit window: 2026-12-21 through 2027-01-04, using each account's local calendar date.
- Market priority: zh-TW, then ja, then en/US.
- Read-only inputs: main Instagram schedule, main Threads schedule, `instagram-state/publish-log.json`, `threads-state/publish-log.json`, and `instagram-state/art-review.json`.
- No schedule, approved copy, publish log, state branch, LIVE setting, token, external account, or deployment was changed.
- No missed or expired post was replayed.

## 1. Active schedule coverage
### Instagram
- 33 entries in the 15-day local-date window: 30 approved and 3 draft.
- Market split: US 11, JP 11, TW 11.
- Each market has one approved post per day from Dec 21–30, plus one Dec 31 draft marked `needs_check`.
- Jan 1–4 have no Instagram entries for any market.
- Gap against 45 daily market slots: 12 entries (four dates × three markets).

### Threads
- 68 entries in the 15-day local-date window: 65 approved and 3 draft.
- Market split: JP 22, US 22, TW 24.
- JP and US have two posts daily Dec 21–31; one post per market on Dec 31 is draft / `needs_check`.
- TW has two posts daily Dec 21–Jan 1; one Dec 31 event post is draft / `needs_check`.
- Jan 2–4 have no entries for any market; JP and US also have no Jan 1 entries.
- Gap against 90 daily market slots: 22 entries (JP 8, US 8, TW 6).

## 2. Publish-log reconciliation
- Instagram state log: 92 historical entries — 79 published, 13 missed, 0 failed.
- Threads state log: 276 historical entries — 239 published, 37 missed, 0 failed.
- The latest published entries through Dec 20 have permalinks in the state logs. The Dec 21 JP Threads morning slot is logged as published; the TW 08:00 Taipei slot was not yet due at the audit timestamp (08:50 KST / 07:50 Taipei). Instagram's Dec 21 noon-local slots were also not yet due.
- No currently due, scheduled post in this audit window was found overdue without a log entry. Historical missed entries are not classified as new failures.
- LIVE repository variables are not exposed by these read-only repository files; no inference is made about future live publication.

## 3. Fact and localization findings
- The Dec 31 countdown copy is correctly held as draft pending final review. Official organizer timetable: concert 22:40–23:50, countdown 23:50–24:00, drone/multimedia show 00:00–00:20 at Gwangalli Beach. This must be distinguished from the separate Gwangalli M Drone Light Show notice, which lists a single Dec 31 session at 23:50.
- Busan's separate Yongdusan Park bell-tolling event is listed for Dec 31 23:00–Jan 1 00:30; do not conflate it with the Gwangalli programme.
- Dec 26 Gwangalli theme should use the official wording “Santa & Friends: Mission Complete!”.
- Instagram guide URLs and bio-link UTM values use the correct EN root, /ja/, and /zh-tw/ locale paths; source=instagram, medium=social, market campaign and date content values are present in sampled Dec 21–30 records.
- Threads link replies use market-specific locale paths and source=threads / medium=social / threads30_[market] campaign values. Repository targets do not prove that live profile links or live account settings match.
- Threads pairs generally separate practical tips from conversation/evergreen posts. Keep this distinction; do not copy Instagram captions verbatim.
- AI artwork credits are present in the sampled scheduled records. However, `instagram-state/art-review.json` has an empty approvals object. The final rendered JPEG set and mobile crops were not independently inspected in this run, so no visual approval is claimed.

## 4. Image gate and PR status
- The main-branch artwork release standard requires per-image approval matching exact image and prompt hashes, reviewer identity, and timestamp.
- The current state-branch review manifest has zero approvals.
- PR #948 remains open and Draft. Its purpose is to remove the optional approval bypass. CI checks were not independently confirmed in this run because the PR head commit/check-run detail was not available from the retrieved PR metadata. Do not describe CI as passed or production deployment as completed based on this audit.
- Existing AI-art posts should remain blocked until their exact assets receive valid review records.

## 5. Fresh official event candidates for the empty Jan 1–4 slots
These are candidates for new drafts, not permission to schedule or publish:
- 4th Oncheoncheon Light Festival: Dec 18, 2026–Feb 10, 2027; light installations 17:00–23:00; Dongnae Station underpass to Suan Elementary School. Official Visit Busan listing: https://www.visitbusan.net/schedule/view.do?boardId=BBS_0000009&dataSid=6523&menuCd=DOM_000000204012000000
- 2026 Seomyeon Light Festival: Oct 29, 2026–Feb 14, 2027; Seomyeon 1-beonga area. Official Visit Busan listing: https://www.visitbusan.net/schedule/view.do?boardId=BBS_0000009&dataSid=6507&menuCd=DOM_000000204012000000
- 3rd Millak Luce Festa: Nov 14, 2026–Jan 10, 2027; 18:00–23:30; Millak Waterfront Park. Official Visit Busan listing: https://www.visitbusan.net/schedule/view.do?boardId=BBS_0000009&dataSid=6508&menuCd=DOM_000000204012000000
- 2027 Korea Grand Sale Busan event: Dec 23, 2026–Feb 13, 2027; 12:00–20:00; Nampo Station Exit 7 fountain plaza. Confirm event-specific eligibility and offers before writing benefit claims. Official Visit Busan listing: https://www.visitbusan.net/schedule/view.do?boardId=BBS_0000009&dataSid=6544&menuCd=DOM_000000204012000000

## 6. Recommended next actions
1. Create a new draft-only 4-day content batch for Jan 1–4: Instagram 12 localized posts; Threads 22 localized posts. Taiwan Traditional Chinese gets first editorial review.
2. Recheck countdown copy on Dec 30–31 against organizer and Busan City notices; preserve the distinction between the Gwangalli countdown programme and the regular drone-show listing.
3. Render all scheduled Instagram carousels and inspect every card at phone-size, then create exact image/prompt-hash approvals in the state manifest. Do not approve from prompt metadata alone.
4. Audit all event and venue imagery for correct district, season, actual subject, license/credit, and AI-illustration labeling.
5. Keep existing approved schedules and state logs untouched. Any new content should enter through a separate draft PR; no external publication or schedule activation without owner approval.
