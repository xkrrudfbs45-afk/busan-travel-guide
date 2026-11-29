# Go2Busan SNS audit — 2026-11-29 (15-day window)

- Checked: 2026-11-29 08:29 KST
- Main baseline: `941e7bd4d19dbd56428709b4204794bf19084340`
- Window: 2026-11-29 through 2026-12-13 inclusive, each account's local calendar
- Markets: zh-TW first, then JP, then EN/US
- Scope: active Instagram and Threads schedules; `instagram-state` and `threads-state` publish-log; localized copy, topic balance, dates/timezones, links/UTM, CTA and image QA
- Safety: no external publishing, schedule activation, LIVE-variable/token inspection, log edits, merge or production deployment

## 1. Slot coverage

| Platform | Expected in 15 days | Scheduled | Gap |
|---|---:|---:|---:|
| Instagram (3 markets × 1/day) | 45 | 0 | 45 |
| Threads (3 markets × 2/day) | 90 | 32 | 58 |
| **Total** | **135** | **32** | **103** |

Threads coverage by market: TW 12/30 (18 missing), JP 10/30 (20 missing), US 10/30 (20 missing). The current schedule covers five full local dates (Nov 29–Dec 3) and Taiwan-only slots on Dec 4. Four Dec 4 slots (JP/US) and all 54 slots for Dec 5–13 are absent.

Instagram has no scheduled posts for this window. Three Nov 28 sets (`ig-fresh15-1128-tw/jp/us`) remain past-date Drafts and are not candidates for replay.

## 2. Publish-log reconciliation

### Current 15-day window
- Threads: **1 published**, **31 not yet logged**, **0 missed**, **0 failed**.
- Published post: `d26-jp-1`, Nov 29 08:00 JST: https://www.threads.com/@go2busan.jp/post/DgTYs1qmoU7
- The 31 unlogged posts are not treated as failures: their local slots have not elapsed as of the check. The next Taiwan morning slot is still upcoming at this audit time.
- Instagram: **0 published in this window**, **0 missed/failed in this window**; no schedule entries exist for the target dates.

### Cumulative logs
- Instagram: 46 published, 2 missed, 0 failed. Missed IDs: `ig-fresh15-1118-us`, `ig-fresh15-1119-us`; each records HTTP 403 `Application request limit reached`. These are outside this window and must not be replayed.
- Threads: 117 published, 32 missed, 0 main-post failures in the cumulative log. The 32 historical missed entries have `attempts=0`, no permalink and no API error; skipped publisher runs are recorded in prior reports, but the exact Actions/platform cause is not established from the log alone. They are not a backlog to replay.
- Three historical link-reply failures remain separate from main-post status: `d18-tw-2` https://www.threads.com/@go2busan.tw/post/DgC1F_toGUV ; `d21-jp-2` https://www.threads.com/@go2busan.jp/post/DgHzIHOFowE ; `d23-jp-1` https://www.threads.com/@go2busan.jp/post/DgLqUsGjvbE . Each main post is Published; only the reply is `400: Fatal`. All are outside the current window.

## 3. Threads copy, CTA and link audit

- 32 scheduled posts are localized; no exact duplicate copy was identified in this set.
- Topic sequence: practical trip preparation/budget, neighborhood-respect tips, itinerary flexibility, winter-light roundup and end-of-series questions. The 10 explicit question/engagement posts cluster around Dec 2–4; reduce repetition when filling the remaining queue. The other 22 posts are mostly practical tips without direct engagement prompts.
- **0/32 link-replies**, no target URL or UTM in these current-window schedule entries. This is a tracking/conversion gap, not a broken-link finding. Add selective link-replies to existing guides (with locale path and `utm_source=threads&utm_medium=social`) for high-intent practical tips; do not attach links to every conversational post.
- The 15-day campaign gaps are not an invitation to replay past content. Build fresh Taiwan-first topics, then localize JP/US; prioritize useful specific content over generic repeated questions.

## 4. Fact-check blockers and proposed schedule corrections

The Threads publisher blocks posts unless `verification.status` is `verified` or `evergreen`. Seven approved schedule entries currently have `needs_check` and will be blocked if the LIVE workflow reaches them without verification metadata being corrected:

| IDs | Finding | Proposed change |
|---|---|---|
| `d25-tw-2`, `d26-jp-2`, `d26-us-1` | Haeundae access text says Exit 3 or 5; the official Visit Busan route guide specifies Exit 5 | Change all three to Exit 5-only and mark verified. Festival hours 18:00–23:00 and dates Nov 28–Jan 10 are confirmed. |
| `d28-tw-2`, `d29-jp-2`, `d29-us-1` | Winter-light round-up had stale `needs_check` metadata. Gwangbok-ro's Dec 4 start was previously held pending official confirmation | Current official listings now confirm all four events; mark verified with source note. Captions remain concise and conservative. |
| `d28-us-1` | “The best plan” is a subjective reflection, not a factual superlative | Mark evergreen; keep copy unchanged. Owner-approved wording dated Nov 5. |

Official checks on 2026-11-29:
- Haeundae Light Festival: Nov 28–Jan 10, 18:00–23:00, free — https://www.busan.go.kr/eng/bsevents/1762645
- Haeundae route: Exit 5 — https://visitbusan.net/en/index.do?lang_cd=en&menuCd=DOM_000000302002001000&uc_seq=1413
- Seomyeon Light Festival: Oct 29–Feb 14, 18:00–24:00 — https://www.busan.go.kr/eng/bsevents/1762644
- 3rd Millak Luce Festa: Nov 14–Jan 10, 18:00–23:30, free — https://www.busan.go.kr/eng/bsevents/1762643
- Gwangbok-ro Winter Light Tree Festival: Dec 4–Jan 31, 17:30–22:30 — official Visit Busan listing https://visitbusan.net/schedule/view.do?boardId=BBS_0000009&dataSid=6505&menuCd=DOM_000000204019000000

The earlier Nov 27 hold on Gwangbok-ro tree dates is superseded by the current official Visit Busan listing. No old festival schedule is being reused.

## 5. Instagram artwork review

- There are no Instagram posts or assets scheduled for this 15-day window.
- The past-dated Nov 28 Gwangbok-ro Draft set is excluded. Prior audit identified 15 cards with a semantic/locality mismatch (coastal/high-rise imagery against Nampo/Gwangbok-ro copy); the Nov 28 image follow-up did not repeat pixel or mobile-crop QA. Keep that set held and do not replace/repost it without owner approval.
- For new Instagram content, use Taiwan-first local imagery or generic illustrations clearly marked AI-generated, with source/license recorded before release; verify 4:5 crop at 320/360/390 px.

## 6. Workflow and release limits

- Publisher code is fail-closed on verification: Threads accepts `verified` or `evergreen`; Instagram requires approved copy and matching render QA files. LIVE variables are not inspected or inferred.
- Scheduled workflow run history could not be retrieved through the available GitHub connector (the commit-run lookup is PR-triggered only and returned no runs for the main baseline). Therefore workflow execution, current LIVE configuration and future posting are unconfirmed.
- This PR proposes only schedule metadata/copy corrections and this audit note. It is Draft, not merged. No external post, retry, schedule activation, merge or production deployment is performed.

## 7. Priorities for the missing queue

1. Taiwan-first local utility: airport late-arrival options, transit payment/card acceptance, last-mile choices, baggage/locker alternatives and booking timing — official facts only.
2. Local food: price/weight/fees checks, ordering phrases, market etiquette and winter seasonal foods; no current price claims without direct verification.
3. Winter-event guides: separate dates/hours from uncertain program details; avoid old festival posters and past-event copy.
4. Fresh evergreen posts: neighborhood walk itineraries, rainy-day alternatives and accessible/low-stair choices.
5. For Threads, stagger engagement questions and add measured guide-link replies to selected posts; for Instagram, fill all 45 slots with newly reviewed cards rather than cloning Threads text.

