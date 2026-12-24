# Implementation log

## Batch 1 · discovery and inventory
- Added academy migration 0003, CoverageTarget, CurriculumEntry, admin target controls, sync_curriculum and post-migration indexing. Preserved all learner tables. Added compact course cards, previews, duration and format filters, ordered difficulty navigation, framework and topic browsing and topic progress in skills.
- Changed academy content cache isolation, discovery, course and matrix services, views, templates, CSS, tests and browser assertions. Release mode now returns 404 on a preview-only exercise even when local cache was warm.
- Unchanged inventory of 38 drafts, zero published. Python 28, JS/TS/Java/PHP two each, Go/C# one each. Database security 20 Python only. See baseline CONTENT-COVERAGE.md for remaining topics at this point.
- SQLite migration and repeat sync passed. 37 Django tests passed locally. Browser and PostgreSQL validation scheduled for combined build. Next is a database authoring batch across six languages.

## Batch 2 · driver fundamentals

Added 36 manifests, six per new database track, paths.json entries, course copy, format labels, prerequisite display and scripts/check_database.py. Migration unchanged. The index now has 74 drafts and no publications, including 56 database exercises. Python 28, JS/TS/Java/PHP eight each, C#/Go seven each. Other topic counts unchanged. The 37 SQLite tests passed and the duplicate checker printed no pairs. A manual review caught a quoted template literal in safe-board and corrected it. Syntax checks passed on all 36 examples after correction. No database semantics or independent review approval inferred. Next batch extends all six tracks.

## Batch 3 · full database draft sequences

Added 54 further manifests and reclassified eleven original Python draft difficulty labels without changing exercise keys, scores, solution text or approvals. The original Python bands were Beginner 1–3, Intermediate 4–8, Advanced 9–12, Expert 13–16, Professional 17–20. The new 20-step bands follow 3/3/4/4/3/3. The six 15-step series use 2/3/3/3/2/2. Each ends in a multi-file assessment with a brief.

The index grew from 74 to 128 drafts, including 110 database drafts and 18 other drafts. No published lessons. No additional schema change. Extended pedagogy review checks and standards links, courses, filters and framework drill-down. Added e2e/courses.spec.js. Steps and results are in TEST-RESULTS.md. The next authoring batch is input validation and output encoding.

## Batch 4 · equal draft totals, input validation and output encoding

Added 68 new original manifests to the 128 drafts, producing 196 drafts and zero published. Each language has 28. Input validation rose from 1 to 36, output encoding from 1 to 34, database security stayed at 110, and the remaining 16 are unchanged. The two existing examples in the new courses retain their original identifiers and progress. See LANGUAGE_COVERAGE.md and CURRICULUM_COVERAGE.md for the full distribution.

- paths.json now has 25 ordered paths. academy/courses.py and templates/cards.html provide descriptions, progress, duration, modules and contextual learning actions. The public framework browser shows matching counts, progress, level range and series links.
- Updated academy/views.py, progress.py, discovery.py, standards.py, admin.py, languages.py, templates and tests. Course context survives submissions, personal actions and navigation. Eighteen additional evidence questions require a source citation. Failed attempts support resume without credit. Reserved language routes create no empty courses.
- Added scripts/check_boundaries.py, updated the generated inventory, screenshots, review policy and continuation records. No new schema changes after migration 0003. The existing database volume was retained.
- SQLite and PostgreSQL each passed 46 Django tests, Chromium passed four journeys. Source checks covered 150 of 158 new fixtures, with eight native template checks outstanding. See TEST-RESULTS.md. Full framework testing and human review remain open. The next batch is detailed in NEXT_TASKS.md.

The final review pass also added statement-by-statement feedback after submission, privacy regression coverage for that feedback and wording corrections on selected drafts. Identical reviewed source and reference code render once. No exercise or database counts changed.
