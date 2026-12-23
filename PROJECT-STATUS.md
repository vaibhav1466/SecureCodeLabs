# Phase 2 delivery ledger · 0.2.0

**PARTIALLY_COMPLETE.** Local preview running at http://127.0.0.1:8180/. No public deployment, Git push, release or independent approval. Existing Django, PostgreSQL, SQLite and CodeMirror architecture preserved. No new schema migration. The previous local web image was tagged securecodelabs-web:baseline-010 before replacing the web container. The PostgreSQL service and volume were retained.

|Stage|Status|Changes, verification and outstanding work|
|---|---|---|
|1 Audit|VERIFIED|GAP-ANALYSIS.md and prior source inspection. Baseline 14 Django cases per DB and one browser journey.|
|2 Schema|PARTIALLY_COMPLETE|academy/content.py, pedagogy.py, labs. All 19 validated. Verify independent identity and publication evidence outside the loader.|
|3 Modes|PARTIALLY_COMPLETE|Eight defensive formats supported through views and templates. Browser tests cover each. No blind or mixed discovery.|
|4 Solutions|PARTIALLY_COMPLETE|Solution template, English reference code, rationales, numbered walkthrough prose and revision. Technical sign-off and translations pending.|
|5 Reviews|PARTIALLY_COMPLETE|academy/review.py and views.py. Multiple structured observations and bounded self-review in existing attempt JSON. Free text requires human judgment.|
|6 Languages|PARTIALLY_COMPLETE|Seven language primers and exercises with nine framework/HTTP readings. Six new drafts. See CONTENT-COVERAGE.md.|
|7 References|PARTIALLY_COMPLETE|Shared snippets, checklist links, topic filtering and four comparison groups. No complete standards catalog.|
|8 Application studies|PARTIALLY_COMPLETE|Go change, Juniper repository and local form-policy reconstruction exercised in Chromium. More reviewed cases needed.|
|9 Navigation|PARTIALLY_COMPLETE|Guide routes, navigation, dashboard revision list, all-file search, code tabs, draft Hindi examples. Wider accessibility QA pending.|
|10 Quality|PARTIALLY_COMPLETE|23 distinct Django tests and two Chromium journeys passed. See security and deployment caveats in TEST-RESULTS.md.|
|11 Packaging|PARTIALLY_COMPLETE|Source ZIP, documentation, browser screenshots and local image. Release blocked on independent review and production gates.|

## Continue

1. From this directory verify docker compose ps, the local health endpoint and python manage.py validate with the configured environment. Keep .env private.
2. Use the README procedure for isolated QA. Keep existing submissions and certificates. Do not destroy the learner volume during upgrades.
3. Address the limitations in KNOWN-LIMITATIONS.md. First review Foundations according to CONTENT-REVIEW-POLICY.md. Next prioritize reliable draft recovery, authenticated reviewer evidence and production role separation.
4. Update the coverage table and test log after each batch. Generate a fresh archive with python scripts/package.py followed by a new ZIP filename. Packaging intentionally refuses to overwrite an archive.
