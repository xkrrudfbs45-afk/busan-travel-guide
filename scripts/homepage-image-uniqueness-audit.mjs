#!/usr/bin/env node
// Homepage image uniqueness audit (static, no browser needed).
// Fails when the same underlying photo repeats anywhere on the EN / JA / zh-TW homepage
// (hero, Editor's Picks, experience cards, seasonal events, neighborhood grid, Busan Now band,
// guide cards). zh-CN is reported as WARN only while its homepage is still a pilot.
//
// Registered in .github/workflows/seo-audit.yml and the growth scan / growth-ops audit list.
//
// Usage: node scripts/homepage-image-uniqueness-audit.mjs [publicDir=public]
import fs from "node:fs";
import path from "node:path";

const PUB = path.resolve(process.argv[2] || "public");
const IGNORE = new Set(["go2busan-logo.svg", "go2busan-mark.svg"]);
const PAGES = [
  { url: "/", file: "index.html", strict: true },
  { url: "/ja/", file: "ja/index.html", strict: true },
  { url: "/zh-tw/", file: "zh-tw/index.html", strict: true },
  { url: "/zh-cn/", file: "zh-cn/index.html", strict: false },
];

const decode = (s) => { try { return decodeURIComponent(s); } catch { return s; } };
export function canonicalImage(url) {
  const u = url.trim();
  let m = u.match(/Special:FilePath\/([^?&#]+)/);
  if (m) return { key: "file:" + decode(m[1]).replace(/_/g, " ").toLowerCase(), url: u };
  m = u.match(/\/wikipedia\/commons\/thumb\/[0-9a-f]\/[0-9a-f]{2}\/([^/]+)\//);
  if (m) return { key: "file:" + decode(m[1]).replace(/_/g, " ").toLowerCase(), url: u };
  m = u.match(/\/wikipedia\/commons\/[0-9a-f]\/[0-9a-f]{2}\/([^?#]+)/);
  if (m) return { key: "file:" + decode(m[1]).replace(/_/g, " ").toLowerCase(), url: u };
  const base = decode(u.split(/[?#]/)[0].split("/").pop() || "");
  return { key: "file:" + base.toLowerCase(), url: u };
}

function cssRules(cssText, order, map) {
  // Strip comments, then read flat "selector { declarations }" blocks (media queries are flattened: all rules count).
  const clean = cssText.replace(/\/\*[\s\S]*?\*\//g, "");
  for (const m of clean.matchAll(/([^{}]+)\{([^{}]*)\}/g)) {
    const selector = m[1];
    const body = m[2];
    const urlMatch = body.match(/background-image\s*:\s*[^;]*?url\(\s*["']?([^"')]+)["']?\s*\)/i) || body.match(/background\s*:\s*[^;]*?url\(\s*["']?([^"')]+)["']?\s*\)/i);
    if (!urlMatch) continue;
    const url = urlMatch[1];
    for (const cls of selector.matchAll(/\.([A-Za-z0-9_-]+)/g)) {
      map.set(cls[1], { url, order: order.n++ });
    }
  }
}

function buildClassMap(pageDir) {
  const html = fs.readFileSync(path.join(pageDir, "index.html"), "utf8");
  const links = [...html.matchAll(/<link[^>]+rel="stylesheet"[^>]+href="([^"]+\.css[^"]*)"/g)].map((m) => m[1]);
  const map = new Map();
  const order = { n: 0 };
  for (const href of links) {
    const local = href.split("?")[0].replace(/^\//, "");
    const f = path.join(PUB, local);
    if (!fs.existsSync(f)) continue;
    cssRules(fs.readFileSync(f, "utf8"), order, map);
  }
  return { html, map };
}

const cardTitle = (html, idx) => {
  const open = Math.max(html.lastIndexOf("<a ", idx), html.lastIndexOf("<article", idx));
  if (open >= 0) {
    const tail = html.slice(open);
    const endA = tail.indexOf("</a>"), endArt = tail.indexOf("</article>");
    const close = endA >= 0 && (endArt < 0 || endA < endArt) ? endA : endArt;
    const block = close > 0 ? tail.slice(0, close) : tail.slice(0, 600);
    const h = block.match(/<(?:h3|strong)[^>]*>([^<]{2,80})</);
    if (h) return h[1].trim();
  }
  // Non-link blocks (e.g. the Busan Now band): use the section heading.
  const sec = html.lastIndexOf("<section", idx);
  if (sec >= 0) {
    const h2 = html.slice(sec, idx).match(/<h2[^>]*>([\s\S]{2,120}?)<\/h2>/);
    if (h2) return h2[1].replace(/<[^>]+>/g, "").trim();
  }
  return "";
};

function scanPage(page) {
  const file = path.join(PUB, page.file);
  if (!fs.existsSync(file)) return { missing: true };
  const dir = path.dirname(file);
  const { html, map } = buildClassMap(dir);
  const slots = [];
  // Walk tags in document order.
  for (const tag of html.matchAll(/<(img|a|div|section|span|article)\b[^>]*>/gi)) {
    const t = tag[0];
    const idx = tag.index;
    // <img src>
    const src = t.match(/\bsrc="([^"]+)"/i)?.[1];
    if (tag[1].toLowerCase() === "img" && src) { slots.push({ url: src, idx, via: "img" }); continue; }
    // inline --pick-image
    const pick = t.match(/--pick-image\s*:\s*url\(\s*['"]?([^'")]+)['"]?\s*\)/i)?.[1];
    if (pick) { slots.push({ url: pick, idx, via: "inline-css" }); continue; }
    // class-driven background-image
    const cls = t.match(/\bclass="([^"]+)"/)?.[1]?.split(/\s+/).filter(Boolean) || [];
    for (const c of cls) {
      const r = map.get(c);
      if (!r) continue;
      // Skip generic wrapper classes that merely repeat a card's inner image class.
      if (/^(trend-image|seasonal-event-photo|home-hero-backdrop|showcase-pick)$/.test(c)) { slots.push({ url: r.url, idx, via: "css:" + c }); break; }
      if (/^(trend-|seasonal-event-)/.test(c) || c === "home-hero-backdrop") { slots.push({ url: r.url, idx, via: "css:" + c }); break; }
    }
  }
  const items = slots.map((s) => ({ ...s, ...canonicalImage(s.url), title: cardTitle(html, s.idx) }))
    .filter((s) => !IGNORE.has(s.key.replace(/^file:/, "")));
  const counts = new Map();
  for (const it of items) {
    const a = counts.get(it.key) || []; a.push(it); counts.set(it.key, a);
  }
  return { missing: false, total: items.length, distinct: counts.size, counts, items };
}

let errors = 0, warnings = 0;
for (const page of PAGES) {
  const res = scanPage(page);
  if (res.missing) {
    if (page.strict) { console.error(`ERROR ${page.url}: homepage missing from build`); errors++; }
    else console.log(`SKIP ${page.url}: not in build`);
    continue;
  }
  const dups = [...res.counts.entries()].filter(([, a]) => a.length > 1);
  console.log(`${page.strict ? "CHECK" : "WARN-ONLY"} ${page.url}: ${res.total} image slots, ${res.distinct} distinct`);
  for (const [key, arr] of dups.sort((a, b) => b[1].length - a[1].length)) {
    const line = `  ${arr.length}x ${key.replace(/^file:/, "")} -> ${arr.map((x) => `[${x.via}] ${x.title || "(no title)"}`).join(" | ")}`;
    if (page.strict) { console.error("  ERROR duplicate " + line); errors++; }
    else { console.log("  WARN duplicate " + line); warnings++; }
  }
}
console.log(`homepage-image-uniqueness-audit: ${errors} errors, ${warnings} warnings`);
process.exit(errors ? 1 : 0);
