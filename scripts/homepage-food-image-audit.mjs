import fs from "node:fs";
import { spawnSync } from "node:child_process";

const home = fs.readFileSync("index.html", "utf8");
const css = fs.readFileSync("assets/styles.css", "utf8");

const stylesheet = home.match(/<link rel="stylesheet" href="([^"]*styles\.css[^"]*)"/)?.[1] ?? "";
if (!/[?&]v=[^&]+/.test(stylesheet)) {
  throw new Error("Homepage stylesheet needs a version query so image fixes are not hidden by stale CSS cache.");
}

// These are distinct editorial food/history articles shown together on the homepage.
// If a card is added here, it must have its own topic-specific image class and URL.
const foodGuidePaths = [
  "/guides/busan-local-food-guide/",
  "/guides/busan-neighborhood-food-guide/",
  "/guides/pusan-national-university-food-guide/",
  "/guides/beomil-dong-nakgopsae/",
  "/guides/busan-food-stories/",
  "/guides/busan-milmyeon-history/",
  "/guides/busan-eomuk-history/",
  "/guides/geumjeongsanseong-makgeolli/",
  "/guides/geumjeongsanseong-village-food/",
  "/guides/beomeosa-food-guide/"
];

const cards = [];
for (const path of foodGuidePaths) {
  // Match a complete anchor by its exact href. A page-wide lookahead can
  // accidentally associate a later image with the wrong card after markup changes.
  const anchors = [...home.matchAll(/<a\b[^>]*href="([^"]+)"[^>]*>([\s\S]*?)<\/a>/g)];
  const anchor = anchors.find(([, href, inner]) => href === path && /<div class="trend-image /.test(inner));
  if (!anchor) throw new Error("Homepage food guide card missing: " + path);
  const imageMatch = anchor[2].match(/<div class="trend-image ([^"]+)"/);
  if (!imageMatch) throw new Error("Homepage food guide card has no image class: " + path);
  const classes = imageMatch[1].split(/\s+/).filter(name => name.startsWith("trend-"));
  const imageUrls = [];
  for (const className of classes) {
    const selector = new RegExp(String.raw`\.${className}\s*\{[^}]*background-image\s*:\s*url\(["']?([^"')]+)`, "gs");
    const cssMatches = [...css.matchAll(selector)];
    if (cssMatches.length) imageUrls.push(cssMatches[cssMatches.length - 1][1]);
  }
  if (imageUrls.length === 0) throw new Error("No CSS background image found for " + path + " (" + classes.join(", ") + ")");
  const uniqueUrls = [...new Set(imageUrls)];
  if (uniqueUrls.length !== 1) throw new Error("Ambiguous image mapping for " + path + ": " + uniqueUrls.join(", "));
  cards.push({ path, className: classes.join(" "), url: uniqueUrls[0] });
}

const seen = new Map();
const duplicates = [];
for (const card of cards) {
  const prior = seen.get(card.url);
  if (prior) duplicates.push(prior + " and " + card.path + " share " + card.url);
  else seen.set(card.url, card.path);
}
if (duplicates.length) {
  console.error("Homepage food-card image reuse detected:\\n- " + duplicates.join("\\n- "));
  process.exit(1);
}
console.log("Homepage food-card image audit passed: " + cards.length + " cards, " + seen.size + " distinct image URLs.");

// Recurrence guard: homepage-wide image uniqueness audit (EN/JA/zh-TW, 0 duplicate photos).
// Runs from this already-registered audit step so .github/workflows/seo-audit.yml and the growth-ops
// scan enforce it even before the standalone step is added to the workflow YAML (the GitHub App token
// used for PR pushes cannot edit .github/workflows without the workflows permission).
const uniqueness = spawnSync(process.execPath, ["scripts/homepage-image-uniqueness-audit.mjs", "public"], { stdio: "inherit" });
if (uniqueness.error) {
  console.error("homepage-image-uniqueness-audit could not run:", uniqueness.error.message);
  process.exit(1);
}
process.exit(uniqueness.status ?? 1);
