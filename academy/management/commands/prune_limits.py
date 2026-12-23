from django.core.management.base import BaseCommand
from django.utils.timezone import now

from academy.models import Window


class Command(BaseCommand):
    help = "Delete expired rate limit records"

    def handle(self, **options):
        count, _ = Window.objects.filter(expires__lte=now()).delete()
        self.stdout.write(f"{count} windows removed")
