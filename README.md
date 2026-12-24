# SecureCodeLabs

A self-hosted academy for developers and first-time reviewers. Read a short synthetic implementation, connect a business rule to specific lines and specify what a regression test should prove. Learner code stays inert. The application needs no AI service.

**Local curriculum preview** · 196 draft exercises · 28 per language · 25 ordered paths · zero independently approved or published exercises. [Readiness and remaining work](KNOWN-LIMITATIONS.md)

![Course cards in Chromium](docs/images/course-cards.png)

[Current development status](PROJECT_STATUS.md) · [Implementation log](IMPLEMENTATION_LOG.md) · [Next tasks](NEXT_TASKS.md)

## Start learning

Open [Learning Paths](http://127.0.0.1:8180/paths/) and choose Python → Database security. Enter any of the 20 levels directly. Sign in for the workspace, submit your evidence and open the solution or next level. The [coverage matrix](http://127.0.0.1:8180/coverage/) distinguishes plans and drafts. Press / to search. The [feature inventory](PROJECT-STATUS.md) and [test results](TEST-RESULTS.md) describe the local preview.

Selections are shuffled deterministically. Seven implementation exercises include static reference credit and 25 additional exercises check a specific source citation. Other exercises score choices. Written reasoning is self-assessed. Never submit personal data or live credentials.

![Coverage matrix in dark mode](docs/images/coverage-dark.png)

## Existing installation

Keep the original .env and database volume. For this workspace the current app is already running at [127.0.0.1:8180](http://127.0.0.1:8180/). After a source update run docker compose up --build -d web from this directory. The additive academy migration 0003 creates the curriculum index and targets. Compose runs migrations and refreshes that index at startup. If Docker registry DNS fails, use the local build alternative in [operations](docs/operations.md). Do not regenerate secrets or remove the database volume.

## First session

From the project root, with Docker Compose and Python 3 installed, generate private configuration once. Skip the first line if this workspace already contains a generated .env.

```sh
python3 scripts/configure.py
docker compose up --build -d
docker compose logs -f web
```

Open [the local catalog](http://127.0.0.1:8180/). Choose Get started and register with a synthetic address such as learner@example.invalid. Open the one-hour link printed in the private web log, set a password and sign in with the lowercase address. Treat the console as a private mailbox. Never expose local mode. If build DNS fails see [installation](docs/operations.md).

Use Files and search to find a term across the exercise. Select original lines and choose Add observation or Alt+O. The editor keeps changes during file switches. Save personal notes before leaving.

Start at Learning paths → Foundations. Select text and attach its line range. Write a justification, choose all applicable statements, and submit. Use the hints without losing marks. Review the explanation and proposed test. Notes must be saved explicitly. Unsubmitted edits disappear on reload. Compare shows original and edited versions side by side. The Reports tab retains submissions and supports HTML view, JSON, Markdown and browser printing. Completion links are optional and revocable.

![Review workspace in Chromium](docs/images/workspace.png)

![Reviewing the Go change](docs/images/change.png)

## Development

Python 3.14, Node 22 and npm were used here. The native development setup uses SQLite. Run from a clean checkout in a POSIX shell. If .env exists, omit the configuration generator.

```sh
python3 -m venv .venv
. .venv/bin/activate
pip install -r requirements.txt
npm ci --ignore-scripts
npm run build
python scripts/configure.py
set -a
. ./.env
set +a
python manage.py migrate
python manage.py sync_curriculum
python manage.py collectstatic --noinput
python manage.py validate
python manage.py test
python manage.py runserver 127.0.0.1:8000
```

Local static assets use WhiteNoise. If a previous collectstatic exists, refresh it with `python manage.py collectstatic --noinput` after asset changes. In the configured development shell run `npx playwright install chromium` then `npm test` against a disposable database. This creates a synthetic learner, writes reports, and replaces documentation screenshots. Use `CHROMIUM` for an existing executable. Run `ruff check academy config scripts` and `python manage.py makemigrations --check` before submitting changes.

## Source guide

- [Content and paths](CONTENT-COVERAGE.md) cover Python, JavaScript, TypeScript, Java, PHP, C# and Go. See the [baseline audit](GAP-ANALYSIS.md) and [content approval policy](CONTENT-REVIEW-POLICY.md).
- [Implementation decisions](ARCHITECTURE-DECISIONS.md), [data and HTTP contracts](docs/contracts.md), [design survey](docs/comparison.md) and [operations](docs/operations.md).
- [Contributing](CONTRIBUTING.md), [conduct](CODE_OF_CONDUCT.md), [security and disclosure](SECURITY.md), [test evidence](TEST-RESULTS.md), [phase ledger](PROJECT-STATUS.md) and [roadmap](ROADMAP.md).
- Original source and synthetic material are [MIT licensed](LICENSE). Dependencies retain their own licenses. No accreditation or affiliation is implied.


## Maintainers

See the [curriculum architecture](CURRICULUM-ARCHITECTURE.md), [lab authoring guide](LAB-AUTHORING-GUIDE.md), [design system](DESIGN-SYSTEM.md), [Devicon 2.18.0 license](docs/devicon.md) and [continuation plan](IMPLEMENTATION-PLAN.md). The archive includes sources and screenshots. Rebuild the JS bundle with npm run build or use the Dockerfile.

For rollback restore the previous source and web image with the same volume and .env. The older application can ignore the new curriculum tables. Preserve those tables and the existing learner data. Keep the new source for access to new lesson identifiers and do not remove the volume.
