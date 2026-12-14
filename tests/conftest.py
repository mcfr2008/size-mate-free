import pytest
from django.test import Client


@pytest.fixture
def client():
    return Client()


@pytest.fixture(scope="module", autouse=True)
def seed_database_once(django_db_setup, django_db_blocker):
    with django_db_blocker.unblock():
        from sizemate.seed import seed_database

        seed_database()