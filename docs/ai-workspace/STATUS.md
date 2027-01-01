## 2027-01-01 KST — Busan map: Leaflet/OpenStreetMap pins, 58 places, shareable views (Claude, owner-requested, PR only)

- Branch `feat/busan-map-leaflet` from `main` `efe6e25f`. **Not merged or deployed.** Owner feedback (2027-01-01): an intuitive food map would be shared more.
- **Map engine:** `meta[name="g2b-maps-embed-key"]` was empty, so the interactive map never showed. `assets/js/busan-map.js` now draws pins with Leaflet 1.9.4, self-hosted in `assets/vendor/leaflet-1.9.4/` (BSD-2, licence file included), on OpenStreetMap tiles. No API key, no paid service, no new secret. The map note says tiles come from OpenStreetMap and set no cookies; "Open in Google Maps" and "Directions" links are unchanged.
- **Places:** 30 → 58 (EN/JA/zh-TW). New places come only from guides that already print an address or a verified listing: Michelin listings (Moemiljip, Songheonjip, Yangkyungoak, Geodae Dwaeji Gukbap, Jyugajeonghyo, Yujinok, Busan Hyoja Gukbap, Jeongjitgan Sinpyeong), Gwangalli (Yongkangzzie, THE Bangpaje, Millak live-fish market), Yeongdo (Grazie, Ttosia, Huinnyeoul, Taejongdae), Sujeong (88 Suyuk), Gogwan Hambak, Chowon Bokguk, Hapcheon Gukbapjip, Anmok, 18 Beon Wandangjip, Lee Jae Mo Pizza, Yonggwang Hoetjip, Gijang Kkeutjip, Gijang hagfish, Haedong Yonggungsa, Beomeosa. Five new area filters. Existing place IDs `place-1…30` are unchanged, so saved lists survive.
- **Share/UX:** pin popup card (signature dish from the linked guide, one-line note, guide link, Directions, Google Maps); "Copy link to this view" now carries the selected place (`#area=…&cat=…&p=place-N`); map/list toggle on phones; 44px targets for chips, buttons, popup links and zoom controls.
- **Coordinates:** `content/maps/busan-map-coords.json` is written by the new `scripts/geocode-busan-map.py` (OpenStreetMap Nominatim, 1 req/s). A pin is drawn only for `status: verified` (inside Busan and matching the guide's road address, or the Korean name for landmarks). **The file is still empty in this PR**: Nominatim was blocked from the Claude sandbox on 2027-01-01. Until `python3 scripts/geocode-busan-map.py` is run from a network that allows it, the page shows the list with Google Maps links and the map without pins. CI runs `--check` (offline).
- **CI:** the map determinism step now expects the card count from the generator's `P` list instead of a hard-coded 30.
- **Checks (local):** `sh scripts/build-static.sh` plus every `seo-audit.yml` audit on the merged result (fail=0), the map CI Python check, `node --check` on all `assets/js/*.js`, visual-overlap 17×3 (0 problems), 390px screenshots with temporary test coordinates (no horizontal overflow, 58 pins, popup and toggle OK, no JS errors). Tile images could not load in the sandbox.

## 2026-12-14 KST — Winter events: current Gwangbok-ro notice and the January edition (Pickle, background task)

- Branch `content/winter-events-january-20261214` from `main` `c8421e4f` (after #924/#925/#926 were merged and deployed; `version.txt` matches).
- **Why:** the December research pass (morning) still carried Visit Busan's older December notice, which listed the Gwangbok-ro Street Festa on 5 December. That notice (dataSid 6482) now returns 404, the city's December list shows the event period as 2026-12-12–12-19 only, and the current notice (dataSid 6524) dates the Street Festa together with the Balcony Music Show on 12 December 15:00–22:00 and the closing balcony show on 19 December 17:00–20:00. The EN/JA/zh-TW winter-lights guides still said 5 December and linked to the dead notice; the EN page also still showed "UPDATED DECEMBER 2, 2026" while its callout said 12 December.
- **What changed (9 pages, EN/JA/zh-TW):** lights guide callout, Street Festa section, January paragraph and source list now use the current notice; the 19 December balcony finale is flagged as a double-booking night against the 19:00/21:00 Gwangalli show; the EN update badge is now 14 December. JA page also had one leftover `ミッションクリア！` in the drone list, now `ミッション完了！` (#925 covered the other instances; no page still uses `Mission Clear`).
- **New January section** (`#january-events`) in the three winter travel guides: the five light programmes that run into the new year (Gwangbok-ro to 1/31, Oncheoncheon 12/18–2/10 with its 18 December lighting ceremony, Seomyeon to 2/14 with hours still unpublished, Haeundae and Millak to 1/10), plus the 40th Haeundae Polar Bear Festival on 2027-01-16–17 (eve/market 1/16, main event and 1 km group swim 1/17 08:00–10:00, Busan Ilbo as host, registration through Eventus). Participation fee, spectator ticket and the rest of the running order are **not** published, and the pages say so. The three Haeundae neighborhood guides link to the new section.
- **Sources read on 2026-12-14:** Visit Busan event listings 6523 (Oncheoncheon), 6534 (Polar Bear), 6507 (Seomyeon), 6524 and 6516 (December street programme); 6482 and 6483 both 404. `bear.busan.com` failed with an HTTPS error, so the festival's own site was not read.
- **Checks:** `sh scripts/build-static.sh` exit 0, then every command from `seo-audit.yml` on the built copy — public-quality (303 pages, 0 findings), seo-audit, sitemap-hreflang, outbound-link-image, homepage-food-image, image-credit --strict (0 errors), analytics-navigation, build-social-calendar --check, social-content + self-test, language-switch, guide-directory-hreflang, inject-affiliate-cta/transfer-compare/agoda-cta/place-maps --check, enhance-images/enhance-social-meta --check, test-first-trip-checklist, `node --check` on every `assets/js/*.js` — all exit 0. Rendered-layout runs in CI.
- **Not done:** the noindexed month hub `busan-december-winter-events` (EN/JA/zh-TW) still says "5 Dec, 16:00–22:00" and links 6482; it is out of the sitemap and marked as merged into the lights guide, so it was left alone. 12/31 transit extension and the Yongdusan bell programme are still unconfirmed.

## 2026-12-14 KST — One header, language switcher and footer per locale (Pickle, background task)

- Branch `fix/nav-footer-language-consistency`, stacked on `polish/copy-image-details` (audit PR G) so the two do not fight over the same source files; retargets to `main` when G merges.
- Audited scope: the deployed copy had 61 header-navigation patterns, 97 footer patterns, footers without Privacy or Disclosure, pills labelled `English` on 49 pages and `EN` on ~80, `/ja` and `/zh-tw` logo links without the trailing slash (duplicate URLs of the canonical `/ja/`).
- New `scripts/enhance-nav-footer.mjs` (run from `scripts/build-static.sh` after `enhance-public-ux.mjs`): rewrites the header navigation, the language switcher and the footer link row of every built page to one template per locale. Source pages are untouched, so the change is one reviewable file and cannot drift page by page, and the search engine sees the same normalised markup as the reader.
- Result on the built copy: header nav 61 → 4 patterns (EN/JA/zh-TW/zh-CN), footer link rows 97 → 4, every page with a footer now has one `footer-links` row (All guides · About · Disclosure · Privacy, localised), pills labelled `EN` only, and 12 breadcrumb/logo links to `/ja` `/zh-tw` `/zh-cn` now carry the trailing slash. The switcher is built from each page's own hreflang alternates, so 简体中文 appears only where a zh-CN counterpart exists.
- Idempotent (a second run changes nothing) and safe on pages without a header or footer (404, offline, the Google verification file: 3 pages skipped).
- Checks: `sh scripts/build-static.sh` plus every command from `seo-audit.yml` run locally on the built output — public-quality (0 findings), seo-audit, sitemap-hreflang, outbound-link-image, homepage-food-image, image-credit --strict, analytics-navigation, language-switch, guide-directory-hreflang, all five injectors in `--check` mode, enhance-images/enhance-social-meta `--check`, social-content + self-test, build-social-calendar --check, test-first-trip-checklist — all exit 0. Rendered layout at 1280/390/360 runs in CI only (no local browser).
- Open follow-ups: source pages still carry their own 61/97 variants (intentional - new and edited pages should adopt the same template when they are next touched); the footer plan nav (7 links) is a separate component and was not part of this scope.


## 2026-12-14 KST — Copy and image polish (Pickle, background task)

- Branch `polish/copy-image-details` from main `9ce2e43` (after #920/#921 merged and deployed). This is audit PR G; it does not touch headers, footers or the language switcher (that stays with PR D).
- Home: `Explore Busan<br>by neighborhood` and `Fan stops and<br>local routes` now carry the same space after `<br>` as the other four tiles, so the accessible name/copy no longer reads "Busanby"/"andlocal".
- Photo credit: `Photo credits:` was 9px (8px on small screens) and its colour rule assumed a dark background. The base rule is now 12px/11px with `#3f5064` ink and underlined links, and the white version is scoped to `.home-hero`, so the credit under the neighborhood photo grid is readable on the light section while the hero credit stays white.
- Drone show guide (EN/JA/zh-TW): the November programme paragraph and the "until the organizer posts its December programme" sentence are gone; a "remaining December shows" paragraph replaces them, Dec 5/12 are marked `(ended)` in the EN table, and the stale November Busan City link is replaced with the December notice (1766064). Section numbering fixed where it skipped: EN now 1-5 (the 9 p.m. return section is 4), zh-TW is 1-6 (5 was missing). `content/affiliate/agoda-placements.json` anchor updated to the renumbered EN heading.
- JA/zh-TW `catchtable-global-busan-guide` and `busan-suyuk-baekban-guide`: `Quick answer:` and its English body sentence, `In this guide`, the source heading (and its in-page link), `Related guides` plus its English link label, and both `aside-note`/`source-note` sentences are now Japanese/Chinese. Source-list link labels stay in English on purpose: they are the publisher's own page titles and translating them risks naming a source wrongly.
- Titles over the 65-character rule cut to 55-64 with brand: taxi overcharge (75→64), Dongnae pajeon (72→63), rainy day (69→61), Seollal 2027 (67→60). `og:title`, `twitter:title`, JSON-LD `headline` and the search-index titles follow.
- Christmas Village 2026 (3 locales): `og:image`/`twitter:image` no longer point at the unregistered 4.8MB `cdn.imweb.me` poster; they use the article's own licensed cover (`Busan_Cinema_Center.jpg`, registered in `image-credits.json`) with a matching `og:image:alt`.
- `/guides/` hub now links `busan-1001-bus-crowded-alternatives` (the JA/zh-TW hubs already did).
- Not done in this PR: the visitbusan.net archive hotlinks (10 files, 1.5-3MB each, used on 20+ pages) need owned copies plus registry records and captions per IMAGE_STANDARDS.md - a separate change; the 4 untouched `trend-credit` labels (7px) inside photo cards.
- Checks: `sh scripts/build-static.sh`, public-quality (0 findings), seo-audit, sitemap-hreflang, outbound-link-image, homepage-food-image, image-credit --strict (0 errors), analytics-navigation, build-social-calendar --check, social-content + self-test, language-switch, guide-directory-hreflang, inject-affiliate-cta --check (73), inject-transfer-compare --check, inject-agoda-cta --check (57), inject-place-maps --check, enhance-images --check, enhance-social-meta --check, test-first-trip-checklist - all exit 0. Rendered-layout audit runs in CI (no local browser).


## 2026-12-14 KST — Search index, sitemap lastmod and hreflang repair (Pickle, background task)

- Branch `seo/sitemap-hreflang-search-index` from main `48d64be` (after #917/#918/#919 merged and deployed).
- `/guides/busan-transit-navigation/` had no hreflang tags while `/ja/` and `/zh-tw/` counterparts pointed at it: added en/ja/zh-TW/x-default to the English page so the cluster is reciprocal again. `/zh-cn/guides/gimhae-airport-to-city/` and `/partner.html` carry no translated counterparts, so no alternates were invented; the zh-CN gimhae page is a combined page the EN `gimhae-airport-to-haeundae` / `-seomyeon` pages are not translations of.
- `assets/data/search-index.json`: 224 → 283 entries. The 59 missing sitemap guide pages (EN 21, JA 20, zh-TW 22, zh-CN 4 minus overlaps) now have entries built from each page's own title, meta description, breadcrumb section and H1. Existing curated entries are untouched.
- New `scripts/search_index_coverage.py` (check/`--write`) fails the build when a sitemap guide page is not searchable, when an entry points at no page, or when an entry is incomplete. New `scripts/sitemap_lastmod.py` (check/`--write`) fails when a hand-written `<lastmod>` is older than the date its page prints; entries with no `<lastmod>` are left to `enhance-public.mjs`, which fills them from git history. Four entries were behind: gamcheon and gstar were raised to their git commit date (11-23, not the page's 11-20), christmas-village to 12-06 and cherry-blossoms to 11-26. Both checks run from `scripts/build-static.sh`, so CI and Render enforce them without a workflow change.
- Both checks are wired into `scripts/build-static.sh`, which the workflow already runs before the build step; `.github/workflows/seo-audit.yml` itself is unchanged (the GitHub App cannot modify workflow files).
- Local: `sh scripts/build-static.sh` plus every audit in the workflow passed (public-quality 0 findings, seo-audit 3 pre-existing WARN on the intentional noindex `busan-december-winter-events`, image-credit --strict 0 errors, affiliate/transfer/agoda/place/enhance checks ok).

## 2026-12-14 KST — Affiliate CTA for the Gamcheon guide (Pickle, background task)

- Branch `growth/affiliate-cta-gaps` from main `48d64be`. The 2026-12-14 audit found no affiliate CTA at all on `gamcheon-culture-village-guide` in any language, while the BTS page already carried one.
- Added `cta-gamcheon-village-hanbok` to `content/affiliate/{en,ja,zh-tw}-cta.json` (Klook 44779, the same product and `aff_adid` the BTS entry uses), placed before the walking-route section. Data only: no HTML edit, injected at build by `inject-affiliate-cta.mjs` (70 → 73 entries).
- Built copy checked in all three locales: one `cta-gamcheon-village-hanbok` block each, redirect `aid=141680&aff_adid=1546323` with the locale's own Klook URL, disclosure line and `/disclosure.html` link present.
- Other gap pages deliberately left for a second pass: day-trip, Homigot, family and Dongnae pages have no product URL that matches both the page and the locale, and Klook blocks automated product-page checks (403), so a placement there would be a guess. Hotel CTAs for the fireworks and Seollal pages belong to the Trip.com/Agoda injector, not this JSON.
- Checks: build-static, public-quality, seo-audit, sitemap-hreflang, analytics-navigation, image-credit --strict, language-switch, enhance-social-meta, `inject-affiliate-cta --check` (73 entries) — all pass.
- Both entries above are owner-approved on 2026-12-14 and merged to `main` in that order (#920 then #921); the deploy to Render is verified separately.

## 2026-12-11 KST — Weekly shows Dec 12–20 (Claude, scheduled run)

- Branch `weekly-shows-20261211` from main `9a4a678`. Rolled `/guides/this-week-in-busan/` EN/JA/zh-TW to Dec 12–20: removed past Dec 3–11 items (BICBF, BIAF, Dec 5 Street Festa, Dec 6 marathon traffic, Dec 8–9 recitals, Dec 11 choir); updated titles, descriptions, JSON-LD, search-index and sitemap lastmod.
- Correction: Busan City's Dec 7 release and Visit Busan list the Gwangbok-ro Street Festa on **Dec 12** (city: 15:00–21:00, parade 20:00–21:00; Visit Busan: 15:00–22:00). Page and homepage 'Now in Busan' cards now say "from 15:00; parade 20:00–21:00".
- Added (checked on NOL / Busan City pages): Son Yeol-eum & Going Home Project Dec 17 19:30 and Richard Yong-jae O'Neill Dec 19 17:00 (both Busan Citizens Hall), Busan Museum of Art "Still We Are Borne on These Waves: 1945–1953" (free, to Feb 14), "Gagya Geogyeo Go!" at KT&G Sangsang Madang Busan (₩15,000, to Feb 14). Leads from Busan Ilbo's Dec exhibition roundup.
- Hamilton guide EN/JA/zh-TW: Busan Museum item (ends Dec 13) replaced by Busan Museum of Art; added the two Citizens Hall concerts.
- Not added (unverified on a primary page): GoEun photo show details, Museum One, Ghibli/Disney OST Dec 22–23.
- Checks: build-static, every seo-audit.yml audit command, busan-map determinism, JS syntax, visual-overlap (17×3, 0 problems), 360/390 overflow on 9 changed pages — all passed. Not merged or deployed.

## 2026-12-02 KST — Wave31 food archive recovery + Japanese food-guide deepening (ChatGPT)

- Verified main baseline at branch creation: `3fdfc126170f1b5a0b1bb0e81fcd2a4fdd2f96dc`, after PR #818 and #819 merged.
- Recovered the local-only Wave28 food candidate CSV 202–211 into the shared repository. The overlapping Wave28 Dec 15–22 culture snapshot was not recommitted because existing PR #818 already covers Dec 9–16 and the current culture window would duplicate dates without a new verified fact.
- Added candidates 232–234 (육미당찬, 분식회계, 그집한우) and a 24-entry U슐랭 Busan mapping. 23 unique new leads map to 212–234; 봉식당 maps to candidate 206 from Wave28 and was not renumbered.
- Duplicate check: 15 main-branch candidate CSVs including the 44-row reconstruction, plus the recovered Wave28 local file; no exact match for 232–234. Original ~43 list remains unrecovered.
- All 202–211 and 232–234 remain HOLD. No venue-direct calls/visits and no photo rights cleared. Phone, hours, price and business-identity conflicts are explicitly logged.
- Owner issue #613 (pause new guide URLs in every language) was respected. Instead of creating a Japanese page, expanded existing `/ja/guides/local-food-by-neighborhood/` with a dish-first section and links to existing JA guides. Updated that page's search-index summary/tags and sitemap lastmod; no new image or image-credit record.
- PR #818 merged at `832c42bf3ea8ade6ff879da2e5fc9b982cb5abc9`; exact-head CI run #2931 passed both local SEO and rendered-layout jobs.
- PR #819 merged at `3fdfc126170f1b5a0b1bb0e81fcd2a4fdd2f96dc`; exact-head CI run #2936 passed both local SEO and rendered-layout jobs.
- PR #821 remains Draft/Open; exact-head run #46780075507 passed both jobs. It updates existing pork-soup history pages and the winter travel guide.
- Draft PR #826: https://github.com/xkrrudfbs45-afk/busan-travel-guide/pull/826. It contains the Wave28 recovery, final U슐랭 candidates/index, existing Japanese guide update, search-index/sitemap changes and image brief. Exact-head CI is pending/recheck after this status update.
- Production deployment is unverified: the web reader could not fetch `https://go2busan.com/version.txt`; Render workspace selection is unavailable in this run. No merge or deployment was performed for #826.
- No SNS posting/scheduling, analytics, affiliate or booking changes.

## 2026-11-29 KST — Site fixes 1–4 (Claude, owner-requested)

- Affiliate CTAs on high-search pages that had none: zh-TW Bukangi shark (Visit Busan Pass), zh-TW cash/card payment (eSIM), EN 1001 bus alternatives (day tour). Data-only in `content/affiliate/*-cta.json`.
- Removed the per-page `related-guides.js` / `mobile-article-toc.js` includes from PRs #721/#724 on 7 pages: the build already adds a TOC (`guide-toc`) and "Keep exploring" to every guide, so they duplicated it, and `related-guides.js` had a regex syntax error (never ran). Asset files left unused; delete later.
- Contextual "related" links to under-linked zh-TW/JA pages (shark, parking, Catchtable, suyuk baekban, jjimjilbang, family, local traits) from 7 hub/high-traffic pages.
- Trimmed over-long title/meta on EN drone show, Danubi train and taxi guides.

## 2026-11-29 13:35 KST — Food/Culture Wave16 and Growth Ops repair (ChatGPT)

- Verified main SHA: `420d1c56eb191a39e3fe93c708d01627da50d050` (PR #747 merge). PRs #743–#747 are observed merged in the current main history.
- Draft PR #749: `fix-growth-ops-scan-step-20261129`; corrects the confirmed `run:` indentation under the Growth scan step. Exact-head checks are in progress; issue #748 remains open pending CI.
- Draft PR #750: `food-culture-wave16-2026-11-29`; candidates 75–84 from the 2026 Taste of Busan guidebook (all HOLD) and localized weekly-page additions for the Dec 11–13 Handmade Fair WINTER and BIWS Expo.
- BIAF (Dec 3–6) and the 52nd Busan Art Exhibition remain HOLD pending primary-source/ticket verification. The original ~43-item list remains unrecovered; the 44-row reconstruction, 37-card page, 12 incorporated additions and candidates 41–84 are kept distinct.
- Reused existing verified BEXCO venue photo (M.M.Minderhoud, CC BY-SA 3.0); no restaurant photos. No merge, production deploy, SNS posting/scheduling, analytics or ticket purchases. Live site/deployed SHA and 360/390/1280 browser QA remain unverified.

## 2026-11-27 23:30 KST — Food wording, neighborhood picks, December drone programme (Claude, owner-requested)

- PR #729: zh-TW food-picks title/H1/meta use 道地美食 / 在地人常去 instead of 真・在地美食 (native-phrasing review).
- PR #730: EN/JA/zh-TW neighborhood food guides add the media-featured picks from PR #727 (Haeundae, Dongnae, Nampo; EN also Namcheon). zh-TW stale "28家" anchors updated.
- This PR: winter-lights hub (EN/JA/zh-TW) now lists the official December Gwangalli drone programme (gwangallimdrone.co.kr notice 2026-11-26): Dec 5 Secrets of the Deep, Dec 12 Frozen Kingdom: The Lost Sun, Dec 19 Anpanman's Winter Vacation in Gwangalli, Dec 26 Santa & Friends: Mission Complete!, Dec 31 (Thu) 2027 Countdown (time not stated). A Gemini summary had these titles shifted by a week; use the official notice only.
- Archive inventory of the 부슐랭 board: `RESEARCH-NEWSPAPER-FOOD-ARCHIVE-2026-11-27.md` (34 bylined posts, on-site status, next candidates).
- Each branch: local build + every seo-audit.yml audit pass.

## 2026-11-27 23:00 KST — Consolidate December events pages into winter-lights hub (Claude)

- PR #726 (merged earlier today) added `/guides/busan-december-winter-events/` + `/ja/` + `/zh-tw/`, which duplicate the intent of the existing `/…/busan-winter-lights-christmas-2026/` hub and conflict with the new-URL pause (#613). The hub already covers all five events in more depth (21 operating days for Christmas Village, conflicting Street Festa end times), so no facts were moved.
- Owner chose consolidation: the three new pages now carry a canonical to the matching hub, `noindex,follow`, no hreflang alternates, and a top notice linking to the hub. They are not added to the sitemap, search index or guide directories. No URL removed or redirected.
- PR #727 (merged): zh-TW newspaper food picks now 37 places; owner-verified closing days for 남타이 누들 (Mon), 제대로 술한상 (Sun), 뫼밀집 (none); title/H1/meta reframed as local favourites, "many featured in media" (the 3 Go2Busan add-ons were not in 부산일보).
- Local `sh scripts/build-static.sh` and every seo-audit.yml audit: exit 0. No analytics, affiliate, SNS or image change.

## 2026-11-26 20:30 KST — Busan cherry blossom guide (EN/JA/zh-TW) PR by Claude

- New guide `/guides/busan-cherry-blossoms/` + `/ja/` + `/zh-tw/` (no existing page served "when/where to see cherry blossoms in Busan"; three-days only mentions Oncheoncheon in passing).
- Facts only from Busan City sources: 2023 spring blossom map (spots, bloom ~24 March) and the 2026 Nakdonggang Riverside Cherry Blossom Festival listing (3–5 April 2026, Daejeo Ecological Park, Line 3 Gangseo-gu Office Exit 1). 2027 bloom/festival dates stated as not yet announced; no prices, hours or visit claims.
- Image: Commons `Cherry_Blossoms_Path_on_Hwangnyeongsan_Mountain_(황령산).jpg` (Dionitius Jonathan, CC BY-SA 3.0, 2017-04-08) registered in image-credits.json.
- Added search-index (3), sitemap (3 with reciprocal hreflang), guides index links (3), Agoda stay CTA `agoda-stay-cherry-blossoms` (3).
- Local build + all seo-audit.yml audits fail=0, social-content --self-test OK; overflow 360/390/1280 OK on all 3 pages.
- Follow-up: add 2027 KMA forecast and district festival dates when published (Feb–Mar 2027).


## 2026-11-26 21:41 KST — Hwangnyeongsan crosslink Draft PR #689

- Verified main SHA: `a11d92bfcde5515be4d73f493559608b3a11a2f1` (PR #687, Japanese winter-lights copy fix, merged).
- Draft PR #689: https://github.com/xkrrudfns45-afk/busan-travel-guide/pull/689 (branch `hwangnyeongsan-crosslinks-20261126`). Adds contextual links from the EN and zh-TW Things-to-Do hubs to the existing night-view return guides; JA hub labels the English fallback and links the existing JA taxi guide; EN/zh-TW detailed guides link to their taxi guides. No new URL.
- Research note: `docs/ai-workspace/RESEARCH-HWANGNYEONGSAN-NIGHTVIEW-CROSSLINKS-2026-11-26.md`. Community signal is bounded: Dcard and small Reddit threads; official Visit Busan route plus KNN (10/19, 10/28) and Yonhap (11/15). 4travel/Yahoo current relevant discussion not found. No representative-demand claim.
- Image registry entries for existing Commons assets checked; no image change. Browser crop/visual QA remains unverified.
- Local build/full audits unavailable from this environment; exact-head CI, 360/390/1280 browser QA, custom-domain response and live `version.txt` SHA are not verified. No GA4/GSC, SNS, affiliate, merge or deployment.
- New Japanese night-view page is deferred under owner direction #613 (new URL pause); PR #688 remains separate / Draft.

## 2026-11-26 13:35 KST — Japanese winter-lights copy QA Draft PR #686

- Verified main SHA: `6fbc38d98d8d39fd7dbf59270c9c2d28d6a37bd5`.
- Draft PR #686: https://github.com/xkrrudfbs45-afk/busan-travel-guide/pull/686, branch `content/ja-winter-lights-copy-qa-20261126`, base `main`. Fixes the duplicated Seomyeon daily-lighting-hours caveat in the existing Japanese winter-lights guide only; the replacement preserves the uncertainty and does not add dates or hours.
- Existing issue #601 is addressed in this draft. Research note: `docs/ai-workspace/RESEARCH-JA-WINTER-LIGHTS-COPY-QA-2026-11-26.md`.
- Current head SHA at initial PR creation: `a83a2903f3a614a484b4b08b59fdb96317ab75a9`. GitHub Actions `Crawl local SEO hygiene` was observed in progress at 13:35 KST; no completed CI result yet. Docs updates on the branch will change the head and require exact-head checks.
- Community research is qualitative and bounded: Dcard clothing/wind threads, one 4travel early-winter diary, one Reddit December itinerary, Korean MBC cold-weather coverage, and a secondary weather explainer. PTT/Yahoo!知恵袋 current relevance was not established. No demand or trend claim.
- No image, URL, title/meta, canonical, hreflang, sitemap, affiliate, GA4/GSC, SNS, merge or deployment change. Browser QA 360/390/1280, local build, live custom-domain and image HTTP/MIME/crop checks were not performed.
- PR #681 (KTX), #682 (SNS audit), #683 (Threads fact verification), #684 (Instagram fact verification), and #685 (homepage neighborhood heading) remain separate open work; no overlap or schedule change was made here.

## 2026-11-26 05:32 KST — KTX foreign-card checkout Draft PR #681

- Verified current main SHA: 6fbc38d98d8d39fd7dbf59270c9c2d28d6a37bd5. PRs #669 (KTX integration cleanup), #674 (transit/taxi/winter refresh), #678 (K.Ride guidance) and #679 (winter-lights image cleanup) are merged. PR #680 remains open / Draft / unmerged.
- Main sitemap source read-only check: 276 <loc> entries, 276 unique URLs, 276 <url> open/close pairs, no literal escaped-newline text; the zh-CN Gimhae Airport guide is represented once. This is source-level inspection, not XML parser validation or a live sitemap check.
- Draft PR #681: https://github.com/xkrrudfbs45-afk/busan-travel-guide/pull/681 (branch content/ktx-foreign-card-booking-20261126). It deepens the three existing KTX pages with foreign-card checkout and ticket-record checks. Research: docs/ai-workspace/RESEARCH-KTX-FOREIGN-CARD-BOOKING-2026-11-26.md. No new URL, image, affiliate, analytics, SNS or production setting.
- Technical SEO workflow #2642 passed on head efcb8a90cec0e1b61bd423ee033fcb7497123a98 (run https://github.com/xkrrudfbs45-afk/busan-travel-guide/actions/runs/45696843242). Local build / Node audits were not run; browser QA at 360 / 390 / 1280, live payment UI, live site, image HTTP/MIME, LCP and CLS remain unverified. Local build / Node audits were not run; browser QA at 360 / 390 / 1280, live payment UI, live site, image HTTP/MIME, LCP and CLS remain unverified. Custom-domain access is unavailable in this runtime; Render workspace selection is not available without owner confirmation.
- No GA4 / GSC query, merge or production deployment.

## 2026-11-25 21:39 KST — winter-lights image cleanup Draft PR #679

- Verified current main baseline: `402b6b058ddbb2c3d603551a0cf6b628d8697e0b`, merged PR #678. Recent main changes include #676 / #677 CTA parity and #678 localized k.ride safety guidance; those are merged, not this draft.
- Draft PR #679, branch `content/winter-lights-image-cleanup-20261125`, removes the redundant second copy of the 2020 Haeundae archive photo from the existing EN / JA / zh-TW winter-lights hub pages. The retained image remains in the opening photo pair, with direct source and KOGL Type 1 links in the caption. No image asset, URL, affiliate CTA, analytics, SNS, sitemap, canonical or hreflang change.
- Research note: `docs/ai-workspace/RESEARCH-WINTER-LIGHTS-IMAGE-CLEANUP-2026-11-25.md`. Taiwan Dcard, PTT, Japan 4travel/Yahoo, Reddit and Korean public-source searches were reviewed; only small qualitative signals were found. No new page or demand claim.
- Gwangbok-ro vehicle-control notice #30307 remains unverified against the official original/attachment (the official page returns 400 in this environment; only a public republication is readable). No traffic-control wording was added; issue #663 remains open.
- GitHub Technical SEO workflow #2636 passed on initial PR head `c3f76567dcdd1995b125c92526e46532a49190c9`; its public build, dependency-free audit, localized checklist and deterministic map checks succeeded. The latest head now differs from that tested head only in the research note, STATUS and HANDOFF documentation; no new run was associated with those docs-only updates. Browser QA and a full live-image audit remain pending. Local build was not run; 360 / 390 / 1280 browser QA, image HTTP/MIME and crop checks remain pending. The custom domain cannot be fetched by this runtime and Render workspace selection is not available without owner confirmation.
- No GA4 / GSC query, affiliate change, SNS publication/schedule change, merge or production deployment.

## 2026-11-25 05:36 KST — KTX integration cleanup

- Verified GitHub main SHA: 5eeb3c94f335274ef401e67d0b967bf8f4eecf74. Render static service busan-travel-guide is on branch main, auto-deploy disabled; latest deploy dep-dc2oppt9fdbs738aj4jg is live on the same SHA. The Render-hosted EN / JA / zh-TW KTX pages were readable; the custom-domain /version.txt endpoint was not verified in this pass.
- Draft PR #669: https://github.com/xkrrudfbs45-afk/busan-travel-guide/pull/669 (branch content/ktx-integration-cleanup-20261125). It updates only the existing EN / JA / zh-TW KTX booking pages and one dated research note. No new URL, image, affiliate, analytics or SNS change.
- Content decision: remove the ambiguous suggestion that the former SRT app / website may be a current non-member booking route. SR's 2026-08-07 Q&A says SRT tickets were sold only for trains running through 2026-08-31; from 2026-09-01 former SRT routes are booked as KTX through Korail+ or Korail's website. The 2026-08-21 notice describes the temporary transition exception. The zh-TW guide now surfaces the two-month foreign-traveller booking window in its opening callout and removes a duplicated paragraph.
- Community / competitor evidence and caveats are recorded in RESEARCH-KTX-INTEGRATION-CURRENT-2026-11-25.md: Taiwan PTT 2026-09-30, Japan 4travel 2026-10-14, English Reddit, Korean DCInside transport / monorail, TheQoo and Clien; no recent Yahoo question; Naver Blog search was blocked by robots.txt; Ppomppu / Instagram / YouTube produced no relevant public result. No broad-demand claim is made.
- Main technical checks: robots.txt allows crawling and references the sitemap. The three KTX pages retain self-canonical, reciprocal EN / JA / zh-TW hreflang, OG / Twitter images and are in the sitemap. The current sitemap still has 273 <loc> entries and three literal backslash-n sequences around the zh-CN Gimhae Airport block; separate P1 issue #657 remains open. Keep sitemap / lastmod work in that technical lane; update the three KTX URL lastmod values after this content branch merges.
- PR #658 has merged. Draft PRs #667 and #668 remain open. Docs-only PR #648 is stale (base 47b70a4) and GitHub reports it non-mergeable; do not merge that historical STATUS / HANDOFF snapshot as-is.
- Build / SEO CI on this exact branch head is pending. Local build could not be run without a repository checkout. Browser QA at 360 / 390 / 1,280 px, live image HTTP / MIME, crop, LCP / CLS and custom-domain version verification remain unverified. No GA4 / GSC query, SNS change, merge or production deploy.
- No merge or deployment has been performed. Keep the content PR Draft until exact-head CI and browser review are complete.

---
## 2026-11-24 05:37 KST — Metro locker source alignment Draft PR #658

- Verified main SHA: `f1a0266d0c8a192f3862e951dc2ab9cfc60f6594`. Render static service `busan-travel-guide` has auto-deploy disabled; latest live deployment `dep-dc2475jm8hqs739bcfdg` is on the same SHA and reports `live`.
- Draft PR [#658](https://github.com/xkrrudfbs45-afk/busan-travel-guide/pull/658), branch `content/metro-locker-source-alignment-20261124`, changes six existing EN / JA / zh-TW pages plus one research note. No new URL.
- Current operator source (Busan Transportation Corporation, checked 2026-11-24) is used for locker fit and first-three-hour base prices. Busan City's directory remains for listed locations; its summary table differs on dimensions and some prices. The duplicate City price table was removed from the dedicated luggage guide; KTX guides now use the same operator figures.
- Community evidence: Dcard 2026 reports one traveller finding Busan Station lockers full and using Zimcarry; a separate early-arrival report shows the 06:05 arrival / 09:00 Spa Land gap. PTT family-trip and 4travel Zimcarry reports are recorded with single-experience caveats. Reddit's free-storage list included Haeundae Platform, but Yonhap confirmed that service was temporary (2026-08-04–08-30), so it is not listed as year-round.
- Research and source record: `docs/ai-workspace/RESEARCH-METRO-LOCKER-PRICE-RECONCILIATION-2026-11-24.md`.
- Content head `0f755d71418d89df8026029bd004d6e569abf0b6` passed Technical SEO audit [run #45262279946](https://github.com/xkrrudfbs45-afk/busan-travel-guide/actions/runs/45262279946): public-site build and dependency-free audit succeeded. This status/handoff update advances the PR head; verify exact-head CI again before review.
- Main `sitemap.xml` remains a separate P1 issue: source has 273 `<loc>` entries and three literal backslash-`n` sequences; one malformed entry is at line 1719 (zh-CN Gimhae Airport to City). [Issue #657](https://github.com/xkrrudfbs45-afk/busan-travel-guide/issues/657) remains separate and untouched; no fix PR was found in the open-PR list.
- Real browser QA at 360 / 390 / 1,280 px, live image HTTP/MIME/crop and LCP/CLS remain unverified. No merge, main change, production deployment, GA4/GSC query, affiliate change, or SNS publication/schedule change.

---

## 2026-11-21 21:35 KST — Gwangalli last-mile localization PR #619

- Verified main SHA: `8afd2a3913ca1f72eedbc86f3670d55abe7ec353`. Production `/version.txt` reported the same SHA in successful Deploy main after CI run [#44895090808](https://github.com/xkrrudfbs45-afk/busan-travel-guide/actions/runs/44895090808); the Render deploy hook returned HTTP 200 and the production smoke test passed. This is the pre-PR production state.
- Draft PR [#619](https://github.com/xkrrudfbs45-afk/busan-travel-guide/pull/619), branch `content/gwangalli-last-mile-20261121`, deepens only the existing EN / JA / zh-TW Gwangalli neighborhood pages and adds one research note. No new URL.
- The localized pages now distinguish Gwangan Station Exit 5 (Visit Busan: about 13 minutes on foot) from Geumnyeonsan Station Exit 3 (official Gwangalli Drone Show directions: about 5 minutes). Copy warns that these are exit-specific estimates and directs readers to check the exact accommodation address.
- Research note records the 2026-11-18 TheQoo local discussion, Taiwan Dcard / PTT, Japan 4travel / Yahoo!知恵袋, English Reddit, official route sources and access limitations. The ambiguous Dcard elevator observation was not published.
- Existing Gwangalli cover image remains unchanged: Glabb / Wikimedia Commons, Public Domain; no new image or asset.
- Exact-head Technical SEO CI was triggered for the initial PR head; recheck after this documentation-only update. Real browser QA at 360 / 390 / 1,280 px, live image HTTP/MIME, crop and LCP/CLS remain unverified.
- No GA4 / GSC query, SNS publication or schedule change, affiliate change, merge, or production deployment was made in this run.

---

## 2026-11-21 17:50 KST — verified airport-guide growth checkpoint

- GitHub main: `f000cbcaf0fea9653d04fbc66fe6457d88bee318`. Render static service `busan-travel-guide` remains auto-deploy off; latest live deployment `dep-dc0l16bm8hqs73ertcgg` is on the same SHA. No production deploy was triggered.
- Draft PR [#615](https://github.com/xkrrudfbs45-afk/busan-travel-guide/pull/615) deepens the existing EN / JA / zh-TW airport-to-Haeundae guides; no new URL. The latest content head before this status-only update, `e54d0547633303d3792f8851fb5af45c3ed8e068`, passed [CI run #44886546254](https://github.com/xkrrudfbs45-afk/busan-travel-guide/actions/runs/44886546254): public static build and dependency-free audit succeeded; Agoda CTA check 24 placements; external target links missing safe rel 0; strict image-credit errors 0.
- Exact route distinction: Airport Limousine 1's Jangsan-bound airport departures end at 16:50; 21:40 is the Gijang-bound branch. The three language pages tell readers to verify their hotel stop against that branch. Route 307's large-suitcase pilot ended 2026-09-30.
- The same audit found five separate sitemap/hreflang warnings for the EN solo-dining canonical URL missing from sitemap.xml and JA / zh-TW hreflang references to that missing target. This was recorded in [issue #611](https://github.com/xkrrudfbs45-afk/busan-travel-guide/issues/611); it is not changed in PR #615.
- PR #615 remains Draft / open / mergeable / unmerged. This status-only update is included in the PR; verify its exact-head CI before any review decision. Browser QA at 360 / 390 / 1,280 px and Agoda final-result UI verification remain outstanding.
- Community / official-source record: `docs/ai-workspace/RESEARCH-AIRPORT-HAEUNDAE-CONVERSION-2026-11-21.md`. It records Taiwan Dcard/PTT, Japan Yahoo!知恵袋/4travel, English Reddit, Korean local press, Busan City and Gimhae Airport verification, competitor structure notes and image rights.
- Existing airport cover remains the LERK / Wikimedia Commons departure-hall photo, CC BY-SA 4.0, with filename / author / license credit. EN Pinterest media matches the article / OG image and includes the credit. No image asset was replaced or generated.
- Existing PR #472 remains Draft / open / unmerged; no change was made. No GA4 / GSC query, SNS post / schedule change, merge, production deployment, analytics or partner setting change occurred.

---

## 2026-11-21 17:32 KST — verified airport-guide growth checkpoint

- GitHub main: `f000cbcaf0fea9653d04fbc66fe6457d88bee318`. Render static service `busan-travel-guide` remains auto-deploy off; latest live deployment `dep-dc0l16bm8hqs73ertcgg` is on the same SHA. No production deploy was triggered.
- Draft PR [#615](https://github.com/xkrrudfbs45-afk/busan-travel-guide/pull/615) deepens the existing EN / JA / zh-TW airport-to-Haeundae guides; no new URL. The content head before this status-only update, `4a28261f5eefb816ee14bb33e64e61b986842246`, passed [CI run #44886148892](https://github.com/xkrrudfbs45-afk/busan-travel-guide/actions/runs/44886148892): public static build and dependency-free audit succeeded; Agoda CTA check 24 placements; external target links missing safe rel 0; strict image-credit errors 0.
- The same audit found five separate sitemap/hreflang warnings for the EN solo-dining canonical URL missing from sitemap.xml and JA / zh-TW hreflang references to that missing target. This was recorded in [issue #611](https://github.com/xkrrudfbs45-afk/busan-travel-guide/issues/611); it is not changed in PR #615.
- PR #615 remains Draft / open / mergeable / unmerged. The status/handoff update is documentation-only and will receive its own exact-head CI run. Browser QA at 360 / 390 / 1,280 px and Agoda final-result UI verification remain outstanding.
- Community / official-source record: `docs/ai-workspace/RESEARCH-AIRPORT-HAEUNDAE-CONVERSION-2026-11-21.md`. It records Taiwan Dcard/PTT, Japan Yahoo!知恵袋/4travel, English Reddit, Korean local press, Busan City and Gimhae Airport verification, competitor structure notes and image rights.
- Airport facts rechecked 2026-11-21: Line 1 Jangsan airport departures end 16:50; Gijang branch runs to 21:40; Line 2 adult fare KRW 6,000; Route 307 large-suitcase pilot ended 2026-09-30. The 307 test ride is described as one dated local report, not a timetable.
- Existing airport cover remains the LERK / Wikimedia Commons departure-hall photo, CC BY-SA 4.0, with filename / author / license credit. EN Pinterest media now matches the article / OG image and includes the credit. No image asset was replaced or generated.
- Existing PR #472 remains Draft / open / unmerged; no change was made. No GA4 / GSC query, SNS post / schedule change, merge, production deployment, analytics or partner setting change occurred.

---

## 2026-11-20 09:40 KST — verified growth-pass checkpoint

- GitHub `main`: `a9c727517f5d3bf8937fb52e55a3f0e3884a2006` (merged PR #580, Haeundae image-rights cleanup).
- Render static service `busan-travel-guide` (`srv-dbjk4lo473hc73a3d7ag`) has auto-deploy disabled. Latest deployment `dep-dbvopb97lnhs73bm5m50` is `live` on the same SHA, finished 2026-11-19 23:56:41 UTC. Render API state only; custom-domain page, `/version.txt`, `/sitemap.xml` and `/robots.txt` were not verified by direct HTTP in this pass.
- Open PRs: #587 (ready for review), #586, #585 and #581 (Draft). Exact-head Technical SEO runs all passed: #587 `44646734880`, #586 `44645098132`, #585 `44644703668`, #581 `44638299545`. None merged in this pass.
- Review branch: `fix/gimhae-airport-photo-attribution-20261120`. It adds the exact Commons filename / author / license credit to ten airport-guide language variants and corrects the EN late-arrival Pinterest image. Research: `docs/ai-workspace/IMAGE-CREDIT-AND-COMMUNITY-RECHECK-2026-11-20.md`.
- Existing late-arrival transport facts were rechecked against Busan City / Gimhae Airport references; no duplicate page or unverified timetable edit was made. Tagless rollout details were already present in localized transit-card pages.
- GA4 / GSC were intentionally not queried. No Instagram / Threads post or schedule changed. No PR was merged and no production deploy was triggered.
- Browser checks at 360 / 390 / 1,280 px and custom-domain HTTP / social-preview checks remain unverified.


---

## 2026-11-19 21:31 KST — current production checkpoint

- Current GitHub main: `13c1182cb60065673a9ea1bd6ccd4f7fab2888b6`.
- Exact-main Technical SEO run [#44515255541](https://github.com/xkrrudfbs45-afk/busan-travel-guide/actions/runs/44515255541) passed: 258 sitemap URLs, 259 canonical HTML pages, 966 hreflang links, zero canonical pages missing from sitemap, zero social-meta gaps, and 32 verified cover entries. Strict image-credit audit: 52 images in use / 60 registered / 8 unused-entry warnings / 0 errors. Homepage food-card audit: 10 cards / 10 distinct image URLs.
- Production deploy [#44515311750](https://github.com/xkrrudfbs45-afk/busan-travel-guide/actions/runs/44515311750) succeeded. Its deployment log confirms `/version.txt` matched the main SHA, the EN/JA/zh-TW/home guide-directory caches were fresh, core smoke-test URLs returned HTTP 200, and all 258 sitemap URLs passed the deployment smoke test.
- Main now includes the November 19 G-STAR EN/JA/zh-TW update, KTX sold-out/cancellation guidance, seasonal winter-event image/metadata work, and the three-language Tagless pilot clarification (PRs #571–#574). No new content URL was justified in this checkpoint.
- Open PR #472 remains Draft / open / unmerged and is not mergeable against its old base. Keep it on hold until the planned post-change GSC review around 2026-11-28; do not merge or reset the title test early.
- Image follow-up #384 was updated with comment [#7009354711](https://github.com/xkrrudfbs45-afk/busan-travel-guide/issues/384#issuecomment-7009354711). Remaining gates are real browser crop review at 360/390/1280, external image response checks, and current Lighthouse/LCP/CLS measurement.
- No GA4/GSC query was run in this recurring growth pass. No SNS schedule/publication, affiliate destination, analytics configuration, production setting, or deployment was changed by this pass.

---

## 2026-11-18 — KTX foreign booking-window correction / PR #550

- Korail's official 2026-10-08 press release (nttNo=27403) explicitly states that from 2026-10-01 the advance booking window for foreign rail users expanded from one month to two months before departure. The Korail English homepage / FAQ still contains one-month wording, so this is documented as a live-source inconsistency; visitor guidance points to the date-specific live booking form and latest notices.
- Updated EN / JA / zh-TW KTX guide copy and the shared research note to state the two-month foreign-traveller rule and link the dated Korail announcement.
- PR #550 is Draft / open / unmerged / undeployed. Head: `a82301d44e01a1ac7e45818e57d895c0c2f54605`. GitHub reports mergeable=true; no CI run was visible at the checkpoint. Responsive visual QA at 360 / 390 / tablet / desktop remains outstanding.
- Original PR #549 was closed as superseded; no changes from it were merged or deployed. PR #550 is the sole review target for the KTX update.
- Production deployment was not attempted. Do not merge until exact-head Technical SEO CI and visual QA pass, then obtain owner approval.

---

## 2026-11-18 — final exact-head validation checkpoint

- PR #540 latest content/code head `6d328880b55b6dbd70f64210cb7996a55edcd4e5` passed exact-head Technical SEO run #1867. The subsequent handoff-only head `d6f5d8cc213163a1df8a50063839589c3c1d79c0` passed #1869, and production/PR portfolio documentation head `928b2c0858b35922705db385f134f81b27e7202d` passed #1870. All three included static build, localized first-trip checklist, deterministic map generation and dependency-free audit.
- #1867 audit: 7,252 local links / 0 broken; 253 sitemap URLs; 936 hreflang links; 254 canonical HTML pages / 0 sitemap omissions; 693 language-switch links / 0 findings; strict image-credit audit 51 images in use / 59 registered / 8 unused-entry warnings / 0 errors; 29 shared cover entries.
- Current production main is `0ef0ed7523700a0c80bcfe65b204688bddb3a1cf`, live on Render deploy `dep-dbuns6afngtc73dc3pag`. PR #535 merged and is included in that deployment.
- PR #540 is still Draft, open and unmerged. GitHub reports mergeable=true; its branch is 67 commits ahead / 3 behind main. The three newer main commits touch only Japanese and Traditional Chinese Haeundae food-page image metadata, but branch ancestry should still be reconciled before merge.
- Remaining release gates: native Simplified Chinese editorial review, responsive visual QA at 360 / 390 / tablet / desktop, and mainland-network reachability. No Baidu verification/submission or Xiaohongshu publishing was performed. No PR #540 merge or production deployment.

---

## 2026-11-18 — production and PR portfolio reconciliation

- PR #535 was merged at 2026-11-18 08:25:07 UTC (merge commit `99d99aa9a6250c4f7560d1a38fe194423e3ca559`). Its 18 area-specific Agoda CTAs now disclose that the link opens a Busan-wide hotel search and that users should set their intended neighborhood on the partner search page.
- Current main SHA: `0ef0ed7523700a0c80bcfe65b204688bddb3a1cf` (merge PR #541). Render's latest deploy is live on that exact SHA: deploy `dep-dbuns6afngtc73dc3pag`, finished 2026-11-18 10:29:58 UTC. Render auto-deploy remains disabled; manual deployment was triggered for approved main merges.
- PR #540 remains Draft / open / unmerged / undeployed. Latest content includes zh-CN first-trip, airport, accommodation and neighborhood-food guides. Exact-head code run #1867 passed; docs follow-up run #1869 is in progress. Current PR branch is 67 commits ahead / 3 behind main, but GitHub currently reports mergeable=true. Do not merge until the branch is reconciled with current main and native Chinese, visual and mainland-network release gates are complete.
- Current growth priority remains: improve existing high-impression pages and contextual booking conversion before publishing many more URLs. Taiwan zh-TW remains the primary market; zh-CN is a separate pilot.

---

## 2026-11-18 — zh-CN local food guide added and validated

- Added `/zh-cn/guides/local-food-by-neighborhood/`, a mainland Simplified Chinese localized guide covering Seomyeon pork soup and milmyeon, Nampo / BIFF market snacks, Jagalchi seafood price checks, Haeundae dining, Songdo and Dongnae dishes, Korean ordering phrases, and foreign-visitor queue guidance.
- Linked from the zh-CN guide directory, homepage food entry and first-trip guide. Added a localized cover record to the shared image manifest so the common pipeline can generate responsive variants and localized alt/caption metadata.
- Added reciprocal EN / JA / zh-TW / zh-CN hreflang, sitemap entry, language switch links across all four guide versions, and static-build smoke check.
- Exact-head Technical SEO run #1867 passed on commit `6d328880b55b6dbd70f64210cb7996a55edcd4e5`: static build, localized first-trip checklist, deterministic map generation and dependency-free audit succeeded; 7,252 local links checked / 0 broken; 253 sitemap URLs; 936 hreflang links; 254 canonical HTML pages / 0 sitemap omissions; 693 language-switch links / 0 findings; strict image-credit audit 51 images in use / 59 registered / 8 unused-entry warnings / 0 errors; shared image pipeline 29 cover entries.
- Broader local SEO audit reports 106 warnings and 39 informational findings, and image-background audit reports 14 informational findings. These are existing site-wide findings and require separate triage; no claim that all are caused by this change.
- PR #540 remains Draft, not merged or deployed. Its branch is 67 commits ahead and 3 commits behind current main (main SHA `0ef0ed7523700a0c80bcfe65b204688bddb3a1cf`); reconcile latest main changes before merge. Native Simplified Chinese editorial review, responsive visual QA at 360 / 390 / tablet / desktop, and mainland-network reachability remain open release gates. No Baidu verification/submission or Xiaohongshu publishing was performed.

---

## 2026-11-18 — final image-pipeline validation for accommodation guide

- Current PR #540 content head: `bd691104189e9995c2d6e522462d628d893932c9` (Draft; not merged or deployed).
- The shared cover-photo manifest now owns the zh-CN accommodation guide image. The page no longer hardcodes a second `article-cover`; the common build pipeline injects the registered Hankook12 / Wikimedia Commons CC0 1.0 photo, responsive variants, localized alt/caption and share-image metadata.
- Exact-head Technical SEO run #1854 passed on the current content head: public static build and dependency-free audit succeeded; 7,214 local links checked / 0 broken; 252 sitemap URLs; 928 hreflang links; 253 canonical pages / 0 missing from sitemap; 684 language-switch links / 0 findings; strict image-credit audit 51 in use / 59 registered / 8 unused-registry warnings / 0 errors; shared image pipeline check 28 cover entries.
- Existing non-blocking audit warnings remain on unrelated pages, including some older localized accommodation pages without share images. They are not introduced by the zh-CN guide.
- Release gates still open: native Simplified Chinese editorial review; responsive visual QA at 360 / 390 / tablet / desktop; mainland-network reachability. Keep PR #540 Draft; no merge/deployment, Baidu submission or Xiaohongshu publishing.

---

## 2026-11-18 — latest zh-CN accommodation guide QA checkpoint

- Current PR #540 head: `cabcf42cd445e0edfda56dad9521035895e634a0` (Draft; not merged or deployed).
- Exact-head Technical SEO run #1851 passed: static build, first-trip checklist validation, deterministic EN/JA/zh-TW map generation and dependency-free audit all succeeded.
- Run #1850 identified three sitemap-level reciprocal hreflang warnings. Added the matching zh-CN alternate to the EN, JA and zh-TW accommodation-page sitemap entries. Run #1851 now reports 252 sitemap URLs, 253 canonical HTML pages, 928 hreflang links, 0 canonical pages missing from sitemap and 0 sitemap/hreflang findings.
- Local-link audit: 7,214 checked, 0 broken. Language-switch audit: 684 checked, 0 findings. Strict image-credit audit: 51 images in use, 59 registered, 8 pre-existing unused-registry warnings, 0 errors. Other audit output includes 107 warnings / 39 informational findings in the broad local SEO audit and 14 CSS background reuse informational findings; these are not failures and are not all introduced by this PR.
- The new zh-CN accommodation guide compares 西面、海云台、广安里、南浦洞 and 釜山站; uses a registered CC0 1.0 cover image with source/licence links; and is linked from the zh-CN homepage, guide directory and first-trip guide.
- Remaining release gates: native Simplified Chinese editorial review; responsive visual QA at 360 / 390 / tablet / desktop; mainland-network reachability. These have not been completed. No Baidu verification/submission or Xiaohongshu publishing was performed. Keep PR Draft; no merge or deployment.

---

## 2026-11-18 — zh-CN accommodation guide expansion

- PR #540 branch `feature/zh-cn-mainland-entry-20261118` now includes `/zh-cn/guides/where-to-stay-busan/`, a Simplified Chinese comparison of Seomyeon, Haeundae, Gwangalli, Nampo-dong and Busan Station.
- The new guide uses the registered CC0 1.0 Haeundae photo by Hankook12, with visible Commons source and licence links. It includes area trade-offs, a mobile-scroll comparison table, booking checks and contextual links to the airport and first-trip guides.
- Added directory, homepage and first-trip internal links; added the URL and reciprocal EN / JA / zh-TW / zh-CN hreflang to the sitemap; added the page to the static-build smoke checks; added reciprocal zh-CN hreflang to the existing EN / JA / zh-TW accommodation comparison pages.
- Removed the repeated Simplified Chinese language switch from the English homepage.
- Current latest code/content commit at this checkpoint: `80cede936434db0030a696861f7ac0c7be5b2317`. Exact-head Technical SEO run #1849 is in progress. Run #1848 passed on the immediately preceding head before the final photo-credit link adjustment; do not substitute that result for #1849.
- PR #540 remains Draft and is not merged or deployed. Native-language editorial review, responsive visual QA at 360 / 390 / tablet / desktop, and mainland-network reachability remain outstanding. No Baidu verification/submission or Xiaohongshu publishing was performed.

---

## 2026-11-18 — Mainland China implementation checkpoint

- Production Render static site is live on main commit `b1f829c3fe5eca58909ff2ec2ec4b1bea8c8dbb0` (deploy `dep-dbum29k9v7es739067ig`, succeeded 2026-11-18 08:26 UTC). Render auto-deploy is disabled; deployments must be explicitly triggered after an approved merge.
- Mainland China first implementation is in [PR #540](https://github.com/xkrrudfbs45-afk/busan-travel-guide/pull/540), branch `feature/zh-cn-mainland-entry-20261118`. It adds `/zh-cn/`, a guide directory and a first-trip guide; adds zh-CN language links, reciprocal hreflang, sitemap entries, build checks and language-switch audit.
- PR #540 is open and remains Draft; latest previously verified code head `83900b3d74d11396027141e0a2fbe4c974414f43` passed Technical SEO runs #1831 and #1832. Airport guide added; exact-head CI run #1837 found one stale unregistered OG image URL. That URL was corrected to the existing licensed LERK/Wikimedia image. Exact-head run #1838 passed on code head `ffc9825d43c1a18f6006e98512d8caf4de6a3b95`; docs-only follow-up run #1839 also passed on `c05b3599915901460dce9fb252c7767f3b6a8ad3`. Do not merge/deploy until build, SEO, image-credit and responsive QA gates are satisfied.
- Sitemap structure was programmatically checked for the three zh-CN URLs and reciprocal hreflang; no reciprocal-target issues were found in that focused check. This is not a substitute for the repository's full audit suite.
- PR #538 remains the separate mainland-market strategy/research PR. Keep Taiwan zh-TW as the priority growth market; zh-CN is an additional pilot.
- Mainland network reachability, Baidu account verification/submission, native-language review and Xiaohongshu publishing are not completed. No ICP, DNS, hosting, payment, analytics or social-account settings were changed.

# Go2Busan — current verified status

_Last checked: 2026-11-18 13:50 KST_

## Repository and production
- Repository: `xkrrudfbs45-afk/busan-travel-guide`; default branch: `main`.
- Latest observed main SHA: `b1f829c3fe5eca58909ff2ec2ec4b1bea8c8dbb0` (merge commit for PR #536, 2026-11-18). Render deployment on this newer SHA has not been verified in this pass.
- Render service: `busan-travel-guide` (`srv-dbjk4lo473hc73a3d7ag`), static site, branch `main`, auto-deploy disabled.
- Latest Render deployment: `dep-dbuilpgm7kps73ch7m70`, status `live`, commit `90395b7ac6f1c86536c14529e897241574933ed9`, finished 2026-11-18 04:34:57 UTC.
- Direct public-domain `/version.txt` and page fetches were not accessible to the current web inspection runtime. Render API confirms the live deploy SHA; do not claim an independently verified custom-domain HTTP response.
- No root `version.txt` file exists in the GitHub repository; runtime verification is separate.

## Open pull requests
- **#535 Draft** — clarify that all 18 area-specific Agoda CTAs in EN / JA / zh-TW open a Busan city-level search, not neighborhood-only results. Branch `fix/agoda-haeundae-search-scope-20261118`, based on main `90395b7ac6f1c86536c14529e897241574933ed9`. The expanded CTA content/config commit `7f2e0a3ba54a9c52499a7a4f02c5cededc6b82e4` passed Technical SEO CI #1812; the subsequent docs-only head `d18515c8bd785862354b7c2fed7119640047702b` passed CI #1813. Responsive browser QA remains pending.
- **#472 Draft** — BTS title / description CTR experiment. Its base is stale (`ed3681a96ffab3d49e9e78e89fdbd1e0cb7cde03`). Re-evaluate against fresh Search Console data and current main before rebasing; do not merge automatically.

## Recently merged
- #516 — localized luggage-storage options and Humetro locker fact corrections.
- #518 — large-family / group planning advice in EN / JA / zh-TW.
- #519 — Seomyeon and Millak winter-light event coverage and event radar.
- #522 — 15-day SNS audit and draft Gwangbok-ro artwork corrections; no approved/live post or publishing schedule was changed.
- #523 — report-only image/social-metadata audit.
- #524 — practical restaurant queue guidance in EN / JA / zh-TW.
- #525 — Huinnyeoul stairs, slopes, luggage and stroller access warning in EN / JA / zh-TW.
- #527 — optional lower-strain / older-family-member planning, late-arrival guidance and corrected 2026–27 New Year status in EN / JA / zh-TW.
- #531 — homepage and Haeundae imagery matched to the actual Busan places shown, with rights records.
- #532 — contextual Klook CTA on BTS guides and Agoda hotel-search CTA on Haeundae food guides, EN / JA / zh-TW.
- #533 — dedicated 2026–27 New Year guide and event radar updates.
- #534 — corrected homepage image-credit links and excluded Agoda CTA headings from guide TOCs.

## Current follow-up work
- #535 — correct all 18 area-specific Agoda CTA placements to disclose the Busan city-level search scope; Draft. The expanded CTA content/config passed CI #1812 and the subsequent docs-only head passed CI #1813; responsive mobile QA remains pending.
- #530 — owner-approved revenue-first direction. #532 implemented the primary BTS / Haeundae CTA placements; partner dashboard and completed-booking reporting remain owner-side follow-ups. #535 fixes a destination-scope wording issue.
- #528 — dedicated Busan New Year 2026–27 guide. PR #533 is merged; keep the issue open for responsive/mobile QA and later official timetable updates.
- #517 — localized metadata for expanded luggage-storage coverage.
- #520 / #521 — winter-events hub and localized winter-guide metadata.
- #474 — main branch protection / required-check enforcement; owner/admin verification required.
- #365 — historic sitemap / reciprocal hreflang warnings; recheck against current main before acting.

## Audience and editorial direction
- Primary audience remains independent international visitors planning their own Busan trip, with young adults and 20–40s travellers an important creative focus. Do not reposition the whole site as a senior-travel service.
- Taiwan Traditional Chinese is the first growth market, with English and Japanese reviewed in parallel. Prioritize local intent and natural language rather than direct translation.
- Follow the owner direction in #530: improve existing high-impression pages and contextual conversion paths before creating more URLs. Use one relevant booking CTA at a real decision point; do not force a CTA where no matching product exists.
- The BTS guide's Klook hanbok product is destination-matched to Gamcheon. The Haeundae food Agoda search uses Busan city ID 17172 without a Haeundae-only filter; CTA copy must state that clearly. The PNU food guide remains without an affiliate CTA until a matching bookable product is verified.
- Affiliate clicks are not bookings or revenue. Partner dashboard data is required to confirm completed bookings and commission.

## Image and homepage baseline
- Homepage photo credits and displayed-image links were corrected in merged PR #534.
- Last strict image baseline on PR #533: 49 images in use, 57 registered, 9 warnings, 0 strict errors. This is not a new image audit in this pass.
- Next image work should prioritize licensed, place-matched photography, responsive crops, and real browser QA. Do not use generated images as photographs of real Busan locations.

## Release, analytics and SNS controls
- Latest Render live deployment is verified through Render API. The public Render subdomain homepage and EN / JA / zh-TW New Year guide pages loaded in read-only browser inspection; the custom `go2busan.com` domain and its `version.txt` endpoint were not accessible to that inspection runtime. No deployment was initiated in this pass.
- No GA4 / Search Console query was run (separate daily operations automation owns it).
- No Instagram / Threads post, schedule, LIVE setting, token, consent or measurement configuration was changed.
- PR merge and production deployment are separate actions; do not merge or deploy without explicit project-owner approval.



## 2026-11-18 — zh-CN airport arrival content expansion

- Added `/zh-cn/guides/gimhae-airport-to-city/` to PR #540: original route schematic, airport light rail + Metro Line 2 guidance, airport limousine routes to Seomyeon/Bujeon and Haeundae/Gijang, taxi decision guidance, luggage and late-arrival checks.
- Linked the new guide from the zh-CN guide directory and first-trip guide; added the page to sitemap and static-build smoke checks.
- Operational facts checked against Gimhae Airport's current transport page and Busan City's January 5, 2026 limousine revision notice. The page states a 2026-11-18 fact-check date and warns that fares/timetables can change.
- No image is presented as a photograph of the airport; the route diagram is an original schematic and is explicitly labelled not to scale.
- Exact-head CI, page-level metadata/image audit, native-language review, mobile visual QA and mainland network reachability remain pending. PR #540 stays Draft; no merge or production deploy.

## Mainland China expansion — initiated 2026-11-18
- Owner direction: begin a mainland-China market pilot in Simplified Chinese, separate from Taiwan Traditional Chinese.
- Repository audit: no /zh-cn/ directory exists on the inspected main tree. Current localized roots are /ja/ and /zh-tw/, alongside English at /.
- The zh-TW homepage is explicitly Taiwan-facing and must not be copied mechanically or relabeled for mainland users.
- New market decision, backlog items and research brief are included in Draft PR #538: https://github.com/xkrrudfbs45-afk/busan-travel-guide/pull/538.
- Proposed initial scope: mainland access test, localized zh-CN homepage and 5–8 high-intent guides, Baidu platform readiness, Xiaohongshu draft calendar.
- Mainland-specific live network tests, Baidu account verification, sitemap submission and social account access have not been performed. Do not claim indexation or social reach.
- No hosting migration, ICP filing, DNS change, paid service activation, account creation or publication is authorized.

## 2026-11-29 21:39 KST — Wave17 K-Pet and food/culture research

- Verified main SHA: `d65a4cfb2215590241c82e7a2d9d861e958f1d7b`; PR #750 (Wave16) and PR #751 (airport bus route correction) are merged on current main.
- Draft PR #752: `food-culture-wave17-kpet-20261129`; adds K-Pet Fair Busan Season 2 (Dec 11–13) to EN/JA/zh-TW weekly pages and Wave17 research files (food candidates 95–101, culture verification supplement, report).
- Food candidates 95–101 are Michelin Bib Gourmand discovery leads only; all HOLD. Exact branch, current operation, menu/prices/hours, photo licensing and dedup against the reconstructed 44-row tracker remain unresolved. Original ~43 list remains unrecovered; 37 cards and 12 incorporated additions remain separate.
- 52nd Busan Art Exhibition (Invited Artists) is still HOLD: secondary/official-portal attributed listings corroborate dates, venue, free entry and hours, but the direct portal page could not be retrieved in this run.
- K-Pet schedule confirmed on organizer page; detailed entry and registration conditions from the registration partner. Foreign registration, overseas payment/ID support remain unconfirmed.
- No restaurant images, merge, production deployment, SNS posting/scheduling, bookings, ticket purchase, analytics or affiliate changes. PR #752 exact-head CI, browser QA (360/390/1280), custom-domain response and live deployed SHA are not verified.


## 2026-11-30 — Wave18 food & culture research (Draft PR)

- Draft branch `food-culture-wave18-20261130`: food candidates 102–111 from Busan's 2026 citizen-nominated pork-soup list (research-only; no public food cards). Candidate 106 (Sikbok) is refresh-only because it already exists on the 37-card page; candidate 108 is a different Yeongjin branch from the existing Nam-gu-cheong card.
- Original ~43 list remains unrecovered; 44-row tracker reconstruction, 37-card page, 12 incorporated additions and candidates 102–111 remain distinct. No journalist personal-visit or newspaper-endorsement wording.
- Culture research for Dec 7–14: 22-row verification CSV. 52nd Busan Art Exhibition (Invited Artists) and 22nd International Comprehensive Art Exhibition remain HOLD pending direct organizer/venue confirmation.
- Draft updates to EN/JA/zh-TW `this-week-in-busan`: window through Dec 14; Dec 11 Busan MoCA reopening and Little Singers of Paris; Dec 13 final day of The Gardens of Joseon; Monday Dec 14 closure note. No new URL.
- No restaurant photos or event posters reused; photo rights remain unverified. Draft PR only; no merge, production deployment, external posting, ticket purchase, bookings, analytics or affiliate/account changes.
- PR #752 (Wave17) is now merged; exact-head run #2770 passed. Its merged status and CI result were checked in this pass.
- Browser QA (360/390/1280), custom-domain/live SHA and full image layout QA remain pending for Wave18.


## 2026-12-02 — Wave31 source audit and three-language guidebook context

- Added official-source audit and eight-row Gijang cross-check for the 2026 Busan Taste guidebook to Draft PR #826. Seven names map to candidates 192–198; 탐복 본점 remains existing candidate 80.
- Official Busan City release confirms 146 restaurants in Korean/English/Chinese/Japanese and describes chef, producer, food-alley, local-food and QR-menu context. Full guide PDF download payload was not parsed; individual restaurant names are only secondary corroboration.
- Added a guidebook discovery callout to existing EN /guides/busan-neighborhood-food-guide/, JA /ja/guides/local-food-by-neighborhood/ and zh-TW /zh-tw/guides/local-food-by-neighborhood/; updated their search-index summaries/tags. No new URL or image.
- Photo rights remain uncleared; all eight Gijang candidates remain HOLD. Do not present guidebook inclusion as proof of current operation, menu, price or opening hours.
- PR #826 latest recorded head before this status append: 43d1ca707f67d8cc6364f61b54cc40ac2c8f9c2a; exact-head run #2959 was queued/in progress. Recheck the new head and CI after this commit.
- PR #828 overlaps the JA page; merge coordination is recorded in both PR descriptions.
- Main / latest Render live deploy SHA: 3fdfc126170f1b5a0b1bb0e81fcd2a4fdd2f96dc; Render auto-deploy is off. PR #826 remains Draft and has not been merged or deployed.

## 2026-12-15 — LINE Pay Taiwan on Lines 1–4 and Jagalchi closure days (Draft PR)

- Confirmed on the operator's own notice (humetro board 2612E6PBA0, 2026-12-03, page loaded 2026-12-15) and cross-checked with Yonhap and Newsis: from 3 December 2026 Busan Transportation Corporation accepts LINE Pay Taiwan at single-journey ticket machines at **all stations on Lines 1–4**, first in Korea. Mobile-ticket purchase inside the LINE Pay Taiwan app is a July 2027 target, not live.
- The November 18 Busan City notice on overseas-issued Visa/Mastercard/JCB (Dongmae–Dadaepo Beach on Line 1 and all of Line 4 not yet enabled) is unchanged: no later notice confirms that card rollout, so EN/JA/zh-TW transit guides now separate the two announcements instead of implying the whole network is card-ready or card-blocked.
- Jagalchi Market regular closure is now stated from the operator (Busan Infrastructure Corporation facility page, read 2026-12-15): 1st, 3rd and 5th Tuesday for the seafood market and the sashimi-centre/dried-fish sections, with closure dates through February 2027 listed. KTO's 1st/3rd listing is kept as a note, not as a "sources disagree" hedge.
- Sitemap: hand-written `<lastmod>` raised to 2026-12-15 for the three transit URLs and to 2026-12-14 for the three winter-lights URLs, which already showed "UPDATED DECEMBER 14, 2026".
- Merge gate run locally on the branch head: build-static, public-quality, seo-audit, sitemap-hreflang (3 known WARNs for the noindex `busan-december-winter-events` merge stubs), outbound-link-image, homepage-food-image, image-credit --strict, analytics-navigation, build-social-calendar --check, social-content (+self-test), language-switch, guide-directory-hreflang, the four inject --checks, enhance-images/enhance-social-meta --checks and the first-trip checklist test all pass. Rendered-layout (Playwright) is CI-only and was not run locally.
- No merge, no deployment, no SNS change.


## 2026-12-26 13:34 KST — Dongnae food content: Seokjeong Galbi

- Rechecked the canonical neighborhood-food guide set before editing: EN `guides/busan-neighborhood-food-guide/`, JA `ja/guides/local-food-by-neighborhood/`, zh-TW `zh-tw/guides/local-food-by-neighborhood/`. No new URL is proposed.
- Visit Busan Korean and English official listings for **석정갈비 (Sukjung Galbi)** agree on address, phone, menu prices, hours and Tuesday closure: 72 Jungang-daero 1367beon-gil, Dongnae-gu; 051-555-7021; unseasoned ribs 130g ₩11,000; seasoned ribs 180g ₩11,000; 16:00–23:00; closed Tuesday. The listing describes 300-hour low-temperature aging, 15mm cuts and 4mm scoring. Checked 2026-12-26.
- Editorial status: cross-checked official tourism listing; not personally visited; not directly operator-confirmed on the day. Treat hours/prices as listing snapshots and ask readers to call before a special trip. No Visit Busan photo reused; commercial image rights not established.
- Prepared a focused EN/JA/zh-TW update to the existing Dongnae section, with Korean business name preserved and no new image assets or URL. Local build, SEO/mobile audits and CI have not yet been run in this GitHub-only pass.
- PR #986 merged 2026-12-26 02:52:56Z (merge commit `b4e2a157470f086a731534db821e812d38a98efe`); PR #987 merged 02:53:13Z; PR #988 closed without merge. PR #946 remains open/draft documentation-only. Production deployment for #986/#987 has not been verified against live `version.txt`.
