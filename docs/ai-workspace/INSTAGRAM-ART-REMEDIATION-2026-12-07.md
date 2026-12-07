# Instagram Art Remediation — 2026-12-07

## Scope
Replace the image-set identifiers and enforce the visual constraints below for the Dec 8, 9, 10, 17 and 19 Instagram carousels. Each set contains exactly five distinct 4:5 background illustrations. The same topic set is shared by EN / JA / zh-TW variants. Images are AI illustrations, not documentary photographs.

## Global generation and QA rules
- Generate one image per card; do not create a five-panel collage, contact sheet, montage, text overlay, watermark, logo, border, or decorative frame.
- Keep the actual subject unmistakable and specific to the card prompt. Do not substitute generic Busan skyline, Gwangan Bridge, apartment towers, or unrelated coast scenes.
- Flat editorial illustration style consistent with the existing Go2Busan Instagram art: clean shapes, restrained palette, clear silhouettes and believable settings; consistent color treatment across all five images in a set, but vary angle and composition.
- Compose for a 4:5 Instagram card. Leave calm negative space for overlaid copy; never place a strong line, railing, branch, horizon, or high-contrast object through the lower text-safe area.
- No readable lettering, signage, UI, labels, prices, or typography inside generated backgrounds.
- Reject any image with seasonal mismatch, wrong venue, wrong transport mode, invented attraction, malformed architecture, or a subject inconsistent with the card.
- Review all five outputs individually at full size and at mobile crop before approving. A set is not approved merely because generation or layout QA succeeded.

## Set specifications

### ig-dec20-1209-milmyeon-v2 — Dec 9 (five images)
All five images must unmistakably depict Busan-style milmyeon served in a stainless or ceramic bowl with clear, icy-cold broth. Show chilled broth, subtle condensation, thin wheat noodles, cucumber, half-boiled egg, sliced beef and/or a small mound of red seasoning only where composition calls for it. Vary overhead, three-quarter and close-up food photography angles while retaining the same cold-broth identity.
**Hard exclusions:** seafood of every kind, shellfish, mussels, shrimp, fish, octopus, crab, seaweed garnish, hot soup, red spicy broth, bibim-milmyeon without broth, generic noodle soup, unrelated dishes. No seafood ingredients or seafood props anywhere.

### ig-dec20-1219-night-views-v2 — Dec 19 (five images)
Every image must be a clearly nighttime scene: dark navy/black sky, visible artificial lights, illuminated coastline or city viewpoint, realistic night exposure. Use distinct Busan night-view settings and compositions suitable to the copy; include no daytime, golden-hour, dawn, sunset, blue-hour daylight, or bright overcast scenes. Keep the scene readable and avoid overexposed light blobs.

### ig-dec20-1217-airport-seomyeon-v2 — Dec 17, all five cards
All five images must show a winter airport-to-Seomyeon travel sequence in Busan: cold-season clothing, bare winter trees or evergreen planting, muted winter sky and airport/transport context appropriate to each card. Every frame must look like winter, not spring.
**Hard exclusions:** cherry blossoms, pink blossoms, flowering trees, spring foliage, summer greenery, autumn leaves, snowstorm fantasy, unrelated airport terminals or fabricated signage. No blossom-like pink canopy.

### ig-dec20-1208-xmas-village-v2 — Dec 8 (five images)
A genuine winter Christmas-village event atmosphere: evergreen trees, restrained Christmas lights, seasonal installations and winter visitors/clothing where people appear. Use winter foliage and seasonal decor, not generic cityscapes. Keep ticket/price card backgrounds clean and uncluttered with generous lower text-safe space.
**Hard exclusions:** cherry blossoms, pink blossoms, spring foliage, flower canopies, summer greenery, generic skyline, bridge-dominant scenes, horizontal lines crossing the lower text-safe area, pseudo-text or price lettering.

### ig-dec20-1210-taejongdae-v2 — Dec 10 (five images)
Depict Taejongdae's natural coastal park: dramatic sea cliffs, pine-covered headlands, walking paths, ocean viewpoints and an empty Danubi shuttle stop or parked/non-operating shuttle context only where relevant. The carousel concerns the Danubi service being suspended; the visual must communicate non-operation without implying service is running.
**Hard exclusions:** a moving or operating Danubi train/shuttle, passengers boarding, illuminated active vehicle, railway train, rail tracks, generic city skyline, apartment towers, Gwangan Bridge, cherry blossoms, pink blossoms, spring foliage. If a vehicle is present, it must be visibly parked and inactive; prefer an empty stop with no vehicle.

## Approval checklist
- Exactly five images per set and correct set ID in the generation manifest.
- Dec 9: all five cold-broth milmyeon; zero seafood.
- Dec 17: all five frames winter-themed; no cherry blossoms or spring foliage.
- Dec 19: all five unmistakably night scenes.
- Dec 17: all five cards winter, no blossoms.
- Dec 8: Christmas village in winter, no blossoms, clean price-card safe area.
- Dec 10: Taejongdae natural park; Danubi clearly not operating; no moving/active shuttle.
- 4:5 crop, no embedded text, no artifacts in copy-safe area, visual identity consistent across each set.
- Keep all affected posts draft-only until regenerated JPEGs and per-image human review are complete.
