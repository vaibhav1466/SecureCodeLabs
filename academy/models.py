import uuid

from django.conf import settings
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
