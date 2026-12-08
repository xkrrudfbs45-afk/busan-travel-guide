# Go2Busan SNS 15-day audit — 2026-12-08

## Scope
- Window: 2026-12-08 through 2026-12-22 inclusive, each account's local date.
- Market priority: zh-TW, then ja, then en/US.
- Main baseline: `c62ffac619b38576869ade5ceaf3b00e34c4a424`.
- Read-only sources: active Instagram and Threads schedules; `instagram-state/publish-log.json`; `threads-state/publish-log.json`; latest publisher workflow jobs; official event/operator sources.
- No external account actions, replay, LIVE-setting changes, or production deployment.

## 1. Schedule and localization
### Instagram
- 45 posts: TW 15 / JP 15 / US 15.
- Main status: 36 approved, 9 draft.
- Verification: 42 verified, 3 needs_check (all Dec 10 Danubi/Taejongdae).
- Local schedule: 12:00 in each market; 45/45 UTC-to-local conversion correct.
- Localized guide URL, Instagram UTM metadata, and profile-link CTA: 45/45.
- Draft holds:
  - Dec 8 Christmas Village: US/JP/TW (3) — image set replacement not yet generated/visually approved.
  - Dec 10 Taejongdae/Danubi: US/JP/TW (3) — current operation status unresolved; image mismatch also previously identified.
  - Dec 12 Hamilton: US/JP/TW (3) — price-card currency line had a strike-through-like rendering; rerender/review required.

### Threads
- 90 posts: TW 30 / JP 30 / US 30.
- Main status: 90 approved.
- Verification: 35 verified, 55 evergreen.
- Local time slots: TW 08:00/20:00 Asia/Taipei; JP 08:00/20:00 Asia/Tokyo; US 08:00/18:00 America/New_York.
- Link replies with localized guide URLs and complete UTM fields: 75/90; 15 intentionally linkless conversational posts.
- Exact text duplicates: 0.
- 45 market/date pairs share the same theme label across the two daily slots; no exact copy duplication, but keep practical-tip and conversation roles distinct.

## 2. Publish-log reconciliation
### Current window (Dec 8–22, account-local)
- Instagram: 0 published / 0 missed / 0 failed / 45 no-log.
- Threads: 1 published / 0 missed / 0 failed / 89 no-log.
- Actual published post: `d35-jp-1`, Dec 8 08:00 JST; permalink:
  https://www.threads.com/@go2busan.jp/post/Dgqj5BYlU9h
- At 08:25 KST, Dec 8 Taiwan 08:00 post had not reached its 09:00 KST slot; Japan's 08:00 post was already in the log. No unlogged future slot was labelled missed.

### Cumulative state-branch totals
- Instagram: 53 published / 9 missed / 0 failed.
- Threads: 161 published / 37 missed / 0 failed.
- Five newly recorded historical Threads misses (outside this current window): `d33-jp-2`, `d34-jp-1`, `d33-us-1`, `d33-us-2`, `d32-tw-2`. All have attempts=0 and no permalink; the publisher marked them missed after the late window. No API failure is recorded. The precise Actions scheduling gap that caused the missed attempts remains unconfirmed.
- Historical misses were not replayed.

### LIVE evidence
- Latest inspected scheduled Instagram run #47904028506: completed success; job log shows `INSTAGRAM_LIVE=true`, publisher reported no current due posts, failures or misses. This run preceded the local-noon Dec 8 slots.
- Latest inspected scheduled Threads run #47939752180: completed success; job log shows `THREADS_LIVE=true`. That particular run executed just before the JP 08:00 slot and reported no due posts. The state branch subsequently records the JP permalink above.
- LIVE was read from workflow logs, not inferred from missing publish-log entries.

## 3. Official fact checks and corrections needed
### P1 — Gwangbok-ro Dec 12 and Dec 19 times
Visit Busan's current event detail lists:
- Dec 12 Street Festa & Balcony Music Show: **15:00–22:00**.
- Dec 19 Balcony Music Show: **17:00–20:00**.
Official source: https://www.visitbusan.net/schedule/view.do?boardId=BBS_0000010&dataSid=6525&menuCd=DOM_000000304010000000

Main still has six approved Threads posts with stale times:
- Dec 12: `d38-us-2` (3–9 p.m.), `d39-jp-2` (15:00–21:00), `d38-tw-1` (15:00–21:00).
- Dec 19: `d45-us-2` (6–9 p.m.), `d46-jp-2` (18:00–21:00), `d45-tw-1` (18:00–21:00).
A proposal branch corrects all six, clears their prior approvals and returns them to draft pending owner reapproval. The Dec 5 historical copy in the source calendar was deliberately left untouched.

### Gwangalli December drone shows
Official operator notice confirms:
- Dec 12: Frozen Kingdom: The Lost Sun.
- Dec 19: Anpanman's Winter Vacation in Gwangalli, with laser show.
- Winter performances: 19:00 and 21:00, about 12 minutes; weather/communications can cancel or delay.
Sources:
https://www.gwangallimdrone.co.kr/notice/gwanganri-m-deuronraiteusyo-12weol-gongyeon-peurogeuraem-annae-3
https://www.visitbusan.net/schedule/view.do?boardId=BBS_0000010&dataSid=6522&menuCd=DOM_000000304010000000

### Danubi/Taejongdae
The Taiwan Threads post `d36-tw-1` remains approved but is status-neutral: it identifies the July 10 suspension notice, notes the conflicting regular-hours page, and tells readers to confirm directly with the operator. It does not assert current suspension or current shuttle operation. The issue remains unresolved; do not add operating hours, fares, or shuttle-day claims without a current operator notice.
The three Instagram Dec 10 variants remain draft/needs_check.

### Christmas Village
Busan City confirms Nov 26–Dec 20 Thu–Sun operation and Dec 21–25 daily operation; Dec 8 Tuesday is closed and the next open day is Dec 10.
Source: https://www.busan.go.kr/eng/bsevents/1762667
The three Instagram variants remain draft due to artwork remediation, not because the closure fact is unverified.

### Hamilton
Dream Theatre's current official notices confirm preview performances Dec 15–16, main run Dec 17–Jan 16, weekday 19:30 and weekend 14:00/19:00, 170 minutes, and current age/ticket information.
Sources:
https://www.dreamtheatre.co.kr/Info/Notice/NoticeDetail?num=363
https://www.dreamtheatre.co.kr/Performance/Performance/Detail?num=131
The three Dec 12 Instagram variants remain draft pending the corrected price-card rerender.

### KTX advance booking
Korail's Oct 8 official press release confirms that foreign travellers' booking window expanded from one month to two months on Oct 1, 2026.
Source: https://info.korail.com/info/selectBbsNttView.do?bbsNo=199&key=911&nttNo=27403
The foreigner booking homepage still displays the older one-month wording alongside 07:00, so the two-month window is confirmed but the exact release time should be checked on the live booking screen rather than stated as an unconditional rule.
https://www.korail.com/global/eng/main

### Winter lights
- Haeundae Light Festival: Nov 28–Jan 10, 18:00–23:00, free.
  https://www.busan.go.kr/eng/bsnews01/1765134
- Millak Luce Festa: through Jan 10, daily 18:00–23:30.
  https://www.busan.go.kr/news/totalnews01/view?dataNo=73611

## 4. Image/card QA
- PR #875 merged Dec 7 after image-by-image review of three replacement sets:
  - Dec 9 milmyeon: five cold-broth milmyeon images, no seafood.
  - Dec 17 airport-to-Seomyeon: five winter scenes, no blossoms.
  - Dec 19 night views: all five unmistakably nighttime.
  Source PR: https://github.com/xkrrudfbs45-afk/busan-travel-guide/pull/875
- Dec 8 Christmas Village: prior set had spring/blossom-like foliage and a horizontal artifact through the ticket-price area. Replacement set prompts are defined, but replacement JPEGs have not yet been generated/visually approved.
- Dec 10 Taejongdae: prior renders showed generic skyline/bridge/rail imagery inconsistent with natural cliffs and non-operating Danubi context. New prompt set exists; fresh images/renders still required.
- Dec 12 Hamilton: prior price card visually struck through the won line. Currency copy was changed; current rendered cards still need rerender and review.
- The Instagram art-review manifest is empty by design; exact per-image approval is opt-in in the publisher. PR #875 documents manual review for its three released sets. A follow-up policy improvement could make per-image review mandatory, but this would globally block unreviewed Instagram posts; it is not included in this content-correction PR.
- No unlicensed third-party photo was added. AI illustration labels remain.
- A full 320/360/390px crop review of all future cards is not complete. Do not treat prompt metadata or prior QA as a complete visual sign-off.

## 5. Proposal branch changes
- Branch: `audit/sns-2026-12-08-event-time-corrections`
- Base main SHA: `c62ffac619b38576869ade5ceaf3b00e34c4a424`
- Updated:
  1. `content/social/threads-30day/schedule.json`: six incorrect Dec 12/19 event-time posts corrected, previous approvals cleared, status returned to draft.
  2. `marketing/threads-december-2026-calendar.md`: matching future-date source calendar copy corrected. Expired Dec 5 copy was not changed.
  3. This audit report.
- No active main schedule, publish-log, state branch, LIVE setting, external account, or production deployment was changed.
- No replay, repost, workflow dispatch, or schedule-time change.

## 6. CI and deployment
- PR will be opened as Draft.
- CI must be read separately after PR creation.
- No merge or production deployment is authorized or performed.


## 7. PR submission status — 2026-12-08

- Draft PR #878 opened: https://github.com/xkrrudfbs45-afk/busan-travel-guide/pull/878
- Head: `ac7bcaa9fc644e6aef92a28e28db64e957afc53f`; base: `c62ffac619b38576869ade5ceaf3b00e34c4a424`.
- Changed files: 3 (Threads schedule, December source calendar, this report).
- PR comparison: 3 commits ahead, 0 behind.
- At the first post-creation check, no PR workflow runs or combined status checks had appeared yet; CI is pending/not reported as passed.
- PR remains Draft, unmerged; no production deployment.
