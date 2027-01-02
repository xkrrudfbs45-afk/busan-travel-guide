# Go2Busan SNS audit — 2026-12-27

## Scope and safety
- Audit window: 2026-12-27 through 2027-01-10, using account-local dates.
- Priority: zh-TW, then ja, then en/US.
- Read-only review of active schedules and state-branch publish logs; no active schedule, approved post, publish log, account setting, external account, or deployment changed.
- Public event facts rechecked on 2026-12-27.

## Schedule coverage

### Instagram
- 15 scheduled records: TW 5 / JP 5 / US 5.
- 12 approved + verified for Dec 27–30; 3 Dec 31 countdown records remain draft + needs_check.
- No Instagram records are scheduled for Jan 1–10.
- Exact caption duplicates: 0.
- All 15 records have market-specific localized guide paths and Instagram UTM profile links.
- Dec 27–30 themes: Busan temples, Catchtable global use, late arrival at Busan Station, Nampo neighbourhood. Dec 31 is the New Year's countdown draft.

### Threads
- 32 scheduled records in the window: TW 12 / JP 10 / US 10.
- 29 approved; 3 Dec 31 event posts remain draft + needs_check.
- Jan 1 contains only two TW posts; no JP or US Jan 1 post and no posts Jan 2–10.
- Exact text duplicates: 0.
- 11 records have link replies; all use market-specific UTM links. Other posts intentionally use conversation-first copy without links.
- Local slot time zones are Asia/Tokyo, Asia/Taipei and America/New_York. Publisher validation passed.

## Publish-log reconciliation at 2026-12-27 08:37 KST

### Instagram state
- Cumulative log: 110 records; 97 published / 13 missed / 0 failed.
- Latest actual posts are Dec 26:
  - JP: https://www.instagram.com/p/DhZVw6ujWUg/
  - TW: https://www.instagram.com/p/DhZcok0Dbod/
  - US: https://www.instagram.com/p/Dha16ITlJOe/
- Dec 27 Instagram slots are scheduled for 12:00 account-local time and had not arrived at audit time; do not classify them as missed.
- Historical missed reasons: 2 records contain an actual 403 “Application request limit reached”; 11 have attempts=0 and no recorded error. Do not infer a root cause for the latter.

### Threads state
- Cumulative log: 312 records; 275 published / 37 missed / 0 failed.
- Dec 27 JP 08:00 JST post is published:
  https://www.threads.com/@go2busan.jp/post/Dhbe_6bD2dz
- Remaining Dec 27 slots had not arrived at audit time.
- All 37 historical missed records have attempts=0 and no recorded API error; root cause is not established by the log.
- Reply completion must be counted separately from parent-post publication.

## LIVE and workflow evidence
- Latest publisher job logs at 2026-12-26 23:30 UTC (2026-12-27 08:30 KST) explicitly show INSTAGRAM_LIVE=true and THREADS_LIVE=true.
- Instagram publisher run: https://github.com/xkrrudfbs45-afk/busan-travel-guide/actions/runs/52025252919
  - 29 tests passed, 0 failed.
  - Result: 12 future Instagram posts waiting; 0 published, 0 missed, 0 failed, 0 blocked_qa, 0 blocked_art.
- Threads publisher run: https://github.com/xkrrudfbs45-afk/busan-travel-guide/actions/runs/52025197968
  - 31 tests passed, 0 failed; schedule validation reports 348 posts OK.
  - Result: 0 published, 0 missed, 0 failed in that run.

## Image and card QA

- All upcoming Instagram records use AI illustration entries with an AI-generated credit.
- Existing state-branch render assets:
  - Dec 27: all three markets have five JPEGs, .hash and qa.json.
  - Dec 28: JP and TW have five JPEGs and QA; US has no rendered cards/QA yet.
  - Dec 29–30: no rendered cards/QA yet in the state branch at audit time.
  - Dec 31: all three markets have five JPEGs and QA, but schedule status remains draft / needs_check.
- Sampled automated QA files report ok=true, problems=[] and card_count=5. This is layout/spec QA, not human review of scene accuracy, mobile crop, contrast or copy legibility. Actual JPEG visual review was not completed in this run.
- instagram-state/art-review.json has an empty approvals object.
- Critical gap: scripts/instagram/publish.mjs enforces exact image+prompt human approval only when INSTAGRAM_REQUIRE_ART_APPROVAL=true. The current workflow does not pass that environment variable; the latest live run reports blocked_art=[] despite the empty approval manifest. This means the intended per-image human approval policy is not currently enforced by the workflow.

## Public fact checks

- Visit Busan's current notice confirms the Gwangalli M Drone × Laser Show on Dec 31 at 23:50, one performance, 3,000 drones, with possible weather/communications cancellation or delay:
  https://www.visitbusan.net/schedule/view.do?boardId=BBS_0000009&dataSid=6551&menuCd=DOM_000000204012000000
- The separate 2027 Countdown Busan event is listed for Dec 31–Jan 1, 22:00–00:20:
  https://www.busan.go.kr/eng/bsevents/1766345
- Keep the two programs distinct. The 23:50 one-time drone show is not the whole 22:00–00:20 Countdown Busan programme.
- Suyeong-gu's 90-minute metro extension is reported by local coverage citing the district's Dec 21 transport plan; station-specific last-train times were not verified in an operator timetable. Do not publish exact station departures yet:
  https://www.joongdo.co.kr/web/view.php?key=20261221010007448
- The 13th Haeundae Light Festival runs Nov 28, 2026–Jan 10, 2027, 18:00–23:00, according to the district's official channel:
  https://www.youtube.com/watch?v=IbHbRfrh7Ko
- Visit Busan's current event list also shows Gwangbok-ro Winter Light Tree Festival through Jan 31 and Oncheoncheon Light Festival through Feb 10:
  https://www.visitbusan.net/schedule/list.do?boardId=BBS_0000009&paging=ok&startPage=1

## Taxi fact check
- Dec 26 taxi carousel is generic metered-taxi guidance, not a K.Ride feature claim. Its 1330 tourist-complaint CTA is supported by the Korea Tourism Organization's official complaint-center guidance:
  https://english.visitkorea.or.kr/svc/contents/infoHtmlView.do?menuSn=454&vcontsId=140632
- Current Kakao Mobility K.Ride information confirms Google/Apple/email sign-up and overseas-issued cards plus Alipay/GrabPay payment options; do not generalize to every card or payment method:
  https://www.kakaomobility.com/k-ride
- VisitKorea's travel-app guide describes K.Ride's built-in driver translation and says a Korean phone number is not required:
  https://english.visitkorea.or.kr/svc/contents/infoBscView.do?vcontsId=1594983

## Proposed actions
1. Fill Jan 2–10 with new drafts, starting with Haeundae Light Festival and practical winter transport/return-home guidance; localize TW first, then JA/EN.
2. Complete and manually inspect all Dec 28–30 Instagram renders before the relevant slots. Do not treat missing future renders as published or failed.
3. Keep Dec 31 event posts draft-only until weather, transport and venue notices are checked close to publication.
4. Enforce per-image approval by passing INSTAGRAM_REQUIRE_ART_APPROVAL=true to the publisher. This PR proposes that one-line workflow change; it is not merged and does not affect current live operations.
5. Perform human review of each five-card set at full size and mobile crops, checking venue/season match, 4:5 framing, safe area, contrast, and image credit.

## Release boundary
- No approved schedule or publish-log edited.
- No post replayed or externally published.
- No PR merged; no production deployment.
