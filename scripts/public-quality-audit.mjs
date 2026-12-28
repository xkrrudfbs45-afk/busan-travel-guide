#!/usr/bin/env node
// Audits the BUILT site (public/) after scripts/enhance-public.mjs: what visitors and crawlers get.
// Usage: node scripts/public-quality-audit.mjs [publicDir=public]
import { readFileSync, readdirSync, statSync, existsSync } from "node:fs";
import { join, relative } from "node:path";
const PUB = process.argv[2] || "public";
const f = [];
function walk(dir, out = []) { for (const n of readdirSync(dir)) { const p = join(dir, n); if (statSync(p).isDirectory()) walk(p, out); else if (n.endsWith(".html") && !n.startsWith("google")) out.push(p); } return out; }
const pages = walk(PUB);
for (const file of pages) {
  const rel = relative(PUB, file).replace(/\\/g, "/");
  const h = readFileSync(file, "utf8");
  const noindex = /<meta[^>]+name="robots"[^>]+noindex/i.test(h);
  for (const m of h.matchAll(/<script type="application\/ld\+json">([\s\S]*?)<\/script>/g)) {
    let d; try { d = JSON.parse(m[1]); } catch { f.push(`${rel}: invalid JSON-LD`); continue; }
    for (const k of ["datePublished", "dateModified"]) if (d && d[k] && !/^\d{4}-\d{2}-\d{2}/.test(d[k])) f.push(`${rel}: bad ${k} ${d[k]}`);
    if (d && d.datePublished && d.dateModified && d.dateModified < d.datePublished) f.push(`${rel}: dateModified before datePublished`);
    // BreadcrumbList item URLs must be absolute (Search Console flagged relative items as an invalid URL in 'item').
    for (const node of (d && d["@graph"] ? d["@graph"] : [d])) {
      if (!node || node["@type"] !== "BreadcrumbList") continue;
      for (const it of node.itemListElement || []) {
        const v = it && it.item; const url = typeof v === "string" ? v : v && v["@id"];
        if (typeof url !== "string" || !/^https:\/\/go2busan\.com\//.test(url)) f.push(`${rel}: BreadcrumbList item is not an absolute go2busan.com URL (${url})`);
      }
    }
  }
  if (!/name="theme-color"/.test(h)) f.push(`${rel}: missing theme-color`);
  if (!/name="google-adsense-account" content="ca-pub-6014933023248071"/.test(h)) f.push(`${rel}: missing google-adsense-account meta`);
  // One language switcher per page: a repeated pill label (two 日本語, two 繁體中文…) means the page
  // kept its old inline pill container next to the template block, which is what shipped on 107
  // pages after PR #923. Belt-and-braces for scripts/enhance-nav-footer.mjs.
  const header = (h.match(/<header class="site-header">[\s\S]*?<\/header>/) || [""])[0];
  const pills = [...header.matchAll(/<a class="language-pill"[^>]*>([^<]*)<\/a>/g)].map((m) => m[1].trim());
  const repeated = [...new Set(pills.filter((label, i) => pills.indexOf(label) !== i))];
  if (repeated.length) f.push(`${rel}: language switcher repeats ${repeated.join(", ")}`);
  if (!h.includes('rel="manifest"') || !h.includes("/assets/js/offline.js")) f.push(`${rel}: missing offline support (manifest/offline.js)`);
  const main = h.indexOf("<main");
  if (main !== -1) {
    const body = h.slice(main), h2 = body.indexOf("<h2");
    const first = [...body.matchAll(/<img\b[^>]*>/g)].find((m) => !/go2busan-(mark|logo)/.test(m[0]));
    if (first && (h2 === -1 || first.index < h2) && /loading="lazy"/.test(first[0])) f.push(`${rel}: first-screen image is lazy`);
  }
  if (!noindex && /<meta property="og:title"/.test(h)) {
    const og = (h.match(/<meta property="og:image" content="([^"]+)"/) || [])[1];
    if (!og) f.push(`${rel}: missing og:image`);
    else if (og.startsWith("https://go2busan.com/") && !existsSync(join(PUB, og.replace("https://go2busan.com/", "").split("?")[0]))) f.push(`${rel}: og:image file not in build (${og})`);
    if (!/name="twitter:card"/.test(h)) f.push(`${rel}: missing twitter:card`);
    if (!/name="twitter:image"/.test(h)) f.push(`${rel}: missing twitter:image`);
  }
  if (/^(ja|zh-tw)\/guides\/[^/]+\/index\.html$/.test(rel) && h.includes('class="breadcrumbs"') && !h.includes("BreadcrumbList")) f.push(`${rel}: breadcrumb without BreadcrumbList`);
  // Reader feedback box (scripts/enhance-reader-feedback.mjs): every indexable EN/JA/zh-TW guide carries exactly one
  // mailto box to the public contact address at the end of <main>.
  if (/^(?:(?:ja|zh-tw)\/)?guides\/[^/]+\/index\.html$/.test(rel) && !noindex) {
    const boxes = h.split('data-reader-feedback=').length - 1;
    if (boxes !== 1 || !/<section class="shell reader-feedback"[^>]*>[\s\S]*?href="mailto:go2busan\.travel@gmail\.com\?subject=/.test(h)) f.push(`${rel}: missing or duplicate reader feedback mailto box`);
  }
}
for (const need of ["sw.js", "manifest.webmanifest", "offline.html", "assets/js/offline.js", "ads.txt"]) if (!existsSync(join(PUB, need))) f.push(`missing ${need} in build`);
if (existsSync(join(PUB, "ads.txt")) && !readFileSync(join(PUB, "ads.txt"), "utf8").includes("google.com, pub-6014933023248071, DIRECT, f08c47fec0942fa0")) f.push("ads.txt: missing Google AdSense line");
try { JSON.parse(readFileSync(join(PUB, "manifest.webmanifest"), "utf8")); } catch { f.push("manifest.webmanifest is not valid JSON"); }
const sm = readFileSync(join(PUB, "sitemap.xml"), "utf8");
if (!/^<\?xml/.test(sm.trim()) || !sm.includes("</urlset>")) f.push("sitemap.xml: not a urlset");
for (const m of sm.matchAll(/<lastmod>([^<]*)<\/lastmod>/g)) if (!/^\d{4}-\d{2}-\d{2}$/.test(m[1])) f.push(`sitemap.xml: bad lastmod ${m[1]}`);
for (const u of sm.match(/<url>[\s\S]*?<\/url>/g) || []) if ((u.match(/<lastmod>/g) || []).length > 1) f.push(`sitemap.xml: more than one <lastmod> in ${(u.match(/<loc>([^<]*)<\/loc>/) || [])[1]}`);
console.log(`Built pages checked: ${pages.length}`);
console.log(`Findings: ${f.length}`);
for (const x of f) console.log(`[ERROR] ${x}`);
process.exit(f.length ? 1 : 0);
