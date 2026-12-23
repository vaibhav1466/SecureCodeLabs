# 0.1.0 baseline audit

Snapshot before Phase 2. The status applies to each requirement named in its row. See PROJECT-STATUS.md for subsequent changes. Inspected Django routes, models, migrations, permissions, templates, JS, settings, Docker, test sources and all 13 manifests. Ran PostgreSQL tests in Compose, then built a separate temporary source copy with fresh SQLite for tests and Chromium. Both suites passed 14 cases each and one browser case passed. No independent educational sign-off.

|Original specification|Status|Evidence and remaining work|
|---|---|---|
|1–4, 44–45 mission, audience and local implementation|PARTIALLY_IMPLEMENTED|Working local learner workflow, limited beginner support and no institutional governance|
|5, 27, 30 stack, storage, layout|IMPLEMENTED_VERIFIED|Django auth tables, Workspace, Attempt, Certificate and Window migrated. SQLite and PostgreSQL. CodeMirror bundle. Alternate architecture documented.|
|5 email, passwords, logout, expiry, CSRF, owner isolation, nonstaff denial|IMPLEMENTED_VERIFIED|Journey tests, signed activation, Argon2, DB sessions, ORM ownership checks|
|5 optional GitHub login and MFA|DEFERRED|No providers|
|6–7 languages, modules, standards|PARTIALLY_IMPLEMENTED|Five languages, one web framework in exercises. No complete guides or verified control maps|
|8, Phase 2 A guided, B edits, E contextual reasoning|PARTIALLY_IMPLEMENTED|Only a question and text form regardless of mode. No verdict or dedicated change assessment|
|8, Phase 2 C/D blind and mixed discovery|BLOCKED|Vulnerability-discovery training outside this build|
|8, Phase 2 F/G/H/I changes, patch completeness, repository and professional assessment|NOT_IMPLEMENTED|No distinct workflows. One two-file exercise|
|9–12 levels, packages, learning sequence, solutions, translations|PARTIALLY_IMPLEMENTED|Six allowed levels, three present. Schema 1, one indexed line. Feedback after attempt. No side-by-side solution, revision step or translation controls|
|13, 20 snippet and checklist reference|PARTIALLY_IMPLEMENTED|Shared text, search and language/level filters. No cross-language view or standards filters|
|14 fictional application environments|NOT_IMPLEMENTED|No repository fixture|
|15 selection, annotation, comparison, edit, hints, private notes|IMPLEMENTED_VERIFIED|Chromium path. A single location string. No draft restoration after invalid submission|
|15 folding, keyboard, theme and reset|IMPLEMENTED_UNVERIFIED|CodeMirror basicSetup and handlers in assets/app.js|
|16–17 grading and hint sequence|PARTIALLY_IMPLEMENTED|Choice set intersection over union, three hints. No multi-observation evidence or six-component rubric|
|18, 21 AI mentor and imported analysis|DEFERRED|No runtime providers or scanners|
|19, 23–24 paths, dashboard, completion|PARTIALLY_IMPLEMENTED|Five lists. Perfect attempt earns XP once. Voluntary UUID records. No skill matrix, revision or final exam|
|22 reporting|PARTIALLY_IMPLEMENTED|Escaped HTML, JSON and Markdown per attempt. PDF relies on browser printing. No full assessment report|
|25–26 site, staff, accessibility|PARTIALLY_IMPLEMENTED|Server-rendered catalog, paths, personal pages, Django admin. No language, framework or topic index. No accessibility audit|
|28 API|PARTIALLY_IMPLEMENTED|Allowlisted paginated summaries and DB health only. No OpenAPI|
|29, 34 security and QA|PARTIALLY_IMPLEMENTED|CSRF, throttling, ownership, CSP, inert source and test coverage. Production mail, least privilege and full authorization matrix pending|
|31–33 community, versioning and growth|PARTIALLY_IMPLEMENTED|MIT draft manifests, two status strings and manual policy. No approval evidence checks. 13 drafts of revised target 150|
|35 CI and packaging|IMPLEMENTED_UNVERIFIED|Workflow and source allowlist present. Hosted checks not run. Security and release gates incomplete|
|36 local deployment|IMPLEMENTED_VERIFIED|Loopback health and PG container tests|
|36 production DR, proxy and TLS|IMPLEMENTED_UNVERIFIED|Operator guide and example proxy. No production installation|
|37–39, 41–43 docs, comparison, phases, delivery|PARTIALLY_IMPLEMENTED|Survey and consolidated guides, ledger and screenshots. Missing granular acceptance evidence|
|40 release readiness|BLOCKED|No independent content approval or production rehearsal|

## Individual fixture inspection

Checked each first-file line, choices and expected reasoning against its stated contract. These are author checks only.

|Group|Packages and central constraints|
|---|---|
|Python|project-export projects two columns. scratch-space relies on synchronous consumption. strict-metrics sets finite JSON policy. invoice-rounding rounds once. dispatch-receipt depends on outer commit.|
|JavaScript|display-name assumes a normal span. preview-budget depends on cooperative loading.|
|TypeScript|count-contract requires both type and range. public-card constructs a fresh literal.|
|PHP|receipt-json propagates encoding failures. csv-dialect states delimiter, escape and line ending.|
|Java|snapshot depends on immutable elements. expiry compares instants strictly.|

Phase 2 sections 1–3 and 20–22 concern audit, sequencing and evidence. Sections 4–19 correspond to the feature rows above. The original 60 and 1,000 targets are planning history only.
