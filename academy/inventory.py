"""Reconcile versioned manifest metadata without writing to learner tables."""

from django.db import transaction

from .content import catalog
from .languages import SUPPORTED
from .models import CoverageTarget, CurriculumEntry

TOPICS = (
    "Database security",
    "Input validation",
    "Output encoding",
    "Query parameters",
    "Authentication",
    "Authorization",
    "Session security",
    "Password storage",
    "API security",
    "CSRF protection",
    "File lifecycle",
    "Filesystem safety",
    "Safe serialization",
    "XML processing",
    "Outbound requests",
    "Redirects",
    "HTTP security headers",
    "Content Security Policy",
    "CORS",
    "Business rules",
    "Transaction integrity",
    "Concurrency",
    "Resource limits",
    "Rate limiting",
    "Error handling",
    "Logging and monitoring",
    "Secrets management",
    "Dependency management",
    "Software supply chain",
    "Privacy",
    "Multi-tenant isolation",
    "Secure configuration",
    "Cryptographic libraries",
    "OAuth and OpenID Connect",
    "JWT validation",
    "GraphQL",
    "WebSocket security",
    "Cloud application security",
    "Containers",
    "CI/CD",
    "Infrastructure as Code",
    "AI application security",
    "LLM integration",
    "Threat modeling",
    "Security architecture",
    "Regression testing",
    "Secure development lifecycle",
)


@transaction.atomic
def sync():
    items, _ = catalog(include_drafts=True)
    subjects = set(TOPICS) | {b.get("series", b["topic"]) for b in items.values()}
    languages = set(SUPPORTED) | {b["language"] for b in items.values()}
    existing = set(CoverageTarget.objects.values_list("language", "subject"))
    CoverageTarget.objects.bulk_create(
        [
            CoverageTarget(
                language=language,
                subject=subject,
                target=20
                if subject == "Database security" and language == "Python"
                else 15,
            )
            for language in sorted(languages)
            for subject in sorted(subjects)
            if (language, subject) not in existing
        ],
        ignore_conflicts=True,
    )
    cells = {(c.language, c.subject): c for c in CoverageTarget.objects.all()}
    entries = []
    for b in items.values():
        cell = cells[b["language"], b.get("series", b["topic"])]
        if not cell.applicable:
            raise ValueError(f"Active lesson in excluded cell {cell}")
        entries.append(
            CurriculumEntry(
                ref=b["ref"], cell=cell, level=b["level"], status=b["status"]
            )
        )
    CurriculumEntry.objects.filter(current=True).exclude(
        ref__in=[e.ref for e in entries]
    ).update(current=False)
    CurriculumEntry.objects.bulk_create(
        entries,
        update_conflicts=True,
        unique_fields=["ref"],
        update_fields=["cell", "status", "level", "current"],
    )
    return len(entries)


def seed_after_migration(sender, apps, using, **kwargs):
    if using == "default" and "curriculumentry" in apps.all_models["academy"]:
        sync()
