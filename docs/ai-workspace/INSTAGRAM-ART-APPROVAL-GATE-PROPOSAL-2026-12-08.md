# Instagram per-image approval gate proposal — 2026-12-08

## Finding
The Instagram publisher supports an exact-image-and-prompt human approval gate through `INSTAGRAM_REQUIRE_ART_APPROVAL=true`, but the scheduled workflow does not pass this variable to the publish step. The state-branch `art-review.json` currently contains an empty `approvals` object.

The publisher therefore defaults to checking only that AI artwork files exist; the exact-image human approval records are not enforced by the scheduled workflow.

## Proposed change
Set `INSTAGRAM_REQUIRE_ART_APPROVAL: "true"` in the scheduled publisher's `Publish due posts` step.

## Expected behavior after merge
- AI-generated images without an approval record matching the exact image bytes and prompt hash will be blocked before account lookup or API calls.
- Licensed/owned photography continues through its separate source-credit checks.
- Posts with missing approval records remain unpublished until a reviewer records the exact image/prompt approval.
- No schedule, post copy, publish log, account, LIVE setting, or production content is changed by this PR.

## Important rollout impact
The current `instagram-state/art-review.json` is empty by design. If this change is merged before review records are added, all AI-art posts will be blocked by the publisher. The owner should first complete per-image review and populate approval records for the sets intended to publish.

## Validation
- Existing publisher tests cover the exact-art review helper; CI should be checked on this draft PR.
- This PR is intentionally draft-only. Do not merge without owner approval and a completed art-review manifest.
