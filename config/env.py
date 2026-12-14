import os

DEV_SECRET_KEY = "dev-only-change-me-in-production"


def env_bool(key: str, default: bool) -> bool:
    raw = os.environ.get(key)
    if raw is None:
        return default
    return raw.strip().lower() in {"1", "true", "yes", "on"}


def env_list(key: str, default: str) -> list[str]:
    raw = os.environ.get(key, default)
    return [part.strip() for part in raw.split(",") if part.strip()]


def validate_production_settings(*, debug: bool, secret_key: str, allowed_hosts: list[str]) -> None:
    from django.core.exceptions import ImproperlyConfigured

    if debug:
        return
    if secret_key == DEV_SECRET_KEY or not secret_key.strip():
        raise ImproperlyConfigured(
            "Set DJANGO_SECRET_KEY to a unique value when DJANGO_DEBUG=0."
        )
    if not allowed_hosts or allowed_hosts == ["*"]:
        raise ImproperlyConfigured(
            "Set DJANGO_ALLOWED_HOSTS to your domain(s) when DJANGO_DEBUG=0."
        )