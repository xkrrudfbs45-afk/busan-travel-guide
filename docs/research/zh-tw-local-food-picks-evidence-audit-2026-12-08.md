# Taiwan Traditional Chinese local-food picks — evidence and publication audit

Checked: 2026-12-08
Scope: `zh-tw/guides/busan-local-food-picks/index.html` on main at `c62ffac619b38576869ade5ceaf3b00e34c4a424`.

## Executive decision

Keep this page as an editorial discovery/route-planning shortlist, not a verified restaurant directory or first-hand review. Do not add new restaurant cards, prices, opening hours, rankings, or stronger recommendation language until each named venue passes the evidence gates below. No public-page edits are included in this audit PR.

## Concrete findings in the current Taiwan page

1. **Recommendation and popularity wording exceeds the visible evidence.**
   - The page uses `在地編輯推薦`, `在地人聊到`, and says Lee Jae Mo Pizza is often mentioned / popular.
   - The page does not show a dated source for those claims beside the relevant venue.
   - Replace popularity claims with attributed, dated evidence or neutral descriptions. Do not imply local consensus from isolated mentions.

2. **Venue identity is incomplete for several named businesses.**
   - Hoho Chicken House and Huimang Tongdak have street addresses in the page.
   - Lee Jae Mo Pizza, Geumsubokguk, Gaemi-jip, 60년전통할매국밥 and the three milmyeon businesses are linked to broad Google/Naver search URLs rather than a confirmed branch/place record.
   - Gijang Kkeutjip is linked to a separate branch-specific guide, but the local-food page itself should clearly distinguish the Jukseong main branch.
   - Do not treat a brand-level map search as branch verification.

3. **Current operating details are mostly absent.**
   - The page has no per-venue verified-on date, current phone, opening hours, break time, weekly closing day, current menu/price or order minimum.
   - Its general “check before departure” notice is useful but does not substitute for venue-level status.
   - Until verified, show a clear “details not independently confirmed” state or keep the venue out of a transactional/visit-ready shortlist.

4. **Food descriptions need evidence labels.**
   - Curry aroma, crisp skin, moist meat, cheese pull, broth character, nakgopsae sauce reduction and milmyeon texture are presented as generalized dish descriptions.
   - These can remain as dish-style explanations only when backed by a culinary/official source; do not imply Go2Busan tasted the current restaurant's serving.
   - Distinguish general dish characteristics from venue-specific recipe or serving claims.

5. **Photo semantics are partly clear and should be preserved.**
   - The two Wikimedia Commons photos are generic milmyeon and dwaeji-gukbap examples, not photos of the listed restaurants; the captions already say this.
   - Retain photographer, source and CC BY-SA 4.0 attribution. Do not crop, alter or reuse outside the licence conditions without checking the applicable terms.
   - Any future venue photo requires venue-specific identity plus commercial-use permission/licence and attribution. An image appearing on a tourism page is not itself a reuse licence.

6. **Localization and metadata need another pass after venue evidence is repaired.**
   - Korean shop names are retained, which is good for map search.
   - The current title/meta description and OG copy imply a curated set of recommendations but do not communicate that current venue details are unverified.
   - After venue verification, make the Taiwan search intent explicit: dish, neighbourhood, branch, solo/group ordering, spice level, minimum order, payment and transit access.
   - Keep canonical/hreflang routes unchanged. Do not create a new URL; owner issue #613 pauses new guide URLs.

## Venue-level verification ledger

All venues below remain **HOLD for current operation/menu/price/hours** as of this audit. This is not a claim that they are closed.

| Korean name | Page role | Current evidence gap |
|---|---|---|
| 호호닭집 | PNU curry chicken | Current operator, branch, phone, menu/price, hours, dish-specific source |
| 희망통닭 | Dongnae fried chicken | Current operation, branch, phone, menu/price, hours, cooking-method source |
| 동래시장 | Market area, not one restaurant | Market opening pattern and specific stall identity must not be conflated |
| 이재모피자 | Pizza brand | Exact branch, current menu/price, queue method, hours |
| 금수복국 | Fugu soup brand | Exact Haeundae branch, menu by fish species, price, hours |
| 기장끝집 죽성본점 | Abalone porridge | Main-branch identity, current minimum order, price, hours, wait policy |
| 개미집 범일동 | Nakgopsae | Exact Beomil branch, current operator, menu/price, hours, spice/serving details |
| 60년전통할매국밥 | Pork soup | Exact branch/address, current operation, phone, menu/price, hours |
| 개금밀면 | Milmyeon | Exact branch/address, current menu/price, hours |
| 가야밀면 | Milmyeon | Exact branch/address, current menu/price, hours |
| 국제밀면 | Milmyeon | Exact branch/address, current menu/price, hours |

## Required evidence schema before promotion

For each named venue, record separately:
- Korean legal/display name and branch identity
- current operation status, evidence and checked date
- road address, parcel address, phone
- official menu source, menu item, portion/unit, price and checked date
- opening hours, break time, weekly closing day, holiday caveat and checked date
- venue-specific dish method/ingredient claims vs general dish explanation
- order minimum, solo/group suitability, spice/allergen notes only when sourced
- neighbourhood context with dated historical evidence
- photo source, photographer/owner, licence, commercial permission, attribution and permitted edits
- Taiwan Traditional Chinese name/description, search intent and internal links
- explicit status fields: `operation_verified`, `branch_verified`, `menu_verified`, `price_verified`, `hours_verified`, `photo_rights_verified`

## Source and editorial boundaries

- The official Visit Busan catalogue lists the separate `2026 부산의 맛` guidebook. The catalogue confirms the item and a download control, but the download endpoint did not return the PDF in this check. The 146-name roster is therefore **not extracted** and must not be described as reconciled.
- Busan City's 2026-04-07 release confirms 146 restaurants and Korean/English/Chinese/Japanese editions. Its notice is KOGL Type 4 (attribution, non-commercial, no-derivatives); it does not grant commercial reuse of its photos, layout or the separately hosted guidebook.
- The existing research notes distinguish the 44-row reconstruction, 37-card Taiwan page, 12 incorporated additions, 95–101 Michelin leads and unresolved archive IDs 85–94. Keep these datasets separate.
- Busan Ilbo / BusanONNA reporting may be used as a dated discovery lead, not as Go2Busan first-hand experience, official endorsement, ranking or permission to reproduce wording.
- No restaurant is promoted by this PR. No public page, URL, image, sitemap, canonical, hreflang, affiliate CTA or analytics change is made.

## Next work package

1. Verify the 10 named venues against official business/brand sources and current map/place records, one branch at a time.
2. Reconcile the official 146-name guide only after the actual PDF is retrieved and parsed.
3. Update the Taiwan page in a separate content PR only for fields that pass the evidence gates.
4. Re-run EN/JA/zh-TW parity, link, structured-data, image-attribution and 360/390px mobile checks.


## Dated follow-up — 2026-12-14

### Separate candidate 78: 부산약콩밀면 이기대본점

This is a separate research candidate and is **not one of the 37 venue cards** in the Taiwan local-food-picks page. Keep its candidate ID 78; do not merge it into a similarly named milmyeon row or create a duplicate.

The official Visit Busan listing was reachable on 2026-12-14 and currently displays:

- Korean name: 부산약콩밀면 이기대본점
- Address: 부산광역시 남구 동명로145번길 80, 1층
- Phone shown by Visit Busan: 051-611-1231
- Listed hours: 11:00–15:30 and 17:00–19:30
- Listed weekly closure: Monday
- Listed menu prices: 물밀면 ₩8,000; 물비빔밀면 ₩9,000
- Published ingredient/process description: the listing says the shop uses 약콩·함초·톳 to make natural brine and makes vinegar with Gijang kelp.

Official listing: https://www.visitbusan.net/index.do?lang_cd=ko&menuCd=DOM_000000201002004001&uc_seq=1508

**Status remains HOLD for public promotion.** This dated official listing is strong evidence for what Visit Busan currently publishes, but it does not by itself prove same-day operation, current menu availability, or that the phone conflict recorded in PR #896 is resolved. Keep the Visit Busan phone as the official listing value and preserve the separately recorded Busan Ilbo/older-snapshot discrepancy until direct confirmation. Do not overwrite the conflict silently.

The dish description may be used as an attributed description of the official listing, not as a Go2Busan tasting note. The listed prices and hours must be labelled “Visit Busan listing checked 2026-12-14” rather than guaranteed current terms.

Photo status: not cleared for reuse. The existence of an image on the Visit Busan listing is not a licence grant. Obtain a separate commercial-use permission/licence and attribution record before copying it.

### Editorial handling

- Candidate 78 remains outside the 37-card Taiwan page audit.
- No public page, restaurant card, map pin, price claim, phone number or photo was changed by this research update.
- Do not call the official 146-entry 「2026 부산의 맛」 roster reconciled: the full guide PDF has still not been extracted and matched.
