from django.db.models import Max

from .content import catalog
from .models import Attempt


def index(user):
    items, paths = catalog()
    history = {}
    if user.is_authenticated:
        history = {
            row["lab"]: row
            for row in Attempt.objects.filter(user=user)
            .values("lab")
            .annotate(best=Max("score"), last_attempt=Max("pk"))
        }
    labs = {}
    for key, item in items.items():
        attempt = history.get(item["ref"], {})
        labs[key] = dict(
            item,
            done=attempt.get("best") == 100,
            last_attempt=attempt.get("last_attempt", 0),
        )
    courses = []
    for name, ids in paths.items():
        steps = [labs[k] for k in ids]
        count = sum(x["done"] for x in steps)
        courses.append(
            dict(
                name=name,
                steps=steps,
                count=count,
                started=any(b["last_attempt"] for b in steps),
                complete=count == len(ids),
                percent=int(count * 100 / len(ids)),
            )
        )
    return labs, courses


def skill_snapshot(user):
    """Keep the newest self-review per lesson version so repeats do not add weight."""
    from .review import RUBRIC

    latest = {}
    attempts = Attempt.objects.filter(
        user=user, review__has_key="self_review"
    ).order_by("-pk")
    for lab, review in attempts.values_list("lab", "review").iterator():
        if lab not in latest:
            latest[lab] = review["self_review"]["marks"]
    dimensions = []
    for field, cap, description in RUBRIC:
        values = [marks[field] for marks in latest.values() if field in marks]
        dimensions.append(
            (
                field,
                description,
                cap,
                round(sum(values) / len(values), 1) if values else None,
            )
        )
    return dimensions, len(latest)
