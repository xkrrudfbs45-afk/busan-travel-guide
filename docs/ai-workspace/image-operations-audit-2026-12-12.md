# Go2Busan Image Operations Audit — 2026-12-12

## Scope and limitation
Read-only inspection of the main-branch HTML for `index.html`, `ja/index.html`, and `zh-tw/index.html`, plus `IMAGE_STANDARDS.md`. This is a static-source audit only. It did not download image bytes, inspect browser-rendered crops, measure LCP/CLS, or verify third-party license records at the individual asset level. Do not treat those items as passed.

## Findings

### 1. Intrinsic dimensions are missing on some content images
- EN homepage: 9 `img` elements; 4 non-logo content images lack explicit `width` and/or `height` attributes. One is the Gwangalli night image; several card images use fixed CSS height, so their layout-shift impact must be evaluated rather than assumed.
- JA homepage: 5 `img` elements; the Gwangalli beach/bridge content image lacks explicit intrinsic dimensions (logo excluded).
- zh-TW homepage: 5 `img` elements; the corresponding Gwangalli beach/bridge content image lacks explicit intrinsic dimensions (logo excluded).

Recommendation: resolve each exact source image and intrinsic aspect ratio first, then add accurate width/height attributes or an explicit aspect-ratio reservation. Do not guess dimensions. Verify 320/360/390px and desktop crops before changing object-position or crop rules.

### 2. LCP priority needs browser measurement
- No homepage `img` has `fetchpriority="high"` in the inspected HTML.
- This does not prove the LCP image is misprioritized: the hero may be implemented separately and no browser trace was available.
Recommendation: run a real mobile Lighthouse/Web Vitals trace for EN, JA and zh-TW. Add high priority only to the confirmed LCP resource; keep below-fold images lazy.

### 3. Alt and social metadata
- No missing or empty `alt` attributes were found among the inspected homepage image elements.
- Each language homepage has `og:image` and an `og:image:alt` value.
- `twitter:image` is present; a separate `twitter:image:alt` was not found. Treat this as a metadata enhancement candidate, not a confirmed rendering defect.

### 4. Lazy loading
- EN: 6/9 images use `loading="lazy"`.
- JA: 3/5 images use `loading="lazy"`.
- zh-TW: 3/5 images use `loading="lazy"`.
The source markup does not establish whether every lazy-loaded image is below the fold. Confirm placement in the rendered page before changing loading attributes.

### 5. URL, crop, size and licensing verification remains open
- Actual HTTP response/content-type and image-byte download were not verified.
- Mobile crop, image dimensions in delivered bytes, responsive source selection, LCP/CLS and duplicate-byte/oversize checks were not run.
- The inspected HTML includes visible image credits, but this audit did not re-open each asset's license record or prove that the displayed subject matches every page claim.

## Required follow-up
1. Download/check each distinct homepage image URL and record status, content type, byte size and intrinsic dimensions.
2. Capture 320px, 360px, 390px and desktop screenshots for EN, JA and zh-TW; record crop and overflow findings.
3. Measure LCP/CLS with a browser trace; identify the actual LCP element before setting fetch priority.
4. Correct only verified intrinsic dimensions and crop behavior; preserve accurate alt text and visible license credits.
5. Recheck all affected image subjects against the page topic and each source's commercial/reuse license.

## Change safety
This PR contains an audit report only. No HTML, image URL, asset, alt text, license credit, schedule, production deployment or external post was changed. No PR merge or deployment is requested by this audit.
