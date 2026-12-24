# Development handoff

Start with MASTER_ROADMAP.md, IMPLEMENTATION_LOG.md, CONTENT-REVIEW-POLICY.md and NEXT_TASKS.md. Preserve the uncommitted baseline, .env, local SQLite and the existing Compose volume. Use the active virtualenv and local environment variables. Run python manage.py migrate then python manage.py sync_curriculum after package changes. Restart workers to refresh the cached catalog. Run Chromium in an isolated checkout with a separate SQLite DB.
The database source check prerequisites are in CONTENT_QUALITY.md.

Batch 3 refreshed the local Compose web container. At 14:06 UTC PostgreSQL had 350 target rows and 128 current entries. One live workspace was updated before the migration. No learner tables were written by the import. Browser tests used an isolated SQLite checkout.

## Current local build

Batch 4 supersedes the 128-entry snapshot. PostgreSQL has 196 active draft versions and 350 targets. No further migration was needed. Python has 28 and the six other languages now have 28 each. See LANGUAGE_COVERAGE.md, CONTENT_QUALITY.md and NEXT_TASKS.md. Read the baseline instructions in AGENTS.md before modifying the project. Keep prior uncommitted changes. Source packages and paths are authoritative. Review evidence is required even if a local source checker succeeds.

Run the browser journeys in a disposable project copy with a new SQLite database and isolated screenshots. Do not point them at port 8180. The web image is read-only. Rebuild with the documented local build option and recreate only the web service to pick up changes. Never use a volume-removal flag. After a refresh run the authenticated workflows on synthetic test data and use the live site only for public preview checks. Rebuild the inventory with the command at the top of CONTENT-COVERAGE.md.
