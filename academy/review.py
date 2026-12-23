"""Structured observations on original source, and a separate learner rubric."""

import json

from django import forms

RUBRIC = [
    ("classification", 15, "Describe the control and whether the requirement holds."),
    ("location", 15, "Cite the relevant file and lines."),
    ("reasoning", 20, "Explain the mechanism and its assumptions."),
    ("impact", 15, "Connect the behavior to a business outcome."),
    (
        "remediation",
        25,
        "Preserve the intended behavior or justify keeping the control.",
    ),
    ("verification", 10, "Define observable normal and boundary outcomes."),
]


class Observation(forms.Form):
    title = forms.CharField(max_length=100)
    category = forms.CharField(max_length=80)
    cwe = forms.CharField(required=False, max_length=16, label="Related CWE (optional)")
    file = forms.ChoiceField()
    start = forms.IntegerField(min_value=1, label="First original line")
    end = forms.IntegerField(min_value=1, label="Last original line")
    requirement = forms.CharField(max_length=500)
    behavior = forms.CharField(max_length=800, label="Observed behavior")
    cause = forms.CharField(max_length=800, label="Underlying reason")
    impact = forms.CharField(max_length=600, label="Business impact")
    advice = forms.CharField(max_length=800, label="Recommendation")
    suggestion = forms.CharField(
        required=False,
        max_length=6000,
        widget=forms.Textarea(attrs={"rows": 3}),
        label="Code suggestion (optional)",
    )
    verification = forms.CharField(max_length=800, label="Verification criteria")
    confidence = forms.ChoiceField(choices=[(v, v) for v in ("Low", "Medium", "High")])
    severity = forms.CharField(
        max_length=400, label="Severity reasoning or why none applies"
    )

    def __init__(self, *args, files, **kwargs):
        super().__init__(*args, **kwargs)
        self.sources = files
        self.fields["file"].choices = [(k, k) for k in files]

    def clean(self):
        data = super().clean()
        if all(k in data for k in ("file", "start", "end")):
            if (
                not data["start"]
                <= data["end"]
                <= len(self.sources[data["file"]].splitlines())
            ):
                raise forms.ValidationError(
                    "Choose an ordered range within the original file."
                )
        return data


ObservationSet = forms.formset_factory(
    Observation, extra=0, max_num=8, validate_max=True, absolute_max=8, can_delete=True
)


def observations(request, lesson):
    posted = request.method == "POST" and request.POST.get("action") == "submit"
    data = request.POST.copy() if posted else None
    if posted and not any(k.startswith("obs-") for k in data):
        data.update({"obs-TOTAL_FORMS": "0", "obs-INITIAL_FORMS": "0"})
    return ObservationSet(data, prefix="obs", form_kwargs={"files": lesson["files"]})


def changed_files(raw, lesson):
    try:
        changes = json.loads(raw or "{}")
    except (ValueError, RecursionError):
        raise forms.ValidationError("Could not read editor changes.")
    if not isinstance(changes, dict) or any(
        f not in lesson["files"] or not isinstance(v, str) for f, v in changes.items()
    ):
        raise forms.ValidationError("Only text changes to listed files are allowed.")
    return {k: v for k, v in changes.items() if v != lesson["files"][k]}


def self_review(data):
    marks = {}
    for name, maximum, _ in RUBRIC:
        try:
            value = int(data[name])
        except (ValueError, KeyError):
            raise forms.ValidationError("Complete all six criteria.")
        if not 0 <= value <= maximum:
            raise forms.ValidationError("Score outside rubric.")
        marks[name] = value
    revision = data.get("revision", "").strip()
    if not 1 <= len(revision) <= 1500:
        raise forms.ValidationError("Write a short revision answer.")
    return {"marks": marks, "total": sum(marks.values()), "revision": revision}


def options(lesson, user_id):
    """Keep versioned indices in storage and expose only learner-specific tokens."""
    from django.utils.crypto import salted_hmac

    def token(domain, i):
        return salted_hmac(
            domain, f"{lesson['ref']}:{user_id}:{i}", algorithm="sha256"
        ).hexdigest()[:24]

    return {
        token("option", i): str(i)
        for i in sorted(range(len(lesson["choices"])), key=lambda i: token("order", i))
    }


def selections(b, user, indices=None):
    wanted = set(map(str, b["key"] if indices is None else indices))
    return [t for t, i in options(b, user.pk).items() if i in wanted]
