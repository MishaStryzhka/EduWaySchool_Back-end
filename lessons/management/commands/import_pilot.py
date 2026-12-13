import json
from pathlib import Path

from django.core.management.base import BaseCommand, CommandError
from django.db import transaction

from lessons.models import Lesson


class Command(BaseCommand):
    help = "Import pilot lessons as drafts. Existing records are never overwritten."

    def add_arguments(self, parser):
        parser.add_argument("file", type=Path)
        parser.add_argument("--publish", action="store_true")

    @transaction.atomic
    def handle(self, file, publish, **options):
        created = 0
        for row in json.loads(file.read_text(encoding="utf-8")):
            if row.pop("courseId") != "daily-conversations" or row.pop("moduleId") != "module-001":
                raise CommandError("Unexpected course or module")
            uid = row.pop("id")
            if Lesson.objects.filter(uid=uid).exists():
                continue
            lesson = Lesson(uid=uid, check_text=row.pop("check"), published=publish,
                            audio=f"/audio/{row['slug']}.mp3", **row)
            lesson.full_clean()
            lesson.save()
            created += 1
        self.stdout.write(f"Created: {created}")
