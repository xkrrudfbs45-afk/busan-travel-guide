# Go2Busan SNS audit — 2026-12-31

## Scope and method
Read-only review of active main schedules and state-branch publish logs on 2026-12-31 08:39 KST. Window: 2026-12-31 through 2027-01-14 inclusive, using each account's scheduled local date. Market priority: zh-TW, ja, en/US.

Files inspected:
- content/social/instagram/schedule.json (main)
- content/social/threads-30day/schedule.json (main)
- publish-log.json (instagram-state)
- publish-log.json (threads-state)

No active schedule, approved post, state branch, publish log, account variable, external account, or production deployment was changed. No post was replayed.

## 1. Active schedule coverage
Only 10 active records fall in the 15-day window:
- Instagram: 3 records, all on Dec 31 (US/EN, JP/JA, TW/zh-TW). All are draft and verification=needs_check.
- Threads: 7 records: TW 4, JP 1, US 2. Five are approved (including evergreen records); two are draft/needs_check (one TW and one US). The TW Dec 31 08:00 slot is also draft/needs_check.
- No active schedule records were found for Jan 2–14 on either platform. This is a coverage gap, not a missed-post count.

Local schedule times:
- Instagram: JP Dec 31 12:00 JST; TW Dec 31 12:00 Asia/Taipei; US Dec 31 12:00 America/New_York.
- Threads: TW Dec 31 08:00 and 20:00 Asia/Taipei; JP Dec 31 20:00 JST; US Dec 31 08:00 and 18:00 America/New_York; TW Jan 1 08:00 and 20:00 Asia/Taipei.

At the audit timestamp (Dec 31 08:39 KST), these future slots were not yet due. Their absence from logs is not evidence of a miss.

## 2. State-log reconciliation
Cumulative state-branch totals:
- Instagram: 122 entries = 109 published, 13 missed, 0 failed.
- Threads: 335 entries = 298 published, 37 missed, 0 failed.

Historical missed diagnosis:
- Instagram: one missed entry has a recorded 403 `Application request limit reached` after one attempt; the other 12 have attempts=0 and no API error recorded.
- Threads: 37 missed entries have attempts=0 in the inspected log; no API rejection is recorded.
- These are historical items, outside the current due window. Do not replay or bulk-republish them.
- Published entries carry permalinks; current Dec 31 slots have not yet reached their scheduled times at audit time.

## 3. Localization, links, CTA and artwork
- Instagram Dec 31 set is present in English, Japanese and Traditional Chinese, with localized guide URLs and localized profile-link CTA. All three remain draft / needs_check; none is publication-ready.
- AI artwork credit is present in the three Instagram records, but a credit line is not proof of human visual approval. The inspected `main/instagram-state/art-review.json` path does not exist (404); do not claim that the current approval manifest was verified.
- Threads records are market-specific. Before release, inspect the full copy for Taiwan-first Traditional Chinese naturalness, distinct Threads-native conversational framing, country-specific URL/UTM, and CTA destination. Do not infer UTM completeness from a guide URL alone.
- The active 15-day window is severely underfilled; the separate draft inventories are not automatically active publisher schedules.

## 4. Fresh public fact check
- Haeundae Light Festival is officially listed for Nov 28, 2026–Jan 10, 2027, daily 18:00–23:00. It is a valid early-January topic only through Jan 10. Sources: Busan City English events listing and Visit Busan.
- Countdown Busan official site currently shows Dec 31, 2026–Jan 1, 2027, 22:00–00:20 on its main page. Its alternate `/index2027` page shows a different end time and drone-show duration. Use the current main page timetable as the cited schedule, and avoid conflicting end-time claims unless organizer confirmation resolves the discrepancy.
- Busan Citizen's Bell Tolling at Yongdusan Park is listed by Busan City for Dec 31 23:00–Jan 1 00:30, with the countdown/bell ceremony program 23:55–00:17.
- Busan Metro's Dec 28 public notice reports up to 104 minutes of extended service and 48 additional trips on Dec 31; Jan 1 morning additions are also reported. Do not state station-specific last-train times without the operator's route/direction table.

## 5. LIVE and release controls
Repository search confirms that the publisher workflows use `INSTAGRAM_LIVE` and `THREADS_LIVE`, but the current account-level variable values were not independently confirmed in this audit. Therefore actual publication of future slots is not inferred from schedule status. Publisher-run success, if any, is not equivalent to a published post; state-log permalink is the publication evidence.

## 6. Required work before release
1. Create Jan 1–14 records for TW first, then JP and US, in a separate draft campaign; do not silently activate or merge over existing schedules.
2. Recheck all event, transit, price, business-hour and transport claims against current official/operator sources immediately before approval.
3. Confirm country URL + UTM and CTA destination for each record.
4. Render every Instagram card and perform mobile crop/readability and place/food/season consistency review.
5. Require explicit human approval tied to exact AI image and prompt hashes; an AI credit alone is insufficient.
6. Keep missed historical records immutable and never auto-replay them.

## Source links
- https://www.busan.go.kr/eng/bsevents/1762645
- https://www.visitbusan.net/schedule/view.do?boardId=BBS_0000009&dataSid=6503&menuCd=DOM_000000204012000000
- https://www.countdownbusan.co.kr/
- https://www.countdownbusan.co.kr/index2027
- https://www.busan.go.kr/eng/bsevents/1766347
- https://www.tbn.or.kr/notice/majornews_view.tbn?BOARD_ID=N012&newsCD=N000000813322
