# Go2Busan SNS Audit — 2026-12-03

## Scope
- Main SHA: c144047b40452df25b8967def4f22278bd73028e
- Window: 2026-12-03 through 2026-12-17 inclusive, local account dates.
- Instagram: 45 scheduled posts (15 each for TW, JP, US).
- Threads: 90 scheduled posts (30 each for TW, JP, US).
- Priority order: Traditional Chinese (Taiwan), Japanese, English.

## Schedule and publication state
- Instagram: 45/45 approved in main; all 45 are scheduled for 12:00 local time (TW UTC+8, JP UTC+9, US America/New_York). No current-window publish-log entries yet; all first slots are still in the future at audit time.
- Threads: 90/90 approved in main; TW/JP slots 08:00 and 20:00 local, US 08:00 and 18:00 local.
- Current-window Threads: 1 published, 89 not yet due, 0 missed, 0 failed. Published item: d30-jp-1, 2026-12-03 08:00 JST, https://www.threads.com/@go2busan.jp/post/Dgdr5DNH6WY
- The same publisher run also posted d29-us-2 at 2026-12-02 18:00 ET (outside this window): https://www.threads.com/@go2busan.us/post/Dgdr9tRH8Pg
- Threads run #46990549861 completed successfully; THREADS_LIVE=true; JP and US account verification appeared in the run summary. TW had no due slot yet in that run, so no TW live status or post is inferred.
- Instagram current-window: 0 published, 0 missed, 0 failed; all 45 are scheduled after the audit time. The account-level INSTAGRAM_LIVE setting was not directly confirmed.

## Prior missed items (outside the current 15-day window)
- Instagram ig-dec20-1202-jp and ig-dec20-1202-tw are marked missed on instagram-state at 2026-12-02T11:01:15Z, attempts=0, no API error. The run history shows no Instagram publisher execution inside their 6-hour late window; the first recorded run processed them after the window and marked them missed. This is a workflow-run gap, not an API rejection. Do not replay or reissue.
- Historical Instagram API 403 misses from Nov 18–19 remain separate.
- No current-window Threads missed/failed entries were found.

## Localization, duplication, links and CTA
- Exact duplicate Threads text: 0.
- 45/45 same-day, same-market pairs share a theme; copy differs, but morning/evening topic roles need more variety.
- Threads: 66/90 posts have link replies (TW 23, JP 19, US 24); all 66 have utm_source=threads, utm_medium=social, campaign and content parameters. The other 24 are conversation-only.
- Taiwan Traditional Chinese simplified-only character guard: 0 flagged posts.
- Instagram: 45/45 have localized guide URLs and bio_link_url UTM metadata (utm_source=instagram, utm_medium=social, market campaign, date content). However scripts/instagram/publish.mjs does not read bio_link_url or update the account profile link; actual live bio-link attribution is not guaranteed by the publisher. Keep the profile link as a separately verified manual surface.
- CTA: Instagram captions use link-in-bio; Threads use 66 guide replies plus 24 conversation-only posts.

## Fact and content issues addressed in this proposal
1. Dec 3 Instagram event roundup: correct Street Festa to 15:00–22:00 and Balcony Music Shows (Dec 12 and 19) to 17:00–20:00, per the dedicated Visit Busan December notice. The current main schedule still has 16:00–22:00 / 18:00–21:00.
2. Dec 4 Traditional Chinese gukbap copy: replace 蝦醬 (shrimp paste) with 韓式鹽漬蝦（새우젓） for Korean salted fermented shrimp.
3. Dec 4–5 Threads event copy: remove unsupported “free” labels for Gwangbok-ro performances and winter lights; remove the unverified 24-minute laser-night duration; correct Street Festa to 15:00–22:00.
4. Dec 7 Bukangi: barrier was removed by Busan Port Authority on Dec 1; last confirmed sighting was Oct 27; current location is unknown. Remove “may have moved south” as an unconfirmed claim and avoid implying a current sighting.
5. Dec 8 Christmas Village: Tuesday Dec 8 is closed; next open day is Thu Dec 10. Through Dec 20 it runs Thu–Sun; Dec 21–25 daily. Entry windows: Thu–Fri 16:00–22:00; weekends 11:00–15:00 or 16:00–22:00 (no new entry 15:00–16:00); Dec 24–25 11:00–22:00. YES24 confirms ₩5,900–₩14,900 and free entry under 36 months with age proof.
6. Dec 10 Taejongdae Danubi: hold. The July suspension notice conflicts with the Busan GeoPark page that still lists normal train hours and fares. No current operator confirmation was found; art prompts showing tracks/train were replaced with pedestrian paths and shuttle-oriented scenes.
7. Dec 12 Hamilton: remove expired “Nutcracker · Dec 4” card. Dream Theatre confirms preview performances Dec 15–16 and main run Dec 17–Jan 16, plus showtimes, 170-minute running time and prices.
8. Dec 16 Gamcheon: existing AI prompts describe stacked hillside houses, stepped alleys and rooftop details appropriately. Final rendered cards are not yet present; visual approval remains pending.

## Image and card QA
- All 45 Instagram posts specify AI-generated artwork and an AI credit.
- Final render QA files exist for Dec 3 TW/JP/US sets (5 cards each, qa.json ok=true and spec hash matches). This is technical render QA; no explicit 320/360/390px crop test is recorded in qa.json.
- Future Dec 4–17 final card renders are not yet present in instagram-state; only raw art prompts are available. Do not mark those cards visually approved until rendered assets are reviewed.
- Danubi train/track prompts were removed in the proposal. Gamcheon prompts remain place-appropriate; final render review is pending.

## Proposed branch safety
- This PR changes only draft-branch schedule content and the source Threads calendar. It does not change publish_at_utc/local dates or posting times.
- Every touched post is set to status=draft and approval fields cleared in this proposal branch. It cannot publish unless the owner reviews and re-approves after merge.
- No publish-log, state branch, LIVE variable, account profile link, external account, or production deployment was changed.
- Existing PR #834 (Gwangbok-ro page corrections) and #835 (Dec 3–14 culture refresh) remain Draft and unmerged; neither currently updates the SNS schedule.

## Official sources
- Visit Busan December Street Festa / Balcony Music notice: https://www.visitbusan.net/schedule/view.do?boardId=BBS_0000009&dataSid=6482&menuCd=DOM_000000204012000000
- Visit Busan Gwangbok-ro Winter Light Tree Festival: https://www.visitbusan.net/schedule/view.do?boardId=BBS_0000009&dataSid=6505&menuCd=DOM_000000204012000000
- MCST Street Festa / Balcony Music admission information: https://www.mcst.go.kr/site/s_culture/festival/festivalView.jsp?pSeq=13470
- Busan City Christmas Village: https://www.busan.go.kr/eng/bsevents/1762667
- YES24 Christmas Village ticket notice: https://m.ticket.yes24.com/Notice/Detail.aspx?bid=18701
- Yonhap Bukangi barrier removal (Dec 1): https://www.yna.co.kr/view/AKR20261201071900051
- Busan GeoPark Taejongdae page (conflicting train information): https://www.busan.go.kr/geopark/taejongdae
- Gwangalli official show schedule and notice: https://www.gwangallimdrone.co.kr/en/home
- Hamilton official tour dates: https://hamiltonmusical.com/world-tour/tickets/
- Dream Theatre official Hamilton notice: https://www.dreamtheater.co.kr/Info/Notice/NoticeDetail?num=363
