# Go2Busan Food + Culture Wave 17 — 2026-11-29

Checked: 2026-11-29 KST. Research and existing-page update in a draft PR. No merge, production deployment, SNS publishing/scheduling, booking, payment or analytics changes.

## Ten work packages
1. **Archive boundary:** Exact original ~43-item list remains unrecovered. Keep it distinct from the 44-row reconstruction, 37-card zh-TW page, 12 incorporated additions and research candidate batches.
2. **Food source audit:** The official MICHELIN Guide Busan 2026 Bib Gourmand listing has 20 entries. Seven remaining leads are provisionally numbered 95–101 after excluding prior candidates 85–94 and known overlaps in the prior archive (Moemiljip, Hapcheon Gukbapjip, Buda Myeonok). Deduplication against the 44-row reconstruction is still pending.
3. **Food candidates 95–101 — listing snapshots (all HOLD):**
   - **Jeongjitgan:** Michelin lists 6 Bibong-ro, Saha-gu and phone 051-293-2900. It describes a 24-hour operation, but its weekly listing shows inconsistent times; price not verified. Confirm current hours.
   - **Anmok:** conflicting address snapshots: official brand page lists Namcheon main at 33 Namcheonbada-ro; a secondary listing shows 3 Gwangnam-ro 22beon-gil. Menu snapshots include soup 10,500–11,000 KRW and small suyuk 16,000; hours 11:00–21:00. Resolve branch/address.
   - **100.1 Pyeongnaeng:** address snapshot 29 Namcheonbada-ro 10beon-gil; menu snapshots 13,000 naengmyeon, 10,000 mandu and 25,000 pork; 11:30–21:00, break 15:30–17:30; phone 051-625-5515.
   - **Pyeongyangjip:** 21 Geumgok-daero 20beon-gil; snapshots 5,000 mandu-baekban and 8,000 mung-bean pancake; weekday 10:30–15:00, Saturday 10:30–14:30, Sunday closed; 051-331-5455.
   - **Haemok:** Michelin listing 8 Gunam-ro 24beon-gil; 051-746-3730; Mon–Thu 11:00–14:50 / 17:00–22:00, Fri–Sun 11:00–22:00. Secondary price snapshots 39,000–58,000 hitsumabushi, 37,000–51,000 kaisendon, 9,000 mochi tofu.
   - **Nagahama Mangetsu:** Michelin listing 57 Udong 1-ro; 051-731-0886; Mon–Fri 11:00–15:30 / 16:30–20:30, weekends 11:00–20:30; prices not verified.
   - **Shunsai Kubo:** official branch page lists 17 Yangdal-ro 4beon-gil, Geumsaem Building 1F; Tue–Sun 11:30–15:00 / 17:30–21:00, Mon closed. Secondary prices 39,000 hitsumabushi / 27,500 half; 051-365-2959.
   - All values are public-listing snapshots, not direct venue confirmation; photo licensing remains uncleared. The exact original list and 44-row deduplication remain unresolved.
4. **Publication gate:** No restaurant image used. Verify exact branch and current operation, menu/price/hour and commercial photo license/attribution before publication.
5. **Editorial wording:** No journalist byline, newspaper endorsement, ranking, “locals-only” claim or firsthand-visit assertion. Use “Go2Busan independent research shortlist” after checks.
6. **Culture primary source — K-Pet Fair Busan Season 2:** Organizer K-PET schedule confirms Dec 11–13, BEXCO Exhibition Center 2. The registration partner reports free advance registration through Dec 10 23:59, all 3 days for one person/registration, no cancellation/refund for free tickets, on-site KRW 10,000/day, pets allowed with leash and ID tag, and eligibility-based free entry. Foreign registration/card/ID support is not confirmed.
7. **Culture secondary/official-portal source — Busan Art Exhibition (Invited Artists):** Busan Dabom search result and Busan.net listing corroborate Dec 6–13, City Hall Exhibition Room 2F, free, 09:00–18:00 (Saturday 10:00–18:00), phone 051-888-5663. Direct Busan Dabom page could not be read and City Hall exhibition site timed out; keep HOLD and do not publish yet.
8. **Existing page update:** Added K-Pet Fair entry to the EN/JA/zh-TW weekly pages, placed before the area-planning section, with registration conditions, caveats, official/registration links and internal links. No new URL and no new image.
9. **SEO/content:** Existing weekly page canonical/hreflang unchanged. The K-Pet entry is contextualized as an event listing, not a travel endorsement. Images remain the previously registered BEXCO venue image only.
10. **QA/release:** Source changes are in this Draft PR. No browser QA or live-site response/deploy SHA verification performed; CI status pending.

## Candidate CSV
See `food-verify-wave17-95-101-2026-11-29.csv`. These are discovery leads, not cleared recommendations.

## Culture CSV
See `culture-window-wave17-2026-12-06-13-2026-11-29.csv`.

## Localized draft snippets (conditional)
- **zh-TW:** 釜山美食研究候選｜以2026年 MICHELIN Guide Bib Gourmand 名單為研究起點。分店、營業、價格、照片權利仍在核查；不是排名、親訪推薦或新聞社背書。
- **EN:** Busan Food Research Leads: Seven remaining Bib Gourmand names from the 2026 guide. Branch, operation, prices and photo rights are still being checked—not a ranking or firsthand review.
- **JA:** 釜山グルメ調査候補7店：2026年Bib Gourmandリストを調査起点に整理。店舗、営業、価格、写真利用権は確認中。ランキングや訪問記ではありません。

## Event page copy and sources
- K-PET official schedule: https://k-pet.co.kr/information/exhibition-scheduled-registration/
- Registration partner entry terms: https://kcoupet.com/ticket/ticket_detail/638
- Busan Art Exhibition Invited Artists (secondary/official-portal attribution, HOLD): https://busan.net/exhibit/2026080040/; https://www.busandabom.net
- Official city exhibition page (unavailable during check): https://www.busan.go.kr/bhexhibition01

## Source/QA caveats
- Candidate 95–101: Michelin selection is discovery provenance only; no venue-specific verification, photos or public food copy.
- Busan Art Exhibition: direct primary source could not be retrieved; HOLD.
- K-Pet: organizer schedule verified; detailed ticket terms are from the registration partner. Overseas/foreign-language support unconfirmed.
- The three weekly pages updated in this branch; visual QA at 360/390/1280 and live deploy check not done.
- No merge, deployment or external posting.


## Image brief and SNS summary

### K-Pet Fair image brief
- Preferred: event-organizer poster only after checking its permitted use; no poster or event photo is included in this PR.
- Fallback: commissioned/cleared editorial illustration of pet accessories and a dog/cat in a carrier near an abstract exhibition hall; avoid claiming it depicts the actual 2026 show, exhibitor lineup or products.
- Keep the existing BEXCO Commons venue photo captioned as a venue image, not a photo of any event.

### Conditional food-image brief
- No restaurant photos until branch/identity checks and commercial photo-license/attribution are cleared.
- Use neutral dish-category illustration (soup bowl, cold noodles, dumplings, eel bowl, ramen) without restaurant logos or misleading location imagery.

### SNS snippets (not posted)
- **zh-TW:** 「12/11–13 釜山BEXCO有手作博覽會與K-Pet Fair。K-Pet可在12/10前免費預登記，現場票10,000韓元/日；海外登記與付款條件仍待確認，先看官方規則。」
- **EN:** “BEXCO’s Dec 11–13 weekend includes the Handmade Fair and K-Pet Fair Busan Season 2. K-Pet offers free advance registration through Dec 10; on-site entry is ₩10,000/day. Overseas registration/payment support is unconfirmed—check the entry rules.”
- **JA:** 「12/11〜13のBEXCOではハンドメイドフェアとK-Pet Fair Busan Season 2。K-Petは12/10まで無料事前登録、当日券は1日10,000ウォン。海外登録・決済対応は未確認のため、規則を確認してください。」

### SEO metadata update
The existing weekly-page title, description, OG/Twitter description and Article JSON-LD description now mention K-Pet Fair in EN/JA/zh-TW. Canonical and hreflang remain unchanged.


## Conditional food article copy (HOLD until venue and photo checks)

### zh-TW
**SEO title:** 釜山Bib Gourmand美食研究清單｜7家候選店  
**Meta:** 以2026 MICHELIN Guide Busan Bib Gourmand名單為研究起點，整理7家候選。分店、營業、菜單價格與照片權利仍在核查；不是排名或親訪推薦。

**Draft:**  
這份釜山美食研究清單以2026 MICHELIN Guide Busan Bib Gourmand名單為起點，整理七家候選店：Jeongjitgan、Anmok、100.1 Pyeongnaeng、Pyeongyangjip、Haemok、Nagahama Mangetsu與Shunsai Kubo。名單只作為後續查核的研究線索；各店分店、當日營業、菜單與價格仍需確認，照片使用權也尚未取得。本頁不是排名、親訪推薦或新聞社背書。

### EN
**SEO title:** Busan Bib Gourmand Research List: 7 Restaurant Leads (2026)  
**Meta:** Seven research leads from the 2026 Michelin Busan Bib Gourmand list. Branch details, current operation, menu prices and photo rights remain under checking—not a ranking or firsthand review.

**Draft:**  
This Busan food research shortlist starts with the 2026 MICHELIN Guide Bib Gourmand selection and identifies seven leads: Jeongjitgan, Anmok, 100.1 Pyeongnaeng, Pyeongyangjip, Haemok, Nagahama Mangetsu and Shunsai Kubo. These names are research leads, not confirmed recommendations. Check the exact branch, current operation, menu and prices before visiting; photo-use rights are still unresolved. This is independent Go2Busan research, not a ranking, firsthand review or newspaper endorsement.

### JA
**SEO title:** 釜山Bib Gourmand調査候補7店｜2026年版  
**Meta:** 2026年MICHELIN Guide Busan Bib Gourmandを調査起点に7店を整理。店舗、営業、価格、写真利用権は確認中。ランキングや訪問記ではありません。

**Draft:**  
2026年のMICHELIN Guide Busan Bib Gourmandを調査の出発点に、Jeongjitgan、Anmok、100.1 Pyeongnaeng、Pyeongyangjip、Haemok、Nagahama Mangetsu、Shunsai Kuboの7店を候補として整理しました。現時点では研究候補であり、推薦ではありません。店舗、営業、メニュー価格を確認し、写真利用権も取得する必要があります。Go2Busan独自の調査で、ランキング、訪問記、新聞社の推薦ではありません。

**Internal links (after branch/name verification):** reuse existing localized /guides/busan-local-food-picks/, /guides/local-food-by-neighborhood/, /guides/busan-map/, and neighborhood pages for verified areas only. No new URL.
