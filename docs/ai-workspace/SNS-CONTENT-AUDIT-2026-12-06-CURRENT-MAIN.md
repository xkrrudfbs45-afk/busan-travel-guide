# Go2Busan SNS 15-day audit — 2026-12-06

## Scope
- Window: 2026-12-06 through 2026-12-20 inclusive, account-local dates.
- Markets: zh-TW first, then ja, then en/US.
- Baseline main SHA: 94e310ecb6e8714a982f68f2a05e7b2260a55d60
- Active schedules read: `content/social/instagram/schedule.json`, `content/social/threads-30day/schedule.json`.
- State logs read: `instagram-state/publish-log.json`, `threads-state/publish-log.json`.
- No main-branch schedule, state log, LIVE variable, external account, or production deployment was changed.

## 1. Schedule coverage, approval and local time
### Instagram
- 45 posts: TW 15, JP 15, US 15.
- Status: 34 approved, 11 draft.
- Verification: 42 verified, 3 needs_check (all three Dec 10 Danubi posts).
- UTC-to-market-local conversion: 45/45 consistent. Scheduled local time is 12:00 for each market (JP 03:00 UTC, TW 04:00 UTC, US 17:00 UTC in December).
- All 45 have localized guide URLs, `bio_link_url` with Instagram UTM fields, and localized profile-link CTA copy.

### Threads
- 90 posts: TW 30, JP 30, US 30.
- Status: 75 approved, 15 draft.
- Verification: 29 verified, 59 evergreen, 2 needs_check (Dec 10 JP/US Danubi).
- UTC-to-market-local conversion: 90/90 consistent. TW 08:00/20:00 Asia/Taipei; JP 08:00/20:00 Asia/Tokyo; US 08:00/18:00 America/New_York.
- 73/90 posts have localized link replies with `utm_source=threads`, `utm_medium=social`, campaign and content tags. 17 are intentional linkless conversation posts.
- Exact text duplicates: 0. However, 45 market/date pairs use the same theme label for both daily slots. Keep the two roles distinct (practical tip vs conversational prompt) rather than repeating the same angle.

## 2. Publish-log reconciliation at 2026-12-06 08:53 KST
### Current 15-day window
- Instagram: 0 published / 0 missed / 0 failed / 45 no-log. The next Instagram slots had not yet reached their local noon publication times.
- Threads: 1 published / 0 missed / 0 failed / 89 no-log. The published post is `d33-jp-1`, Dec 6 08:00 JST, permalink:
  https://www.threads.com/@go2busan.jp/post/DglaR6Mm6cv
- No-log items before their scheduled time are not classified as missed or failed.

### Historical cumulative state
- Instagram: 50 published, 9 missed, 0 failed.
  - Seven missed records dated Dec 2–4 have attempts=0 and no permalink; these indicate the publisher did not attempt the posts within its late window.
  - Two older US missed records (Nov 18–19) each have one attempt and HTTP 403 `Application request limit reached`.
- Threads: 154 published, 32 missed, 0 failed.
- Historical missed posts were not replayed.

### LIVE and scheduled workflow evidence
- Latest available scheduled Instagram run #47581779200: success; job log explicitly shows `INSTAGRAM_LIVE=true`; publisher reported current-window posts as waiting, with no failures or misses.
- Latest available scheduled Threads run #47559196735: success; job log explicitly shows `THREADS_LIVE=true`; publisher reported no due posts in that run.
- Tokens were present in those run environments, but no token values are recorded here. LIVE was confirmed from workflow logs, not inferred from absence of log entries.

## 3. Time-sensitive facts and required holds
### P1 — Danubi train: approved Taiwan Threads post is stale
- `d36-tw-1` is currently approved and marked evergreen, but says the July 10 suspension notice is the latest information and asserts the train remains suspended.
- Busan Tourism Association's July 10 notice says the train was suspended from July 3 until the urgent safety inspection ends and a free shuttle began July 4. Busan GeoPark's current page still lists regular Danubi train hours and fares. These sources conflict; no current operator restart/continuation notice was found.
- The other Dec 10 posts (IG TW/JP/US and Threads JP/US) are already draft/needs_check.
- Proposal in this branch: downgrade `d36-tw-1` to draft/needs_check and clear its old approval. Do not state current suspension or current shuttle service until the operator confirms. This change exists only on this proposal branch; main is untouched.
- Sources:
  - https://bta.or.kr/noticeDetail?keyword=&no=1637&page=1&st=
  - https://www.busan.go.kr/geopark/taejongdae

### P1 — Gwangbok-ro Dec 12 event time
- The current Threads drafts `d38-tw-1` and `d39-jp-2` describe Dec 12 Balcony Music Show as 17:00–20:00.
- Newer Visit Busan event detail (dataSid=6524) lists the Dec 12 combined Street Festa & Balcony Music event as 15:00–22:00, and the Dec 19 Balcony Music Show as 17:00–20:00. An older Visit Busan entry still contains conflicting legacy dates/times.
- Proposal in this branch: update only the two already-draft posts to distinguish Dec 12 combined event (15:00–22:00) from Dec 19 Balcony Music Show (17:00–20:00), and mark verification needs_check pending owner/event-day review.
- Source: https://www.visitbusan.net/schedule/view.do?boardId=BBS_0000009&dataSid=6524&menuCd=DOM_000000204012000000

### P1 — Gwangalli Dec 5 cancellation / expired copy protection
- The operator's official notice dated Dec 4 confirms the Dec 5 19:00 and 21:00 performances were cancelled due to forecast rain and strong winds.
- Old Dec 5 Threads drafts `d31-tw-1`, `d32-jp-1`, and `d32-jp-2` still contain event copy but remain draft and have past slots. They were not published and are outside this audit window. Do not reissue them.
- The operator's December program confirms Dec 12 “Frozen Kingdom: The Lost Sun”; the 12/12 drone-show theme in the current drafts is correct. Weather cancellation/delay warning should remain.
- Sources:
  - https://www.gwangallimdrone.co.kr/notice-en/notice-of-performance-cancellation---gwangalli-m-drone-light-show-saturday-dec-5
  - https://www.gwangallimdrone.co.kr/notice-en/gwangalli-m-drone-light-show-september-performance-announcement-2-copy-2

### Other current content checks
- Spa Land Dec 6: official Shinsegae page confirms adult ₩26,000, 09:00–22:00 (last entry 21:00), up to four hours, luggage storage ₩3,000 for the first five hours. Threads `d33-jp-1` was published; its key details match the official page.
  - https://www.shinsegae.com/store/entertainment/centum-spaland.do?storeCd=S
- Christmas Village Dec 8: posts correctly state Tuesday closure and next opening Dec 10; they remain draft. Busan City confirms Thu–Sun through Dec 20, then daily Dec 21–25.
  - https://www.busan.go.kr/eng/bsevents/1762667
- North Port shark Dec 7: TW/US Instagram posts remain draft and accurately state barrier removed Dec 1, last confirmed sighting Oct 27, location unknown; no special trip for a sighting.
- Gamcheon Dec 16: current AI art prompts now show terraced pastel hillside houses, stepped alleys, residential details and respectful visitor scenes; no obvious coastal skyline/bridge mismatch in the prompt metadata.

## 4. Image/card QA and limitations
- AI illustration credit metadata is present on the Instagram schedule records.
- Dec 6 Instagram TW/JP/US each have a five-card `qa.json` with `ok=true`; the stored `.hash` matches the QA `spec_hash`.
- Danubi art prompts no longer depict a train in service; they show coastal landscape and shuttle-stop scenes.
- This run verified QA metadata and prompts, but did not complete a human visual inspection of every final JPEG or all 320/360/390px mobile crops. Do not mark the entire 15-day visual review complete from QA metadata alone.
- No unlicensed third-party photo was added in this proposal. AI illustration credit labels remain.

## 5. Proposal branch changes
- Branch: `audit/sns-2026-12-06-current-main`
- Main SHA used: `94e310ecb6e8714a982f68f2a05e7b2260a55d60`
- Changed schedule records only in proposal branch:
  1. `d36-tw-1`: approved/evergreen -> draft/needs_check; approval cleared due unresolved Danubi status conflict.
  2. `d38-tw-1`: corrected Dec 12 Gwangbok-ro combined event window; remains draft/needs_check.
  3. `d39-jp-2`: corrected Dec 12 and Dec 19 event/time distinction; remains draft/needs_check.
- All changes are proposals only. No schedule times, publish-log entries, LIVE settings, or external posts were changed on main.
- No replay/republication.

## 6. Deployment
- PR will be opened as Draft.
- CI must be read separately after PR creation.
- No merge or production deployment is authorized or performed.
