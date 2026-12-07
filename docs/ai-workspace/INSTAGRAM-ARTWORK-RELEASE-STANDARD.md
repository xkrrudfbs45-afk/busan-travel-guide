# Instagram artwork release standard — Go2Busan

**Effective in production from PR #857 (merged and deployed 2026-12-07).** AI-generated artwork is a draft asset, never a publish-ready asset.

## Non-negotiable release gates

An Instagram carousel may publish only when all of these are true:

1. The schedule entry is approved and its fact-check status is `verified`.
2. Every AI background has an explicit human review record in `instagram-state/art-review.json`.
3. The review record matches the exact SHA-256 of the image file **and** the SHA-256 of the exact prompt used for that card.
4. Every card was rendered from the current schedule specification and passes automated layout QA (`qa.json`, `spec_hash`, `card_count`, `.hash`, complete numbered JPEG set).
5. The account token matches the intended market account and all other publisher checks pass.

A missing manifest, missing record, missing image, changed image bytes, changed prompt, missing reviewer identity or missing review timestamp blocks the post before any Instagram API lookup, network call or publish attempt. The gate is fail-closed.

## Human visual checklist — every image, every carousel

Review the source background and the final 1080×1350 card together. Reject the card set if any item fails:

- **Topic match:** the depicted subject must directly represent that card's message. No generic sea/bridge skyline for a market, food, transport, museum or event-specific card.
- **Place accuracy:** never imply an illustration is a documentary photo of a real venue. Do not depict a different Busan district or landmark as the named event location. If an exact landmark/venue cannot be depicted accurately, use a clearly generic but context-appropriate illustration.
- **Season and time:** winter must not contain cherry blossoms/spring foliage; a night event must not be illustrated as bright daytime unless the card explicitly discusses daytime preparation.
- **Factual neutrality:** no invented signage, maps, route lines, transit labels, ticket designs, prices, opening hours, logos, recognisable real people or legible AI-generated text.
- **No visual defects:** reject malformed buildings, duplicated/merged objects, broken hands/faces, stray lines, watermarks, artefacts, odd borders, unexpected crops or visual elements crossing text.
- **Text-safe composition:** important subject stays in the upper visual field; lower text-safe area remains uncluttered; no high-contrast edges or objects behind copy.
- **Carousel consistency:** all cards share one coherent illustration style, palette, season, light direction and level of detail; each card still has a distinct composition matching its own message.
- **No duplicate cards:** each card must use a distinct image composition and distinct image file; exact byte-identical background files reused within one carousel are automatically blocked, even if both filenames have approval records.
- **Final-card integrity:** CTA, brand, AI credit and page count are unobstructed. Verify all cards at phone-size preview, not only desktop.
- **Localization:** the same topic background can be shared across EN/JA/zh-TW only if it remains culturally neutral and suitable for all three copy versions.

## Reject and regenerate

Do not “fix” a materially wrong image by cropping around the problem or covering it with text. Reject the affected image, improve the prompt, generate a new file under a **new versioned art-set ID**, then render and inspect the entire carousel again. Never overwrite an approved image in place.

## Review manifest format

The publisher reads `instagram-state/art-review.json`. Each image file needs an entry keyed by its exact filename:

```json
{
  "version": 1,
  "approvals": {
    "topic-v2-01.jpg": {
      "status": "approved",
      "sha256": "<SHA-256 of exact JPEG bytes>",
      "prompt_sha256": "<SHA-256 of exact prompt text>",
      "reviewer": "<reviewer identity>",
      "reviewed_at": "2026-12-07T12:00:00Z"
    }
  }
}
```

Only an explicit `status: "approved"` entry with matching hashes and complete reviewer metadata passes. Rejected or pending images must not receive an approval entry. Any edit or prompt change invalidates the approval automatically. The `instagram-state/art-review.json` file has been initialized with an empty `approvals` object, so every existing and newly generated AI image is blocked until individually reviewed.

## Batch review order

1. Generate assets only for the scheduled art sets.
2. Build a review sheet showing the prompt, original background and final card at full 4:5 size.
3. Review every card, not one sample per set.
4. Add approval records only for individually accepted images.
5. Render from the accepted assets and require the exact-spec layout QA.
6. Run publisher in dry-run mode and confirm zero `blocked_art` and zero `blocked_qa` for the intended batch.
7. Only then can normal live scheduling proceed. The live flag alone never overrides any review gate.

## Operational rule

If image quality cannot be established, leave the post blocked. A missed posting slot is preferable to publishing a misleading, visibly defective or off-topic image.
