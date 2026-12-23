# Installation, operation and recovery

The Compose file is a local preview. It binds only to 127.0.0.1:8180 and stores PostgreSQL in a named volume. Start with the README. Stop using docker compose down, retaining the volume. The local database bootstrap user owns the cluster. Do not reuse it for production. Budget two cores and 2 GB RAM initially for local evaluation, then measure under normal use. This is a planning estimate.

If Docker build DNS cannot resolve registries, first check host DNS and Docker resolver configuration. On this Linux host the following worked with trusted source. Only build steps use host networking. Keep the runtime bridge isolated.

```sh
docker build --network=host -t securecodelabs-web .
docker compose up -d --no-build
docker compose exec -T web python manage.py validate
docker compose exec -T web python manage.py test
curl -fsS http://127.0.0.1:8180/api/v1/health/
```

If login fails confirm lowercase username, activation and consistent hostname. If SMTP setup fails verify sender and STARTTLS reachability. A blank non-local catalog means no reviewed packages are published. If an old DB rejects a regenerated password, recover the original environment from your secret store. Do not reset the volume. Restart web workers after content edits.

## Deployment design, pending rehearsal

1. Keep LOCAL=0, DEBUG=0. Set HOSTS to a comma-separated allowlist with no spaces. Provide a long random SECRET_KEY, POSTGRES_HOST, POSTGRES_PORT, POSTGRES_PASSWORD, SMTP_HOST, SMTP_USER, SMTP_PASSWORD and FROM_EMAIL via a protected secret manager. PostgreSQL defaults to database and user academy. Require verified TLS for remote DB links via libpq and a trusted CA. Keep SMTP on port 587 with STARTTLS. Local mail is intentionally printed only in local mode.
2. Use a separate migration role and non-owner DML role before production. Override the Compose startup command to run only Gunicorn after migrations. Keep the app network private. A proposed single-host proxy is in infrastructure/Caddyfile. Set ACADEMY_DOMAIN and TRUST_PROXY=1 only behind that trusted hop which overwrites forwarding headers. Verify HTTPS, CSRF, Host validation and rate limits. Start with one-hour HSTS. Subdomain coverage and preload require domain-wide approval. Review [Django deployment guidance](https://docs.djangoproject.com/en/5.2/howto/deployment/checklist/).
3. Run migrate once. Collect static files in the immutable image. Verify manage.py check --deploy. Grant staff individually through a restricted operator session. Never provide shared credentials. Protect staff routes with network policy and an identity-aware gateway.
4. Schedule clearsessions and prune_limits daily. Retain operational logs seven days as an initial policy. Never capture query strings, mail links, cookies or request bodies. Alert on health failures, 5xx rates, volume capacity and missed backups. Keep versioned source, image digests and secrets backed up separately.
5. Before upgrades validate a restored copy, compare migrations and rehearse the rollback. Take a fresh backup, pause writes, migrate, start the pinned image and verify catalog, sign-in and report access. Roll back to the last image only if schema compatible. Otherwise restore into a fresh DB and redirect the old release after verification.

## Backup drill

For a local rehearsal, save a custom archive in an encrypted operator-only directory outside the repository. Use a fresh filename and isolated recovery database. A restore never overwrites the live database.

```sh
umask 077
archive="$(mktemp)"
docker compose exec -T db pg_dump -U academy -Fc academy > "$archive"
docker compose exec -T db pg_restore --list < "$archive"
docker compose exec -T db createdb -U academy academy_recovery
docker compose exec -T db pg_restore -U academy -d academy_recovery --exit-on-error --no-owner < "$archive"
docker compose exec -T db psql -U academy -d academy_recovery -c 'SELECT count(*) FROM django_migrations'
```

For production encrypt nightly archives before off-host transfer. Rotate after 30 days, restrict restore privileges and rehearse quarterly. Verify account counts, schema and application reads in isolation, then reapply erasure requests since the snapshot before reopening access. Establish recovery objectives with the operator. A database restore alone does not recover configuration, content or mail settings.
