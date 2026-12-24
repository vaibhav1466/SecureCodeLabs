# Data, assessment and HTTP contracts

Django owns authentication, users, groups, permissions, session expiry and staff change history. The application stores UTC timestamps. A workspace holds the latest private note, hint depth, lab and snippet bookmark flags and a checklist flag for one user and one slug@version. Submissions create separate attempts. The latest attempt can receive a revision. Each carries the choice indices, score, selected statement snapshot and private JSON review. Query by user, version and score for progression. An opt-in certificate freezes the exercise versions, named path and display alias at issue. Revoke before reissuing the same path. The random UUID grants read access to that small public record. Never use an email for the display name.

Records use user foreign keys with cascading deletion. Session blobs follow Django cleanup. Window stores an HMAC of address, minute and rate class and an expiring count. It is independent of learner identity. Content stays in Git. Avoid changing a version in place, since review links and progress depend on it.

## Interface

|Method and route|Audience and semantics|
|---|---|
|GET /api/v1/labs/?language=Python&page=1|Public allowlisted summaries. 25 per page. Returns page, total and results. Unknown language returns no rows. Invalid page follows Django get_page behavior.|
|GET /api/v1/health/|Public DB connectivity and content parse check. Expect status ok.|
|GET /, /paths/, /snippets/, /checklists/|Public study pages. Snippets teach the same concepts as labs. They are not a blind exam.|
|POST /accounts/signup/, /accounts/verify/{token}/, /accounts/login/, /accounts/password_reset/|Public forms, CSRF and rate controls. Verification consumes activation on successful password setup.|
|POST /accounts/logout/, /accounts/password_change/, /accounts/profile/|Authenticated session forms. Profile deletion requires current password and confirmation.|
|GET or POST /labs/{slug}/|Login required. Send current version and action note, hint, save, submit or revision. Submit accepts repeated choice fields, rationale and optional review fields. Stale version returns 409. Invalid form renders errors.|
|POST /mark/{slug}/{kind}/|Set checked or snippet using enabled=1 or 0 and current version.|
|GET /checklists/export/, /reports/{pk}.{html,json,md}|Private completed checks and review exports. Other learners’ report IDs return 404.|
|POST /issue/, /revoke/{uuid}/|Authenticated owner. Requires completed structured path to issue.|
|GET /verify/{uuid}/|Public until revoked. No email, user ID or submission text.|
|/admin/|Active staff plus model permissions. Keep account, permission and credential management restricted to trusted operators.|

Use same-origin browser sessions and Django CSRF tokens on all POSTs. Persistent progress is server-owned. No cross-origin API grants. Only catalog and health are versioned JSON endpoints. No general-purpose remote grading or execution API.

## Base selection score

Let S be selected indices and K the private key. Points are round(100 × size(S ∩ K) / size(S ∪ K)). Invalid or empty choices return form feedback. For K={0,2}, selecting only 0 earns 50 and selecting all three earns 67. Hints are free. Latest score and best completion are intentionally separate. Any perfect attempt on the current version confers completion and 100 XP once. A language badge indicates at least one such completion. There is no timer. A learner can retry after viewing feedback. Written reasoning, attached locations and code require self-review. A path record says nothing about independent mastery.

Check the written work against the reference. State the invariant, identify the operation enforcing it, name its assumptions and propose both a normal case and a boundary case. Where a second implementation meets that contract, describe the tradeoff. Ask a mentor when the contract is ambiguous.

## Phase 2 review contract

The original submission snapshot is retained. The revision action adds a self_review object to the current owned attempt. Provide version, attempt ID, revision text and integer fields classification (0–15), location (0–15), reasoning (0–20), impact (0–15), remediation (0–25) and verification (0–10). These ratings belong to the learner. The structured score drives completion. The dashboard lists completed versions without a revision.

Submit accepts a verdict, structured observation formset with prefix obs and up to eight entries, and a JSON object of filename-to-text changes in proposal. The range is one-based, inclusive and tied to original lines. A repository walkthrough or assessment needs at least one completed observation. Assessments also need a summary, scope, counterpoint, boundary, recommendation and verification. Regression exercises require expected outcomes. Secure implementation needs an actual edit. The server validates structure and retains alternative answers for self-review. Refreshing after submission reopens the last valid edited files. Unsaved drafts do not survive navigation.


## Version 2

The browser submits opaque tokens for the current user and lesson version. The server resolves those to original indices. Implementation scores use round(base × 0.75) plus 25 for a listed text match. Citation scores use round(base × 0.85) plus 15 for a matching original file and line. Other exercises retain the base score. Prior attempts remain unchanged. See [curriculum architecture](../CURRICULUM-ARCHITECTURE.md).

## Curriculum index and navigation

Migration 0003 adds CoverageTarget and CurriculumEntry. Manifests are the authoring source. The index stores reference, current flag, review state, level and target association, with no foreign key to a user. It is rebuilt by sync_curriculum or the academy post-migration hook. The local preview may expose drafts. The release catalog and matrix exclude unpublished exercises.

GET /paths/?course=Foundations shows a public preview. A /labs/ URL can carry the course query parameter to retain that path during review. Unknown course membership returns 404. Submitted answers receive private statement-level feedback. The existing version-2 scoring formula is unchanged. Browse groups on /paths/ with browse=framework or browse=subject. The nine selectable dimensions are language, framework, subject, level, duration, mode, completion, standard and status.
