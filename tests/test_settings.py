import pytest
from django.core.exceptions import ImproperlyConfigured

from config.env import DEV_SECRET_KEY, validate_production_settings


def test_production_rejects_default_secret():
    with pytest.raises(ImproperlyConfigured):
        validate_production_settings(
            debug=False,
            secret_key=DEV_SECRET_KEY,
            allowed_hosts=["example.com"],
        )


def test_production_requires_allowed_hosts():
    with pytest.raises(ImproperlyConfigured):
        validate_production_settings(
            debug=False,
            secret_key="real-production-secret",
            allowed_hosts=[],
        )


def test_debug_allows_dev_defaults():
    validate_production_settings(
        debug=True,
        secret_key=DEV_SECRET_KEY,
        allowed_hosts=["127.0.0.1"],
    )