from collections import Counter, defaultdict

from django.conf import settings
from django.db.models import Count
from django.shortcuts import render

from .languages import SUPPORTED
from .models import CoverageTarget, CurriculumEntry


def matrix(request, rows, fields, filtered, query):
    from .discovery import ORDER, key

    targets = CoverageTarget.objects.all()
    if language := request.GET.get("language"):
        targets = targets.filter(language=language)
    if subject := request.GET.get("subject"):
        targets = targets.filter(subject=subject)
    indexed = CurriculumEntry.objects.filter(current=True)
    if not settings.PREVIEW:
        indexed = indexed.filter(status="PUBLISHED")
    status = request.GET.get("status")
    constrained = any(
        value
        for name, _, _, value in fields
        if name not in {"language", "subject", "status"}
    )
    if constrained or query or (status and status != "PLANNED"):
        indexed = indexed.filter(ref__in=[b["ref"] for b in filtered])
    counts = defaultdict(Counter)
    levels = defaultdict(set)
    for group in indexed.values("cell_id", "status", "level").annotate(
        total=Count("ref")
    ):
        pk = group["cell_id"]
        counts[pk][group["status"]] += group["total"]
        levels[pk].add(group["level"])
    available = {(b["subject"], b["language"]) for b in rows}
    occupied = (
        set(
            CurriculumEntry.objects.filter(current=True).values_list(
                "cell_id", flat=True
            )
        )
        if settings.PREVIEW
        else set(counts)
    )
    cells = {}
    languages, topics = set(), set()
    for target in targets:
        subject, language = target.subject, target.language
        pk = target.pk
        states = counts[pk]
        published, draft = states["PUBLISHED"], states["DRAFT"]
        planned = pk not in occupied and target.applicable
        if status == "PLANNED" and not planned:
            continue
        if not states:
            if constrained or (status and status != "PLANNED"):
                continue
            if query and not all(
                w in f"{subject} {language}".casefold()
                for w in query.casefold().split()
            ):
                continue
        label = (
            "Not applicable"
            if not target.applicable
            else "Complete"
            if published >= target.target
            else "Partial"
            if published
            else "In development"
            if states
            else "Planned"
        )
        languages.add(language)
        topics.add(subject)
        cells[subject, language] = dict(
            language=language,
            label=label,
            applicable=target.applicable,
            published=published,
            draft=draft,
            review=sum(states.values()) - published - draft,
            target=target.target,
            percent=min(100, published * 100 // target.target),
            levels=sorted(levels[pk], key=ORDER.index),
            url=f"/learn/{key(language)}/{key(subject)}/"
            if states and (subject, language) in available
            else "",
        )
    columns = [lang for lang in SUPPORTED if lang in languages] + sorted(
        languages - set(SUPPORTED)
    )
    for name, _, choices, _ in fields:
        if name in ("subject", "language"):
            choices[:] = sorted(
                set(CoverageTarget.objects.values_list(name, flat=True))
            )
        if name == "status":
            choices.append("PLANNED")
    return render(
        request,
        "paths.html",
        dict(
            page="Coverage matrix",
            fields=fields,
            query=query,
            searching=bool(query or any(f[-1] for f in fields)),
            columns=columns,
            matrix=[
                (name, [cells.get((name, col)) for col in columns])
                for name in sorted(
                    topics, key=lambda topic: (topic != "Database security", topic)
                )
            ],
            preview=settings.PREVIEW,
        ),
    )
