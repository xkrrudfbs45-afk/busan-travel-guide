# Go2Busan SNS 15-day audit — 2026-12-09

## Scope
- Window: 2026-12-09 through 2026-12-23 inclusive, account-local dates.
- Priority: zh-TW, then ja, then en/US.
- Main baseline: 46a0a8d3925f4f700e02ae1dc7d1475b094c8ed8.
- Read-only comparison: main Instagram/Threads schedules and instagram-state/threads-state publish logs.
- No schedule, state branch, LIVE setting, external account, approved post, or production deployment changed.

## Schedule and localization
### Instagram
- 45 posts: TW 15 / JP 15 / US 15.
- 39 approved, 6 draft.
- 42 verified; 3 needs_check (all Dec 10 Taejongdae/Danubi).
- All 45 have localized guide paths and profile-link CTA.
- Important tracking gap: all 45 guide_url values lack UTM query parameters and no per-post UTM field is present in the inspected schedule objects. Do not claim Instagram campaign attribution is configured merely because the profile-link CTA exists. Proposed: use a trackable market-specific profile URL or explicit campaign redirect; retain country-specific canonical landing pages.
- Draft holds: Dec 10 Danubi (3) for unresolved current operation status; Dec 12 Hamilton (3) pending final price-card render approval.

### Threads
- 90 posts: TW 30 / JP 30 / US 30.
- All 90 currently approved; 30 per market.
- 75 have localized link replies with UTM; 15 intentionally linkless conversational posts.
- Exact text duplicates: 0.
- Local slots in schedule: TW 08:00/20:00 Asia/Taipei; JP 08:00/20:00 Asia/Tokyo; US 08:00/18:00 America/New_York.
- 45 market/date pairs reuse the same theme label across both slots. No exact copy duplication, but practical morning tips and evening conversation should be differentiated.

## Publish-log reconciliation
### Current window (Dec 9–23, account-local)
- Instagram: no entries yet for this window; current scheduled posts begin at local noon. No Missed or Failed inferred.
- Threads: 1 confirmed Published in this window: d36-jp-1, Dec 9 08:00 JST, permalink https://www.threads.com/@go2busan.jp/post/DgtIp3jDlt9
- Taiwan Dec 9 08:00 post is not due at 08:29 KST (Taipei 07:29); do not mark missed.
- No current-window Missed or Failed entries observed.
### Cumulative state branches
- Instagram: 62 entries; 53 published / 9 missed / 0 failed.
- Threads: 204 entries; 167 published / 37 missed / 0 failed.
- Existing historical misses remain untouched. Do not replay.
### LIVE evidence
- Latest inspected Threads scheduled run #48155164621 completed successfully; job log explicitly shows THREADS_LIVE=true and JP/US/TW tokens configured. It reported no due posts at that run time; subsequent state log confirms the JP post above.
- Instagram LIVE was not independently verified from a current-window scheduled job log in this pass. Do not infer publication from schedule status or absent log entries.

## Content and fact-check findings
1. Dec 10 Danubi/Taejongdae: all three Instagram variants remain Draft/needs_check. Threads Dec 10 JP/US posts correctly describe the July suspension notice and conflicting Busan tourism hours page, explicitly saying current operation and shuttle status are unclear and should be checked with the operator. Keep this neutral; no current service claim.
2. Dec 12/19 Gwangbok-ro event times: future Threads copy now uses Dec 12 15:00–22:00 and Dec 19 17:00–20:00, matching Visit Busan current event detail. Source: https://www.visitbusan.net/schedule/view.do?boardId=BBS_0000010&dataSid=6525&menuCd=DOM_000000304010000000
3. Dec 12/19 Gwangalli drone show: schedule copy uses Frozen Kingdom: The Lost Sun on Dec 12 and Anpanman's Winter Vacation on Dec 19, 19:00/21:00. Recheck operator notice immediately before each post; weather/communications may cancel or delay.
4. Dec 21 New Year countdown: Instagram and Threads posts cite Busan Festivals Organization as of Nov 18 and say exact start time is unannounced. This is stale for a Dec 21 publication. No current official Dec 31 countdown program notice was surfaced in this check. Mark these posts for fresh official-source recheck before approval/publication; do not add unconfirmed time, road-control, or transit-extension claims.
5. Dec 22 winter lights: official Busan City/Visit Busan sources confirm Gwangbok-ro Winter Light Tree Festival Dec 4, 2026–Jan 31, 2027, 17:30–22:30; Haeundae Light Festival Nov 28–Jan 10, 18:00–23:00. Sources: https://www.busan.go.kr/eng/bsevents/1764928 and https://www.busan.go.kr/eng/bsnews01/1765134
6. KTX booking: Korail Oct 8 official release confirms foreign-traveller booking window expanded to two months from Oct 1. The foreigner booking page still displays old one-month wording, so avoid stating a universal exact sale-release time. Source: https://info.korail.com/info/selectBbsNttView.do?bbsNo=199&key=911&nttNo=27403

## Image and card QA
- AI-generated illustration credit appears in all inspected Instagram captions.
- Existing final render files for the entire 45-post window were not visually opened in this pass; 320/360/390px crop QA is not complete.
- Keep the previously documented holds: Danubi imagery must not depict an operating train as current; Hamilton price card requires final rendered review.
- Do not approve third-party images without documented source/license/attribution.

## Proposed actions (not applied to main)
- Add market-specific UTM tracking to Instagram profile destinations or a controlled redirect; test actual profile-link destinations, not only schedule metadata.
- Re-verify Dec 21 New Year countdown copy against a fresh official notice; otherwise keep time-sensitive claims out.
- Preserve Danubi and Hamilton Draft holds until their respective operator/art checks are complete.
- Differentiate Threads morning utility posts from evening conversational posts without changing cadence.

## Change boundary
- This report-only proposal does not modify active schedules, publish logs, approvals, LIVE settings, images, or external accounts.
- No replay, repost, schedule change, merge, or production deployment.
