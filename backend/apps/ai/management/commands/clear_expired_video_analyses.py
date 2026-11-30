"""Erase expired structured payloads and preserve their operation receipts."""

from django.core.management.base import BaseCommand, CommandError
from django.db import transaction
from django.utils import timezone

from apps.ai.errors import AIError
from apps.ai.models import AiVideoAnalysis
from apps.ai.video_services import require_video_schema


class Command(BaseCommand):
    help = "Count expired video payloads by default, or scrub a bounded batch with --apply."

    def add_arguments(self, parser):
        parser.add_argument("--apply", action="store_true")
        parser.add_argument("--limit", type=int, default=500)

    def handle(self, *args, **options):
        if not 1 <= options["limit"] <= 5000:
            raise CommandError("Limit must be between 1 and 5000.")
        try:
            require_video_schema()
        except AIError as error:
            raise CommandError(error.message) from None
        now = timezone.now()
        expired = AiVideoAnalysis.objects.filter(expires_at__lte=now, result__isnull=False)
        if not options["apply"]:
            self.stdout.write(f"Expired video payloads eligible to scrub: {expired.count()}")
            return
        with transaction.atomic():
            ids = list(expired.order_by("expires_at", "pk").select_for_update(skip_locked=True)
                       .values_list("pk", flat=True)[: options["limit"]])
            count = expired.filter(pk__in=ids).update(result=None, scrubbed_at=now)
        self.stdout.write(f"Expired video payloads scrubbed: {count}")
