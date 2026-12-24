# Revalidated gaps · 0.4 local preview

The baseline was the 19-manifest checkout and running Django service, before the 0.4 changes. Both existing academy migrations were applied. The PostgreSQL baseline passed 23 tests and both original browser journeys passed on a disposable SQLite database.

| Claim | Baseline evidence | Current result |
|---|---|---|
| Predictable answers | lab.html rendered choices in source order with numeric indices. Correct sets varied across exercises. | The order and opaque values depend on learner and version. Single and multi-select answers retain the original stored indices. |
| Unchanged implementations | None of the original 19 entry files exactly matched its reference. Different text alone says little about teaching value. | Controlled examples can intentionally match. Implementation starters must differ. |
| Fixed 20-level series | No length constraint or existing 20-level database series was present. paths.json contained six ordered lists. Only book-search taught a Python database lookup directly. | Its identifier survives at level 04. The new sequence has 20 entries and the renderer uses actual positions and length. |
| Shallow progression | Four difficulty labels in catalog filters and no topic sequence navigation. | Six difficulty filters, grouped levels, direct entry and previous/next within a topic. Most other topics still have one exercise. |
| Grading | A perfect choice set earned completion. Implementation required a change but did not grade it. | Seven text-match and seven file/line assessments add structured credit. The remaining 24 still use choices for scoring. |
| Navigation | Separate catalogs, reference guides and path lists. | Seven language pages, 18 language/topic pages, shared discovery filters, search, coverage and an authenticated continuation action. |
| Publication | All 19 manifests were DRAFT. | All 38 are DRAFT. No independent approval has been recorded. |

The data model remains Django auth, Workspace, Attempt, Certificate and Window. Attempt.review already accommodates optional rubric data. No schema or learner data migration was necessary. Existing scores remain intact. No existing workspace, attempt or certificate rows were present in the local PostgreSQL database to compare beyond counts. Tests create representative records separately.
