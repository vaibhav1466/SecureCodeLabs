from django.core.management.base import BaseCommand

from academy.content import catalog
from academy.inventory import sync


class Command(BaseCommand):
    help = "Validate packages and refresh the coverage index, including drafts"

    def handle(self, **options):
        catalog.cache_clear()
        self.stdout.write(f"Indexed {sync()} current exercises")
