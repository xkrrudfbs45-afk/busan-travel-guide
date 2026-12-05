# Go2Busan SNS audit — 2026-12-05

## Scope
- Window: 2026-12-05 through 2026-12-19 inclusive, each account's local date.
- Markets: zh-TW first, then ja, then en/US.
- Baseline main commit: d0a92c1ec8a8a9b4a3552abe8079aa493405a1fe
- Active files read: content/social/instagram/schedule.json; content/social/threads-30day/schedule.json; instagram-state/publish-log.json; threads-state/publish-log.json.
- Schedule blob SHAs: Instagram 4087fc9fca0516357b65fc9253e8826e6c7e8367; Threads bbee16186a4ec19aeac64c02e4e4ea9979ae7b60.

## 1. Slot coverage and state
- Instagram: 45 posts, 15 per market. 34 approved, 11 draft. Verification: 42 verified, 3 needs_check.
- Threads: 90 posts, 30 per market. 73 approved, 17 draft. Verification: 31 verified, 57 evergreen, 2 needs_check.
- Instagram publish-log for this future window: 45 no-log; Threads: 90 no-log. At 2026-12-05 08:22 KST, the next local publish times had not yet arrived. Do not classify no-log as missed/failed.
- State-branch cumulative entries: Instagram 47 published, 9 missed, 0 failed; Threads 150 published, 32 missed, 0 failed. These are historical totals, not the current-window outcome.
- No new current-window permalink can be reported before scheduled attempts. No account LIVE inference is made.

## 2. Time-sensitive fact conflicts — hold exact claims until organiser confirmation
### Dec 5 Gwangbok-ro Street Festa
Official sources conflict:
- Visit Busan English event detail: 15:00–22:00.
- Visit Busan Korean event detail: 16:00–22:00.
- MCST festival listing: 16:00–21:00.
Therefore do not treat 15:00–22:00 as settled. The TW Threads draft d31-tw-1 and JP draft d32-jp-2 include 15:00–22:00. Hold these drafts or remove the exact time pending organiser confirmation. Do not edit approved copy without owner approval.

### Dec 5 Gwangalli drone show theme
Official listings conflict:
- Visit Busan December programme and Busan City English notice list “Secrets of the Deep” with laser show.
- The operator's official programme page currently lists “Avengers: Doomsday in Gwangalli” for Dec 5.
Hold the theme name in d31-tw-1 and any derivative copy until the operator confirms. Times are winter 19:00 and 21:00; weather cancellation/delay warning should remain.

### Dec 12 Gwangalli drone show theme
- Visit Busan lists “Frozen Kingdom: The Lost Sun”.
- Operator official programme page lists “Secrets of the Deep” for Dec 12.
Hold theme name in d38-tw-1, d39-jp-1 and d38-us-2 until confirmed.

### Gwangbok-ro Balcony Music Show times
- Visit Busan English event detail lists Dec 12/19, 17:00–20:00.
- Visit Busan Korean event detail lists 18:00–21:00.
Hold exact time in d39-jp-2, d38-tw-1 and Dec 19 d46-jp-2 pending organiser confirmation. Avoid propagating either time as settled.

## 3. Existing drafts that are appropriately held
- Instagram Dec 7 US/TW shark posts are draft; copy now says barrier removed Dec 1, last confirmed sighting Oct 27, location unknown. Keep as draft until final editorial review.
- Instagram Dec 8 all three markets are draft; Christmas Village closed Tue Dec 8, next open Thu Dec 10. This is consistent with Busan City schedule.
- Instagram Dec 10 all three markets are draft and needs_check; Danubi train status remains unresolved. Threads d37-jp-1 and d37-us-1 are also draft/needs_check. Do not publish until operator confirms current train and shuttle operation.
- Instagram Dec 12 all three Hamilton posts are draft; current copy correctly distinguishes Dec 15–16 previews and Dec 17–Jan 16 main run. Keep draft until final date-of-publication recheck.
- Threads Christmas Village d35-jp-1, d35-us-1 and d34-tw-1 are draft and correctly identify Dec 8 closure and Dec 10 next opening.

## 4. Localisation, links and creative
- Instagram guide_url paths are market-localised (root EN, /ja/, /zh-tw/). bio_link_url carries utm_source=instagram, utm_medium=social, campaign dec02_21_{market}, and date-based utm_content.
- Threads schedule schema contains no URL/reply field and post text in the 90-post window contains no direct go2busan.com URL. If links are intended, verify whether the publisher or a separate reply workflow appends them; do not claim link/UTM delivery from schedule data alone.
- Threads exact-text duplicates in the 90-post window: 0. Themes are grouped into paired slots; review that each pair remains meaningfully distinct (practical tip vs conversation prompt).
- AI-generated art credits are present on the sampled Instagram records. This audit did not inspect all rendered JPEGs or mobile crops; do not mark visual QA complete from prompt metadata alone.
- Instagram CTA is present in captions, but bio_link_url is a profile-link target, not proof that the live account profile was updated.

## 5. Recommended changes
1. Hold Dec 5 Street Festa and drone theme specifics until organiser resolves source conflicts.
2. Hold Dec 12 drone theme and Balcony Music exact time until organiser confirmation.
3. Keep Danubi posts draft/needs_check.
4. Maintain the corrected Dec 8 Christmas Village closure and Dec 7 shark status; no stale/future tense reuse.
5. Add a publisher-level test or explicit schedule field documenting whether Threads link replies are sent; current schedule itself contains no URL.
6. Complete final rendered-card review (all languages, 4:5 crop, text contrast and 320/360/390 px) before approving image-dependent posts.

## Safety boundary
No active schedule, approved copy, publish-log, state branch, LIVE variable, external account or deployment was changed. No post was published, replayed or rescheduled. This branch contains only this audit report.
