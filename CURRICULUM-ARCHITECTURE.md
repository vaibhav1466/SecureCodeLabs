# Curriculum architecture

The cached loader validates every manifest, path membership and related lesson before applying publication policy. Never mutate cached lesson objects in a request. academy/progress.py copies the visible rows and resolves completion using the current user and slug@version. A repeated path membership contributes no new exercise.

The SERIES registry in academy/content.py maps an ordered paths.json list to a canonical subject. Each position is one-based. A manifest can belong to several courses and one explicit progressive series. Legacy material without an explicit series is grouped by language and topic, ordered by difficulty and slug. academy/discovery.py owns URL aliases, six ordered difficulty labels and duration filters. The 20-level test applies to this particular benchmark. Runtime length remains data-driven. Publication can leave gaps in authored numbering.

academy/curation.py contains optional study sequences and academy/inventory.py maintains database coverage targets. A sequence appears only when every member is visible. Plans have no URL, no credit, no exercise count and no place in the API. A matching actual topic supersedes the plan. A blank matrix cell makes no applicability claim.

The search uses all words with case folding, substring matching and approximate matching of longer words. Reference examples and path names participate. The list is evaluated in memory. Pagination and an indexed projection should precede expansion to thousands of lessons.

## Assessment contract

Option tokens use separate keyed domains for order and identity, scoped to user and lesson version. Never infer answer identity from display position. The backend resolves tokens before applying set overlap. Seven implementation exercises reserve 25 points for a trimmed exact match of the sole changed entry file against listed texts. Twenty-five other exercises reserve 15 points for a specified file and line. The two extensions are mutually exclusive. Store grading version 2 and the matching result in the existing review JSON. The six written rubric marks remain independent.

Public knowledge examples are intentional study aids. Starter exercises have separate examples. This is open-book practice. The application does not execute submissions. The Git distribution includes author keys. Independent exams would need a different content and delivery model.

## Reference checks for the database sequence

The SQL mapping uses [ASVS v5.0.0 requirement 1.2.4](https://github.com/OWASP/ASVS/blob/v5.0.0/5.0/en/0x10-V1-Encoding-and-Sanitization.md) and [OWASP A05:2025 including CWE-89](https://owasp.org/Top10/2025/A05_2025-Injection/). This mapping applies to the relevant query construction exercises. The database track also covers separate application requirements such as transaction ownership.

The reference review covered [Python 3.14 parameter handling and connection contexts](https://docs.python.org/3.14/library/sqlite3.html), [SQLite literal substring search](https://www.sqlite.org/lang_corefunc.html#instr), [Django 5.2 raw query conventions](https://docs.djangoproject.com/en/5.2/topics/db/sql/), [Django querysets](https://docs.djangoproject.com/en/5.2/ref/models/querysets/), [SQLAlchemy 2.0 expression construction](https://docs.sqlalchemy.org/en/20/tutorial/data_select.html) and [SQLAlchemy textual statements](https://docs.sqlalchemy.org/en/20/tutorial/dbapi_transactions.html). These documentation checks are separate from independent exercise approval.


## Indexed coverage

At migrate time the academy post-migration hook validates the source catalog, upserts version rows, retires missing entries and creates missing targets. The explicit sync_curriculum command performs the same operation after content changes. It never writes the learner tables. CoverageTarget preserves editorial decisions across imports. CurriculumEntry holds a version key, target relationship, difficulty, state and current flag. academy/matrix.py aggregates current database entries and narrows them by the matching version keys when content filters are used. Subject totals count each exercise once regardless of course membership. Public release mode excludes unpublished entries, and cache keys distinguish preview and published mode.

A course preview is selected by the course query parameter. The lab validates membership before using the course order, preserves that choice through POST redirects and uses normal topic order for direct visits. Completion follows the highest score on the current version. The latest unfinished attempt determines course continuation before the first unpassed lesson. This requires no change to historical attempt or workspace keys.
