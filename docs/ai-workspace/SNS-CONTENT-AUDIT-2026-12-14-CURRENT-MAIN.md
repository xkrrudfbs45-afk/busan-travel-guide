# SNS Content Audit — 2026-12-14

## Scope
- Local publishing dates: 2026-12-14 through 2026-12-28 inclusive.
- Priority: Traditional Chinese (Taiwan), Japanese, English (US).
- Read-only sources: main schedules, instagram-state/publish-log.json, threads-state/publish-log.json, instagram-state/art-review.json, publisher workflows.
- No schedule, approval, state log, LIVE variable, external account, or production deployment changed.

## Schedule inventory
- Instagram: 45 posts; 15 per market (US/JP/TW); all 45 status=approved and verification.status=verified.
- Threads: 90 posts; 30 per market (JP/US/TW); all 90 status=approved; 35 verified and 55 evergreen.
- Local-date conversion applied per account: JP UTC+9, TW UTC+8, US America/New_York (UTC-5 on these dates).
- Exact duplicate captions: 0 in both schedules.
- Instagram metadata theme is "bright" for all 45 posts; this is an over-broad label and prevents useful topic-distribution analysis. Actual guide subjects vary (eomuk, winter clothing, Gamcheon etiquette, airport transfer, solo dining, night views, Dongnae hot springs, New Year, lights, lodging, cash/cards, drone show, taxis, temples, restaurant booking).
- Threads has 15 topic groups with 6 posts each. Morning practical information and evening conversation should remain distinct.

## Link and CTA audit
- Instagram: guide_url 45/45 localized correctly; bio_link_url 45/45 contains UTM; CTA 45/45. UTM is in bio_link_url, not guide_url. Actual live profile link is not established by repository data.
- Threads: 62/90 link_reply entries contain UTM; 28 are link-free conversation posts. Do not treat those as failures without checking intent.
- AI illustration credit is present on all 45 Instagram schedule entries. This metadata alone does not establish final-render visual suitability or image licensing for non-AI assets.

## Publish-log reconciliation (local dates)
- Instagram state log totals: 58 published, 13 missed, 0 failed. For Dec 14–28 schedule IDs: 0 logged at audit time; Dec 14 local-noon slots had not yet arrived (JP/TW/US).
- Threads state log totals: 197 published, 37 missed, 0 failed. In Dec 14–28 local window, one item is already published:
  - d41-jp-1, 2026-12-14 08:00 JST, permalink https://www.threads.com/@go2busan.jp/post/Dg6AohCjv61
  - parent attempts=1; reply_status=done; reply_attempts=1.
- Remaining Dec 14 slots had not arrived at 08:53 KST: JP evening 20:00, TW 08:00 was 7 minutes ahead in Taipei local time, and US 08:00 EST was later that day.
- Current-window missed=0 and failed=0. Do not replay historic missed posts.

## Critical fact-check: Dec 26 Gwangalli theme
- Schedule copy uses "Santa and Friends: Mission Clear!".
- Busan Metropolitan City English notice and Visit Busan English calendar use "Santa & Friends: Mission Complete!" for Dec 26, 19:00 and 21:00.
- Korean Visit Busan uses "미션 클리어", which likely caused the literal English rendering. Use the official English title in EN; preserve natural localized Korean-derived wording in JA/TW.
- Official sources:
  - https://www.busan.go.kr/eng/bsnews01/1766064
  - https://www.visitbusan.net/schedule/view.do?boardId=BBS_0000010&dataSid=6522&menuCd=DOM_000000304010000000

## Critical fact-check: New Year countdown timing
- Dec 21 Instagram New Year posts cite a Nov 18 source and were last checked Nov 30.
- Current Busan City Dec 3 M Drone December schedule confirms Dec 31 single special M Drone show at 23:50.
- Separately, the official 2027 Countdown Busan/KNN page lists the Gwangalli event 22:00–00:10 and its drone segment at 00:00. These are overlapping official descriptions at the same beach; do not silently merge them or publish one definitive minute until the organizers clarify whether these describe separate or coordinated program segments.
- Yongdusan Citizen's Bell event is listed by Busan City for Dec 31–Jan 1, but detailed time/program remains unconfirmed in the current sources reviewed.
- Official sources:
  - https://www.busan.go.kr/eng/bsnews01/1766064
  - https://www.busan.go.kr/eng/bsevents/1766345
  - https://www.countdownbusan.co.kr/
  - https://www.busan.go.kr/news/totalnews01/view?amp%3BbbsNo=5&curPage=1&dataNo=73639&srchKey=sj

## Artwork release control
- instagram-state/art-review.json currently has approvals={} (empty).
- All 45 scheduled Instagram posts use AI artwork and have credit strings.
- The repository release standard says each AI image requires a human review record matching exact image SHA-256 and prompt SHA-256.
- This is a material evidence gap. Do not infer that posts are cleared from status=approved or from an empty blocked_art counter. Reconcile the actual rendered card filenames/hashes and publisher gate behavior before declaring these assets release-approved.
- This audit did not inspect all 225 rendered JPEGs or all 320/360/390px crops. No image QA completion is claimed.

## Other editorial checks
- Dec 25 Christmas Village post: official Busan notice confirms event ends Dec 25 and runs daily Dec 21–25; ensure "last day" wording does not imply entry after closing time.
- Dec 19 Anpanman show post: date/theme should be rechecked on event day and weather cancellation warning retained.
- Taxi content remains generic safety guidance; do not assert K.Ride foreign-card/phone-verification features without current official confirmation.
- Seafood market prices/fees remain shop-specific and must not be generalized.

## Change boundary
- This PR contains only this audit report.
- No active schedule, approved post, publish-log, LIVE setting, external account, or production deployment was changed.
- No past event or missed post was reissued.
