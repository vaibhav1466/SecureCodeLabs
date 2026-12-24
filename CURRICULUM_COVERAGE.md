# Topic coverage

The local /coverage/ page reads per-language targets and active exercise metadata from PostgreSQL. Defaults are 15 lessons per subject, with 20 for the existing Python database track. Publication coverage excludes drafts and unapproved work. Plans are editorial targets, never exercise records.

Fundamentals batch reached 56 database drafts and 18 other drafts.

Database draft depth is 20 for Python and 15 each for the other six. This is 110 distinct database drafts. The other 18 baseline drafts are unchanged. A dedicated Query parameters series is still planned. Parameterization exercises within Database security have one primary subject to avoid duplicate counts. See CONTENT-COVERAGE.md for per-language primary subjects.

## Current inventory after the validation and encoding pass

PostgreSQL has 350 targets across 50 subjects and seven languages. Of those combinations, 34 have drafts and 316 have no current exercise. All targets use the default applicability assumption until reviewed by an editor. The matrix distinguishes planned work and explicit exclusions. No empty courses or lab links are created from targets.

| Primary subject | Before | Now | Published |
|---|---:|---:|---:|
| Database security | 20 | 110 | 0 |
| Input validation | 1 | 36 | 0 |
| Output encoding | 1 | 34 | 0 |
| Privacy | 3 | 3 | 0 |
| Authorization | 2 | 2 | 0 |
| Data contracts | 2 | 2 | 0 |
| Resource limits | 2 | 2 | 0 |
| Business rules | 1 | 1 | 0 |
| CSRF protection | 1 | 1 | 0 |
| Error handling | 1 | 1 | 0 |
| File lifecycle | 1 | 1 | 0 |
| State integrity | 1 | 1 | 0 |
| Time policy | 1 | 1 | 0 |
| Transaction integrity | 1 | 1 | 0 |

All remaining registered subjects have zero primary exercises. A secondary concept within an exercise does not populate another cell. See the [live matrix](http://127.0.0.1:8180/coverage/) and [regenerated inventory](CONTENT-COVERAGE.md). Coverage is floor(100 × published / target), capped at 100%. The published numerator is zero throughout, including where the draft target has been reached.
