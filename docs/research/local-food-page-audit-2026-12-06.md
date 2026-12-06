# Go2Busan local-food page audit — 2026-12-06

## Scope

A focused editorial and metadata review of ten existing food-guide pages across English, Japanese and Taiwan Traditional Chinese. This is a page-quality audit, not a claim that every restaurant listed is currently operating or that every menu, price and opening hour has been reverified.

Reviewed page set:
1. `guides/busan-dwaeji-gukbap-history/`
2. `ja/guides/busan-dwaeji-gukbap-history/`
3. `zh-tw/guides/busan-dwaeji-gukbap-history/`
4. `guides/pork-soup-awards/`
5. `ja/guides/pork-soup-awards/`
6. `zh-tw/guides/pork-soup-awards/`
7. `guides/haeundae-food-guide/`
8. `ja/guides/haeundae-food-guide/`
9. `zh-tw/guides/haeundae-food-guide/`
10. `guides/busan-local-food-picks/`

## Findings and changes in this PR

### 1. Social preview image description did not match the image
The English and Japanese dwaeji-gukbap history pages used the same `Dwaeji_Gukbap_a0.jpg` OG image as the article's pork-soup hero, but the OG image alt described a plate of suyuk (boiled pork slices). This was a mismatch between the selected image and its social-preview description.

- EN OG image alt now describes a bowl of Busan pork soup with rice served separately.
- JA OG image alt now describes Busan teji-gukbap and separately served rice.
- The in-article second image remains correctly identified as suyuk; only the social-preview alt for the first image changed.
- No image asset, image URL, attribution or licence was changed.

### 2. Taiwan Haeundae page had an incomplete language switcher
The Taiwan Traditional Chinese Haeundae food page exposed an English link in its header but omitted the Japanese counterpart, although the Japanese page exists and the reciprocal language routes are already present.

- Added the Japanese language link to the Taiwan page header.
- Existing EN/JA/TW URLs, canonical tags and hreflang declarations remain unchanged.

## Ten-page quality observations

- The pork-soup history pages distinguish broad post-war context from disputed exact-origin stories. Preserve that caution; do not turn a claimed founding year into a verified opening date.
- The three public-vote pork-soup pages identify representative dish photos as examples rather than photos of the voted restaurants. Keep that distinction prominent in captions and social metadata.
- The Haeundae food pages distinguish the market, seaside seafood stalls and Haeridan-gil rather than implying they form one compact dining block.
- The Haeundae pages surface ordering phrases and price-check caveats. Listed tourism-page prices are dated references, not guarantees of today's menu price.
- The broader local-food picks page is a route-oriented shortlist, not a first-hand tasting review. Keep the disclosure that the author has not personally visited every listed business.

## Editorial safeguards carried forward

- Do not claim first-hand visits, tasting notes or staff recommendations without documented reporting.
- Keep Korean shop names visible for Taiwan readers, with natural Traditional Chinese explanations of the dish or venue.
- Verify branch identity, current operation, menu, price, hours and seasonal availability separately before promoting a named restaurant.
- Do not infer current operation from an official old-shop designation or a historical article.
- Use photos of the actual dish or place discussed; retain photographer, source, licence and attribution.
- Do not add unsupported restaurant prices, hours, reservation availability or claims of local popularity.

## Verification status

- Ten existing page files reviewed for editorial structure, locale parity, image relevance and practical visitor information.
- Three targeted corrections made in this PR (two social image alt corrections and one language-switcher correction).
- No restaurant operation, current menu, price or opening-hour status was newly certified by this page audit.
- No new restaurant page, URL, image asset or third-party photo was added.
- Changes are proposed only; they are not live unless this PR is merged and deployed.
