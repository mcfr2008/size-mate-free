import sys

from django.apps import AppConfig


class SizemateConfig(AppConfig):
    default_auto_field = "django.db.models.BigAutoField"
    name = "sizemate"

    def ready(self) -> None:
        if "runserver" not in sys.argv:
            return
        from sizemate.seed import seed_database

        seed_database()