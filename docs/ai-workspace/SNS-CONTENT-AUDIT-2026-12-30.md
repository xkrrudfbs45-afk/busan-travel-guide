# Go2Busan SNS audit — 2026-12-30

Checked at 2026-12-30 08:51 KST. Scope: rolling 15-day window (through 2027-01-14 08:51 KST), Instagram and Threads schedule files on main, publish logs on instagram-state and threads-state, current official public event and transport information.

## Schedule / publish-log reconciliation

- Instagram schedule: 6 records fall in the rolling window: 3 approved Nampo posts (TW/JP/US) scheduled 2026-12-30 03:00/04:00/17:00 UTC, and 3 draft New Year posts scheduled 2026-12-31 03:00/04:00/17:00 UTC. All 3 New Year posts have verification=needs_check.
- Threads schedule: 13 records fall in the rolling window: 8 approved and 3 draft? [See per-post state in source schedule; this report does not change it.] All listed records currently run only through 2027-01-01; no records were found in the remaining window through Jan 14.
- Instagram publish-log: 106 published, 13 missed, 0 failed.
- Threads publish-log: 293 published, 37 missed, 0 failed.
- The newest Instagram log entries are Dec 29; newest Threads entries are Dec 29. Dec 30 scheduled items were still future at the audit timestamp (UTC 23:51 on Dec 29), so none were classified as missed.
- Historical missed records remain untouched. Do not retry/re-publish them automatically.
- Account-level LIVE settings were not exposed by the repository reads in this audit. Do not infer external posting from schedule approval or workflow status.

## Localisation, links and CTA

- TW uses zh-TW / Asia-Taipei, JP uses ja / Asia-Tokyo, US uses en / America-New_York in the current Threads schedule. Local-time and UTC pairs sampled for Dec 30–Jan 1 are consistent.
- Nampo Instagram guide URLs are country-specific (/zh-tw/, /ja/, default English). Threads event-guide replies include market-specific UTM campaign/content parameters.
- Threads copy remains conversational rather than a direct Instagram caption copy. Maintain this distinction.
- The Threads Jan 1 TW cherry-blossom guide link is seasonal-forward; ensure the destination gives an accurate spring-season planning context and does not imply blossoms are currently in bloom.

## Image and approval gate

- instagram-state/art-review.json has an empty approvals object.
- scripts/instagram/publish.mjs contains an exact-image + prompt hash approval check, but it is conditional on INSTAGRAM_REQUIRE_ART_APPROVAL=true. The code comment states this is opt-in by default. Treat AI images as not human-approved unless a matching approval record exists.
- The Instagram schedule includes AI-generated art credits. Credit text alone is not proof of human review, location accuracy, or license for any non-AI source.
- Do not approve image suitability based on metadata alone. Visual crop, card readability, depicted place/food/season, and source/license need human review.

## Current official fact-check — 2026-12-30

- Visit Busan says the Gwangalli M Drone×Laser Show is a one-time performance at 23:50 on Dec 31, 2026, with 3,000 drones, subject to weather/communications cancellation or delay: https://www.visitbusan.net/schedule/view.do?boardId=BBS_0000009&dataSid=6551&menuCd=DOM_000000204012000000
- The separate Countdown Busan site currently has inconsistent pages: the root page shows event 22:00–00:20 and a drone segment 00:00–00:20; /index2027 shows 22:00–00:00 and drone segment 00:00–00:10. Busan City English listing says 22:00–00:10. Do not state an exact end time for the full show until organiser resolves this discrepancy. Official sources: https://www.countdownbusan.co.kr/ ; https://www.countdownbusan.co.kr/index2027 ; https://www.busan.go.kr/eng/bsevents/1766345
- Busan Metro special transport: Dec 31 Lines 1–4 extended up to 104 minutes and 48 additional services; Jan 1 from 06:00, 22 additional services on Lines 2 and 3. Reported last trains include Nampo to Dadaepo 01:43, Nampo to Nopo 01:13, Gwangan to Jangsan 01:47, Gwangan to Yangsan Jungang 01:10. Confirm each route against the operator's latest timetable immediately before publication. Source: https://www.yna.co.kr/view/AKR20261228051500051?section=industry%2Fall
- Haeundae Light Festival runs Nov 28, 2026–Jan 10, 2027, 18:00–23:00, according to Busan City: https://www.busan.go.kr/eng/bsevents/1762645
- K.Ride official page currently states Google/Apple/email sign-up and overseas-issued cards, Alipay and GrabPay payment support. Do not extend this to a guarantee that every foreign card or account works: https://www.kakaomobility.com/k-ride

## Actionable recommendations

1. Keep Dec 31 countdown posts in draft until the conflicting organiser timetable is resolved and the exact local transport details are checked against the operator timetable.
2. Keep image approval fail-closed: require a per-file approval record tied to image and prompt hashes before enabling AI-art publishing. Review existing PRs #948 and #996; do not merge without CI and human art review.
3. Prepare a new 15-day queue beyond Jan 1, starting with TW Traditional Chinese, then independently localised JP and EN. Prioritise evergreen neighbourhood/food/transit content and dated events only after official verification.
4. Keep old missed records closed; investigate attempts=0 as scheduler/eligibility gaps, not API failures.

No schedule, approved post, external account, credential, or deployment was changed by this audit.
