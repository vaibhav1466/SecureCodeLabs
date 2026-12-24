"""Run with python manage.py shell -c 'import scripts.coverage' in LOCAL mode."""

from collections import Counter
from pathlib import Path

from django.conf import settings

from academy.content import catalog
from academy.discovery import organize

if not settings.PREVIEW:
    raise RuntimeError("Report requires local preview")
labs, paths = catalog()
rows = [dict(b, done=False) for b in labs.values()]
groups = organize(rows)
out = [
    "# Curriculum inventory · local preview",
    "",
    f"{len(rows)} unique exercise versions across {len(groups)} language and topic pages. {len(paths)} ordered paths. Membership in multiple paths counts once.",
    "",
    'Rebuild with `python manage.py shell -c "import scripts.coverage"` in local mode. Only PUBLISHED material appears outside local preview.',
    "",
]
for key in ["status", "language", "subject", "framework", "mode"]:
    out.extend([f"| {key.capitalize()} | Exercises |", "|---|---:|"])
    for name, count in sorted(Counter(b[key] for b in rows).items()):
        out.append(f"| {name} | {count} |")
    out.append("")
out.extend(
    [
        "## Language and topic counts",
        "",
        "| Language | Topic | Levels |",
        "|---|---|---:|",
    ]
)
for url, items in sorted(groups.items()):
    b = items[0]
    out.append(
        f"| {b['language']} | [{b['subject']}](http://127.0.0.1:8180{url}) | {len(items)} |"
    )
out.extend(
    [
        "",
        "## Python database security",
        "",
        "| Level | Exercise | Framework | Mode |",
        "|---|---|---|---|",
    ]
)
for b in groups["/learn/python/sql-injection/"]:
    out.append(
        f"| {b['number']:02} | [{b['title']}](labs/{b['id']}/manifest.json) | {b['framework']} | {b['mode']} |"
    )
Path(settings.BASE_DIR, "CONTENT-COVERAGE.md").write_text("\n".join(out) + "\n")
