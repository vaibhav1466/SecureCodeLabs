from django.core.management.base import BaseCommand
from django.test.utils import override_settings

from academy.content import catalog


class Command(BaseCommand):
    help = "Check all packages, including drafts"

    def handle(self, **options):
        with override_settings(PREVIEW=True):
            catalog.cache_clear()
            labs, paths = catalog()
            self.stdout.write(
                f"{len(labs)} packages, {len(paths)} paths, {sum(b['status'] == 'PUBLISHED' for b in labs.values())} published"
            )
            catalog.cache_clear()
