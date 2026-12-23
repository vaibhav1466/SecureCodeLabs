# Local QA · 2026-12-23

|Run|Passed|Failed|Skipped|
|---|---:|---:|---:|
|0.1.0 PostgreSQL baseline|14|0|0|
|0.1.0 SQLite baseline|14|0|0|
|0.1.0 Chromium baseline|1|0|0|
|0.2.0 PostgreSQL in Compose|23|0|0|
|0.2.0 SQLite extracted source|23|0|0|
|0.2.0 Chromium extracted source|2|0|0|

The Django suites are the same 23 distinct tests on two engines. The two browser cases are separate. Nine backend tests and one browser journey were added. Browser tests use disposable synthetic learners. No student code is executed.

- All 19 draft manifests, six paths and zero published packages reported by manage.py validate. Used the official reference pages for all 19 packages during the two implementation passes. URL reachability is a point-in-time check. Parsed 26 Python source and reference excerpts with ast.parse. No claim that excerpts compile or run as standalone projects.
- Ruff, pip check, migration drift, Compose configuration, npm bundle, Docker image build and health passed. Node 22.23.2, Python 3.14.7 and PostgreSQL 15. Browser QA extracted the source archive, generated a fresh configuration, migrated a disposable SQLite DB, built the bundle and reused installed dependencies and Chromium. WhiteNoise warned about the absent collected directory in the temporary developer setup. Local static finders served the assets. Docker collected assets during build.
- Chromium completed Foundations and report download, then implementation editing with form-error recovery, control evidence, Go change comparison, patch reasoning, Flask assessment, cross-file search, two observations and self-review. Four browser captures are in docs/images.
- Intermediate failures included missing verdict and severity in test data and an unsupported first filter on dictionary values. Corrected the test inputs and comparison template, then reran. An interrupted Docker build succeeded on retry. The build used host networking for registry DNS. Runtime remained on the Compose network with loopback-only port publishing.
- Database recovery check streamed a schema-only custom archive to a separate recovery database and verified four academy tables. No production learner rows copied. Full encrypted disaster recovery was not tested.

## Security results and residual risks

Owner-only report access, expired sessions, activation and recovery, logout, CSRF validation, role denial including unprivileged staff, rate limits, account erasure, stale submissions, escaped HTML, private solution and revision boundaries, validated file names and ranges, observation limits and independent self-scores passed. Nonlocal Django deployment checks reported security.W005 and security.W021. Domain-wide HSTS and preload remain operator decisions.

No independent security audit. No production credential, proxy, SMTP, TLS, concurrency, complete assistive technology or hosted CI rehearsal. No production database role separation or malicious-maintainer resistance verified. See SECURITY.md and SECURITY-REQUIREMENTS.md.
