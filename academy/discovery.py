"""Build public routes from the visible catalog, retaining original version keys."""

from collections import Counter, defaultdict
from difflib import get_close_matches

from django.http import Http404
from django.shortcuts import redirect, render
from django.utils.text import slugify

from .guides import LANGUAGES
from .models import Attempt
from .progress import index

GROUPS = ("Foundation", "Intermediate", "Advanced", "Expert", "Professional")
ORDER = ("Apprentice", "Beginner", *GROUPS[1:])
ALIASES = {
    "C#": "csharp",
    "Output encoding": "xss",
    "Database security": "sql-injection",
}
FILTERS = {
    "language": "Language",
    "framework": "Framework",
    "subject": "Security topic",
    "level": "Difficulty",
    "completion": "Progress",
    "status": "Availability",
    "standard": "Standard",
}


def key(label):
    return ALIASES.get(label, slugify(label))


def organize(rows):
    series = defaultdict(list)
    for b in rows:
        b["lang"] = key(b["language"])
        b["subject"] = b.get("series", b["topic"])
        b["track"] = key(b["subject"])
        b["url"] = f"/learn/{b['lang']}/{b['track']}/"
        b["completion"] = "Completed" if b["done"] else "Incomplete"
        series[b["url"]].append(b)
    for items in series.values():
        items.sort(
            key=lambda b: (b.get("position", 0), ORDER.index(b["level"]), b["id"])
        )
        for n, b in enumerate(items, 1):
            b["number"] = b.get("position", n)
            b["group"] = GROUPS[min((b["number"] - 1) // 4, len(GROUPS) - 1)]
    return series


def stats(items):
    levels = sorted({b["level"] for b in items}, key=ORDER.index)
    return dict(
        items=items,
        first=items[0],
        done=sum(b["done"] for b in items),
        minutes=sum(b["minutes"] for b in items),
        states=dict(Counter(b["status"] for b in items)),
        frameworks=sorted({b["framework"] for b in items}),
        difficulty=" – ".join(dict.fromkeys([levels[0], levels[-1]])),
        start=next((b for b in items if not b["done"]), items[0]),
    )


def resume(user, items):
    by_ref = {b["ref"]: b for b in items}
    if user.is_authenticated:
        recent = (
            Attempt.objects.filter(user=user)
            .order_by("-pk")
            .values_list("lab", flat=True)[:30]
        )
        for ref in recent:
            if ref in by_ref:
                lab = by_ref[ref]
                if not lab["done"]:
                    return lab
                for b in items:
                    if b["url"] == lab["url"] and not b["done"]:
                        return b
    return next((b for b in items if not b["done"]), None)


def matches(b, words):
    hay = (
        " ".join(
            str(b.get(k, ""))
            for k in (
                "language",
                "framework",
                "title",
                "topic",
                "subject",
                "mode",
                "requirement",
                "concept",
                "standard",
                "cwe",
                "track",
                "api",
                "snippet_source",
                "reference_code",
                "paths",
                "test",
            )
        )
        .lower()
        .replace("-", " ")
    )
    if b["mapping"] == "sql":
        hay += " asvs 1.2.4"
    if b["track"] == "sql-injection":
        hay += " sql injection"
    return all(
        w in hay or (len(w) >= 5 and get_close_matches(w, hay.split(), 1, 0.82))
        for w in words
    )


def discover(request, lang=None, topic=None, page="Learning Paths"):
    labs, courses = index(request.user)
    for course in courses:
        for b in course["steps"]:
            b["paths"] = b.get("paths", "") + " " + course["name"]
    series = organize(labs.values())
    rows = [b for group in series.values() for b in group]
    if page == "Continue":
        target = resume(request.user, rows)
        return redirect("lab", slug=target["id"]) if target else redirect("/paths/")
    if lang:
        subset = [
            b for b in rows if b["lang"] == lang and (not topic or b["track"] == topic)
        ]
        if not subset:
            raise Http404
        first = subset[0]
        tracks = [stats(group) for group in series.values() if group[0]["lang"] == lang]
        tracks.sort(key=lambda x: -len(x["items"]))
        return render(
            request,
            "track.html",
            dict(
                page=first["subject"] if topic else first["language"],
                topic=topic,
                tracks=tracks,
                intro=LANGUAGES.get(first["language"]),
                **stats(subset),
            ),
        )
    fields = []
    filtered = rows
    for name, label in FILTERS.items():
        selected = request.GET.get(name, "")
        values = sorted({b[name] for b in rows if b[name]})
        fields.append((name, label, values, selected))
        if selected:
            filtered = [b for b in filtered if b[name] == selected]
    query = request.GET.get("q", "").strip()[:100]
    if query:
        words = query.lower().replace("-", " ").split()
        filtered = [b for b in filtered if matches(b, words)]
    cards = []
    for name in sorted({b["language"] for b in filtered}):
        items = [b for b in rows if b["language"] == name]
        groups = [group for group in series.values() if group[0]["language"] == name]
        cards.append(
            dict(
                name=name,
                total=len(groups),
                complete=sum(all(b["done"] for b in group) for group in groups),
                **stats(items),
            )
        )
    cards.sort(key=lambda x: -len(x["items"]))
    cells = defaultdict(list)
    for b in filtered:
        cells[b["subject"], b["language"]].append(b)
    matrix = [
        (
            name,
            [
                stats(group) if (group := cells.get((name, c["name"]))) else None
                for c in cards
            ],
        )
        for name in sorted({b["subject"] for b in filtered})
    ]
    return render(
        request,
        "paths.html",
        dict(
            page=page,
            cards=cards,
            fields=fields,
            query=query,
            results=filtered,
            searching=bool(query or any(f[-1] for f in fields)),
            matrix=matrix,
            courses=courses,
            resume=resume(request.user, rows),
            featured=max(series.values(), key=len, default=[]),
        ),
    )
