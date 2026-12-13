# Go2Busan SNS audit — 2026-12-13

## Scope
- Window: 2026-12-13 through 2026-12-27, account-local dates.
- Priority: zh-TW, then ja, then en/US.
- Read-only inputs: main Instagram/Threads schedules; instagram-state and threads-state publish logs.
- No active schedule, approval, publish log, account, LIVE variable or production deployment changed.

## Schedule and localization
- Instagram: 45 posts, 15 per market (TW/JP/US); all 45 approved and verification.status=verified.
- Threads: 90 posts, 30 per market; all approved. Verification: TW 9 verified/21 evergreen; JP 12/18; US 11/19.
- Exact text duplicates: 0 on both platforms.
- Threads has 15 paired themes, six posts per theme across markets; within-day paired posts use different text but some pairs could better separate practical advice from conversation.
- Local date/time conversion: 45 Instagram and 90 Threads records match their account timezone.
- Instagram: 15 localized profile-link URLs per market, each includes UTM in bio_link_url; captions contain localized profile-link CTA. guide_url itself is a clean canonical page URL, not the UTM field.
- Threads: 61 link replies total (TW 21, JP 19, US 21), all with Threads UTM; 29 posts intentionally have no link reply. The publisher log should confirm reply completion separately from parent post success.

## Publish-log reconciliation at 2026-12-13 08:42 KST
- Instagram target window: 45 scheduled, 0 log entries yet. All target posts are at local noon; the first target slots have not yet reached their scheduled time. Do not call them missed.
- Threads target window: 90 scheduled; d40-jp-1 is published at 08:00 JST with permalink https://www.threads.com/@go2busan.jp/post/Dg3b2IaGEfC. Other 89 have no log at this check; their local slots have not yet arrived or remain pending.
- Cumulative state-log counts: Instagram 55 published, 13 missed, 0 failed; Threads 191 published, 37 missed, 0 failed. These are historical totals, not current-window outcomes.
- No replay or retry was initiated.

## Fact-check finding: Dec 26 Gwangalli drone show title
- Active Instagram post ig-dec20-1225-us and Threads d52-us-2 call the title “Santa and Friends: Mission Clear!”
- Current Busan City / Visit Busan December programme and the operator's December programme list “Santa & Friends: Mission Complete!” for Dec 26, 19:00 and 21:00.
- Correct the title to the exact official programme wording in future editable drafts. Do not edit already-approved live schedule in this audit.
- Sources:
  - https://www.busan.go.kr/eng/bsnews01/1766064
  - https://www.visitbusan.net/schedule/view.do?boardId=BBS_0000010&dataSid=6522&menuCd=DOM_000000304010000000
  - https://www.gwangallimdrone.co.kr/en/information

## New content opportunity: Oncheoncheon Light Festival
- Official Visit Busan and MCST listings confirm Dec 18, 2026–Feb 10, 2027, 17:00–23:00, free, Dongnae Station underpass to Suan Elementary School.
- No matching dedicated Oncheoncheon item was found in the active 15-day social window. Recommend a new localized draft set (TW first, then JA/EN), not insertion into the approved schedule.
- Sources:
  - https://www.visitbusan.net/schedule/view.do?boardId=BBS_0000009&dataSid=6523&menuCd=DOM_000000204012000000
  - https://www.mcst.go.kr/site/s_culture/festival/festivalView.jsp?pRo=5&pSeq=13578

## Creative / image limitations
- All sampled AI artwork entries include an AI illustration credit.
- This run did not inspect all 225 final rendered card images or 320/360/390px crops. No claim of complete visual QA.
- Image source/license evidence must be checked for any non-AI photography before approval.
- Existing taxi, seafood-market, K.Ride and airport-limousine guardrails remain: do not add unverified live capabilities, shop prices/fees, generalized individual incidents, or unconfirmed route/price changes.

## Recommended actions
1. Correct “Mission Clear” to “Mission Complete” in a separate draft proposal for Dec 26 derivative copy; do not mutate approved schedule automatically.
2. Prepare an Oncheoncheon Light Festival 5-card concept and localized TW/JA/EN captions as a separate draft, after visual direction/source attribution is checked.
3. Continue visual QA of the actual rendered cards, Taiwan first.
4. Reconcile Threads reply_status separately from parent post status on the next run.

## Safety
No approved post, active schedule, state branch, publish-log, LIVE setting, external account or deployment was changed. No expired post was replayed.
