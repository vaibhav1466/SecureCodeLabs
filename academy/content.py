import json
import re
from functools import lru_cache
from urllib.parse import urlparse

from django.conf import settings

from .languages import SUPPORTED
from .pedagogy import MAPPINGS, STATES, check_lesson

SERIES = {f"{lang} database security": "Database security" for lang in SUPPORTED}


def validate(b):
    def need(ok):
        if not ok:
            raise ValueError(f"Invalid package {b.get('id')}")

    need(all(isinstance(b[k], list) for k in ("choices", "key", "hints")))
    need(all(isinstance(t, str) and t.strip() for t in b["choices"] + b["hints"]))
    need(
        isinstance(b["files"], dict)
        and all(isinstance(v, str) for v in b["files"].values())
    )
    need(all(type(b[k]) is int for k in ("line", "schema", "minutes")))
    need(b["schema"] == 2 and re.fullmatch("[a-z0-9-]{1,45}", b["id"]))
    need(re.fullmatch(r"\d+\.\d+\.\d+", b["version"]))
    need(b["status"] in STATES and b["license"] == "MIT" and b["synthetic"] is True)
    for k in [
        "language",
        "framework",
        "guide",
        "title",
        "topic",
        "requirement",
        "question",
        "explanation",
        "test",
        "alternative",
        "mistake",
        "mode",
    ]:
        need(isinstance(b[k], str) and b[k].strip())
    need(
        b["level"]
        in [
            "Apprentice",
            "Beginner",
            "Intermediate",
            "Advanced",
            "Expert",
            "Professional",
        ]
    )
    need(0 < b["minutes"] <= 240 and len(b["hints"]) == 3 and all(b["hints"]))
    need(2 <= len(set(b["choices"])) == len(b["choices"]))
    need(0 < len(set(b["key"])) == len(b["key"]) < len(b["choices"]))
    need(all(type(i) is int and 0 <= i < len(b["choices"]) for i in b["key"]))
    url = urlparse(b["reference"])
    need(url.scheme == "https" and url.hostname and not url.username)
    need(
        b["files"]
        and all(
            re.fullmatch(r"[\w.-]+", k) and v.strip() for k, v in b["files"].items()
        )
    )
    need(1 <= b["line"] <= len(next(iter(b["files"].values())).splitlines()))
    check_lesson(b, need)
    cwe, standard = MAPPINGS[b["mapping"]]
    return dict(b, cwe=cwe, standard=standard, ref=b["id"] + "@" + b["version"])


def catalog(*, include_drafts=None):
    return _catalog(settings.PREVIEW if include_drafts is None else include_drafts)


@lru_cache
def _catalog(include_drafts):
    base = settings.BASE_DIR
    items = {}
    for p in sorted((base / "labs").glob("*/manifest.json")):
        b = validate(json.loads(p.read_text()))
        if p.parent.name != b["id"] or b["id"] in items:
            raise ValueError(p)
        items[b["id"]] = b
    for b in items.values():
        if b["related"] not in items:
            raise ValueError(b["id"] + " has no related lesson")
    if len(
        {("".join(next(iter(b["files"].values())).split())) for b in items.values()}
    ) != len(items):
        raise ValueError("Duplicate entry file")
    items = {
        k: v for k, v in items.items() if v["status"] not in {"DEPRECATED", "ARCHIVED"}
    }
    paths = json.loads((base / "paths.json").read_text())
    for name, ids in paths.items():
        if not ids or len(ids) != len(set(ids)) or not set(ids) <= items.keys():
            raise ValueError(name)
    for name, subject in SERIES.items():
        if name not in paths:
            continue
        levels = paths[name]
        if {items[k]["language"] for k in levels} != {
            name.removesuffix(" database security")
        }:
            raise ValueError(name)
        for number, k in enumerate(levels, 1):
            if "position" in items[k]:
                raise ValueError(k)
            items[k].update(position=number, series=subject)
    order = list(dict.fromkeys(k for ids in paths.values() for k in ids))
    items = {k: items[k] for k in order + sorted(items.keys() - set(order))}
    if not include_drafts:
        items = {k: v for k, v in items.items() if v["status"] == "PUBLISHED"}
        paths = {k: v for k, v in paths.items() if set(v) <= items.keys()}
    return items, paths


catalog.cache_clear = _catalog.cache_clear


def grade(b, answers):
    correct = set(map(str, b["key"]))
    selected = set(answers)
    if b.get("single") and len(answers) != 1:
        raise ValueError
    if not selected or not selected <= set(map(str, range(len(b["choices"])))):
        raise ValueError
    return round(100 * len(correct & selected) / len(correct | selected))
