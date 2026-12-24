from django.apps import AppConfig


class AcademyConfig(AppConfig):
    default_auto_field = "django.db.models.BigAutoField"
    name = "academy"

    def ready(self):
        from django.db.models.signals import post_migrate

        from .inventory import seed_after_migration

        post_migrate.connect(seed_after_migration, sender=self)
