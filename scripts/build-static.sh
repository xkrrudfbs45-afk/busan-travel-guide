#!/bin/sh
# Build only the public website into Render's publish directory.
# Internal planning documents and repository metadata are intentionally excluded.
set -eu

ROOT=$(CDPATH= cd -- "$(dirname -- "$0")/.." && pwd)
cd "$ROOT"

# Every sitemap guide page must be searchable, and a page that prints a newer update date must
# not claim an older <lastmod>. Both checks also run in CI through this script.
if command -v python3 >/dev/null 2>&1; then
  python3 scripts/search_index_coverage.py
  python3 scripts/sitemap_lastmod.py
fi

rm -rf public
mkdir -p public

# Copy only known public website paths. Do not publish the repository root.
for dir in assets guides ja zh-tw zh-cn ko; do
  if [ ! -d "$dir" ]; then
    echo "Required public directory missing: $dir" >&2
    exit 1
  fi
  cp -R "$dir" public/
done

for file in 404.html about.html ads.txt partner.html disclosure.html editorial-policy.html favicon.svg googlec9cefb1fa4149979.html a758829879725e06ae68f58149b9355b.txt index.html privacy.html robots.txt sitemap.xml manifest.webmanifest offline.html sw.js; do
  if [ ! -f "$file" ]; then
    echo "Required public file missing: $file" >&2
    exit 1
  fi
  cp "$file" public/
done

# Fail the build if internal material ever enters the publish directory.
for path in public/docs public/marketing public/render.yaml public/README.md; do
  if [ -e "$path" ]; then
    echo "Unexpected internal file in publish directory: $path" >&2
    exit 1
  fi
done

# Smoke-check the primary entry points and shared assets before deployment.
for path in public/index.html public/ja/index.html public/zh-tw/index.html public/zh-cn/index.html public/zh-cn/guides/index.html public/zh-cn/guides/first-trip/index.html public/zh-cn/guides/gimhae-airport-to-city/index.html public/zh-cn/guides/where-to-stay-busan/index.html public/zh-cn/guides/local-food-by-neighborhood/index.html public/ko/index.html public/ko/guides/index.html public/ko/guides/busan-map/index.html public/sitemap.xml public/ads.txt public/assets/styles.css public/assets/js/analytics.js; do
  if [ ! -f "$path" ]; then
    echo "Required built file missing: $path" >&2
    exit 1
  fi
done

# Fill share-preview, image-loading, breadcrumb and sitemap gaps in the deployed copy.
node scripts/enhance-public.mjs public
node scripts/enhance-public-extras.mjs public
# Data-driven zh-TW affiliate CTAs (content/affiliate/zh-tw-cta.json); runs before UX so TOC/skip rules apply.
node scripts/inject-affiliate-cta.mjs public
# Data-driven airport transfer comparison for Haeundae and Seomyeon pages (EN / JA / zh-TW).
node scripts/inject-transfer-compare.mjs public
# Data-driven Agoda hotel search CTAs for EN / JA / zh-TW accommodation decision pages.
node scripts/inject-agoda-cta.mjs public
# Data-driven "Open in Google Maps" buttons for places a guide names (content/maps/place-map-links.json).
node scripts/inject-place-maps.mjs public
# Data-driven cover photos + cover image loading priority (content/images/cover-photos.json, docs/IMAGE_QUALITY_STANDARD.md).
node scripts/enhance-images.mjs public
# Complete share-preview tags (twitter:title/description/image:alt, localized og:image:alt, image size) after covers are set.
node scripts/enhance-social-meta.mjs public
node scripts/enhance-public-ux.mjs public
# Quiet reader question / spot tip box (mailto) at the bottom of every EN/JA/zh-TW guide.
node scripts/enhance-reader-feedback.mjs public
# One header navigation, one language switcher and one footer link row per locale (audit PR D).
node scripts/enhance-nav-footer.mjs public

# Optional: add the referrer-restricted Google Maps Embed key from the environment.
node scripts/inject-maps-key.mjs public

# Publish the deployed commit so the deploy workflow can confirm what is live.
printf '%s\n' "${RENDER_GIT_COMMIT:-$(git rev-parse HEAD 2>/dev/null || echo unknown)}" > public/version.txt

echo "Public static build ready: internal docs excluded; EN/JA/zh-TW/zh-CN entry points, airport guide and accommodation guide verified."
