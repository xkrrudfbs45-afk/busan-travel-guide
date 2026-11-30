#!/usr/bin/env node
// Rendered-layout audit for key pages (needs Playwright + Chromium).
// Catches problems the static HTML audits cannot see:
//   1. Visible text covered by another element (e.g. a banner hidden under the header or a card row)
//   2. Horizontal overflow at phone widths
//   3. JavaScript errors thrown while the page loads
// Usage: node scripts/visual-overlap-audit.mjs [publicDir=public]
import http from "node:http";
import fs from "node:fs";
import path from "node:path";
import { createRequire } from "node:module";
let chromium;
try { ({ chromium } = await import("playwright")); } catch { ({ chromium } = createRequire(import.meta.url)("playwright")); }

const PUB = path.resolve(process.argv[2] || "public");
const PAGES = [
  "/", "/ja/", "/zh-tw/", "/zh-cn/",
  "/guides/", "/ja/guides/", "/zh-tw/guides/",
  "/guides/gwangalli-drone-show-viewing-tips/", "/zh-tw/guides/gwangalli-drone-show-viewing-tips/",
  "/guides/busan-winter-lights-christmas-2026/", "/ja/guides/busan-winter-lights-christmas-2026/",
  "/guides/busan-three-days/", "/guides/bts-in-busan/", "/guides/gimhae-airport-to-haeundae/",
  "/zh-tw/guides/bukangi-busan-north-port-shark/", "/guides/this-week-in-busan/", "/guides/hamilton-busan-winter-shows-2026/",
];
const VIEWPORTS = [[1280, 900], [390, 844], [360, 780]];
const TYPES = { ".html": "text/html", ".css": "text/css", ".js": "text/javascript", ".svg": "image/svg+xml", ".json": "application/json", ".png": "image/png", ".jpg": "image/jpeg", ".webp": "image/webp", ".xml": "application/xml" };

const server = http.createServer((req, res) => {
  let p = decodeURIComponent(req.url.split("?")[0]);
  let f = path.join(PUB, p);
  if (!f.startsWith(PUB)) { res.statusCode = 403; return res.end(); }
  if (fs.existsSync(f) && fs.statSync(f).isDirectory()) f = path.join(f, "index.html");
  if (!fs.existsSync(f)) { res.statusCode = 404; return res.end(); }
  res.setHeader("content-type", TYPES[path.extname(f)] || "application/octet-stream");
  res.end(fs.readFileSync(f));
});

const problems = [];
await new Promise((r) => server.listen(0, r));
const base = `http://127.0.0.1:${server.address().port}`;
const browser = await chromium.launch();
try {
  for (const [w, h] of VIEWPORTS) {
    const ctx = await browser.newContext({ viewport: { width: w, height: h } });
    // Block third-party requests so the audit is fast and deterministic.
    await ctx.route(/^https?:\/\/(?!127\.0\.0\.1)/, (route) => route.abort());
    for (const url of PAGES) {
      if (!fs.existsSync(path.join(PUB, url, "index.html"))) { problems.push(`${url}: page missing in build`); continue; }
      const page = await ctx.newPage();
      const errors = [];
      page.on("pageerror", (e) => errors.push(e.message));
      await page.goto(base + url, { waitUntil: "load" });
      await page.waitForTimeout(300);
      const result = await page.evaluate(() => {
        // Ignore floating UI that legitimately sits on top (cookie/analytics notices, bottom nav, sticky bars).
        for (const el of document.querySelectorAll("body *")) {
          const cs = getComputedStyle(el);
          if (cs.position === "fixed") el.style.setProperty("display", "none", "important");
        }
        const out = { overflow: document.documentElement.scrollWidth - window.innerWidth, covered: [] };
        const header = document.querySelector(".site-header");
        const headerBox = header ? header.getBoundingClientRect() : null;
        const limit = Math.min(document.documentElement.scrollHeight, 3000);
        const seen = new Set();
        for (const el of document.querySelectorAll("main h1, main h2, main h3, main p, main strong, main a, main li, body > aside, body > section, main > aside")) {
          if (header && header.contains(el)) continue;
          const r = el.getBoundingClientRect();
          if (!r.width || !r.height || r.top + window.scrollY > limit) continue;
          if (getComputedStyle(el).visibility === "hidden") continue;
          const text = (el.innerText || "").trim();
          if (!text) continue;
          // Text overlapping a non-sticky header box is a layout bug (the 11/30 ribbon issue).
          if (headerBox && getComputedStyle(header).position !== "sticky" && r.top < headerBox.bottom - 2 && r.bottom > headerBox.top + 2 && r.left < headerBox.right && r.right > headerBox.left) {
            out.covered.push("under header: " + text.slice(0, 60));
            continue;
          }
          window.scrollTo(0, Math.max(0, r.top + window.scrollY - 100));
          const rr = el.getBoundingClientRect();
          const x = rr.left + Math.min(rr.width / 2, 40), y = rr.top + Math.min(rr.height / 2, 12);
          if (x < 0 || y < 0 || x > window.innerWidth || y > window.innerHeight) continue;
          const top = document.elementFromPoint(x, y);
          if (top && !el.contains(top) && !top.contains(el)) {
            const key = text.slice(0, 40);
            if (!seen.has(key)) { seen.add(key); out.covered.push(`covered by .${(top.className || top.tagName).toString().split(" ")[0]}: ${text.slice(0, 60)}`); }
          }
        }
        return out;
      });
      if (result.overflow > 1) problems.push(`${url} @${w}px: horizontal overflow ${result.overflow}px`);
      for (const c of result.covered.slice(0, 5)) problems.push(`${url} @${w}px: ${c}`);
      for (const e of errors) problems.push(`${url} @${w}px: JS error: ${e.slice(0, 120)}`);
      await page.close();
    }
    await ctx.close();
  }
} finally {
  await browser.close();
  server.close();
}
for (const p of problems) console.log("ERROR " + p);
console.log(`visual-overlap-audit: ${PAGES.length} pages x ${VIEWPORTS.length} widths, ${problems.length} problems`);
process.exit(problems.length ? 1 : 0);
