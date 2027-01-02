# SNS Audit — 2026-12-29

## Scope and safety
- Audit date: 2026-12-29 08:23 KST.
- Window reviewed: 2026-12-29 through 2027-01-12 inclusive (15 calendar days).
- Markets: TW (Traditional Chinese) priority, then JP and US/English.
- Read-only review of main schedules, Instagram/Threads state-branch publish logs, publisher workflows, and recent workflow runs.
- No approved post, schedule, account setting, publish log, or external account was changed. No post was republished.

## Schedule coverage
### Instagram
- 9 scheduled records in the 15-day window: Dec 29 (3 markets), Dec 30 (3 markets), Dec 31 (3 markets).
- Dec 29 and Dec 30 records are approved (6); Dec 31 New Year's Eve records are draft (3).
- No Instagram records exist for Jan 1–12.
- Local slot conversion: JP 12:00 JST, TW 12:00 Taipei, US 12:00 EST.

### Threads
- 19 scheduled records: TW 8, JP 5, US 6.
- 16 approved; 3 draft (JP Dec 31 08:00, US Dec 31 08:00, TW Dec 31 08:00).
- Coverage ends Jan 1; no records exist Jan 2–12.
- Local slots are encoded with Asia/Taipei, Asia/Tokyo and America/New_York. The TW account has two posts daily at 08:00 and 20:00 through Jan 1; only two TW posts exist on Jan 1.
- The Jan 2–12 gap is a real schedule gap, not a publish failure.

## State-branch reconciliation
- Instagram state branch: 116 total log records — 103 published, 13 missed, 0 failed.
- Threads state branch: 324 total log records — 287 published, 37 missed, 0 failed.
- The scheduled IDs in the current Dec 29–Jan 1 window have no publish-log entries yet. At audit time their scheduled local times had not elapsed; therefore none is classified missed or failed.
- Most recent log entries are dated Dec 28. Instagram URLs:
  - JP: https://www.instagram.com/p/DhefWCbke1q/
  - TW: https://www.instagram.com/p/DhemO0hgM1P/
  - US: https://www.instagram.com/p/Dhf_fY1lL5b/
- Threads URLs:
  - TW: https://www.threads.com/@go2busan.tw/post/DheKpqdEX8_
  - JP: https://www.threads.com/@go2busan.jp/post/DhfWLm7nN5B/
  - US: https://www.threads.com/@go2busan.us/post/Dhfj6zLFW2B/
- Recent scheduled publisher runs completed successfully, but a successful GitHub Actions run is not proof of a live social post. The workflows use repository-wide INSTAGRAM_LIVE / THREADS_LIVE switches, not separately visible per-account LIVE switches. Account-specific LIVE configuration was not verifiable through the available repository read surface; do not infer live state.

## Image/card release blockers
- Instagram cards for approved Dec 29 set `ig-dec20-1229-station-late` are absent from `instagram-state/cards` (no card directory or QA manifest).
- Instagram cards for approved Dec 30 set `ig-dec20-1230-nampo` are likewise absent.
- Dec 31 set `ig-ny2027-gwangalli` has five JPEGs and QA metadata (`ok=true`, five cards), but `art-review.json` has an empty approvals object.
- `scripts/instagram/publish.mjs` makes exact-image/prompt human approval opt-in via `INSTAGRAM_REQUIRE_ART_APPROVAL=true`; the main workflow currently does not pass this environment variable. PR #996 proposes enabling it. PR #948 separately proposes fail-closed default behavior. Neither is merged.
- AI illustration credits are present in the schedule. QA success does not replace individual human visual review, mobile-crop review, or rights review. Do not treat the Dec 31 carousel as cleared for release.

## Fact-check and localization issues
1. New Year's Eve show duration conflict: the organiser's dedicated 2027 page says the drone show is 00:00–00:10; the organiser homepage says 00:00–00:20. The scheduled captions/cards say 00:00–00:20. Suyeong-gu / VisitKorea describe about 30 minutes from 23:50, but this does not resolve the organiser-page conflict. Hold exact end-time wording until the organiser confirms one authoritative timetable.
   - https://www.countdownbusan.co.kr/index2027
   - https://www.countdownbusan.co.kr/
   - https://english.visitkorea.or.kr/svc/contents/contentsView.do?vcontsId=44651
2. Metro special service: the Dec 28 report confirms up to 104 minutes' extension and 48 additional trains on Dec 31, plus 22 additional trains from 06:00 on Jan 1. The exact station/direction last-train times in the draft, road closure 23:00–01:00 and beach-area Wi-Fi suspension 21:00–01:00 need direct operator/city notice links in the content source register before approval.
   - https://www.yna.co.kr/view/AKR20261228051500051
3. Threads Homigot post: copy correctly says Homigot is in Pohang, not Busan. The US link-reply calls it a “local Busan guide”; change that CTA to identify it as a Pohang day-trip guide. Keep it separate from Busan event claims.
4. Instagram Dec 29 Busan Station carousel includes Bus 1003 and late-night transit claims. Its verification is dated Dec 7; recheck current route/last service from official transit sources before the scheduled slot.
5. Threads copy is not mechanically duplicated across platforms and Taiwan's posts are conversational. However, the 15-day calendar is not actually populated beyond Jan 1. Preserve market-native Threads formats and build TW first for Jan 2–12.

## Link / CTA review
- Instagram bio links include market paths (/ja/, /zh-tw/, English root) and UTM source/medium/campaign/content.
- Threads link replies use market paths and UTM for linked posts; non-linked conversational posts use replies/questions as CTA.
- Fix the Homigot CTA wording as noted above. No broken URL was asserted without a live URL test.

## Recommended editable work
- Add Jan 2–12 draft slots, TW first, then JP and EN; do not change existing approved records or schedule times in this audit.
- Hold New Year's Eve event copy until show end time is reconciled against the organiser.
- Add official-source references for route-specific last trains, road closure and Wi-Fi suspension.
- Render missing Dec 29/30 card sets and complete five-card, mobile-crop, exact-image human review before any release.
- Merge neither existing art-gate PR without review: #996 and #948 remain open drafts at audit time.
- Keep missed historical posts as missed; do not replay or backfill them automatically.

## CI / deployment
- Latest scheduled Instagram and Threads publisher runs completed successfully and their test/validation steps passed.
- This audit is a documentation-only draft PR. Its own CI status is pending until GitHub reports it.
- No merge, deployment, schedule edit, or external publication was performed.
