from .content import catalog
from .models import Attempt


def index(user):
    items, paths = catalog()
    passed = (
        set(Attempt.objects.filter(user=user, score=100).values_list("lab", flat=True))
        if user.is_authenticated
        else set()
    )
    labs = {k: dict(b, done=b["ref"] in passed) for k, b in items.items()}
    courses = []
    for name, ids in paths.items():
        steps = [labs[k] for k in ids]
        count = sum(x["done"] for x in steps)
        courses.append(
            dict(
                name=name,
                steps=steps,
                count=count,
                complete=count == len(ids),
                percent=int(count * 100 / len(ids)),
            )
        )
    return labs, courses
