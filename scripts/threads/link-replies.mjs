#!/usr/bin/env node
// Adds a "first reply with a guide link" to selected posts in schedule.json.
// Only posts whose copy clearly matches an existing localized guide get a link; JP links go to /ja/ pages,
// US links to English pages. No English fallback for Japanese posts. Post copy itself is not changed.
//
// Usage: node scripts/threads/link-replies.mjs            # apply mapping to schedule.json
//        node scripts/threads/link-replies.mjs --check    # validate existing link_reply fields
import { existsSync, readFileSync } from "node:fs";
import { SCHEDULE_FILE, readJson, writeJson } from "./lib.mjs";

const SITE = "https://go2busan.com";
// post id (without market) -> [English path, Japanese path, Traditional Chinese path] (null = no link)
export const LINKS = {
  "d01-1": ["/guides/busan-first-time-guide/", "/ja/guides/first-trip/", "/zh-tw/guides/first-trip/"],
  "d03-1": ["/guides/busan-neighborhood-food-guide/", "/ja/guides/local-food-by-neighborhood/", "/zh-tw/guides/local-food-by-neighborhood/"],
  "d04-1": ["/guides/jagalchi-market-no-surprise-bill/", "/ja/guides/jagalchi-market/", "/zh-tw/guides/jagalchi-market/"],
  "d05-1": ["/guides/things-to-do-in-busan/", "/ja/guides/things-to-do-in-busan/", "/zh-tw/guides/things-to-do-in-busan/"],
  "d06-1": ["/guides/busan-rainy-day-guide/", "/ja/guides/rainy-day/", "/zh-tw/guides/rainy-day/"],
  "d07-1": ["/guides/busan-three-days/", "/ja/guides/three-days/", "/zh-tw/guides/three-days/"],
  "d08-us-1": ["/guides/gimhae-airport-to-haeundae/", null, null],   // US post 1 is the airport/luggage post
  "d08-jp-2": [null, "/ja/guides/airport-to-haeundae/", null],
  "d08-tw-1": [null, null, "/zh-tw/guides/airport-to-haeundae/"],   // TW post 1 is the arrival/luggage post,       // JP post 2 is the airport post
  "d09-1": ["/guides/where-to-stay-busan/", "/ja/guides/where-to-stay-busan/", "/zh-tw/guides/where-to-stay-busan/"],
  "d13-1": ["/guides/busan-local-culture/", null, null],
  "d16-1": ["/guides/busan-food-stories/", "/ja/guides/busan-food-stories/", "/zh-tw/guides/busan-food-stories/"],
  "d22-1": ["/guides/busan-winter-travel-guide/", "/ja/guides/busan-winter-travel-guide/", "/zh-tw/guides/busan-winter-travel-guide/"],
  "d25-1": ["/guides/busan-travel-budget/", null, null],
  // December 2026 extension (Day 31–58): per-post entries, because TW dates run one day behind JP/US.
  "d31-jp-1": [null, "/ja/guides/busan-winter-lights-christmas-2026/", null],
  "d32-jp-1": [null, "/ja/guides/gwangalli-drone-show-viewing-tips/", null],
  "d33-jp-1": [null, "/ja/guides/busan-spa-land-guide/", null],
  "d34-jp-1": [null, "/ja/guides/transit-card/", null],
  "d35-jp-1": [null, "/ja/guides/christmas-village-busan-2026/", null],
  "d35-jp-2": [null, "/ja/guides/busan-milmyeon-history/", null],
  "d36-jp-1": [null, "/ja/guides/busan-cash-card-payment-guide/", null],
  "d36-jp-2": [null, "/ja/guides/busan-eomuk-history/", null],
  "d37-jp-1": [null, "/ja/guides/taejongdae/", null],
  "d37-jp-2": [null, "/ja/guides/yeongdo-half-day/", null],
  "d38-jp-2": [null, "/ja/guides/hamilton-busan-winter-shows-2026/", null],
  "d39-jp-1": [null, "/ja/guides/gwangalli-drone-show-viewing-tips/", null],
  "d40-jp-1": [null, "/ja/guides/haedong-yonggungsa/", null],
  "d41-jp-1": [null, "/ja/guides/solo-dining-busan/", null],
  "d41-jp-2": [null, "/ja/guides/busan-dwaeji-gukbap-history/", null],
  "d42-jp-1": [null, "/ja/guides/busan-winter-travel-guide/", null],
  "d43-jp-1": [null, "/ja/guides/gamcheon-culture-village-visiting-rules/", null],
  "d44-jp-1": [null, "/ja/guides/hamilton-busan-winter-shows-2026/", null],
  "d44-jp-2": [null, "/ja/guides/airport-to-seomyeon/", null],
  "d45-jp-1": [null, "/ja/guides/ktx-booking/", null],
  "d45-jp-2": [null, "/ja/guides/busan-winter-lights-christmas-2026/", null],
  "d46-jp-1": [null, "/ja/guides/gwangalli-drone-show-viewing-tips/", null],
  "d47-jp-1": [null, "/ja/guides/dongnae-hot-spring-half-day/", null],
  "d48-jp-1": [null, "/ja/guides/luggage-storage/", null],
  "d48-jp-2": [null, "/ja/guides/busan-winter-lights-christmas-2026/", null],
  "d49-jp-1": [null, "/ja/guides/busan-taxi-overcharge-guide/", null],
  "d49-jp-2": [null, "/ja/guides/busan-winter-lights-christmas-2026/", null],
  "d50-jp-1": [null, "/ja/guides/korea-esim/", null],
  "d50-jp-2": [null, "/ja/guides/christmas-village-busan-2026/", null],
  "d53-jp-1": [null, "/ja/guides/gwangalli-drone-show-viewing-tips/", null],
  "d53-jp-2": [null, "/ja/guides/jagalchi-market/", null],
  "d55-jp-1": [null, "/ja/guides/busan-new-year-countdown-2027/", null],
  "d55-jp-2": [null, "/ja/guides/busan-shopping-souvenirs/", null],
  "d58-jp-1": [null, "/ja/guides/busan-new-year-countdown-2027/", null],
  "d31-us-1": ["/guides/busan-winter-lights-christmas-2026/", null, null],
  "d31-us-2": ["/guides/gwangalli-drone-show-viewing-tips/", null, null],
  "d33-us-1": ["/guides/busan-spa-land-guide/", null, null],
  "d33-us-2": ["/guides/songdo-beach-local-breakfast/", null, null],
  "d34-us-1": ["/guides/busan-transit-card/", null, null],
  "d34-us-2": ["/guides/busan-street-dialect-guide/", null, null],
  "d35-us-1": ["/guides/christmas-village-busan-2026/", null, null],
  "d35-us-2": ["/guides/busan-milmyeon-history/", null, null],
  "d36-us-1": ["/guides/busan-cash-card-payment-guide/", null, null],
  "d36-us-2": ["/guides/busan-eomuk-history/", null, null],
  "d37-us-1": ["/guides/taejongdae-danubi-train-tips/", null, null],
  "d37-us-2": ["/guides/yeongdo-half-day-coastal-route/", null, null],
  "d38-us-1": ["/guides/busan-night-views-local-tips/", null, null],
  "d38-us-2": ["/guides/gwangalli-drone-show-viewing-tips/", null, null],
  "d39-us-1": ["/guides/hamilton-busan-winter-shows-2026/", null, null],
  "d40-us-1": ["/guides/haedong-yonggungsa-visit-tips/", null, null],
  "d40-us-2": ["/guides/gijang-kkeutjip-abalone-porridge/", null, null],
  "d41-us-1": ["/guides/solo-dining-busan/", null, null],
  "d41-us-2": ["/guides/busan-dwaeji-gukbap-history/", null, null],
  "d42-us-1": ["/guides/busan-winter-travel-guide/", null, null],
  "d43-us-1": ["/guides/gamcheon-culture-village-visiting-rules/", null, null],
  "d43-us-2": ["/guides/busan-local-traits-culture/", null, null],
  "d44-us-1": ["/guides/hamilton-busan-winter-shows-2026/", null, null],
  "d44-us-2": ["/guides/gimhae-airport-to-seomyeon/", null, null],
  "d45-us-1": ["/guides/ktx-booking-guide/", null, null],
  "d45-us-2": ["/guides/gwangalli-drone-show-viewing-tips/", null, null],
  "d46-us-1": ["/guides/busan-winter-lights-christmas-2026/", null, null],
  "d47-us-1": ["/guides/dongnae-hot-spring-half-day/", null, null],
  "d48-us-1": ["/guides/busan-luggage-storage/", null, null],
  "d48-us-2": ["/guides/busan-winter-lights-christmas-2026/", null, null],
  "d49-us-1": ["/guides/busan-taxi-overcharge-guide/", null, null],
  "d49-us-2": ["/guides/busan-winter-lights-christmas-2026/", null, null],
  "d50-us-1": ["/guides/korea-esim-busan/", null, null],
  "d50-us-2": ["/guides/christmas-village-busan-2026/", null, null],
  "d52-us-2": ["/guides/gwangalli-drone-show-viewing-tips/", null, null],
  "d53-us-2": ["/guides/jagalchi-market-no-surprise-bill/", null, null],
  "d55-us-1": ["/guides/busan-new-year-countdown-2027/", null, null],
  "d55-us-2": ["/guides/busan-souvenirs/", null, null],
  "d56-us-1": ["/guides/homigot-sunrise-festival-2027/", null, null],
  "d58-us-1": ["/guides/busan-new-year-countdown-2027/", null, null],
  "d31-tw-1": [null, null, "/zh-tw/guides/gwangalli-drone-show-viewing-tips/"],
  "d32-tw-1": [null, null, "/zh-tw/guides/busan-spa-land-guide/"],
  "d32-tw-2": [null, null, "/zh-tw/guides/songdo-beach-local-breakfast/"],
  "d33-tw-1": [null, null, "/zh-tw/guides/transit-card/"],
  "d33-tw-2": [null, null, "/zh-tw/guides/busan-street-dialect-guide/"],
  "d34-tw-1": [null, null, "/zh-tw/guides/christmas-village-busan-2026/"],
  "d34-tw-2": [null, null, "/zh-tw/guides/busan-milmyeon-history/"],
  "d35-tw-1": [null, null, "/zh-tw/guides/busan-cash-card-payment-guide/"],
  "d35-tw-2": [null, null, "/zh-tw/guides/busan-eomuk-history/"],
  "d36-tw-1": [null, null, "/zh-tw/guides/taejongdae/"],
  "d36-tw-2": [null, null, "/zh-tw/guides/yeongdo-half-day/"],
  "d37-tw-1": [null, null, "/zh-tw/guides/busan-night-views-local-tips/"],
  "d37-tw-2": [null, null, "/zh-tw/guides/hamilton-busan-winter-shows-2026/"],
  "d38-tw-1": [null, null, "/zh-tw/guides/gwangalli-drone-show-viewing-tips/"],
  "d39-tw-1": [null, null, "/zh-tw/guides/haedong-yonggungsa/"],
  "d39-tw-2": [null, null, "/zh-tw/guides/gijang-kkeutjip-abalone-porridge/"],
  "d40-tw-1": [null, null, "/zh-tw/guides/solo-dining-busan/"],
  "d40-tw-2": [null, null, "/zh-tw/guides/busan-dwaeji-gukbap-history/"],
  "d41-tw-1": [null, null, "/zh-tw/guides/busan-winter-travel-guide/"],
  "d42-tw-1": [null, null, "/zh-tw/guides/gamcheon-culture-village-visiting-rules/"],
  "d42-tw-2": [null, null, "/zh-tw/guides/busan-local-traits-culture/"],
  "d43-tw-1": [null, null, "/zh-tw/guides/hamilton-busan-winter-shows-2026/"],
  "d43-tw-2": [null, null, "/zh-tw/guides/airport-to-seomyeon/"],
  "d44-tw-1": [null, null, "/zh-tw/guides/ktx-booking/"],
  "d44-tw-2": [null, null, "/zh-tw/guides/busan-winter-lights-christmas-2026/"],
  "d45-tw-1": [null, null, "/zh-tw/guides/gwangalli-drone-show-viewing-tips/"],
  "d46-tw-1": [null, null, "/zh-tw/guides/dongnae-hot-spring-half-day/"],
  "d47-tw-1": [null, null, "/zh-tw/guides/luggage-storage/"],
  "d47-tw-2": [null, null, "/zh-tw/guides/busan-winter-lights-christmas-2026/"],
  "d48-tw-1": [null, null, "/zh-tw/guides/busan-taxi-overcharge-guide/"],
  "d48-tw-2": [null, null, "/zh-tw/guides/busan-winter-lights-christmas-2026/"],
  "d49-tw-1": [null, null, "/zh-tw/guides/korea-esim/"],
  "d49-tw-2": [null, null, "/zh-tw/guides/christmas-village-busan-2026/"],
  "d52-tw-1": [null, null, "/zh-tw/guides/gwangalli-drone-show-viewing-tips/"],
  "d52-tw-2": [null, null, "/zh-tw/guides/jagalchi-market/"],
  "d54-tw-1": [null, null, "/zh-tw/guides/busan-new-year-countdown-2027/"],
  "d54-tw-2": [null, null, "/zh-tw/guides/busan-souvenirs/"],
  "d57-tw-1": [null, null, "/zh-tw/guides/busan-new-year-countdown-2027/"],
  "d58-tw-1": [null, null, "/zh-tw/guides/busan-cherry-blossoms/"],
  // January 2027 extension (JP/US Day 60–66, TW Day 59–65: 2027-01-02 to 2027-01-08). Per-post entries; every link is
  // to the same market's live guide (JP -> /ja/, US -> English, TW -> /zh-tw/).
  "d60-jp-1": [null, "/ja/guides/busan-january-2027-winter-events/", null],
  "d60-jp-2": [null, "/ja/guides/busan-january-2027-winter-events/", null],
  "d61-jp-1": [null, "/ja/guides/busan-january-2027-winter-events/", null],
  "d61-jp-2": [null, "/ja/guides/dongnae-hot-spring-half-day/", null],
  "d62-jp-1": [null, "/ja/guides/busan-january-2027-winter-events/", null],
  "d62-jp-2": [null, "/ja/guides/beomeosa-food-guide/", null],
  "d63-jp-1": [null, "/ja/guides/busan-old-school-chinese/", null],
  "d63-jp-2": [null, "/ja/guides/dongnae-hot-spring-half-day/", null],
  "d64-jp-1": [null, "/ja/guides/busan-old-school-chinese/", null],
  "d64-jp-2": [null, "/ja/guides/gwangalli-neighborhood-guide/", null],
  "d65-jp-1": [null, "/ja/guides/gwangalli-neighborhood-guide/", null],
  "d65-jp-2": [null, "/ja/guides/dongnae-hot-spring-half-day/", null],
  "d66-jp-1": [null, "/ja/guides/yeongdo-half-day/", null],
  "d66-jp-2": [null, "/ja/guides/busan-january-2027-winter-events/", null],
  "d60-us-1": ["/guides/busan-january-2027-winter-events/", null, null],
  "d60-us-2": ["/guides/busan-january-2027-winter-events/", null, null],
  "d61-us-1": ["/guides/busan-january-2027-winter-events/", null, null],
  "d61-us-2": ["/guides/dongnae-hot-spring-half-day/", null, null],
  "d62-us-1": ["/guides/busan-january-2027-winter-events/", null, null],
  "d62-us-2": ["/guides/beomeosa-food-guide/", null, null],
  "d63-us-1": ["/guides/busan-old-school-chinese/", null, null],
  "d63-us-2": ["/guides/dongnae-hot-spring-half-day/", null, null],
  "d64-us-1": ["/guides/busan-old-school-chinese/", null, null],
  "d64-us-2": ["/guides/gwangalli-neighborhood-guide/", null, null],
  "d65-us-1": ["/guides/gwangalli-neighborhood-guide/", null, null],
  "d65-us-2": ["/guides/dongnae-hot-spring-half-day/", null, null],
  "d66-us-1": ["/guides/yeongdo-half-day-coastal-route/", null, null],
  "d66-us-2": ["/guides/haeundae-neighborhood-guide/", null, null],
  "d59-tw-1": [null, null, "/zh-tw/guides/busan-january-2027-winter-events/"],
  "d59-tw-2": [null, null, "/zh-tw/guides/busan-january-2027-winter-events/"],
  "d60-tw-1": [null, null, "/zh-tw/guides/busan-january-2027-winter-events/"],
  "d60-tw-2": [null, null, "/zh-tw/guides/dongnae-hot-spring-half-day/"],
  "d61-tw-1": [null, null, "/zh-tw/guides/busan-january-2027-winter-events/"],
  "d61-tw-2": [null, null, "/zh-tw/guides/beomeosa-food-guide/"],
  "d62-tw-1": [null, null, "/zh-tw/guides/busan-old-school-chinese/"],
  "d62-tw-2": [null, null, "/zh-tw/guides/dongnae-hot-spring-half-day/"],
  "d63-tw-1": [null, null, "/zh-tw/guides/busan-old-school-chinese/"],
  "d63-tw-2": [null, null, "/zh-tw/guides/gwangalli-neighborhood-guide/"],
  "d64-tw-1": [null, null, "/zh-tw/guides/gwangalli-neighborhood-guide/"],
  "d64-tw-2": [null, null, "/zh-tw/guides/dongnae-hot-spring-half-day/"],
  "d65-tw-1": [null, null, "/zh-tw/guides/yeongdo-half-day/"],
  "d65-tw-2": [null, null, "/zh-tw/guides/haeundae-neighborhood-guide/"],
};

const REPLY_TEXT = {
  US: (url) => `More detail in our local Busan guide 👇\n${url}`,
  JP: (url) => `詳しくはGo2Busanの釜山ガイドで👇\n${url}`,
  TW: (url) => `更多細節請看 Go2Busan 釜山在地指南👇\n${url}`,
};

export function guideUrl(path, market, day) {
  const u = new URL(SITE + path);
  u.searchParams.set("utm_source", "threads");
  u.searchParams.set("utm_medium", "social");
  u.searchParams.set("utm_campaign", `threads30_${market.toLowerCase()}`);
  u.searchParams.set("utm_content", `day${String(day).padStart(2, "0")}`);
  return u.toString();
}

export function pathFor(p) {
  const [d, , slot] = p.id.split("-");                 // e.g. d08-us-1
  const pair = LINKS[p.id] || LINKS[`${d}-${slot}`];   // post-specific entry wins over the day/slot entry
  return pair ? pair[{ US: 0, JP: 1, TW: 2 }[p.market]] : null;
}

export function checkLinkReply(p, { root = ".", sitemap = "" } = {}) {
  const errs = [];
  const lr = p.link_reply; if (!lr) return errs;
  let u; try { u = new URL(lr.url); } catch { return [`${p.id}: invalid link_reply url`]; }
  if (u.origin !== SITE) errs.push(`${p.id}: link must be on ${SITE}`);
  if (p.market === "JP" && !u.pathname.startsWith("/ja/")) errs.push(`${p.id}: JP reply must link to a /ja/ page`);
  if (p.market === "US" && /^\/(ja|zh-tw)\//.test(u.pathname)) errs.push(`${p.id}: US reply must link to an English page`);
  if (p.market === "TW" && !u.pathname.startsWith("/zh-tw/")) errs.push(`${p.id}: TW reply must link to a /zh-tw/ page`);
  if (!existsSync(`${root}${u.pathname}index.html`)) errs.push(`${p.id}: page missing in repo ${u.pathname}`);
  if (sitemap && !sitemap.includes(`${SITE}${u.pathname}`)) errs.push(`${p.id}: page not in sitemap ${u.pathname}`);
  if (!lr.text.includes(lr.url)) errs.push(`${p.id}: reply text must contain the url`);
  if ([...lr.text].length > 500) errs.push(`${p.id}: reply over 500 chars`);
  return errs;
}

if (import.meta.url === `file://${process.argv[1]}`) {
  const s = readJson(SCHEDULE_FILE, null);
  if (!s) { console.error("schedule.json missing"); process.exit(1); }
  const sitemap = existsSync("sitemap.xml") ? readFileSync("sitemap.xml", "utf8") : "";
  if (!process.argv.includes("--check")) {
    for (const p of s.posts) {
      const path = pathFor(p);
      if (!path) { delete p.link_reply; continue; }
      const url = guideUrl(path, p.market, p.day);
      p.link_reply = { url, text: REPLY_TEXT[p.market](url) };
    }
    writeJson(SCHEDULE_FILE, s);
  }
  const errs = s.posts.flatMap((p) => checkLinkReply(p, { sitemap }));
  if (errs.length) { console.error(errs.join("\n")); process.exit(1); }
  const n = (m) => s.posts.filter((p) => p.market === m && p.link_reply).length;
  console.log(`link replies OK: JP ${n("JP")}, US ${n("US")}, TW ${n("TW")}`);
  for (const p of s.posts.filter((x) => x.link_reply)) console.log(`  ${p.id}  ${new URL(p.link_reply.url).pathname}`);
}
