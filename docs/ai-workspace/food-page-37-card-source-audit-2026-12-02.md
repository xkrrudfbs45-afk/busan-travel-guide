# 37-card Busan food page source audit — 2026-12-02

## Scope

- Public page: `/zh-tw/guides/busan-newspaper-food-picks/`
- Page currently contains 37 cards. This is a separate Go2Busan editorial collection, not the user's original 43-place Naver list.
- 32 cards now have a direct or grouped 부산일보/부산ONNA article URL in the page.
- 2 cards remain without a verified individual article URL: 영진돼지국밥 남구청점, 명당만두.
- 3 cards are Go2Busan editorial additions, not newspaper features: 깡통골목할매 유부전골 본점, 남포쭈꾸미, 할매쭈꾸미.
- Article publication date is not a current operating-status check. Most card-level public business snapshots remain dated 2026-11-11 and were not directly reconfirmed with stores in this pass.

## Corrections applied to the public page

1. Added article titles, dates and direct source URLs to the 32 traceable cards.
2. Clarified grouped articles:
   - 평산옥: 2026-01-23 roundup that also covers 성일집 and other old restaurants.
   - 장우손부산어묵 and 이가네떡볶이: 2025-06-17 market-route roundup, not separate store profiles.
   - 양산국밥: 2026-04-17 노포×힙포 collaboration feature, not a current store notice.
   - 원조18번완당 and five other noodle cards: 2026-08-28 buckwheat-noodle feature.
3. Marked the 백광상회 date conflict: the article footer says 2014-12-31, while the category listing displays 2025-05-28.
4. Reworded "currently operating" statements as 2026-11-11 public-listing snapshots, explicitly not direct store confirmation.
5. Updated page `dateModified` to 2026-12-02 and separated the 2026-11-11 business-data snapshot from the 2026-12-02 source-date audit.

## Source and editorial cautions

- 2011 and 2016 articles are historical food/culture references. Their prices, hours and addresses must not be reused as current facts.
- Articles are source trails, not endorsements or ranking recommendations.
- No firsthand visit, tasting or current telephone confirmation is claimed.
- Exact article URL for 명당만두 has not been recovered; a category-list result shows the title, but the individual link is unresolved.
- No direct article URL was verified for 영진돼지국밥 남구청점 in this pass.
- The three Go2Busan editorial additions remain clearly separate from press coverage.

## Original 43-place source — still unresolved

The user-provided Naver blog index URL is:

`https://m.blog.naver.com/PostList.naver?blogId=xkrrudfbs45&tab=1`

The user had authorized reuse of the blog's content/photos in an earlier conversation. The Naver index and desktop/mobile page did not return retrievable post content in this run, and Library search did not surface an exported copy. No post list or photos were copied.

Do not conflate these separate datasets:
- the user's original 43-place Naver list (not recovered);
- the 41-name reconstructed snapshot with two unresolved slots;
- the 44-row validation tracker;
- the 37-card public page;
- the 12 earlier editorial/media additions.

The original 43 list remains unresolved; do not fill it by guessing or by treating the 37-card page as its replacement.

## Photo rights

No store-specific restaurant photo was added. The page continues to use generic, illustrative Wikimedia Commons images with page-level attribution:

| Asset | Credit shown on page | License shown on page | Use |
|---|---|---|---|
| Food_vendor_at_the_Bupyeong_Kkangtong_Night_Market.jpg | Christophe95 | CC BY-SA 4.0 | Market atmosphere only; not a named store |
| Busan_Milmyeon_20200522_001.jpg | Mobius6 | CC BY-SA 4.0 | Generic milmyeon image |
| Dwaeji_Gukbap_a0.jpg | CYAN | CC BY-SA 4.0 | Generic pork soup image |
| Korea-Busan-Pupyeong_Market-Eomuk_and_tteokbokgi-01.jpg | Junho Jung | CC BY-SA 3.0 | Generic market-food image |

The user's Naver photo authorization was not used because the exact posts/media were not retrievable. No new image rights are claimed.

## Verification status

- Source-link/date audit: 2026-12-02.
- Store-data snapshot already on page: 2026-11-11.
- Direct store calls/visits: none in this pass.
- Current operating status, prices, hours and branch identity: not newly verified.
- Production page changed: no; this is a proposed GitHub PR only.
- Merge/deploy: not performed.

See the companion CSV for the per-card source map.

## 2026-12-02 public business listing spot-check — 10 cards

A separate same-day spot-check was completed for cards 1–10. These are public listing snapshots, not store calls or visits. The per-store details and source URLs are in `food-page-37-card-business-spotcheck-2026-12-02.csv`.

- 진역밀면: address/phone align; hours conflict (Google 11:00–21:00 vs Tableling/BusanTaste 11:00–20:00, 15:00–16:30 break); public menu snapshot 7,500/7,500/7,000 KRW.
- 시민냉면밀면: current listing name is 시민냉면밀면, while the 2011 article title uses 시민냉면; address/phone and 11:00–20:00 listing captured.
- 부부한방밀면: address/phone align; 10:00 vs 11:00 opening-time conflict.
- 동방밀면: address/phone align; listing shows Mon–Sat 10:30–20:00, Sunday closed.
- 언제나밀면: address/phone align; hours not available in Google listing; secondary sources show 10:30–21:00 and a winter Monday closure.
- 선화당: address/phone align; Google listing shows Mon–Sat 10:00–18:00, Sunday 10:00–14:00.
- 수미식당: Dong-gu branch confirmed at 고관로 109-9 / 051-467-9509; Google search returned a different same-name Nam-gu restaurant, so branch identity must be preserved.
- 해풍횟집: current listing shows 진성로9번길 62 / 051-464-2231 / 10:00–22:30; older records show 139-3 Sujeong-dong, suggesting a move or address-history issue. Prices differ by platform.
- 북경: Dong-gu branch is 고관로 129 / 051-467-8117; Google search returned a different Yeongdo branch with the same name. Do not merge the two.
- 88수육: current listing shows 진성로9번길 52 / 051-467-8047; hours conflict between 11:00–21:30 and 11:00–20:00, with Sunday flexibility noted by one source. Public menu snapshot recorded.

The page now distinguishes the original 2026-11-11 public-data snapshot from these 10 additional 2026-12-02 listing checks. No direct calls, visits or tasting are claimed.


## Editorial-source wording correction

Two cards without a recovered individual article URL were tightened to avoid implying a verified press profile:
- 영진돼지국밥 남구청점 now states that the card refers to the Nam-gu Office branch and that its individual article URL has not been restored.
- 명당만두 now attributes the 30-year-history clue only to an article-list entry; the individual article URL, shop history and hand-made process remain unverified.

Final page QA after this change: 37 cards, 32 direct article URLs, 3 Go2Busan editorial additions, 2 unresolved individual article URLs, and 10 separate current-listing notes (47 provenance/source notes total).


A final wording pass also qualified the remaining 장우손부산어묵 and 이가네떡볶이 public listing lines as 2026-11-11 snapshots, not direct store confirmation.


## 2026-12-02 follow-up source verification

The linked BusanONNA pages were opened directly and their visible bylines checked:
- 선화당 (board_idx=67, idx=11180): 박종호 기자; published 2026-03-06.
- 88수육 (board_idx=65, idx=11119): 박종호 기자; published 2026-02-13.
- 할매곱창 (board_idx=67, idx=11123): 박종호 기자; published 2026-02-13.

Additional corrections to the public-listing spot-check:
- 선화당: the article headline says 2,600 KRW, while the body says 2,500 KRW. Neither is current pricing. The March 6 article records the proprietor's concern about continuing after customer numbers fell. A third-party visitor video published 2026-06-19 lists the same address, but it is not an official operating notice. The December 2 public listing still does not resolve current status; the page now advises confirming before a special trip.
- 부부한방밀면: Rockpin lists 명륜동 321, 1층, while ijip.app lists 명륜로138번길 21-3. The address conflict is now explicit; the page no longer treats the location as settled.
- 동방밀면: the road address 꿈나무길 239 and parcel address 영선동2가 222-1 are recorded together. Public opening-hour snapshots conflict materially: Rockpin 10:30–20:00, Tableling 10:30–19:00, EatRank/odiga 10:30–15:00. The page no longer publishes a single closing time as settled.
- 언제나밀면: retrievable directories support the address 과정로 172 but do not support the previously recorded phone and hours. Those values have been removed from the public page pending a traceable source.
- 시민냉면밀면: Tableling and Rockpin now provide linked public listing references; Tableling's current menu snapshot is recorded separately from the 2011 historical article.

No store calls, visits or tastings are claimed. These remain dated public-source snapshots, not direct confirmation.
