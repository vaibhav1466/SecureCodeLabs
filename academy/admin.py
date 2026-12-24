from django.contrib import admin
from django.db.models import Count, Q

from . import models
from .models import Certificate

admin.site.register(Certificate)


@admin.register(models.CoverageTarget)
class Targets(admin.ModelAdmin):
    list_display = (
        "language",
        "subject",
        "drafts",
        "published",
        "target",
        "applicable",
    )
    readonly_fields = ("language", "subject")
    list_filter = ("language", "applicable", "subject")

    def has_add_permission(self, request):
        return False

    def has_delete_permission(self, request, obj=None):
        return False

    def get_queryset(self, request):
        qs = super().get_queryset(request)
        return qs.annotate(
            **{
                alias: Count(
                    "curriculumentry",
                    filter=Q(
                        curriculumentry__current=True, curriculumentry__status=state
                    ),
                )
                for alias, state in (
                    ("draft_count", "DRAFT"),
                    ("published_count", "PUBLISHED"),
                )
            }
        )

    @admin.display(ordering="draft_count")
    def drafts(self, obj):
        return obj.draft_count

    @admin.display(ordering="published_count")
    def published(self, obj):
        return obj.published_count
