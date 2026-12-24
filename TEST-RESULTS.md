# Current verification · 196-exercise preview

| Check | Result |
|---|---|
| SQLite and PostgreSQL | 46/46 Django tests passed on each separate test database. Both suites traverse all 196 visible exercises, submit synthetic answers, and include ownership, authentication, scoring, navigation and review checks. |
| Django and seed | System checks and makemigrations --check passed. Migration 0003 applied locally and in Compose. migrate --check passed. Two successive SQLite syncs returned 196 each. Repeating the Compose import returned 196. PostgreSQL grouped counts showed 28 current drafts per language and zero published. |
| Browser | Four Playwright Chromium journeys passed on a disposable SQLite copy at port 8174. They cover public course browsing, filtering, responsive layouts, dark mode, authentication, grading, notes, bookmarks, reporting and certificates. |
| Live UI | At port 8180 the course anchor, paths, matrix, Go course preview, PHP database series and framework browser all returned HTTP 200. axe-core 4.11.0 reported no violations with the wcag2a, wcag2aa, wcag21a and wcag21aa tags on these six views in both desktop themes. This is a limited automated check. |
| Static checks | Ruff, pip check, npm run build, Docker Compose config and local image build passed. The duplicate checker printed no pairs meeting its threshold and the loader found no duplicate normalized entry files. No independent semantic duplicate review. |
| Source checks | scripts/check_database.py checked 90 examples. scripts/check_boundaries.py checked 60 additional examples using JS syntax checks, TypeScript and TSX type checking, JSX parsing, Angular and Vue parsers, gofmt, and Tree-sitter for Java, PHP and C#. Eight templates await native checks. See CONTENT_QUALITY.md for tools and exceptions. |
| Existing data | The final web refresh retained 3 users, 0 attempts, 1 workspace and 0 certificates before and after. From the original audit, a workspace appeared before the first live migration. Migration 0003 adds two curriculum tables only. No user or progress data was reset. |

Screenshots from the current local build show [courses](docs/images/course-cards.png), [coverage](docs/images/coverage-dark.png) and [framework browsing](docs/images/framework-browser.png). Earlier captures below are historical. No native database or framework integration results are inferred from parser checks. No learner submissions were executed.

# Database batch verification

40/40 Django tests passed on SQLite and a separate PostgreSQL test database. Four Chromium journeys passed in a disposable local copy on port 8174. The UI check included viewport widths of 375, 390 and 1440 pixels. axe-core 4.11.0 returned no violations under wcag2a, wcag2aa, wcag21a and wcag21aa tags on the public paths page, course anchor, coverage, Go course preview, PHP database series and framework browser in light and dark desktop modes. This does not establish full accessibility.

The import yielded 128 drafts across 13 paths, 0 published. Source checks covered 90 new fixtures. The duplicate checker printed no pairs. Compose config and web image build passed. The live health endpoint returned ok after web restart, migrate --check passed, and a repeat sync retained 128 entries. The original 3 accounts, 0 attempts and 0 certificates remained. Workspaces went from 0 to 1, with the live row updated at 13:54 UTC before migration 0003 at 14:06 UTC. No learner data was removed or reset.
# Local verification · 0.4 preview

The original PostgreSQL suite passed 23 tests. Both original Playwright journeys passed in a disposable local copy. The expanded suite was run again after the final exercise and template updates.

| Check | Result |
|---|---|
| SQLite, python manage.py test | 33 passed |
| PostgreSQL 15, Django test database in the Compose network | 33 passed |
| python manage.py validate | 38 packages, seven paths, zero published |
| Existing migrations and clean test database construction | migrate --check and makemigrations --check passed. No migration required. |
| Ruff, pip check, npm run build, Docker build | Passed. pip check verifies dependency consistency only. |
| python scripts/duplicates.py | No same-language entry file pairs flagged at 80% token sequence similarity. Exact normalized entry text checked by loader. |
| Chromium, npm test | Three journeys passed using disposable SQLite on 127.0.0.1 port 8174. |
| Live Compose smoke | Health returned ok. Catalog, paths, Python, database series, coverage and API reference returned HTTP 200 on port 8180. |
| axe-core 4.14.1 | No violations reported on those six public desktop pages with tags wcag2a, wcag2aa, wcag21a and wcag21aa. No conformance claim. |
| Recovery rehearsal | Streamed pg_dump into pg_restore in an isolated temporary PostgreSQL container on tmpfs. Restored 20 migration rows and the same aggregate counts. Removed the temporary container. |

The final live table counts matched the initial three users, zero workspaces, zero attempts and zero certificates. No learner records were used for browser automation. The clean-database tests cover registration, session expiry, account erasure, authorization boundaries, CSRF rejection, version checks, admin permissions, report escaping, grading, all visible lessons, progression, planned cells, API examples, search and self-review isolation. Test code parses benchmark Python fixture syntax with ast.parse. No learner code was evaluated.

Chromium exercised the home-to-dashboard flow, mobile widths at 390 px, dark theme, mobile file selection, global search shortcut, editing, annotations, structured review, hints, notes, bookmarks, revision, JSON export and certificate issuance. Screenshots were captured during these tests. See [catalog](docs/images/catalog.png), [paths](docs/images/paths.png), [language](docs/images/language.png), [series](docs/images/series.png), [editor](docs/images/level.png), [solution](docs/images/solution.png), [comparison](docs/images/difference.png), [matrix](docs/images/coverage.png), [dashboard](docs/images/dashboard.png) and [skills](docs/images/skills.png).

Pending work includes other browser engines, assistive technology testing, authenticated accessibility checks, full dependency advisories and license review, native validation for every target framework, independent review and hosted deployment checks. Regression plans in lab solutions are educational text. They were not executed as integration tests.

## Preservation and uniqueness check

A comparison against the tracked baseline confirmed the original 38 identifiers, versions, choice arrays, answer keys and workflow states, plus all seven original path sequences. Across the 196 manifests the ID, title, concept, requirement, test plan, walkthrough and reference code each had 196 unique values after lowercasing and removing whitespace. These checks detect exact duplicates only. The final suite additionally verified that statement-level feedback appears after a submission and remains private to that learner.
