#!/usr/bin/env node
// Normalise the deployed copy's site header, language switcher and footer.
//
// The 2026-12-14 audit measured 61 header-navigation patterns and 97 footer patterns across the
// live 297 pages: the same destination under three names, footers without Privacy or Disclosure,
// language pills labelled "EN" on some pages and "English" on others, and logo links to /ja or
// /zh-tw without the trailing slash (a duplicate URL of the canonical /ja/). This script rewrites
// the header navigation, the language switcher and the footer link row of every built page to one
// template per locale. Source pages keep their own markup; this runs on the publish copy only, so
// the transformation is one file to review and cannot drift page by page.
//
// Usage: node scripts/enhance-nav-footer.mjs public

import { readFileSync, writeFileSync, readdirSync, statSync, existsSync } from "node:fs";
import { join, relative } from "node:path";

const ROOT = process.argv[2] || "public";
const SITE = "https://go2busan.com";

const LOCALES = {
  en: {
    prefix: "/",
    home: "/",
    navLabel: "Main navigation",
    nav: [
      ["Travel guides", "/guides/"],
      ["Local food", "/#food"],
      ["Where to stay", "/guides/where-to-stay-busan/"],
      ["Getting around", "/guides/busan-transit-card/"],
    ],
    footer: [
      ["All guides", "/guides/"],
      ["About", "/about.html"],
      ["Editorial policy", "/editorial-policy.html"],
      ["Disclosure", "/disclosure.html"],
      ["Privacy", "/privacy.html"],
      ["Partner / Ads", "/partner.html"],
    ],
  },
  ja: {
    prefix: "/ja/",
    home: "/ja/",
    navLabel: "メインナビゲーション",
    nav: [
      ["旅行ガイド", "/ja/guides/"],
      ["釜山のグルメ", "/ja/guides/local-food-by-neighborhood/"],
      ["宿泊エリア", "/ja/guides/where-to-stay-busan/"],
      ["交通", "/ja/guides/transit-card/"],
    ],
    footer: [
      ["ガイド一覧", "/ja/guides/"],
      ["運営方針", "/ja/about.html"],
      ["編集方針", "/ja/editorial-policy.html"],
      ["広告表記", "/ja/disclosure.html"],
      ["プライバシー", "/ja/privacy.html"],
      ["広告・提携", "/ja/partner.html"],
    ],
  },
  "zh-tw": {
    prefix: "/zh-tw/",
    home: "/zh-tw/",
    navLabel: "主要導覽",
    nav: [
      ["旅遊指南", "/zh-tw/guides/"],
      ["釜山美食", "/zh-tw/guides/local-food-by-neighborhood/"],
      ["住宿", "/zh-tw/guides/where-to-stay-busan/"],
      ["交通", "/zh-tw/guides/transit-card/"],
    ],
    footer: [
      ["指南總覽", "/zh-tw/guides/"],
      ["關於我們", "/zh-tw/about.html"],
      ["編輯方針", "/zh-tw/editorial-policy.html"],
      ["廣告揭露", "/zh-tw/disclosure.html"],
      ["隱私權", "/zh-tw/privacy.html"],
      ["廣告與合作", "/zh-tw/partner.html"],
    ],
  },
  "zh-cn": {
    prefix: "/zh-cn/",
    home: "/zh-cn/",
    navLabel: "主导航",
    nav: [
      ["旅行指南", "/zh-cn/guides/"],
      ["釜山美食", "/zh-cn/guides/local-food-by-neighborhood/"],
      ["住宿", "/zh-cn/guides/where-to-stay-busan/"],
      ["交通", "/zh-cn/guides/gimhae-airport-to-city/"],
    ],
    footer: [
      ["指南总览", "/zh-cn/guides/"],
      ["关于我们", "/about.html"],
      ["广告揭露", "/disclosure.html"],
      ["隐私权", "/privacy.html"],
    ],
  },
  // Korean pilot (2027-01): home, guides directory, map and a small set of guides.
  ko: {
    prefix: "/ko/",
    home: "/ko/",
    navLabel: "주요 메뉴",
    nav: [
      ["여행 가이드", "/ko/guides/"],
      ["맛집 지도", "/ko/guides/busan-map/"],
      ["해운대 맛집", "/ko/guides/haeundae-food-guide/"],
      ["광안리", "/ko/guides/gwangalli-neighborhood-guide/"],
    ],
    footer: [
      ["가이드 전체", "/ko/guides/"],
      ["소개(영문)", "/about.html"],
      ["제휴 안내(영문)", "/disclosure.html"],
      ["개인정보(영문)", "/privacy.html"],
      ["광고·제휴 문의", "/ko/partner.html"],
    ],
  },
};

const PILL_LABEL = { en: "EN", ja: "日本語", "zh-TW": "繁體中文", "zh-CN": "简体中文", ko: "한국어" };
const PILL_LANG = { en: "en", ja: "ja", "zh-TW": "zh-Hant-TW", "zh-CN": "zh-CN", ko: "ko" };

const localeOf = (rel) => {
  if (rel.startsWith("ja/")) return "ja";
  if (rel.startsWith("zh-tw/")) return "zh-tw";
  if (rel.startsWith("zh-cn/")) return "zh-cn";
  if (rel.startsWith("ko/")) return "ko";
  return "en";
};

const exists = (urlPath) => {
  if (!urlPath.startsWith("/")) return true; // external or relative: leave alone
  const clean = urlPath.replace(SITE, "").split("#")[0].split("?")[0];
  if (clean === "/") return existsSync(join(ROOT, "index.html"));
  const file = join(ROOT, clean.replace(/^\//, ""));
  return existsSync(file) || existsSync(join(ROOT, clean.replace(/^\//, ""), "index.html"));
};

function walk(dir, out = []) {
  for (const name of readdirSync(dir)) {
    const p = join(dir, name);
    if (statSync(p).isDirectory()) walk(p, out);
    else if (name.endsWith(".html")) out.push(p);
  }
  return out;
}

function alternates(html) {
  const alts = {};
  for (const tag of html.match(/<link[^>]*rel="alternate"[^>]*>/g) || []) {
    const lang = (tag.match(/hreflang="([^"]+)"/) || [])[1];
    const href = (tag.match(/href="([^"]+)"/) || [])[1];
    if (lang && href) alts[lang] = href.replace(SITE, "");
  }
  return alts;
}

function navHtml(locale, keepId) {
  const cfg = LOCALES[locale];
  const links = cfg.nav
    .filter(([, href]) => exists(href))
    .map(([label, href]) => `<a href="${href}">${label}</a>`)
    .join("");
  const id = keepId ? ` id="${keepId}"` : "";
  return `<nav${id} aria-label="${cfg.navLabel}">${links}</nav>`;
}

function switcherHtml(locale, alts) {
  // 한국어 is offered on every page: it links to the Korean counterpart when one exists and
  // otherwise falls back to the Korean home page, so the pill never leads to a missing page.
  const order = ["en", "ja", "zh-TW", "zh-CN", "ko"];
  const pills = [];
  for (const lang of order) {
    if (lang === (locale === "zh-tw" ? "zh-TW" : locale === "zh-cn" ? "zh-CN" : locale)) continue;
    const href = alts[lang] || (LOCALES[lang === "zh-TW" ? "zh-tw" : lang === "zh-CN" ? "zh-cn" : lang] || {}).home;
    if (!href) continue;
    // Simplified Chinese is only offered where a zh-CN counterpart actually exists.
    if (lang === "zh-CN" && !alts[lang]) continue;
    if (!exists(href)) continue;
    pills.push(`<a class="language-pill" href="${href}" lang="${PILL_LANG[lang]}">${PILL_LABEL[lang]}</a>`);
  }
  if (!pills.length) return "";
  return `<div class="header-actions">${pills.join("")}</div>`;
}

function footerLinksHtml(locale) {
  const links = LOCALES[locale].footer
    .filter(([, href]) => exists(href))
    .map(([label, href]) => `<a href="${href}">${label}</a>`)
    .join("");
  return `<div class="footer-links">${links}</div>`;
}

const stats = { pages: 0, nav: 0, switcher: 0, footer: 0, brand: 0, noHeader: 0, slash: 0, stale: 0 };

// A source page often keeps the language pills in its own wrapper — an inline
// style="display:flex;gap:8px;align-items:center" div, a bare div, a p or a span. The switcher
// below writes one header-actions block, so a wrapper left in place prints 日本語 / 繁體中文 a
// second time (107 pages after the first run). These match a wrapper whose whole content is pills.
const PILL_ANCHOR = '<a class="language-pill"[^>]*>[^<]*</a>';
const PILL_GROUP = new RegExp(`\\s*<(div|p|span|ul|li)([^>]*)>(?:\\s*${PILL_ANCHOR}\\s*)+</\\1>`, "g");

for (const file of walk(ROOT)) {
  const rel = relative(ROOT, file).split("\\").join("/");
  const locale = localeOf(rel);
  const cfg = LOCALES[locale];
  let html = readFileSync(file, "utf8");
  const alts = alternates(html);
  const before = html;

  // --- header -------------------------------------------------------------------------------
  const headerMatch = html.match(/<header class="site-header">([\s\S]*?)<\/header>/);
  if (headerMatch) {
    let inner = headerMatch[1];

    // Drop leftover language-pill wrappers before anything else, so the nav and the switcher land
    // in a header that no longer carries a second set of pills. The header-actions block is kept:
    // the switcher step below replaces it with the template.
    inner = inner.replace(PILL_GROUP, (group, tag, attrs) => {
      if (/class="[^"]*header-actions/.test(attrs)) return group;
      stats.stale++;
      return "";
    });

    // logo: /ja -> /ja/ (and the other locales), so the header never links to a duplicate URL
    const brandMatch = inner.match(/<a class="brand[^"]*"[^>]*>/);
    if (brandMatch) {
      const fixed = brandMatch[0].replace(/href="(\/[a-z-]*)"/, (m, p) =>
        p === cfg.home.replace(/\/$/, "") || p === "/" ? `href="${cfg.home}"` : m
      );
      if (fixed !== brandMatch[0]) {
        inner = inner.replace(brandMatch[0], fixed);
        stats.brand++;
      }
    }

    // navigation: replace the header's nav in place, keeping its id so the mobile menu toggle
    // (aria-controls="primary-nav") still finds it.
    const navMatch = inner.match(/<nav([^>]*)>[\s\S]*?<\/nav>/);
    if (navMatch) {
      const keepId = (navMatch[1].match(/id="([^"]+)"/) || [])[1];
      inner = inner.replace(navMatch[0], navHtml(locale, keepId));
      stats.nav++;
    } else {
      // header without a nav: put one before the language switcher or at the end of the wrapper
      inner = /<div class="header-actions">/.test(inner)
        ? inner.replace('<div class="header-actions">', navHtml(locale) + '<div class="header-actions">')
        : inner + navHtml(locale);
      stats.nav++;
    }

    // language switcher
    const switcher = switcherHtml(locale, alts);
    if (/<div class="header-actions">[\s\S]*?<\/div>/.test(inner)) {
      inner = switcher
        ? inner.replace(/<div class="header-actions">[\s\S]*?<\/div>/, switcher)
        : inner.replace(/\s*<div class="header-actions">[\s\S]*?<\/div>/, "");
      stats.switcher++;
    } else if (switcher) {
      inner = inner.replace(/<\/div>\s*$/, switcher + "</div>");
      stats.switcher++;
    }

    // Last guard: a pill anchor the page wrote outside any wrapper would still be a second
    // switcher, so strip pills everywhere except the block just written.
    if (switcher) {
      const at = inner.indexOf(switcher);
      if (at !== -1) {
        const strip = (part) => part.replace(new RegExp(`\\s*${PILL_ANCHOR}`, "g"), "");
        const head = strip(inner.slice(0, at));
        const tail = strip(inner.slice(at + switcher.length));
        if (head !== inner.slice(0, at) || tail !== inner.slice(at + switcher.length)) stats.stale++;
        inner = head + switcher + tail;
      }
    }

    html = html.replace(headerMatch[1], inner);
  } else {
    stats.noHeader++;
  }

  // --- footer -------------------------------------------------------------------------------
  const footerMatch = html.match(/<footer class="site-footer">([\s\S]*?)<\/footer>/);
  if (footerMatch) {
    let inner = footerMatch[1];
    const links = footerLinksHtml(locale);
    if (/<div class="footer-links">[\s\S]*?<\/div>/.test(inner)) {
      inner = inner.replace(/<div class="footer-links">[\s\S]*?<\/div>/, links);
      stats.footer++;
    } else {
      const linkParagraph = inner.match(
        /<p>(?:\s*<a[^>]*href="[^"]*(?:about|disclosure|privacy)[^"]*"[^>]*>[^<]*<\/a>\s*[·|]?)+\s*<\/p>/
      );
      if (linkParagraph) {
        inner = inner.replace(linkParagraph[0], links);
        stats.footer++;
      } else if (/<a class="brand[^"]*"[\s\S]*?<\/a>/.test(inner)) {
        inner = inner.replace(/(<a class="brand[^"]*"[\s\S]*?<\/a>)/, `$1${links}`);
        stats.footer++;
      } else {
        inner = inner.replace(/<\/div>\s*$/, links + "</div>");
        stats.footer++;
      }
    }
    html = html.replace(footerMatch[1], inner);
  }

  // --- Korean pilot: the shared enhancers treat /ko/ as English, so localise what they injected ---
  if (locale === "ko") {
    html = html.replace(/<nav class="shell footer-plan"[^>]*>[\s\S]*?<\/nav>/, () => {
      const links = [["가이드 전체", "/ko/guides/"], ["맛집 지도", "/ko/guides/busan-map/"], ["해운대 맛집", "/ko/guides/haeundae-food-guide/"], ["광안리", "/ko/guides/gwangalli-neighborhood-guide/"], ["깡통시장", "/ko/guides/kkangtong-market-food-guide/"], ["1월 행사", "/ko/guides/busan-january-2027-winter-events/"]]
        .filter(([, href]) => exists(href))
        .map(([label, href]) => `<a href="${href}">${label}</a>`).join("");
      return `<nav class="shell footer-plan" aria-label="여행 준비"><strong>여행 준비</strong>${links}</nav>`;
    });
    html = html.replace('<div class="footer-social" aria-label="Follow Go2Busan"><span>Follow Go2Busan</span>', '<div class="footer-social" aria-label="Go2Busan 소식 받기"><span>Go2Busan 소식 받기</span>');
  }

  // --- language roots without a trailing slash -----------------------------------------------
  // /ja and /ja/ both return 200, so a breadcrumb or logo that links to /ja duplicates the
  // canonical /ja/ URL. Normalise the exact hrefs anywhere on the page.
  for (const root of ["/ja", "/zh-tw", "/zh-cn", "/ko"]) {
    const re = new RegExp(`href="${root}"`, "g");
    if (re.test(html)) {
      html = html.replace(re, `href="${root}/"`);
      stats.slash++;
    }
  }

  if (html !== before) {
    writeFileSync(file, html);
    stats.pages++;
  }
}

console.log(
  `nav/footer normalised: ${stats.pages}/${stats.pages + (stats.pages ? 0 : 0)} pages changed ` +
    `(nav ${stats.nav}, switcher ${stats.switcher}, footer ${stats.footer}, logo ${stats.brand}, ` +
    `pages without a header ${stats.noHeader}, slash-only language roots ${stats.slash}, ` +
    `leftover pill wrappers removed ${stats.stale})`
);
