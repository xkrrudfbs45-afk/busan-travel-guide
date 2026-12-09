# SNS content audit — 2026-12-10 (current main)

- Window: 2026-12-10 through 2026-12-24 inclusive, local dates.
- Priority: zh-TW, then ja, then en/US.
- Baseline main: 9a4a6789d6a204831ebd59d3a882c6deab22e5c9.
- Read-only sources: active schedules, both state-branch publish logs, Instagram art-review manifest, publisher workflows and latest scheduled workflow jobs.
- No schedule, publish log, LIVE variable, account, or production deployment was changed.

## Schedule and localization
- Instagram: 45 posts, 15 per market; 39 approved, 6 draft. Verification: 42 verified, 3 needs_check. The three needs_check records are Dec 10 Danubi/Taejongdae posts, correctly left draft.
- Instagram bio_link_url carries utm_source=instagram on 45/45; localized guide URLs and profile-link CTA are present on 45/45.
- Threads: 90 posts, 30 per market; all approved. Verification: 36 verified, 54 evergreen.
- Threads link replies: 69/90; all 69 include utm_source=threads. 21 posts have no link reply and should be treated as conversation-first only if intentional.
- No exact duplicate text detected. Morning/evening posts share the same broad daily theme label on all 15 dates; separate practical morning utility from evening experience/story more clearly in future drafts.
- Local slots: Instagram local noon; Threads JP/TW 08:00 and 20:00, US 08:00 and 18:00. Sample UTC conversions match declared time zones.

## Publish-log reconciliation at 2026-12-10 08:26 KST
- Instagram state log: 62 entries; 53 published, 9 missed, 0 failed. No current-window entries yet. Dec 10 Instagram slots are local noon and were not due.
- Historical Instagram missed IDs from Dec 2–4 have attempts=0 and no permalink: no API attempt is recorded, so do not replay.
- Threads state log: 210 entries; 173 published, 37 missed, 0 failed. Current-window d37-jp-1 published at 2026-12-09T23:00:45Z (08:00:45 JST Dec 10), permalink https://www.threads.com/@go2busan.jp/post/Dgvtc_sGSGl. Other Dec 10 slots had not occurred at audit time.
- Threads publisher run #48407579254 succeeded, including tests, schedule validation, publisher and log save. This does not establish Instagram LIVE state.

## P0 publishing blocker: Instagram artwork
- instagram-state/art-review.json exists but contains 0 approvals.
- All 45 Instagram schedule entries use AI artwork. The release standard requires a human review record matching exact image SHA-256 and prompt SHA-256 for every image, plus current render QA.
- Therefore the 39 schedule-approved Instagram posts are not necessarily publishable; the fail-closed artwork gate blocks AI carousels without individual approval records. Keep blocked until full-card visual review and exact hash manifest entries exist.
- Do not bypass the gate or infer art approval from schedule approval.
- Six drafts remain: three Danubi posts (needs_check) and three Hamilton posts (verified but still draft). Do not promote automatically.

## Content risks
- Dec 10 Danubi/Taejongdae: Instagram remains draft. Threads copy is status-neutral and asks users to confirm with the operator; retain this until current operator confirmation. Do not state a definite suspension or restart date.
- Dec 12 Hamilton: three Instagram posts remain draft despite verified facts; final card render and artwork review remain prerequisites.
- Recheck time-sensitive event, transport, price and operating information immediately before publication.
- K.Ride features, Minrak market fees/prices, fish-price claims, airport limousine route/fare changes and Gwangbok-ro event details remain subject to official-source checks.

## Workflow and CI
- Threads publisher run #48407579254: success.
- Growth scan job in run #48425865461: success; site build and report completed.
- Optional growth autopilot job in the same run: failed after validation because git add attempted to add ignored public output, exiting 1. This is an autopilot packaging/path-handling issue, not a site-build or SNS publisher failure. No PR was opened by that autopilot attempt.
- Push checks on baseline commit: Instagram content tests and Technical SEO audit succeeded.
- This report PR is documentation-only and does not alter active schedules or deploy the site.

## Recommended next actions
1. Visually inspect all 225 Instagram card JPEGs for Dec 10–24, beginning with TW, then JP and US; record exact image and prompt hashes per accepted image through a reviewed workflow.
2. Keep Dec 10 Danubi Instagram set draft and confirm train/shuttle status with the operator.
3. Split repeated same-day Threads themes into practical morning and experience-led evening angles in future drafts; do not rewrite approved live copy.
4. Review the 21 Threads posts without link replies and confirm they are intentionally conversation-first.
5. Fix autopilot packaging to stage tracked changes without adding ignored build output, then validate in a separate workflow-change PR.