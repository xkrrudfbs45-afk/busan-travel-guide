# Wave31 Food Research — 2026-12-02

## Executive summary

- Recovered the previously local-only Wave28 candidate file (202–211) into the repository.
- Added the final three names from the 2026 U슐랭 Busan list as candidates 232–234.
- Completed a 24-entry source index: 23 unique new leads map to IDs 212–234; 봉식당 is a cross-source duplicate already recorded as candidate 206 in the recovered Wave28 file.
- Exact-name duplicate audit before adding this batch: 15 main-branch candidate CSVs including the 44-row reconstruction, plus the Wave28 local CSV; no existing rows for 육미당찬, 분식회계 or 그집한우.
- Expanded the existing Japanese neighborhood food guide rather than creating a new URL, in line with owner direction in issue #613.
- Culture was not duplicated: PR #818 and #819 now cover Dec 3–16 and are merged; PR #821 separately covers the public-vote pork soup update and winter-light dates.

## Source provenance

1. U슐랭's 2026 new-entry map is a third-party visualization of the 2026 Post Office Recommended Food Guide. It lists 24 Busan-area entries. Use it as a discovery index, not as an official Go2Busan endorsement or proof of current operation.
2. Visit Busan's official resource page lists both the 2026 Busan Taste guide and the 2026 Post Office Recommended Food Guide as downloadable resources. The linked download payload was not parsed in this run, so the official PDF contents were not independently re-extracted.
3. Venue details below are public-listing snapshots checked on 2026-12-02. None was confirmed by calling or visiting the venue.

## Final three U슐랭 leads

### 232 — 육미당찬 (Yeongdo)

- Address snapshot: 부산 영도구 태종로 75 1층.
- Contact: Eatrank / Naver snapshot 0507-1485-2434; another directory returns 051-417-2414. Keep both in the conflict log; do not publish a phone until reconciled.
- Hours: Eatrank shows 11:30–23:00; Daangn / Rockpin / Superchart show 11:30–23:30. HOLD.
- Menu snapshot: signature adult ₩18,900; premium adult ₩23,900. Daangn distinguishes weekday lunch at ₩16,900 / ₩21,900. Do not flatten time-based pricing.
- Editorial angle: an all-you-can-eat meat restaurant in the Yeongdo / Nampo bridge approach area. Before describing meat cuts, side bar, self-service or cooking style, confirm the current menu directly.
- Sources: [U슐랭](https://ushulang.com/edition/new-2026), [Eatrank](https://eatrank.co.kr/%EB%A7%A4%EC%9E%A5/%EC%9C%A1%EB%AF%B8%EB%8B%B9%EC%B0%AC), [Daangn](https://www.daangn.com/kr/local-profile/%EC%9C%A1%EB%AF%B8%EB%8B%B9%EC%B0%AC-wrobf888t6yq/), [Rockpin](https://rockpin.ai/ko-kr/%EC%98%81%EB%8F%84/%EB%A7%9B%EC%A7%91/%EC%9C%A1%EB%AF%B8%EB%8B%B9%EC%B0%AC).

### 233 — 분식회계 (Jungang-dong, Jung-gu)

- Address snapshot: 부산 중구 대청로141번길 18 1층 (중앙동4가); administrative snapshot dated 2026-05-11 classifies it as a Korean restaurant.
- Phone / current hours: not sufficiently corroborated; leave blank.
- Menu snapshot only from U슐랭: 쫄우동 ₩7,000, 비빔만두 ₩7,500, 김초밥 ₩4,500.
- Editorial angle: a compact snack-meal option near the 40 Steps area if the current operation and menu are confirmed.
- Localization: preserve the Korean name 분식회계 in Hangul and romanize it only as a helper. Do not translate the pun literally as financial fraud; in Japanese explain that it is a Korean bunsik/snack-shop name.
- Sources: [U슐랭](https://ushulang.com/edition/new-2026), [administrative business snapshot](https://dining.ayo.pe.kr/restaurant/7057ddbd7989700467931de41ff3f7d3), [building / tenant record](https://heyzip.kr/building/2611010700100360023).

### 234 — 그집한우 (Haeundae)

- Address snapshot: 부산 해운대구 중동1로19번길 12 1층.
- Phone: 0507-1410-6306 on Naver-derived Eatrank / Daangn listings; a separate business lookup returned 051-747-9259. Do not publish until reconciled.
- Hours: 10:30–22:00 on Naver-derived listings; another business lookup returned 13:00–22:00.
- Menu snapshot, all per 100g: 갈비살 ₩15,900, 등심 ₩17,900, 안거미 ₩22,000, 차돌박이 ₩27,000, 육회 ₩20,000.
- Identity conflict: the administrative dataset records the same address as a meat-sales business, while consumer listings describe a dine-in Korean beef restaurant. Confirm the actual storefront and dine-in service before publication.
- Sources: [U슐랭](https://ushulang.com/edition/new-2026), [Eatrank](https://xn--299ayyj02d.com/%EB%A7%A4%EC%9E%A5/%EA%B7%B8%EC%A7%91%ED%95%9C%EC%9A%B0), [Daangn](https://www.daangn.com/kr/local-profile/%EA%B7%B8%EC%A7%91%ED%95%9C%EC%9A%B0-zj6yoen24vu9/), [administrative meat-sales record](https://dining.ayo.pe.kr/butcher/e2bcb01ad7352970555b69fa499f7e29).

## Candidate archive recovery

The local-only Wave28 file is now included in the repository as `food-candidates-202-211-wave28-2026-12-01.csv`. All ten remain HOLD. The 24-entry U슐랭 index maps the source list to candidate IDs; 봉식당 is the only cross-source duplicate and remains ID 206 rather than receiving a new ID.

The original approximately 43-item list is still not fully recovered. The 44-row reconstruction, 37-card public page, 12 incorporated additions, candidate ranges 41–84 and 102–234 remain separate datasets and must not be merged without identity-level reconciliation.

## Existing Japanese guide update — no new URL

Owner issue #613 pauses new guide URLs in every language. Therefore this batch does not create `/ja/guides/busan-local-food-picks/`. Instead, the existing `/ja/guides/local-food-by-neighborhood/` receives a compact dish-first section covering curry chicken near PNU, old-style tongdak in Dongnae, bokguk in Haeundae, nakgopsae in Beomil-dong, pork soup and milmyeon. It links to existing Japanese guides and keeps the Korean shop names for map searches.

The new section describes general dish/cooking context, not food sampled at those specific shops. No visit or newspaper endorsement is implied.

## Culture / PR state checked

- PR #818 merged to main at `832c42bf3ea8ade6ff879da2e5fc9b982cb5abc9`; exact-head CI run #2931 passed both local SEO hygiene and rendered-layout jobs.
- PR #819 merged to main at `3fdfc126170f1b5a0b1bb0e81fcd2a4fdd2f96dc`; exact-head CI run #2936 passed both local SEO hygiene and rendered-layout jobs.
- PR #821 remains Draft / Open; exact-head run #46780075507 passed both jobs. It updates the existing pork-soup history guides and the winter travel guide.
- The live production SHA was not verified: `go2busan.com/version.txt` was inaccessible through the web reader, and the Render connector has no selected workspace in this run. Do not infer deployment from merge.

## Photo rights

- New restaurant photographs used: 0.
- New photo licences cleared: 0.
- The Japanese guide reuses existing Commons assets already registered in `assets/data/image-credits.json`; no new image-credit entries are required.
- Do not use U슐랭, Naver, Daangn, review-platform or sponsored-blog images without asset-level commercial permission.

## Localized editorial drafts

### zh-TW
**SEO title:** 釜山美食候選清單：影島燒肉、中央洞小吃與海雲台韓牛  
**Meta:** 整理三個釜山美食研究候選：影島吃到飽烤肉、中央洞韓式小吃與海雲台韓牛。店家營業、分店、菜單價格仍待確認，並非親訪推薦。  
**SNS:** 釜山新增三個美食研究候選，分別是影島的肉類吃到飽、中央洞的麵食與點心，以及海雲台的韓牛燒肉。這些是公開資料整理，出發前請確認最新營業與菜單資訊，並非親訪評價。

### EN
**SEO title:** Busan Food Leads: Yeongdo BBQ, Jungang-dong Snacks & Haeundae Beef  
**Meta:** Three source-based Busan food leads in Yeongdo, Jungang-dong and Haeundae. Branch identity, current hours, menu prices and image rights remain unverified; these are not firsthand recommendations.  
**SNS:** Three more Busan food leads are on the research list: an all-you-can-eat meat venue in Yeongdo, a snack shop near Jungang-dong, and a Korean-beef listing in Haeundae. Check the exact business and current details before visiting; this is not a firsthand review.

### JA
**SEO title:** 釜山グルメ調査：影島の焼肉、中央洞の軽食、海雲台の韓牛  
**Meta:** 影島の食べ放題焼肉、中央洞の軽食店、海雲台の韓牛店を公開情報から調査。店舗の同一性、営業時間、価格、写真の利用権は確認中で、訪問レビューではありません。  
**SNS:** 釜山の新しいグルメ調査候補を3店追加しました。影島の食べ放題焼肉、中央洞の軽食店、海雲台の韓牛店です。公開情報に基づく候補で、実食レビューではありません。訪問前に店舗名・営業・メニューを確認してください。

## Next actions

1. Directly confirm identity, branch, current menu, prices, hours and phone for 232–234; keep all HOLD until then.
2. Mine the official 2026 Busan Taste guide PDF. Visit Busan lists it as a resource, but the download payload was not parsed in this run.
3. Continue reconstructing the original ~43-item list without merging it into the 44-row reconstruction.
4. Review PR #824 exact-head CI and mobile rendering; do not merge or deploy without owner approval.
