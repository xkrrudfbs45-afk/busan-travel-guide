#!/usr/bin/env node
// Quiet "question or Busan spot to recommend?" box at the bottom of every guide (EN / JA / zh-TW).
//
// Runs on the built copy after scripts/enhance-public-ux.mjs, so source pages stay untouched and
// the box cannot drift page by page. It is a plain mailto: link to the public contact address
// (already shown on about.html, partner.html and the privacy pages), so it costs nothing, has no
// form, stores nothing and loads no script. The link opens the visitor's mail app with the
// subject and a short draft body that already names the page they were reading.
//
// Placement: the last block inside <main>, after "Keep exploring". The affiliate pass CTA that
// follows </main> and the footer stay where they were.
//
// Usage: node scripts/enhance-reader-feedback.mjs [publicDir=public]
//        node scripts/enhance-reader-feedback.mjs --check [publicDir=public]

import { readFileSync, writeFileSync, readdirSync, statSync } from "node:fs";
import { join, relative } from "node:path";

const args = process.argv.slice(2);
const CHECK = args.includes("--check");
const PUB = args.find((a) => !a.startsWith("--")) || "public";
const SITE = "https://go2busan.com";
const MAIL = "go2busan.travel@gmail.com";

// Copy as approved for the three languages. data-reader-feedback carries the GA4 guide_locale value.
const T = {
  en: {
    locale: "en",
    subject: "Go2Busan Reader Question / Spot Tip",
    question: "Got a question or a Busan spot to recommend?",
    followUp: "Tell us what guide you'd like to see next.",
    button: "Send a tip or question",
    body: (title, url) =>
      `Hi Go2Busan,\n\nMy question or Busan spot to recommend:\n\n\nPage I was reading: ${title}\n${url}\n`,
  },
  ja: {
    locale: "ja",
    subject: "Go2Busan 質問 / おすすめ情報",
    question: "知りたいことやおすすめのお店・スポットはありますか？",
    followUp: "次に作ってほしいガイドもぜひ教えてください。",
    button: "質問・おすすめを送る",
    body: (title, url) =>
      `Go2Busan へ\n\n知りたいこと・おすすめのお店・スポット：\n\n\n見ていたページ：${title}\n${url}\n`,
  },
  tw: {
    locale: "zh-TW",
    subject: "Go2Busan 提問 / 景點推薦",
    question: "有想問的問題或想推薦的釜山美食與景點嗎？",
    followUp: "也歡迎告訴我們下次想看的攻略。",
    button: "寄出提問或推薦",
    body: (title, url) =>
      `Go2Busan 您好：\n\n想問的問題或想推薦的地點：\n\n\n我看到的頁面：${title}\n${url}\n`,
  },
};

const esc = (s) => String(s).replace(/&/g, "&amp;").replace(/"/g, "&quot;").replace(/</g, "&lt;").replace(/>/g, "&gt;");
// href is double-quoted; encodeURIComponent leaves no double quote, so only the & between
// subject and body needs HTML escaping.
const attrText = (s) => String(s).replace(/&/g, "&amp;").replace(/"/g, "&quot;");
const unesc = (s) =>
  String(s)
    .replace(/<[^>]+>/g, "")
    .replace(/&#x([0-9a-f]+);/gi, (_, h) => String.fromCodePoint(parseInt(h, 16)))
    .replace(/&#(\d+);/g, (_, d) => String.fromCodePoint(Number(d)))
    .replace(/&quot;/g, '"')
    .replace(/&#39;|&apos;/g, "'")
    .replace(/&lt;/g, "<")
    .replace(/&gt;/g, ">")
    .replace(/&nbsp;/g, " ")
    .replace(/&amp;/g, "&")
    .replace(/\s+/g, " ")
    .trim();

function walk(dir, out = []) {
  for (const name of readdirSync(dir)) {
    const p = join(dir, name);
    if (statSync(p).isDirectory()) walk(p, out);
    else if (name.endsWith(".html")) out.push(p);
  }
  return out;
}

// Guide pages only: /guides/<slug>/, /ja/guides/<slug>/, /zh-tw/guides/<slug>/ (the zh-CN pilot is out of scope).
const guideLocale = (url) => {
  const m = url.match(/^\/(?:(ja|zh-tw)\/)?guides\/[^/]+\/$/);
  if (!m) return null;
  return m[1] === "ja" ? "ja" : m[1] === "zh-tw" ? "tw" : "en";
};

export function readerFeedbackBlock(html, url) {
  const loc = guideLocale(url);
  if (!loc) return null;
  const t = T[loc];
  const h1 = (html.match(/<h1[^>]*>([\s\S]*?)<\/h1>/) || [])[1] || "";
  const title = unesc(h1).slice(0, 120);
  const canonical = (html.match(/<link[^>]+rel="canonical"[^>]+href="([^"]+)"/) || [])[1];
  const pageUrl = canonical && canonical.startsWith(SITE) ? unesc(canonical) : SITE + url;
  const href =
    `mailto:${MAIL}?subject=${encodeURIComponent(t.subject)}` +
    `&body=${encodeURIComponent(t.body(title, pageUrl))}`;
  return (
    `<section class="shell reader-feedback" aria-labelledby="reader-feedback-title" data-reader-feedback="${t.locale}">` +
    `<div class="reader-feedback__copy">` +
    `<h2 id="reader-feedback-title">${esc(t.question)}</h2>` +
    `<p>${esc(t.followUp)}</p>` +
    `</div>` +
    `<a class="g2b-btn reader-feedback__btn" href="${attrText(href)}">${esc(t.button)}</a>` +
    `</section>`
  );
}

if (import.meta.url === `file://${process.argv[1]}`) {
  const stats = { en: 0, ja: 0, tw: 0, already: 0, skippedNoMain: 0, skippedNoindex: 0, noH1: 0 };
  const missing = [];
  for (const file of walk(PUB)) {
    const url = "/" + relative(PUB, file).split("\\").join("/").replace(/index\.html$/, "");
    const loc = guideLocale(url);
    if (!loc) continue;
    let html = readFileSync(file, "utf8");
    const hasBlock = html.includes("data-reader-feedback=");
    if (/<meta[^>]+name="robots"[^>]+content="[^"]*noindex/i.test(html)) {
      stats.skippedNoindex++;
      if (CHECK && hasBlock) missing.push(`${url}: noindex page has a reader feedback box`);
      continue;
    }
    if (hasBlock) {
      stats.already++;
      if (CHECK) {
        const ok = /<section class="shell reader-feedback"[^>]*data-reader-feedback="(en|ja|zh-TW)"[^>]*>[\s\S]*?<a class="g2b-btn reader-feedback__btn" href="mailto:go2busan\.travel@gmail\.com\?subject=[^"&]+&amp;body=[^"]+">/g;
        if (!ok.test(html) || html.split("data-reader-feedback=").length - 1 !== 1) missing.push(`${url}: reader feedback box is malformed or duplicated`);
      }
      continue;
    }
    if (CHECK) {
      missing.push(`${url}: missing reader feedback box`);
      continue;
    }
    if (html.split("</main>").length !== 2) {
      stats.skippedNoMain++;
      if (CHECK) missing.push(`${url}: no single </main> anchor`);
      continue;
    }
    const block = readerFeedbackBlock(html, url);
    if (!block) continue;
    if (!/<h1[^>]*>/.test(html)) stats.noH1++;
    html = html.replace("</main>", block + "</main>");
    writeFileSync(file, html);
    stats[loc]++;
  }
  if (CHECK) {
    if (missing.length) {
      for (const m of missing.slice(0, 40)) console.error("reader-feedback: " + m);
      console.error(`reader-feedback check failed: ${missing.length} problem(s)`);
      process.exit(1);
    }
    console.log(`reader-feedback check passed: ${stats.already} guide pages carry the box (en / ja / zh-TW); ${stats.skippedNoindex} noindex pages skipped`);
  } else {
    console.log(
      `reader-feedback: box added to ${stats.en + stats.ja + stats.tw} guide pages (en ${stats.en}, ja ${stats.ja}, zh-TW ${stats.tw}); ` +
        `already present ${stats.already}; skipped noindex ${stats.skippedNoindex}, no single </main> ${stats.skippedNoMain}`
    );
  }
}
