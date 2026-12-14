from django.core.management.base import BaseCommand

from sizemate.seed import seed_database


class Command(BaseCommand):
    help = "Seed brands, official charts, and sample data into the database."

    def handle(self, *args, **options):
        seed_database()
        self.stdout.write(self.style.SUCCESS("Database seeded."))