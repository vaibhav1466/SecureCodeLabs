import uuid

from django.conf import settings
from django.core.exceptions import ValidationError
from django.db import models


class Owned(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)

    class Meta:
        abstract = True


class Workspace(Owned):
    lab = models.CharField(max_length=100)
    notes = models.TextField(blank=True)
    saved = models.BooleanField(default=False)
    checked = models.BooleanField(default=False)
    snippet = models.BooleanField(default=False)
    hints = models.PositiveSmallIntegerField(default=0)
    updated = models.DateTimeField(auto_now=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(fields=["user", "lab"], name="personal_lab")
        ]


class Attempt(Owned):
    lab = models.CharField(max_length=100)
    score = models.PositiveSmallIntegerField()
    answers = models.JSONField()
    review = models.JSONField()
    created = models.DateTimeField(auto_now_add=True)

    class Meta:
        indexes = [models.Index(fields=["user", "lab", "score"])]


class Certificate(Owned):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    path = models.CharField(max_length=100)
    display = models.CharField(max_length=60)
    curriculum = models.JSONField(default=list)
    issued = models.DateTimeField(auto_now_add=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(fields=["user", "path"], name="one_per_course")
        ]


class Window(models.Model):
    key = models.CharField(primary_key=True, max_length=64)
    count = models.PositiveIntegerField(default=0)
    expires = models.DateTimeField(db_index=True)


class CoverageTarget(models.Model):
    language = models.CharField(max_length=64)
    subject = models.CharField(max_length=120)
    target = models.PositiveSmallIntegerField(default=15)
    applicable = models.BooleanField(default=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["language", "subject"], name="unique_target"
            ),
            models.CheckConstraint(
                condition=models.Q(target__gt=0), name="positive_target"
            ),
        ]

    def clean(self):
        if (
            self.pk
            and not self.applicable
            and self.curriculumentry_set.filter(current=True).exists()
        ):
            raise ValidationError(
                {"applicable": "Archive active exercises before excluding this topic."}
            )

    def __str__(self):
        return f"{self.language} · {self.subject}"


class CurriculumEntry(models.Model):
    """Rebuildable index. No learner records depend on these keys."""

    ref = models.CharField(primary_key=True, max_length=100)
    cell = models.ForeignKey(CoverageTarget, on_delete=models.PROTECT)
    level = models.CharField(max_length=24)
    status = models.CharField(max_length=48)
    current = models.BooleanField(default=True)
