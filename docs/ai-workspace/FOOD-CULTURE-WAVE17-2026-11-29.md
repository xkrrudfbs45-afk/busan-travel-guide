# Go2Busan Food + Culture Wave 17 — 2026-11-29

Checked: 2026-11-29 KST. Research and existing-page update in a draft PR. No merge, production deployment, SNS publishing/scheduling, booking, payment or analytics changes.

## Ten work packages
1. **Archive boundary:** Exact original ~43-item list remains unrecovered. Keep it distinct from the 44-row reconstruction, 37-card zh-TW page, 12 incorporated additions and research candidate batches.
2. **Food source audit:** The official MICHELIN Guide Busan 2026 Bib Gourmand listing has 20 entries. Seven remaining leads are provisionally numbered 95–101 after excluding prior candidates 85–94 and known overlaps in the prior archive (Moemiljip, Hapcheon Gukbapjip, Buda Myeonok). Deduplication against the 44-row reconstruction is still pending.
3. **Food candidates 95–101:** Jeongjitgan, Anmok, 100.1 Pyeongnaeng, Pyeongyangjip, Haemok, Nagahama Mangetsu, Shunsai Kubo. The Michelin listing confirms category/selection only; no current branch, operation, menu, price, hours or image-license claim is cleared. All HOLD.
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
