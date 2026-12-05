# Busan food-history source audit — 2026-12-04

## Purpose

Research note for improving Go2Busan's local-food guides. This is an editorial/source register, not a restaurant recommendation list and not a claim that any venue is currently operating.

## Newly verified source paths

### 1) Visit Busan: 2026 부산의 맛

- Official catalogue: https://www.visitbusan.net/board/list.do?boardId=BBS_0000007&contentsSid=61&menuCd=DOM_000000203001000000
- Catalogue entry: **2026 부산의 맛**
- Download action observed on the catalogue: https://www.visitbusan.net/board/download.do?boardId=BBS_0000007&dataSid=5445&fileSid=10322
- The catalogue separately lists **부산의 노포, 부산의 식문화** and **B-FOOD 레시피 시즌3**.
- The actual 2026 guidebook is therefore discoverable in the official catalogue. Its download endpoint was inaccessible during this audit; the PDF contents and all 146 restaurant names have NOT been extracted.
- The catalogue has language filters for Korean, English, Japanese, Simplified Chinese and Traditional Chinese. Availability of a specific file in every language must be checked individually.

### 2) 부산의 노포, 부산의 식문화

- Visit Busan catalogue: same catalogue URL above; separate entry titled **부산의 노포, 부산의 식문화**.
- Independent reporting describes this guide as a Blue Ribbon Survey collaboration covering 71 older restaurants and street-food history, including 돼지국밥, 밀면, 복국, 대구탕, 차이나타운 food, 곰장어, 멸치, 생선회, 해물탕, 돼지갈비, 구포국수, 어묵, 물떡, 씨앗호떡 and 비빔당면.
- Reporting reference: https://v.daum.net/v/20250725104048825
- Do not reproduce the guide's text, layout, photos, or ratings. Use it as a lead index; verify each restaurant independently and write original descriptions.

### 3) 박종호, 부산일보 — historical evidence discipline

Article: **부산의 쟁쟁한 노포들, 역사 자료 부족해 아쉬워**, 2026-01-16.
https://v.daum.net/v/20260116070008945

Useful editorial lesson:
- A restaurant's claimed founding year, the date its current business began, and the date a particular dish became associated with it may be different.
- The article notes discrepancies around claims such as 평산옥's age and the origin/history attributed to 대한명인기장곰장어 and 동래할매파전.
- Do not convert promotional lore, later recollection, or a dish's market history into a verified shop opening date.
- Record separate fields: `claimed_founding_year`, `documented_first_operation`, `current_operator_since`, `family_or_business_succession`, `dish_history_period`, and `evidence_note`.
- Prefer dated business records, contemporaneous newspaper archives, official historical records, and corroborated interviews. If evidence is thin, write “업소 측 설명” or “지역에서 전해지는 이야기” rather than stating the date as fact.

### 4) Seasonal food and neighbourhood context lead

박종호's 부산온나 feature on 수정동 해풍횟집 describes winter mulhoe as a seasonal counterpoint to the assumption that mulhoe is only a summer dish, with 우럭 지리탕 as a pairing. The article also identifies the 수정시장 cluster of six seafood restaurants.
https://onna.busan.com/html/board/?board_idx=67&idx=11120&mode=read

Use this as a research lead only. Before publishing:
- Verify the venue still operates at the stated location.
- Confirm whether winter mulhoe and 우럭 지리탕 are currently served, and on which days/seasons.
- Confirm current prices and whether the pairing is a fixed set or separate order.
- Do not write as if Go2Busan staff personally visited or tasted the food.

### 5) Beyond B-Star: 노포와 힙포

Busan's 2026 collaboration programme pairs five older businesses (내호냉면, 신발원, 덕화명란, 옥숙팔복통닭, 아미산) with ten contemporary food brands. The programme includes joint menu development, content, pop-ups and possible ongoing operations.
Source: https://www.yna.co.kr/view/AKR20260408021900051

Editorial opportunity: explain how a traditional technique or ingredient is being adapted, but label a dish as a project collaboration or pop-up unless its regular menu availability is verified. Do not imply that all collaboration dishes are permanently available.

## Reusable verification schema

For every candidate, keep these fields separate:

- Korean business name and any alternate spellings
- Branch identity; distinguish branch from similarly named business
- Current operation status and date checked
- Road address, parcel address, phone
- Official menu source and menu-check date
- Price, currency, portion/unit, source date
- Opening hours, break time, weekly closing day, holiday caveat
- Dish method and ingredient claims, each with source
- Taste/texture/aroma language only when supported by reliable reporting, menu description, or attributed interview
- Order tips and seasonal availability
- Neighbourhood/market context with historical source
- Photo source, photographer/owner, licence or written permission, permitted commercial use, attribution
- Korean name retention and localized EN / JA / zh-TW names
- Search intent, SEO title/description, internal-link targets
- Verification status: `officially_designated`, `current_operation_verified`, `menu_verified`, `price_verified`, `hours_verified`, `photo_rights_verified`

Never let an official “artisan/old shop” designation imply current operation. Never let a photo appearing on an official tourism page imply a reusable commercial licence.

## Localization guidance

- **Traditional Chinese (Taiwan) first:** preserve Korean shop name, then add a natural zh-TW food-type explanation; surface hours, ordering, payment and location access before promotional copy.
- **English:** explain unfamiliar dishes through ingredients and cooking method, not literal transliteration alone.
- **Japanese:** use familiar food-category terms while preserving the Korean original name and distinguishing 부산-specific variants.

## Status on 2026-12-04

- Official catalogue entry for the 2026 guidebook: verified.
- Download URL: identified, but inaccessible in this audit.
- 146-name roster: not extracted.
- 71-shop old-food-culture guide: independently described by reporting; full file not extracted.
- No new restaurant candidate IDs assigned.
- No restaurant promoted to a current-open/recommended state.
- No third-party photographs copied.
- No public page or production change made by this research note.


## 6) Correction and detail expansion — 해풍횟집 winter mulhoe source (checked 2026-12-05)

The 부산온나 / 부산일보 feature URL recorded above resolves to the article titled **동구 해풍횟집…여름 음식 편견 깬 ‘겨울 물회’**, published **2026-02-13** (not 2026-01-16).

Source: https://onna.busan.com/html/board/?board_idx=67&idx=11120&mode=read

Details stated in the article:
- The venue is 해풍횟집 in 수정동, in the 수정시장 seafood-restaurant cluster in **Dong-gu**. Do not classify it as a Seo-gu artisan venue.
- The article names six nearby seafood restaurants: 천일횟집, 틈새횟집, 동해횟집, 해풍횟집, 물금횟집 and 큰바다횟집.
- It describes the business as having been in 수정동 for 25 years at the time of publication.
- The proprietor, 박성태, is described as having 45 years of cooking experience.
- The article says the shop serves mulhoe in summer and rockfish soup (우럭탕) in winter; it describes winter mulhoe as a distinctive item and pairs it editorially with 우럭 지리탕.

Publication safeguards:
- These are facts attributed to the dated article, not a current 2026-12 menu or operation check.
- Before creating a venue card, independently confirm the current address, business status, winter mulhoe availability, whether 우럭 지리탕 is a regular item or an editorial pairing, current prices, hours and ordering conditions.
- Do not transfer the article's first-person tasting language into Go2Busan as if staff visited. Use attributed reporting or neutral factual description.
- Treat the six-restaurant cluster as a neighbourhood research lead, not as six verified current recommendations.
