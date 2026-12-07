# Food candidate archive reconciliation: IDs 85–94 — 2026-12-07

Review date: 2026-12-07 KST. This is a repository/archive reconciliation, not a venue verification pass.

## Why this audit exists

The current candidate sequence has a documented gap between the existing 75–84 CSV and the Michelin-derived 95–101 verification CSV. The Wave 17 note says the seven Michelin leads were provisionally numbered 95–101 after excluding prior candidates 85–94 and known overlaps (Moemiljip, Hapcheon Gukbapjip, Buda Myeonok). However, the current main tree does not contain a dedicated `food-candidates-85-94*.csv` file.

Do not treat the absence of a dedicated CSV as proof that ten distinct restaurants were verified. The exact ten names and their original numbering remain unrecovered in this pass.

## Evidence located in main

1. `docs/ai-workspace/FOOD-CULTURE-WAVE17-2026-11-29.md`
   - Explicitly says 95–101 were provisionally numbered after excluding prior candidates 85–94 and the three named overlaps.
   - Says deduplication against the 44-row reconstruction remained pending.
   - Says all seven Michelin leads were discovery leads only, all HOLD, with no venue-specific verification or photo rights cleared.

2. `docs/ai-workspace/food-verify-wave17-95-101-2026-11-29.csv`
   - Contains IDs 95–101: Jeongjitgan, Anmok, 100.1 Pyeongnaeng, Pyeongyangjip, Haemok, Nagahama Mangetsu and Shunsai Kubo.
   - All seven remain HOLD; branch/current operation/menu/price/hours/photo rights require further checking.

3. `docs/ai-workspace/food-archive-reconstructed-41-43slots-2026-11-30.csv`
   - Is explicitly a reconstructed list, not the recovered exact original list.
   - Includes possible overlap names such as 급행장, 합천국밥집, 죽림소반, 동원아구찜 and others, but does not assign them IDs 85–94.
   - Slots 42–43 remain unresolved and must not be filled by guess.

4. `docs/ai-workspace/food-candidate-validation-44-2026-11-27.csv`
   - Contains a separate 44-row validation/research set with historic 2016-book leads and unresolved identity cases.
   - It is not a numbered 85–94 source and must not be silently remapped.

5. `docs/ai-workspace/food-candidates-75-84-2026-11-29.csv`
   - Contains IDs 75–84. IDs 75 (동래할매파전) and 79 (초원복국 대연본점) received a dated official-source snapshot refresh in PR #870, merged as `bb3df550c6ee8ef98c1416285168db52d9c63164`.
   - Both remain HOLD; no live operation, direct menu confirmation or commercial photo rights were established.

## Reconciliation decision

- Mark IDs 85–94 as **UNRESOLVED / ARCHIVE GAP**, not as ten verified restaurants.
- Do not create placeholder restaurant names, infer the missing ten from adjacent candidate sets, or reuse the three overlap names as if their original slot numbers were proven.
- Keep IDs 95–101 as the separate Michelin discovery batch and retain their HOLD status.
- Keep the 44-row reconstruction, 37-card Taiwan page, 2016-book validation leads and numbered candidate sequence as separate datasets until a primary/original source establishes their relationship.
- Do not publish the gap or any candidate as a recommendation. This is internal provenance documentation only.

## Next recovery steps

1. Search the original source/export or earlier repository history for the exact numbered 85–94 list.
2. Compare any recovered names against the 44-row reconstruction, the 2016-book validation set, the 37-card zh-TW page and candidates 65–84 / 95–245.
3. Assign an ID only when the original numbering is evidenced; otherwise create a separate unnumbered lead with explicit provenance.
4. For each recovered venue, verify exact Korean business name, branch, current operation, address, phone, current menu/price/hours, official/trustworthy sources and commercial photo licence independently.
5. Keep all unresolved venues HOLD. No first-hand visit, phone call or operator confirmation is claimed in this audit.

## Release boundary

- Documentation only; no public guide HTML, URL, metadata, sitemap, image asset, affiliate or analytics changes.
- No main merge, production deployment or SNS publication.
- This draft is subject to owner review under the existing no-new-URL / draft-PR guardrail.
